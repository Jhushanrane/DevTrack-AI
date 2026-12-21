def recommend_skills(detected_skills):

    skill_recommendations = {
        "Python": [
            "Machine Learning",
            "Django",
            "FastAPI"
        ],

        "Java": [
            "Spring Boot",
            "Microservices"
        ],

        "HTML": [
            "CSS",
            "JavaScript",
            "React"
        ],

        "JavaScript": [
            "React",
            "Node.js",
            "TypeScript"
        ],

        "SQL": [
            "PostgreSQL",
            "Database Design"
        ],

        "C++": [
            "Data Structures",
            "Algorithms"
        ],

        "Machine Learning": [
            "Deep Learning",
            "TensorFlow"
        ],

        "Arduino": [
            "ESP32",
            "Embedded Systems"
        ]
    }

    recommendations = set()

    for skill in detected_skills:

        if skill in skill_recommendations:

            for new_skill in skill_recommendations[skill]:

                if new_skill not in detected_skills:
                    recommendations.add(new_skill)

    return sorted(recommendations)