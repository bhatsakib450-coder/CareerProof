# Software Requirements Specification (SRS)
## CareerProof – AI-Powered Career and Skill Intelligence Platform

## 1. Introduction

### 1.1 Purpose

This document describes the functional and non-functional requirements of CareerProof, a full-stack web application designed to support career exploration, technical skill assessment, personalized learning, and professional development.

It defines the expected system behavior, major features, user interactions, and technical requirements.

### 1.2 Project Scope

CareerProof is a personal software development initiative intended to help individuals understand their technical skills, identify areas for improvement, and follow structured IT learning paths.

The platform also aims to provide useful career-development resources to students, beginners, and aspiring IT professionals.

### 1.3 Intended Users

- Students interested in IT careers.
- Beginners learning programming and software development.
- Self-learners improving technical skills.
- Aspiring IT professionals preparing for career opportunities.

## 2. Overall System Description

### 2.1 Product Perspective

CareerProof is a web-based client-server application.

The frontend communicates with the backend through APIs. The backend handles application logic, authentication, assessment processing, learning operations, and database interactions.

### 2.2 Product Functions

The major functions include:

- User registration and login.
- Resume analysis.
- IT career selection.
- Professional skill assessment.
- Skill gap identification.
- Personalized career roadmap.
- Structured technical lessons.
- Practical coding exercises.
- Quiz activities.
- Mini-project submissions.
- Learning progress tracking.
- Assessment history.

### 2.3 Supported Career Paths

The system currently supports:

1. Full Stack Developer
2. Frontend Developer
3. Backend Developer
4. Data Analyst
5. AI/ML Engineer
6. Software Engineer

## 3. Functional Requirements

### FR-01: User Authentication

The system shall allow users to register and log in using the implemented authentication functionality.

### FR-02: Resume Analysis

The system shall provide resume-analysis functionality using an integrated AI service.

### FR-03: Career Selection

The system shall allow users to select from the supported IT career paths.

### FR-04: Skill Assessment

The system shall allow users to report their current skill levels against the selected career requirements.

### FR-05: Skill Gap Analysis

The system shall identify potential differences between current skill levels and required skill levels.

### FR-06: Career Roadmap

The system shall connect assessment results with the relevant career learning path.

### FR-07: Structured Learning Content

The system shall organize learning content into career-specific modules and lessons.

### FR-08: Practical Exercises

The system shall provide practical activities to encourage hands-on technical learning.

### FR-09: Quiz Functionality

The system shall allow learners to attempt quizzes associated with learning activities.

### FR-10: Mini-Project Submission

The system shall provide functionality for submitting mini-project activities.

### FR-11: Learning Progress

The system shall store and retrieve individual learning progress.

### FR-12: Assessment History

The system shall maintain saved assessment records for future reference.

## 4. Non-Functional Requirements

### 4.1 Performance

The application should respond efficiently to normal user operations and API requests.

### 4.2 Security

- Authentication shall protect restricted user functionality.
- Sensitive configuration values shall be stored in environment variables.
- Passwords and authentication credentials shall not be exposed in public source code.
- API access shall follow the implemented authentication rules.

### 4.3 Reliability

The application should handle normal operations consistently and preserve saved user progress.

### 4.4 Usability

The user interface should be understandable, organized, responsive, and accessible to beginners.

### 4.5 Maintainability

The application should use organized frontend components, backend modules, and reusable learning structures.

### 4.6 Scalability

The architecture should allow future improvements, additional learning content, and additional career-related functionality.

### 4.7 Compatibility

The web application should support modern browsers and responsive screen layouts.

## 5. External Interface Requirements

### 5.1 User Interface

The system provides a web-based interface for registration, dashboard navigation, assessments, learning activities, and progress viewing.

### 5.2 Software Interfaces

The application uses:

- React frontend.
- FastAPI backend.
- PostgreSQL database.
- SQLAlchemy database integration.
- AI service integration through the Groq API.

### 5.3 Communication Interfaces

The frontend communicates with the backend through HTTP-based API requests.

## 6. Hardware Requirements

Minimum development environment:

- Computer or laptop.
- 8 GB RAM recommended.
- Modern multi-core processor.
- Internet connection.
- Sufficient storage for project dependencies and database software.

## 7. Software Requirements

- Windows, Linux, or macOS.
- Python.
- Node.js and npm.
- PostgreSQL.
- Visual Studio Code or another code editor.
- Modern web browser.
- Git.

## 8. Data Requirements

The application uses a relational database to manage relevant information, including:

- User accounts.
- Career information.
- Learning modules.
- Lessons.
- Skill assessments.
- Assessment history.
- Learning progress.
- Practical activity records.

The exact database structure is documented separately in the Database Design document.

## 9. Constraints and Assumptions

- Internet connectivity may be required for AI-powered services.
- AI-generated insights should be treated as guidance rather than guaranteed professional evaluations.
- Assessment results depend on the information provided by users.
- Some future enhancements may require additional infrastructure and development.

## 10. Future Requirements

Potential future requirements include:

- Progressive Web App support.
- Android application.
- Cloud deployment.
- Enhanced analytics.
- Additional career paths and learning capabilities.

These features are planned enhancements and are not represented as currently implemented.

## 11. Conclusion

This Software Requirements Specification defines the major functional and technical expectations of CareerProof.

It provides a foundation for understanding the system, maintaining the application, testing its functionality, and planning future improvements.

---

**Document:** Software Requirements Specification

**Project:** CareerProof

**Document Version:** 1.0