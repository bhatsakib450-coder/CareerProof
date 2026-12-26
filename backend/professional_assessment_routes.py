
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from database import get_db
from auth import SECRET_KEY, ALGORITHM
from models import User, ProfessionalCareer, ProfessionalAssessment


router = APIRouter(
    prefix="/professional-assessments",
    tags=["Professional Assessments"]
)

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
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
                detail="Invalid authentication token"
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


class ProfessionalAssessmentCreate(BaseModel):
    career_id: int
    overall_readiness: int = Field(ge=0, le=100)
    total_skills: int = Field(ge=1)
    skill_gaps: int = Field(ge=0)
    skill_results: list[dict]
    assessment_type: str = "self_assessment"


@router.post("/")
def save_professional_assessment(
    assessment: ProfessionalAssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    career = db.query(ProfessionalCareer).filter(
        ProfessionalCareer.id == assessment.career_id
    ).first()

    if not career:
        raise HTTPException(
            status_code=404,
            detail="Professional career not found"
        )

    if assessment.skill_gaps > assessment.total_skills:
        raise HTTPException(
            status_code=400,
            detail="Skill gaps cannot exceed total skills"
        )

    new_assessment = ProfessionalAssessment(
        user_id=current_user.id,
        career_id=assessment.career_id,
        overall_readiness=assessment.overall_readiness,
        total_skills=assessment.total_skills,
        skill_gaps=assessment.skill_gaps,
        skill_results=assessment.skill_results,
        assessment_type=assessment.assessment_type
    )

    try:
        db.add(new_assessment)
        db.commit()
        db.refresh(new_assessment)

        return {
            "message": "Professional assessment saved successfully",
            "assessment_id": new_assessment.id,
            "career": career.career_name,
            "overall_readiness": new_assessment.overall_readiness,
            "created_at": new_assessment.created_at
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save professional assessment"
        )


@router.get("/my-history")
def get_my_professional_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    records = (
        db.query(ProfessionalAssessment, ProfessionalCareer)
        .join(
            ProfessionalCareer,
            ProfessionalAssessment.career_id == ProfessionalCareer.id
        )
        .filter(
            ProfessionalAssessment.user_id == current_user.id
        )
        .order_by(ProfessionalAssessment.created_at.desc())
        .all()
    )

    history = []

    for assessment, career in records:
        history.append({
            "assessment_id": assessment.id,
            "career": career.career_name,
            "overall_readiness": assessment.overall_readiness,
            "total_skills": assessment.total_skills,
            "skill_gaps": assessment.skill_gaps,
            "assessment_type": assessment.assessment_type,
            "created_at": assessment.created_at
        })

    return {
        "total": len(history),
        "history": history
    }

@router.get("/{assessment_id}")
def get_professional_assessment(
    assessment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    record = (
        db.query(ProfessionalAssessment, ProfessionalCareer)
        .join(
            ProfessionalCareer,
            ProfessionalAssessment.career_id == ProfessionalCareer.id
        )
        .filter(
            ProfessionalAssessment.id == assessment_id,
            ProfessionalAssessment.user_id == current_user.id
        )
        .first()
    )

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Assessment not found."
        )

    assessment, career = record

    return {
        "assessment_id": assessment.id,
        "career": career.career_name,
        "overall_readiness": assessment.overall_readiness,
        "total_skills": assessment.total_skills,
        "skill_gaps": assessment.skill_gaps,
        "assessment_type": assessment.assessment_type,
        "skill_results": assessment.skill_results or [],
        "created_at": assessment.created_at
    }
