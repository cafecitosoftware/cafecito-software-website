"""Refresh public Oreo Flavors statistics at build time; never require GitHub access."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://api.github.com/repos/cafecitosoftware/oreo-flavors"
OUTPUT = Path("data/github_stats.json")
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "CafecitoSoftware-website"}
token = os.getenv("GH_TOKEN")
if token:
    HEADERS["Authorization"] = f"Bearer {token}"

def get(url):
    with urlopen(Request(url, headers=HEADERS), timeout=8) as response:
        return json.load(response)

def nonnegative(value):
    if type(value) is not int or value < 0:
        raise ValueError("Invalid GitHub count")
    return value

def main():
    OUTPUT.unlink(missing_ok=True)
    try:
        repo = get(API)
        data = {
            "stars": nonnegative(repo["stargazers_count"]),
            "forks": nonnegative(repo["forks_count"]),
            "as_of": datetime.now(timezone.utc).date().isoformat(),
        }
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, KeyError, TypeError):
        print("GitHub statistics unavailable; omitting counts.")
        return
    try:
        contributors = 0
        for page in range(1, 11):
            records = get(f"{API}/contributors?per_page=100&page={page}")
            if not isinstance(records, list):
                raise ValueError("Invalid contributor response")
            contributors += len(records)
            if len(records) < 100:
                data["contributors"] = contributors
                break
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, TypeError):
        print("Contributor count unavailable; omitting it.")
    OUTPUT.write_text(json.dumps(data) + "\n", encoding="utf-8")
    print("Public GitHub statistics refreshed.")

if __name__ == "__main__":
    main()
