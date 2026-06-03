import requests

import re


def parse_github_url(url):

    match = re.search(
        r"github\.com/([^/]+)/([^/]+)",
        url.replace(".git", "")
    )

    if not match:
        return None, None

    owner = match.group(1)
    repo = match.group(2).rstrip("/")

    return owner, repo

def get_repository_info(owner, repo):

    url = f"https://api.github.com/repos/{owner}/{repo}"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "open_issues": data["open_issues_count"],
        "updated_at": data["updated_at"]
    }

