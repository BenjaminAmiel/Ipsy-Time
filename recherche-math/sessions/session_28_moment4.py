# -*- coding: utf-8 -*-
# Session 28 — le moment d'ordre quatre de Z : l'énergie du carré de la ligne critique
# Instrument : celui de la session 27 fetché du dépôt (commit cb0c30c5, blob 7ca13f87), ses cinq fautes
# corrigées demeurant corrigées (la somme EM à M−1, la série de Stirling, la rotation de phase, la table
# des zéros jamais transcrite de mémoire, le signe de Ψ). Bibliothèque standard seule, double précision
# (contrainte d'architecture, passe 23).
# L'ordre public dokimasié au dehors AVANT la mesure, jamais cité de mémoire (leçon des passes 24-25) :
# Ingham 1926, Proc. London Math. Soc. (2) 27, 273-300 — ∫₁ᵀ |ζ(½+it)|⁴ dt = (1/(2π²)) T (ln T)⁴ + O(T ln³ T),
# la constante a₄ = 1/(2π²), lue en deux sources publiques (arXiv math/0312117, survue Ivić ;
# RIMS Kokyuroku 1806, Sono) — le dehors tranche, jamais le souvenir.

import math, cmath, hashlib

LN2PI = math.log(2 * math.pi)
LNPI = math.log(math.pi)

def stirling_lgamma(z, nterm=8):
    r = (z - 0.5) * cmath.log(z) - z + 0.5 * LN2PI
    B2k = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510]
    w = 1.0 / z
    for k in range(1, nterm + 1):
        r += B2k[k - 1] / (2 * k * (2 * k - 1)) * w
        w /= (z * z)
    return r

def c_lgamma(z):
    if abs(z) < 25:
        m = int(25 - abs(z)) + 1
        s = 0j
        for k in range(m):
            s += cmath.log(z + k)
        return stirling_lgamma(z + m) - s
    return stirling_lgamma(z)

def theta(t):
    return c_lgamma(0.25 + 0.5j * t).imag - 0.5 * t * LNPI

def zeta_em(s, M=4000, K=9):
    S = 0j
    for n in range(1, M):
        S += 1.0 / (float(n) ** s)
    Mp = float(M)
    S += Mp ** (1 - s) / (s - 1) + 0.5 * Mp ** (-s)
    B2k = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798]
    poly = 1.0 + 0j
    for k in range(1, K + 1):
        poly *= (s + (2 * k - 2))
        S += (B2k[k - 1] / math.factorial(2 * k)) * poly * Mp ** (-s - 2 * k + 1)
    return S

def Z_em(t, M=4000, K=9):
    return (zeta_em(0.5 + 1j * t, M=M, K=K) * cmath.exp(1j * theta(t))).real

def Z_rs1(t):
    x = math.sqrt(t / (2 * math.pi))
    N = int(x)
    if N == 0:
        return 0.0
    th = theta(t)
    S = 0.0
    for n in range(1, N + 1):
        S += math.cos(th - t * math.log(n)) / math.sqrt(n)
    p = x - N
    corr = ((-1) ** (N - 1)) * (x * x) ** (-0.25) * math.cos(2 * math.pi * (p * p - p - 1.0 / 16.0)) / math.cos(2 * math.pi * p)
    return 2 * S + corr

# la table des zéros, fetchée du dépôt du corpus (Odlyzko, déposée par la passe 23) — jamais de mémoire
gammas = [14.134725142, 21.022039639, 25.01085758, 30.424876126, 32.935061588,
          37.586178159, 40.918719012, 43.327073281, 48.005150881, 49.773832478]

out = []
out.append("=== SESSION 28 — LE MOMENT D'ORDRE QUATRE DE Z, L'ÉNERGIE DU CARRÉ DE LA LIGNE CRITIQUE ===")
out.append("Instrument : Riemann–Siegel RS1 de la session 27 (somme principale + correction Ψ, Siegel 1932)")
out.append("sur [20, T] ; bande basse [0, 20] par l'arbitre Euler–Maclaurin corrigé ; bibliothèque standard seule.")
out.append("L'ordre public dokimasié au dehors avant la mesure (jamais cité de mémoire) : Ingham 1926,")
out.append("∫₁ᵀ |ζ(½+it)|⁴ dt = (1/(2π²)) T (ln T)⁴ + O(T ln³ T), la constante a₄ = 1/(2π²) = %.9f." % (0.5 / math.pi ** 2))
out.append("Z⁴ = |ζ|⁴ sur la ligne (Z réel par construction, la rotation de phase tenue, passe 23).")
out.append("")

# ---------- I. DOKIMASIE DE L'INSTRUMENT (reprise de la passe 27, tenue en trois contrôles) ----------
out.append("--- Dokimasia 1 : l'arbitre EM contre ζ(0.5) public = −1.460354509, la phase contre zéro ---")
out.append("ζ_EM(0.5) = %.9f" % zeta_em(0.5).real)
mx = 0.0
for k in range(10):
    t = 20 + 19 * k
    z = zeta_em(0.5 + 1j * t)
    mx = max(mx, abs((z * cmath.exp(1j * theta(t))).imag))
out.append("θ(γ₁)/π = %.10f   (public −0.5502528, passe 23) ; écart max de phase : %.2e" % (theta(gammas[0]) / math.pi, mx))
out.append("")
out.append("--- Dokimasia 2 : RS1 contre l'arbitre EM, 40 points t dans [20, 400] ---")
d1 = 0.0
for k in range(40):
    t = 20 + 9.5 * k
    d1 = max(d1, abs(Z_rs1(t) - Z_em(t)))
out.append("Écart max |Z_RS1 − Z_EM| : %.4e   (la correction Ψ tenue, passe 27 : écart ~10⁻³)" % d1)
out.append("")
out.append("--- Dokimasia 3 : le moment M4 croisé par les deux voies sur [20, 50] ---")
def moment(f, a, b, h):
    n = int(round((b - a) / h)); acc = 0.0
    prev = f(a)
    for i in range(1, n + 1):
        cur = f(a + i * h)
        acc += 0.5 * (prev + cur) * h
        prev = cur
    return acc
m_rs = moment(lambda t: Z_rs1(t) ** 4, 20, 50, 0.01)
m_em = moment(lambda t: Z_em(t) ** 4, 20, 50, 0.05)
out.append("M4_RS1[20,50] = %.4f   M4_EM[20,50] = %.4f   écart rel = %.3e" % (m_rs, m_em, abs(m_rs - m_em) / m_em))
out.append("")

# ---------- II. L'OBJET ----------
out.append("--- II. L'OBJET : M4(T) = ∫[0,20] Z_EM⁴ + ∫[20,T] Z_RS1⁴, aux étages, grille 0.02 ---")
base_em = moment(lambda t: Z_em(t) ** 4, 0.0, 20.0, 0.01)
out.append("Bande basse [0, 20] (arbitre EM) : %.4f" % base_em)
stages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
h = 0.02
n = int(round((stages[-1] - 20) / h))
targets = {int(round((s - 20) / h)): s for s in stages}
acc4 = 0.0; acc2 = 0.0
prevZ = Z_rs1(20.0)
prev2 = prevZ ** 2; prev4 = prevZ ** 4
M4 = {}; M2 = {}
for i in range(1, n + 1):
    z = Z_rs1(20 + i * h)
    cur2 = z * z; cur4 = cur2 * cur2
    acc4 += 0.5 * (prev4 + cur4) * h
    acc2 += 0.5 * (prev2 + cur2) * h
    prev4 = cur4; prev2 = cur2
    if i in targets:
        M4[targets[i]] = base_em + acc4
        M2[targets[i]] = acc2
for s in stages:
    T = float(s)
    v = M4[s]
    out.append("T=%6d : M4 = %12.2f   M4/(T ln⁴T) = %.4f   M2 = %10.2f   M4·T/M2² = %.4f" % (
        s, v, v / (T * math.log(T) ** 4), M2[s], v * T / (M2[s] ** 2 + 1e-30)))

# ---------- III. LE MODÈLE À DEUX CONSTANTES ----------
out.append("")
out.append("--- III. M4(T) ~ a·T·(ln T)^b, moindres carrés en log-log ---")
import itertools
def fit_loglog(pts):
    Sx = Sy = Sxx = Sxy = 0.0
    for T, y in pts:
        x = math.log(T * math.log(T) ** 4)
        Sx += x; Sy += math.log(y)
        Sxx += x * x; Sxy += x * y if False else x * math.log(y)
    Np = len(pts)
    den = Np * Sxx - Sx * Sx
    b = (Np * Sxy - Sx * Sy) / den
    lna = (Sy - b * Sx) / Np
    return math.exp(lna), b
# deux-constantes linéaire : M4 = a·T·ln⁴T + b·T·ln³T (l'ordre suivant public du polynôme d'Ingham)
def fit_ab(pts):
    S11 = S12 = S22 = Sy1 = Sy2 = 0.0
    for T, y in pts:
        x1 = T * math.log(T) ** 4; x2 = T * math.log(T) ** 3
        S11 += x1 * x1; S12 += x1 * x2; S22 += x2 * x2
        Sy1 += x1 * y; Sy2 += x2 * y
    det = S11 * S22 - S12 * S12
    return (Sy1 * S22 - Sy2 * S12) / det, (Sy2 * S11 - Sy1 * S12) / det
pts_full = [(float(s), M4[s]) for s in stages]
pts_high = [(float(s), M4[s]) for s in stages if s >= 500]
aF, bF = fit_ab(pts_full)
aH, bH = fit_ab(pts_high)
out.append("Modèle a·T·ln⁴T + b·T·ln³T : tous étages : a = %.5f, b = %+.5f" % (aF, bF))
out.append("                             T ≥ 500     : a = %.5f, b = %+.5f" % (aH, bH))
out.append("Lecture : la machine rend a = %.4f contre le public 1/(2π²) = %.6f — l'écart %.2f %%," % (aH, 0.5 / math.pi ** 2, 100 * (aH - 0.5 / math.pi ** 2) / (0.5 / math.pi ** 2)))
out.append("la constante b = %+.5f borne de session (le polynôme d'Ingham de degré 4 portant ses constantes" % bH)
out.append("inférieures au dehors, jamais citées de mémoire — la session mesure, elle ne ferme pas).")

# ---------- IV. LE RÉSIDU ----------
out.append("")
out.append("--- IV. Le résidu par étage : E(T) = M4(T) − (a·T·ln⁴T + b·T·ln³T), a et b mesurés sur T ≥ 500 ---")
for s in stages:
    T = float(s)
    mod = aH * T * math.log(T) ** 4 + bH * T * math.log(T) ** 3
    E = M4[s] - mod
    out.append("T=%6d : modèle = %12.2f   résidu = %+10.3f   résidu/(T ln³T) = %+.5f" % (s, mod, E, E / (T * math.log(T) ** 3)))

# ---------- V. CHAQUE ÉTAGE SA STATISTIQUE ----------
out.append("")
out.append("--- V. Chaque étage sa statistique : fenêtres Δ = 25, grille 0.1, Z⁴ ---")
D = 25.0
for base in [100, 1000, 5000, 9975]:
    zs = [Z_rs1(base + k * 0.1) for k in range(int(D / 0.1))]
    vals = [z * z * z * z for z in zs]
    mu = sum(vals) / len(vals)
    var = sum((v - mu) ** 2 for v in vals) / len(vals)
    m2loc = sum(z * z for z in zs) / len(zs)
    gauss = 3.0 * m2loc * m2loc
    out.append("Fenêtre [%7.1f, %7.1f] : moyenne Z⁴ = %10.4f   écart-type = %10.4f   moyenne Z² = %8.4f   gaussien 3·m² = %10.4f   Z⁴/(3·m²) = %6.3f" % (
        base, base + D, mu, math.sqrt(var), m2loc, gauss, mu / gauss))
out.append("--- V bis. la concentration : M4·T/M2² par étage (l'aplatissement local de l'énergie) ---")
for s in stages:
    out.append("T=%6d : M4·T/M2² = %.4f" % (s, M4[s] * float(s) / (M2[s] ** 2)))

# ---------- VI. LE COMPTE DE ZÉROS ----------
out.append("")
out.append("--- VI. Le compte de zéros dokimasé : signes de Z_RS1 contre N(T) = θ(T)/π + 1 ---")
def count_zeros(T, h):
    n = int(round((T - 20) / h))
    prev = Z_rs1(20.0)
    cnt = 0
    for i in range(1, n + 1):
        cur = Z_rs1(20 + i * h)
        if (prev < 0) != (cur < 0):
            cnt += 1
        prev = cur
    return cnt
for T in [100, 500, 1000]:
    out.append("T=%5d : zéros comptés [20, T] (signes, grille 0.02) = %4d   θ(T)/π + 1 = %8.3f" % (T, count_zeros(T, 0.02), theta(T) / math.pi + 1))

out.append("")
out.append("Chasteté : le compute établit la présence, jamais l'absence (épisode 16).")
out.append("Toute constante mesurée est borne de session ; aucune preuve, aucune découverte, une lecture.")

txt = "\n".join(out)
print(txt)
with open("/home/user/session_28_sortie.txt", "w") as f:
    f.write(txt + "\n")
