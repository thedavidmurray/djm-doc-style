"""Transit-map ("subway") flow diagrams: one main line of stations, optional branch loops below it.

Usage: python3 transit.py spec.json out.svg        (see examples/flow.json)
Spec keys: title, date, mode, mode_sub, main_y (default 245), stations, branches, captions,
legend_extra, legend (override the default legend labels), note.
Station: {x, kind, name, desc, model, tag, side}. kind: start | end | prompt (model step, teal dot)
| code (grey dot, no AI) | decision (grey diamond) | standin / option (teal dot, orange ring)
| v2 (dashed orange ring). desc may hold newlines. side: above | below (default alternates).
Branch: {x1, x2, y, dash, stations}. Caption: {x, y, text, anchor}. Canvas is 1000 x 700.
"""
from html import escape
import pathlib

W, H = 1000, 700
INK, LINE, TEAL, GREY, ORANGE, MUTED = "#1d2433", "#2b3442", "#0f7f7a", "#9aa1ab", "#e2711d", "#5b6472"
FONT = "'Instrument Sans', 'Helvetica Neue', Arial, sans-serif"
MONO = "'IBM Plex Mono', Menlo, monospace"
LEGEND = {}


def t(x, y, s, size=11, weight=400, fill=INK, anchor="middle", family=FONT, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{st}>{escape(s)}</text>')


def marker(x, y, kind):
    out = []
    if kind in ("start", "end"):
        out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{INK}" stroke-width="3.5"/>')
    elif kind == "decision":
        out.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" transform="rotate(45 {x} {y})" fill="{GREY}"/>')
    elif kind == "code":
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{GREY}"/>')
    else:  # prompt, standin, v2, option
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{TEAL}"/>')
        if kind in ("standin", "option"):
            out.append(f'<circle cx="{x}" cy="{y}" r="12.5" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>')
        if kind == "v2":
            out.append(f'<circle cx="{x}" cy="{y}" r="12.5" fill="none" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="3 3"/>')
    return "".join(out)


def pill(x, y, text):
    w = 7 * len(text) + 14
    return (f'<rect x="{x-w/2}" y="{y-9}" width="{w}" height="13" rx="6.5" fill="{ORANGE}"/>'
            + t(x, y + 0.5, text, size=8, weight=700, fill="#fff"))


def label(x, y, side, name, desc="", model="", tag="", anchor="middle"):
    """side 'above': block ends just above y; 'below': block starts below y."""
    lines = [l for l in desc.split("\n") if l] if desc else []
    rows = [("name", name)] + [("desc", l) for l in lines] + ([("model", model)] if model else []) + ([("tag", tag)] if tag else [])
    step = {"name": 15, "desc": 12.5, "model": 13, "tag": 16}
    total = sum(step[k] for k, _ in rows)
    cy = y - 20 - total + 12 if side == "above" else y + 30
    out = []
    for k, s in rows:
        if k == "name":
            out.append(t(x, cy, s, size=12.5, weight=700, anchor=anchor))
        elif k == "desc":
            out.append(t(x, cy, s, size=10, fill=MUTED, anchor=anchor))
        elif k == "model":
            out.append(t(x, cy, s, size=9, fill="#6b7280", family=MONO, anchor=anchor))
        else:
            out.append(pill(x, cy - 1, s))
        cy += step[k]
    return "".join(out)


def loop(x1, x2, y0, y1, r=18, dash=False):
    d = (f"M{x1},{y0} L{x1},{y1-r} Q{x1},{y1} {x1+r},{y1} L{x2-r},{y1} Q{x2},{y1} {x2},{y1-r} L{x2},{y0}")
    da = ' stroke-dasharray="10 7"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"{da}/>'


def legend(y, extra=()):
    items = [("prompt", LEGEND.get("prompt", "model step")), ("code", LEGEND.get("code", "code step (no AI)")),
             ("decision", LEGEND.get("decision", "code decision")), *extra, ("start", LEGEND.get("start", "start / end"))]
    out = [f'<line x1="40" y1="{y-18}" x2="960" y2="{y-18}" stroke="#d6d9de" stroke-width="1"/>']
    x = 50
    for kind, text in items:
        out.append(marker(x, y - 4, kind).replace('r="12.5"', 'r="9"').replace('r="9" fill="#fff"', 'r="6" fill="#fff"'))
        out.append(t(x + 16, y, text, size=10, fill=MUTED, anchor="start"))
        x += 32 + 6.2 * len(text)
    return "".join(out)


def page(title, date, mode, mode_sub, main_y, stations, branches, captions, legend_extra, note=""):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         "<style>@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400;0,700;1,400&amp;family=IBM+Plex+Mono&amp;display=swap');</style>",
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(40, 52, title, size=26, weight=700, anchor="start"),
         t(40, 72, date, size=11, fill=MUTED, anchor="start"),
         f'<text x="960" y="72" text-anchor="end" font-family="{FONT}"><tspan font-size="16" font-weight="700" fill="{INK}">{escape(mode)}</tspan>'
         f'<tspan font-size="11" fill="{MUTED}"> {escape(mode_sub)}</tspan></text>',
         f'<line x1="40" y1="84" x2="960" y2="84" stroke="{INK}" stroke-width="1.2"/>']
    for b in branches:
        s.append(loop(b["x1"], b["x2"], main_y, b["y"], dash=b.get("dash", False)))
    xs = [st["x"] for st in stations]
    s.append(f'<line x1="{min(xs)}" y1="{main_y}" x2="{max(xs)}" y2="{main_y}" stroke="{LINE}" stroke-width="6"/>')
    for i, st in enumerate(stations):
        side = st.get("side") or ("below" if st["kind"] in ("start", "end") or i % 2 == 0 else "above")
        s.append(marker(st["x"], main_y, st["kind"]))
        s.append(label(st["x"], main_y, side, st["name"], st.get("desc", ""), st.get("model", ""), st.get("tag", "")))
    for b in branches:
        for st in b.get("stations", []):
            s.append(marker(st["x"], b["y"], st["kind"]))
            dy = st.get("dy", 0)
            s.append(label(st["x"], b["y"] + dy, "below", st["name"], st.get("desc", ""), st.get("model", ""), st.get("tag", "")))
    for c in captions:
        s.append(t(c["x"], c["y"], c["text"], size=10.5, fill=MUTED, italic=True, anchor=c.get("anchor", "middle")))
    if note:
        s.append(t(40, H - 62, note, size=10, fill=ORANGE, anchor="start", weight=700))
    s.append(legend(H - 22, legend_extra))
    s.append("</svg>")
    return "\n".join(s)



def render(spec):
    global LEGEND
    LEGEND = spec.get("legend", {})
    return page(spec["title"], spec.get("date", ""), spec.get("mode", ""), spec.get("mode_sub", ""),
                spec.get("main_y", 245), spec["stations"], spec.get("branches", []), spec.get("captions", []),
                [tuple(x) for x in spec.get("legend_extra", [])], spec.get("note", ""))


if __name__ == "__main__":
    import json, sys
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2]); out.write_text(render(spec)); print(out)
