from learning_content import FRONTEND_LEARNING_CONTENT
from additional_learning_content import ADDITIONAL_LEARNING_CONTENT
from extra_learning_content import EXTRA_LEARNING_CONTENT

all_content = (
    FRONTEND_LEARNING_CONTENT
    + ADDITIONAL_LEARNING_CONTENT
    + EXTRA_LEARNING_CONTENT
)

seen = {}
duplicates = []

for module in all_content:
    career_id = module["career_id"]
    module_name = module["module_name"]

    for lesson in module["lessons"]:
        title = lesson["title"].strip().lower()
        key = (career_id, title)

        if key in seen:
            duplicates.append(
                (
                    career_id,
                    lesson["title"],
                    seen[key],
                    module_name
                )
            )
        else:
            seen[key] = module_name

print("\n========== DUPLICATE LESSON REPORT ==========")

for career_id, title, first_module, repeated_module in duplicates:
    print(f"\nCareer ID: {career_id}")
    print(f"Lesson: {title}")
    print(f"First Module: {first_module}")
    print(f"Repeated Module: {repeated_module}")

print("\nTotal duplicate entries:", len(duplicates))
print("=============================================")