# DevTrack AI
![Automated Tests](https://github.com/Jhushanrane/DevTrack-AI/actions/workflows/tests.yml/badge.svg)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

A full-stack GitHub developer analytics platform that
analyzes repositories, detects technical skills and
provides personalized skill recommendations.

## Dashboard Preview

![DevTrack AI Dashboard](./screenshots/dashboard.png)

## Features

- GitHub profile analysis
- Repository statistics
- Stars and forks tracking
- Programming language visualization
- Automatic technical skill detection
- Personalized skill recommendations
- SQLite analysis history
- Automated unit testing
## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Frontend]
    B --> C[FastAPI Backend]
    C --> D[GitHub API]
    D --> E[Repository Data]
    E --> F[Skill Detection Engine]
    F --> G[Recommendation Engine]
    G --> H[SQLite Database]
    G --> I[Dashboard]
    I --> J[Charts and Analytics]
```

## Tech Stack

- Frontend: HTML, CSS, JavaScript
- Backend: Python, FastAPI
- Database: SQLite
- Visualization: Chart.js
- API: GitHub REST API
- Testing: Pytest

## Project Structure

DevTrack-AI/
├── backend/
├── frontend/
├── data/
├── tests/
├── screenshots/
├── requirements.txt
└── README.md
## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Frontend Dashboard]
    B --> C[FastAPI Backend]
    C --> D[GitHub API]
    D --> E[Repository Data]
    E --> F[Analyzer]
    F --> G[Skill Detector]
    G --> H[Recommendation Engine]
    H --> I[SQLite Database]
    H --> J[Dashboard Results]
    J --> B
```

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies.

pip install -r requirements.txt

## Run the Application

python -m uvicorn backend.main:app --reload

Open http://127.0.0.1:8000

## Run Tests

python -m pytest tests/ -v

## Future Improvements

- AI-powered skill recommendations
- GitHub authentication
- Resume generation
- Developer performance scoring
- Cloud deployment

## Author

Jhushan Rane