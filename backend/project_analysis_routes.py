
import os
import json
import base64
import urllib.request
import urllib.error

from urllib.parse import urlparse

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from database import get_db
from models import User, ProjectAnalysisHistory
from auth import SECRET_KEY, ALGORITHM


router = APIRouter(
    prefix="/project-analysis",
    tags=["Project Analysis"]
)

security = HTTPBearer(auto_error=False)


# Authentication
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Please login to access project analysis."
        )

    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Invalid authentication token."
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired login token."
        )

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User account not found."
        )

    return user


class ProjectAnalysisRequest(BaseModel):
    github_url: HttpUrl


# GitHub API Request
def github_request(api_url):

    github_token = os.getenv("GITHUB_TOKEN")

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "CareerProof-Project-Analyzer"
    }

    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    request = urllib.request.Request(
        api_url,
        headers=headers
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=15
        ) as response:

            return json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as e:

        if e.code == 404:
            raise HTTPException(
                status_code=404,
                detail="Repository not found or it is private."
            )

        if e.code == 401:
            raise HTTPException(
                status_code=500,
                detail="GitHub authentication failed. Please check GITHUB_TOKEN in Render."
            )

        if e.code == 403:

            if e.headers.get("X-RateLimit-Remaining") == "0":
                raise HTTPException(
                    status_code=429,
                    detail="GitHub API rate limit reached. Please try later."
                )

            raise HTTPException(
                status_code=403,
                detail="GitHub denied the request. Please check repository access and token permissions."
            )

        raise HTTPException(
            status_code=502,
            detail="Unable to fetch repository information from GitHub."
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="GitHub connection failed. Please try again."
        )


# Analyze GitHub Project
@router.post("/analyze")
def analyze_project(
    data: ProjectAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    parsed_url = urlparse(str(data.github_url))

    if parsed_url.hostname not in [
        "github.com",
        "www.github.com"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Please provide a valid GitHub repository URL."
        )

    parts = [
        part for part in parsed_url.path.strip("/").split("/")
        if part
    ]

    if len(parts) != 2:
        raise HTTPException(
            status_code=400,
            detail="Please provide a repository link, not a profile link."
        )

    owner, repo = parts
    repo = repo.removesuffix(".git")

    api_base = (
        f"https://api.github.com/repos/{owner}/{repo}"
    )

    repository = github_request(api_base)

    languages = github_request(
        api_base + "/languages"
    )

    root_files = github_request(
        api_base + "/contents"
    )

    readme_text = ""

    try:
        readme = github_request(
            api_base + "/readme"
        )

        readme_text = base64.b64decode(
            readme.get("content", "")
        ).decode(
            "utf-8",
            errors="replace"
        )

    except HTTPException as e:

        if e.status_code != 404:
            raise

    suggestions = []

    file_names = [
        item.get("name", "")
        for item in root_files
    ]

    if not readme_text.strip():
        suggestions.append(
            "Add a README file explaining the project."
        )

    if not any(
        name.lower() in [
            "license",
            "license.md",
            "license.txt"
        ]
        for name in file_names
    ):
        suggestions.append(
            "Consider adding a LICENSE file."
        )

    if not any(
        name.lower() in [
            "test",
            "tests",
            "__tests__"
        ]
        for name in file_names
    ):
        suggestions.append(
            "Consider adding a testing folder."
        )

    if not languages:
        suggestions.append(
            "Add source code files to make the project languages identifiable."
        )

    if not suggestions:
        suggestions.append(
            "Continue improving documentation, testing and code quality."
        )

    project_data = {
        "name": repository.get("name"),
        "description": repository.get("description"),
        "owner": repository.get("owner", {}).get("login"),
        "github_url": repository.get("html_url"),
        "visibility": repository.get("visibility"),
        "stars": repository.get("stargazers_count"),
        "forks": repository.get("forks_count"),
        "default_branch": repository.get("default_branch")
    }

    readme_preview = readme_text[:3000]

    root_file_names = [
        item.get("name")
        for item in root_files
    ]

    # Save analysis in database
    try:

        history_record = ProjectAnalysisHistory(
            user_id=current_user.id,
            project_name=project_data["name"] or "Unknown Project",
            description=project_data["description"],
            owner=project_data["owner"],
            github_url=project_data["github_url"],
            visibility=project_data["visibility"],
            stars=project_data["stars"] or 0,
            forks=project_data["forks"] or 0,
            default_branch=project_data["default_branch"],
            languages=languages,
            total_files=len(root_files),
            root_files=root_file_names,
            readme_preview=readme_preview,
            improvement_suggestions=suggestions
        )

        db.add(history_record)
        db.commit()
        db.refresh(history_record)

    except Exception as e:

        db.rollback()

        print(
            "PROJECT ANALYSIS SAVE ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail="Project analysis was completed but could not be saved."
        )

    return {
        "message": "Project analyzed and saved successfully!",
        "history_id": history_record.id,
        "project": project_data,
        "languages": languages,
        "total_files": len(root_files),
        "root_files": root_file_names,
        "readme_preview": readme_preview,
        "improvement_suggestions": suggestions
    }


# Get Logged-in User's Project Analysis History
@router.get("/history")
def get_project_analysis_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    history = db.query(ProjectAnalysisHistory).filter(
        ProjectAnalysisHistory.user_id == current_user.id
    ).order_by(
        ProjectAnalysisHistory.created_at.desc()
    ).limit(50).all()

    return {
        "message": "Project analysis history retrieved successfully!",
        "total_records": len(history),
        "history": [
            {
                "id": item.id,
                "project_name": item.project_name,
                "description": item.description,
                "owner": item.owner,
                "github_url": item.github_url,
                "visibility": item.visibility,
                "stars": item.stars,
                "forks": item.forks,
                "default_branch": item.default_branch,
                "languages": item.languages,
                "total_files": item.total_files,
                "root_files": item.root_files,
                "readme_preview": item.readme_preview,
                "improvement_suggestions": item.improvement_suggestions,
                "created_at": item.created_at
            }
            for item in history
        ]
    }
