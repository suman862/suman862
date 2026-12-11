
import json
import os
import html
import urllib.request
import urllib.error
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "suman862"
OUTPUT = Path("assets")
OUTPUT.mkdir(parents=True, exist_ok=True)

TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "Suman-Khatri-GitHub-Profile",
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def api_get(url):
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def api_post(url, payload):
    data = json.dumps(payload).encode("utf-8")
    headers = {
        **HEADERS,
        "Content-Type": "application/json",
    }
    request = urllib.request.Request(
        url, data=data, headers=headers, method="POST"
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def write_svg(filename, content):
    (OUTPUT / filename).write_text(content, encoding="utf-8")


def safe(value):
    return html.escape(str(value))


def fetch_repositories():
    repositories = []
    page = 1

    while True:
        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?type=owner&sort=updated&per_page=100&page={page}"
        )
        batch = api_get(url)

        repositories.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    return repositories


def fetch_contributions():
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """

    result = api_post(
        "https://api.github.com/graphql",
        {
            "query": query,
            "variables": {"login": USERNAME},
        },
    )

    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL returned errors")

    user = result.get("data", {}).get("user")

    if not user:
        raise RuntimeError("Contribution data unavailable")

    return user["contributionsCollection"]["contributionCalendar"]
def fetch_total_pull_requests():
    query = """
    query($searchQuery: String!) {
      search(query: $searchQuery, type: ISSUE, first: 1) {
        issueCount
      }
    }
    """

    result = api_post(
        "https://api.github.com/graphql",
        {
            "query": query,
            "variables": {
                "searchQuery": "author:suman862 type:pr"
            },
        },
    )

    if result.get("errors"):
        raise RuntimeError(
            f"GitHub PR query failed: {result['errors']}"
        )

    return result["data"]["search"]["issueCount"]

def generate_stats(user, repositories):
    stars = sum(repo["stargazers_count"] for repo in repositories)
    forks = sum(repo["forks_count"] for repo in repositories)

    languages = Counter()

    for repo in repositories:
        if repo["fork"] or not repo["size"]:
            continue

        try:
            language_data = api_get(repo["languages_url"])
            languages.update(language_data)
        except Exception:
            continue

    total_bytes = sum(languages.values())

    top_languages = languages.most_common(6)

    rows = []

    for index, (language, amount) in enumerate(top_languages):
        percentage = (
            amount / total_bytes * 100 if total_bytes else 0
        )

        y = 174 + index * 27
        bar_width = 250
        filled = bar_width * percentage / 100

        rows.append(f"""
        <text x="490" y="{y}" class="label">{safe(language)}</text>
        <rect x="610" y="{y - 12}" width="{bar_width}"
              height="9" rx="4" fill="#263449"/>
        <rect x="610" y="{y - 12}" width="{filled:.2f}"
              height="9" rx="4" fill="#58A6FF"/>
        <text x="880" y="{y}" class="small" text-anchor="end">
          {percentage:.1f}%
        </text>
        """)

    if not rows:
        rows.append(
            '<text x="490" y="174" class="label">'
            'No public language data available</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
    width="920" height="360" viewBox="0 0 920 360">
    <rect width="920" height="360" rx="16" fill="#0D1117"/>
    <rect x="1" y="1" width="918" height="358" rx="16"
          fill="none" stroke="#30363D"/>

    <style>
      .title {{fill:#F0F6FC;font:bold 22px Arial}}
      .label {{fill:#C9D1D9;font:14px Arial}}
      .number {{fill:#58A6FF;font:bold 27px Arial}}
      .small {{fill:#8B949E;font:12px Arial}}
    </style>

    <text x="30" y="42" class="title">GitHub Overview</text>
    <text x="30" y="67" class="small">
      github.com/{USERNAME}
    </text>

    <text x="30" y="119" class="number">
      {user["public_repos"]}
    </text>
    <text x="30" y="141" class="label">Public repositories</text>

    <text x="245" y="119" class="number">{stars}</text>
    <text x="245" y="141" class="label">Total stars</text>

    <text x="30" y="207" class="number">{user["followers"]}</text>
    <text x="30" y="229" class="label">Followers</text>

    <text x="245" y="207" class="number">{forks}</text>
    <text x="245" y="229" class="label">Repository forks</text>

    <text x="490" y="119" class="title" font-size="17">
      Languages
    </text>

    {''.join(rows)}

    <text x="30" y="326" class="small">
      Updated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
    </text>
    <text x="890" y="326" class="small" text-anchor="end">
      Generated from GitHub public data
    </text>
    </svg>
    """

    write_svg("github-stats.svg", svg)


def generate_contributions():
    try:
        calendar = fetch_contributions()
        weeks = calendar["weeks"]
        total = calendar["totalContributions"]

        palette = [
            "#161B22",
            "#0E4429",
            "#006D32",
            "#26A641",
            "#39D353",
        ]

        cells = []
        cell_size = 11
        gap = 4
        start_x = 35
        start_y = 65

        for week_index, week in enumerate(weeks[-53:]):
            for day_index, day in enumerate(
                week["contributionDays"]
            ):
                count = day["contributionCount"]

                if count == 0:
                    level = 0
                elif count <= 3:
                    level = 1
                elif count <= 6:
                    level = 2
                elif count <= 9:
                    level = 3
                else:
                    level = 4

                x = start_x + week_index * (cell_size + gap)
                y = start_y + day_index * (cell_size + gap)

                cells.append(f"""
                <rect x="{x}" y="{y}"
                      width="{cell_size}" height="{cell_size}"
                      rx="2" fill="{palette[level]}">
                  <title>{safe(day["date"])}: {count} contributions</title>
                </rect>
                """)

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="920" height="180" viewBox="0 0 920 180">
        <rect width="920" height="180" rx="16" fill="#0D1117"/>
        <rect x="1" y="1" width="918" height="178" rx="16"
              fill="none" stroke="#30363D"/>

        <style>
          .title {{fill:#F0F6FC;font:bold 19px Arial}}
          .label {{fill:#8B949E;font:12px Arial}}
        </style>

        <text x="30" y="34" class="title">
          Contribution Activity
        </text>
        <text x="890" y="34" class="label" text-anchor="end">
          {total:,} contributions in the last year
        </text>

        {''.join(cells)}

        <text x="35" y="164" class="label">Less</text>
        """

        for index, color in enumerate(palette):
            x = 85 + index * 18
            svg += f"""
            <rect x="{x}" y="153" width="11" height="11"
                  rx="2" fill="{color}"/>
            """

        svg += """
        <text x="184" y="164" class="label">More</text>
        </svg>
        """

    except Exception as error:
        print(f"Contribution calendar unavailable: {error}")

        svg = """<svg xmlns="http://www.w3.org/2000/svg"
        width="920" height="180" viewBox="0 0 920 180">
        <rect width="920" height="180" rx="16" fill="#0D1117"/>
        <rect x="1" y="1" width="918" height="178" rx="16"
              fill="none" stroke="#30363D"/>
        <text x="30" y="45" fill="#F0F6FC"
              font-size="20" font-family="Arial">
          Contribution Activity
        </text>
        <text x="30" y="85" fill="#8B949E"
              font-size="14" font-family="Arial">
          Contribution calendar is temporarily unavailable.
        </text>
        <text x="30" y="115" fill="#8B949E"
              font-size="12" font-family="Arial">
          Other GitHub statistics are still available.
        </text>
        </svg>
        """

    write_svg("contributions.svg", svg)


def main():
    print(f"Generating GitHub profile for {USERNAME}")

    user = api_get(
        f"https://api.github.com/users/{USERNAME}"
    )

    repositories = fetch_repositories()

    generate_stats(user, repositories)
    generate_contributions()

    print("Successfully generated profile statistics.")


if __name__ == "__main__":
    main()
