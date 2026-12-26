
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    Boolean,
    ForeignKey,
    JSON
)
from sqlalchemy.sql import func
from database import Base


# 1. User Table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 2. Government Exam Table
class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    exam_name = Column(String(200), nullable=False)
    organization = Column(String(150), nullable=True)
    region = Column(String(100), nullable=True)
    syllabus_source_url = Column(Text, nullable=True)
    syllabus_version = Column(String(100), nullable=True)
    exam_pattern = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 3. Government Exam Question Table
class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)

    subject = Column(String(150), nullable=False)
    topic = Column(String(200), nullable=True)
    difficulty = Column(String(50), nullable=True)

    question_text = Column(Text, nullable=False)
    options = Column(JSON, nullable=False)
    correct_answer = Column(String(500), nullable=False)
    explanation = Column(Text, nullable=True)

    source_type = Column(String(100), nullable=True)
    source_url = Column(Text, nullable=True)
    is_verified = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 4. Government Exam Test Attempt Table
class TestAttempt(Base):
    __tablename__ = "test_attempts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)

    total_questions = Column(Integer, default=0)
    correct_answers = Column(Integer, default=0)
    score_percentage = Column(Integer, default=0)

    status = Column(String(50), default="in_progress")
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)


# 5. Government Exam Attempt Answer Table
class AttemptAnswer(Base):
    __tablename__ = "attempt_answers"

    id = Column(Integer, primary_key=True, index=True)
    attempt_id = Column(
        Integer,
        ForeignKey("test_attempts.id"),
        nullable=False
    )
    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    selected_answer = Column(String(500), nullable=True)
    is_correct = Column(Boolean, nullable=True)
    answered_at = Column(DateTime(timezone=True), server_default=func.now())


# 6. Professional Career Table
class ProfessionalCareer(Base):
    __tablename__ = "professional_careers"

    id = Column(Integer, primary_key=True, index=True)
    career_name = Column(String(200), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 7. Professional Skill Table
class ProfessionalSkill(Base):
    __tablename__ = "professional_skills"

    id = Column(Integer, primary_key=True, index=True)

    career_id = Column(
        Integer,
        ForeignKey("professional_careers.id"),
        nullable=False
    )

    skill_name = Column(String(150), nullable=False)
    required_level = Column(String(50), nullable=False)
    topics = Column(JSON, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 8. Professional Assessment History Table
class ProfessionalAssessment(Base):
    __tablename__ = "professional_assessments"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    career_id = Column(
        Integer,
        ForeignKey("professional_careers.id"),
        nullable=False
    )

    overall_readiness = Column(Integer, default=0)
    total_skills = Column(Integer, default=0)
    skill_gaps = Column(Integer, default=0)

    skill_results = Column(JSON, nullable=False)

    assessment_type = Column(
        String(50),
        default="self_assessment"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# 9. Project Analysis History Table
class ProjectAnalysisHistory(Base):
    __tablename__ = "project_analysis_history"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    project_name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    owner = Column(String(150), nullable=True)

    github_url = Column(Text, nullable=False)
    visibility = Column(String(50), nullable=True)

    stars = Column(Integer, default=0)
    forks = Column(Integer, default=0)
    default_branch = Column(String(100), nullable=True)

    languages = Column(JSON, nullable=True)
    total_files = Column(Integer, default=0)
    root_files = Column(JSON, nullable=True)

    readme_preview = Column(Text, nullable=True)
    improvement_suggestions = Column(JSON, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

# 10. Resume Analysis History Table
class ResumeAnalysisHistory(Base):
    __tablename__ = "resume_analysis_history"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    filename = Column(String(255), nullable=False)

    skills = Column(JSON, nullable=True)
    ai_analysis = Column(JSON, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
