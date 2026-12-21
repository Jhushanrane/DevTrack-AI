# DevTrack AI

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