# Test Cases – CareerProof

## 1. Introduction

This document describes the test cases designed to verify the functionality, reliability, and basic security of the CareerProof application.

Testing focuses on user authentication, professional skill assessment, learning activities, progress tracking, resume analysis, project analysis, and database operations.

## 2. Testing Environment

| Component | Technology |
|---|---|
| Operating System | Windows 11 |
| Frontend | React.js |
| Backend | Python FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| API Testing | FastAPI Swagger UI |
| Development Tools | Visual Studio Code |
| Frontend Development Server | Vite |

## 3. Functional Test Cases

### TC-01: User Registration

- **Objective:** Verify that a new user can register.
- **Input:** Valid name, email, and password.
- **Expected Result:** User account should be created successfully.
- **Status:** Tested successfully.

### TC-02: Duplicate Email Registration

- **Objective:** Verify that an existing email cannot be registered again.
- **Input:** An already registered email address.
- **Expected Result:** The system should reject duplicate registration.
- **Status:** Implemented; further testing required.

### TC-03: User Login

- **Objective:** Verify user authentication.
- **Input:** Valid registered email and password.
- **Expected Result:** Login should succeed and return an access token.
- **Status:** Tested successfully.

### TC-04: Invalid Login

- **Objective:** Verify that incorrect credentials are rejected.
- **Input:** Incorrect email or password.
- **Expected Result:** The system should return an authentication error.
- **Status:** Implemented; further testing required.

### TC-05: Professional Career Selection

- **Objective:** Verify career selection in the professional skill assessment module.
- **Input:** One of the six available IT career paths.
- **Expected Result:** The selected career should open its corresponding assessment.
- **Status:** Tested successfully.

### TC-06: Professional Skill Assessment

- **Objective:** Verify skill assessment and readiness calculation.
- **Input:** User-selected skill levels.
- **Expected Result:** The system should calculate an initial career readiness estimate and display skill priorities.
- **Status:** Tested successfully.

### TC-07: Assessment History

- **Objective:** Verify that assessment records are saved.
- **Input:** Submit a professional skill assessment.
- **Expected Result:** Assessment history should be stored and displayed.
- **Status:** Tested successfully.

### TC-08: Learning Content Display

- **Objective:** Verify that learning modules and lessons are available.
- **Input:** Select an IT career and open its learning section.
- **Expected Result:** Relevant modules, lessons, explanations, code examples, exercises, quizzes, and mini projects should appear.
- **Status:** Tested successfully.

### TC-09: Lesson Completion

- **Objective:** Verify lesson completion tracking.
- **Input:** Complete a lesson.
- **Expected Result:** The lesson should be marked as completed.
- **Status:** Tested successfully.

### TC-10: Learning Progress Persistence

- **Objective:** Verify that learning progress remains saved after refreshing the page.
- **Input:** Complete a lesson and refresh the browser.
- **Expected Result:** Previously completed lessons should remain completed.
- **Status:** Tested successfully.

### TC-11: Career-wise Progress Separation

- **Objective:** Verify that progress is maintained separately for different careers.
- **Input:** Complete lessons in one career and open another career.
- **Expected Result:** Progress from one career should not incorrectly appear in another.
- **Status:** Tested successfully.

### TC-12: Quiz Submission

- **Objective:** Verify quiz submission and result processing.
- **Input:** Submit answers to a lesson quiz.
- **Expected Result:** The system should process the submitted answers and display the result.
- **Status:** Tested successfully.

### TC-13: Mini Project Submission

- **Objective:** Verify practical mini project submission.
- **Input:** Complete and submit a lesson-based mini project.
- **Expected Result:** The project submission should be processed and associated progress should be updated.
- **Status:** Tested successfully.

### TC-14: Resume Upload and Analysis

- **Objective:** Verify PDF resume analysis.
- **Input:** Upload a valid PDF resume.
- **Expected Result:** The system should extract resume text, detect skills, request AI analysis, and save the result.
- **Status:** Tested successfully in the development environment.

### TC-15: Resume Analysis History

- **Objective:** Verify saved resume analysis records.
- **Input:** Open resume analysis history.
- **Expected Result:** Previous analysis records should be displayed.
- **Status:** Tested successfully.

### TC-16: GitHub Project Analysis

- **Objective:** Verify GitHub project analysis functionality.
- **Input:** Submit a valid GitHub repository URL.
- **Expected Result:** The system should retrieve available repository information and generate project analysis.
- **Status:** Implemented; further testing required.

## 4. Backend and Database Test Cases

| Test ID | Test Description | Expected Result | Status |
|---|---|---|---|
| TC-17 | Backend startup | FastAPI application starts successfully | Tested |
| TC-18 | Database connection | PostgreSQL connection succeeds | Tested |
| TC-19 | Database table initialization | SQLAlchemy creates missing model tables | Implemented |
| TC-20 | JWT authentication | Protected endpoints validate access tokens | Implemented |
| TC-21 | User-specific history | Records are retrieved for the authenticated user | Implemented |

## 5. Testing Summary

Testing has been performed on the major working features of CareerProof in the local development environment.

The verified tests include user registration and login, professional skill assessment, learning content, lesson completion, progress persistence, quiz submission, mini project submission, and resume analysis history.

Some additional cases require further testing before the application is released publicly.

## 6. Conclusion

The test cases provide a structured approach to checking CareerProof's functionality and identifying issues before deployment.

Further testing will be performed during security review, integration testing, and live deployment.