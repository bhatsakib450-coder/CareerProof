# API Documentation – CareerProof

## 1. Introduction

CareerProof provides a RESTful API developed using FastAPI and Python. The API connects the React frontend with the backend services and PostgreSQL database.

It handles user authentication, resume analysis, examination question management, diagnostic tests, professional career assessments, project analysis, and learning-related operations.

## 2. API Base URL

**Local Development URL:**

```text
http://127.0.0.1:8000
```

**API Documentation (Swagger UI):**

```text
http://127.0.0.1:8000/docs
```

**Alternative API Documentation:**

```text
http://127.0.0.1:8000/redoc
```

## 3. Authentication

CareerProof uses JSON Web Token (JWT) authentication.

After successful login, the backend returns an access token.

Protected endpoints require the following HTTP header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

The token identifies the authenticated user.

### Authentication Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/register` | Registers a new user | Not required |
| POST | `/login` | Authenticates a user and returns an access token | Not required |

### 3.1 User Registration

**Endpoint:** `/register`

**Method:** POST

**Purpose:** Creates a new user account.

**Request Body:**

```json
{
  "full_name": "Example User",
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response:** Returns the registered user's information.

**Possible Error:**
- HTTP 400 – Email already registered.

### 3.2 User Login

**Endpoint:** `/login`

**Method:** POST

**Purpose:** Verifies user credentials and generates a JWT access token.

**Request Body:**

```json
{
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response includes:**
- Login message
- Access token
- Token type
- User ID
- Full name
- Email

**Possible Error:**
- HTTP 401 – Invalid email or password.

## 4. General Endpoints

### 4.1 Home Endpoint

| Property | Details |
|---|---|
| Method | GET |
| Endpoint | `/` |
| Authentication | Not required |
| Purpose | Checks whether the backend is running |

### 4.2 Database Connection Test

| Property | Details |
|---|---|
| Method | GET |
| Endpoint | `/database-test` |
| Authentication | Not required |
| Purpose | Checks the database connection |

## 5. Resume Analyzer APIs

### 5.1 Analyze Resume

| Property | Details |
|---|---|
| Method | POST |
| Endpoint | `/analyze-resume` |
| Authentication | Required |
| Content Type | Multipart Form Data |

**Purpose:**

Uploads a PDF resume, extracts readable text, detects technical skills, requests AI-based analysis, and saves the analysis history.

**Input:**
- PDF resume file.

**Response includes:**
- Analysis message
- History record ID
- Uploaded filename
- Detected skills
- AI analysis

**Validation and Error Responses:**
- HTTP 400 – Invalid file type, empty file, invalid PDF, or unreadable text.
- HTTP 413 – File exceeds the 5 MB limit.
- HTTP 401 – Missing or invalid authentication.
- HTTP 502 – AI analysis failed.
- HTTP 500 – Analysis history could not be saved.

### 5.2 Get Resume Analysis History

| Property | Details |
|---|---|
| Method | GET |
| Endpoint | `/resume-analysis/history` |
| Authentication | Required |

**Purpose:**

Retrieves the authenticated user's previous resume analysis records.

**Response includes:**
- Total number of records
- Filename
- Detected skills
- AI analysis
- Creation date

The endpoint returns up to the latest 50 records.

## 6. Examination Question APIs

### 6.1 Generate Examination Questions

| Property | Details |
|---|---|
| Method | POST |
| Endpoint | `/generate-exam-questions` |
| Authentication | Not required in the inspected implementation |

**Parameters:**

| Parameter | Type | Default |
|---|---|---|
| exam_name | String | Required |
| subject | String | Required |
| topics | String | Required |
| question_count | Integer | 10 |
| difficulty | String | mixed |

**Purpose:**

Generates examination questions using the question-generation service and saves new questions in the database.

**Validation:**
- Exam name is required.
- Subject is required.
- At least one topic is required.
- Question count must be between 1 and 50.

**Response includes:**
- Examination name
- Subject
- Number of generated questions
- Number of saved questions
- Number of existing questions skipped
- Generated question data

### 6.2 Retrieve Saved Questions

| Property | Details |
|---|---|
| Method | GET |
| Endpoint | `/saved-questions` |
| Authentication | Not required in the inspected implementation |

**Parameters:**
- `exam_name` – Required.
- `subject` – Optional.

**Purpose:**

Retrieves saved questions for a selected examination and optionally filters them by subject.

**Response includes:**
- Examination name
- Subject
- Total questions
- Question text
- Options
- Correct answer
- Explanation

## 7. Diagnostic Test APIs

### 7.1 Generate Diagnostic Test

| Property | Details |
|---|---|
| Method | POST |
| Endpoint | `/generate-diagnostic-test` |
| Authentication | Required |

**Parameters:**

| Parameter | Type | Default |
|---|---|---|
| exam_name | String | Required |
| question_count | Integer | 20 |
| subject | String | Optional |

**Purpose:**

Creates a diagnostic test using saved examination questions and records the user's test attempt.

**Response includes:**
- Attempt ID
- Examination name
- Total questions
- Selected questions and options

**Possible Errors:**
- HTTP 400 – Invalid question count or insufficient available questions.
- HTTP 401 – Authentication required.
- HTTP 404 – Examination not found.

### 7.2 Submit Diagnostic Test

| Property | Details |
|---|---|
| Method | POST |
| Endpoint | `/submit-diagnostic-test` |
| Authentication | Required |

**Request Body:**

```json
{
  "attempt_id": 1,
  "answers": [
    {
      "question_id": 1,
      "selected_answer": "A"
    },
    {
      "question_id": 2,
      "selected_answer": "B"
    }
  ]
}
```

**Purpose:**

Evaluates submitted answers, calculates the score, updates the test attempt, and stores answer details.

**Response includes:**
- Attempt ID
- Total questions
- Correct answers
- Score percentage
- Completion status
- Subject-wise results
- Answer review with explanations

**Possible Errors:**
- HTTP 400 – Test already submitted, duplicate answers, or mismatched question IDs.
- HTTP 401 – Authentication required.
- HTTP 404 – Test attempt or question not found.

## 8. Additional API Modules

The backend also registers the following routers through separate route files:

| Router Module | Source File | Purpose |
|---|---|---|
| Professional Career | `professional_routes.py` | Professional career-related operations |
| Professional Assessment | `professional_assessment_routes.py` | Skill assessment operations |
| Project Analysis | `project_analysis_routes.py` | GitHub project analysis |
| Learning Engine | `learning_routes.py` | Career-based learning and lesson operations |

Their individual endpoints will be documented after reviewing the corresponding route files.

## 9. HTTP Status Codes

Common HTTP status codes used by the API include:

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Invalid request or validation error |
| 401 | Authentication required or invalid credentials |
| 404 | Requested resource not found |
| 413 | Uploaded file exceeds the permitted size |
| 500 | Internal server or database operation error |
| 502 | External AI or question-generation operation failed |

## 10. API Security

The backend implements the following security measures:

- JWT-based authentication for protected endpoints.
- Password hashing before storing user credentials.
- Email uniqueness during registration.
- User-specific access checks for diagnostic test submissions and resume history.
- PDF file type and file size validation.
- CORS configuration for the local React frontend.

## 11. Conclusion

The CareerProof API provides communication between the React frontend, FastAPI backend, PostgreSQL database, and integrated AI services.

It supports authentication, resume analysis, examination question management, diagnostic testing, professional career assessment, project analysis, and structured learning operations.

**Documentation Scope:** This version documents the endpoints visible in the inspected `backend/main.py`. The individual endpoints registered through separate router files will be added after reviewing those files.