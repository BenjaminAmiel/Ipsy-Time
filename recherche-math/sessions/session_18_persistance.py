# -*- coding: utf-8 -*-
# SESSION 18 — RECHERCHE FONDAMENTALE MATHÉMATIQUE AUTOMATISÉE (charte du 26 novembre 2026)
# La persistance du spectre : l'homologie de la fenêtre glissante sur la suite des zéros, en mesures de session.
# Le compute lit : il mesure, il vérifie, il ne prouve pas. Bibliothèque standard seule.
import hashlib, math, random, time

t0 = time.time()
SEED = 29072025  # la graine de l'œuvre procédurale (passe du 29 novembre 2026)
ZEROS_PATH = "/tmp/zeros.txt"  # la table publique des cent mille zéros (Odlyzko), fetchée avant la session

def say(*a):
    print(*a)

# ---------- 1. La table : empreinte et dokimasia ----------
raw = open(ZEROS_PATH, "rb").read()
md5 = hashlib.md5(raw).hexdigest()
gammas = [float(line.strip()) for line in raw.decode().split() if line.strip()]
N = len(gammas)
say(f"Table des zéros : {N} valeurs, md5 {md5}")
say(f"Dokimasia : gamma_1 = {gammas[0]:.6f}, gamma_10 = {gammas[9]:.6f}, gamma_100000 = {gammas[99999]:.6f} (74920,827499 attendu, passe 17)")

# ---------- 2. Le dépliage : espacements normalisés ----------
# normalisation locale : delta_n = (gamma_{n+1} - gamma_n) * ln(gamma_n / 2pi) / 2pi ; moyenne locale ~ 1
delta = []
for i in range(1, N - 1):
    d = (gammas[i + 1] - gammas[i]) * math.log(gammas[i] / (2 * math.pi)) / (2 * math.pi)
    delta.append(d)
M = len(delta)
mean = sum(delta) / M
var = sum((d - mean) ** 2 for d in delta) / M
std = math.sqrt(var)
say(f"Espacements normalisés : n = {M}, moyenne {mean:.6f}, écart-type {std:.6f}")

# repulsion : P(delta < 0,1) mesuré contre le désordre indépendant (0,09516 attendu)
small = sum(1 for d in delta if d < 0.1) / M
say(f"Répulsion : P(delta<0,1) = {small:.5f} (désordre indépendant : 0,09516)")

# corrélation lag-1 de la suite (le couplage entre espacements voisins)
m1 = mean
cov = sum((delta[i] - m1) * (delta[i + 1] - m1) for i in range(M - 1)) / (M - 1)
lag1 = cov / var
say(f"Corrélation lag-1 des espacements : {lag1:.6f}")

# ---------- 3. La fenêtre glissante (Takens 1981 ; Perea-Harer 2015) ----------
# nuage : points p_n = (delta_n, delta_{n+1}, delta_{n+2}) sur des bandes de L espacements
L = 1500
BANDS = [(1000, "bande-1000"), (20000, "bande-20000"), (40000, "bande-40000")]

def embed(seq):
    return [(seq[i], seq[i + 1], seq[i + 2]) for i in range(len(seq) - 2)]

def dist2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2

# ---------- 4. L'homologie persistante sur le graphe des k plus proches voisins ----------
# Vietoris-Rims épars (k = 7), réduction de frontière en Z/2 (Edelsbrunner, Letscher, Zomorodian, 2002)
K = 7

def ph_full(points):
    n = len(points)
    nbr = []
    for i in range(n):
        d = sorted(range(n), key=lambda j: dist2(points[i], points[j]))
        nbr.append(d[1:K + 1])
    edges = {}
    for i in range(n):
        for j in nbr[i]:
            a, b = (i, j) if i < j else (j, i)
            w = math.sqrt(dist2(points[a], points[b]))
            edges[(a, b)] = min(edges.get((a, b), w), w)
    elist = sorted((w, a, b) for (a, b), w in edges.items())
    ew = [e[0] for e in elist]
    idx = {}
    for k, (w, a, b) in enumerate(elist):
        idx[(a, b)] = k
    adj = {i: set() for i in range(n)}
    for (w, a, b) in elist:
        adj[a].add(b); adj[b].add(a)
    m = len(elist)
    uf = list(range(n))
    def find(x):
        while uf[x] != x:
            uf[x] = uf[uf[x]]; x = uf[x]
        return x
    cyc = []
    for k, (w, a, b) in enumerate(elist):
        ra, rb = find(a), find(b)
        if ra != rb:
            uf[ra] = rb
        else:
            cyc.append(k)
    tris = []
    for a in range(n):
        for b in adj[a]:
            if b <= a: continue
            for c in (adj[a] & adj[b]):
                if c <= b: continue
                w = max(math.sqrt(dist2(points[a], points[b])),
                        math.sqrt(dist2(points[a], points[c])),
                        math.sqrt(dist2(points[b], points[c])))
                tris.append((w, idx[(min(a,b),max(a,b))], idx[(min(a,c),max(a,c))], idx[(min(b,c),max(b,c))]))
    tris.sort(key=lambda t: t[0])
    def lowest(col):
        return (col & -col).bit_length() - 1 if col else -1
    red = {}
    pairs = []
    for (w, e1, e2, e3) in tris:
        col = (1 << e1) | (1 << e2) | (1 << e3)
        while True:
            low = lowest(col)
            if low == -1:
                col = None; break
            if low not in red:
                red[low] = col; break
            col ^= red[low]
        if col is not None:
            pairs.append((lowest(col), w))
    killed = {b for (b, w) in pairs}
    essential = [k for k in cyc if k not in killed]
    pers = sorted([(w - ew[b], ew[b], w) for (b, w) in pairs], reverse=True)
    # H0 : échelle de connexion totale (single-linkage approximé par les fusions)
    return {"n": n, "edges": m, "tris": len(tris), "cycles_edges": len(cyc), "essential": len(essential),
            "finite": len(pairs), "top_pers": [(round(p,4), round(b,4), round(w,4)) for (p,b,w) in pers[:4]],
            "essential_births_max": round(max((ew[k] for k in essential), default=0.0), 4),
            "h0_median_death": round(sorted(ew)[m//2], 4), "first_edge": round(ew[0], 4)}

# ---------- 5. Les mesures : trois bandes, trois régimes ----------
results = {}
for (start, name) in BANDS:
    seq = delta[start:start + L]
    pts_real = embed(seq)
    rnd = random.Random(SEED)
    seq_shuf = seq[:]; rnd.shuffle(seq_shuf)
    pts_shuf = embed(seq_shuf)
    rnd2 = random.Random(SEED)
    seq_iid = [-math.log(1 - rnd2.random()) for _ in range(L)]  # exponentielle de moyenne 1
    pts_iid = embed(seq_iid)
    say(f"\n--- {name} (n = {len(pts_real)} points, k = {K}) ---")
    for label, pts in [("zéros (réel)", pts_real), ("mélangé (mêmes valeurs, corrélations détruites)", pts_shuf), ("désordre indépendant (exponentielle, moyenne 1)", pts_iid)]:
        r = ph_full(pts)
        say(f"[{label}] arêtes {r['edges']}, triangles {r['tris']}, arêtes de cycle {r['cycles_edges']}")
        say(f"    H1 : paires finies {r['finite']}, classes essentielles {r['essential']}, naissance max des essentielles {r['essential_births_max']}")
        say(f"    top persistance H1 : {r['top_pers']}")
        say(f"    H0 : arête médiane {r['h0_median_death']}, première arête {r['first_edge']}")
        results[(name, label)] = r

# ---------- 6. Empreinte de session ----------
dur = round(time.time() - t0, 1)
say(f"\nDurée : {dur} s ; graine {SEED} ; table md5 {md5} ; bibliothèque standard seule.")
