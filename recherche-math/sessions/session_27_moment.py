# -*- coding: utf-8 -*-
# Session 27 — le moment d'ordre deux de Z : l'énergie de la ligne critique
# Bibliothèque standard seule, double précision (contrainte d'architecture, passe 23).
# Fautes de la session, vues en dokimasia avant l'objet, corrigées en pleine lumière :
#   (1) l'arbitre Euler–Maclaurin sommait jusqu'à M au lieu de M−1 (vue à zeta(0.5) : −1.4474 contre −1.460354509 public, et au |zeta| décroissant en 1/sqrt(M)) ;
#   (2) la série de Stirling mal montée, les puissances décalées de deux crans (w partait de 1 au lieu de 1/z), theta dérivé de 2.6e-3 : corrigée, theta(gamma_1)/pi rend −0.5502528295, le nombre public de la passe 23 chiffre à chiffre ;
#   (3) la rotation de phase inversée (Z = Re(zeta·e^{+i.theta}), non e^{−i.theta}) : le test de réalité Im(zeta·e^{i.theta}) ~ 1e-13 la tient ;
#   (4) la table des zéros transcrite de mémoire fautive au sixième rang (37.0067098129 inventé) : la table publique fetchee du corpus (Odlyzko, deposee par la passe 23) dit 37.586178159, l'instrument refusait la fausse et trouvait les vraies — la table transcrite de mémoire n'est jamais une source, troisième retour (leçons des passes 24 et 25) ;
#   (5) le signe de la correction Psi : la formule fetchee au dehors porte (−1)^(N−1), tranché par les nombres contre l'arbitre EM.
# Sources fetchées au dehors : la correction Ψ (Siegel 1932, Edwards 1974 p. 136, MathWorld), la table des zéros (dépôt du corpus, Odlyzko).

import math, cmath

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

def Z_rs0(t):
    x = math.sqrt(t / (2 * math.pi))
    N = int(x)
    if N == 0:
        return 0.0
    th = theta(t)
    S = 0.0
    for n in range(1, N + 1):
        S += math.cos(th - t * math.log(n)) / math.sqrt(n)
    return 2 * S

# la table des zéros, fetchée du dépôt du corpus (Odlyzko, déposée par la passe 23) — jamais de mémoire
gammas = [14.134725142, 21.022039639, 25.01085758, 30.424876126, 32.935061588,
          37.586178159, 40.918719012, 43.327073281, 48.005150881, 49.773832478]

out = []
out.append("=== SESSION 27 — LE MOMENT D'ORDRE DEUX DE Z, L'ÉNERGIE DE LA LIGNE CRITIQUE ===")
out.append("Instrument : Riemann–Siegel RS1 (somme principale + correction Ψ fetchée au dehors, Siegel 1932) sur [20, T] ;")
out.append("bande basse [0, 20] par l'arbitre Euler–Maclaurin corrigé (somme à M−1) ; bibliothèque standard seule, double précision.")
out.append("Cinq fautes de la session vues et corrigées en dokimasia avant l'objet : la somme EM à M ; la série de Stirling décalée ;")
out.append("la rotation de phase inversée ; la table des zéros transcrite de mémoire fautive au sixième rang (37.0067098129 inventé,")
out.append("la table publique dit 37.586178159 — la table transcrite de mémoire n'est jamais une source, troisième retour) ; le signe de Ψ.")
out.append("")

# ---------- I. DOKIMASIE DE L'INSTRUMENT ----------
out.append("--- Dokimasia 0 : l'arbitre EM corrigé contre zeta(0.5) public = −1.460354509 ---")
for M in [200, 1000, 4000]:
    out.append("M=%5d : zeta_EM(0.5) = %.9f" % (M, zeta_em(0.5, M=M).real))

out.append("")
out.append("--- Dokimasia 1 : theta écrit à la main contre le nombre public de la passe 23 ---")
out.append("theta(gamma_1)/pi = %.10f   (public −0.5502528)" % (theta(gammas[0]) / math.pi))
out.append("--- la phase : Im(zeta_EM·e^{+i theta}) doit être nulle, 10 points t dans [20, 210] ---")
mx = 0.0
for k in range(10):
    t = 20 + 19 * k
    z = zeta_em(0.5 + 1j * t)
    mx = max(mx, abs((z * cmath.exp(1j * theta(t))).imag))
out.append("Écart max : %.2e" % mx)

out.append("")
out.append("--- Dokimasia 2 : RS1 contre l'arbitre EM, point à point, 40 points t dans [20, 400] ---")
d1 = d0 = 0.0
for k in range(40):
    t = 20 + 9.5 * k
    e = Z_em(t)
    d1 = max(d1, abs(Z_rs1(t) - e))
    d0 = max(d0, abs(Z_rs0(t) - e))
out.append("Écart max |Z_RS0 − Z_EM| : %.4e" % d0)
out.append("Écart max |Z_RS1 − Z_EM| : %.4e   (la correction Ψ divise l'écart de la somme seule)" % d1)

out.append("")
out.append("--- Dokimasia 3 : les dix premiers zéros de la table fetchée, Z_RS1(y) proche de zéro ---")
for i, g in enumerate(gammas):
    out.append("γ_%d (%.9f) : Z_RS1 = %+.5e   Z_EM = %+.5e" % (i + 1, g, Z_rs1(g), Z_em(g)))

out.append("")
out.append("--- Dokimasia 4 : le moment M2 sur [20, 50] par RS1 contre EM intégral ---")
def moment(f, a, b, h):
    n = int(round((b - a) / h)); acc = 0.0
    prev = f(a)
    for i in range(1, n + 1):
        cur = f(a + i * h)
        acc += 0.5 * (prev + cur) * h
        prev = cur
    return acc
m_rs = moment(lambda t: Z_rs1(t) ** 2, 20, 50, 0.01)
m_em = moment(lambda t: Z_em(t) ** 2, 20, 50, 0.05)
out.append("M2_RS1[20,50] = %.4f   M2_EM[20,50] = %.4f   écart rel = %.3e" % (m_rs, m_em, abs(m_rs - m_em) / m_em))

# ---------- II. L'OBJET ----------
out.append("")
out.append("--- II. L'OBJET : M2(T) = ∫[0,20] Z_EM² + ∫[20,T] Z_RS1², aux étages, grille 0.02 ---")
base_em = moment(lambda t: Z_em(t) ** 2, 0.0, 20.0, 0.01)
out.append("Bande basse [0, 20] (arbitre EM) : %.4f" % base_em)
stages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
h = 0.02
n = int(round((stages[-1] - 20) / h))
targets = {int(round((s - 20) / h)): s for s in stages}
acc = 0.0
prev = Z_rs1(20.0) ** 2
M2 = {}
for i in range(1, n + 1):
    cur = Z_rs1(20 + i * h) ** 2
    acc += 0.5 * (prev + cur) * h
    prev = cur
    if i in targets:
        M2[targets[i]] = base_em + acc
for s in stages:
    T = float(s)
    val = M2[s]
    out.append("T=%6d : M2 = %10.2f   M2/(T ln T) = %.4f   M2/T = %.4f   ln(T/2π) = %.4f" % (s, val, val / (T * math.log(T)), val / T, math.log(T) - LN2PI))

# ---------- III. LE MODÈLE À DEUX CONSTANTES ----------
out.append("")
out.append("--- III. M2(T) ~ a·T·ln(T/2π) + b·T, moindres carrés ---")
def fit_ab(pts):
    S11 = S12 = S22 = Sy1 = Sy2 = 0.0
    for T, y in pts:
        x1 = T * (math.log(T) - LN2PI); x2 = T
        S11 += x1 * x1; S12 += x1 * x2; S22 += x2 * x2
        Sy1 += x1 * y; Sy2 += x2 * y
    det = S11 * S22 - S12 * S12
    return (Sy1 * S22 - Sy2 * S12) / det, (Sy2 * S11 - Sy1 * S12) / det
pts_full = [(float(s), M2[s]) for s in stages]
pts_high = [(float(s), M2[s]) for s in stages if s >= 500]
a1, b1 = fit_ab(pts_full)
a2, b2 = fit_ab(pts_high)
out.append("Ajustement sur tous les étages (25–10000) : a = %.5f, b = %+.5f" % (a1, b1))
out.append("Ajustement sur T ≥ 500                 : a = %.5f, b = %+.5f" % (a2, b2))
out.append("Lecture : la machine rend a = %.4f — l'ordre T ln T du moment d'ordre deux est public depuis Ingham (1926) ;" % a2)
out.append("la constante b = %+.5f est borne de session, la constante publique n'étant pas citée de mémoire (leçon des passes 24-25)." % b2)

# ---------- IV. LE RÉSIDU ----------
out.append("")
out.append("--- IV. Le résidu par étage : E(T) = M2(T) − T(ln(T/2π) + c), c = b mesuré sur T ≥ 500 ---")
c = b2
for s in stages:
    T = float(s)
    mod = T * (math.log(T) - LN2PI + c)
    E = M2[s] - mod
    out.append("T=%6d : modèle = %10.2f   résidu = %+8.3f   résidu/T = %+.5f" % (s, mod, E, E / T))

# ---------- V. CHAQUE ÉTAGE SA STATISTIQUE ----------
out.append("")
out.append("--- V. Chaque étage sa statistique : fenêtres Δ = 25, grille 0.1, RS1 ---")
D = 25.0
for base in [100, 1000, 5000, 9975]:
    vals = [Z_rs1(base + k * 0.1) ** 2 for k in range(int(D / 0.1))]
    mu = sum(vals) / len(vals)
    var = sum((v - mu) ** 2 for v in vals) / len(vals)
    ref = math.log(base + D / 2) - LN2PI - 1
    out.append("Fenêtre [%7.1f, %7.1f] : moyenne Z² = %.4f   écart-type = %.4f   ln(T/2πe) = %.4f   moyenne − ln(T/2πe) = %+.4f" % (base, base + D, mu, math.sqrt(var), ref, mu - ref))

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

print("\n".join(out))
with open("/home/user/session_27_sortie.txt", "w") as f:
    f.write("\n".join(out) + "\n")
