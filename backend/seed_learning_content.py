
from database import SessionLocal
from models import ProfessionalCareer
from learning_models import LearningLesson

from learning_content import FRONTEND_LEARNING_CONTENT
from additional_learning_content import ADDITIONAL_LEARNING_CONTENT
from extra_learning_content import EXTRA_LEARNING_CONTENT


def seed_learning_content():
    db = SessionLocal()

    added = 0
    updated = 0
    skipped = 0

    all_learning_content = (
        FRONTEND_LEARNING_CONTENT
        + ADDITIONAL_LEARNING_CONTENT
        + EXTRA_LEARNING_CONTENT
    )

    try:
        for module in all_learning_content:
            career_id = module["career_id"]
            module_name = module["module_name"]

            career = db.query(ProfessionalCareer).filter(
                ProfessionalCareer.id == career_id
            ).first()

            if not career:
                print(f"Career ID {career_id} not found. Skipping {module_name}.")
                skipped += len(module["lessons"])
                continue

            for lesson_data in module["lessons"]:
                existing_lesson = db.query(LearningLesson).filter(
                    LearningLesson.career_id == career_id,
                    LearningLesson.title == lesson_data["title"]
                ).first()

                if existing_lesson:
                    existing_lesson.module_name = module_name
                    existing_lesson.lesson_order = lesson_data["lesson_order"]
                    existing_lesson.explanation = lesson_data["explanation"]
                    existing_lesson.code_example = lesson_data["code_example"]
                    existing_lesson.practical_exercise = lesson_data["practical_exercise"]
                    existing_lesson.quiz = lesson_data["quiz"]
                    existing_lesson.mini_project = lesson_data["mini_project"]

                    updated += 1
                    print(f"Updated: Career {career_id} - {lesson_data['title']}")

                else:
                    lesson = LearningLesson(
                        career_id=career_id,
                        module_name=module_name,
                        title=lesson_data["title"],
                        lesson_order=lesson_data["lesson_order"],
                        explanation=lesson_data["explanation"],
                        code_example=lesson_data["code_example"],
                        practical_exercise=lesson_data["practical_exercise"],
                        quiz=lesson_data["quiz"],
                        mini_project=lesson_data["mini_project"]
                    )

                    db.add(lesson)
                    added += 1
                    print(f"Added: Career {career_id} - {lesson_data['title']}")

        db.commit()

        print("\nAll learning content processed successfully!")
        print(f"New lessons added: {added}")
        print(f"Existing lessons updated: {updated}")
        print(f"Lessons skipped: {skipped}")
        print(
            "Total lessons in content bank:",
            sum(len(m["lessons"]) for m in all_learning_content)
        )

    except Exception as error:
        db.rollback()
        print("Error:", error)

    finally:
        db.close()


if __name__ == "__main__":
    seed_learning_content()
