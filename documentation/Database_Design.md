# Database Design – CareerProof

## 1. Introduction

CareerProof uses PostgreSQL as its relational database management system. SQLAlchemy is used as the Object-Relational Mapping (ORM) tool to define database tables and interact with stored data.

The database stores user accounts, professional career information, skill assessments, project analysis history, resume analysis history, and examination-related information.

## 2. Database Management System

- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Backend:** Python with FastAPI
- **Database Connection:** SQLAlchemy database engine
- **Table Creation:** SQLAlchemy `Base.metadata.create_all()`

## 3. Database Tables

The following 10 tables are defined in the inspected `backend/models.py` file.

### 3.1 Users Table

**Table Name:** `users`

Stores registered user account information.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| full_name | String(100) | NOT NULL |
| email | String(150) | UNIQUE, indexed, NOT NULL |
| hashed_password | String(255) | NOT NULL |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.2 Exams Table

**Table Name:** `exams`

Stores examination information.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| exam_name | String(200) | NOT NULL |
| organization | String(150) | Nullable |
| region | String(100) | Nullable |
| syllabus_source_url | Text | Nullable |
| syllabus_version | String(100) | Nullable |
| exam_pattern | JSON | Nullable |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.3 Questions Table

**Table Name:** `questions`

Stores examination questions and their answer information.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| exam_id | Integer | Foreign Key → exams.id, NOT NULL |
| subject | String(150) | NOT NULL |
| topic | String(200) | Nullable |
| difficulty | String(50) | Nullable |
| question_text | Text | NOT NULL |
| options | JSON | NOT NULL |
| correct_answer | String(500) | NOT NULL |
| explanation | Text | Nullable |
| source_type | String(100) | Nullable |
| source_url | Text | Nullable |
| is_verified | Boolean | Default: False |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.4 Test Attempts Table

**Table Name:** `test_attempts`

Stores users' examination test attempts and results.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| user_id | Integer | Foreign Key → users.id, NOT NULL |
| exam_id | Integer | Foreign Key → exams.id, NOT NULL |
| total_questions | Integer | Default: 0 |
| correct_answers | Integer | Default: 0 |
| score_percentage | Integer | Default: 0 |
| status | String(50) | Default: in_progress |
| started_at | DateTime | Automatically assigned current timestamp |
| completed_at | DateTime | Nullable |

### 3.5 Attempt Answers Table

**Table Name:** `attempt_answers`

Stores answers submitted during examination attempts.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| attempt_id | Integer | Foreign Key → test_attempts.id, NOT NULL |
| question_id | Integer | Foreign Key → questions.id, NOT NULL |
| selected_answer | String(500) | Nullable |
| is_correct | Boolean | Nullable |
| answered_at | DateTime | Automatically assigned current timestamp |

### 3.6 Professional Careers Table

**Table Name:** `professional_careers`

Stores available professional career paths.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| career_name | String(200) | UNIQUE, NOT NULL |
| description | Text | Nullable |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.7 Professional Skills Table

**Table Name:** `professional_skills`

Stores skills associated with professional career paths.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| career_id | Integer | Foreign Key → professional_careers.id, NOT NULL |
| skill_name | String(150) | NOT NULL |
| required_level | String(50) | NOT NULL |
| topics | JSON | Nullable |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.8 Professional Assessments Table

**Table Name:** `professional_assessments`

Stores users' professional skill assessment history.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| user_id | Integer | Foreign Key → users.id, NOT NULL |
| career_id | Integer | Foreign Key → professional_careers.id, NOT NULL |
| overall_readiness | Integer | Default: 0 |
| total_skills | Integer | Default: 0 |
| skill_gaps | Integer | Default: 0 |
| skill_results | JSON | NOT NULL |
| assessment_type | String(50) | Default: self_assessment |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.9 Project Analysis History Table

**Table Name:** `project_analysis_history`

Stores information and analysis results of users' GitHub projects.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| user_id | Integer | Foreign Key → users.id, indexed, NOT NULL |
| project_name | String(200) | NOT NULL |
| description | Text | Nullable |
| owner | String(150) | Nullable |
| github_url | Text | NOT NULL |
| visibility | String(50) | Nullable |
| stars | Integer | Default: 0 |
| forks | Integer | Default: 0 |
| default_branch | String(100) | Nullable |
| languages | JSON | Nullable |
| total_files | Integer | Default: 0 |
| root_files | JSON | Nullable |
| readme_preview | Text | Nullable |
| improvement_suggestions | JSON | Nullable |
| created_at | DateTime | Automatically assigned current timestamp |

### 3.10 Resume Analysis History Table

**Table Name:** `resume_analysis_history`

Stores users' resume analysis history and detected skills.

| Column | Data Type | Constraints / Description |
|---|---|---|
| id | Integer | Primary Key, indexed |
| user_id | Integer | Foreign Key → users.id, indexed, NOT NULL |
| filename | String(255) | NOT NULL |
| skills | JSON | Nullable |
| ai_analysis | JSON | NOT NULL |
| created_at | DateTime | Automatically assigned current timestamp |

## 4. Primary Key and Foreign Key Relationships

Every table has an integer primary key named `id`.

The following foreign key relationships are defined in the inspected models:

1. `questions.exam_id` → `exams.id`
2. `test_attempts.user_id` → `users.id`
3. `test_attempts.exam_id` → `exams.id`
4. `attempt_answers.attempt_id` → `test_attempts.id`
5. `attempt_answers.question_id` → `questions.id`
6. `professional_skills.career_id` → `professional_careers.id`
7. `professional_assessments.user_id` → `users.id`
8. `professional_assessments.career_id` → `professional_careers.id`
9. `project_analysis_history.user_id` → `users.id`
10. `resume_analysis_history.user_id` → `users.id`

## 5. Database Relationship Diagram

The following diagram represents the foreign key relationships defined in `backend/models.py`.

```mermaid
erDiagram
    USERS ||--o{ TEST_ATTEMPTS : creates
    USERS ||--o{ PROFESSIONAL_ASSESSMENTS : completes
    USERS ||--o{ PROJECT_ANALYSIS_HISTORY : has
    USERS ||--o{ RESUME_ANALYSIS_HISTORY : has

    EXAMS ||--o{ QUESTIONS : contains
    EXAMS ||--o{ TEST_ATTEMPTS : used_for

    TEST_ATTEMPTS ||--o{ ATTEMPT_ANSWERS : contains
    QUESTIONS ||--o{ ATTEMPT_ANSWERS : answered_in

    PROFESSIONAL_CAREERS ||--o{ PROFESSIONAL_SKILLS : requires
    PROFESSIONAL_CAREERS ||--o{ PROFESSIONAL_ASSESSMENTS : assessed_for
```

## 6. Use of JSON Data Type

CareerProof uses PostgreSQL JSON columns for storing structured information that may contain multiple values.

Examples include:

- Examination patterns
- Question options
- Professional skill topics
- Assessment skill results
- GitHub project languages and root files
- Project improvement suggestions
- Resume detected skills and AI analysis

This allows structured data to be stored without creating separate columns for every variable item.

## 7. Data Security

The database design includes the following security-related practices:

- User passwords are stored as hashed passwords rather than plain text.
- User email addresses are unique.
- Foreign keys connect related records.
- User-specific assessment and history records contain user IDs.
- Protected backend operations use JWT-based authentication.

Actual security also depends on the backend authentication, authorization, configuration, and deployment implementation.

## 8. Database Initialization

The backend initializes the SQLAlchemy models and creates missing database tables through:

```python
Base.metadata.create_all(bind=engine)
```

This operation is called during application startup.

## 9. Conclusion

The CareerProof database provides structured storage for user accounts, professional career and skill assessments, project analysis history, resume analysis history, and examination-related data.

PostgreSQL and SQLAlchemy provide the database foundation for the platform's backend operations and data management.

**Documentation Scope:** This document describes the 10 SQLAlchemy models inspected in `backend/models.py`. Additional database models defined in other backend files are not included in this version and should be documented after those files are reviewed.