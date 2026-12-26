
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import ProfessionalCareer, ProfessionalSkill


router = APIRouter(
    prefix="/professional-careers",
    tags=["Professional Careers"]
)


@router.get("/")
def get_professional_careers(db: Session = Depends(get_db)):

    careers = db.query(ProfessionalCareer).all()

    result = []

    for career in careers:

        result.append({
            "id": career.id,
            "career_name": career.career_name,
            "description": career.description
        })

    return {
        "total": len(result),
        "careers": result
    }


@router.get("/{career_id}")
def get_professional_career(
    career_id: int,
    db: Session = Depends(get_db)
):

    career = db.query(ProfessionalCareer).filter(
        ProfessionalCareer.id == career_id
    ).first()

    if not career:
        raise HTTPException(
            status_code=404,
            detail="Professional career not found"
        )

    skills = db.query(ProfessionalSkill).filter(
        ProfessionalSkill.career_id == career.id
    ).all()

    return {
        "id": career.id,
        "career_name": career.career_name,
        "description": career.description,
        "total_skills": len(skills),
        "skills": [
            {
                "id": skill.id,
                "skill_name": skill.skill_name,
                "required_level": skill.required_level,
                "topics": skill.topics
            }
            for skill in skills
        ]
    }
