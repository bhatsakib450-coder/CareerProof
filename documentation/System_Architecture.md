# System Architecture
## CareerProof – AI-Powered Career and Skill Intelligence Platform

## 1. Introduction

CareerProof follows a client-server architecture in which the frontend, backend, database, and external AI service work together to provide career assessment and technical learning functionality.

The architecture separates user interface operations from backend processing and data storage.

## 2. High-Level Architecture

The application consists of four main layers:

1. Presentation Layer – React.js frontend.
2. Application Layer – FastAPI backend.
3. Data Layer – PostgreSQL database.
4. AI Integration Layer – External AI service through Groq API.

### Architecture Diagram

```mermaid
flowchart TD
    U[User]
    F[React.js Frontend]
    A[FastAPI Backend]
    S[SQLAlchemy ORM]
    D[(PostgreSQL Database)]
    AI[Groq AI Service]

    U --> F
    F <-->|HTTP API Requests and Responses| A
    A --> S
    S <-->|Database Operations| D
    A <-->|AI Requests and Responses| AI
```

## 3. Frontend Architecture

### Technology
- React.js
- JavaScript
- HTML5
- CSS3
- Vite

### Responsibilities

The frontend provides the user-facing interface and manages interactions.

Its responsibilities include:

- User registration and login screens.
- Dashboard and navigation.
- Career selection.
- Professional skill assessment.
- Skill gap analysis results.
- Career roadmap presentation.
- Learning modules and lessons.
- Practical coding workspace.
- Quiz and mini-project interactions.
- Learning progress display.
- Assessment history.

The frontend communicates with the backend through HTTP API requests.

## 4. Backend Architecture

### Technology
- Python
- FastAPI
- SQLAlchemy
- JWT Authentication

### Responsibilities

The backend manages application logic and data operations.

Its responsibilities include:

- Authentication and authorization.
- Resume-analysis processing.
- Career information management.
- Professional skill assessment.
- Skill gap calculations.
- Learning content delivery.
- Quiz and project submission processing.
- Learning progress management.
- Assessment history retrieval.
- Database communication.
- External AI service integration.

## 5. Database Architecture

### Technology
PostgreSQL with SQLAlchemy ORM.

The database provides persistent storage for application information.

Major data categories include:

- User information.
- Career records.
- Professional skills.
- Assessment records.
- Learning modules.
- Lesson content.
- Quiz-related information.
- Learning progress.
- Project submission records.

SQLAlchemy provides the object-relational mapping layer between the backend application and PostgreSQL.

The detailed database design is documented separately.

## 6. AI Integration Architecture

CareerProof integrates an external AI service through the Groq API for supported AI-powered functionality.

The integration is intended to support operations such as resume analysis and career-related insights.

The backend manages communication with the external service so that secret API credentials are not exposed in frontend code.

AI-generated outputs are intended to provide guidance and should not be treated as guaranteed professional assessments.

## 7. Authentication and Security Architecture

The application uses JWT-based authentication.

The general authentication flow is:

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant Backend
    participant Database

    User->>Frontend: Enter login credentials
    Frontend->>Backend: Send login request
    Backend->>Database: Verify user information
    Database-->>Backend: Return matching user
    Backend-->>Frontend: Return authentication response
    Frontend-->>User: Display authenticated dashboard
```

Sensitive configuration values are maintained through environment variables.

## 8. Data Flow

### 8.1 User Authentication

1. User enters registration or login information.
2. Frontend sends the request to the backend.
3. Backend processes the request.
4. Database operations verify or store relevant information.
5. Backend returns the authentication response.

### 8.2 Skill Assessment

1. User selects an IT career.
2. User provides current skill levels.
3. Frontend submits the assessment.
4. Backend processes assessment information.
5. Results and priorities are generated.
6. Assessment information is saved.
7. Results are displayed to the user.

### 8.3 Learning Progress

1. User opens a career-specific lesson.
2. The frontend retrieves the learning content.
3. User completes the required learning activities.
4. Progress information is submitted to the backend.
5. Backend stores progress in PostgreSQL.
6. Saved progress is retrieved when the user returns.

### 8.4 Resume Analysis

1. User submits a resume.
2. Frontend sends it to the backend.
3. Backend processes the resume.
4. Supported AI integration is used for analysis.
5. The result is returned to the frontend.

## 9. Deployment Architecture

The intended production architecture separates the frontend, backend, and database.

```mermaid
flowchart TD
    B[Web Browser]
    H[Frontend Hosting]
    API[Backend Hosting]
    DB[(Managed PostgreSQL)]
    AI[Groq API]

    B --> H
    H <-->|HTTPS API| API
    API <--> DB
    API <--> AI
```

This represents the planned deployment structure. Actual hosting providers and production configuration will be documented after deployment.

## 10. Architecture Benefits

- Separation of frontend and backend responsibilities.
- Centralized application logic.
- Persistent relational data storage.
- Reusable frontend components.
- Structured API communication.
- Easier maintenance and future development.
- Ability to integrate external AI services.

## 11. Conclusion

CareerProof uses a modular client-server architecture combining React.js, FastAPI, PostgreSQL, SQLAlchemy, and external AI integration.

This architecture provides a foundation for career assessment, structured learning, practical activities, and future platform improvements.

---

**Document:** System Architecture

**Project:** CareerProof

**Document Version:** 1.0