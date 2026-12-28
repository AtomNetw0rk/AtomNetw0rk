"""Draws every asset on the profile. Run: python scripts/build.py   (activity only: python scripts/build.py activity)"""
import base64, datetime as dt, json, os, random, subprocess, sys, urllib.request
from kit import *
import atom
USER = "AtomNetw0rk"
RISE = "@keyframes up{from{transform:translateY(28px);opacity:0}}@keyframes in{from{opacity:0}}@keyframes dr{from{transform:scaleX(0)}}@keyframes bl{50%{opacity:.35}}.up{animation:up .8s cubic-bezier(.22,1,.36,1) backwards}.in{animation:in 1s ease backwards}.bl{animation:bl 2.4s ease-in-out infinite}"
ARROW = lambda x, y, s, c, w=2: f'<path d="M{x} {y+s}L{x+s} {y}M{n(x+s*.22)} {y}H{x+s}V{n(y+s*.78)}" fill="none" stroke="{c}" stroke-width="{w}"/>'

def logo(x, y, s, t):
    e = "".join(f'<ellipse rx="44" ry="14" transform="rotate({a})" fill="none" stroke="{t["red"]}" stroke-width="3"/>' for a in (-35, 35, 90))
    return f'<g transform="translate({x} {y}) scale({s})">{e}<circle r="19" fill="#c00318"/><circle cx="-6" cy="-6" r="6" fill="#ff9aa4"/></g>'

def stars(w, h, t, k, seed):
    r = random.Random(seed)
    return "".join(f'<rect x="{r.randint(8,w-10)}" y="{r.randint(8,h-10)}" width="1.6" height="1.6" fill="{t["dust"]}" opacity="{r.uniform(.12,.5):.2f}"/>' for _ in range(k))

def headline(x, y, lines, size, lh, t):
    out, i = [], 0
    for li, line in enumerate(lines):
        cx = x; ls = -size*.022
        for w in line.split():
            dot = w.endswith("..");  w = w[:-1] if dot else w
            core, tail = (w[:-1], ".") if dot else (w, "")
            red = core.startswith("sulli1")
            if red:  # open up the "i1" pair, which collides at display size
                a = width("sulli", "d", size, ls) + size*.085
                g = text(cx, y+li*lh, "sulli", "d", size, t["red"], ls) + text(cx+a, y+li*lh, core[5:], "d", size, t["red"], ls)
                cw = a + width(core[5:], "d", size, ls)
            else:
                g = text(cx, y+li*lh, core, "d", size, t["ink"], ls); cw = width(core, "d", size, ls)
            if tail: g += text(cx+cw+ls, y+li*lh, ".", "d", size, t["red"]); cw += width(".", "d", size)
            out.append(f'<g class="up" style="animation-delay:{.12+i*.07:.2f}s">{g}</g>'); i += 1
            cx += cw + size*.25
    return "".join(out)

def hero(t, mobile):
    label = "sulli1, AtomNet digital product studio: I build digital products that grow businesses."
    if mobile:
        W, H, M = 720, 1130, 40
        a = atom.atom(360, 318, 268, t); lines = ["I'm sulli1. I build", "digital products", "that grow", "businesses.."]; hy, hs, lh = 722, 70, 76
        sub, sy, ss, sw = "Online stores, custom software, AI, Web3 and 3D, in Persian and English.", 1024, 29, 640
    else:
        W, H, M = 1280, 640, 48
        a = atom.atom(1000, 366, 252, t); lines = ["I'm sulli1. I build", "digital products that", "grow businesses.."]; hy, hs, lh = 252, 66, 74
        sub, sy, ss, sw = "Online stores, corporate websites, custom software, AI, Web3 and 3D, in Persian and English.", 460, 22, 600
    b = frame(W, H, t) + stars(W, H, t, 130 if not mobile else 90, 7) + a
    top = 52
    b += logo(M+20, top, .48, t) + text(M+54, top-2, "ATOMNET", "d", 21 if not mobile else 25, t["ink"]) + text(M+54, top+18+(4 if mobile else 0), "[ STUDIO_26 ]", "m", 12.5 if not mobile else 17, t["mute"], .8)
    if not mobile:
        b += text(W-M, top+6, "github.com/AtomNetw0rk", "m", 14, t["mute"], .4, "end") + f'<path d="M1 92.5H{W-1}" stroke="{t["line"]}"/>'
    py = 134 if not mobile else 594; fs = 14 if not mobile else 20; ph = 34 if not mobile else 44
    pw = width("Taking new projects", "m", fs) + fs*3
    b += (f'<g class="in"><rect x="{M}.5" y="{py}.5" width="{n(pw)}" height="{ph}" fill="{t["bg"]}" stroke="{t["line"]}"/><circle class="bl" cx="{M+fs*1.1}" cy="{py+ph/2+.5}" r="{fs*.34:.1f}" fill="#10b981"/>'
          + text(M+fs*2, py+ph/2+fs*.36, "Taking new projects", "m", fs, t["ink"]))
    if not mobile: b += text(M+pw+20, py+ph/2+5, "[ DIGITAL PRODUCT STUDIO ]", "m", 14, t["mute"], 1)
    b += "</g>" + headline(M, hy, lines, hs, lh, t)
    b += '<g class="in" style="animation-delay:.9s">' + "".join(text(M, sy+i*ss*1.5, l, "i", ss, t["mute"]) for i, l in enumerate(wrap(sub, "i", ss, sw))) + "</g>"
    if not mobile:
        b += f'<rect x="{M}" y="544" width="600" height="1" fill="{t["line"]}" style="animation:dr 1.2s .8s cubic-bezier(.22,1,.36,1) backwards;transform-origin:{M}px 0"/>'
        b += '<g class="in" style="animation-delay:1.2s">' + text(M, 588, "SELECTED CLIENTS", "m", 13, t["mute"], 1) + text(M+184, 589, "Caspian Sanat Zaal", "s", 19, t["ink"]) + text(M+396, 589, "Zaal Market", "s", 19, t["ink"]) + "</g>"
    return svg(W, H, b, label, RISE + atom.CSS, always=True)

def button(label, t, primary):
    fs = 14; w = round(width(label, "m", fs, .6) + 62); h = 44
    bg, ink = (t["inv"], t["invink"]) if primary else (t["bg"], t["ink"])
    b = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="{bg}" stroke="{t["inv"] if primary else t["faint"]}"/>' + text(20, 27, label, "m", fs, ink, .6) + ARROW(w-31, 17, 10, t["red"] if not primary else ink, 1.8)
    return svg(w, h+8, b, label)

def heading(eyebrow, title, t):
    e = f"[ {eyebrow} ]"; tw = width(title, "d", 34, -.7)
    w = round(max(width(e, "m", 13, 1), tw+14)) + 4
    return svg(w, 78, text(0, 18, e, "m", 13, t["faint"], 1) + text(0, 62, title, "d", 34, t["ink"], -.7) + text(tw, 62, ".", "d", 34, t["red"]), title)

WORK = [
    ("zaal-market", "E-COMMERCE / EXPORT", "Live", "Zaal Market", "A four-language store for organic Persian products, with retail checkout for Iran and a wholesale channel.", ["React", "TypeScript", "Express"]),
    ("cs-zaal", "INDUSTRIAL B2B", "Live", "Caspian Sanat Zaal", "A bilingual site for a pipe and fittings supplier: 42-product technical catalogue and a product simulator.", ["React", "TypeScript", "Tailwind"]),
    ("siw", "CROSS-CHAIN / DEFI", "Testnet", "Interchain Escrow", "Value crosses from Base to Stellar through Axelar. Claim, refund and timeout are enforced on-chain.", ["Rust / Soroban", "Solidity", "Axelar"]),
    ("glb-viewer", "AUGMENTED REALITY", "Live", "GLB Viewer", "Upload a 3D model and place it in the real world: WebXR on Android, Quick Look on iOS.", ["Next.js", "React", "WebXR"]),
    ("voting-dapp", "SMART CONTRACTS", "Testnet", "On-Chain Voting", "Two Soroban contracts talk to each other: one stores proposals, one checks wallets and blocks double votes.", ["Rust / Soroban", "React", "Vite"]),
    ("sulli-run", "GAME / WEBGL", "Playable", "Sulli Run", "A cyberpunk endless runner in the browser: a gorilla sprinting through a neon city, by keyboard or swipe.", ["Three.js", "WebGL", "GLTF"]),
]
def card(i, w, t):
    key, meta, status, title, desc, tags = w; W, H, P = 820, 720, 28
    img = base64.b64encode((HERE / "work" / f"{key}.webp").read_bytes()).decode()
    b = frame(W, H, t) + f'<rect x="{P}" y="{P}" width="{W-2*P}" height="380" fill="{t["panel"]}"/><svg x="{P}" y="{P}" width="{W-2*P}" height="380"><image width="{W-2*P}" height="380" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{img}"/></svg>'
    b += f'<rect x="{P}.5" y="{P}.5" width="{W-2*P-1}" height="379" fill="none" stroke="{t["line"]}"/>'
    y = 450; b += text(P, y, meta, "m", 20, t["mute"], .8); sw = width(status, "m", 20)
    b += text(W-P, y, status, "m", 20, t["ink"], 0, "end") + f'<circle class="bl" cx="{n(W-P-sw-16)}" cy="{y-7}" r="6" fill="#10b981"/>'
    b += text(P, y+58, title, "s", 44, t["ink"], -.8) + ARROW(W-P-24, y+30, 24, t["red"], 3)
    b += "".join(text(P, y+108+j*39, l, "i", 27, t["mute"]) for j, l in enumerate(wrap(desc, "i", 27, W-2*P)))
    x = P; ty = H-62
    for g in tags:
        gw = width(g, "m", 19)+26; b += f'<rect x="{n(x)}" y="{ty}.5" width="{n(gw)}" height="36" fill="none" stroke="{t["line"]}"/>' + text(x+13, ty+25, g, "m", 19, t["ink"]); x += gw+10
    # one electron runs the frame; cards are offset so it seems to hop between them
    L = 2*(W+H); b += f'<rect class="run" x="1.5" y="1.5" width="{W-3}" height="{H-3}" fill="none" stroke="{t["red"]}" stroke-width="3" pathLength="{L}" stroke-dasharray="190 {L-190}" style="animation-delay:-{i*2.1:.1f}s"/>'
    return svg(W, H+24, b, f"{title}: {desc}", RISE + f"@keyframes rn{{to{{stroke-dashoffset:-{L}}}}}.run{{animation:rn 12.6s linear infinite}}")

STACK = [("Ts","TypeScript","UI"),("Re","React","UI"),("Nx","Next.js","UI"),("Tw","Tailwind CSS","UI"),("No","Node.js","DATA"),("Pg","PostgreSQL","DATA"),("Pr","Prisma","DATA"),("Rd","Redis","DATA"),("Py","Python","DATA"),
         ("Rs","Rust","WEB3"),("Sb","Soroban","WEB3"),("So","Solidity","WEB3"),("Ax","Axelar","WEB3"),("Th","Three.js","3D"),("Xr","WebXR","3D"),("Gl","WebGL","3D"),("Cl","Claude API","AI"),("Ge","Gemini API","AI")]
def stack(t, mobile):
    W, cols, tw, th, gap = (720, 3, 232, 168, 12) if mobile else (1280, 9, 135, 150, 8.1)
    s = 1.45 if mobile else 1; b = ""; rows = len(STACK)//cols
    for i, (sy, nm, fam) in enumerate(STACK):
        c, r = i % cols, i // cols; x, y = c*(tw+gap), r*(th+gap); d = f'style="animation-delay:{i*.5:.1f}s"'
        big = 50*s
        b += f'<rect x="{n(x+.5)}" y="{n(y+.5)}" width="{n(tw-1)}" height="{n(th-1)}" fill="{t["bg"]}" stroke="{t["line"]}"/>'
        b += text(x+12*s, y+23*s, f"{i+1:02d}", "m", 12*s, t["faint"]) + text(x+tw-12*s, y+23*s, fam, "m", 11*s, t["faint"], .5, "end")
        b += text(x+11*s, y+(86 if not mobile else 78)*s, sy, "d", big, t["ink"], -1) + text(x+12*s, y+th-16*s, nm, "m", 12.5*s, t["mute"])
        b += f'<g class="ex" {d}><rect x="{n(x+1)}" y="{n(y+1)}" width="{n(tw-2)}" height="{n(th-2)}" fill="{t["red"]}" fill-opacity=".1" stroke="{t["red"]}" stroke-width="2"/>' + text(x+11*s, y+(86 if not mobile else 78)*s, sy, "d", big, t["red"], -1) + "</g>"
    H = round(rows*th+(rows-1)*gap)
    return svg(W, H, b, "Stack: " + ", ".join(x[1] for x in STACK), f"@keyframes ex{{0%,14%,100%{{opacity:0}}2%{{opacity:1}}}}.ex{{opacity:0;animation:ex {len(STACK)*.5}s ease-out infinite}}")

def calendar():
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}' % USER
    tok = os.environ.get("GITHUB_TOKEN") or subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    rq = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(), {"Authorization": "Bearer " + tok, "User-Agent": "profile-build"})
    return json.load(urllib.request.urlopen(rq, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def activity(cal, t, mobile):
    LV = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]; run = best = 0
    for d in days: run = run+1 if d["contributionCount"] else 0; best = max(best, run)
    act = sum(1 for d in days if d["contributionCount"]); top = max(days, key=lambda d: d["contributionCount"])
    td = dt.date.fromisoformat(top["date"])
    stats = [(str(cal["totalContributions"]), "contributions, last year"), (str(act), "active days"), (str(best), "longest streak, days"), (str(top["contributionCount"]), f"best day, {td:%b} {td.day}")]
    W = 720 if mobile else 1280; M = 32 if mobile else 48; weeks = cal["weeks"][-26:] if mobile else cal["weeks"]
    pitch = (W-2*M)/len(weeks); cell = pitch*.8; b = ""
    for i, (v, l) in enumerate(stats):
        x = M+(i%2)*(W-2*M)/2 if mobile else M+i*(W-2*M)/4; y = 92+(i//2)*124 if mobile else 92
        b += text(x, y, v, "d", 60, t["red"] if i == 0 else t["ink"], -1.5) + text(x, y+(34 if mobile else 30), l, "m", 20 if mobile else 14.5, t["mute"])
    y0 = 330 if mobile else 176; last = None; lastx = -99
    for c, w in enumerate(weeks):
        x = M+c*pitch; m = dt.date.fromisoformat(w["contributionDays"][0]["date"]); hot = ""
        if m.month != last and x-lastx > 44 and x < W-M-30:
            if last is not None or m.day <= 14: b += text(x, y0-14, f"{m:%b}", "m", 18 if mobile else 13, t["faint"]); lastx = x
        last = m.month
        for d in w["contributionDays"]:
            lv = LV.index(d["contributionLevel"]); r = f'<rect x="{n(x)}" y="{n(y0+d["weekday"]*pitch)}" width="{n(cell)}" height="{n(cell)}"'
            b += f'{r} fill="{t["levels"][lv]}"/>'
            if lv: hot += r + "/>"
        if hot: b += f'<g class="ht" fill="{"#fff" if t["bg"]=="#111111" else t["red"]}" style="animation-delay:{c/len(weeks)*7:.2f}s">{hot}</g>'
    gh = 7*pitch; H = round(y0+gh+(34 if mobile else 40))
    b += f'<g class="sc"><rect x="{M-1}" y="{y0-8}" width="2" height="{n(gh+12)}" fill="{t["red"]}"/><circle cx="{M}" cy="{y0-8}" r="5" fill="{t["red"]}"/></g>'
    css = f"@keyframes sc{{to{{transform:translateX({W-2*M}px)}}}}.sc{{animation:sc 7s linear infinite}}@keyframes ht{{0%{{opacity:.95}}22%,100%{{opacity:0}}}}.ht{{opacity:0;animation:ht 7s ease-out infinite}}"
    return svg(W, H, frame(W, H, t)+b, "; ".join(f"{v} {l}" for v, l in stats), css)

def main():
    only = sys.argv[1:] == ["activity"]; cal = calendar()
    for nm, t in THEMES.items():
        for mob, sfx in ((False, ""), (True, "-mobile")):
            save(f"activity{sfx}-{nm}.svg", activity(cal, t, mob))
            if not only: save(f"hero{sfx}-{nm}.svg", hero(t, mob)); save(f"stack{sfx}-{nm}.svg", stack(t, mob))
        if only: continue
        for k, l, p in (("website", "VISIT ATOMNET", True), ("work", "SEE CASE STUDIES", False), ("contact", "START A PROJECT", False)): save(f"btn-{k}-{nm}.svg", button(l, t, p))
        for k, e, h in (("work", "CLIENT PROJECTS & PRODUCTS".replace("&", "+"), "Selected work"), ("stack", "PERIODIC TABLE OF TOOLS", "The stack"), ("source", "MERGED UPSTREAM", "Open source"), ("activity", "REDRAWN EVERY DAY", "Activity")): save(f"h-{k}-{nm}.svg", heading(e, h, t))
        for i, w in enumerate(WORK): save(f"card-{w[0]}-{nm}.svg", card(i, w, t))
main()
