import requests

BASE_URL = "https://api.github.com"


def get_github_profile(username):
    url = f"{BASE_URL}/users/{username}"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()


def get_repositories(username):
    url = f"{BASE_URL}/users/{username}/repos"

    response = requests.get(
        url,
        params={"per_page": 100, "sort": "updated"},
        timeout=15
    )

    response.raise_for_status()

    return response.json()