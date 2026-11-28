#!/usr/bin/env python3
"""Generate Observatory-themed dark & light GitHub telemetry SVG cards.

Zero third-party dependencies (Python standard library only).
- Uses GitHub GraphQL + REST API when GITHUB_TOKEN is provided (GitHub Actions).
- Falls back gracefully to public REST API when run locally without a token.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

LANG_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "C++": "#F34B7D",
    "C": "#555555",
    "TeX": "#3D6117",
    "CSS": "#563D7C",
    "PHP": "#4F5D95",
    "Shell": "#89E051",
    "Rust": "#DEA584",
    "Go": "#00ADD8",
    "HTML": "#E34C26",
    "Vue": "#41B883",
    "CUDA": "#3A4E3A",
    "Makefile": "#427819",
}

# Exclude embedded notebook output blobs and generated HTML exports from code share
EXCLUDED_LANGS = {"Jupyter Notebook", "HTML"}

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "card_bg": "#0B1017",
        "tile_bg": "#111824",
        "border": "#212936",
        "tile_border": "#1D2635",
        "fg": "#F0F6FC",
        "muted": "#8B949E",
        "accent": "#2F81F7",
        "teal": "#38BDF8",
        "brass": "#79C0FF",
        "bar_bg": "#1A2230",
    },
    "light": {
        "bg": "#FFFFFF",
        "card_bg": "#F4F6FA",
        "tile_bg": "#FFFFFF",
        "border": "#D6DCE6",
        "tile_border": "#E2E7F0",
        "fg": "#111827",
        "muted": "#57606A",
        "accent": "#0B5FFF",
        "teal": "#0D6E78",
        "brass": "#2563EB",
        "bar_bg": "#E2E8F0",
    },
}


def api_request(url: str, token: str | None, method: str = "GET", body: dict[str, Any] | None = None) -> tuple[Any, dict[str, str]]:
    headers = {
        "User-Agent": "Noahxie83-Observatory-Stats",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8")
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        return json.loads(raw), resp_headers


def count_repo_commits_rest(owner: str, repo: str, token: str | None) -> int:
    """Estimate commit count on default branch via Link header pagination."""
    url = f"https://api.github.com/repos/{owner}/{repo}/commits?author={owner}&per_page=1"
    try:
        data, headers = api_request(url, token)
    except urllib.error.HTTPError:
        return 0
    if not data:
        return 0
    link = headers.get("link", "")
    m = re.search(r'[?&]page=(\d+)>;\s*rel="last"', link)
    if m:
        return int(m.group(1))
    return len(data)


def count_repo_releases(owner: str, repo: str, token: str | None) -> int:
    """Count published GitHub releases for a repository."""
    total = 0
    page = 1
    while page <= 10:
        url = f"https://api.github.com/repos/{owner}/{repo}/releases?per_page=100&page={page}"
        try:
            data, _ = api_request(url, token)
        except urllib.error.HTTPError:
            break
        if not isinstance(data, list) or not data:
            break
        total += sum(1 for rel in data if not rel.get("draft"))
        if len(data) < 100:
            break
        page += 1
    return total


def compute_streaks(weeks: list[dict[str, Any]]) -> tuple[int, int]:
    days = [d for w in weeks for d in w.get("contributionDays", [])]
    active_days = sum(1 for d in days if d.get("contributionCount", 0) > 0)
    longest = 0
    cur = 0
    for d in days:
        if d.get("contributionCount", 0) > 0:
            cur += 1
            if cur > longest:
                longest = cur
        else:
            cur = 0
    return active_days, longest


def fetch_metrics(username: str, token: str | None) -> dict[str, Any]:
    user_data, _ = api_request(f"https://api.github.com/users/{username}", token)
    repos_data, _ = api_request(
        f"https://api.github.com/users/{username}/repos?per_page=100&type=owner&sort=updated",
        token,
    )

    own_repos = [r for r in repos_data if not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    followers = int(user_data.get("followers", 0))
    public_repos = int(user_data.get("public_repos", len(repos_data)))

    total_releases = 0
    released_repos = 0
    for r in own_repos:
        rel_count = count_repo_releases(username, r["name"], token)
        if rel_count > 0:
            total_releases += rel_count
            released_repos += 1

    lang_bytes: dict[str, int] = {}
    has_notebooks = False
    for r in own_repos:
        lang_url = r.get("languages_url")
        if not lang_url:
            continue
        try:
            langs, _ = api_request(lang_url, token)
        except urllib.error.HTTPError:
            continue
        for lang, nbytes in langs.items():
            if lang == "Jupyter Notebook":
                has_notebooks = True
            if lang in EXCLUDED_LANGS:
                continue
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(nbytes)

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs: list[tuple[str, float, str]] = []
    other_pct = 0.0
    for idx, (lang, nbytes) in enumerate(sorted_langs):
        pct = (nbytes / total_bytes) * 100.0
        if idx < 5 and pct >= 1.2:
            top_langs.append((lang, pct, LANG_COLORS.get(lang, "#8B949E")))
        else:
            other_pct += pct
    if other_pct >= 0.5:
        top_langs.append(("Other", other_pct, "#8B949E"))

    # Normalize to exact 100.0%
    pct_sum = sum(p for _, p, _ in top_langs) or 100.0
    top_langs = [(name, round(p * 100.0 / pct_sum, 1), col) for name, p, col in top_langs]

    contributions_1y: int | None = None
    prs_total: int | None = None
    active_days: int | None = None
    longest_streak: int | None = None

    if token:
        gql_query = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              totalPullRequestContributions
              totalIssueContributions
              totalRepositoryContributions
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    contributionCount
                    date
                  }
                }
              }
            }
            pullRequests(states: [MERGED, OPEN]) {
              totalCount
            }
          }
        }
        """
        try:
            gql_res, _ = api_request(
                "https://api.github.com/graphql",
                token,
                method="POST",
                body={"query": gql_query, "variables": {"login": username}},
            )
            u = (gql_res.get("data") or {}).get("user") or {}
            cc = u.get("contributionsCollection") or {}
            cal = cc.get("contributionCalendar") or {}
            contributions_1y = int(cal.get("totalContributions", 0))
            prs_total = int((u.get("pullRequests") or {}).get("totalCount", 0))
            active_days, longest_streak = compute_streaks(cal.get("weeks") or [])
        except Exception as exc:
            print(f"[warn] GraphQL query failed, falling back to REST: {exc}", file=sys.stderr)

    if contributions_1y is None:
        # Local unauthenticated fallback: sum commits across user's original repos
        contributions_1y = sum(count_repo_commits_rest(username, r["name"], token) for r in own_repos)

    top_lang_name = top_langs[0][0] if top_langs else "Python"
    top_lang_pct = top_langs[0][1] if top_langs else 100.0
    metric_4_label = "ACTIVE DAYS (1Y)" if active_days is not None else "PRIMARY CODE"
    metric_4_value = str(active_days) if active_days is not None else top_lang_name
    metric_4_sub = f"Best streak: {longest_streak}d" if longest_streak is not None else f"{top_lang_pct:.1f}% of source code"

    metric_1_label = "CONTRIBUTIONS (1Y)" if token else "COMMITS (OWN REPOS)"
    metric_2_label = "ORIGINAL REPOS"

    if total_stars >= 50:
        metric_3_label = "TOTAL STARS"
        metric_3_value = f"{total_stars:,}"
        metric_3_sub = (
            f"{total_releases} releases · {prs_total} PRs"
            if prs_total is not None
            else f"{total_releases} releases · {followers} followers"
        )
    else:
        metric_3_label = "RELEASES SHIPPED"
        metric_3_value = f"{total_releases:,}"
        tool_word = "tool" if released_repos == 1 else "tools"
        metric_3_sub = (
            f"Across {released_repos} {tool_word} · {prs_total} PRs"
            if prs_total is not None
            else f"Across {released_repos} open-source {tool_word}"
        )

    return {
        "username": username,
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
        "tiles": [
            (metric_1_label, f"{contributions_1y:,}", "Continuous study & shipping"),
            (metric_2_label, str(len(own_repos)), f"{public_repos} public incl. forks"),
            (metric_3_label, metric_3_value, metric_3_sub),
            (metric_4_label, metric_4_value, metric_4_sub),
        ],
        "languages": top_langs,
        "has_notebooks": has_notebooks,
    }


def render_svg(metrics: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    tiles = metrics["tiles"]
    langs = metrics["languages"]
    updated = html.escape(metrics["updated"])
    username = html.escape(metrics["username"])

    # Left panel: 2x2 metric tiles (always crisp at full opacity; subtle live pulse on header)
    tile_coords = [(24, 54), (242, 54), (24, 126), (242, 126)]
    tile_accents = [t["accent"], t["teal"], t["brass"], t["accent"]]
    tile_svg = []
    for (label, val, sub), (tx, ty), col in zip(tiles, tile_coords, tile_accents):
        tile_svg.append(
            f'    <g transform="translate({tx}, {ty})">\n'
            f'      <rect width="206" height="60" rx="10" fill="{t["tile_bg"]}" stroke="{t["tile_border"]}" stroke-width="1"/>\n'
            f'      <rect x="0" y="12" width="3" height="36" rx="1.5" fill="{col}" opacity="0.92"/>\n'
            f'      <text x="14" y="21" fill="{t["muted"]}" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="9.5" letter-spacing="0.08em">{html.escape(label)}</text>\n'
            f'      <text x="14" y="42" fill="{t["fg"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="19.5" font-weight="700">{html.escape(val)}</text>\n'
            f'      <text x="14" y="54" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="9.8">{html.escape(sub)}</text>\n'
            f'    </g>'
        )

    # Right panel: immediately visible segmented progress bar + continuous subtle glass sheen
    bar_x = 508.0
    bar_y = 66.0
    bar_w = 424.0
    bar_h = 11.0
    segs_svg = []
    cur_x = bar_x
    for idx, (lang, pct, col) in enumerate(langs):
        seg_w = round(bar_w * (pct / 100.0), 2)
        if idx == len(langs) - 1:
            seg_w = max(2.0, round(bar_x + bar_w - cur_x, 2))
        segs_svg.append(
            f'      <rect x="{cur_x:.2f}" y="{bar_y:.1f}" width="{seg_w:.2f}" height="{bar_h:.1f}" fill="{col}"/>'
        )
        cur_x += seg_w

    shimmer_stop = "#FFFFFF" if theme_name == "dark" else "#FFFFFF"
    shimmer_opacity = "0.28" if theme_name == "dark" else "0.42"
    segs_svg.append(
        f'      <rect x="420" y="{bar_y:.1f}" width="88" height="{bar_h:.1f}" fill="url(#bar-shimmer-{theme_name})">\n'
        f'        <animate attributeName="x" values="420;940" dur="3.8s" repeatCount="indefinite"/>\n'
        f'      </rect>'
    )

    legend_svg = []
    for idx, (lang, pct, col) in enumerate(langs):
        col_i = idx % 2
        row_i = idx // 2
        lx = 508 + col_i * 218
        ly = 104 + row_i * 27
        legend_svg.append(
            f'    <g transform="translate({lx}, {ly})">\n'
            f'      <circle cx="5" cy="-4" r="4.3" fill="{col}"/>\n'
            f'      <text x="17" y="0" fill="{t["fg"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="12.5" font-weight="600">{html.escape(lang)}</text>\n'
            f'      <text x="196" y="0" text-anchor="end" fill="{t["muted"]}" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11.5">{pct:.1f}%</text>\n'
            f'    </g>'
        )

    nb_note = "+ Jupyter Notebooks &amp; Markdown in Learning Vault" if metrics["has_notebooks"] else "Across non-fork original repositories"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="206" viewBox="0 0 960 206" role="img" aria-label="GitHub Telemetry and Language Distribution for {username}">
  <title>{username} — Observatory GitHub Telemetry</title>
  <defs>
    <clipPath id="lang-bar-clip-{theme_name}">
      <rect x="{bar_x:.1f}" y="{bar_y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="5.5"/>
    </clipPath>
    <linearGradient id="bar-shimmer-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{shimmer_stop}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{shimmer_stop}" stop-opacity="{shimmer_opacity}"/>
      <stop offset="100%" stop-color="{shimmer_stop}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <!-- Outer card -->
  <rect x="1" y="1" width="958" height="204" rx="14" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="1.15"/>

  <!-- Vertical divider between left & right panels -->
  <line x1="478" y1="22" x2="478" y2="184" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="3 4"/>

  <!-- Left panel header -->
  <g transform="translate(24, 34)">
    <circle cx="5" cy="-4" r="3.5" fill="{t["teal"]}">
      <animate attributeName="opacity" values="1;0.4;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <text x="16" y="0" fill="{t["fg"]}" font-family="'JetBrains Mono', 'SFMono-Regular', Consolas, monospace" font-size="12" font-weight="700" letter-spacing="0.08em">GITHUB TELEMETRY</text>
    <text x="424" y="0" text-anchor="end" fill="{t["muted"]}" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" letter-spacing="0.06em">@{username} · {updated}</text>
  </g>

  <!-- Left 2x2 metric tiles -->
{chr(10).join(tile_svg)}

  <!-- Right panel header -->
  <g transform="translate(508, 34)">
    <text x="0" y="0" fill="{t["fg"]}" font-family="'JetBrains Mono', 'SFMono-Regular', Consolas, monospace" font-size="12" font-weight="700" letter-spacing="0.08em">CODE LANGUAGES</text>
    <text x="424" y="0" text-anchor="end" fill="{t["muted"]}" font-family="'JetBrains Mono', Consolas, monospace" font-size="10">SOURCE SHARE</text>
  </g>

  <!-- Animated language bar -->
  <rect x="{bar_x:.1f}" y="{bar_y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="5.5" fill="{t["bar_bg"]}"/>
  <g clip-path="url(#lang-bar-clip-{theme_name})">
{chr(10).join(segs_svg)}
  </g>

  <!-- Language legend -->
{chr(10).join(legend_svg)}

  <!-- Subtle footnote -->
  <text x="508" y="184" fill="{t["muted"]}" font-family="'JetBrains Mono', Consolas, monospace" font-size="10">{nb_note}</text>
</svg>
'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Observatory GitHub telemetry SVGs.")
    parser.add_argument("--user", default="Noahxie83", help="GitHub username")
    parser.add_argument("--out-dir", default="dist", help="Output directory for SVG files")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    metrics = fetch_metrics(args.user, token)
    for theme in ("dark", "light"):
        svg = render_svg(metrics, theme)
        (out_dir / f"stats-{theme}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated stats-dark.svg and stats-light.svg in {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
