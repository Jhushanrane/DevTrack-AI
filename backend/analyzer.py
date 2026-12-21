from collections import Counter


def analyze_repositories(repositories):

    total_repositories = len(repositories)

    total_stars = 0
    total_forks = 0

    languages = []

    for repo in repositories:

        total_stars += repo.get("stargazers_count", 0)

        total_forks += repo.get("forks_count", 0)

        language = repo.get("language")

        if language:
            languages.append(language)

    language_count = dict(Counter(languages))

    return {
        "total_repositories": total_repositories,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": language_count
    }