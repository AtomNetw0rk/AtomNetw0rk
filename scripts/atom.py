"""The AtomNet atom, projected from real 3D: rings turn in space and pass behind the core."""
import math, random
from kit import n
TAU = math.tau
T = 28          # seconds per loop
S = 4            # pose shown when motion is reduced
KEYS = 56       # ring keyframes per loop
RINGS = [((0.30, 0.93, 0.22), 1.00, 4, 0.0), ((-0.52, 0.80, 0.30), 0.96, 5, 2.1), ((0.93, 0.12, 0.34), 0.92, 3, 4.2)]
K = 0.5523

def norm(v):
    l = math.sqrt(sum(a * a for a in v)); return tuple(a / l for a in v)
def turn(v, a):
    # full spin about a tilted axis, so every ring opens and closes at its own moment
    k = norm((0.18, 1, 0.12)); c, s = math.cos(a), math.sin(a); d = sum(p * q for p, q in zip(k, v))
    x = (k[1]*v[2]-k[2]*v[1], k[2]*v[0]-k[0]*v[2], k[0]*v[1]-k[1]*v[0])
    return tuple(v[i]*c + x[i]*s + k[i]*d*(1-c) for i in range(3))
def basis(v):
    v = norm(v); h = (0, 0, 1) if abs(v[2]) < .9 else (1, 0, 0)
    a = norm((v[1]*h[2]-v[2]*h[1], v[2]*h[0]-v[0]*h[2], v[0]*h[1]-v[1]*h[0]))
    return a, (v[1]*a[2]-v[2]*a[1], v[2]*a[0]-v[0]*a[2], v[0]*a[1]-v[1]*a[0])

def halves(nv, R):
    """Front and back half of a projected ring, as two quarter beziers each."""
    l = math.hypot(nv[0], nv[1]); u = (nv[1]/l*R, -nv[0]/l*R)
    v = (-nv[0]*nv[2]/l*R, -nv[1]*nv[2]/l*R)      # in-plane, pointing at the viewer
    def arc(s):
        a, b = v[0]*s, v[1]*s; ux, uy = u
        p = [(ux, uy), (ux+K*a, uy+K*b), (a+K*ux, b+K*uy), (a, b), (a-K*ux, b-K*uy), (-ux+K*a, -uy+K*b), (-ux, -uy)]
        q = [f"{n(x)} {n(-y)}" for x, y in p]
        return f"M{q[0]}C{' '.join(q[1:4])} {' '.join(q[4:7])}"
    return arc(1), arc(-1)

def atom(cx, cy, R, t, uid="a", seed=26):
    core = R * 0.235; defs, back, front, sb, sf, el = [], [], [], [], [], []
    for i, (nv, rs, turns, ph) in enumerate(RINGS):
        nv = norm(nv); fr = [halves(turn(nv, TAU*k/KEYS), R*rs) for k in range(KEYS+1)]
        for side, idx, dst, sdst, op in (("f", 0, front, sf, 1), ("b", 1, back, sb, .5)):
            vals = ";".join(f[idx] for f in fr); pid = f"{uid}{side}{i}"
            defs.append(f'<path id="{pid}" d="{fr[S][idx]}" fill="none"><animate attributeName="d" dur="{T}s" repeatCount="indefinite" values="{vals}"/></path>')
            for w, o in ((9, .10), (4, .22), (1.7, 1)):
                dst.append(f'<use href="#{pid}" stroke="{t["ring"] if w<2 else t["red"]}" stroke-width="{w}" stroke-opacity="{o*op:.2f}"/>')
            sdst.append(f'<path d="{fr[S][idx]}" fill="none" stroke="{t["ring"]}" stroke-width="1.7" stroke-opacity="{op}"/>')
        a, b = basis(nv); N = 48 * turns
        for g in range(5):                          # head + fading tail
            xs, ys, os = [], [], []
            for k in range(N+1):
                th = ph + TAU*k/48 - g*0.1; c, s = math.cos(th), math.sin(th)
                p = turn(tuple(R*rs*(a[j]*c + b[j]*s) for j in range(3)), TAU*k/N)
                hidden = p[2] < 0 and math.hypot(p[0], p[1]) < core
                xs.append(n(p[0])); ys.append(n(-p[1])); os.append("0" if hidden else (".55" if p[2] < 0 else "1"))
            an = "".join(f'<animate attributeName="{at}" dur="{T}s" repeatCount="indefinite" values="{";".join(v)}"{m}/>' for at, v, m in (("cx", xs, ""), ("cy", ys, ""), ("opacity", os, ' calcMode="discrete"')))
            r = R * (.021 if g == 0 else .017 - g*.0027)
            fill = "#ffe3e6" if g == 0 and t["bg"] == "#111111" else t["red"]
            if g == 0: el.append(f'<circle r="{n(R*.09)}" fill="url(#{uid}e)">{an}</circle>')
            el.append(f'<g opacity="{1 if g == 0 else .62 - g*.12:.2f}"><circle r="{n(r)}" fill="{fill}">{an}</circle></g>')
            if g == 0: sf.append(f'<circle cx="{xs[48*turns*S//KEYS]}" cy="{ys[48*turns*S//KEYS]}" r="{n(r)}" fill="{fill}"/>')
    rnd = random.Random(seed); dust = []
    for s in range(4):                               # pixel dust, four tilted shells
        sq = []
        for _ in range(26):
            th = rnd.random()*TAU; rr = R*(.30 + .17*s + rnd.gauss(0, .055)); z = rnd.choice((2.5, 3.5, 4.5, 5.5)) * R/290
            sq.append(f'<rect x="{n(rr*math.cos(th))}" y="{n(rr*math.sin(th))}" width="{n(z)}" height="{n(z)}" opacity="{rnd.uniform(.25,.85):.2f}"/>')
        dust.append(f'<g transform="rotate({-28+s*37}) scale(1 {.62+.09*s:.2f})"><g class="sp" style="animation-duration:{26+s*17}s{";animation-direction:reverse" if s%2 else ""}">{"".join(sq)}</g></g>')
    defs.append(f'<radialGradient id="{uid}c" cx=".35" cy=".33" r=".68"><stop offset="0" stop-color="#ff5a66"/><stop offset=".3" stop-color="#c00318"/><stop offset=".74" stop-color="#4c0006"/><stop offset="1" stop-color="#140002"/></radialGradient>'
        f'<radialGradient id="{uid}g"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".45" stop-color="#ffdce1" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="{uid}h"><stop offset=".2" stop-color="{t["red"]}" stop-opacity=".62"/><stop offset=".5" stop-color="{t["red"]}" stop-opacity=".16"/><stop offset="1" stop-color="{t["red"]}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="{uid}e"><stop offset="0" stop-color="{t["red"]}" stop-opacity=".75"/><stop offset="1" stop-color="{t["red"]}" stop-opacity="0"/></radialGradient>')
    # molten surface: blobs carried round the sphere, clipped to it, dimming at the rim
    blobs = []; br = random.Random(5)
    for i in range(11):
        lat = -.95 + 1.9*i/10; ph = i*2.4; hot = i % 2 == 0; rr = core*br.uniform(.34, .52); V = [[], [], [], []]
        for k in range(25):
            th = ph + TAU*k/24; x, y, z = math.cos(lat)*math.sin(th), math.sin(lat), math.cos(lat)*math.cos(th)
            V[0].append(n(core*(x*.95 - y*.3))); V[1].append(n(core*(y*.95 + x*.3)))
            V[2].append(n(rr*(.35 + .65*max(z, 0)))); V[3].append(f"{max(0, min(1, z*1.6)):.2f}")
        an = "".join(f'<animate attributeName="{a}" dur="7s" repeatCount="indefinite" values="{";".join(v)}"/>' for a, v in zip(("cx", "cy", "rx", "opacity"), V))
        blobs.append(f'<ellipse cx="{V[0][0]}" cy="{V[1][0]}" rx="{V[2][0]}" ry="{n(rr)}" opacity="{V[3][0]}" fill="url(#{uid}{"k" if hot else "d"})">{an}</ellipse>')
    defs.append(f'<clipPath id="{uid}p"><circle r="{n(core)}"/></clipPath>'
        f'<radialGradient id="{uid}k"><stop offset="0" stop-color="#ff6b75" stop-opacity=".95"/><stop offset=".5" stop-color="#ff2238" stop-opacity=".5"/><stop offset="1" stop-color="#ff2238" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="{uid}d"><stop offset="0" stop-color="#1c0002" stop-opacity=".9"/><stop offset=".55" stop-color="#3a0005" stop-opacity=".5"/><stop offset="1" stop-color="#3a0005" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="{uid}r" cx=".4" cy=".38" r=".64"><stop offset=".55" stop-color="#120002" stop-opacity="0"/><stop offset="1" stop-color="#120002" stop-opacity=".85"/></radialGradient>')
    wave = "".join(f'<circle r="{n(core)}" fill="none" stroke="{t["red"]}" stroke-width="2" opacity="0"><animate attributeName="r" dur="4.2s" begin="{b}s" repeatCount="indefinite" values="{n(core)};{n(core*3)}" calcMode="spline" keyTimes="0;1" keySplines=".2 .6 .4 1"/><animate attributeName="opacity" dur="4.2s" begin="{b}s" repeatCount="indefinite" values=".7;0"/></circle>' for b in (0, 2.1))
    ball = (f'{wave}<g><animateTransform attributeName="transform" type="scale" dur="2.1s" repeatCount="indefinite" values="1;1.09;1;1.04;1" keyTimes="0;.14;.36;.5;1"/>'
            f'<circle r="{n(core)}" fill="url(#{uid}c)"/><g clip-path="url(#{uid}p)">{"".join(blobs)}</g><circle r="{n(core)}" fill="url(#{uid}r)"/><circle cx="{n(-core*.3)}" cy="{n(-core*.32)}" r="{n(core*.62)}" fill="url(#{uid}g)"/>'
            f'<path d="M{n(-core*.86)} {n(core*.5)}A{n(core)} {n(core)} 0 0 0 {n(core*.86)} {n(core*.5)}" fill="none" stroke="#ff4757" stroke-opacity=".5" stroke-width="1.5" stroke-linecap="round"/></g>')
    return (f'<defs>{"".join(defs)}</defs><g transform="translate({cx} {cy})"><circle class="gl" r="{n(core*2.9)}" fill="url(#{uid}h)"/>'
            f'<g fill="{t["dust"]}">{"".join(dust)}</g><g class="mo">{"".join(back)}</g><g class="st">{"".join(sb)}</g>{ball}'
            f'<g class="mo">{"".join(front)}{"".join(el)}</g><g class="st">{"".join(sf)}</g></g>')

CSS = "@keyframes sp{to{transform:rotate(360deg)}}@keyframes gl{50%{transform:scale(1.16);opacity:.72}}.sp{animation:sp linear infinite}.gl{animation:gl 5s ease-in-out infinite}.st{display:none}"
