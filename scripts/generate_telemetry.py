#!/usr/bin/env python3
"""Generate assets/telemetry.svg from live GitHub API data for arham-fn."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_USER", "arham-fn")
OUT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "telemetry.svg")

LANG_COLORS = {
    "TypeScript": "#2DD4BF",
    "JavaScript": "#FFB000",
    "CSS": "#F2541B",
    "Python": "#C4F135",
    "C++": "#38BDF8",
    "C": "#94A3B8",
    "HTML": "#FB923C",
}


def api_get(path: str):
    url = f"https://api.github.com{path}"
    headers = {
        "User-Agent": "arham-bench-telemetry/1.0",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_data():
    user = api_get(f"/users/{USERNAME}")
    repos = api_get(f"/users/{USERNAME}/repos?per_page=100&sort=pushed")

    lang_bytes: dict[str, int] = {}
    recent_commits: list[tuple[str, str, str]] = []

    for repo in repos:
        if repo.get("fork"):
            continue
        name = repo["name"]
        try:
            langs = api_get(f"/repos/{USERNAME}/{name}/languages")
            for k, v in langs.items():
                lang_bytes[k] = lang_bytes.get(k, 0) + int(v)
        except Exception:
            pass

        try:
            commits = api_get(f"/repos/{USERNAME}/{name}/commits?per_page=5")
            for c in commits:
                msg = (c["commit"]["message"] or "").splitlines()[0].strip()
                if msg.startswith("chore(telemetry)") or msg in {
                    "Initial commit",
                    "Add files via upload",
                }:
                    continue
                recent_commits.append((c["commit"]["author"]["date"], name, msg))
        except Exception:
            pass

    recent_commits.sort(key=lambda item: item[0], reverse=True)
    return user, repos, lang_bytes, recent_commits[:4]


def truncate(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def render_svg(user, repos, lang_bytes: dict[str, int], recent_commits: list[tuple[str, str, str]]) -> str:
    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]

    public_repos = int(user.get("public_repos", len(repos)))
    created_at = (user.get("created_at") or "2026-09-08")[:10]
    active_repo = next((r["name"] for r in repos if r["name"] != USERNAME), USERNAME)
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    # Language stacked bar segments (width = 410px)
    bar_w = 410
    cur_x = 0.0
    bar_rects = []
    legend_items = []
    for idx, (lang, bcount) in enumerate(sorted_langs):
        pct = (bcount / total_bytes) * 100.0
        seg_w = max(4.0, (bcount / total_bytes) * bar_w)
        if idx == len(sorted_langs) - 1:
            seg_w = max(0.0, bar_w - cur_x)
        color = LANG_COLORS.get(lang, "#CBD5E1")
        bar_rects.append(
            f'<rect x="{cur_x:.1f}" y="0" width="{seg_w:.1f}" height="14" fill="{color}"/>'
        )
        cur_x += seg_w
        lx = (idx % 2) * 205
        ly = (idx // 2) * 22
        legend_items.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<rect x="0" y="2" width="10" height="10" rx="2" fill="{color}"/>'
            f'<text x="16" y="11" font-family="ui-monospace, Consolas, monospace" font-size="11" fill="#EAE3D2">'
            f'{html.escape(lang)} <tspan fill="#94A3B8">{pct:.1f}%</tspan></text></g>'
        )

    commit_rows = []
    for i, (iso_date, repo_name, msg) in enumerate(recent_commits):
        y = i * 32
        short_date = iso_date[:10]
        label = html.escape(truncate(repo_name, 14))
        clean_msg = html.escape(truncate(msg, 35))
        commit_rows.append(
            f'<g transform="translate(0, {y})">'
            f'<rect x="0" y="0" width="446" height="25" rx="4" fill="#0D1117" stroke="#1E293B"/>'
            f'<text x="8" y="16" font-family="ui-monospace, Consolas, monospace" font-size="10.5" fill="#FFB000">{short_date}</text>'
            f'<text x="84" y="16" font-family="ui-monospace, Consolas, monospace" font-size="10.5" font-weight="700" fill="#2DD4BF">{label}</text>'
            f'<text x="192" y="16" font-family="ui-monospace, Consolas, monospace" font-size="10.5" fill="#CBD5E1">{clean_msg}</text>'
            f'</g>'
        )

    if not commit_rows:
        commit_rows.append(
            '<text x="0" y="18" font-family="ui-monospace, Consolas, monospace" font-size="11" fill="#94A3B8">No public commits fetched.</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 265" width="100%" role="img" aria-label="Live GitHub Telemetry for {html.escape(USERNAME)}">
  <defs>
    <clipPath id="barClip"><rect x="0" y="0" width="{bar_w}" height="14" rx="4"/></clipPath>
  </defs>

  <rect x="6" y="6" width="988" height="253" rx="10" fill="#101418" stroke="#2DD4BF" stroke-opacity="0.5" stroke-width="2"/>
  <rect x="6" y="6" width="988" height="30" rx="10" fill="#162229"/>
  <rect x="6" y="22" width="988" height="14" fill="#162229"/>

  <circle cx="24" cy="21" r="4.5" fill="#22C55E">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="36" y="25" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="800" fill="#EAE3D2">TELEMETRY_PORT // LIVE GITHUB LOG FOR @{html.escape(USERNAME)}</text>
  <text x="976" y="25" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="10.5" fill="#94A3B8">SYNCED {html.escape(now_utc)}</text>

  <!-- LEFT COLUMN: Repo Snapshot & Language Byte Distribution -->
  <g transform="translate(26, 54)">
    <rect x="0" y="0" width="446" height="186" rx="7" fill="#141B22" stroke="#334155"/>
    <text x="16" y="24" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="800" fill="#FFB000">PUBLIC_REPOS_BYTE_MAP</text>

    <!-- Summary Pills -->
    <g transform="translate(16, 36)" font-family="ui-monospace, Consolas, monospace" font-size="10.5">
      <rect x="0" y="0" width="112" height="26" rx="4" fill="#0D1117" stroke="#2DD4BF" stroke-opacity="0.4"/>
      <text x="10" y="17" fill="#94A3B8">REPOS: <tspan fill="#2DD4BF" font-weight="700">{public_repos}</tspan></text>

      <rect x="120" y="0" width="144" height="26" rx="4" fill="#0D1117" stroke="#FFB000" stroke-opacity="0.4"/>
      <text x="130" y="17" fill="#94A3B8">SINCE: <tspan fill="#FFB000" font-weight="700">{html.escape(created_at)}</tspan></text>

      <rect x="272" y="0" width="142" height="26" rx="4" fill="#0D1117" stroke="#F2541B" stroke-opacity="0.4"/>
      <text x="282" y="17" fill="#94A3B8">LAST: <tspan fill="#FDBA74" font-weight="700">{html.escape(truncate(active_repo, 11))}</tspan></text>
    </g>

    <!-- Stacked Language Bar -->
    <g transform="translate(16, 78)" clip-path="url(#barClip)">
      <rect x="0" y="0" width="{bar_w}" height="14" fill="#1E293B"/>
      {''.join(bar_rects)}
    </g>

    <!-- Language Legend -->
    <g transform="translate(16, 108)">
      {''.join(legend_items)}
    </g>

    <text x="16" y="172" font-family="ui-monospace, Consolas, monospace" font-size="9.5" fill="#64748B">Measured from real repository byte counts (not vanity badges).</text>
  </g>

  <!-- RIGHT COLUMN: Recent Real Commits -->
  <g transform="translate(496, 54)">
    <rect x="0" y="0" width="478" height="186" rx="7" fill="#141B22" stroke="#334155"/>
    <text x="16" y="24" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="800" fill="#2DD4BF">RECENT_COMMIT_STREAM (PUBLIC)</text>

    <g transform="translate(16, 40)">
      {''.join(commit_rows)}
    </g>

    <text x="16" y="174" font-family="ui-monospace, Consolas, monospace" font-size="9.5" fill="#64748B">Auto-refreshed every 12h via GitHub Actions.</text>
  </g>
</svg>
'''


def main() -> None:
    user, repos, lang_bytes, recent_commits = collect_data()
    svg = render_svg(user, repos, lang_bytes, recent_commits)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"Wrote {OUT_PATH} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
