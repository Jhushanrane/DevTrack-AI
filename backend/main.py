from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from backend.github_api import (
    get_github_profile,
    get_repositories
)

from backend.analyzer import analyze_repositories
from backend.skill_detector import detect_skills
from backend.recommender import recommend_skills
from backend.database import save_analysis, get_history


app = FastAPI(title="DevTrack AI")

BASE_DIR = Path(__file__).resolve().parent.parent

FRONTEND_DIR = BASE_DIR / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


@app.get("/")
def home():

    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/dashboard")
def dashboard():

    return FileResponse(FRONTEND_DIR / "dashboard.html")


@app.get("/api/analyze/{username}")
def analyze(username: str):

    try:

        profile = get_github_profile(username)

        repositories = get_repositories(username)

        analysis = analyze_repositories(repositories)

        skills = detect_skills(repositories)

        recommendations = recommend_skills(skills)

        result = {
            "profile": profile,
            "analysis": analysis,
            "skills": skills,
            "recommendations": recommendations
        }

        save_analysis(username, result)

        return result

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get("/api/history")
def history():

    return get_history()