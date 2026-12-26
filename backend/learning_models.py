
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    ForeignKey,
    JSON,
    UniqueConstraint,
    func
)

from database import Base


class LearningLesson(Base):
    __tablename__ = "learning_lessons"

    id = Column(Integer, primary_key=True, index=True)

    career_id = Column(
        Integer,
        ForeignKey("professional_careers.id"),
        nullable=False,
        index=True
    )

    title = Column(String(200), nullable=False)
    module_name = Column(String(200), nullable=False)
    lesson_order = Column(Integer, nullable=False, default=1)

    explanation = Column(Text, nullable=False)
    code_example = Column(Text, nullable=True)
    practical_exercise = Column(Text, nullable=True)

    quiz = Column(JSON, nullable=True)
    mini_project = Column(Text, nullable=True)

    source_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


class LearningProgress(Base):
    __tablename__ = "learning_progress"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "lesson_id",
            name="unique_user_lesson_progress"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    lesson_id = Column(
        Integer,
        ForeignKey("learning_lessons.id"),
        nullable=False,
        index=True
    )

    exercise_completed = Column(Boolean, default=False)
    quiz_score = Column(Integer, nullable=True)
    mini_project_completed = Column(Boolean, default=False)
    is_completed = Column(Boolean, default=False)

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )


class LearningProjectSubmission(Base):
    __tablename__ = "learning_project_submissions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    lesson_id = Column(
        Integer,
        ForeignKey("learning_lessons.id"),
        nullable=False,
        index=True
    )

    html_code = Column(Text, nullable=False)
    css_code = Column(Text, nullable=True)
    js_code = Column(Text, nullable=True)

    status = Column(
        String(50),
        default="submitted"
    )

    submitted_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
