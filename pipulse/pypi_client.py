import requests


def get_package_info(package_name):
    url = f"https://pypi.org/pypi/{package_name}/json"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    latest_version = data["info"]["version"]

    project_urls = data["info"].get("project_urls", {})

    repository_url = (
        project_urls.get("Source")
        or project_urls.get("Homepage")
    )

    return {
        "latest_version": latest_version,
        "repository_url": repository_url
    }