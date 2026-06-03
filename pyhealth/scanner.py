from rich.progress import track

from pyhealth.parser import parse_requirements
from pyhealth.pypi_client import get_package_info
from pyhealth.version_checker import get_status
from pyhealth.osv_client import get_vulnerabilities
from pyhealth.github_client import (
    parse_github_url,
    get_repository_info
)
from pyhealth.activity import get_activity_status
from pyhealth.health_score import calculate_health_score
from pyhealth.reporter import display_results


def scan(file_path, display=False):
    packages = parse_requirements(file_path)

    results = []

    for package in track(
        packages,
        description="Scanning packages..."
    ):

        try:
            package_info = get_package_info(
                package["name"]
            )

            if not package_info:
                results.append({
                    "name": package["name"],
                    "current_version": package["version"],
                    "latest_version": "N/A",
                    "status": "NOT FOUND",
                    "vulnerability_count": 0,
                    "stars": "N/A",
                    "activity": "UNKNOWN",
                    "health_score": 0
                })
                continue

            latest_version = package_info["latest_version"]
            repository_url = package_info["repository_url"]

            # handle unpinned packages (no version specified)
            if package["version"] == "unpinned":
                status = "Unpinned"
            else:
                status = get_status(
                    package["version"],
                    latest_version
                )

            # skip vuln check for unpinned (no version to check against)
            if package["version"] == "unpinned":
                vulnerabilities = []
            else:
                vulnerabilities = get_vulnerabilities(
                    package["name"],
                    package["version"]
                )

            stars = "N/A"
            activity = "UNKNOWN"

            if (
                repository_url
                and "github.com" in repository_url
            ):

                owner, repo = parse_github_url(
                    repository_url
                )

                github_info = get_repository_info(
                    owner,
                    repo
                )

                if github_info:
                    stars = github_info["stars"]

                    activity = get_activity_status(
                        github_info["updated_at"]
                    )

            package_data = {
                "name": package["name"],
                "current_version": package["version"],
                "latest_version": latest_version,
                "status": status,
                "vulnerability_count": len(vulnerabilities),
                "stars": stars,
                "activity": activity
            }

            package_data["health_score"] = (
                calculate_health_score(
                    package_data
                )
            )

            results.append(package_data)

        except Exception as e:
            print(
                f"Failed to scan "
                f"{package['name']}: {e}"
            )

    if display:
        display_results(results)

    return results