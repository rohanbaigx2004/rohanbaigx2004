"""Draws the GitHub activity graphic from live data.

The workflow in .github/workflows/activity.yml runs this every day with the
token GitHub gives it. No third-party service and no extra secret is involved.
Run it locally with a saved response: python3 scripts/activity.py data.json
"""
import json
import os
import sys
import urllib.request
from datetime import date

from draw import *

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection { contributionCalendar {
      totalContributions
      weeks { contributionDays { date weekday contributionCount } }
    } }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { name languages(first: 20) { edges { size node { name } } } }
    }
  }
}"""


def fetch(login):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": login},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors") or not body.get("data", {}).get("user"):
        raise SystemExit(f"GitHub returned no data: {body.get('errors')}")
    return body["data"]["user"]


def plural(count, one, many):
    return f"{count:,} {one if count == 1 else many}"


def languages(user, login):
    sizes = {}
    for repo in user["repositories"]["nodes"]:
        if repo["name"].lower() == login.lower():
            continue  # this profile's own drawing scripts are not portfolio work
        for e in repo["languages"]["edges"]:
            sizes[e["node"]["name"]] = sizes.get(e["node"]["name"], 0) + e["size"]
    total = sum(sizes.values()) or 1
    ranked = sorted(sizes.items(), key=lambda kv: -kv[1])
    return [(k, v / total * 100) for k, v in ranked if v / total >= 0.005][:4]


def octilinear(a, b):
    """Metro-style hop between two stops: level, then 45 degrees, then level."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    run = min(abs(dx), abs(dy))
    lead = (dx - run) / 2
    pts = [(x0 + lead, y0), (x0 + lead + run, y0 + (run if dy > 0 else -run)), (x1, y1)]
    if abs(dy) > run:  # steeper than 45 degrees: finish upright
        pts = [(x1, y0 + (run if dy > 0 else -run)), (x1, y1)]
    return pts


def route_map(weeks, x0, y0, px, py, rmax, months_y, months_size, halo, every):
    b, stops, seen, last_x = "", [], None, -999
    peak = max([d["contributionCount"] for w in weeks for d in w["contributionDays"]] + [1])
    for i, w in enumerate(weeks):
        x = x0 + i * px
        for d in w["contributionDays"]:
            y = y0 + d["weekday"] * py
            c = d["contributionCount"]
            if c:
                stops.append((x, y, c))
            else:
                b += f'<circle cx="{n(x)}" cy="{n(y)}" r="1.1" fill="{MIST}" fill-opacity=".42"/>'
        first = date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != seen and first.day <= 7 and (first.month % every == 0):
            if x - last_x > 24 and x < x0 + 51 * px:
                b += text(first.strftime("%b"), x, months_y, months_size, MIST, "label", 0.02)
                last_x = x
        seen = first.month
    # the line calls at the busiest day of each active week
    busiest = {}
    for s in stops:
        if s[0] not in busiest or s[2] > busiest[s[0]][2]:
            busiest[s[0]] = s
    calls = [busiest[x] for x in sorted(busiest)]
    if calls:
        x1 = x0 + (len(weeks) - 1) * px
        pts = [(0, calls[0][1]), calls[0][:2]]
        for a, c in zip(calls, calls[1:]):
            pts += octilinear(a[:2], c[:2])
        pts.append((x1 + x0, calls[-1][1]))
        clean = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - clean[-1][0], p[1] - clean[-1][1]) > 0.5:
                clean.append(p)
        b += line(clean, CYAN, 5 if len(calls) <= 14 else 2.5, halo if len(calls) <= 14 else 0, 6) + train(clean, 12, 0, 2.4, 18, 6)
    # quieter days sit beside the line; the stops it calls at are white
    if len(calls) > 14:
        rmax = min(rmax, 5.5)
    for x, y, c in stops:
        if (x, y, c) not in calls:
            b += f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(2 + 1.4 * (c / peak) ** 0.5)}" fill="{CYAN}"/>'
    for x, y, c in calls:
        r = 3.6 + (rmax - 3.6) * (c / peak) ** 0.5
        b += f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return b


def language_line(langs, x0, x1, y, size, cols):
    b, x = "", x0
    colors = [CYAN, AMBER, TEAL, MIST]
    full = sum(p for _, p in langs) or 1
    for (name, p), c in zip(langs, colors):
        w = (x1 - x0) * p / full
        b += f'<rect x="{n(x)}" y="{n(y-4)}" width="{n(max(w-3, 2))}" height="8" rx="1.5" fill="{c}"/>'
        x += w
    lx, ly = x0, y + 34
    for i, ((name, p), c) in enumerate(zip(langs, colors)):
        label = f"{name} {p:.1f}%"
        b += f'<circle cx="{n(lx+5)}" cy="{n(ly-size*.35)}" r="5" fill="{c}"/>' + text(label, lx + 18, ly, size, PAPER)
        if cols and i % cols == cols - 1:
            lx, ly = x0, ly + 26
        else:
            lx += (x1 - x0) / cols if cols else width(label, size) + 50
    return b


def draw(user, login):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks, total = cal["weeks"], cal["totalContributions"]
    repos = user["repositories"]["totalCount"]
    langs = languages(user, login)
    a = plural(total, "contribution", "contributions") + " in the last year"
    c = plural(repos, "public repository", "public repositories")
    alt = f"GitHub activity: {a}, {c}. Languages: " + ", ".join(f"{k} {p:.1f}%" for k, p in langs) + "."

    b = text("GITHUB ACTIVITY", 32, 92, 64, PAPER, "display")
    b += text(a, 848, 70, 15, PAPER, "label", 0.01, "end") + text(c, 848, 92, 15, MIST, "label", 0.01, "end")
    b += route_map(weeks, 40, 140, 800 / (len(weeks) - 1), 16, 9, 268, 12.5, 16, 1)
    b += text("LANGUAGES IN PUBLIC REPOSITORIES", 32, 318, 12, MIST, "label", 0.07)
    b += language_line(langs, 32, 848, 342, 14.5, 0)
    panel("activity.svg", 880, 406, b, alt, INK, False)

    b = text("GITHUB ACTIVITY", 20, 58, 44, PAPER, "display")
    b += text(a, 20, 88, 15.5, PAPER) + text(c, 20, 111, 15.5, MIST)
    b += route_map(weeks, 22, 146, 316 / (len(weeks) - 1), 14, 7, 262, 13, 12, 2)
    b += text("LANGUAGES", 20, 306, 12, MIST, "label", 0.07)
    b += language_line(langs, 20, 340, 328, 15, 2)
    panel("activity-mobile.svg", 360, 410, b, alt, INK, False)
    print(alt)


if __name__ == "__main__":
    user_login = os.environ.get("PROFILE_LOGIN", "rohanbaigx2004")
    if len(sys.argv) > 1:
        data = json.load(open(sys.argv[1], encoding="utf-8"))
    else:
        data = fetch(user_login)
    draw(data, user_login)
