#!/usr/bin/env python3
"""Fetch public GitHub profile telemetry via GraphQL API (stdlib only)."""

from __future__ import annotations

import base64
import json
import os
import subprocess
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    login
    avatarUrl(size: 200)
    bio
    createdAt
    followers { totalCount }
    following { totalCount }
    repositories(
      first: 60
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: { field: UPDATED_AT, direction: DESC }
    ) {
      totalCount
      nodes {
        name
        nameWithOwner
        description
        stargazerCount
        forkCount
        pushedAt
        primaryLanguage { name color }
        languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    repositoriesContributedTo(
      first: 20
      contributionTypes: [COMMIT, PULL_REQUEST]
      privacy: PUBLIC
      includeUserRepositories: false
    ) {
      totalCount
      nodes {
        nameWithOwner
        stargazerCount
        primaryLanguage { name color }
        languages(first: 6, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          firstDay
          contributionDays {
            date
            weekday
            contributionCount
            contributionLevel
          }
        }
      }
      commitContributionsByRepository(maxRepositories: 15) {
        repository {
          name
          nameWithOwner
          isPrivate
          stargazerCount
          primaryLanguage { name color }
          languages(first: 6, orderBy: { field: SIZE, direction: DESC }) {
            edges {
              size
              node { name color }
            }
          }
        }
        contributions { totalCount }
      }
    }
    pullRequests(states: MERGED) { totalCount }
    issues { totalCount }
  }
}
"""


def resolve_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        out = subprocess.check_output(
            ["gh", "auth", "token"],
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=10,
        ).strip()
        if out:
            return out
    except Exception:
        pass
    raise RuntimeError(
        "Missing GITHUB_TOKEN / GH_TOKEN environment variable (and `gh auth token` unavailable)."
    )


def fetch_raw_graphql(login: str, token: str) -> dict[str, Any]:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": login}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{login}-profile-builder",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data and not data.get("data"):
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def fetch_avatar_data_uri(avatar_url: str | None) -> str | None:
    if not avatar_url:
        return None
    try:
        req = urllib.request.Request(
            avatar_url,
            headers={"User-Agent": "XiYue-FireFly-profile-builder"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read()
            ctype = resp.headers.get("Content-Type", "image/jpeg").split(";")[0].strip()
            if not ctype.startswith("image/"):
                ctype = "image/jpeg"
            b64 = base64.b64encode(raw).decode("ascii")
            return f"data:{ctype};base64,{b64}"
    except Exception:
        return None


def compute_streaks(days: list[dict[str, Any]]) -> tuple[int, int]:
    """Return (current_streak, longest_streak) in days."""
    longest = 0
    run = 0
    for d in days:
        if d["contributionCount"] > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak: allow today to be 0 if yesterday was active
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        current += 1
        idx -= 1
    return current, longest


def normalize_metrics(user: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]

    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)
    peak_day = max(all_days, key=lambda d: d["contributionCount"]) if all_days else {
        "date": "",
        "contributionCount": 0,
    }
    current_streak, longest_streak = compute_streaks(all_days)

    ignore_langs = {x.lower() for x in config.get("ignore_languages", [])}
    exclude_repos = set(config.get("exclude_repos", []))

    # Collect language weights combining own public repos (log-damped bytes)
    # and active public contributed repos (commit-weighted) so major external
    # OSS work like MaaPetit (Python) is accurately reflected alongside own repos.
    lang_scores: dict[str, float] = {}
    lang_colors: dict[str, str] = {}

    own_nodes = user["repositories"]["nodes"]
    own_stars = sum(r.get("stargazerCount", 0) for r in own_nodes)

    for r in own_nodes:
        if r["nameWithOwner"] in exclude_repos:
            continue
        edges = r.get("languages", {}).get("edges", [])
        filtered = [
            e for e in edges
            if e["node"]["name"].lower() not in ignore_langs and e["size"] > 0
        ]
        repo_total = sum(e["size"] for e in filtered)
        if repo_total <= 0:
            continue
        # Weight own repo smoothly so one huge generated file doesn't drown out other projects
        repo_weight = min(1.0, (repo_total / 500_000.0) ** 0.5)
        for e in filtered:
            name = e["node"]["name"]
            color = e["node"].get("color") or "#fbbf24"
            share = e["size"] / repo_total
            lang_scores[name] = lang_scores.get(name, 0.0) + share * repo_weight * 100.0
            lang_colors.setdefault(name, color)

    # Active commit repos (public only — never leak private repo names!)
    active_repos: list[dict[str, Any]] = []
    commit_entries = cc.get("commitContributionsByRepository", [])
    public_commit_entries = [
        e for e in commit_entries
        if not e["repository"]["isPrivate"]
        and e["repository"]["nameWithOwner"] not in exclude_repos
    ]

    for e in public_commit_entries:
        repo = e["repository"]
        count = e["contributions"]["totalCount"]
        pl = repo.get("primaryLanguage")
        active_repos.append({
            "name": repo["name"],
            "full_name": repo["nameWithOwner"],
            "is_external": not repo["nameWithOwner"].lower().startswith(
                f"{user['login'].lower()}/"
            ),
            "commits": count,
            "stars": repo.get("stargazerCount", 0),
            "language": pl["name"] if pl else "Markdown",
            "language_color": (pl["color"] if pl and pl.get("color") else "#94a3b8"),
        })

        # Boost languages proportionally to actual recent commits
        edges = repo.get("languages", {}).get("edges", [])
        filtered = [
            ed for ed in edges
            if ed["node"]["name"].lower() not in ignore_langs and ed["size"] > 0
        ]
        if filtered:
            rtot = sum(ed["size"] for ed in filtered)
            commit_weight = min(180.0, count * 1.15)
            for ed in filtered:
                lname = ed["node"]["name"]
                lcolor = ed["node"].get("color") or "#fbbf24"
                lang_scores[lname] = lang_scores.get(lname, 0.0) + (ed["size"] / rtot) * commit_weight
                lang_colors.setdefault(lname, lcolor)
        elif pl and pl["name"].lower() not in ignore_langs:
            lname = pl["name"]
            lang_scores[lname] = lang_scores.get(lname, 0.0) + min(180.0, count * 1.15)
            lang_colors.setdefault(lname, pl.get("color") or "#fbbf24")

    active_repos.sort(key=lambda r: r["commits"], reverse=True)
    max_repos = int(config.get("max_active_repos", 4))

    total_lang_score = sum(lang_scores.values()) or 1.0
    max_langs = int(config.get("max_languages", 5))
    top_langs = sorted(lang_scores.items(), key=lambda kv: -kv[1])[:max_langs]
    top_sum = sum(v for _, v in top_langs) or 1.0
    languages = [
        {
            "name": name,
            "percent": round(val / top_sum * 100.0, 1),
            "raw_percent": round(val / total_lang_score * 100.0, 1),
            "color": lang_colors.get(name, "#fbbf24"),
        }
        for name, val in top_langs
    ]

    contrib_nodes = user.get("repositoriesContributedTo", {}).get("nodes", [])
    contrib_stars = sum(r.get("stargazerCount", 0) for r in contrib_nodes)
    top_external = max(contrib_nodes, key=lambda r: r.get("stargazerCount", 0), default=None)

    avatar_url = user.get("avatarUrl") or f"https://avatars.githubusercontent.com/{user['login']}?s=200"
    avatar_data_uri = fetch_avatar_data_uri(avatar_url)

    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d UTC"),
        "username": user["login"],
        "name": config.get("display_name") or user.get("name") or user["login"],
        "avatar_data_uri": avatar_data_uri,
        "followers": user["followers"]["totalCount"],
        "public_repos": user["repositories"]["totalCount"],
        "own_stars": own_stars,
        "contrib_stars": contrib_stars,
        "impact_stars": own_stars + contrib_stars,
        "top_external_repo": (
            {
                "full_name": top_external["nameWithOwner"],
                "stars": top_external["stargazerCount"],
            }
            if top_external
            else None
        ),
        "total_contributions": cal["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs_year": cc["totalPullRequestContributions"],
        "merged_prs": user["pullRequests"]["totalCount"],
        "reviews": cc["totalPullRequestReviewContributions"],
        "issues_year": cc["totalIssueContributions"],
        "issues_total": user["issues"]["totalCount"],
        "active_days": active_days,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "peak_day": {
            "date": peak_day["date"],
            "count": peak_day["contributionCount"],
        },
        "active_repos_count": len(public_commit_entries),
        "active_repos": active_repos[:max_repos],
        "languages": languages,
        "weeks": [
            {
                "firstDay": w.get("firstDay", ""),
                "days": [
                    {
                        "date": d["date"],
                        "count": d["contributionCount"],
                        "level": d["contributionLevel"],
                    }
                    for d in w["contributionDays"]
                ],
            }
            for w in weeks
        ],
    }


def load_or_fetch_metrics(config_path: Path, cache_path: Path | None = None) -> dict[str, Any]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if cache_path and cache_path.exists():
        raw = json.loads(cache_path.read_text(encoding="utf-8-sig"))
        user = raw["data"]["user"] if "data" in raw else raw
        return normalize_metrics(user, config)
    token = resolve_token()
    user = fetch_raw_graphql(config["username"], token)
    return normalize_metrics(user, config)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    metrics = load_or_fetch_metrics(root / "profile.config.json")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
