from backend.analyzer import analyze_repositories


def test_analyze_repositories():
    repositories = [
        {
            "language": "Python",
            "stargazers_count": 10,
            "forks_count": 3
        },
        {
            "language": "Java",
            "stargazers_count": 5,
            "forks_count": 2
        }
    ]

    result = analyze_repositories(repositories)

    assert result["total_repositories"] == 2
    assert result["total_stars"] == 15
    assert result["total_forks"] == 5
    assert result["languages"]["Python"] == 1
    assert result["languages"]["Java"] == 1


def test_empty_repositories():
    result = analyze_repositories([])

    assert result["total_repositories"] == 0
    assert result["total_stars"] == 0
    assert result["total_forks"] == 0
    assert result["languages"] == {}