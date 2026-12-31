from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from professional_routes import router as professional_router
from professional_assessment_routes import router as professional_assessment_router
from project_analysis_routes import router as project_analysis_router
from learning_routes import router as learning_router
from sqlalchemy import text
from pydantic import BaseModel
from jose import jwt, JWTError
from pypdf import PdfReader
from io import BytesIO
from datetime import datetime, timezone
import random
import re

from database import engine, Base, get_db
from models import (
    User,
    Exam,
    Question,
    TestAttempt,
    AttemptAnswer,
    ProfessionalAssessment,
    ResumeAnalysisHistory
)
from schemas import UserCreate, UserLogin, UserResponse
from auth import (
    hash_password,
    verify_password,
    create_access_token,
    SECRET_KEY,
    ALGORITHM
)
from gemini_service import analyze_resume_with_ai
from exam_question_service import generate_exam_questions


app = FastAPI(
    title="CareerProof API",
    description="AI-Powered Career and Skill Intelligence Platform",
    version="1.0.0"
)

app.include_router(professional_router)
app.include_router(professional_assessment_router)
app.include_router(project_analysis_router)
app.include_router(learning_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://career-proof-one.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


security = HTTPBearer(auto_error=False)


class AnswerItem(BaseModel):
    question_id: int
    selected_answer: str


class DiagnosticSubmission(BaseModel):
    attempt_id: int
    answers: list[AnswerItem]


# Authentication

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authorization token was not received. Please authorize Swagger."
        )

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Token does not contain a valid user identity."
            )

    except JWTError as e:
        print("JWT VALIDATION ERROR:", repr(e))

        raise HTTPException(
            status_code=401,
            detail="JWT validation failed. Check backend terminal."
        )

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        print("JWT USER NOT FOUND:", email)

        raise HTTPException(
            status_code=401,
            detail="User account not found in database."
        )

    return user


@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to CareerProof!",
        "status": "Backend is running successfully"
    }


@app.get("/database-test")
def database_test():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "message": "Database connected successfully!",
        "database": "careerproof"
    }


@app.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user or not verify_password(
        user.password,
        existing_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token({
        "sub": existing_user.email
    })

    return {
        "message": "Login successful!",
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": existing_user.id,
            "full_name": existing_user.full_name,
            "email": existing_user.email
        }
    }


# RESUME ANALYZER - SAVE ANALYSIS

@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    filename = file.filename or "resume.pdf"

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must be less than 5 MB."
        )

    try:
        pdf = PdfReader(BytesIO(contents))
        resume_text = ""

        for page in pdf.pages:
            resume_text += page.extract_text() or ""

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read this PDF. Please upload a valid PDF."
        )

    if not resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in this PDF."
        )

    # Validate that the uploaded PDF contains resume/CV-like content.

    normalized_text = re.sub(r"\s+", " ", resume_text).lower()

    if len(normalized_text) < 100:
        raise HTTPException(
            status_code=400,
            detail="Invalid Document. Please upload a valid Resume or CV."
        )

    resume_section_patterns = [
        r"\b(education|academic background|qualification|degree|university|college)\b",
        r"\b(work experience|professional experience|employment history|experience)\b",
        r"\b(skills|technical skills|core competencies|key skills)\b",
        r"\b(projects|academic projects|personal projects)\b",
        r"\b(professional summary|career objective|profile summary|about me)\b",
        r"\b(certifications|certificates|training|courses)\b",
    ]

    resume_section_count = sum(
        1 for pattern in resume_section_patterns
        if re.search(pattern, normalized_text)
    )

    receipt_invoice_patterns = [
        r"\binvoice\b",
        r"\breceipt\b",
        r"\bsubtotal\b",
        r"\bamount due\b",
        r"\btotal due\b",
        r"\btax invoice\b",
        r"\bpayment method\b",
        r"\btransaction id\b",
        r"\bbill to\b",
        r"\bunit price\b",
    ]

    receipt_invoice_count = sum(
        1 for pattern in receipt_invoice_patterns
        if re.search(pattern, normalized_text)
    )

    if receipt_invoice_count >= 2 and resume_section_count < 2:
        raise HTTPException(
            status_code=400,
            detail="Invalid Document. This appears to be a receipt or invoice. Please upload a valid Resume or CV."
        )

    if resume_section_count < 2:
        raise HTTPException(
            status_code=400,
            detail="Invalid Document. Please upload a valid Resume or CV containing sections such as education, experience, skills, or projects."
        )

    skill_list = [
        "Python", "Java", "JavaScript", "React",
        "HTML", "CSS", "SQL", "PostgreSQL",
        "MySQL", "FastAPI", "Django",
        "Machine Learning", "Deep Learning",
        "Data Analysis", "Excel", "C++", "C",
        "Git", "GitHub", "Node.js", "PHP", "Android"
    ]

    detected_skills = [
        skill for skill in skill_list
        if skill.lower() in resume_text.lower()
    ]

    try:
        ai_analysis = analyze_resume_with_ai(resume_text)

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"AI analysis failed: {str(e)}"
        )

    try:
        history_record = ResumeAnalysisHistory(
            user_id=current_user.id,
            filename=filename,
            skills=detected_skills,
            ai_analysis=ai_analysis
        )

        db.add(history_record)
        db.commit()
        db.refresh(history_record)

    except Exception as e:
        db.rollback()

        print("RESUME HISTORY SAVE ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Resume analysis was completed but could not be saved."
        )

    return {
        "message": "Resume uploaded and analyzed successfully!",
        "history_id": history_record.id,
        "filename": filename,
        "skills": detected_skills,
        "ai_analysis": ai_analysis
    }


# RESUME ANALYZER - GET USER HISTORY

@app.get("/resume-analysis/history")
def get_resume_analysis_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    history = (
        db.query(ResumeAnalysisHistory)
        .filter(
            ResumeAnalysisHistory.user_id == current_user.id
        )
        .order_by(
            ResumeAnalysisHistory.created_at.desc()
        )
        .limit(50)
        .all()
    )

    return {
        "message": "Resume analysis history retrieved successfully!",
        "total_records": len(history),
        "history": [
            {
                "id": item.id,
                "filename": item.filename,
                "skills": item.skills,
                "ai_analysis": item.ai_analysis,
                "created_at": item.created_at
            }
            for item in history
        ]
    }


@app.post("/generate-exam-questions")
def generate_questions(
    exam_name: str,
    subject: str,
    topics: str,
    question_count: int = 10,
    difficulty: str = "mixed",
    db: Session = Depends(get_db)
):

    try:
        topic_list = [
            topic.strip()
            for topic in topics.split(",")
            if topic.strip()
        ]

        if not exam_name.strip():
            raise HTTPException(
                status_code=400,
                detail="Exam name is required."
            )

        if not subject.strip():
            raise HTTPException(
                status_code=400,
                detail="Subject is required."
            )

        if not topic_list:
            raise HTTPException(
                status_code=400,
                detail="Please provide at least one topic."
            )

        if question_count < 1 or question_count > 50:
            raise HTTPException(
                status_code=400,
                detail="Question count must be between 1 and 50."
            )

        result = generate_exam_questions(
            exam_name=exam_name,
            subject=subject,
            topics=topic_list,
            question_count=question_count,
            difficulty=difficulty
        )

        exam = db.query(Exam).filter(
            Exam.exam_name == exam_name
        ).first()

        if not exam:
            exam = Exam(exam_name=exam_name)
            db.add(exam)
            db.flush()

        saved_count = 0
        skipped_count = 0

        for item in result.get("questions", []):

            existing_question = db.query(Question).filter(
                Question.exam_id == exam.id,
                Question.question_text == item["question"]
            ).first()

            if existing_question:
                skipped_count += 1
                continue

            new_question = Question(
                exam_id=exam.id,
                subject=subject,
                topic=item["topic"],
                difficulty=item["difficulty"],
                question_text=item["question"],
                options=item["options"],
                correct_answer=item["correct_answer"],
                explanation=item["explanation"],
                source_type="AI-generated",
                is_verified=False
            )

            db.add(new_question)
            saved_count += 1

        db.commit()

        return {
            "message": "Questions generated and saved successfully!",
            "exam_name": exam_name,
            "subject": subject,
            "generated_questions": len(result.get("questions", [])),
            "saved_questions": saved_count,
            "already_existing_questions": skipped_count,
            "data": result
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=502,
            detail=f"Question generation or database saving failed: {str(e)}"
        )


@app.get("/saved-questions")
def get_saved_questions(
    exam_name: str,
    subject: str = None,
    db: Session = Depends(get_db)
):

    exam = db.query(Exam).filter(
        Exam.exam_name == exam_name
    ).first()

    if not exam:
        return {
            "message": "No questions found for this exam.",
            "total_questions": 0,
            "questions": []
        }

    query = db.query(Question).filter(
        Question.exam_id == exam.id
    )

    if subject:
        query = query.filter(
            Question.subject == subject
        )

    questions = query.order_by(Question.id.desc()).all()

    return {
        "message": "Saved questions retrieved successfully!",
        "exam_name": exam_name,
        "subject": subject,
        "total_questions": len(questions),
        "questions": [
            {
                "id": q.id,
                "subject": q.subject,
                "topic": q.topic,
                "difficulty": q.difficulty,
                "question": q.question_text,
                "options": q.options,
                "correct_answer": q.correct_answer,
                "explanation": q.explanation
            }
            for q in questions
        ]
    }


@app.post("/generate-diagnostic-test")
def generate_diagnostic_test(
    exam_name: str,
    question_count: int = 20,
    subject: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not exam_name.strip():
        raise HTTPException(
            status_code=400,
            detail="Exam name is required."
        )

    if question_count < 1 or question_count > 50:
        raise HTTPException(
            status_code=400,
            detail="Question count must be between 1 and 50."
        )

    exam = db.query(Exam).filter(
        Exam.exam_name == exam_name
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found."
        )

    query = db.query(Question).filter(
        Question.exam_id == exam.id
    )

    if subject:
        query = query.filter(
            Question.subject == subject
        )

    available_questions = query.all()

    if len(available_questions) < question_count:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Only {len(available_questions)} questions available. "
                "Please generate more questions."
            )
        )

    subject_groups = {}

    for question in available_questions:
        subject_groups.setdefault(
            question.subject, []
        ).append(question)

    for questions in subject_groups.values():
        random.shuffle(questions)

    selected_questions = []

    while len(selected_questions) < question_count:

        current_subjects = list(subject_groups.keys())
        random.shuffle(current_subjects)

        for current_subject in current_subjects:

            if subject_groups[current_subject]:
                selected_questions.append(
                    subject_groups[current_subject].pop()
                )

                if len(selected_questions) == question_count:
                    break

    random.shuffle(selected_questions)

    try:
        attempt = TestAttempt(
            user_id=current_user.id,
            exam_id=exam.id,
            total_questions=len(selected_questions),
            status="in_progress"
        )

        db.add(attempt)
        db.flush()

        for question in selected_questions:
            db.add(
                AttemptAnswer(
                    attempt_id=attempt.id,
                    question_id=question.id
                )
            )

        db.commit()
        db.refresh(attempt)

        return {
            "message": "Diagnostic test generated successfully!",
            "attempt_id": attempt.id,
            "exam_name": exam_name,
            "total_questions": len(selected_questions),
            "questions": [
                {
                    "id": q.id,
                    "subject": q.subject,
                    "topic": q.topic,
                    "difficulty": q.difficulty,
                    "question": q.question_text,
                    "options": q.options
                }
                for q in selected_questions
            ]
        }

    except Exception as e:
        db.rollback()
        print("DIAGNOSTIC TEST ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail="Unable to create diagnostic test."
        )


@app.post("/submit-diagnostic-test")
def submit_diagnostic_test(
    submission: DiagnosticSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    attempt = db.query(TestAttempt).filter(
        TestAttempt.id == submission.attempt_id,
        TestAttempt.user_id == current_user.id
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Diagnostic test attempt not found."
        )

    if attempt.status != "in_progress":
        raise HTTPException(
            status_code=400,
            detail="This diagnostic test has already been submitted."
        )

    saved_answers = db.query(AttemptAnswer).filter(
        AttemptAnswer.attempt_id == attempt.id
    ).all()

    saved_question_ids = {
        item.question_id for item in saved_answers
    }

    submitted_question_ids = [
        item.question_id for item in submission.answers
    ]

    if len(submitted_question_ids) != len(set(submitted_question_ids)):
        raise HTTPException(
            status_code=400,
            detail="Duplicate question answers were submitted."
        )

    if set(submitted_question_ids) != saved_question_ids:
        raise HTTPException(
            status_code=400,
            detail="Submitted answers do not match this test."
        )

    try:
        answer_map = {
            item.question_id: item.selected_answer.strip().upper()
            for item in submission.answers
        }

        correct_count = 0
        subject_results = {}
        answer_review = []

        for saved_answer in saved_answers:

            question = db.query(Question).filter(
                Question.id == saved_answer.question_id
            ).first()

            if not question:
                raise HTTPException(
                    status_code=404,
                    detail="A question in this test could not be found."
                )

            selected = answer_map[saved_answer.question_id]
            correct = question.correct_answer.strip().upper()

            is_correct = selected == correct

            if is_correct:
                correct_count += 1

            saved_answer.selected_answer = selected
            saved_answer.is_correct = is_correct

            if question.subject not in subject_results:
                subject_results[question.subject] = {
                    "total": 0,
                    "correct": 0
                }

            subject_results[question.subject]["total"] += 1

            if is_correct:
                subject_results[question.subject]["correct"] += 1

            answer_review.append({
                "question_id": question.id,
                "subject": question.subject,
                "topic": question.topic,
                "question": question.question_text,
                "options": question.options,
                "your_answer": selected,
                "correct_answer": correct,
                "is_correct": is_correct,
                "explanation": question.explanation
            })

        percentage = round(
            (correct_count / attempt.total_questions) * 100
        ) if attempt.total_questions else 0

        attempt.correct_answers = correct_count
        attempt.score_percentage = percentage
        attempt.status = "completed"
        attempt.completed_at = datetime.now(timezone.utc)

        db.commit()

        return {
            "message": "Diagnostic test submitted successfully!",
            "attempt_id": attempt.id,
            "exam_id": attempt.exam_id,
            "total_questions": attempt.total_questions,
            "correct_answers": correct_count,
            "score_percentage": percentage,
            "status": attempt.status,
            "subject_results": subject_results,
            "answer_review": answer_review
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        print("SUBMIT DIAGNOSTIC TEST ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail="Unable to submit diagnostic test."
        )