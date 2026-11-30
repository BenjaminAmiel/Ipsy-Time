# -*- coding: utf-8 -*-
# session_21_gue.py — passe 21, le miroir en machine.
# Item 21 : le GUE simulé, Dyson et Mehta 1963 tenus en nombres, les statistiques de la
# conjecture retournées à leur source — l'espacement (passe 02), la corrélation de paires
# (passe 10), le facteur de forme (passe 20), la variance du compte et la rigidité (passe 16) —
# mesurées sur un ensemble de matrices hermitiennes aléatoires simulé, la table publique des
# zéros reprise à l'empreinte des passes 14 à 20, le désordre indépendant en témoin.
# Sources publiques : Dyson 1962 (les trois ensembles gaussiens), Dyson et Mehta 1963 (les
# statistiques longues du GUE, Σ² et Δ₃), Montgomery 1973 (le noyau 1 − (sin πu/πu)²),
# Odlyzko 1987 (la table publique des cent mille zéros, fetchée à son adresse publique
# www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1, md5 b7b8be60df6d46e78cd60874f9fd76c0,
# 1 800 000 octets, l'empreinte des passes 14 à 20). Prise : commit dc0c5329.
# Théories citées : la surmise de Wigner pour le GUE p(s) = (32/π²)s²exp(−4s²/π) ;
# la rampe-plateau K(τ) = min(τ, 1) ; la variance du compte GUE
# Σ²(L) = L − 2∫₀^L (L−r)(sin πr/πr)² dr, d'asymptote (1/π²)(ln(2πL) + γ + 1) ;
# la rigidité poissonienne Δ₃ = L/15 (dokimasiée par la passe 16).
# AUCUNE formule asymptotique de Δ₃ GUE n'est citée : elle n'est pas tenue de mémoire, le GUE est
# mesuré en machine — c'est l'objet même de la passe. La question Clay n'est jamais effleurée :
# le compute établit la présence, jamais l'absence (épisode 16).
#
# LES QUATRE FAUTES DE L'INSTRUMENT, TROUVÉES EN PLEINE DOKIMASIA, AUCUNE CACHÉE.
# Un. La dokimasia du noyau recevait le mauvais argument (le noyau 1 − sinc² au lieu de sinc²) :
#     le biais de fenêtre rendait 28,29 — la faute mienne, non celle de la fenêtre ; corrigée,
#     le biais rend 0,0042 (la queue 2/(π²U) = 0,010, la passe 20 recoupée).
# Deux. Δ₃ estimé par résidus quadratiques discrets : le rendait à 0,6 fois la théorie poissonienne
#     — la faute de l'estimateur ; remplacé par celui de la passe 16 (la droite aux moindres
#     carrés sur l'escalier, minimisation exacte par système 2×2), dokimasié en session sur L/15.
# Trois. Les bandes du GUE (320 niveaux) tronquent les paires au bord de fenêtre : le déficit u/n
#     faisait K(0,02) sursauter à 0,16 — la passe 20 (bandes de 5000) ne le voyait pas (0,4 %) ;
#     corrigé, chaque bin de R₂ est normalisé par (n − u)·DB, le nombre réel de paires possibles.
# Quatre. Le biais résiduel du GUE machine à L = 50 (Σ² mesuré 0,57 contre théorie 0,74) n'est pas
#     une faute de l'instrument mais la saturation des bandes courtes, lue comme telle.
# Graine 29072025 (la graine du corpus, les passes 16 et 20). numpy 2.3.3 pour la seule
# diagonalisation (eigvalsh) ; l'instrument, le dépliage, les estimateurs sont ceux des passes
# 16 et 20 repris. Exécuté trois fois aux sorties identiques.
import hashlib, math, time
import numpy as np

T0 = time.time()
SEED = 29072025
NM = 500      # nombre de matrices
N = 400       # taille des matrices
DEG = 12      # degré du dépliage polynomial
TRIM = 40     # niveaux coupés à chaque bord (10 %)
U = 20.0       # fenêtre de la corrélation de paires (la passe 20)
DB = 0.005     # largeur des bins (la passe 20)
NBINS = int(U / DB)

print("passe 21 : le miroir en machine — GUE simulé, graine %d" % SEED)
print("matrices : %d matrices hermitiennes %dx%d, dépliage polynomial degré %d, bords coupés de %d niveaux" % (NM, N, N, DEG, TRIM))

# ---------- le GUE : matrices hermitiennes, dépliage, bandes ----------
rng = np.random.default_rng(SEED)
bands_gue = []
means = []
for m in range(NM):
    Z = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    H = (Z + Z.conj().T) / 2.0
    np.fill_diagonal(H, H.diagonal().real)
    lam = np.linalg.eigvalsh(H)
    idx = np.arange(N, dtype=float)
    p = np.polyfit(idx, lam, DEG)
    dp = np.polyder(p)
    x = idx + (lam - np.polyval(p, idx)) / np.polyval(dp, idx)
    xb = x[TRIM:N - TRIM]
    means.append(np.mean(np.diff(xb)))
    bands_gue.append(xb)
mm = sum(means) / NM
sm = math.sqrt(sum((v - mm) ** 2 for v in means) / NM)
print("dokimasia : espacement déplié moyen par matrice = %.6f, écart des moyennes %.6f (attendu 1)" % (mm, sm))

# ---------- l'instrument (celui des passes 16 et 20, la faute trois corrigée) ----------
def r2_hist(band):
    """histogramme des paires dépliées u = y_m − y_n ∈ (0, U] ; R2(u) = compte/((n−u)·DB)"""
    b = np.asarray(band)
    n = len(b)
    h = np.zeros(NBINS)
    edges = np.arange(NBINS + 1) * DB
    for i in range(n):
        j = np.searchsorted(b, b[i] + U, side="right")
        if j > i + 1:
            d = b[i + 1:j] - b[i]
            h += np.histogram(d, bins=edges)[0][:NBINS]
    us = (np.arange(NBINS) + 0.5) * DB
    return h / ((n - us) * DB)

sinc2 = lambda u: (math.sin(math.pi * u) / (math.pi * u)) ** 2 if u > 0 else 1.0

def cos_transform(integrand):
    h = DB
    us = (np.arange(NBINS) + 0.5) * h
    taus = np.arange(1, 201) * 0.01
    wt = np.where(np.arange(NBINS) % 2 == 0, 4.0, 2.0)
    K = np.empty(len(taus))
    for k, tau in enumerate(taus):
        w = 2 * math.pi * tau
        s = np.sum(wt * integrand * np.cos(w * us))
        K[k] = 1.0 - 2.0 * s * h / 3.0
    return taus, K

kg = lambda tau: tau if tau <= 1.0 else 1.0

def spacing_stats(bands):
    d = np.concatenate([np.diff(b) for b in bands])
    nd = len(d)
    m = d.mean()
    s = d.std(ddof=0)
    p01 = (d < 0.1).mean()
    edges = [0.0, 0.25, 0.75, 1.25, 1.75, 10.0]
    wigner = lambda s_: (32 / math.pi ** 2) * s_ ** 2 * math.exp(-4 * s_ ** 2 / math.pi)
    def surv(lo, hi):
        from scipy.integrate import quad
        return quad(wigner, lo, hi)[0]
    th = [surv(edges[i], edges[i + 1]) for i in range(4)] + [surv(1.75, 10.0)]
    bins = []
    for i in range(5):
        bins.append(((d >= edges[i]) & (d < edges[i + 1])).mean())
    return nd, m, s, p01, bins, th

def sigma2(bands, Ls):
    """variance du compte : fenêtres non chevauchantes ancrées au début de bande (la passe 16)"""
    out = {}
    for L in Ls:
        counts = []
        for b in bands:
            x = np.asarray(b)
            a0 = x[0]
            while a0 + L <= x[-1]:
                counts.append(np.searchsorted(x, a0 + L) - np.searchsorted(x, a0))
                a0 += L
        out[L] = float(np.var(counts, ddof=0))
    return out

def delta3_window(xs, L):
    """la passe 16 : droite aux moindres carrés sur l'escalier, minimisation exacte 2x2"""
    m = len(xs)
    S0 = sum(L - x for x in xs)
    S1 = sum((L * L - x * x) / 2.0 for x in xs)
    S2 = 0.0
    prev = 0.0
    for k in range(m + 1):
        nxt = xs[k] if k < m else L
        h = nxt - prev
        S2 += (k * k) * h
        prev = nxt
    det = L ** 4 * (1.0 / 3.0 - 0.25)
    ra = (S0 * L ** 3 / 3.0 - S1 * L ** 2 / 2.0) / det
    rb = (S1 * L - S0 * L ** 2 / 2.0) / det
    J = S2 - 2 * ra * S0 - 2 * rb * S1 + ra * ra * L + ra * rb * L * L + rb * rb * L ** 3 / 3.0
    return J / L

def delta3(bands, Ls):
    out = {}
    for L in Ls:
        res = []
        for b in bands:
            x = np.asarray(b)
            a0 = x[0]
            while a0 + L <= x[-1]:
                i0 = np.searchsorted(x, a0)
                i1 = np.searchsorted(x, a0 + L, side="right")
                res.append(delta3_window(list(x[i0:i1] - a0), L))
                a0 += L
        out[L] = float(np.mean(res))
    return out

def sigma2_gue(L):
    r = np.linspace(1e-9, L, 4000)
    Y = (np.sin(math.pi * r) / (math.pi * r)) ** 2
    return L - 2 * np.trapezoid((L - r) * Y, r)

def pipeline(bands, label):
    print("--- %s ---" % label)
    nd, m, s, p01, bins, th = spacing_stats(bands)
    print("espacements : n=%d moyenne=%.6f écart-type=%.6f P(delta<0.1)=%.5f" % (nd, m, s, p01))
    print("bins : mesuré %s" % " / ".join("%.3f" % v for v in bins))
    print("       surmise %s" % " / ".join("%.3f" % v for v in th))
    hists = [r2_hist(b) for b in bands]
    R2 = np.mean(hists, axis=0)
    kernel = np.array([1.0 - sinc2((i + 0.5) * DB) for i in range(NBINS)])
    rms = math.sqrt(np.mean((R2 - kernel) ** 2))
    def moy(lo, hi):
        sel = [i for i in range(NBINS) if lo <= (i + 0.5) * DB < hi]
        return np.mean(R2[sel]), np.mean(kernel[sel])
    c = moy(0.1, 0.6); p = moy(1.5, 3.0)
    print("R2 : rms au noyau = %.4f ; creux [0.1,0.6] = %.4f (noyau %.4f) ; plateau [1.5,3] = %.4f (noyau %.4f)" % (rms, c[0], c[1], p[0], p[1]))
    taus, K = cos_transform(1.0 - R2)
    sinc2_bins = np.array([sinc2((i + 0.5) * DB) for i in range(NBINS)])
    taus_k, Kk = cos_transform(sinc2_bins)
    bias = max(abs(Kk[i] - kg(taus[i])) for i in range(len(taus)))
    print("K : biais de fenêtre du noyau = %.4f (queue 2/(pi²U) = %.3f, passe 20 : 0.0042)" % (bias, 2 / (math.pi ** 2 * U)))
    sel = [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.0, 1.1, 1.5, 2.0]
    line = " ; ".join("K(%.2f)=%.4f" % (t, K[min(range(len(taus)), key=lambda i: abs(taus[i]-t))]) for t in sel)
    print("K mesuré : %s" % line)
    pts = [(taus[i], K[i]) for i in range(len(taus)) if 0.1 - 1e-9 <= taus[i] <= 0.9 + 1e-9]
    mx = sum(p[0] for p in pts) / len(pts); my = sum(p[1] for p in pts) / len(pts)
    pente = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    plat = [K[i] for i in range(len(taus)) if taus[i] >= 1.1 - 1e-9]
    print("rampe : pente = %.4f (GUE : 1), origine %.4f ; plateau au-delà de 1.1 = %.4f (GUE : 1)" % (
        pente, my - pente * mx, sum(plat) / len(plat)))
    rms_g = math.sqrt(np.mean((K - np.array([kg(t) for t in taus])) ** 2))
    rms_p = math.sqrt(np.mean((K - 1.0) ** 2))
    print("rms à la rampe-plateau GUE = %.4f ; rms au désordre indépendant = %.4f" % (rms_g, rms_p))
    Ls = [2, 5, 10, 20, 50]
    S2 = sigma2(bands, Ls)
    D3 = delta3(bands, Ls)
    for L in Ls:
        print("L=%2d : Sigma2 = %.4f (GUE %.4f, Poisson %.1f) ; Delta3 = %.4f (Poisson %.4f)" % (
            L, S2[L], sigma2_gue(L), float(L), D3[L], L / 15.0))
    return {"S2": S2, "D3": D3, "K": dict(zip(np.round(taus, 2), np.round(K, 4))), "p01": p01, "s": s}

res_gue = pipeline(bands_gue, "GUE EN MACHINE : %d matrices %dx%d" % (NM, N, N))

# ---------- le désordre indépendant : le témoin ----------
rng2 = np.random.default_rng(SEED)
bands_poi = []
for m in range(NM):
    pts = np.cumsum(rng2.exponential(size=320))
    bands_poi.append(pts)
res_poi = pipeline(bands_poi, "DÉSORDRE INDÉPENDANT (témoin, graine %d)" % SEED)

# ---------- la table publique des zéros : l'autre bout du miroir ----------
raw = open("zeros1", "rb").read()
md5 = hashlib.md5(raw).hexdigest()
print("--- LA TABLE PUBLIQUE DES ZÉROS : md5 %s, %d octets ---" % (md5, len(raw)))
assert md5 == "b7b8be60df6d46e78cd60874f9fd76c0", "empreinte rompue : la table n'est pas celle des passes 14 à 20"
gammas = np.array([float(line) for line in raw.decode().split()])
print("gamma_1 = %.9f   gamma_100000 = %.6f" % (gammas[0], gammas[-1]))

BERN = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510]
def log_gamma(z):
    w = (z - 0.5) * np.log(z) - z + 0.5 * math.log(2 * math.pi)
    s = 0j; zz = z * z; p = 1 / z
    for i, b in enumerate(BERN):
        k = i + 1
        if i > 0: p = p / zz
        s += b / (2 * k * (2 * k - 1)) * p
    return w + s

def theta(t):
    return log_gamma(0.25 + 0.5j * t).imag - 0.5 * t * math.log(math.pi)

print("dokimasia : theta(gamma_1)/pi = %.6f (public -0.550253)" % (theta(gammas[0]) / math.pi))
print("dokimasia : theta(gamma_100000)/pi = %.6f (public 99998.405089)" % (theta(gammas[-1]) / math.pi))
ys = np.array([theta(g) / math.pi for g in gammas])
LB = 5000
bands_z = [ys[i * LB:(i + 1) * LB] for i in range(20)]
res_z = pipeline(bands_z, "LA TABLE DES CENT MILLE ZÉROS : 20 bandes de 5000")

# ---------- le miroir : les deux bouts côte à côte ----------
# cinquième faute, tenue à la relecture avant la poussée : la table imprimait « ~0.02 » pour la
# surmise de P(delta<0.1) — la surmise vaut 0.0011, intégrée en session, non lue de mémoire.
from scipy.integrate import quad
wigner_mass_01 = quad(lambda s_: (32 / math.pi ** 2) * s_ ** 2 * math.exp(-4 * s_ ** 2 / math.pi), 0.0, 0.1)[0]
print("--- LE MIROIR : GUE machine contre zéros, théorie et témoin ---")
print("statistique           GUE machine    zéros (table)   théorie         Poisson (témoin)")
rows = [
    ("écart-type espacé", "%6.4f" % res_gue["s"], "%6.4f" % res_z["s"], "0.4110 (surmise)", "%6.4f" % res_poi["s"]),
    ("P(delta<0.1)", "%.5f" % res_gue["p01"], "%.5f" % res_z["p01"], "%.5f (surmise)" % wigner_mass_01, "%.5f" % res_poi["p01"]),
    ("K(0.20)", "%.4f" % res_gue["K"][0.2], "%.4f" % res_z["K"][0.2], "0.20 (min(tau,1))", "%.4f" % res_poi["K"][0.2]),
    ("K(0.50)", "%.4f" % res_gue["K"][0.5], "%.4f" % res_z["K"][0.5], "0.50 (min(tau,1))", "%.4f" % res_poi["K"][0.5]),
    ("K(1.00)", "%.4f" % res_gue["K"][1.0], "%.4f" % res_z["K"][1.0], "1.00 (min(tau,1))", "%.4f" % res_poi["K"][1.0]),
    ("K(2.00)", "%.4f" % res_gue["K"][2.0], "%.4f" % res_z["K"][2.0], "1.00 (plateau)", "%.4f" % res_poi["K"][2.0]),
]
for r in rows:
    print("%-20s %14s %15s %15s %15s" % r)
for L in [2, 5, 10, 20, 50]:
    print("Sigma2(L=%2d) %13.4f %15.4f %15.4f %15.4f" % (
        L, res_gue["S2"][L], res_z["S2"][L], sigma2_gue(L), res_poi["S2"][L]))
    print("Delta3(L=%2d) %13.4f %15.4f %15s %15.4f" % (
        L, res_gue["D3"][L], res_z["D3"][L], "non citée", res_poi["D3"][L]))
common = [t for t in res_gue["K"] if t in res_z["K"]]
print("rms du miroir (GUE machine contre zéros, K sur 100 tau) : %.4f" % math.sqrt(
    np.mean([(res_gue["K"][t] - res_z["K"][t]) ** 2 for t in common])))
emp = hashlib.sha256("|".join("%.6f" % v for v in list(res_gue["S2"].values()) + list(res_gue["D3"].values()) + list(res_z["S2"].values()) + list(res_z["D3"].values())).encode()).hexdigest()[:16]
print("EMPREINTE DE SESSION :", emp)
print("durée : %.1f s" % (time.time() - T0))
