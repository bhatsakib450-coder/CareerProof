# CareerProof – AI-Powered Career and Skill Intelligence Platform

CareerProof is a full-stack web application designed to help students, beginners, and aspiring IT professionals assess their skills, explore career paths, improve technical knowledge, and build practical projects.

It is a personal software development initiative created to support continuous learning, technical skill development, and career growth.

## About the Project

Choosing the right career path and understanding the skills required to achieve career goals can be challenging.

CareerProof aims to address this problem by bringing career assessment, structured technical learning, practical exercises, project analysis, and AI-assisted resume analysis together in one platform.

The platform currently focuses on six IT career paths and provides structured learning content and career-related tools.

## Key Features

### 1. Professional Career Assessment

- Explore six IT career paths.
- Assess current technical skill levels.
- View estimated career readiness.
- Identify skill gaps.
- Get high, medium, and low-priority learning recommendations.
- View previous assessment history.

### 2. Six IT Career Paths

CareerProof currently supports:

1. Full Stack Developer
2. Frontend Developer
3. Backend Developer
4. Data Analyst
5. AI/ML Engineer
6. Software Engineer

### 3. Structured Learning Engine

The Learning Engine provides structured learning content for all six career paths.

**Learning Content Structure:**

- 6 Career Paths
- 7 Modules per Career
- 5 Lessons per Module
- 35 Lessons per Career
- 210 Lessons in Total

Each lesson includes:

- Concept explanations
- Code examples
- Practical exercises
- MCQ quizzes
- Mini projects

### 4. Learning Progress Tracking

- Track completed lessons.
- Save learning progress.
- Maintain separate progress for different career paths.
- Resume learning from previous progress.
- Track practical learning activities.

### 5. AI-Assisted Resume Analysis

- Upload PDF resumes.
- Extract readable resume text.
- Detect technical skills.
- Generate AI-assisted resume analysis.
- Save and view previous analysis history.

### 6. GitHub Project Analysis

The platform includes a project analysis module designed to retrieve available GitHub repository information and provide project improvement suggestions.

### 7. User Authentication

- User registration and login.
- Password hashing.
- JWT-based authentication.
- Protected backend operations.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Frontend Development Tool | Vite |
| Backend | Python |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JSON Web Token (JWT) |
| AI Integration | Groq AI integration |
| API Documentation | FastAPI Swagger UI |
| Version Control | Git |
| Code Hosting | GitHub |

## System Architecture

CareerProof follows a full-stack architecture.

```text
             USER
               |
               v
        REACT FRONTEND
               |
               v
         FASTAPI BACKEND
               |
       +-------+--------+
       |       |        |
       v       v        v
  PostgreSQL  AI     GitHub API
  Database  Services  Integration
```

The React frontend communicates with the FastAPI backend through REST APIs.

The backend manages authentication, application logic, database operations, and external service integrations.

PostgreSQL stores user information, assessment records, learning-related data, and analysis history.

## Project Structure

```text
CareerProof/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── auth.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── professional_routes.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── index.html
│
├── documentation/
│   ├── Project_Overview.md
│   ├── Software_Requirements_Specification.md
│   ├── System_Architecture.md
│   ├── Database_Design.md
│   ├── API_Documentation.md
│   └── Test_Cases.md
│
├── .gitignore
└── README.md
```

*Note: This is a simplified overview of the main project files and folders.*

## Installation and Setup

Follow these steps to run CareerProof locally.

### Prerequisites

Install the following:

- Python
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CareerProof
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL after publishing the project.

### 2. Backend Setup

Open a terminal:

```powershell
cd backend
```

Create a Python virtual environment:

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
pip install -r requirements.txt
```

Configure the environment variables using the provided `.env.example` template.

Set up PostgreSQL and provide the appropriate database connection string and required application secrets.

Start the backend:

```powershell
python -m uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### 3. Frontend Setup

Open another terminal:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the frontend:

```powershell
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

### 4. API Documentation

After starting the backend, open:

```text
http://127.0.0.1:8000/docs
```

FastAPI Swagger UI provides interactive API documentation.

## Project Documentation

Detailed project documentation is available in the `documentation` folder.

| Document | Description |
|---|---|
| Project Overview | Project introduction and objectives |
| Software Requirements Specification | Functional and non-functional requirements |
| System Architecture | Application architecture and data flow |
| Database Design | Database tables and relationships |
| API Documentation | Backend API information |
| Test Cases | Application testing documentation |

## Project Status

CareerProof is currently under development and local testing.

Core features include professional skill assessment, structured IT learning content, progress tracking, resume analysis, and project analysis.

Further security review, testing, deployment, and release preparation are planned.

## Future Enhancements

Planned improvements include:

- Live cloud deployment.
- Progressive Web App (PWA) support.
- Android application packaging.
- Additional platform improvements.
- Enhanced testing and documentation.
- Improved user experience and performance.

## Developer

**Saqib Azad**

Personal Software Development Project

## Purpose

CareerProof was created as an initiative for personal improvement, continuous learning, and helping other students and aspiring IT professionals understand their skills and work toward their career goals.

## License

License information will be added before the public release.