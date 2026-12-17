"""Small drawing kit for the profile graphics. Standard library only.

GitHub shows README images in a sandbox that cannot load fonts, so every word
is drawn as an outline taken from Archivo (see type.json).
"""
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
TYPE = json.loads((HERE / "type.json").read_text(encoding="utf-8"))

INK, NAVY, RULE = "#02101D", "#072237", "#23394B"
PAPER, MIST = "#F1FAEE", "#A9BED0"
AMBER, CYAN, TEAL = "#FFB703", "#00B4D8", "#219EBC"

TOKEN = re.compile(r"[A-Za-z]|-?\d+(?:\.\d+)?")


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def width(s, size, cut="label", track=0.0):
    t = TYPE[cut]
    w = sum(t["glyphs"][c][0] for c in s)
    w += sum(t["kern"].get(a + b, 0) for a, b in zip(s, s[1:]))
    return w * size / 1000 + track * size * (len(s) - 1)


def text(s, x, y, size, fill=PAPER, cut="label", track=0.0, anchor="start", extra=""):
    t, k = TYPE[cut], size / 1000
    if anchor != "start":
        x -= width(s, size, cut, track) * (0.5 if anchor == "middle" else 1)
    out, prev = [], ""
    for c in s:
        x += t["kern"].get(prev + c, 0) * k
        adv, d = t["glyphs"][c]
        axis, cmd = 0, ""
        for tok in TOKEN.findall(d):
            if tok.isalpha():
                cmd, axis = tok, 0
                out.append(tok)
                continue
            horizontal = cmd == "H" or (cmd != "V" and axis % 2 == 0)
            v = float(tok) * k + (x if horizontal else y)
            out.append(n(v) + " ")
            axis += 1
        x += adv * k + track * size
        prev = c
    return f'<path fill="{fill}" {extra}d="{"".join(out).strip()}"/>'


def route(points, r=10):
    """Polyline with softly rounded corners. Returns (path data, length)."""
    d, length = [f"M{n(points[0][0])} {n(points[0][1])}"], 0
    for i in range(1, len(points)):
        (x0, y0), (x1, y1) = points[i - 1], points[i]
        seg = math.hypot(x1 - x0, y1 - y0)
        length += seg
        if i < len(points) - 1:
            x2, y2 = points[i + 1]
            nxt = math.hypot(x2 - x1, y2 - y1)
            q = min(r, seg / 2, nxt / 2)
            ax, ay = x1 - (x1 - x0) / seg * q, y1 - (y1 - y0) / seg * q
            bx, by = x1 + (x2 - x1) / nxt * q, y1 + (y2 - y1) / nxt * q
            d.append(f"L{n(ax)} {n(ay)}Q{n(x1)} {n(y1)} {n(bx)} {n(by)}")
        else:
            d.append(f"L{n(x1)} {n(y1)}")
    return "".join(d), length


def line(points, color, w=7, halo=22, r=10):
    d, _ = route(points, r)
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{halo}" stroke-opacity=".13"/>'
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    )


def train(points, seconds, delay=0, w=3, size=22, r=10):
    """A short light that travels the line. Hidden when motion is reduced."""
    d, length = route(points, r)
    gap = length + size
    return (
        f'<path class="train" d="{d}" fill="none" stroke="{PAPER}" stroke-width="{w}" stroke-linecap="round" '
        f'stroke-dasharray="{size} {n(gap)}" stroke-dashoffset="{size}" '
        f'style="--to:{n(-length)}px;animation-duration:{seconds}s;animation-delay:{delay}s"/>'
    )


def station(x, y, r=6.5, ring=INK):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill="#fff" stroke="{ring}" stroke-width="3"/>'


def interchange(x0, y0, x1, y1, dots, r=13):
    """Pill that joins several lines, like the one on the portfolio."""
    out = (
        f'<line x1="{n(x0)}" y1="{n(y0)}" x2="{n(x1)}" y2="{n(y1)}" stroke="{INK}" stroke-width="{2*r+6}" stroke-linecap="round"/>'
        f'<line x1="{n(x0)}" y1="{n(y0)}" x2="{n(x1)}" y2="{n(y1)}" stroke="#fff" stroke-width="{2*r}" stroke-linecap="round"/>'
    )
    return out + "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="3.6" fill="{INK}"/>' for x, y in dots)


STYLE = (
    "<style>"
    ".train{animation:go 9s linear infinite}"
    "@keyframes go{to{stroke-dashoffset:var(--to)}}"
    ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.8s ease-out infinite}"
    "@keyframes pulse{0%{transform:scale(1);opacity:.55}80%,100%{transform:scale(2.4);opacity:0}}"
    "@media (prefers-reduced-motion:reduce){.train,.pulse{animation:none;display:none}}"
    "</style>"
)


def panel(name, w, h, body, title, bg=INK, grid=True):
    title = title.replace("&", "&amp;")
    dots = (
        '<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="12" cy="12" r="1" fill="{MIST}" fill-opacity=".16"/></pattern>'
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{STYLE}"
        f'<defs>{dots}<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
        f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{bg}"/>'
        + (f'<rect width="{w}" height="{h}" fill="url(#g)"/>' if grid else "")
        + f"{body}</g></svg>\n"
    )
    path = ASSETS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")
    return path
