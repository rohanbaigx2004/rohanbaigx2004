"""Draws the ticker, services board, process line and repository cards.

Run `python3 scripts/panels_more.py` after editing any wording below.
"""
from draw import *
from panels import caps, G, M

EXTRA = (
    "<style>.slide{animation:slide 38s linear infinite}@keyframes slide{to{transform:translateX(var(--w))}}"
    ".row{opacity:0;animation:row 16s ease-in-out infinite}@keyframes row{0%{opacity:0}2%,10%{opacity:1}13%,100%{opacity:0}}"
    ".blink{animation:blink 1.6s steps(2,jump-none) infinite}@keyframes blink{0%{opacity:1}100%{opacity:.25}}"
    "@media (prefers-reduced-motion:reduce){.slide,.row,.blink{animation:none}}</style>"
)

TICKER = ["Websites", "Web applications", "SaaS platforms", "Management dashboards",
          "AI-powered features", "Workflow automation", "UI/UX design", "Brand identity"]


def ticker(name, w, h, size):
    x, b = 0, ""
    for s in TICKER:
        s = s.upper()
        b += text(s, x, h / 2 + size * 0.35, size, AMBER, "label", 0.09)
        x += width(s, size, "label", 0.09) + size * 1.6
        b += f'<circle cx="{n(x)}" cy="{h/2}" r="3" fill="{CYAN}"/>'
        x += size * 1.6
    lead = 124 if w > 500 else 0
    body = EXTRA + f'<g transform="translate({lead + 20} 0)"><g class="slide" style="--w:{n(-x)}px">{b}<g transform="translate({n(x)} 0)">{b}</g></g></g>'
    if lead:
        body += f'<rect width="{lead}" height="{h}" fill="{AMBER}"/>' + text("NOW BUILDING", lead / 2, h / 2 + 4.3, 12, INK, "label", 0.05, "middle")
    panel(name, w, h, body, "Now building: " + ", ".join(TICKER) + ".", INK, False)


SERVICES = [
    ("Front-End Development", "React, TypeScript, Tailwind CSS", CYAN),
    ("Full-Stack MERN Applications", "MongoDB, Express, React, Node.js", CYAN),
    ("SaaS & Management Dashboards", "CRM, pipelines, reporting", TEAL),
    ("UI/UX & Product Design", "Figma, design systems", AMBER),
    ("Graphic Design & Branding", "Identity, billboards, stationery", AMBER),
    ("AI & Automation", "AI integration, smart workflows", TEAL),
    ("WordPress, Elementor & Shopify", "Content sites and stores", TEAL),
    ("Creative Development & Motion", "GSAP, Framer Motion, Three.js", AMBER),
]
LINE = {CYAN: "Engineering", TEAL: "Build", AMBER: "Design"}
SERVICES_ALT = "Services: " + "; ".join(f"{a} ({d})" for a, d, _ in SERVICES) + "."


def services():
    top, p = 158, 47
    b = EXTRA + text("DEPARTURES", M, 92, 64, PAPER, "display")
    b += text("Eight services, three lines", 848, 90, 15, MIST, "label", 0.01, "end")
    for x, s in ((M, "No."), (84, "Service"), (500, "Calling at"), (744, "Line")):
        b += caps(s, x, 134, 11.5, MIST)
    for i, (name, detail, c) in enumerate(SERVICES):
        y = top + i * p
        b += f'<rect class="row" style="animation-delay:{i*2}s" x="0" y="{n(y-13)}" width="880" height="{p}" fill="{c}" fill-opacity=".17"/>'
        b += f'<rect x="{M}" y="{n(y-13.5)}" width="816" height="1" fill="{RULE}"/>'
        base = y + 18.5
        b += text(f"0{i+1}", M, base, 15, c, "label", 0.04)
        b += text(name.upper(), 84, base + 3, 28, PAPER, "display", 0.004)
        b += text(detail, 500, base, 14.5, MIST, "label", 0.005)
        b += f'<circle cx="750" cy="{n(y+13)}" r="6" fill="{c}"/>' + text(LINE[c], 764, base, 14.5, PAPER, "label", 0.005)
    panel("services.svg", 880, top + 8 * p + 8, b, SERVICES_ALT, INK, False)


def services_mobile():
    top, p = 104, 64
    b = EXTRA + text("DEPARTURES", 20, 60, 48, PAPER, "display")
    for i, (name, detail, c) in enumerate(SERVICES):
        y = top + i * p
        b += f'<rect class="row" style="animation-delay:{i*2}s" x="0" y="{y-16}" width="360" height="{p}" fill="{c}" fill-opacity=".17"/>'
        b += f'<rect x="20" y="{n(y-16.5)}" width="320" height="1" fill="{RULE}"/>'
        b += f'<circle cx="27" cy="{y+6}" r="6" fill="{c}"/>'
        b += text(name.upper(), 46, y + 14, 21.5, PAPER, "display", 0.004) + text(detail, 46, y + 35, 14.5, MIST, "label", 0.005)
    panel("services-mobile.svg", 360, top + 8 * p - 6, b, SERVICES_ALT, INK, False)


PROCESS = [
    ("Strategy", AMBER, ["Discovery & planning", "Architecture blueprint", "Database & API planning", "UI/UX direction", "Development roadmap"]),
    ("Engineering", CYAN, ["Frontend development", "Backend engineering", "API & AI integration", "Database architecture", "Motion & interaction", "Testing & optimization"]),
    ("Launch", TEAL, ["Responsive testing", "Performance optimization", "Security review", "Production deployment", "Technical documentation", "Post-launch improvements"]),
]
PROCESS_ALT = "How I work. " + " ".join(f"{a}: {', '.join(l)}." for a, _, l in PROCESS)


def process():
    xs = [M + 8, 320, 608]
    y = 168
    b = text("FROM FIRST IDEA TO LAUNCH", M, 92, 64, PAPER, "display")
    b += line([(xs[2], y), (880, y)], TEAL) + line([(xs[1], y), (xs[2], y)], CYAN) + line([(0, y), (xs[1], y)], AMBER)
    b += train([(0, y), (880, y)], 7, 0, 3, 30)
    for i, ((name, c, items), x) in enumerate(zip(PROCESS, xs)):
        b += f'<circle cx="{x}" cy="{y}" r="17" fill="{NAVY}"/><circle cx="{x}" cy="{y}" r="14" fill="#fff"/>'
        b += text(str(i + 1), x, y + 5.4, 15, INK, "label", 0, "middle")
        b += text(name.upper(), x - 8, y + 62, 34, c, "display")
        for j, s in enumerate(items):
            b += text(s, x - 8, y + 94 + j * 25, 15, PAPER, "label", 0.005)
    panel("process.svg", 880, y + 94 + 5 * 25 + 34, b, PROCESS_ALT, NAVY)


def process_mobile():
    b = text("FROM FIRST IDEA", 20, 58, 44, PAPER, "display") + text("TO LAUNCH", 20, 102, 44, PAPER, "display")
    y, x, marks = 146, 34, []
    for name, c, items in PROCESS:
        marks.append((y, name, c, items))
        y += 44 + len(items) * 26 + 22
    end = y - 8
    for i, (y0, name, c, items) in enumerate(marks):
        b += line([(x, y0), (x, marks[i + 1][0] if i < 2 else end)], c, 6, 14)
    b += train([(x, 146), (x, end)], 8, 0, 3, 24)
    for i, (y0, name, c, items) in enumerate(marks):
        b += f'<circle cx="{x}" cy="{y0}" r="17" fill="{NAVY}"/><circle cx="{x}" cy="{y0}" r="14" fill="#fff"/>'
        b += text(str(i + 1), x, y0 + 5.4, 15, INK, "label", 0, "middle") + text(name.upper(), 64, y0 + 10, 30, c, "display")
        for j, s in enumerate(items):
            b += text(s, 64, y0 + 40 + j * 26, 16, PAPER, "label", 0.005)
    panel("process-mobile.svg", 360, end, b, PROCESS_ALT, NAVY)


def repo(name, title, lines, tags, color):
    """Link card for a repository, 412 px wide: two fit a row on desktop, one on a phone."""
    w, h = 412, 208
    pts = [(0, 34), (300, 34), (334, 68), (334, 96)]
    b = line(pts, color, 5, 14) + train(pts, 6, 0, 2.4)
    b += station(32, 34, 6.5) + caps("Repository", 24, 66, 11, MIST)
    b += text(title, 24, 104, 34, PAPER, "display", 0.004)
    b += '<g transform="translate(334 108)"><circle r="17" fill="#fff"/><path d="M-5 5l10-10m-8 0h8v8" fill="none" stroke="#02101D" stroke-width="2.4"/></g>'
    for i, s in enumerate(lines):
        b += text(s, 24, 134 + i * 22, 16, MIST, "label", 0.003)
    b += text(tags, 24, 191, 14, color, "label", 0.01)
    panel(name, w, h, b, f"Repository {title}. {' '.join(lines)} {tags}.", NAVY)


if __name__ == "__main__":
    ticker("ticker.svg", 880, 44, 14)
    ticker("ticker-mobile.svg", 360, 40, 14)
    services(); services_mobile(); process(); process_mobile()
    repo("repo-portfolio.svg", "rohan-baig-dev", ["An earlier edition of my portfolio,", "with the source in the open."],
         "React 19 · TypeScript · TanStack Start · GSAP", CYAN)
    repo("repo-profile.svg", "rohanbaigx2004", ["This page. Every map is drawn in code and", "the activity graphic updates itself daily."],
         "Python · SVG · GitHub Actions", AMBER)
