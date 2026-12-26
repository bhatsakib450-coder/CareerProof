def make_lesson(title, order, explanation, code, exercise, questions, project):
    return {
        "title": title,
        "lesson_order": order,
        "explanation": explanation,
        "code_example": code,
        "practical_exercise": exercise,
        "quiz": [
            {"question": q[0], "options": q[1], "answer": q[2]}
            for q in questions
        ],
        "mini_project": project
    }


def lesson(module, title, order, explanation, code, exercise, questions, project):
    return {
        "module_name": module,
        "lessons": [
            make_lesson(title, order, explanation, code, exercise, questions, project)
        ]
    }


ADDITIONAL_LEARNING_CONTENT = [

# =====================================================
# CAREER ID 1: FULL STACK DEVELOPMENT
# =====================================================

{
    "career_id": 1,
    "module_name": "Full Stack Fundamentals",
    "lessons": [
        make_lesson("Introduction to Full Stack Development", 1,
        "Full Stack Development combines frontend, backend and database development to build complete web applications.",
        """Frontend: HTML, CSS, JavaScript
Backend: Python / Node.js
Database: PostgreSQL""",
        "Identify frontend, backend and database parts of a web application.",
        [
            ("What does full stack development combine?", ["Frontend and backend", "Only CSS", "Only databases"], "Frontend and backend"),
            ("Which part stores application data?", ["Database", "CSS", "HTML"], "Database")
        ],
        "Plan a full stack student management application."),

        make_lesson("Client Server Architecture", 2,
        "A client sends requests to a server. The server processes requests and returns responses. HTTP is commonly used for communication.",
        """GET /students
POST /students
200 OK""",
        "Draw a simple client-server request and response flow.",
        [
            ("Who sends a request?", ["Client", "Database only", "CSS"], "Client"),
            ("Which protocol is commonly used for web communication?", ["HTTP", "FTP only", "SMTP only"], "HTTP")
        ],
        "Create a diagram showing browser, backend and database communication."),

        make_lesson("Frontend and Backend Roles", 3,
        "Frontend handles the user interface. Backend manages business logic, authentication and data processing.",
        """// Frontend
const message = "Welcome";

// Backend example
def welcome():
    return {"message": "Welcome"}""",
        "Write three responsibilities of frontend and backend development.",
        [
            ("Which part displays buttons and forms?", ["Frontend", "Backend", "Database"], "Frontend"),
            ("Which part handles business logic?", ["Backend", "HTML", "CSS"], "Backend")
        ],
        "Prepare a feature list for a simple online registration system."),

        make_lesson("Development Tools and Workflow", 4,
        "Developers use code editors, terminals, version control and browsers to build and test applications.",
        """git init
git status
npm run dev""",
        "Identify the purpose of VS Code, Git and a browser.",
        [
            ("Which tool is commonly used to edit code?", ["VS Code", "Calculator", "Media Player"], "VS Code"),
            ("Which tool tracks code changes?", ["Git", "Paint", "Notepad only"], "Git")
        ],
        "Set up a basic project folder with frontend and backend directories."),

        make_lesson("Planning a Full Stack Application", 5,
        "Application planning identifies users, features, data requirements and technology choices before development begins.",
        """Users:
- Admin
- Student

Features:
- Register
- Login
- View dashboard""",
        "Write five features for a student management application.",
        [
            ("What is the first step in application planning?", ["Identify requirements", "Delete database", "Deploy immediately"], "Identify requirements"),
            ("Why define users?", ["To understand permissions and needs", "To change CSS", "To remove testing"], "To understand permissions and needs")
        ],
        "Prepare a simple requirement document for a student portal.")
    ]
},

{
    "career_id": 1,
    "module_name": "Frontend Development",
    "lessons": [
        make_lesson("HTML Structure", 1,
        "HTML provides the structure of a web page using elements such as headings, paragraphs, sections and forms.",
        """<!DOCTYPE html>
<html>
<body>
<h1>Student Portal</h1>
<p>Welcome</p>
</body>
</html>""",
        "Create a page with a heading, paragraph and section.",
        [
            ("What does HTML provide?", ["Page structure", "Database storage", "Server hosting"], "Page structure"),
            ("Which tag creates a heading?", ["h1", "table", "input"], "h1")
        ],
        "Create the HTML structure of a student dashboard."),

        make_lesson("CSS Layout and Styling", 2,
        "CSS controls colours, spacing, typography and page layouts.",
        """.card {
    padding: 20px;
    background: white;
    border-radius: 8px;
}""",
        "Style a card using padding, background and border radius.",
        [
            ("Which property adds inner spacing?", ["padding", "margin", "display"], "padding"),
            ("Which property rounds corners?", ["border-radius", "font-size", "width"], "border-radius")
        ],
        "Design a styled dashboard card."),

        make_lesson("JavaScript Interaction", 3,
        "JavaScript adds dynamic behaviour such as click events, calculations and form validation.",
        """document.querySelector("button")
.addEventListener("click", () => {
    alert("Welcome!");
});""",
        "Create a button that displays a message when clicked.",
        [
            ("Which language adds browser interaction?", ["JavaScript", "SQL", "CSS"], "JavaScript"),
            ("Which event detects a click?", ["click", "loadCSS", "style"], "click")
        ],
        "Create an interactive welcome page."),

        make_lesson("React Components", 4,
        "React organizes interfaces into reusable components. Props pass data and state manages changing values.",
        """function Card({ title }) {
    return <h2>{title}</h2>;
}""",
        "Create a reusable React card component.",
        [
            ("What are components?", ["Reusable UI parts", "Database tables", "Server ports"], "Reusable UI parts"),
            ("What passes data to child components?", ["Props", "CSS", "SQL"], "Props")
        ],
        "Build a dashboard using reusable React cards."),

        make_lesson("Frontend API Integration", 5,
        "Frontend applications communicate with backend APIs using fetch or libraries such as Axios.",
        """async function loadStudents() {
    const response = await fetch("/students");
    const data = await response.json();
    console.log(data);
}""",
        "Write a function that fetches student data from an API.",
        [
            ("Which function can request API data?", ["fetch()", "alertCSS()", "gitPush()"], "fetch()"),
            ("Which method reads JSON response data?", ["json()", "style()", "commit()"], "json()")
        ],
        "Build a React component that displays students received from an API.")
    ]
},

{
    "career_id": 1,
    "module_name": "Backend and APIs",
    "lessons": [
        make_lesson("Introduction to Backend Development", 1,
        "Backend development handles server logic, user requests, authentication and communication with databases.",
        """from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello"}""",
        "Create a basic FastAPI route.",
        [
            ("What does backend handle?", ["Server logic", "Only colours", "Page fonts"], "Server logic"),
            ("Which framework is used in the example?", ["FastAPI", "React", "Bootstrap"], "FastAPI")
        ],
        "Create a basic API with a welcome endpoint."),

        make_lesson("REST API Methods", 2,
        "REST APIs use HTTP methods. GET reads data, POST creates data, PUT updates data and DELETE removes data.",
        """GET /users
POST /users
PUT /users/1
DELETE /users/1""",
        "Identify the correct HTTP method for four common operations.",
        [
            ("Which method creates a resource?", ["POST", "GET", "DELETE"], "POST"),
            ("Which method retrieves data?", ["GET", "PUT", "PATCH"], "GET")
        ],
        "Plan CRUD API routes for a student application."),

        make_lesson("Request and Response Handling", 3,
        "An API receives request data, validates it, processes it and sends a response with a status code.",
        """from fastapi import FastAPI
app = FastAPI()

@app.get("/status")
def status():
    return {"status": "active"}""",
        "Create an endpoint returning a JSON status response.",
        [
            ("What does JSON represent?", ["Structured data format", "CSS layout", "Database engine"], "Structured data format"),
            ("What does status code 200 indicate?", ["Success", "Not found", "Server error"], "Success")
        ],
        "Build an API that returns application status and information."),

        make_lesson("Backend Validation", 4,
        "Validation checks incoming data before processing. It helps prevent missing or invalid information.",
        """from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int""",
        "Create a data model with name and age fields.",
        [
            ("Why is validation important?", ["To check input correctness", "To style pages", "To create images"], "To check input correctness"),
            ("Which library is used in the example?", ["Pydantic", "React", "NumPy"], "Pydantic")
        ],
        "Create a validated student registration request model."),

        make_lesson("Authentication and Authorization", 5,
        "Authentication verifies identity. Authorization determines which resources an authenticated user may access.",
        """if user_is_authenticated:
    print("Access allowed")
else:
    print("Please login")""",
        "Explain the difference between authentication and authorization.",
        [
            ("What verifies a user's identity?", ["Authentication", "Styling", "Deployment"], "Authentication"),
            ("What determines access permissions?", ["Authorization", "HTML", "CSS"], "Authorization")
        ],
        "Design a login and role-based access workflow.")
    ]
},

{
    "career_id": 1,
    "module_name": "Database and Integration",
    "lessons": [
        make_lesson("Introduction to Databases", 1,
        "Databases store application information. Relational databases organize data into tables with rows and columns.",
        """CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);""",
        "Design a student table with an ID, name and email.",
        [
            ("What is a database used for?", ["Storing data", "Styling buttons", "Editing videos"], "Storing data"),
            ("What is a table made of?", ["Rows and columns", "Slides", "Images only"], "Rows and columns")
        ],
        "Design database tables for students and courses."),

        make_lesson("SQL CRUD Operations", 2,
        "SQL commands insert, read, update and delete database records.",
        """INSERT INTO students(name) VALUES ('Aman');
SELECT * FROM students;
UPDATE students SET name='Ali' WHERE id=1;
DELETE FROM students WHERE id=1;""",
        "Write SQL statements for the four CRUD operations.",
        [
            ("Which SQL command reads records?", ["SELECT", "DELETE", "DROP"], "SELECT"),
            ("Which SQL command adds records?", ["INSERT", "UPDATE", "ALTER"], "INSERT")
        ],
        "Create a small SQL student records exercise."),

        make_lesson("Database Relationships", 3,
        "Relationships connect tables. Primary keys identify records and foreign keys refer to records in another table.",
        """CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100)
);

CREATE TABLE enrollments (
    course_id INT REFERENCES courses(id)
);""",
        "Identify a primary key and foreign key in a two-table design.",
        [
            ("What uniquely identifies a table row?", ["Primary key", "CSS class", "Index page"], "Primary key"),
            ("What connects related tables?", ["Foreign key", "HTML tag", "Media query"], "Foreign key")
        ],
        "Design a student-course relationship."),

        make_lesson("Connecting Backend to Database", 4,
        "A backend uses a database driver or ORM to communicate with the database. SQLAlchemy is a popular Python ORM.",
        """from sqlalchemy import create_engine

engine = create_engine(DATABASE_URL)
connection = engine.connect()""",
        "Identify the role of a database connection string.",
        [
            ("What does ORM stand for?", ["Object Relational Mapper", "Online Request Method", "Object Response Mode"], "Object Relational Mapper"),
            ("Which ORM is shown?", ["SQLAlchemy", "React", "HTML"], "SQLAlchemy")
        ],
        "Plan a backend database connection for a student portal."),

        make_lesson("Full Stack Data Flow", 5,
        "A complete application sends user input from frontend to backend, validates it, stores it in a database and returns a response.",
        """Frontend -> API -> Backend
Backend -> Database
Database -> Backend -> Frontend""",
        "Describe how a registration form saves a student record.",
        [
            ("Which component processes API requests?", ["Backend", "CSS", "Browser theme"], "Backend"),
            ("Where is persistent application data stored?", ["Database", "Button", "HTML heading"], "Database")
        ],
        "Plan an end-to-end student registration workflow.")
    ]
},

{
    "career_id": 1,
    "module_name": "Full Stack Deployment and Projects",
    "lessons": [
        make_lesson("Testing Full Stack Applications", 1,
        "Testing checks whether application components work correctly. Unit tests examine small parts and integration tests examine connected components.",
        """def add(a, b):
    return a + b

assert add(2, 3) == 5""",
        "Write a simple test for a function.",
        [
            ("What does a unit test examine?", ["Small code unit", "Entire internet", "CSS colour only"], "Small code unit"),
            ("What do integration tests check?", ["Connected components", "Font size", "Image format"], "Connected components")
        ],
        "Prepare a small testing checklist for a full stack application."),

        make_lesson("Error Handling and Debugging", 2,
        "Error handling manages unexpected situations. Debugging identifies and fixes problems in an application.",
        """try:
    value = int("25")
except ValueError:
    print("Invalid number")""",
        "Write a Python try-except example.",
        [
            ("Why is error handling useful?", ["Manage failures safely", "Delete all data", "Change CSS"], "Manage failures safely"),
            ("What is debugging?", ["Finding and fixing errors", "Creating tables", "Writing documentation only"], "Finding and fixing errors")
        ],
        "Create a checklist for debugging a failed API request."),

        make_lesson("Environment Variables and Security", 3,
        "Environment variables keep configuration outside source code. Secrets such as database passwords should not be committed to public repositories.",
        """import os
DATABASE_URL = os.getenv("DATABASE_URL")""",
        "Explain why database credentials should not be hardcoded.",
        [
            ("Where should secrets be stored?", [".env or secure secret storage", "Public README", "HTML comments"], ".env or secure secret storage"),
            ("What does os.getenv read?", ["Environment variables", "CSS selectors", "Images"], "Environment variables")
        ],
        "Prepare a secure configuration checklist for an application."),

        make_lesson("Application Deployment", 4,
        "Deployment makes an application available on a server or hosting platform. Configuration, database access and environment variables must be checked.",
        """# Example production command
uvicorn main:app --host 0.0.0.0 --port 8000""",
        "List the steps required before deploying a backend.",
        [
            ("What does deployment do?", ["Makes an app available", "Deletes source code", "Changes programming language"], "Makes an app available"),
            ("Why configure environment variables?", ["Set deployment configuration", "Style HTML", "Create icons"], "Set deployment configuration")
        ],
        "Prepare a deployment checklist for a full stack project."),

        make_lesson("Final Full Stack Project", 5,
        "A full stack project combines frontend, backend, database, authentication and deployment into one working application.",
        """Frontend: React
Backend: FastAPI
Database: PostgreSQL
Authentication: JWT""",
        "Plan the frontend, backend and database components of your final project.",
        [
            ("Which database is listed in the example?", ["PostgreSQL", "Photoshop", "Browser"], "PostgreSQL"),
            ("What does JWT commonly support?", ["Token-based authentication", "CSS animations", "Image editing"], "Token-based authentication")
        ],
        "Build a student management application with login, CRUD operations and database storage.")
    ]
},

# =====================================================
# CAREER ID 3: BACKEND DEVELOPMENT
# =====================================================

{
    "career_id": 3,
    "module_name": "Backend Fundamentals",
    "lessons": [
        make_lesson("Introduction to Backend Development", 1,
        "Backend development manages server-side logic, APIs, authentication and data processing.",
        """def home():
    return {"message": "Backend is running"}""",
        "Write a simple backend function that returns a message.",
        [
            ("Where does backend logic run?", ["Server", "CSS file", "Image editor"], "Server"),
            ("What does backend manage?", ["Business logic", "Only colours", "Font styles"], "Business logic")
        ],
        "Plan a simple backend service."),

        make_lesson("Python for Backend", 2,
        "Python is widely used for backend development because of its readable syntax and frameworks.",
        """def greet(name):
    return f"Hello {name}"

print(greet("Student"))""",
        "Write a Python function that accepts a user's name.",
        [
            ("Which language is used in the example?", ["Python", "CSS", "SQL"], "Python"),
            ("What does return do?", ["Sends a result back", "Deletes a function", "Styles text"], "Sends a result back")
        ],
        "Create a small Python utility for user greetings."),

        make_lesson("HTTP and Request Lifecycle", 3,
        "HTTP defines how clients and servers communicate through requests and responses.",
        """Request: GET /products
Response: 200 OK""",
        "Explain what happens when a browser requests a page.",
        [
            ("What does HTTP define?", ["Web communication", "Database schema", "Page colour"], "Web communication"),
            ("What does 404 mean?", ["Not found", "Success", "Created"], "Not found")
        ],
        "Document the lifecycle of a product API request."),

        make_lesson("Backend Frameworks", 4,
        "Frameworks provide reusable tools for routes, validation, middleware and application organization.",
        """from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"hello": "world"}""",
        "Create one route using FastAPI.",
        [
            ("Which framework is shown?", ["FastAPI", "React", "Tailwind"], "FastAPI"),
            ("What is a route?", ["An API path and handler", "A CSS colour", "A database backup"], "An API path and handler")
        ],
        "Create a small API with home and health routes."),

        make_lesson("Backend Project Structure", 5,
        "A structured backend separates routes, models, schemas, services and database configuration.",
        """project/
  main.py
  routes/
  models/
  schemas/
  services/
  database.py""",
        "Organize a sample backend into separate folders.",
        [
            ("Where are database models commonly defined?", ["models", "images", "styles"], "models"),
            ("Why separate backend files?", ["Maintainability", "To increase duplication", "To remove APIs"], "Maintainability")
        ],
        "Design a clean backend folder structure.")
    ]
},

{
    "career_id": 3,
    "module_name": "API Development",
    "lessons": [
        make_lesson("Creating API Routes", 1,
        "API routes connect HTTP paths to functions that process requests.",
        """@app.get("/users")
def get_users():
    return [{"name": "Aman"}]""",
        "Create a GET route for products.",
        [
            ("What does GET commonly do?", ["Read data", "Delete data", "Style pages"], "Read data"),
            ("What handles a route?", ["Endpoint function", "CSS file", "Image"], "Endpoint function")
        ],
        "Build a simple products listing endpoint."),

        make_lesson("POST and Request Bodies", 2,
        "POST requests send data to a server, commonly to create a new resource.",
        """@app.post("/users")
def create_user(user: dict):
    return {"saved": user}""",
        "Create a POST route that receives a user object.",
        [
            ("Which method commonly creates data?", ["POST", "GET", "HEAD"], "POST"),
            ("What does a request body contain?", ["Submitted data", "Only page styles", "Browser theme"], "Submitted data")
        ],
        "Create an API endpoint for student registration."),

        make_lesson("PUT and DELETE Operations", 3,
        "PUT updates an existing resource. DELETE removes a resource.",
        """@app.put("/users/1")
def update_user():
    return {"message": "Updated"}

@app.delete("/users/1")
def delete_user():
    return {"message": "Deleted"}""",
        "Plan routes for updating and deleting a record.",
        [
            ("Which method updates a resource?", ["PUT", "GET", "POST only"], "PUT"),
            ("Which method removes a resource?", ["DELETE", "PATCH only", "OPTIONS"], "DELETE")
        ],
        "Create CRUD endpoint designs for a task manager."),

        make_lesson("API Status Codes", 4,
        "HTTP status codes communicate the result of a request. Common examples include 200, 201, 400, 401, 404 and 500.",
        """200 OK
201 Created
400 Bad Request
401 Unauthorized
404 Not Found
500 Internal Server Error""",
        "Match common API situations to their status codes.",
        [
            ("Which code means Created?", ["201", "404", "500"], "201"),
            ("Which code means Unauthorized?", ["401", "200", "201"], "401")
        ],
        "Create a status code reference sheet for an API."),

        make_lesson("API Documentation", 5,
        "API documentation explains endpoints, request parameters, data formats and responses. OpenAPI and Swagger UI help developers test APIs.",
        """GET /students
POST /students

Response:
{
  "message": "Success"
}""",
        "Document two endpoints with methods and response examples.",
        [
            ("What does API documentation describe?", ["Endpoints and data", "Only colours", "Operating system settings"], "Endpoints and data"),
            ("What can Swagger UI do?", ["Test APIs", "Edit photos", "Compile CSS"], "Test APIs")
        ],
        "Prepare documentation for a student API.")
    ]
},

{
    "career_id": 3,
    "module_name": "Database and ORM",
    "lessons": [
        make_lesson("Database Concepts", 1,
        "Databases store organized application data. Relational databases use tables and relationships.",
        """CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);""",
        "Create a basic users table design.",
        [
            ("What stores persistent data?", ["Database", "CSS", "HTML"], "Database"),
            ("What does a relational database use?", ["Tables", "Slides", "Audio files"], "Tables")
        ],
        "Design a database for a simple user system."),

        make_lesson("SQL Queries", 2,
        "SQL retrieves and changes relational data using SELECT, INSERT, UPDATE and DELETE.",
        """SELECT * FROM users;
INSERT INTO users(name) VALUES ('Aman');""",
        "Write a query to retrieve all users and insert one user.",
        [
            ("Which command retrieves data?", ["SELECT", "DROP", "DELETE"], "SELECT"),
            ("Which command adds a record?", ["INSERT", "SELECT", "ALTER"], "INSERT")
        ],
        "Create a small SQL practice script."),

        make_lesson("SQLAlchemy ORM", 3,
        "SQLAlchemy ORM maps Python classes to database tables and objects to database records.",
        """from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)""",
        "Identify the table name and columns in an ORM model.",
        [
            ("What does ORM map?", ["Objects to relational tables", "CSS to images", "URLs to colours"], "Objects to relational tables"),
            ("Which field creates a primary key?", ["primary_key=True", "font=True", "route=True"], "primary_key=True")
        ],
        "Design a SQLAlchemy model for products."),

        make_lesson("Database Sessions and Transactions", 4,
        "A database session manages operations. Transactions should be committed on success and rolled back after errors.",
        """try:
    db.add(record)
    db.commit()
except Exception:
    db.rollback()""",
        "Explain when commit and rollback are used.",
        [
            ("What does commit do?", ["Saves transaction changes", "Deletes a table", "Starts CSS"], "Saves transaction changes"),
            ("What does rollback do?", ["Reverses uncommitted changes", "Publishes code", "Creates a route"], "Reverses uncommitted changes")
        ],
        "Write a safe database transaction workflow."),

        make_lesson("Relationships and Constraints", 5,
        "Database constraints protect data integrity. Foreign keys and relationships connect records across tables.",
        """class Enrollment(Base):
    __tablename__ = "enrollments"
    student_id = Column(Integer, ForeignKey("students.id"))""",
        "Design a foreign key connecting enrollments to students.",
        [
            ("What protects relational integrity?", ["Foreign key", "CSS selector", "HTML form"], "Foreign key"),
            ("What does a unique constraint prevent?", ["Duplicate values", "API requests", "Page reloads"], "Duplicate values")
        ],
        "Design student, course and enrollment relationships.")
    ]
},

{
    "career_id": 3,
    "module_name": "Authentication and Security",
    "lessons": [
        make_lesson("Authentication Basics", 1,
        "Authentication verifies the identity of a user before allowing access to protected resources.",
        """if valid_credentials:
    print("Login successful")""",
        "Describe a simple login verification process.",
        [
            ("What does authentication verify?", ["Identity", "Screen size", "Database colour"], "Identity"),
            ("What normally protects a login?", ["Credentials", "CSS", "Images"], "Credentials")
        ],
        "Plan a secure user login flow."),

        make_lesson("Password Hashing", 2,
        "Passwords should be stored as secure hashes rather than plain text. A suitable password hashing algorithm makes recovery of the original password difficult.",
        """# Conceptual example
hashed_password = hash_password(password)
verify_password(password, hashed_password)""",
        "Explain why plain-text password storage is unsafe.",
        [
            ("Should passwords be stored in plain text?", ["No", "Yes", "Only in logs"], "No"),
            ("What is password hashing?", ["One-way password transformation", "CSS formatting", "File compression only"], "One-way password transformation")
        ],
        "Design a secure password storage workflow."),

        make_lesson("JWT Authentication", 3,
        "JSON Web Tokens can represent signed claims and support token-based authentication between a client and server.",
        """Authorization: Bearer ACCESS_TOKEN""",
        "Explain where a client sends a bearer token.",
        [
            ("What does JWT stand for?", ["JSON Web Token", "Java Web Table", "Joined Web Transfer"], "JSON Web Token"),
            ("Where is a bearer token commonly sent?", ["Authorization header", "CSS file", "Image alt text"], "Authorization header")
        ],
        "Design a token-based login and protected route flow."),

        make_lesson("Authorization and Roles", 4,
        "Authorization checks what an authenticated user is permitted to do. Role-based access can distinguish administrators and ordinary users.",
        """if user.role == "admin":
    allow_manage_users()
else:
    deny_access()""",
        "Define permissions for an admin and a regular user.",
        [
            ("What controls access permissions?", ["Authorization", "HTML", "Typography"], "Authorization"),
            ("What is RBAC?", ["Role-Based Access Control", "Remote Browser Access Code", "Random Backend API Call"], "Role-Based Access Control")
        ],
        "Design admin and student permissions for an application."),

        make_lesson("Web Security Fundamentals", 5,
        "Backend security includes input validation, safe authentication, access control, secure configuration and careful error handling.",
        """# Validate input before processing
if not username:
    raise ValueError("Username required")""",
        "List five security checks for a registration API.",
        [
            ("Why validate user input?", ["Reduce invalid and unsafe data", "Change font size", "Increase image quality"], "Reduce invalid and unsafe data"),
            ("Should secret keys be public?", ["No", "Yes", "In HTML comments"], "No")
        ],
        "Prepare a security checklist for a login API.")
    ]
},

{
    "career_id": 3,
    "module_name": "Backend Testing and Deployment",
    "lessons": [
        make_lesson("Unit Testing", 1,
        "Unit testing verifies small individual functions or components.",
        """def multiply(a, b):
    return a * b

assert multiply(2, 3) == 6""",
        "Write a test for a multiplication function.",
        [
            ("What does unit testing verify?", ["Individual units", "Entire network", "Only page layout"], "Individual units"),
            ("Which statement can check an expected result?", ["assert", "style", "import CSS"], "assert")
        ],
        "Create unit tests for simple utility functions."),

        make_lesson("API Integration Testing", 2,
        "Integration tests verify communication between connected components such as routes, services and databases.",
        """def test_status():
    result = {"status": "active"}
    assert result["status"] == "active" """,
        "Plan tests for a registration API and database save.",
        [
            ("What does integration testing examine?", ["Component interaction", "Font size only", "Image colour"], "Component interaction"),
            ("What should a registration test verify?", ["Successful record creation", "Button colour", "Screen brightness"], "Successful record creation")
        ],
        "Prepare an integration test plan for a user API."),

        make_lesson("Logging and Monitoring", 3,
        "Logs record application events and errors. Monitoring helps identify failures and performance problems.",
        """import logging
logging.basicConfig(level=logging.INFO)
logging.info("Application started")""",
        "Write an informational log message.",
        [
            ("What do logs record?", ["Application events", "CSS colours", "Screen sizes"], "Application events"),
            ("Why monitor a server?", ["Detect problems", "Delete all routes", "Change fonts"], "Detect problems")
        ],
        "Create a basic backend logging plan."),

        make_lesson("Backend Deployment", 4,
        "Deployment runs a backend in a production environment. Developers configure environment variables, server processes and database connectivity.",
        """uvicorn main:app --host 0.0.0.0 --port 8000""",
        "List checks needed before launching a backend.",
        [
            ("What is production deployment?", ["Making an application available", "Writing a local comment", "Changing a variable name"], "Making an application available"),
            ("Why configure the production database?", ["Enable persistent data access", "Style the frontend", "Create icons"], "Enable persistent data access")
        ],
        "Prepare a backend deployment checklist."),

        make_lesson("Final Backend Project", 5,
        "A backend project combines APIs, data models, database access, authentication, validation and testing.",
        """FastAPI
SQLAlchemy
PostgreSQL
JWT""",
        "Plan the routes, models and security requirements for a backend.",
        [
            ("Which tool maps Python classes to database tables?", ["SQLAlchemy", "React", "CSS"], "SQLAlchemy"),
            ("Which component verifies API identity?", ["Authentication", "Media query", "HTML heading"], "Authentication")
        ],
        "Build a secure student management REST API.")
    ]
},

# =====================================================
# CAREER ID 4: DATA ANALYST
# =====================================================

{
    "career_id": 4,
    "module_name": "Data Analysis Fundamentals",
    "lessons": [
        make_lesson("Introduction to Data Analytics", 1,
        "Data analytics examines data to find patterns, answer questions and support decisions.",
        """import pandas as pd
data = pd.DataFrame({"sales": [100, 200, 150]})
print(data["sales"].mean())""",
        "Explain how sales data can support business decisions.",
        [
            ("What is data analytics used for?", ["Finding insights", "Styling web pages", "Writing operating systems"], "Finding insights"),
            ("What does mean calculate?", ["Average", "Largest value", "Text length"], "Average")
        ],
        "Prepare three questions that can be answered using sales data."),

        make_lesson("Types of Data", 2,
        "Data can be numerical or categorical. Numerical data represents quantities, while categorical data represents groups or labels.",
        """ages = [20, 22, 24]
departments = ["IT", "HR", "Sales"]""",
        "Classify age, salary, department and city as data types.",
        [
            ("Is salary numerical or categorical?", ["Numerical", "Categorical", "Image"], "Numerical"),
            ("Is department categorical or numerical?", ["Categorical", "Numerical", "Boolean only"], "Categorical")
        ],
        "Create a sample dataset with numerical and categorical columns."),

        make_lesson("Data Collection and Sources", 3,
        "Data may come from spreadsheets, databases, surveys, APIs and public datasets. Reliable sources improve analysis quality.",
        """import pandas as pd
df = pd.read_csv("sales.csv")
print(df.head())""",
        "Identify three sources of data for a business analysis.",
        [
            ("Which format can store tabular data?", ["CSV", "MP3", "PNG"], "CSV"),
            ("Which function reads a CSV using pandas?", ["read_csv()", "read_image()", "open_html()"], "read_csv()")
        ],
        "Collect or create a small sample sales dataset."),

        make_lesson("Data Cleaning", 4,
        "Data cleaning handles missing values, duplicates, inconsistent formats and incorrect records.",
        """df = df.drop_duplicates()
df = df.dropna()""",
        "Identify missing values and duplicate records in a sample table.",
        [
            ("What does drop_duplicates remove?", ["Duplicate rows", "All columns", "Charts"], "Duplicate rows"),
            ("What does dropna commonly remove?", ["Missing-value rows", "Valid names", "Column headings"], "Missing-value rows")
        ],
        "Clean a small student marks dataset."),

        make_lesson("Data Analysis Workflow", 5,
        "A typical workflow defines a question, collects data, cleans it, explores patterns and communicates findings.",
        """Question
   |
Collect Data
   |
Clean Data
   |
Analyze
   |
Report""",
        "Write the steps for analyzing monthly sales.",
        [
            ("What should analysis begin with?", ["A clear question", "A random chart", "Deleting data"], "A clear question"),
            ("What communicates findings?", ["Report", "CSS file", "Database password"], "Report")
        ],
        "Prepare a short analysis plan for monthly sales.")
    ]
},

{
    "career_id": 4,
    "module_name": "Python and Data Tools",
    "lessons": [
        make_lesson("Python Basics for Analysis", 1,
        "Python provides variables, lists, dictionaries, conditions and functions that help automate data tasks.",
        """values = [10, 20, 30]
total = sum(values)
print(total)""",
        "Create a list of five marks and calculate their total.",
        [
            ("Which function calculates a list total?", ["sum()", "countCSS()", "style()"], "sum()"),
            ("Which structure stores multiple ordered values?", ["List", "Boolean", "Function name"], "List")
        ],
        "Write a Python marks summary program."),

        make_lesson("NumPy Arrays", 2,
        "NumPy provides efficient numerical arrays and mathematical operations for scientific computing.",
        """import numpy as np
values = np.array([10, 20, 30])
print(values.mean())""",
        "Create a NumPy array and calculate its average.",
        [
            ("Which library provides numerical arrays?", ["NumPy", "React", "FastAPI"], "NumPy"),
            ("Which method calculates an array average?", ["mean()", "push()", "merge()"], "mean()")
        ],
        "Analyze a list of numerical scores using NumPy."),

        make_lesson("Pandas DataFrames", 3,
        "Pandas provides Series and DataFrames for reading, organizing, filtering and analyzing tabular data.",
        """import pandas as pd
df = pd.DataFrame({
    "name": ["Ali", "Sara"],
    "marks": [80, 90]
})
print(df.head())""",
        "Create a DataFrame containing student names and marks.",
        [
            ("Which structure represents tabular data?", ["DataFrame", "Component", "Route"], "DataFrame"),
            ("Which function previews first rows?", ["head()", "commit()", "render()"], "head()")
        ],
        "Build a student marks DataFrame and display its summary."),

        make_lesson("Filtering and Sorting Data", 4,
        "Pandas filters rows using conditions and sorts records by one or more columns.",
        """passed = df[df["marks"] >= 40]
sorted_df = df.sort_values("marks", ascending=False)""",
        "Filter students who passed and sort their marks.",
        [
            ("What does sort_values do?", ["Sort records", "Delete database", "Create a chart"], "Sort records"),
            ("What does a condition filter select?", ["Matching rows", "All images", "CSS classes"], "Matching rows")
        ],
        "Create a filtered and sorted student results report."),

        make_lesson("Handling Missing Data", 5,
        "Missing data can be examined, removed or filled using appropriate methods depending on the analysis requirements.",
        """df.isnull().sum()
df["marks"] = df["marks"].fillna(0)""",
        "Count missing values and fill missing marks with an appropriate value.",
        [
            ("Which function identifies missing values?", ["isnull()", "merge()", "sort()"], "isnull()"),
            ("Which method can replace missing values?", ["fillna()", "push()", "commit()"], "fillna()")
        ],
        "Prepare a missing-data cleaning report.")
    ]
},

{
    "career_id": 4,
    "module_name": "Exploratory Data Analysis",
    "lessons": [
        make_lesson("Descriptive Statistics", 1,
        "Descriptive statistics summarize data using measures such as mean, median, mode, minimum and maximum.",
        """import pandas as pd
s = pd.Series([10, 20, 20, 30])
print(s.describe())""",
        "Calculate mean, median and maximum of a small dataset.",
        [
            ("Which measure represents the middle value?", ["Median", "Maximum", "Range only"], "Median"),
            ("Which method summarizes pandas data?", ["describe()", "render()", "commit()"], "describe()")
        ],
        "Prepare a statistical summary of student marks."),

        make_lesson("Data Visualization Basics", 2,
        "Visualization represents data using charts such as bar charts, line charts, histograms and scatter plots.",
        """import matplotlib.pyplot as plt
plt.bar(["A", "B"], [50, 80])
plt.show()""",
        "Choose suitable charts for sales, trends and distributions.",
        [
            ("Which chart compares categories?", ["Bar chart", "Line chart only", "Map only"], "Bar chart"),
            ("Which library is shown?", ["Matplotlib", "SQLAlchemy", "React"], "Matplotlib")
        ],
        "Create a bar chart comparing category sales."),

        make_lesson("Correlation and Relationships", 3,
        "Correlation measures the strength and direction of a relationship between numerical variables. Correlation alone does not prove causation.",
        """correlation = df["hours"].corr(df["marks"])
print(correlation)""",
        "Explain what positive and negative correlation indicate.",
        [
            ("What does positive correlation indicate?", ["Variables tend to increase together", "One variable is always zero", "No data exists"], "Variables tend to increase together"),
            ("Does correlation prove causation?", ["No", "Always", "Only in charts"], "No")
        ],
        "Analyze the relationship between study hours and marks."),

        make_lesson("Outliers and Distributions", 4,
        "Outliers are unusual observations. Distribution analysis examines how values are spread across a dataset.",
        """import matplotlib.pyplot as plt
plt.boxplot(df["salary"])
plt.show()""",
        "Identify possible outliers in a salary dataset.",
        [
            ("What is an outlier?", ["Unusually distant observation", "Column heading", "Missing chart"], "Unusually distant observation"),
            ("Which chart can help identify outliers?", ["Box plot", "Pie icon", "HTML table only"], "Box plot")
        ],
        "Prepare a distribution and outlier analysis of salary data."),

        make_lesson("Exploratory Data Analysis Report", 5,
        "Exploratory Data Analysis combines summaries, charts and observations to understand data before advanced modeling.",
        """Summary
- Row count
- Missing values
- Average
- Important patterns""",
        "Prepare a short EDA checklist.",
        [
            ("What is a goal of EDA?", ["Understand data patterns", "Deploy a server", "Style a website"], "Understand data patterns"),
            ("What should an EDA report include?", ["Findings and charts", "Passwords", "Only code comments"], "Findings and charts")
        ],
        "Create an EDA report for a small retail dataset.")
    ]
},

{
    "career_id": 4,
    "module_name": "SQL, Reporting and Projects",
    "lessons": [
        make_lesson("SQL for Data Analysis", 1,
        "SQL helps analysts retrieve, filter, group and summarize data stored in relational databases.",
        """SELECT department, COUNT(*)
FROM employees
GROUP BY department;""",
        "Write a query that counts students in each course.",
        [
            ("Which clause groups records?", ["GROUP BY", "ORDER BY", "DROP"], "GROUP BY"),
            ("Which function counts rows?", ["COUNT()", "STYLE()", "PUSH()"], "COUNT()")
        ],
        "Analyze student enrollment using SQL."),

        make_lesson("Joins and Aggregation", 2,
        "SQL joins combine related tables. Aggregate functions calculate summaries such as count, sum and average.",
        """SELECT students.name, courses.title
FROM students
JOIN courses ON students.course_id = courses.id;""",
        "Identify the matching key used to join two tables.",
        [
            ("What does JOIN do?", ["Combines related records", "Deletes rows", "Styles a page"], "Combines related records"),
            ("Which function calculates a total?", ["SUM()", "PUSH()", "RENDER()"], "SUM()")
        ],
        "Create a query combining student and course information."),

        make_lesson("Excel for Data Analysis", 3,
        "Excel supports sorting, filtering, formulas, pivot tables and charts for everyday analysis.",
        """=SUM(B2:B10)
=AVERAGE(B2:B10)
=COUNT(B2:B10)""",
        "Write formulas for total, average and count.",
        [
            ("Which formula calculates an average?", ["AVERAGE()", "TOTALTEXT()", "SORTCSS()"], "AVERAGE()"),
            ("What summarizes large tables interactively?", ["Pivot Table", "Text box", "Header"], "Pivot Table")
        ],
        "Create an Excel sales summary using formulas and a pivot table."),

        make_lesson("Dashboard and Reporting", 4,
        "A dashboard presents important metrics and trends in a concise visual format to support decisions.",
        """Metrics:
Total Sales
Monthly Growth
Top Products
Customer Count""",
        "Choose four useful metrics for a sales dashboard.",
        [
            ("What does a dashboard communicate?", ["Key metrics", "Passwords", "Source code only"], "Key metrics"),
            ("Why use visual charts?", ["Make patterns easier to understand", "Remove data", "Disable reports"], "Make patterns easier to understand")
        ],
        "Design a sales dashboard with summary metrics and charts."),

        make_lesson("Final Data Analyst Project", 5,
        "A data analyst project demonstrates data cleaning, analysis, visualization and communication of findings.",
        """Load CSV
Clean data
Analyze metrics
Create charts
Write findings""",
        "Plan the steps for a retail sales analysis.",
        [
            ("What should a final analysis communicate?", ["Evidence-based findings", "Only raw files", "Database passwords"], "Evidence-based findings"),
            ("What is a common source for a project dataset?", ["CSV", "CSS animation", "Browser cache"], "CSV")
        ],
        "Analyze a retail sales dataset and create a dashboard and written report.")
    ]
},

# =====================================================
# CAREER ID 5: AI / ML ENGINEER
# =====================================================

{
    "career_id": 5,
    "module_name": "AI and Machine Learning Fundamentals",
    "lessons": [
        make_lesson("Introduction to Artificial Intelligence", 1,
        "Artificial Intelligence develops systems that perform tasks requiring capabilities such as perception, language understanding and decision support.",
        """Examples:
- Image recognition
- Language processing
- Recommendation systems""",
        "Identify three real-world applications of AI.",
        [
            ("What is AI designed to do?", ["Perform intelligent tasks", "Only style webpages", "Store files only"], "Perform intelligent tasks"),
            ("Which is an AI application?", ["Image recognition", "CSS margin", "HTML heading"], "Image recognition")
        ],
        "Prepare a list of AI applications in education and business."),

        make_lesson("Machine Learning Concepts", 2,
        "Machine Learning enables systems to learn patterns from data and make predictions or decisions.",
        """Training Data
      |
Learning Algorithm
      |
Trained Model
      |
Prediction""",
        "Explain how a model learns from training data.",
        [
            ("What does ML learn from?", ["Data", "CSS files", "Screen size"], "Data"),
            ("What does a trained model produce?", ["Predictions", "HTML tags", "Database tables only"], "Predictions")
        ],
        "Plan a simple marks prediction use case."),

        make_lesson("Types of Machine Learning", 3,
        "Supervised learning uses labeled data, unsupervised learning finds patterns without labels, and reinforcement learning learns through rewards and actions.",
        """Supervised: Labeled examples
Unsupervised: Unlabeled data
Reinforcement: Rewards""",
        "Classify three ML problems by learning type.",
        [
            ("Which type uses labeled examples?", ["Supervised", "Unsupervised", "Reinforcement only"], "Supervised"),
            ("Which type learns using rewards?", ["Reinforcement", "Supervised", "Clustering"], "Reinforcement")
        ],
        "Prepare examples of supervised, unsupervised and reinforcement learning."),

        make_lesson("AI Development Workflow", 4,
        "AI projects define a problem, collect data, prepare features, train a model, evaluate results and deploy the solution.",
        """Problem
Data
Preparation
Training
Evaluation
Deployment""",
        "Write the stages of a machine learning project.",
        [
            ("What should an AI project define first?", ["Problem", "Colour palette", "Website footer"], "Problem"),
            ("Why evaluate a model?", ["Measure performance", "Change fonts", "Delete features"], "Measure performance")
        ],
        "Create a workflow plan for a spam detection model."),

        make_lesson("Python for AI and ML", 5,
        "Python is widely used in AI because of libraries for data processing, numerical computing, visualization and machine learning.",
        """import numpy as np
import pandas as pd

values = np.array([1, 2, 3])
print(values.mean())""",
        "Identify the roles of NumPy and Pandas.",
        [
            ("Which library supports numerical arrays?", ["NumPy", "React", "FastAPI"], "NumPy"),
            ("Which library supports DataFrames?", ["Pandas", "Bootstrap", "SQLAlchemy"], "Pandas")
        ],
        "Prepare a Python notebook that loads and summarizes sample data.")
    ]
},

{
    "career_id": 5,
    "module_name": "Data Preparation and Mathematics",
    "lessons": [
        make_lesson("Working with Datasets", 1,
        "Datasets contain observations and features. Rows commonly represent observations and columns represent variables.",
        """import pandas as pd
df = pd.read_csv("data.csv")
print(df.shape)""",
        "Identify rows, columns and features in a sample dataset.",
        [
            ("What does a row commonly represent?", ["Observation", "CSS rule", "Function"], "Observation"),
            ("What does shape return?", ["Rows and columns", "Only values", "Chart colours"], "Rows and columns")
        ],
        "Inspect a small CSV dataset and describe its structure."),

        make_lesson("Data Preprocessing", 2,
        "Preprocessing prepares data by cleaning missing values, encoding categories and scaling numerical features.",
        """from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)""",
        "Explain why features may need scaling.",
        [
            ("What is preprocessing?", ["Preparing data for modeling", "Deploying a website", "Writing CSS"], "Preparing data for modeling"),
            ("What does StandardScaler do?", ["Standardizes features", "Creates HTML", "Deletes all rows"], "Standardizes features")
        ],
        "Prepare a preprocessing plan for a mixed numerical and categorical dataset."),

        make_lesson("Statistics for Machine Learning", 3,
        "Statistics helps describe data, understand uncertainty and interpret model results.",
        """import numpy as np
values = [2, 4, 6, 8]
print(np.mean(values))
print(np.std(values))""",
        "Calculate mean and standard deviation for a small dataset.",
        [
            ("What does mean represent?", ["Average", "Largest value", "Text category"], "Average"),
            ("What does standard deviation describe?", ["Spread of values", "Number of columns only", "File size"], "Spread of values")
        ],
        "Summarize a numerical dataset using basic statistics."),

        make_lesson("Features and Labels", 4,
        "Features are input variables used by a model. A label is the target value that a supervised model learns to predict.",
        """X = df[["hours", "attendance"]]
y = df["marks"]""",
        "Identify features and target labels in a marks prediction dataset.",
        [
            ("What are model inputs called?", ["Features", "Predictions only", "Errors"], "Features"),
            ("What is the target variable called?", ["Label", "Scaler", "Index"], "Label")
        ],
        "Prepare features and labels for a student marks model."),

        make_lesson("Training and Test Data", 5,
        "Training data fits a model. Test data evaluates how well it performs on unseen examples.",
        """from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)""",
        "Explain why data should be separated into training and test sets.",
        [
            ("What is training data used for?", ["Fitting a model", "Only making charts", "Deleting labels"], "Fitting a model"),
            ("What does test data measure?", ["Performance on unseen data", "Font size", "Database speed"], "Performance on unseen data")
        ],
        "Split a sample dataset and describe each subset.")
    ]
},

{
    "career_id": 5,
    "module_name": "Machine Learning Algorithms",
    "lessons": [
        make_lesson("Linear Regression", 1,
        "Linear Regression predicts a numerical target using a linear relationship between input features and output.",
        """from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)""",
        "Identify a use case where a numerical value must be predicted.",
        [
            ("What type of output does linear regression predict?", ["Numerical value", "Category only", "Image label only"], "Numerical value"),
            ("Which library provides LinearRegression?", ["Scikit-learn", "React", "FastAPI"], "Scikit-learn")
        ],
        "Build a simple house price prediction model."),

        make_lesson("Logistic Regression", 2,
        "Logistic Regression is commonly used for classification. It estimates the probability of a class.",
        """from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(X_train, y_train)""",
        "Identify a binary classification problem.",
        [
            ("What task is logistic regression commonly used for?", ["Classification", "Image styling", "Database joins"], "Classification"),
            ("What can it estimate?", ["Class probability", "CSS width", "File path"], "Class probability")
        ],
        "Plan a student pass-or-fail classification model."),

        make_lesson("Decision Trees", 3,
        "Decision Trees make predictions using a sequence of feature-based decisions represented as branches.",
        """from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier()
model.fit(X_train, y_train)""",
        "Draw a small decision tree for a pass-or-fail decision.",
        [
            ("What structure does a decision tree use?", ["Branches and decisions", "HTML tables only", "Database triggers"], "Branches and decisions"),
            ("Which algorithm is shown?", ["DecisionTreeClassifier", "LinearRegression", "KMeans"], "DecisionTreeClassifier")
        ],
        "Build a simple decision tree classifier."),

        make_lesson("K-Nearest Neighbors", 4,
        "K-Nearest Neighbors predicts using the labels or values of nearby training examples.",
        """from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)""",
        "Explain how nearby examples influence a KNN prediction.",
        [
            ("What does K represent?", ["Number of neighbors", "Number of databases", "Number of columns only"], "Number of neighbors"),
            ("What influences KNN prediction?", ["Nearby examples", "CSS properties", "HTML tags"], "Nearby examples")
        ],
        "Create a KNN classification experiment using sample data."),

        make_lesson("Clustering with K-Means", 5,
        "K-Means is an unsupervised algorithm that groups observations into a selected number of clusters.",
        """from sklearn.cluster import KMeans
model = KMeans(n_clusters=3, random_state=42)
labels = model.fit_predict(X)""",
        "Explain how clustering can group customers.",
        [
            ("Is K-Means supervised or unsupervised?", ["Unsupervised", "Supervised", "Rule-based only"], "Unsupervised"),
            ("What does n_clusters specify?", ["Number of groups", "Number of labels in HTML", "Number of servers"], "Number of groups")
        ],
        "Perform a customer segmentation experiment.")
    ]
},

{
    "career_id": 5,
    "module_name": "Model Evaluation and AI Applications",
    "lessons": [
        make_lesson("Classification Metrics", 1,
        "Classification metrics such as accuracy, precision, recall and F1-score help evaluate classification models.",
        """from sklearn.metrics import accuracy_score
score = accuracy_score(y_test, predictions)
print(score)""",
        "Explain why accuracy alone may not be enough for imbalanced data.",
        [
            ("What does accuracy measure?", ["Correct predictions proportion", "Training time only", "Dataset size"], "Correct predictions proportion"),
            ("Which metric balances precision and recall?", ["F1-score", "Mean", "Range"], "F1-score")
        ],
        "Evaluate a classification model using common metrics."),

        make_lesson("Regression Metrics", 2,
        "Regression models can be evaluated using MAE, MSE and R-squared to compare predictions with actual values.",
        """from sklearn.metrics import mean_absolute_error
mae = mean_absolute_error(y_test, predictions)""",
        "Explain what prediction error means in regression.",
        [
            ("What does MAE measure?", ["Average absolute error", "Classification accuracy", "Number of clusters"], "Average absolute error"),
            ("Which task uses regression metrics?", ["Numerical prediction", "CSS styling", "Text formatting"], "Numerical prediction")
        ],
        "Compare regression predictions using MAE."),

        make_lesson("Overfitting and Underfitting", 3,
        "Overfitting occurs when a model learns training details too closely and performs poorly on new data. Underfitting occurs when it fails to learn important patterns.",
        """Training score: 99%
Test score: 65%
Possible overfitting""",
        "Compare training and test performance to identify overfitting.",
        [
            ("What is overfitting?", ["Poor generalization after learning training details", "No training", "Missing columns"], "Poor generalization after learning training details"),
            ("What is underfitting?", ["Model fails to learn patterns", "Perfect generalization", "Database failure"], "Model fails to learn patterns")
        ],
        "Prepare a report comparing training and test model scores."),

        make_lesson("AI Applications and Ethics", 4,
        "AI is used in healthcare, finance, education and industry. Responsible AI considers fairness, privacy, transparency and human oversight.",
        """Responsible AI:
- Fairness
- Privacy
- Transparency
- Accountability""",
        "Identify possible bias and privacy concerns in an AI system.",
        [
            ("Why is fairness important in AI?", ["Reduce unjust outcomes", "Increase file size", "Change screen layout"], "Reduce unjust outcomes"),
            ("Which is a responsible AI concern?", ["Privacy", "Button colour", "Font family"], "Privacy")
        ],
        "Prepare an ethical checklist for a student prediction system."),

        make_lesson("Saving and Using ML Models", 5,
        "A trained model can be saved and loaded later for predictions, using appropriate serialization tools and safe file handling.",
        """import joblib
joblib.dump(model, "model.pkl")
loaded_model = joblib.load("model.pkl")""",
        "Explain why a trained model is saved.",
        [
            ("What does joblib.dump do?", ["Save an object", "Create a website", "Delete a database"], "Save an object"),
            ("Why load a trained model?", ["Reuse it for predictions", "Change CSS", "Create HTML tags"], "Reuse it for predictions")
        ],
        "Save a trained model and prepare a prediction workflow.")
    ]
},

{
    "career_id": 5,
    "module_name": "AI/ML Practical Projects",
    "lessons": [
        make_lesson("Project 1: Student Marks Prediction", 1,
        "A student marks prediction project uses historical data to estimate numerical marks from features such as study hours.",
        """from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)""",
        "Identify useful features for predicting student marks.",
        [
            ("Which algorithm can predict numerical marks?", ["Linear Regression", "K-Means", "Decision Tree only"], "Linear Regression"),
            ("What is a feature?", ["Model input", "Output folder", "CSS class"], "Model input")
        ],
        "Build a student marks prediction model and evaluate its error."),

        make_lesson("Project 2: Spam Classification", 2,
        "Spam classification identifies whether a message is spam or legitimate using text features and classification algorithms.",
        """from sklearn.feature_extraction.text import CountVectorizer
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)""",
        "Identify examples of spam and non-spam messages.",
        [
            ("What kind of task is spam detection?", ["Classification", "Regression only", "Clustering only"], "Classification"),
            ("What does CountVectorizer create?", ["Text feature counts", "Images", "Database keys"], "Text feature counts")
        ],
        "Build a basic spam classification pipeline."),

        make_lesson("Project 3: Customer Segmentation", 3,
        "Customer segmentation groups customers based on patterns such as spending, frequency and preferences.",
        """from sklearn.cluster import KMeans
model = KMeans(n_clusters=3, random_state=42)
groups = model.fit_predict(X)""",
        "Choose features that can help group customers.",
        [
            ("Which algorithm can group customers?", ["K-Means", "Linear Regression", "Logistic Regression only"], "K-Means"),
            ("What is segmentation?", ["Grouping similar observations", "Deleting records", "Writing reports only"], "Grouping similar observations")
        ],
        "Create customer groups and describe their characteristics."),

        make_lesson("Project 4: Model Prediction API", 4,
        "A prediction API allows another application to send input data and receive predictions from a trained model.",
        """@app.post("/predict")
def predict(data: dict):
    result = model.predict([data["features"]])
    return {"prediction": result.tolist()}""",
        "Plan a JSON request and response for a prediction API.",
        [
            ("What does a prediction API return?", ["Model output", "CSS styles", "Git history"], "Model output"),
            ("Which HTTP method commonly receives prediction input?", ["POST", "DELETE", "HEAD"], "POST")
        ],
        "Create an API that accepts features and returns a model prediction."),

        make_lesson("Final AI/ML Project", 5,
        "An AI/ML project combines problem definition, data preparation, training, evaluation and a usable prediction interface.",
        """Problem
Dataset
Preprocessing
Model Training
Evaluation
Prediction""",
        "Prepare a complete checklist for an AI/ML project.",
        [
            ("What should an ML project include?", ["Evaluation", "Only a model name", "Only HTML"], "Evaluation"),
            ("Why prepare a prediction interface?", ["Make model usable", "Delete training data", "Change font size"], "Make model usable")
        ],
        "Build and document a complete machine learning project with evaluation and a prediction interface.")
    ]
},

# =====================================================
# CAREER ID 6: SOFTWARE ENGINEERING
# =====================================================

{
    "career_id": 6,
    "module_name": "Software Engineering Fundamentals",
    "lessons": [
        make_lesson("Introduction to Software Engineering", 1,
        "Software engineering applies systematic methods to design, build, test and maintain reliable software.",
        """Requirements
Design
Development
Testing
Maintenance""",
        "Explain the main stages of software development.",
        [
            ("What is software engineering?", ["Systematic software development", "Only graphic design", "Only data entry"], "Systematic software development"),
            ("What is a software lifecycle?", ["Stages of software development", "A CSS file", "A database password"], "Stages of software development")
        ],
        "Plan a small software application using lifecycle stages."),

        make_lesson("Software Development Life Cycle", 2,
        "SDLC describes phases such as planning, requirements, design, implementation, testing, deployment and maintenance.",
        """Planning
Requirements
Design
Coding
Testing
Deployment
Maintenance""",
        "Arrange SDLC stages in a logical sequence.",
        [
            ("What does SDLC stand for?", ["Software Development Life Cycle", "System Data Link Code", "Software Design Layout Chart"], "Software Development Life Cycle"),
            ("Which phase checks software quality?", ["Testing", "Planning only", "Naming"], "Testing")
        ],
        "Create an SDLC plan for a library management system."),

        make_lesson("Requirements Engineering", 3,
        "Requirements describe what a system must do and the quality constraints it must satisfy.",
        """Functional:
- User can login

Non-functional:
- System responds quickly""",
        "Write two functional and two non-functional requirements.",
        [
            ("What do functional requirements describe?", ["System behaviour", "Only colours", "Hardware price"], "System behaviour"),
            ("What is a non-functional requirement?", ["Performance quality", "A button click feature", "A table row"], "Performance quality")
        ],
        "Prepare requirements for an online library system."),

        make_lesson("Software Design and Architecture", 4,
        "Software design defines system components and how they interact. Architecture describes the high-level organization of the system.",
        """UI Layer
   |
Service Layer
   |
Data Layer""",
        "Identify the responsibilities of three software layers.",
        [
            ("What does architecture describe?", ["High-level system structure", "Only variable names", "Only icons"], "High-level system structure"),
            ("Why separate software layers?", ["Organize responsibilities", "Increase duplication", "Remove testing"], "Organize responsibilities")
        ],
        "Design a layered architecture for a student portal."),

        make_lesson("Agile and Scrum", 5,
        "Agile promotes iterative development and feedback. Scrum organizes work into sprints, with defined roles and events.",
        """Product Backlog
Sprint Planning
Daily Scrum
Sprint Review
Retrospective""",
        "Explain how a team can organize a two-week sprint.",
        [
            ("What is a sprint?", ["Time-boxed work period", "Database table", "CSS selector"], "Time-boxed work period"),
            ("What does a retrospective examine?", ["How the team can improve", "Only user passwords", "Image dimensions"], "How the team can improve")
        ],
        "Create a simple sprint backlog for a task management application.")
    ]
},

{
    "career_id": 6,
    "module_name": "Programming and Problem Solving",
    "lessons": [
        make_lesson("Programming Logic", 1,
        "Programming logic uses sequence, conditions and repetition to solve problems step by step.",
        """if marks >= 40:
    print("Pass")
else:
    print("Fail")""",
        "Write an algorithm to determine pass or fail.",
        [
            ("What is sequence in programming?", ["Ordered instructions", "Random styling", "Database backup"], "Ordered instructions"),
            ("Which structure supports decisions?", ["Condition", "Comment", "Image"], "Condition")
        ],
        "Create algorithms for simple everyday problems."),

        make_lesson("Data Structures", 2,
        "Data structures organize information. Common structures include arrays, linked lists, stacks, queues, trees and hash tables.",
        """numbers = [10, 20, 30]
numbers.append(40)
print(numbers)""",
        "Identify situations where a stack and queue are useful.",
        [
            ("Which structure follows LIFO?", ["Stack", "Queue", "Tree"], "Stack"),
            ("Which structure commonly follows FIFO?", ["Queue", "Stack", "Graph"], "Queue")
        ],
        "Implement a simple stack using a Python list."),

        make_lesson("Algorithms and Complexity", 3,
        "Algorithms are step-by-step procedures. Time and space complexity describe resource usage as input size grows.",
        """def find_item(items, target):
    for item in items:
        if item == target:
            return True
    return False""",
        "Explain why a linear search may inspect many elements.",
        [
            ("What does time complexity describe?", ["Growth of execution work", "Font size", "Database name"], "Growth of execution work"),
            ("What is linear search?", ["Checking items sequentially", "Sorting images", "Deleting tables"], "Checking items sequentially")
        ],
        "Compare linear search with a simple lookup example."),

        make_lesson("Object Oriented Programming", 4,
        "OOP organizes software using classes and objects. Core ideas include encapsulation, inheritance, polymorphism and abstraction.",
        """class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ali")
print(student.name)""",
        "Create a class with two attributes and one method.",
        [
            ("What is an object created from?", ["Class", "CSS file", "Database query"], "Class"),
            ("Which OOP concept allows code reuse through parent-child classes?", ["Inheritance", "Padding", "Filtering"], "Inheritance")
        ],
        "Build a simple Student class with methods."),

        make_lesson("Clean Code and Design Principles", 5,
        "Clean code uses meaningful names, small functions, clear responsibilities and consistent formatting. Design principles help manage complexity.",
        """def calculate_total(price, quantity):
    return price * quantity""",
        "Rewrite a confusing variable and function name using meaningful names.",
        [
            ("Why use meaningful names?", ["Improve readability", "Increase confusion", "Remove tests"], "Improve readability"),
            ("What should a small function ideally do?", ["One clear responsibility", "Everything in the application", "Only print errors"], "One clear responsibility")
        ],
        "Refactor a small program to improve readability.")
    ]
},

{
    "career_id": 6,
    "module_name": "Software Testing and Quality",
    "lessons": [
        make_lesson("Software Testing Basics", 1,
        "Software testing checks whether software behaves as expected and helps discover defects before release.",
        """def add(a, b):
    return a + b

assert add(2, 3) == 5""",
        "Write one expected result and one test case.",
        [
            ("Why test software?", ["Find defects and verify behaviour", "Change colours", "Delete requirements"], "Find defects and verify behaviour"),
            ("What is a test case?", ["A defined test scenario", "A database password", "An HTML tag"], "A defined test scenario")
        ],
        "Create a test checklist for a login feature."),

        make_lesson("Unit and Integration Testing", 2,
        "Unit tests check individual units. Integration tests check whether connected components work together.",
        """def square(x):
    return x * x

assert square(4) == 16""",
        "Identify a unit test and an integration test scenario.",
        [
            ("What does a unit test check?", ["One small unit", "Entire company network", "Only UI colours"], "One small unit"),
            ("What does an integration test check?", ["Connected components", "One variable only", "File naming"], "Connected components")
        ],
        "Prepare test cases for a registration service and database."),

        make_lesson("System and Acceptance Testing", 3,
        "System testing evaluates a complete application. Acceptance testing checks whether it meets user or business requirements.",
        """Feature: User Login
Expected:
- Valid user can login
- Invalid user is rejected""",
        "Write acceptance criteria for a login feature.",
        [
            ("What does system testing evaluate?", ["Complete system", "Single variable only", "CSS file"], "Complete system"),
            ("Who often defines acceptance criteria?", ["Users or stakeholders", "Compiler only", "Database driver"], "Users or stakeholders")
        ],
        "Prepare acceptance tests for a student portal."),

        make_lesson("Debugging and Defect Management", 4,
        "Debugging investigates failures to identify their causes. Defect management records, prioritizes and tracks problems.",
        """try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")""",
        "Identify the cause of a division-by-zero error.",
        [
            ("What is debugging?", ["Finding and fixing faults", "Designing a logo", "Creating database backups only"], "Finding and fixing faults"),
            ("What does defect priority help determine?", ["Order of fixing issues", "Screen width", "Font type"], "Order of fixing issues")
        ],
        "Create a defect report with steps, expected result and actual result."),

        make_lesson("Software Quality Assurance", 5,
        "Quality assurance focuses on processes that help produce reliable software. It includes standards, reviews, testing and continuous improvement.",
        """Quality Checklist:
- Requirements reviewed
- Code reviewed
- Tests passed
- Documentation updated""",
        "Create a quality checklist for a small application.",
        [
            ("What does quality assurance focus on?", ["Software quality processes", "Only page colours", "Removing documentation"], "Software quality processes"),
            ("Why conduct code reviews?", ["Improve code quality", "Delete all commits", "Disable testing"], "Improve code quality")
        ],
        "Prepare a software quality checklist for a project.")
    ]
},

{
    "career_id": 6,
    "module_name": "Version Control and Collaboration",
    "lessons": [
        make_lesson("Git Fundamentals", 1,
        "Git tracks changes in source code and supports collaboration through repositories and commits.",
        """git init
git status
git add .
git commit -m "Initial commit" """,
        "Initialize a Git repository and create a commit.",
        [
            ("What is Git?", ["Version control system", "Database engine", "UI framework"], "Version control system"),
            ("Which command creates a repository?", ["git init", "git pull", "git show only"], "git init")
        ],
        "Create a Git repository for a small software project."),

        make_lesson("Branching and Merging", 2,
        "Branches allow parallel development. Merging integrates work from one branch into another.",
        """git switch -c feature-login
git switch main
git merge feature-login""",
        "Create a feature branch and plan how to merge it.",
        [
            ("Why create a branch?", ["Isolate development work", "Delete project history", "Change database password"], "Isolate development work"),
            ("Which command merges changes?", ["git merge", "git init", "git status"], "git merge")
        ],
        "Create and merge a feature branch."),

        make_lesson("Code Review and Pull Requests", 3,
        "Code review checks proposed changes for correctness, readability and quality. Pull requests support discussion before merging.",
        """Feature Branch
      |
Pull Request
      |
Code Review
      |
Merge""",
        "List three things to check during code review.",
        [
            ("What is a code review?", ["Review of code changes", "Database deletion", "UI colour selection"], "Review of code changes"),
            ("What does a pull request propose?", ["Code changes", "Password reset only", "Server shutdown"], "Code changes")
        ],
        "Prepare a code review checklist."),

        make_lesson("Issue Tracking", 4,
        "Issue trackers record bugs, tasks and feature requests. They help teams assign work and monitor progress.",
        """Issue:
Title: Login validation bug
Priority: High
Status: Open""",
        "Write a sample bug issue with title and steps to reproduce.",
        [
            ("What does issue tracking manage?", ["Tasks and bugs", "Only colours", "Database schema only"], "Tasks and bugs"),
            ("What does priority indicate?", ["Importance or urgency", "File extension", "Screen size"], "Importance or urgency")
        ],
        "Create five issues for a sample project."),

        make_lesson("Team Collaboration Workflow", 5,
        "Teams collaborate through shared repositories, branches, reviews, task boards and clear documentation.",
        """Plan
Assign
Develop
Review
Merge
Release""",
        "Describe a simple workflow for a three-person team.",
        [
            ("Why assign tasks?", ["Clarify responsibility", "Increase duplication", "Remove reviews"], "Clarify responsibility"),
            ("What supports shared development?", ["Version control", "A colour palette", "A screenshot only"], "Version control")
        ],
        "Plan collaboration for a small software team.")
    ]
},

{
    "career_id": 6,
    "module_name": "Software Projects and Maintenance",
    "lessons": [
        make_lesson("Project Planning and Estimation", 1,
        "Project planning defines scope, tasks, resources, responsibilities, risks and estimated timelines.",
        """Project:
- Scope
- Tasks
- Owners
- Timeline
- Risks""",
        "Break a small application into development tasks.",
        [
            ("What does project scope define?", ["Work included in the project", "Only code colour", "Database password"], "Work included in the project"),
            ("Why estimate tasks?", ["Plan time and resources", "Remove testing", "Change programming language"], "Plan time and resources")
        ],
        "Create a project plan for a task management application."),

        make_lesson("Documentation", 2,
        "Documentation explains software requirements, design, setup, APIs and usage so others can understand and maintain a project.",
        """# Project Name
## Overview
## Features
## Installation
## Usage""",
        "Write the headings of a project README.",
        [
            ("What does documentation provide?", ["Project information", "Only executable code", "Image filters"], "Project information"),
            ("Where are setup instructions commonly written?", ["README", "CSS selector", "Database index"], "README")
        ],
        "Write a professional README for a software project."),

        make_lesson("Software Maintenance", 3,
        "Maintenance includes correcting defects, adapting software to changes and improving performance or functionality.",
        """Maintenance:
- Corrective
- Adaptive
- Perfective
- Preventive""",
        "Classify four maintenance activities.",
        [
            ("What fixes discovered defects?", ["Corrective maintenance", "Adaptive maintenance", "Preventive only"], "Corrective maintenance"),
            ("What improves existing functionality?", ["Perfective maintenance", "Corrective only", "Installation"], "Perfective maintenance")
        ],
        "Prepare a maintenance plan for an existing application."),

        make_lesson("Performance and Reliability", 4,
        "Performance describes how efficiently software operates. Reliability describes its ability to work consistently under expected conditions.",
        """Performance:
Response time
Resource usage

Reliability:
Availability
Failure rate""",
        "Identify two performance and two reliability measures.",
        [
            ("What does response time measure?", ["Time to respond", "Database name", "Font size"], "Time to respond"),
            ("What does reliability describe?", ["Consistent correct operation", "Page colour", "Code indentation only"], "Consistent correct operation")
        ],
        "Prepare a basic performance and reliability checklist."),

        make_lesson("Final Software Engineering Project", 5,
        "A complete software engineering project demonstrates requirements, design, implementation, testing, version control and documentation.",
        """Requirements
Architecture
Implementation
Testing
Review
Documentation""",
        "Prepare a final project plan with testing and documentation tasks.",
        [
            ("What should a final project demonstrate?", ["Engineering process", "Only a title", "Only a screenshot"], "Engineering process"),
            ("Why document a project?", ["Support understanding and maintenance", "Hide all features", "Remove code history"], "Support understanding and maintenance")
        ],
        "Build a complete software application with requirements, design, testing and documentation.")
    ]
}

]