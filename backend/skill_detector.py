import json
from pathlib import Path


def detect_skills(repositories):

    skills_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "skills.json"
    )

    with open(skills_path, "r", encoding="utf-8") as file:
        skill_data = json.load(file)

    detected_skills = set()

    for repo in repositories:

        repo_name = repo.get("name") or ""
        description = repo.get("description") or ""
        language = repo.get("language") or ""
        topics = " ".join(repo.get("topics") or [])

        text = (
            f"{repo_name} {description} "
            f"{language} {topics}"
        ).lower()

        for category, skills in skill_data.items():

            for skill in skills:

                if skill.lower() in text:
                    detected_skills.add(skill)

    return sorted(detected_skills)