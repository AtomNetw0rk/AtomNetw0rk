"""Shared drawing kit: outlined text, themes, frames. Standard library only."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
ASSETS = HERE.parent / "assets"
FONTS = json.loads((HERE / "glyphs.json").read_text(encoding="utf8"))

# Colours come from the AtomNet site: near-black, off-white, and one red.
THEMES = {
    "dark": dict(bg="#111111", panel="#161616", ink="#fafafa", mute="#a3a3a3", faint="#7d7d7d", line="#333333", hair="#262626",
                 red="#ff4757", dot="#b3122a", ring="#ff8a95", dust="#8a8a8a", inv="#ffffff", invink="#111111",
                 levels=["#1d1d1d", "#560a14", "#93101f", "#d41c33", "#ff4757"]),
    "light": dict(bg="#fafafa", panel="#ffffff", ink="#111111", mute="#525252", faint="#6f6f6f", line="#cfcfcf", hair="#e4e4e4",
                  red="#e0182d", dot="#77040e", ring="#b80f22", dust="#9a9a9a", inv="#111111", invink="#ffffff",
                  levels=["#ebebeb", "#f6b9c0", "#ee6f7d", "#e0182d", "#77040e"]),
}

def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s

def width(s, font, size, ls=0):
    f = FONTS[font]; k = size / f["upm"]
    return sum(f["g"][c][0] * k + ls for c in s) - (ls if s else 0)

def text(x, y, s, font, size, fill, ls=0, anchor="start", extra=""):
    """font: d=Space Grotesk 700, s=Space Grotesk 600, m=JetBrains Mono 500, i=Inter 400"""
    f = FONTS[font]; k = size / f["upm"]
    if anchor == "end": x -= width(s, font, size, ls)
    if anchor == "middle": x -= width(s, font, size, ls) / 2
    out = []
    for c in s:
        adv, cmds = f["g"][c]
        for cmd in cmds:
            p = cmd[1:]
            out.append(cmd[0] + " ".join(n(x + v * k) if i % 2 == 0 else n(y - v * k) for i, v in enumerate(p)))
        x += adv * k + ls
    return f'<path fill="{fill}" d="{"".join(out)}" {extra}/>'

def wrap(s, font, size, maxw):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if width(t, font, size) > maxw and cur:
            lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]

def svg(w, h, body, label, css="", always=False):
    # always=True keeps moving even when the visitor's system reduces motion (hero only, owner's choice)
    style = f"<style>{css}</style>" if always else f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.mo{{display:none}}.st{{display:inline!important}}}}</style>"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f"<title>{label}</title>{style}{body}</svg>")

def frame(w, h, t):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="{t["bg"]}" stroke="{t["line"]}"/>'

def save(name, data):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(data, encoding="utf8", newline="\n")
