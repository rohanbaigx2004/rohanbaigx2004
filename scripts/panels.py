"""Draws the fixed graphics: banner, section headers, stack map, contact.

Run `python3 scripts/panels.py` after editing any wording or layout below.
"""
from draw import *

M = 32  # side margin on desktop


def caps(s, x, y, size=12.5, fill=PAPER, anchor="start"):
    return text(s.upper(), x, y, size, fill, "label", 0.07, anchor)


def stop(x, y, label, side="below", gap=24, size=13, fill=PAPER):
    if side == "right":
        return station(x, y) + text(label, x + 18, y + size * 0.36, size, fill, "label", 0.01)
    dy = gap if side == "below" else -gap + size * 0.7
    return station(x, y) + text(label, x, y + dy, size, fill, "label", 0.01, "middle")


# ---------------------------------------------------------------- banner

GAP = 66
u = width("M. ROHAN", 1, "display") + width("BAIG", 1, "display")
SIZE = (880 - 2 * M - GAP) / u
G = M + width("M. ROHAN", SIZE, "display") + GAP / 2  # the lines pass here


def hero():
    base, cap = 512, SIZE * TYPE["display"]["cap"] / 1000
    ix = 322
    amber = [(0, 98), (G - 14 - 64, 98), (G - 14, 162), (G - 14, 534), (G - 14 - 20, 554), (0, 554)]
    cyan = [(G, 0), (G, 600)]
    teal = [(880, 178), (G + 14 + 84, 178), (G + 14, 262), (G + 14, 534), (G + 14 + 20, 554), (880, 554)]
    b = line(teal, TEAL) + line(cyan, CYAN) + line(amber, AMBER)
    b += train(amber, 11) + train(cyan, 7, 1.5) + train(teal, 10, 3)
    b += f'<circle class="pulse" cx="{M+6}" cy="44" r="6" fill="{AMBER}"/><circle cx="{M+6}" cy="44" r="5" fill="{AMBER}"/>'
    b += caps("Available for selected projects / collaborations", M + 24, 48.5)
    for i, s in enumerate(("I DESIGN. I ENGINEER.", "I BUILD DIGITAL", "EXPERIENCES.")):
        b += text(s, M, 208 + i * 60, 64, PAPER, "display")
    b += stop(M + 52, 98, "UI/UX Designer") + stop(M + 208, 98, "Creative Developer")
    b += stop(G, 82, "Full-Stack Developer", "right")
    b += stop(734, 178, "SaaS & Dashboards", "above") + stop(812, 178, "AI & Automation")
    b += f'<circle class="pulse" cx="{n(G)}" cy="{ix}" r="22" fill="none" stroke="{PAPER}" stroke-width="1.5"/>'
    b += interchange(G - 14, ix, G + 14, ix, [(G - 14, ix), (G, ix), (G + 14, ix)])
    b += caps("You are here", G + 46, ix + 4.5, 12, MIST)
    b += text("M. ROHAN", M, base, SIZE, PAPER, "display")
    b += text("BAIG", G + GAP / 2, base, SIZE, PAPER, "display")
    panel("hero.svg", 880, 600, b, "M. Rohan Baig. Full-stack developer, creative developer and UI/UX designer.")


def hero_mobile():
    w, h, m = 360, 560, 20
    s = (w - 2 * m) / width("M. ROHAN", 1, "display")
    cap = s * TYPE["display"]["cap"] / 1000
    y1 = 74 + cap
    y2 = y1 + cap + 16
    xs = (m + 6, m + 20, m + 34)
    yb = y2 + 34
    a = [(w, yb), (xs[0] + 14, yb), (xs[0], yb + 14), (xs[0], h)]
    c = [(w, yb + 14), (xs[1] + 14, yb + 14), (xs[1], yb + 28), (xs[1], h)]
    t = [(w, yb + 28), (xs[2] + 14, yb + 28), (xs[2], yb + 42), (xs[2], h)]
    b = line(t, TEAL, 6, 14) + line(c, CYAN, 6, 14) + line(a, AMBER, 6, 14)
    b += train(a, 8) + train(c, 7, 1.5) + train(t, 9, 3)
    b += f'<circle class="pulse" cx="{m+5}" cy="36" r="5" fill="{AMBER}"/><circle cx="{m+5}" cy="36" r="4.5" fill="{AMBER}"/>'
    b += caps("Available for selected projects", m + 20, 40.5, 12)
    b += text("M. ROHAN", m, y1, s, PAPER, "display") + text("BAIG", m, y2, s, PAPER, "display")
    y = yb + 76
    for i, label in ((1, "Full-Stack Developer"), (0, "Creative Developer"), (0, "UI/UX Designer"),
                     (2, "SaaS & Dashboard Developer"), (2, "AI & Automation Enthusiast")):
        b += station(xs[i], y, 6) + text(label, m + 58, y + 6, 17, PAPER, "label")
        y += 38
    panel("hero-mobile.svg", w, h, b, "M. Rohan Baig. Full-stack developer, creative developer and UI/UX designer.")


# ---------------------------------------------------------------- selected work header

def work():
    pts = [(G, 0), (G, 52), (G + 22, 74), (880, 74)]
    b = line(pts, CYAN) + train(pts, 5)
    b += text("SELECTED WORK", M, 92, 64, PAPER, "display")
    for i in range(7):
        x = G + 52 + i * (880 - M - 8 - G - 52) / 6
        b += station(x, 74, 6) + text(f"0{i+1}", x, 102, 12, MIST, "label", 0.02, "middle")
    panel("work.svg", 880, 132, b, "Selected work")


def work_mobile():
    pts = [(300, 0), (300, 60), (284, 76), (0, 76)]
    b = line(pts, CYAN, 6, 14) + train(pts, 5)
    b += text("SELECTED WORK", 20, 54, 42, PAPER, "display")
    for i in range(7):
        b += station(26 + i * 40, 76, 5.5)
    panel("work-mobile.svg", 360, 98, b, "Selected work")


# ---------------------------------------------------------------- stack

DESIGN = ["UI/UX", "Design systems", "Figma", "Photoshop", "Illustrator"]
MOTION = ["GSAP", "Framer Motion", "Three.js"]
FRONT = ["JavaScript", "TypeScript", "React", "Tailwind CSS"]
BACK = ["Node.js", "Express", "MongoDB", "REST APIs"]
BUILD = ["WordPress", "Elementor", "Shopify", "SaaS dashboards"]
SHIP = ["AI integration", "Automation", "Git & GitHub"]
STACK_ALT = "Technologies, drawn as a route map with a design line, an engineering line and a build line."


def stack():
    xs = [72, 180, 280, 374, 472]
    ya, yc, yb, yt, ys = 184, 306, 382, 420, 478
    amber = [(0, ya), (516, ya), (516 + yc - 16 - ya, yc - 16), (880, yc - 16)]
    cyan = [(0, yc), (880, yc)]
    back = [(433, yc + 3), (430 + yb - yc, yb), (880, yb)]
    teal = [(0, yt), (486, yt), (486 + ys - yt, ys), (880, ys)]
    b = line(teal, TEAL) + line(back, CYAN) + line(cyan, CYAN) + line(amber, AMBER)
    b += train(amber, 10) + train(cyan, 8, 1) + train(back, 6, 3) + train(teal, 11, 2)
    b += text("WHAT I WORK WITH", M, 92, 64, PAPER, "display")
    for y, c, s in ((ya, AMBER, "Design line"), (yc, CYAN, "Engineering line"), (yt, TEAL, "Build line")):
        b += caps(s, M, y - 24, 12, c)
    for x, s in zip(xs, DESIGN):
        b += stop(x, ya, s, size=14, gap=28)
    for x, s in zip(xs, FRONT):
        b += stop(x, yc, s, size=14, gap=28)
    for x, s in zip((668, 752, 834), MOTION):
        b += interchange(x, yc - 16, x, yc, [], 7) + text(s, x, yc - 36, 14, PAPER, "label", 0.01, "middle")
    for x, s in zip((566, 654, 742, 830), BACK):
        b += stop(x, yb, s, size=14, gap=28)
    for x, s in zip((72, 180, 280, 396), BUILD):
        b += stop(x, yt, s, size=14, gap=28)
    for x, s in zip((604, 716, 822), SHIP):
        b += stop(x, ys, s, size=14, gap=28)
    panel("stack.svg", 880, 536, b, STACK_ALT, NAVY)


def stack_mobile():
    w, m, x2, p = 360, 28, 196, 35
    top = 150
    left, right = DESIGN + MOTION, FRONT + BACK
    end = top + 7 * p
    b = text("WHAT I WORK WITH", 20, 58, 44, PAPER, "display")
    amber = [(m, top - 18), (m, end + 18)]
    cyan = [(x2, top - 18), (x2, end + 18)]
    b += line(amber, AMBER, 6, 14) + line(cyan, CYAN, 6, 14) + train(amber, 7) + train(cyan, 7, 2)
    b += caps("Design line", 20, top - 36, 12, AMBER) + caps("Engineering line", x2 - 8, top - 36, 12, CYAN)
    for i, (a, c) in enumerate(zip(left, right)):
        y = top + i * p
        b += station(m, y, 6) + text(a, m + 18, y + 5.5, 16, PAPER)
        b += station(x2, y, 6) + text(c, x2 + 18, y + 5.5, 16, PAPER)
    t0 = end + 84
    t1 = t0 + 3 * p
    teal = [(m, t0 - 18), (m, t1 + 12), (m + 18, t1 + 30), (x2 - 18, t1 + 30), (x2, t1 + 12), (x2, t0 - 18)]
    b += line(teal, TEAL, 6, 14) + train(teal, 9, 1) + caps("Build line", 20, t0 - 36, 12, TEAL)
    for i, s in enumerate(BUILD):
        b += station(m, t0 + i * p, 6) + text(s, m + 18, t0 + i * p + 5.5, 16, PAPER)
    for i, s in enumerate(SHIP):
        b += station(x2, t0 + i * p, 6) + text(s, x2 + 18, t0 + i * p + 5.5, 16, PAPER)
    panel("stack-mobile.svg", w, int(t1 + 60), b, STACK_ALT, NAVY)


# ---------------------------------------------------------------- contact

def contact():
    pts = [(G, 0), (G, 40), (G + 60, 100), (G + 60, 206), (G + 60 + 24, 230), (812, 230)]
    b = line(pts, AMBER) + train(pts, 6)
    b += text("LET’S BUILD", M, 104, 84, PAPER, "display")
    b += text("SOMETHING", M, 178, 84, PAPER, "display")
    b += text("THAT MATTERS.", M, 252, 84, PAPER, "display")
    b += f'<circle class="pulse" cx="812" cy="230" r="12" fill="none" stroke="{AMBER}" stroke-width="2"/>'
    b += f'<circle cx="812" cy="230" r="13" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="812" cy="230" r="5" fill="{AMBER}"/>'
    b += caps("Next stop: your project", 848, 200, 12.5, PAPER, "end")
    panel("contact.svg", 880, 286, b, "Let's build something that matters.")


def contact_mobile():
    pts = [(324, 0), (324, 180), (308, 196), (34, 196)]
    b = line(pts, AMBER, 6, 14) + train(pts, 6)
    for i, s in enumerate(("LET’S BUILD", "SOMETHING", "THAT MATTERS.")):
        b += text(s, 20, 62 + i * 48, 50, PAPER, "display")
    b += f'<circle cx="30" cy="196" r="11" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="30" cy="196" r="4" fill="{AMBER}"/>'
    panel("contact-mobile.svg", 360, 224, b, "Let's build something that matters.")


def button(name, label, solid=False):
    w, h = 152, 46
    fill, ink = (AMBER, INK) if solid else (INK, PAPER)
    tw = width(label.upper(), 13, "label", 0.06)
    x = (w - tw - 20) / 2
    ax, ay = x + tw + 11, h / 2
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title>'
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{(h-2)/2}" fill="{fill}" stroke="{AMBER if solid else CYAN}" stroke-width="2"/>'
        + text(label.upper(), x, h / 2 + 4.6, 13, ink, "label", 0.06)
        + f'<path d="M{n(ax)} {n(ay+4.5)}l9-9m-7 0h7v7" fill="none" stroke="{ink}" stroke-width="2"/></svg>\n'
    )
    (ASSETS / name).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    hero(); hero_mobile(); work(); work_mobile(); stack(); stack_mobile(); contact(); contact_mobile()
    button("btn-portfolio.svg", "Portfolio", True)
    button("btn-linkedin.svg", "LinkedIn")
    button("btn-email.svg", "Email")
    button("btn-whatsapp.svg", "WhatsApp")
