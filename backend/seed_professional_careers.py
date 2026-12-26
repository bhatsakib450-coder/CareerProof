
from sqlalchemy.orm import Session

from database import engine, Base
from models import ProfessionalCareer, ProfessionalSkill


professional_careers = [

    # 1. Full Stack Developer
    {
        "career_name": "Full Stack Developer",
        "description": "Develops frontend and backend parts of web applications.",
        "skills": [
            {"name": "HTML", "level": "Intermediate", "topics": ["Semantic HTML", "Forms", "Accessibility"]},
            {"name": "CSS", "level": "Intermediate", "topics": ["Selectors", "Flexbox", "Grid", "Responsive Design"]},
            {"name": "JavaScript", "level": "Advanced", "topics": ["Variables", "Functions", "DOM", "Events", "Async JavaScript"]},
            {"name": "React", "level": "Intermediate", "topics": ["Components", "Props", "State", "Hooks", "API Integration"]},
            {"name": "Python", "level": "Intermediate", "topics": ["Data Types", "Functions", "OOP", "Exception Handling"]},
            {"name": "Backend Development", "level": "Intermediate", "topics": ["REST APIs", "HTTP", "Authentication", "Validation"]},
            {"name": "Database", "level": "Intermediate", "topics": ["SQL", "Database Design", "Relationships", "CRUD"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    },

    # 2. Frontend Developer
    {
        "career_name": "Frontend Developer",
        "description": "Develops the user interface and interactive parts of web applications.",
        "skills": [
            {"name": "HTML", "level": "Advanced", "topics": ["Semantic HTML", "Forms", "Accessibility", "SEO Basics"]},
            {"name": "CSS", "level": "Advanced", "topics": ["Selectors", "Flexbox", "Grid", "Responsive Design", "Animations"]},
            {"name": "JavaScript", "level": "Advanced", "topics": ["Variables", "Functions", "DOM", "Events", "ES6", "Async JavaScript"]},
            {"name": "React", "level": "Intermediate", "topics": ["Components", "Props", "State", "Hooks", "Routing"]},
            {"name": "Responsive Web Design", "level": "Intermediate", "topics": ["Media Queries", "Mobile First Design", "Flexible Layouts"]},
            {"name": "API Integration", "level": "Intermediate", "topics": ["REST APIs", "Fetch API", "JSON", "Error Handling"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    },

    # 3. Backend Developer
    {
        "career_name": "Backend Developer",
        "description": "Develops server-side logic, APIs, databases and application security.",
        "skills": [
            {"name": "Python", "level": "Advanced", "topics": ["Data Types", "Functions", "OOP", "Exception Handling", "Modules"]},
            {"name": "FastAPI", "level": "Intermediate", "topics": ["Routes", "Request Handling", "Pydantic", "Dependencies"]},
            {"name": "REST API Development", "level": "Advanced", "topics": ["HTTP Methods", "Status Codes", "JSON", "CRUD Operations"]},
            {"name": "Database and SQL", "level": "Intermediate", "topics": ["SQL Queries", "Joins", "Relationships", "Database Design"]},
            {"name": "Authentication and Security", "level": "Intermediate", "topics": ["JWT", "Password Hashing", "Authorization", "Input Validation"]},
            {"name": "ORM and SQLAlchemy", "level": "Intermediate", "topics": ["Models", "Sessions", "Queries", "Database Relationships"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    },

    # 4. Data Analyst
    {
        "career_name": "Data Analyst",
        "description": "Collects, cleans, analyzes and visualizes data to support better decisions.",
        "skills": [
            {"name": "Excel", "level": "Intermediate", "topics": ["Formulas", "Functions", "Pivot Tables", "Data Cleaning"]},
            {"name": "SQL", "level": "Advanced", "topics": ["SELECT Queries", "Joins", "GROUP BY", "Subqueries", "Aggregations"]},
            {"name": "Python", "level": "Intermediate", "topics": ["Data Types", "Functions", "Pandas", "NumPy"]},
            {"name": "Statistics", "level": "Intermediate", "topics": ["Mean", "Median", "Mode", "Probability", "Correlation"]},
            {"name": "Data Visualization", "level": "Intermediate", "topics": ["Charts", "Graphs", "Matplotlib", "Seaborn"]},
            {"name": "Power BI", "level": "Intermediate", "topics": ["Dashboards", "Reports", "Data Modeling", "DAX Basics"]},
            {"name": "Data Cleaning", "level": "Intermediate", "topics": ["Missing Values", "Duplicates", "Data Formatting", "Data Transformation"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    },

    # 5. AI / ML Engineer
    {
        "career_name": "AI / ML Engineer",
        "description": "Builds intelligent applications using machine learning, data analysis and AI techniques.",
        "skills": [
            {"name": "Python", "level": "Advanced", "topics": ["Data Types", "Functions", "OOP", "Libraries", "Exception Handling"]},
            {"name": "Mathematics and Statistics", "level": "Intermediate", "topics": ["Linear Algebra Basics", "Probability", "Mean", "Variance", "Standard Deviation"]},
            {"name": "NumPy and Pandas", "level": "Intermediate", "topics": ["Arrays", "DataFrames", "Data Manipulation", "Data Analysis"]},
            {"name": "Machine Learning", "level": "Intermediate", "topics": ["Supervised Learning", "Unsupervised Learning", "Classification", "Regression"]},
            {"name": "Data Preprocessing", "level": "Intermediate", "topics": ["Missing Values", "Encoding", "Feature Scaling", "Train-Test Split"]},
            {"name": "Model Evaluation", "level": "Intermediate", "topics": ["Accuracy", "Precision", "Recall", "F1 Score", "Confusion Matrix"]},
            {"name": "Deep Learning Basics", "level": "Basic", "topics": ["Neural Networks", "Perceptron", "Activation Functions", "Training Basics"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    },

    # 6. Software Engineer
    {
        "career_name": "Software Engineer",
        "description": "Designs, develops, tests and maintains reliable software applications.",
        "skills": [
            {"name": "Programming Fundamentals", "level": "Advanced", "topics": ["Variables", "Data Types", "Loops", "Functions", "Problem Solving"]},
            {"name": "Python or Java", "level": "Intermediate", "topics": ["OOP", "Classes", "Objects", "Exception Handling"]},
            {"name": "Data Structures and Algorithms", "level": "Intermediate", "topics": ["Arrays", "Strings", "Lists", "Searching", "Sorting"]},
            {"name": "Object-Oriented Programming", "level": "Intermediate", "topics": ["Encapsulation", "Inheritance", "Polymorphism", "Abstraction"]},
            {"name": "Database and SQL", "level": "Intermediate", "topics": ["SQL Queries", "Joins", "Relationships", "CRUD Operations"]},
            {"name": "Software Development Lifecycle", "level": "Basic", "topics": ["Requirements", "Design", "Development", "Testing", "Maintenance"]},
            {"name": "Software Testing and Debugging", "level": "Intermediate", "topics": ["Unit Testing", "Debugging", "Error Handling", "Test Cases"]},
            {"name": "Git and GitHub", "level": "Basic", "topics": ["Git Basics", "Commits", "Branches", "GitHub"]}
        ]
    }
]


def seed_professional_careers():
    Base.metadata.create_all(bind=engine)

    with Session(engine) as db:
        for career_data in professional_careers:

            career = db.query(ProfessionalCareer).filter(
                ProfessionalCareer.career_name == career_data["career_name"]
            ).first()

            if not career:
                career = ProfessionalCareer(
                    career_name=career_data["career_name"],
                    description=career_data["description"]
                )
                db.add(career)
                db.flush()
                print(f"Career created: {career.career_name}")
            else:
                career.description = career_data["description"]
                print(f"Career already exists: {career.career_name}")

            for item in career_data["skills"]:
                skill = db.query(ProfessionalSkill).filter(
                    ProfessionalSkill.career_id == career.id,
                    ProfessionalSkill.skill_name == item["name"]
                ).first()

                if not skill:
                    skill = ProfessionalSkill(
                        career_id=career.id,
                        skill_name=item["name"],
                        required_level=item["level"],
                        topics=item["topics"]
                    )
                    db.add(skill)
                    print(f"  Added: {item['name']}")
                else:
                    skill.required_level = item["level"]
                    skill.topics = item["topics"]
                    print(f"  Updated: {item['name']}")

        db.commit()
        print("\nProfessional career data saved successfully.")


if __name__ == "__main__":
    try:
        seed_professional_careers()
    except Exception as error:
        print("\nError while saving professional career data:")
        print(error)
