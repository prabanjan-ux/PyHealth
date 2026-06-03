import requests


def get_vulnerabilities(package_name, version):
    url = "https://api.osv.dev/v1/query"

    payload = {
        "version": version,
        "package": {
            "name": package_name,
            "ecosystem": "PyPI"
        }
    }

    response = requests.post(url, json=payload)

    if response.status_code != 200:
        return []

    data = response.json()

    return data.get("vulns", [])