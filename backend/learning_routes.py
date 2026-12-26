
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from jose import jwt, JWTError

from database import get_db
from models import ProfessionalCareer, User
from learning_models import (
    LearningLesson,
    LearningProgress,
    LearningProjectSubmission
)
from auth import SECRET_KEY, ALGORITHM


router = APIRouter(
    prefix="/learning",
    tags=["Learning Engine"]
)

security = HTTPBearer(auto_error=False)


# Frontend module display order
MODULE_ORDER = [
    "HTML Fundamentals",
    "CSS Fundamentals",
    "JavaScript",
    "React.js",
    "Git and GitHub",
    "Responsive Web Design",
    "Frontend Practical Projects"
]


def sort_learning_lessons(lessons):
    module_positions = {
        name: index
        for index, name in enumerate(MODULE_ORDER)
    }

    return sorted(
        lessons,
        key=lambda lesson: (
            module_positions.get(
                lesson.module_name,
                len(MODULE_ORDER)
            ),
            lesson.lesson_order,
            lesson.id
        )
    )


# Authentication
def get_learning_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Please login to access learning progress."
        )

    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Invalid user identity."
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired login session."
        )

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User account not found."
        )

    return user


# Request models
class ProgressUpdate(BaseModel):
    exercise_completed: bool | None = None
    quiz_score: int | None = Field(default=None, ge=0, le=100)
    mini_project_completed: bool | None = None
    is_completed: bool | None = None


class ProjectSubmission(BaseModel):
    html_code: str = Field(min_length=1)
    css_code: str = ""
    js_code: str = ""


# Test Learning Engine
@router.get("/test")
def test_learning_engine():
    return {
        "message": "CareerProof Learning Engine is ready"
    }


# Get all lessons grouped into modules
@router.get("/careers/{career_id}/lessons")
def get_career_lessons(
    career_id: int,
    db: Session = Depends(get_db)
):
    career = db.query(ProfessionalCareer).filter(
        ProfessionalCareer.id == career_id
    ).first()

    if not career:
        raise HTTPException(
            status_code=404,
            detail="Career not found"
        )

    lessons = db.query(LearningLesson).filter(
        LearningLesson.career_id == career_id,
        LearningLesson.is_active == True
    ).all()

    lessons = sort_learning_lessons(lessons)

    flat_lessons = [
        {
            "id": lesson.id,
            "title": lesson.title,
            "module_name": lesson.module_name,
            "lesson_order": lesson.lesson_order
        }
        for lesson in lessons
    ]

    grouped_modules = {}

    for lesson in flat_lessons:
        module_name = lesson["module_name"]

        if module_name not in grouped_modules:
            grouped_modules[module_name] = []

        grouped_modules[module_name].append(lesson)

    modules = [
        {
            "module_name": module_name,
            "total_lessons": len(module_lessons),
            "lessons": module_lessons
        }
        for module_name, module_lessons in grouped_modules.items()
    ]

    return {
        "career_id": career.id,
        "career_name": career.career_name,
        "total_lessons": len(flat_lessons),
        "total_modules": len(modules),
        "modules": modules,
        "lessons": flat_lessons
    }


# Get complete details of one lesson
@router.get("/lessons/{lesson_id}")
def get_lesson_details(
    lesson_id: int,
    db: Session = Depends(get_db)
):
    lesson = db.query(LearningLesson).filter(
        LearningLesson.id == lesson_id,
        LearningLesson.is_active == True
    ).first()

    if not lesson:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found"
        )

    return {
        "id": lesson.id,
        "career_id": lesson.career_id,
        "title": lesson.title,
        "module_name": lesson.module_name,
        "lesson_order": lesson.lesson_order,
        "explanation": lesson.explanation,
        "code_example": lesson.code_example,
        "practical_exercise": lesson.practical_exercise,
        "quiz": lesson.quiz,
        "mini_project": lesson.mini_project
    }


# Save or update lesson progress
@router.post("/lessons/{lesson_id}/progress")
def save_lesson_progress(
    lesson_id: int,
    progress_data: ProgressUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_learning_user)
):
    lesson = db.query(LearningLesson).filter(
        LearningLesson.id == lesson_id,
        LearningLesson.is_active == True
    ).first()

    if not lesson:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found."
        )

    try:
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == current_user.id,
            LearningProgress.lesson_id == lesson_id
        ).first()

        if not progress:
            progress = LearningProgress(
                user_id=current_user.id,
                lesson_id=lesson_id
            )
            db.add(progress)

        update_data = progress_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(progress, field, value)

        db.commit()
        db.refresh(progress)

        return {
            "message": "Learning progress saved successfully!",
            "progress": {
                "lesson_id": progress.lesson_id,
                "exercise_completed": progress.exercise_completed,
                "quiz_score": progress.quiz_score,
                "mini_project_completed": progress.mini_project_completed,
                "is_completed": progress.is_completed,
                "updated_at": progress.updated_at
            }
        }

    except Exception as error:
        db.rollback()
        print("LEARNING PROGRESS SAVE ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to save learning progress."
        )


# Get user's progress for a career
@router.get("/careers/{career_id}/progress")
def get_career_progress(
    career_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_learning_user)
):
    career = db.query(ProfessionalCareer).filter(
        ProfessionalCareer.id == career_id
    ).first()

    if not career:
        raise HTTPException(
            status_code=404,
            detail="Career not found."
        )

    lessons = db.query(LearningLesson).filter(
        LearningLesson.career_id == career_id,
        LearningLesson.is_active == True
    ).all()

    lessons = sort_learning_lessons(lessons)

    progress_records = db.query(LearningProgress).filter(
        LearningProgress.user_id == current_user.id,
        LearningProgress.lesson_id.in_(
            [lesson.id for lesson in lessons]
        )
    ).all() if lessons else []

    progress_map = {
        item.lesson_id: item
        for item in progress_records
    }

    completed_count = sum(
        1
        for lesson in lessons
        if (
            lesson.id in progress_map
            and progress_map[lesson.id].is_completed
        )
    )

    return {
        "career_id": career_id,
        "career_name": career.career_name,
        "total_lessons": len(lessons),
        "completed_lessons": completed_count,
        "remaining_lessons": len(lessons) - completed_count,
        "progress_percentage": round(
            completed_count / len(lessons) * 100
        ) if lessons else 0,
        "lessons": [
            {
                "lesson_id": lesson.id,
                "title": lesson.title,
                "module_name": lesson.module_name,
                "is_completed": (
                    progress_map[lesson.id].is_completed
                    if lesson.id in progress_map
                    else False
                ),
                "quiz_score": (
                    progress_map[lesson.id].quiz_score
                    if lesson.id in progress_map
                    else None
                )
            }
            for lesson in lessons
        ]
    }


# Submit project and save code in database
@router.post("/lessons/{lesson_id}/submit-project")
def submit_learning_project(
    lesson_id: int,
    project: ProjectSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_learning_user)
):
    lesson = db.query(LearningLesson).filter(
        LearningLesson.id == lesson_id,
        LearningLesson.is_active == True
    ).first()

    if not lesson:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found."
        )

    try:
        submission = LearningProjectSubmission(
            user_id=current_user.id,
            lesson_id=lesson_id,
            html_code=project.html_code,
            css_code=project.css_code,
            js_code=project.js_code,
            status="submitted"
        )

        db.add(submission)
        db.commit()
        db.refresh(submission)

        return {
            "message": "Project submitted and saved successfully!",
            "submission_id": submission.id,
            "lesson_id": lesson_id,
            "status": submission.status,
            "submitted_at": submission.submitted_at
        }

    except Exception as error:
        db.rollback()
        print("PROJECT SUBMISSION ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to save project submission."
        )


# Get user's project submissions
@router.get("/lessons/{lesson_id}/submissions")
def get_project_submissions(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_learning_user)
):
    lesson = db.query(LearningLesson).filter(
        LearningLesson.id == lesson_id
    ).first()

    if not lesson:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found."
        )

    submissions = db.query(
        LearningProjectSubmission
    ).filter(
        LearningProjectSubmission.user_id == current_user.id,
        LearningProjectSubmission.lesson_id == lesson_id
    ).order_by(
        LearningProjectSubmission.submitted_at.desc()
    ).all()

    return {
        "lesson_id": lesson_id,
        "total_submissions": len(submissions),
        "submissions": [
            {
                "id": item.id,
                "html_code": item.html_code,
                "css_code": item.css_code,
                "js_code": item.js_code,
                "status": item.status,
                "submitted_at": item.submitted_at
            }
            for item in submissions
        ]
    }
