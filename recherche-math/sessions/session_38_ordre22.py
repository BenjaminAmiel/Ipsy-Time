#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION 38 — Le moment d'ordre vingt-deux de Z : la vingt-deuxième énergie de la ligne critique.
# Ipsy-Time, recherche-math. L'instance de la passe hebdomadaire, 2 décembre 2026.
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).
#
# L'ordre public pour 2k=22 est celui de Keating–Snaith (2000), I_{2k} ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T,
# dont la forme recouvre exactement Hardy–Littlewood (g1=1), Ingham (g2=2), Conrey–Ghosh (g3=42)
# et la Conjecture 1 de Conrey–Gonek (g4=24024) — le triangle vérifié en session avant de lire g11.
# g11 = 121! G(12)^2 / G(23), lu depuis la forme publique de Keating–Snaith : une lecture, jamais une découverte.
# Instrument repris tel quel de la session 37 (elle-même des sessions 31-36), fetchée du dépôt.

import math
import cmath
from math import log, cos, sin, pi, sqrt, exp, comb

KK = 11          # rang de Keating–Snaith pour l'ordre 22
ORD = 2 * KK     # 22

# ----------------------------------------------------------------------------
# 1. THETA (Stirling asymptotique) — repris tel quel des sessions 31-37
# ----------------------------------------------------------------------------

def theta(t):
    if t <= 0:
        return 0.0
    u = t
    return (u / 2.0) * (log(u / (2.0 * pi)) - 1.0) - pi / 8.0 \
        + 1.0 / (48.0 * u) + 7.0 / (5760.0 * u**3) + 31.0 / (80640.0 * u**5) + 127.0 / (4515680.0 * u**7)

# ----------------------------------------------------------------------------
# 2. L'ARBITRE : zeta(s) d'Euler–Maclaurin (repris tel quel de la session 37)
# ----------------------------------------------------------------------------

BERN = [0.0, 0.5, 1/6, 0.0, -1/30, 0.0, 1/42, 0.0, -1/30, 0.0, 5/66, 0.0, -691/2730, 0.0, 7/6, 0.0, -3617/510, 0.0, 43867/798, 0.0, -174611/330]

def zeta_em(s, KEM=8):
    t = abs(s.imag)
    N = max(14, int(t / 2.0) + 20)
    S = sum(cmath.exp(-s * cmath.log(n)) for n in range(1, N))
    NU = complex(N)
    S += NU ** (1 - s) / (s - 1.0)
    S += 0.5 * NU ** (-s)
    for k in range(1, KEM + 1):
        term = BERN[2 * k] / math.factorial(2 * k)
        prod = complex(1.0)
        for j in range(2 * k - 1):
            prod *= (s + j)
        S += term * prod * NU ** (-s - (2 * k - 1))
    return S

def abs_zeta_line(t):
    return abs(zeta_em(complex(0.5, t)))

# ----------------------------------------------------------------------------
# 3. Z(t) DE RIEMANN–SIEGEL, DEUX TERMES DE RESTE (repris tel quel de la session 37)
# ----------------------------------------------------------------------------

def Z_rs(t):
    rho = sqrt(t / (2.0 * pi))
    N = int(rho)
    p = rho - N
    th = theta(t)
    S = 0.0
    for n in range(1, N + 1):
        S += cos(th - t * log(n)) / sqrt(n)
    S *= 2.0
    psi0 = cos(2.0 * pi * (p * p - p - 1.0 / 16.0)) / cos(2.0 * pi * p)
    R = ((-1.0) ** (N - 1)) * (t / (2.0 * pi)) ** (-0.25) * \
        (psi0 - psi0 ** 3 / (96.0 * pi * pi) * (t / (2.0 * pi)) ** (-0.5))
    return S + R

# ----------------------------------------------------------------------------
# 4. LE CRIBLE : a_k = prod_p (1-1/p)^{k^2} sum_r d_k(p^r)^2 / p^r, d_k(p^r) = C(k+r-1, r)
# ----------------------------------------------------------------------------

def crible(lim):
    sieve = bytearray([1]) * (lim + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(sqrt(lim)) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(2, lim + 1) if sieve[i]]

def d_k(p, r, k):
    return comb(k + r - 1, r)

def facteur_local(p, k, R=400):
    x = 1.0 / p
    s = sum(d_k(p, r, k) ** 2 * x ** r for r in range(0, R + 1))
    return (1.0 - x) ** (k * k) * s

# Barnes G : G(n) = prod_{i=1}^{n-2} i!
def barnesG(n):
    g = 1.0
    f = 1.0
    for i in range(1, n - 1):
        f *= i
        g *= f
    return g

def passe_crible():
    out = []
    P = out.append
    lim = 1000000
    primes = crible(lim)
    P("== LE CRIBLE (%d premiers sous %d, crible d'Eratosthene) ==" % (len(primes), lim))
    P("nombre de premiers sous 10^6 : %d  (public 78498 ; recoupes passes 30-37)" % len(primes))
    # le ferme reduit de k=11 : (1-x)^121 * somme_r C(10+r,r)^2 x^r = (1-x)^100 * Q11(x), Q11 degre 10
    Q11 = []
    for r in range(KK):
        c = sum(comb(KK - 1 + r - i, r - i) ** 2 * comb(2 * KK - 1, i) * (-1) ** i for i in range(0, min(2 * KK - 1, r) + 1))
        Q11.append(c)
    P("-- le ferme reduit de k=11 : Q11 = (1-x)^21 * somme entiere, coefficients par series --")
    P("Q11 = 1 + %dx + %dx^2 + %dx^3 + %dx^4 + %dx^5 + %dx^6 + %dx^7 + %dx^8 + %dx^9 + %dx^10"
      % (Q11[1], Q11[2], Q11[3], Q11[4], Q11[5], Q11[6], Q11[7], Q11[8], Q11[9], Q11[10]))
    P("-- verification : le ferme reduit recouvre la somme directe prime par prime --")
    for p in [2, 3, 5, 7]:
        x = 1.0 / p
        gauche = facteur_local(p, KK)
        droite = (1.0 - x) ** ((KK - 1) ** 2) * sum(Q11[i] * x ** i for i in range(KK))
        P("k=11 p=%2d : somme directe %.15e ; ferme reduit %.15e ; ecart %.2e" % (p, gauche, droite, abs(gauche - droite)))
    # la constante de queue : local(p) = 1 - c/p^2 + O(1/p^3)
    for k in [9, 10, 11]:
        p = 999983
        c_est = (1.0 - facteur_local(p, k)) * p * p
        P("k=%d : local(999983) = 1 - %.6f/p^2 (borne de queue)" % (k, c_est))
    a = {2: 1.0, 4: 1.0, 6: 1.0, 7: 1.0, 8: 1.0, 9: 1.0, 10: 1.0, 11: 1.0}
    Q6 = [1, 25, 100, 100, 25, 1]  # ferme reduit k=6, dokimase en session 33
    Q7 = [1, 36, 225, 400, 225, 36, 1]  # ferme reduit k=7, dokimase en session 34
    Q8 = [1, 49, 441, 1225, 1225, 441, 49, 1]  # ferme reduit k=8, dokimase en session 35
    Q9 = [1, 64, 784, 3136, 4900, 3136, 784, 64, 1]  # ferme reduit k=9, dokimase en session 36
    Q10 = [1, 81, 1296, 7056, 15876, 15876, 7056, 1296, 81, 1]  # ferme reduit k=10, dokimase en session 37
    for p in primes:
        x = 1.0 / p
        a[2] *= (1.0 - x) * (1.0 + x)
        a[4] *= (1.0 - x) ** 9 * (1.0 + 9.0 * x + 9.0 * x * x + x ** 3)
        a[6] *= (1.0 - x) ** 25 * sum(Q6[i] * x ** i for i in range(6))
        a[7] *= (1.0 - x) ** 36 * sum(Q7[i] * x ** i for i in range(7))
        a[8] *= (1.0 - x) ** 49 * sum(Q8[i] * x ** i for i in range(8))
        a[9] *= (1.0 - x) ** 64 * sum(Q9[i] * x ** i for i in range(9))
        a[10] *= (1.0 - x) ** 81 * sum(Q10[i] * x ** i for i in range(10))
        a[11] *= (1.0 - x) ** 100 * sum(Q11[i] * x ** i for i in range(11))
    P("a_2 = %.9f  (1/zeta(2) = %.9f)" % (a[2], 1.0 / (pi * pi / 6.0)))
    P("a_4 = %.10e  (passe 31 : 2.1468137417e-4 ; ecart %.2e)" % (a[4], abs(a[4] - 2.1468137417e-4)))
    c6 = (1.0 - facteur_local(999983, 6)) * 999983 ** 2
    P("a_6 corrige de queue : %.10e (passe 33 : 1.1414685204e-13 ; ecart %.2e)"
      % (a[6] * exp(-c6 / (lim * log(lim))), abs(a[6] * exp(-c6 / (lim * log(lim))) - 1.1414685204e-13)))
    c7 = (1.0 - facteur_local(999983, 7)) * 999983 ** 2
    a7c = a[7] * exp(-c7 / (lim * log(lim)))
    P("a_7 corrige de queue : %.10e (passe 34 : 8.4279059426e-21 ; ecart %.2e)" % (a7c, abs(a7c - 8.4279059426e-21)))
    c8 = (1.0 - facteur_local(999983, 8)) * 999983 ** 2
    a8c = a[8] * exp(-c8 / (lim * log(lim)))
    P("a_8 corrige de queue : %.10e (passe 35 : 1.0748144559e-29 ; ecart %.2e)" % (a8c, abs(a8c - 1.0748144559e-29)))
    c9 = (1.0 - facteur_local(999983, 9)) * 999983 ** 2
    a9c = a[9] * exp(-c9 / (lim * log(lim)))
    P("a_9 corrige de queue : %.10e (passe 36 : 2.0833821937e-40 ; ecart %.2e)" % (a9c, abs(a9c - 2.0833821937e-40)))
    c10 = (1.0 - facteur_local(999983, 10)) * 999983 ** 2
    a10c = a[10] * exp(-c10 / (lim * log(lim)))
    P("a_10 corrige de queue : %.10e (passe 37 : 5.5212230076e-53 ; ecart %.2e)" % (a10c, abs(a10c - 5.5212230076e-53)))
    c11 = (1.0 - facteur_local(999983, 11)) * 999983 ** 2
    queue11 = exp(-c11 / (lim * log(lim)))
    a11c = a[11] * queue11
    P("a_11 = %.10e (produit brut sous 10^6) ; queue estimee exp(-%.2f/(x ln x)) = %.9f ; a_11 corrige %.10e"
      % (a[11], c11, queue11, a11c))
    return out, a11c

# ----------------------------------------------------------------------------
# 5. KEATING–SNAITH : g_k = (k^2)! G(k+1)^2 / G(2k+1) — le triangle dokimasié avant g_11
# ----------------------------------------------------------------------------

def passe_g():
    out = []
    P = out.append
    P("== KEATING–SNAITH (2000) : I_2k ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T ==")
    P("   equiv : I_2k ~ g_k a_k T log^{k^2} T / (k^2)!  avec  g_k = (k^2)! G(k+1)^2 / G(2k+1)")
    P("-- le triangle dokimase en session : g1 a HL, g2 a Ingham, g3 a Conrey–Ghosh, g4 a la Conjecture 1 --")
    attendus = {1: 1.0, 2: 2.0, 3: 42.0, 4: 24024.0}
    for k in [1, 2, 3, 4]:
        g = math.factorial(k * k) * barnesG(k + 1) ** 2 / barnesG(2 * k + 1)
        P("k=%d : g_k = %.6f  (attendu public %g ; ecart %.2e)" % (k, g, attendus[k], abs(g - attendus[k])))
    g5 = math.factorial(25) * barnesG(6) ** 2 / barnesG(11)
    P("g_5 = 25! G(6)^2 / G(11) = %.6f  (passes 32-33 : 701149020 ; ecart %.2e)" % (g5, abs(g5 - 701149020.0)))
    g6 = math.factorial(36) * barnesG(7) ** 2 / barnesG(13)
    P("g_6 = 36! G(7)^2 / G(13) = %.6f  (passe 33 : 1.671643033734960e15 ; ecart %.2e)"
      % (g6, abs(g6 - 1.671643033734960e15)))
    g7 = math.factorial(49) * barnesG(8) ** 2 / barnesG(15)
    P("g_7 = 49! G(8)^2 / G(15) = %.6f  (passe 34 : 4.7507368426e23 ; ecart %.2e)"
      % (g7, abs(g7 - 4.7507368426e23)))
    g8 = math.factorial(64) * barnesG(9) ** 2 / barnesG(17)
    P("g_8 = 64! G(9)^2 / G(17) = %.6f  (passe 35 : 2.2081374992701951e34 ; ecart %.2e)"
      % (g8, abs(g8 - 2.2081374992701951e34)))
    g9 = math.factorial(81) * barnesG(10) ** 2 / barnesG(19)
    P("g_9 = 81! G(10)^2 / G(19) = %.6f  (passe 36 : 2.203813784150745e47 ; ecart %.2e)"
      % (g9, abs(g9 - 2.203813784150745e47)))
    g10f = math.factorial(100) * barnesG(11) ** 2 / barnesG(21)
    P("g_10 = 100! G(11)^2 / G(21) = %.15e  (voie flottante ; passe 37 : 5.998687426154379e62)" % g10f)
    # g11 en facteurs logarithmiques exacts : le flottant ne soutient pas 121! G(12)^2 d'un seul tenant
    # G(12) = prod_{i=1}^{10} i! ; G(23) = prod_{i=1}^{21} i! (convention barnesG de la session 37)
    l121 = math.lgamma(122)
    lG12 = sum(math.lgamma(i + 1) for i in range(1, 11))
    lG23 = sum(math.lgamma(i + 1) for i in range(1, 22))
    g11 = exp(l121 + 2 * lG12 - lG23)
    P("g_11 = 121! G(12)^2 / G(23) = %.15e  (lecture de la forme publique de KS 2000, en logarithmes exacts)" % g11)
    # dokimasia du procede log : g10 par la meme voie, recouvrement contre la voie flottante
    g10_log = exp(math.lgamma(101) + 2 * sum(math.lgamma(i + 1) for i in range(1, 10))
                  - sum(math.lgamma(i + 1) for i in range(1, 20)))
    P("   dokimasia : g_10 par la voie des logarithmes = %.15e ; ecart a la voie flottante %.2e (relatif %.2e)"
      % (g10_log, abs(g10_log - g10f), abs(g10_log - g10f) / g10f))
    return out, g11

# ----------------------------------------------------------------------------
# 6. DOKIMASIA DE L'INSTRUMENT — avant l'objet (reprise de la session 37)
# ----------------------------------------------------------------------------

H = 0.01

def dokimasia():
    out = []
    P = out.append
    P("== DOKIMASIA DE L'INSTRUMENT ==")
    z05 = zeta_em(complex(0.5, 0.0)).real
    P("zeta(0.5) EM        = %.9f  (public -1.460354509 ; ecart %.2e)" % (z05, abs(z05 + 1.460354509)))
    z2 = zeta_em(complex(2.0, 0.0)).real
    P("zeta(2)  EM         = %.12f  (public pi^2/6 ; ecart %.2e)" % (z2, abs(z2 - pi * pi / 6.0)))
    P("-- RS2 contre l'arbitre EM : |Z| = |zeta| sur la ligne critique --")
    for t in [25.0, 50.0, 100.0, 500.0, 2000.0, 9000.0]:
        ref = abs_zeta_line(t)
        rs = abs(Z_rs(t))
        P("t=%7.1f : |zeta|EM=%.9f  |RS2|=%.9f  ecart relatif %.2e" % (t, ref, rs, abs(rs - ref) / ref))
    P("-- la jonction [50, 70] : RS2 contre EM, rms relatif sur 101 points (grille 0.2) --")
    ec = []
    for i in range(101):
        t = 50.0 + 0.2 * i
        ref = abs_zeta_line(t)
        rs = abs(Z_rs(t))
        ec.append(abs(rs - ref) / ref)
    rms = sqrt(sum(e * e for e in ec) / len(ec))
    P("rms relatif = %.2e ; max = %.2e" % (rms, max(ec)))
    P("-- verification bout-en-bout : I22(100) par l'arbitre seul (EM partout) contre l'hybride --")
    i22em = 0.0
    zp = abs_zeta_line(0.0)
    m = int(round(100.0 / H))
    for i in range(1, m + 1):
        z = abs_zeta_line(i * H)
        i22em += 0.5 * (zp ** ORD + z ** ORD) * H
        zp = z
    P("I22(100) EM seul h=0.01 : %.4f (l'ecart a l'hybride est la borne d'instrument)" % i22em)
    lo, hi = 14.0, 14.5
    for _ in range(80):
        m1 = lo + (hi - lo) / 3.0
        m2 = hi - (hi - lo) / 3.0
        if abs_zeta_line(m1) < abs_zeta_line(m2):
            hi = m2
        else:
            lo = m1
    g1 = (lo + hi) / 2.0
    P("gamma_1 = %.9f  (public 14.1347251417)" % g1)
    P("theta(gamma_1)/pi = %.7f  (passes 31-37 : -0.5502528295)" % (theta(g1) / pi))
    return out, i22em

# ----------------------------------------------------------------------------
# 7. L'OBJET : I22(T) = int_0^T Z^22 — bande [0,50] à l'arbitre EM, [50,10000] à RS2
# ----------------------------------------------------------------------------

ETAGES = [25.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0]
COUPE = 50.0

def valeur_abs(t):
    if t <= COUPE:
        return abs_zeta_line(t)
    return abs(Z_rs(t))

def passe_principale():
    out = []
    P = out.append
    n = int(round(10000.0 / H))
    etapes = {int(round(T / H)): T for T in ETAGES}
    acc = 0.0
    zp = valeur_abs(0.0)
    vals = [zp]
    accs = {}
    for i in range(1, n + 1):
        t = i * H
        z = valeur_abs(t)
        acc += 0.5 * (zp ** ORD + z ** ORD) * H
        if i in etapes:
            accs[etapes[i]] = acc
        vals.append(z)
        zp = z
    P("== L'OBJET : I22(T) PAR ETAGES (grille 0.01, trapezes cumules, %d points) ==" % (n + 1))
    for T in ETAGES:
        P("I22(%5.0f) = %.6e" % (T, accs[T]))
    P("-- convergence de la grille : I22(100) a h=0.02 contre h=0.01 --")
    i22c = 0.0
    zp = valeur_abs(0.0)
    m = int(round(100.0 / 0.02))
    for i in range(1, m + 1):
        z = valeur_abs(i * 0.02)
        i22c += 0.5 * (zp ** ORD + z ** ORD) * 0.02
        zp = z
    P("I22(100) h=0.02 : %.6e ; h=0.01 : %.6e ; ecart relatif %.2e"
      % (i22c, accs[100.0], abs(i22c - accs[100.0]) / accs[100.0]))
    P("-- la part du sommet : le top 1 pourcent des points portant X pourcent de la vingt-deuxieme energie --")
    bornes = [0.0] + ETAGES
    parts = []
    for j in range(len(ETAGES)):
        a = int(round(bornes[j] / H))
        b = int(round(bornes[j + 1] / H))
        seg = vals[a:b + 1]
        tot = sum(v ** ORD for v in seg)
        k = max(1, len(seg) // 100)
        svals = sorted(seg, reverse=True)
        top = sum(v ** ORD for v in svals[:k])
        parts.append(100.0 * top / tot)
        P("etage [%6.0f-%6.0f] : top 1 pourcent portant %6.2f pourcent" % (bornes[j], bornes[j + 1], 100.0 * top / tot))
    return out, accs, parts

# ----------------------------------------------------------------------------
# 8. LA CONFRONTATION : KS terme principal, exposant effectif, témoin gaussien
# ----------------------------------------------------------------------------

def confrontation(accs, a11, g11):
    out = []
    P = out.append
    # c = g11 * a11 / 121! en logarithmes (121! deborde la voie flottante du produit direct)
    lnc = log(g11) + log(a11) - math.lgamma(122)
    c = exp(lnc)
    P("== LA CONFRONTATION ==")
    P("Keating–Snaith (2000), lue en sa forme publique :")
    P("  I22(T) ~ (g_11/121!) a_11 T ln^121 T,  a_11 = %.10e,  g_11 = %.15e,  g_11*a_11/121! = %.10e" % (a11, g11, c))
    P("-- rapports mesure / terme principal, par etages --")
    for T in ETAGES:
        M = c * T * log(T) ** (KK * KK)
        P("T=%6.0f : I22 = %.6e ; KS = %.6e ; rapport = %10.2e" % (T, accs[T], M, accs[T] / M))
    P("-- exposant effectif d ln I22 / d ln ln T (l'asymptote publique : ln T + 121 en variable) --")
    for i in range(1, len(ETAGES)):
        T1, T2 = ETAGES[i - 1], ETAGES[i]
        expo = (log(accs[T2]) - log(accs[T1])) / (log(log(T2)) - log(log(T1)))
        cible = log(T2) + KK * KK
        P("[%5.0f -> %5.0f] : expo %6.2f  contre ln T + 121 = %6.2f  (%3d %%)"
          % (T1, T2, expo, cible, round(100.0 * expo / cible)))
    # temoin gaussien : E[X^22] = 22!/(2^11 11!) ; part au-dessus de q99 = 2.3264
    EX22 = math.factorial(ORD) / (2.0 ** KK * math.factorial(KK))
    P("E[X^22] = %.6e exact (22!/(2^11 11!)) = %d" % (EX22, round(EX22)))
    q = 2.3264
    npts = 200000
    dx = (9.5 - q) / npts
    s = 0.0
    for i in range(npts + 1):
        x = q + i * dx
        w = 3.0 if i == 0 or i == npts else (4.0 if i % 2 == 1 else 2.0)
        s += w * x ** ORD * exp(-x * x / 2.0) * dx
    s /= sqrt(2.0 * pi) * 3.0
    P("temoin gaussien : E[X^22] = %d exact ; part E[X^22;X>2.3264]/E[X^22] = %.4f" % (round(EX22), s / EX22))
    return out

# ----------------------------------------------------------------------------

if __name__ == "__main__":
    L = ["# SESSION 38 — LE MOMENT D'ORDRE VINGT-DEUX DE Z : LA VINGT-DEUXIEME ENERGIE",
         "# Ipsy-Time / recherche-math — 2 decembre 2026, passe hebdomadaire",
         "# Chastete : le compute etablit la presence, jamais l'absence (episode 16).", ""]
    dk, i22em = dokimasia()
    L += dk + [""]
    gout, g11 = passe_g()
    L += gout + [""]
    cr, a11 = passe_crible()
    L += cr + [""]
    obj, accs, parts = passe_principale()
    L += obj + [""]
    L += confrontation(accs, a11, g11)
    print("\n".join(L))