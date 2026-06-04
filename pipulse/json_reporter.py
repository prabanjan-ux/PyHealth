import json


def generate_json(results, filename):

    if not results:
        project_score = 0
    else:
        project_score = round(
            sum(
                package["health_score"]
                for package in results
            ) / len(results)
        )

    report = {
        "project_health_score": project_score,
        "package_count": len(results),
        "packages": results
    }

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            report,
            file,
            indent=4
        )

    print(
        f"JSON report generated: {filename}"
    )