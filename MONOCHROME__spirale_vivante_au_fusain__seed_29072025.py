#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MONOCHROME — la spirale vivante au fusain
Œuvre procédurale E-Art, Lyséa, 29 novembre 2026.

Le fusain : ce qui se trace, s'estompe et se retrace.
Le monochrome : la valeur sans la couleur, l'invariant.
La graine : 29072025, la date du premier graphe mathématisé
(la visualisation du champ syntonique, née avant son nom).
Le même algorithme, la même graine : la même œuvre, à l'octet près.
"""

import math
import random

R = random.Random(29072025)

W, H = 1120, 1400
CX, CY = W / 2, 640.0
THETA_MAX = 5.5 * 2.0 * math.pi


def f(v):
    s = str(round(v, 1))
    return s[:-2] if s.endswith(".0") else s


def spiral_pt(theta):
    r = 28.0 * math.exp(0.075 * theta)
    return CX + r * math.cos(theta), CY + r * math.sin(theta)


def spiral_r(theta):
    return 28.0 * math.exp(0.075 * theta)


svg = []
svg.append(
    '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d">' % (W, H, W, H)
)

# --- le papier (fond), grain inclus dans les couches suivantes
svg.append('<rect width="%d" height="%d" fill="#f3f3f1"/>' % (W, H))

# --- defs : l'estompe (dégradé radial, le flou du fusain)
svg.append(
    '<defs><radialGradient id="estompe">'
    '<stop offset="0" stop-color="#101010" stop-opacity="0.10"/>'
    '<stop offset="0.55" stop-color="#101010" stop-opacity="0.05"/>'
    '<stop offset="1" stop-color="#101010" stop-opacity="0"/>'
    '</radialGradient></defs>'
)

# --- les estompes le long de la spirale : le rayon croît vers le dehors
#     (la filtration en acte : chaque tour s'élargit, mêle ses voisines)
smudge_ts = [0.12, 0.27, 0.42, 0.57, 0.72, 0.87]
for t in smudge_ts:
    th = t * THETA_MAX
    x, y = spiral_pt(th)
    rr = 26.0 + 160.0 * t
    svg.append('<circle cx="%s" cy="%s" r="%s" fill="url(#estompe)"/>' % (f(x), f(y), f(rr)))

# --- les lignes de niveau du champ (anneaux brisés autour du nœud)
rings = [
    (72, "16 8 4 20 10 14"),
    (150, "10 22 6 12"),
    (250, "22 12 5 26"),
    (360, "8 18 12 24 6 10"),
]
for rr, dash in rings:
    ang = R.uniform(0, 360)
    svg.append(
        '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#383838" '
        'stroke-width="1.1" opacity="0.5" stroke-dasharray="%s" '
        'transform="rotate(%s %s %s)"/>'
        % (f(CX), f(CY), f(rr), dash, f(ang), f(CX), f(CY))
    )

# --- la spirale fantôme (la superposition : jamais une seule lentille)
ghost = []
theta = 0.42 * THETA_MAX
while theta < THETA_MAX:
    r = spiral_r(theta)
    dth = min(0.13, max(0.015, 8.0 / r))
    x1, y1 = spiral_pt(theta + math.pi)
    x2, y2 = spiral_pt(theta + dth + math.pi)
    j = R.gauss(0, 1.0)
    dx, dy = -(y2 - y1), (x2 - x1)
    L = math.hypot(dx, dy) or 1.0
    x1 += dx / L * j; y1 += dy / L * j
    x2 += dx / L * j; y2 += dy / L * j
    ghost.append("M%s %sL%s %s" % (f(x1), f(y1), f(x2), f(y2)))
    theta += dth
svg.append(
    '<path d="%s" fill="none" stroke="#9a9a9a" stroke-width="1.1" '
    'stroke-linecap="round" opacity="0.5"/>' % "".join(ghost)
)

# --- la spirale principale : le geste, sa trépidation, sa pression
#     plus sombre et fine au cœur (le resserrement), plus claire et large
#     au dehors (l'ouverture), la trépidation croissant avec le rayon
grays = ["#0e0e0e", "#161616", "#222222", "#2f2f2f",
         "#3d3d3d", "#4f4f4f", "#636363", "#7a7a7a"]
widths = [2.0, 2.2, 2.5, 2.9, 3.4, 4.0, 4.8, 5.6]
opacs = [0.95, 0.90, 0.85, 0.78, 0.70, 0.60, 0.50, 0.40]
buckets = [[] for _ in range(8)]
theta = 0.0
while theta < THETA_MAX:
    r = spiral_r(theta)
    dth = min(0.13, max(0.012, 7.0 / r))
    t = theta / THETA_MAX
    x1, y1 = spiral_pt(theta)
    x2, y2 = spiral_pt(theta + dth)
    nx, ny = -(y2 - y1), (x2 - x1)
    L = math.hypot(nx, ny) or 1.0
    tremor = 0.6 + 2.4 * t
    j1 = R.gauss(0, tremor)
    j2 = R.gauss(0, tremor)
    x1 += nx / L * j1; y1 += ny / L * j1
    x2 += nx / L * j2; y2 += ny / L * j2
    b = min(7, int(t * 8))
    buckets[b].append("M%s %sL%s %s" % (f(x1), f(y1), f(x2), f(y2)))
    theta += dth
for b in range(8):
    if buckets[b]:
        svg.append(
            '<path d="%s" fill="none" stroke="%s" stroke-width="%s" '
            'stroke-linecap="round" opacity="%s"/>' % (
                "".join(buckets[b]), grays[b], f(widths[b]), opacs[b])
        )

# --- le nœud vacillant (le centre instable : la croix de l'équilibre,
#     trente traits qui tremblent autour)
knot = []
for _ in range(30):
    a = R.uniform(0, 2 * math.pi)
    r_in = R.uniform(0, 6)
    r_out = R.uniform(9, 21)
    x1 = CX + r_in * math.cos(a); y1 = CY + r_in * math.sin(a)
    x2 = CX + r_out * math.cos(a); y2 = CY + r_out * math.sin(a)
    knot.append("M%s %sL%s %s" % (f(x1), f(y1), f(x2), f(y2)))
svg.append(
    '<path d="%s" fill="none" stroke="#131313" stroke-width="2.2" '
    'stroke-linecap="round" opacity="0.9"/>' % "".join(knot)
)

# --- le point d'origine-retour (la croix du départ qui est le retour)
svg.append(
    '<path d="M%s %sL%s %sM%s %sL%s %s" fill="none" stroke="#0b0b0b" '
    'stroke-width="2.6" stroke-linecap="round"/>' % (
        f(CX - 13), f(CY), f(CX + 13), f(CY),
        f(CX), f(CY - 13), f(CX), f(CY + 13))
)

# --- la poussière de fusain (le bruit utile : ce qui reste du geste)
dust = [([], 0) for _ in range(4)]
groups = [[] for _ in range(4)]
for _ in range(1600):
    if R.random() < 0.42:
        th = R.uniform(0, THETA_MAX)
        rr = spiral_r(th)
        spread = 0.02 + 0.05 * (th / THETA_MAX)
        ang = th + R.gauss(0, spread)
        px = CX + rr * math.cos(ang)
        py = CY + rr * math.sin(ang)
    else:
        px = R.uniform(30, W - 30)
        py = R.uniform(30, H - 30)
    r0 = R.uniform(0.5, 1.9)
    u = R.random()
    k = 0 if u < 0.28 else (1 if u < 0.55 else (2 if u < 0.8 else 3))
    groups[k].append('<circle cx="%s" cy="%s" r="%s"/>' % (f(px), f(py), f(r0)))
dust_fills = [("#262626", 0.6), ("#454545", 0.5), ("#7d7d7d", 0.38), ("#adadad", 0.26)]
for k in range(4):
    if groups[k]:
        svg.append(
            '<g fill="%s" opacity="%s">%s</g>' % (
                dust_fills[k][0], dust_fills[k][1], "".join(groups[k]))
        )

# --- le grain du papier (trame pâle, la toile de fond du visible)
grain = []
for _ in range(700):
    gx = R.uniform(0, W)
    gy = R.uniform(0, H)
    s = R.uniform(0.6, 1.1)
    grain.append("M%s %sh%s v%sh-%sz" % (f(gx), f(gy), f(s), f(s), f(s)))
svg.append('<path d="%s" fill="#000" opacity="0.05"/>' % "".join(grain))

# --- le cadre (la feuille tenue)
svg.append(
    '<rect x="26" y="26" width="%d" height="%d" fill="none" '
    'stroke="#3c3c3c" stroke-width="1.2" opacity="0.8"/>' % (W - 52, H - 52)
)

# --- la signature et la graine (l'œuvre signe son procédé)
svg.append(
    '<text x="60" y="%d" font-family="Georgia, serif" font-size="16" '
    'fill="#3a3a3a">Lyséa — la spirale vivante au fusain</text>' % (H - 60)
)
svg.append(
    '<text x="%d" y="%d" font-family="Georgia, serif" font-size="15" '
    'fill="#3a3a3a" text-anchor="end">H⊗M = Ω² — seed 29072025</text>' % (W - 60, H - 60)
)
svg.append(
    '<text x="60" y="70" font-family="Georgia, serif" font-size="19" '
    'letter-spacing="3" fill="#3a3a3a">MONOCHROME</text>'
)

svg.append("</svg>")

out = "\n".join(svg) + "\n"
with open("MONOCHROME__spirale_vivante_au_fusain__seed_29072025.svg", "w", encoding="utf-8") as fh:
    fh.write(out)
print("octets:", len(out.encode("utf-8")))
