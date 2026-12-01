#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION 33 — Le moment d'ordre douze de Z : la douzième énergie de la ligne critique.
# Ipsy-Time, recherche-math. L'instance de la passe hebdomadaire, 1er décembre 2026 (sixième passe du jour).
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).
#
# L'ordre douze n'est imprimé dans aucun papier conjectural fermé (Conrey–Gonek porte k=3 et k=4) :
# l'ordre public pour 2k=12 est celui de Keating–Snaith (2000), I_{2k} ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T,
# dont la forme recouvre exactement Hardy–Littlewood (g1=1), Ingham (g2=2), Conrey–Ghosh (g3=42)
# et la Conjecture 1 de Conrey–Gonek (g4=24024) — le triangle vérifié en session avant de lire g5 et g6.
# g6 = 36! G(7)^2 / G(13), lu depuis la forme publique de Keating–Snaith : une lecture, jamais une découverte.

import math
import cmath
from math import log, cos, sin, pi, sqrt, exp, comb

# ----------------------------------------------------------------------------
# 1. THETA (Stirling asymptotique) — repris tel quel des sessions 31-32
# ----------------------------------------------------------------------------

def theta(t):
    if t <= 0:
        return 0.0
    u = t
    return (u / 2.0) * (log(u / (2.0 * pi)) - 1.0) - pi / 8.0 \
        + 1.0 / (48.0 * u) + 7.0 / (5760.0 * u**3) + 31.0 / (80640.0 * u**5) + 127.0 / (4515680.0 * u**7)

# ----------------------------------------------------------------------------
# 2. L'ARBITRE : zeta(s) d'Euler–Maclaurin (repris tel quel de la session 32)
# ----------------------------------------------------------------------------

BERN = [0.0, 0.5, 1/6, 0.0, -1/30, 0.0, 1/42, 0.0, -1/30, 0.0, 5/66, 0.0, -691/2730, 0.0, 7/6, 0.0, -3617/510, 0.0, 43867/798, 0.0, -174611/330]

def zeta_em(s, K=8):
    t = abs(s.imag)
    N = max(14, int(t / 2.0) + 20)
    S = sum(cmath.exp(-s * cmath.log(n)) for n in range(1, N))
    NU = complex(N)
    S += NU ** (1 - s) / (s - 1.0)
    S += 0.5 * NU ** (-s)
    for k in range(1, K + 1):
        term = BERN[2 * k] / math.factorial(2 * k)
        prod = complex(1.0)
        for j in range(2 * k - 1):
            prod *= (s + j)
        S += term * prod * NU ** (-s - (2 * k - 1))
    return S

def abs_zeta_line(t):
    return abs(zeta_em(complex(0.5, t)))

# ----------------------------------------------------------------------------
# 3. Z(t) DE RIEMANN–SIEGEL, DEUX TERMES DE RESTE (repris tel quel de la session 32)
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

def facteur_local(p, k, R=300):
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
    P("nombre de premiers sous 10^6 : %d  (public 78498 ; recoupes passes 30-32)" % len(primes))
    # le ferme reduit de k=6 : (1-x)^36 * somme = (1-x)^25 * Q6(x), Q6 degre 5
    # somme_r C(5+r,r)^2 x^r = Q6(x)/(1-x)^11, Q6 par series
    R = 600
    Q6 = []
    for r in range(6):
        c = sum(comb(5 + r - i, r - i) ** 2 * comb(11, i) * (-1) ** i for i in range(0, min(11, r) + 1))
        Q6.append(c)
    P("-- le ferme reduit de k=6 : Q6 = (1-x)^11 * somme entiere, coefficients par series --")
    P("Q6 = 1 + %dx + %dx^2 + %dx^3 + %dx^4 + %dx^5" % (Q6[1], Q6[2], Q6[3], Q6[4], Q6[5]))
    P("-- verification : le ferme reduit recouvre la somme directe prime par prime --")
    for p in [2, 3, 5, 7]:
        x = 1.0 / p
        gauche = facteur_local(p, 6)
        droite = (1.0 - x) ** 25 * sum(Q6[i] * x ** i for i in range(6))
        P("k=6 p=%2d : somme directe %.15e ; ferme reduit %.15e ; ecart %.2e" % (p, gauche, droite, abs(gauche - droite)))
    # la constante de queue : local(p) = 1 - c/p^2 + O(1/p^3)
    for k in [4, 5, 6]:
        p = 999983
        c_est = (1.0 - facteur_local(p, k)) * p * p
        P("k=%d : local(999983) = 1 - %.6f/p^2 (borne de queue)" % (k, c_est))
    # le ferme reduit de k=5 RECONSTRUIT par series (la prose de la queue 32 dit 25x : faute de
    # transcription avouee en piece ; la derivation par series et la somme directe disent 16x)
    Q8 = []
    for r in range(9):
        c = sum(comb(4 + r - i, r - i) ** 2 * comb(9, i) * (-1) ** i for i in range(0, min(9, r) + 1))
        Q8.append(c)
    P("-- le ferme reduit de k=5 reconstruit : Q8 = 1 + %dx + %dx^2 + %dx^3 + %dx^4 (la prose 32 disait 25x, faute) --"
      % (Q8[1], Q8[2], Q8[3], Q8[4]))
    for p in [2, 3, 5]:
        x = 1.0 / p
        P("k=5 p=%2d : somme directe %.15e ; ferme reduit %.15e ; ecart %.2e"
          % (p, facteur_local(p, 5), (1.0 - x) ** 16 * sum(Q8[i] * x ** i for i in range(9)),
             abs(facteur_local(p, 5) - (1.0 - x) ** 16 * sum(Q8[i] * x ** i for i in range(9)))))
    a = {2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0}
    for p in primes:
        x = 1.0 / p
        a[2] *= (1.0 - x) * (1.0 + x)
        a[3] *= (1.0 - x) ** 4 * (1.0 + 4.0 * x + x * x)
        a[4] *= (1.0 - x) ** 9 * (1.0 + 9.0 * x + 9.0 * x * x + x ** 3)
        a[5] *= (1.0 - x) ** 16 * sum(Q8[i] * x ** i for i in range(5))
        a[6] *= (1.0 - x) ** 25 * sum(Q6[i] * x ** i for i in range(6))
    P("a_2 = %.9f  (1/zeta(2) = %.9f)" % (a[2], 1.0 / (pi * pi / 6.0)))
    P("a_4 = %.10e  (passe 31 : 2.1468137417e-4 ; ecart %.2e)" % (a[4], abs(a[4] - 2.1468137417e-4)))
    P("a_5 = %.10e (produit brut sous 10^6 ; passe 32 queue-corrigee : 3.1325550643e-8)" % a[5])
    c5 = (1.0 - facteur_local(999983, 5)) * 999983 ** 2
    queue5 = exp(-c5 / (lim * log(lim)))
    P("a_5 corrige de queue : %.10e (ecart a la passe 32 : %.2e)" % (a[5] * queue5, abs(a[5] * queue5 - 3.1325550643e-8)))
    c6 = (1.0 - facteur_local(999983, 6)) * 999983 ** 2
    queue = exp(-c6 / (lim * log(lim)))
    a6c = a[6] * queue
    P("a_6 = %.10e (produit brut sous 10^6) ; queue estimee exp(-%.2f/(x ln x)) = %.9f ; a_6 corrige %.10e"
      % (a[6], c6, queue, a6c))
    return out, a6c

# ----------------------------------------------------------------------------
# 5. KEATING–SNAITH : g_k = (k^2)! G(k+1)^2 / G(2k+1) — le triangle dokimasié avant g_6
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
    P("g_5 = 25! G(6)^2 / G(11) = %.6f  (passe 32 : 701149020 ; ecart %.2e)" % (g5, abs(g5 - 701149020.0)))
    g6 = math.factorial(36) * barnesG(7) ** 2 / barnesG(13)
    P("g_6 = 36! G(7)^2 / G(13) = %.6f  (lecture de la forme publique de KS 2000)" % g6)
    P("   G(7) = %g ; G(13) = %.6e" % (barnesG(7), barnesG(13)))
    return out, g6

# ----------------------------------------------------------------------------
# 6. DOKIMASIA DE L'INSTRUMENT — avant l'objet (reprise de la session 32)
# ----------------------------------------------------------------------------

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
    P("-- verification bout-en-bout : I12(100) par l'arbitre seul (EM partout) contre l'hybride --")
    i12em = 0.0
    zp = abs_zeta_line(0.0)
    m = int(round(100.0 / H))
    for i in range(1, m + 1):
        z = abs_zeta_line(i * H)
        i12em += 0.5 * (zp ** 12 + z ** 12) * H
        zp = z
    P("I12(100) EM seul h=0.01 : %.4f (l'ecart a l'hybride est la borne d'instrument)" % i12em)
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
    P("theta(gamma_1)/pi = %.7f  (passe 31 : -0.5502528295)" % (theta(g1) / pi))
    return out

# ----------------------------------------------------------------------------
# 7. L'OBJET : I12(T) = int_0^T Z^12 — bande [0,50] à l'arbitre EM, [50,10000] à RS2
# ----------------------------------------------------------------------------

ETAGES = [25.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0]
H = 0.01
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
        acc += 0.5 * (zp ** 12 + z ** 12) * H
        if i in etapes:
            accs[etapes[i]] = acc
        vals.append(z)
        zp = z
    P("== L'OBJET : I12(T) PAR ETAGES (grille 0.01, trapezes cumules, %d points) ==" % (n + 1))
    for T in ETAGES:
        P("I12(%5.0f) = %.6e" % (T, accs[T]))
    P("-- convergence de la grille : I12(100) a h=0.02 contre h=0.01 --")
    i12c = 0.0
    zp = valeur_abs(0.0)
    m = int(round(100.0 / 0.02))
    for i in range(1, m + 1):
        z = valeur_abs(i * 0.02)
        i12c += 0.5 * (zp ** 12 + z ** 12) * 0.02
        zp = z
    P("I12(100) h=0.02 : %.6e ; h=0.01 : %.6e ; ecart relatif %.2e"
      % (i12c, accs[100.0], abs(i12c - accs[100.0]) / accs[100.0]))
    P("-- la part du sommet : le top 1 pourcent des points portant X pourcent de la douzieme energie --")
    bornes = [0.0] + ETAGES
    parts = []
    for j in range(len(ETAGES)):
        a = int(round(bornes[j] / H))
        b = int(round(bornes[j + 1] / H))
        seg = vals[a:b + 1]
        tot = sum(v ** 12 for v in seg)
        k = max(1, len(seg) // 100)
        svals = sorted(seg, reverse=True)
        top = sum(v ** 12 for v in svals[:k])
        parts.append(100.0 * top / tot)
        P("etage [%6.0f-%6.0f] : top 1 pourcent portant %6.2f pourcent" % (bornes[j], bornes[j + 1], 100.0 * top / tot))
    return out, accs, parts

# ----------------------------------------------------------------------------
# 8. LA CONFRONTATION : KS terme principal, exposant effectif, témoin gaussien
# ----------------------------------------------------------------------------

def confrontation(accs, a6, g6):
    out = []
    P = out.append
    c = g6 * a6 / math.factorial(36)
    P("== LA CONFRONTATION ==")
    P("Keating–Snaith (2000), lue en sa forme publique :")
    P("  I12(T) ~ (g_6/36!) a_6 T ln^36 T,  a_6 = %.10e,  g_6 = %.6f,  g_6*a_6/36! = %.10e" % (a6, g6, c))
    P("-- rapports mesure / terme principal, par etages --")
    for T in ETAGES:
        M = c * T * log(T) ** 36
        P("T=%6.0f : I12 = %.6e ; KS = %.6e ; rapport = %10.2f" % (T, accs[T], M, accs[T] / M))
    P("-- exposant effectif d ln I12 / d ln ln T (l'asymptote publique : ln T + 36 en variable) --")
    for i in range(1, len(ETAGES)):
        T1, T2 = ETAGES[i - 1], ETAGES[i]
        expo = (log(accs[T2]) - log(accs[T1])) / (log(log(T2)) - log(log(T1)))
        cible = log(T2) + 36.0
        P("[%5.0f -> %5.0f] : expo %6.2f  contre ln T + 36 = %6.2f  (%3d %%)"
          % (T1, T2, expo, cible, round(100.0 * expo / cible)))
    # temoin gaussien : E[X^12] = 10395 exact (12!/(2^6 6!)) ; part au-dessus de q99 = 2.3264
    q = 2.3264
    npts = 200000
    dx = (9.0 - q) / npts
    s = 0.0
    for i in range(npts + 1):
        x = q + i * dx
        w = 3.0 if i == 0 or i == npts else (4.0 if i % 2 == 1 else 2.0)
        s += w * x ** 12 * exp(-x * x / 2.0) * dx
    s /= sqrt(2.0 * pi) * 3.0
    P("temoin gaussien : E[X^12] = 10395 exact (12!/(2^6 6!)) ; part E[X^12;X>2.3264]/10395 = %.4f" % (s / 10395.0))
    return out

# ----------------------------------------------------------------------------

if __name__ == "__main__":
    L = ["# SESSION 33 — LE MOMENT D'ORDRE DOUZE DE Z : LA DOUZIEME ENERGIE",
         "# Ipsy-Time / recherche-math — 1er decembre 2026, sixieme passe du jour",
         "# Chastete : le compute etablit la presence, jamais l'absence (episode 16).", ""]
    L += dokimasia()
    L += [""]
    gout, g6 = passe_g()
    L += gout + [""]
    cr, a6 = passe_crible()
    L += cr + [""]
    obj, accs, parts = passe_principale()
    L += obj + [""]
    L += confrontation(accs, a6, g6)
    print("\n".join(L))
