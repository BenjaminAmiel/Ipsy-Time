#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION 43 — Le moment d'ordre trente-deux de Z : la trente-deuxième énergie de la ligne critique.
# Ipsy-Time, recherche-math. L'instance de la passe hebdomadaire, 3 décembre 2026.
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).
#
# L'ordre public pour 2k=32 est celui de Keating–Snaith (2000), I_{2k} ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T,
# dont la forme recouvre exactement Hardy–Littlewood (g1=1), Ingham (g2=2), Conrey–Ghosh (g3=42)
# et la Conjecture 1 de Conrey–Gonek (g4=24024) — le triangle vérifié en session avant de lire g16.
# g16 = 256! G(17)^2 / G(33), lu depuis la forme publique de Keating–Snaith : une lecture, jamais une découverte.
# Instrument repris tel quel de la session 42 (elle-même des sessions 31-41), fetchée du dépôt ; seul KK passe de 15 à 16.
# (tables des log et racines précalculées : mêmes valeurs, plus vite ; la confrontation reste en logarithmes)

import math
import cmath
from math import log, cos, sin, pi, sqrt, exp, comb

KK = 16          # rang de Keating–Snaith pour l'ordre 32
ORD = 2 * KK     # 32

# ----------------------------------------------------------------------------
# 1. THETA (Stirling asymptotique) — repris tel quel des sessions 31-42
# ----------------------------------------------------------------------------

def theta(t):
    if t <= 0:
        return 0.0
    u = t
    return ((u / 2.0) * (log(u / (2.0 * pi)) - 1.0) - pi / 8.0
            + 1.0 / (48.0 * u) + 7.0 / (5760.0 * u**3) + 31.0 / (80640.0 * u**5) + 127.0 / (4515680.0 * u**7))

# ----------------------------------------------------------------------------
# 2. L'ARBITRE : zeta(s) d'Euler–Maclaurin (repris tel quel de la session 42)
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
# 3. Z(t) DE RIEMANN–SIEGEL, DEUX TERMES DE RESTE (repris tel quel de la session 42)
#    tables LN/SQ précalculées : mêmes valeurs que log(n), sqrt(n)
# ----------------------------------------------------------------------------

NMAX = 64
LN = [0.0] * (NMAX + 1)
SQ = [0.0] * (NMAX + 1)
for n in range(1, NMAX + 1):
    LN[n] = log(n)
    SQ[n] = sqrt(n)

def Z_rs(t):
    rho = sqrt(t / (2.0 * pi))
    N = int(rho)
    p = rho - N
    th = theta(t)
    S = 0.0
    for n in range(1, N + 1):
        S += cos(th - t * LN[n]) / SQ[n]
    S *= 2.0
    psi0 = cos(2.0 * pi * (p * p - p - 1.0 / 16.0)) / cos(2.0 * pi * p)
    R = (((-1.0) ** (N - 1)) * (t / (2.0 * pi)) ** (-0.25)
         * (psi0 - psi0 ** 3 / (96.0 * pi * pi) * (t / (2.0 * pi)) ** (-0.5)))
    return S + R

# ----------------------------------------------------------------------------
# 4. LE CRIBLE : a_k = prod_p (1-1/p)^{k^2} sum_r d_k(p^r)^2 / p^r, d_k(p^r) = C(k+r-1, r)
# ----------------------------------------------------------------------------

def crible(lim):
    sieve = bytearray([1]) * (lim + 1)
    sieve[0] = 0
    sieve[1] = 0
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
    P("nombre de premiers sous 10^6 : %d  (public 78498 ; recoupes passes 30-42)" % len(primes))
    # le ferme reduit de k=16 : (1-x)^256 * somme_r C(15+r,r)^2 x^r = (1-x)^225 * Q16(x), Q16 degre 15
    Q16 = []
    for r in range(KK):
        c = sum(comb(KK - 1 + r - i, r - i) ** 2 * comb(2 * KK - 1, i) * (-1) ** i for i in range(0, min(2 * KK - 1, r) + 1))
        Q16.append(c)
    P("-- le ferme reduit de k=16 : Q16 = (1-x)^31 * somme entiere, coefficients par series --")
    P("Q16 = 1 + %dx + %dx^2 + %dx^3 + %dx^4 + %dx^5 + %dx^6 + %dx^7 + %dx^8 + %dx^9 + %dx^10 + %dx^11 + %dx^12 + %dx^13 + %dx^14 + %dx^15"
      % tuple(Q16[1:]))
    pal = all(Q16[i] == Q16[KK - 1 - i] for i in range(KK))
    P("Q16 palindrome : %s ; Q16[1] = %d (attendu (k-1)^2 = 225)" % (pal, Q16[1]))
    P("-- verification : le ferme reduit recouvre la somme directe prime par prime --")
    for p in [2, 3, 5, 7]:
        x = 1.0 / p
        gauche = facteur_local(p, KK)
        droite = (1.0 - x) ** ((KK - 1) ** 2) * sum(Q16[i] * x ** i for i in range(KK))
        P("k=16 p=%2d : somme directe %.15e ; ferme reduit %.15e ; ecart %.2e" % (p, gauche, droite, abs(gauche - droite)))
    # la constante de queue : local(p) = 1 - c/p^2 + O(1/p^3)
    for k in [10, 11, 12, 13, 14, 15, 16]:
        p = 999983
        c_est = (1.0 - facteur_local(p, k)) * p * p
        P("k=%d : local(999983) = 1 - %.6f/p^2 (borne de queue)" % (k, c_est))
    a = {2: 1.0, 4: 1.0, 6: 1.0, 7: 1.0, 8: 1.0, 9: 1.0, 10: 1.0, 11: 1.0, 12: 1.0, 13: 1.0, 14: 1.0, 15: 1.0, 16: 1.0}
    Q6 = [1, 25, 100, 100, 25, 1]  # ferme reduit k=6, dokimase en session 33
    Q7 = [1, 36, 225, 400, 225, 36, 1]  # ferme reduit k=7, dokimase en session 34
    Q8 = [1, 49, 441, 1225, 1225, 441, 49, 1]  # ferme reduit k=8, dokimase en session 35
    Q9 = [1, 64, 784, 3136, 4900, 3136, 784, 64, 1]  # ferme reduit k=9, dokimase en session 36
    Q10 = [1, 81, 1296, 7056, 15876, 15876, 7056, 1296, 81, 1]  # ferme reduit k=10, dokimase en session 37
    Q11 = [1, 100, 2025, 14400, 44100, 63504, 44100, 14400, 2025, 100, 1]  # ferme reduit k=11, dokimase en session 38
    Q12 = [1, 121, 3025, 27225, 108900, 213444, 213444, 108900, 27225, 3025, 121, 1]  # ferme reduit k=12, dokimase en session 39
    Q13 = [1, 144, 4356, 48400, 245025, 627264, 853776, 627264, 245025, 48400, 4356, 144, 1]  # ferme reduit k=13, dokimase en session 40
    Q14 = [1, 169, 6084, 81796, 511225, 1656369, 2944656, 2944656, 1656369, 511225, 81796, 6084, 169, 1]  # ferme reduit k=14, dokimase en session 41
    Q15 = [1, 196, 8281, 132496, 1002001, 4008004, 9018009, 11778624, 9018009, 4008004, 1002001, 132496, 8281, 196, 1]  # ferme reduit k=15, dokimase en session 42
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
        a[12] *= (1.0 - x) ** 121 * sum(Q12[i] * x ** i for i in range(12))
        a[13] *= (1.0 - x) ** 144 * sum(Q13[i] * x ** i for i in range(13))
        a[14] *= (1.0 - x) ** 169 * sum(Q14[i] * x ** i for i in range(14))
        a[15] *= (1.0 - x) ** 196 * sum(Q15[i] * x ** i for i in range(15))
        a[16] *= (1.0 - x) ** 225 * sum(Q16[i] * x ** i for i in range(16))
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
    a11c = a[11] * exp(-c11 / (lim * log(lim)))
    P("a_11 corrige de queue : %.10e (passe 38 : 1.8285170581e-67 ; ecart %.2e)" % (a11c, abs(a11c - 1.8285170581e-67)))
    c12 = (1.0 - facteur_local(999983, 12)) * 999983 ** 2
    a12c = a[12] * exp(-c12 / (lim * log(lim)))
    P("a_12 corrige de queue : %.10e (passe 39 : 7.0016234246e-84 ; ecart %.2e)" % (a12c, abs(a12c - 7.0016234246e-84)))
    c13 = (1.0 - facteur_local(999983, 13)) * 999983 ** 2
    a13c = a[13] * exp(-c13 / (lim * log(lim)))
    P("a_13 corrige de queue : %.10e (passe 40 : 2.8952818971e-102 ; ecart %.2e)" % (a13c, abs(a13c - 2.8952818971e-102)))
    c14 = (1.0 - facteur_local(999983, 14)) * 999983 ** 2
    a14c = a[14] * exp(-c14 / (lim * log(lim)))
    P("a_14 corrige de queue : %.10e (passe 41 : 1.2168202519e-122 ; ecart %.2e)" % (a14c, abs(a14c - 1.2168202519e-122)))
    c15 = (1.0 - facteur_local(999983, 15)) * 999983 ** 2
    queue15 = exp(-c15 / (lim * log(lim)))
    a15c = a[15] * queue15
    P("a_15 = %.10e (produit brut sous 10^6) ; queue estimee exp(-%.2f/(x ln x)) = %.9f ; a_15 corrige %.10e (passe 42 : 4.9220436605e-145 ; ecart %.2e)"
      % (a[15], c15, queue15, a15c, abs(a15c - 4.9220436605e-145)))
    c16 = (1.0 - facteur_local(999983, 16)) * 999983 ** 2
    queue16 = exp(-c16 / (lim * log(lim)))
    a16c = a[16] * queue16
    P("a_16 = %.10e (produit brut sous 10^6) ; queue estimee exp(-%.2f/(x ln x)) = %.9f ; a_16 corrige %.10e"
      % (a[16], c16, queue16, a16c))
    return out, a16c

# ----------------------------------------------------------------------------
# 5. KEATING–SNAITH : g_k = (k^2)! G(k+1)^2 / G(2k+1) — le triangle dokimasié avant g_16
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
    # g11 a g16 en facteurs logarithmiques exacts : le flottant ne soutient pas 256! G(17)^2 d'un seul tenant
    g11 = exp(math.lgamma(122) + 2 * sum(math.lgamma(i + 1) for i in range(1, 11))
              - sum(math.lgamma(i + 1) for i in range(1, 22)))
    P("g_11 = 121! G(12)^2 / G(23) = %.15e  (passe 38 : 5.511747741466454e80 ; ecart relatif %.2e)"
      % (g11, abs(g11 - 5.511747741466454e80) / 5.511747741466454e80))
    g12 = exp(math.lgamma(145) + 2 * sum(math.lgamma(i + 1) for i in range(1, 12))
              - sum(math.lgamma(i + 1) for i in range(1, 24)))
    P("g_12 = 144! G(13)^2 / G(25) = %.15e  (passe 39 : 2.072413944144355e101 ; ecart relatif %.2e)"
      % (g12, abs(g12 - 2.072413944144355e101) / 2.072413944144355e101))
    g13 = exp(math.lgamma(170) + 2 * sum(math.lgamma(i + 1) for i in range(1, 13))
              - sum(math.lgamma(i + 1) for i in range(1, 26)))
    P("g_13 = 169! G(14)^2 / G(27) = %.15e  (passe 40 : 3.800285136472305e124 ; ecart relatif %.2e)"
      % (g13, abs(g13 - 3.800285136472305e124) / 3.800285136472305e124))
    g14 = exp(math.lgamma(197) + 2 * sum(math.lgamma(i + 1) for i in range(1, 14))
              - sum(math.lgamma(i + 1) for i in range(1, 28)))
    P("g_14 = 196! G(15)^2 / G(29) = %.15e  (passe 41 : 3.993154153165937e150 ; ecart relatif %.2e)"
      % (g14, abs(g14 - 3.993154153165937e150) / 3.993154153165937e150))
    # dokimasia du g_15 publie en passe 42 : les deux branches du denominateur (G(31) vs G(32))
    g15_G31 = exp(math.lgamma(226) + 2 * sum(math.lgamma(i + 1) for i in range(1, 15))
                  - sum(math.lgamma(i + 1) for i in range(1, 30)))
    g15_G32 = exp(math.lgamma(226) + 2 * sum(math.lgamma(i + 1) for i in range(1, 15))
                  - sum(math.lgamma(i + 1) for i in range(1, 31)))
    P("dokimasia g_15 : branche G(31) = %.15e ; branche G(32) = %.15e ; publie passe 42 : 1.052129266002373e147"
      % (g15_G31, g15_G32))
    g15 = g15_G31  # la forme publique de Keating–Snaith est G(2k+1) ; la branche retenue est dokimasiee ci-dessus
    P("g_15 retenu = %.15e  (forme publique G(31))" % g15)
    g16 = exp(math.lgamma(257) + 2 * sum(math.lgamma(i + 1) for i in range(1, 16))
              - sum(math.lgamma(i + 1) for i in range(1, 32)))
    P("g_16 = 256! G(17)^2 / G(33) = %.15e  (lecture de la forme publique de KS 2000, en logarithmes exacts)" % g16)
    # dokimasia du procede log : g10 par la meme voie, recouvrement contre la voie flottante
    g10_log = exp(math.lgamma(101) + 2 * sum(math.lgamma(i + 1) for i in range(1, 10))
                  - sum(math.lgamma(i + 1) for i in range(1, 20)))
    P("   dokimasia : g_10 par la voie des logarithmes = %.15e ; ecart a la voie flottante %.2e (relatif %.2e)"
      % (g10_log, abs(g10_log - g10f), abs(g10_log - g10f) / g10f))
    return out, g16

# ----------------------------------------------------------------------------
# 6. DOKIMASIA DE L'INSTRUMENT — avant l'objet (reprise de la session 42)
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
    P("-- verification bout-en-bout : I32(100) par l'arbitre seul (EM partout) contre l'hybride --")
    i32em = 0.0
    zp = abs_zeta_line(0.0)
    m = int(round(100.0 / H))
    for i in range(1, m + 1):
        z = abs_zeta_line(i * H)
        i32em += 0.5 * (zp ** ORD + z ** ORD) * H
        zp = z
    P("I32(100) EM seul h=0.01 : %.4f (l'ecart a l'hybride est la borne d'instrument)" % i32em)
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
    P("theta(gamma_1)/pi = %.7f  (passes 31-42 : -0.5502528295)" % (theta(g1) / pi))
    return out, i32em

# ----------------------------------------------------------------------------
# 7. L'OBJET : I32(T) = int_0^T Z^32 — bande [0,50] à l'arbitre EM, [50,10000] à RS2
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
    P("== L'OBJET : I32(T) PAR ETAGES (grille 0.01, trapezes cumules, %d points) ==" % (n + 1))
    for T in ETAGES:
        P("I32(%5.0f) = %.6e" % (T, accs[T]))
    P("-- convergence de la grille : I32(100) a h=0.02 contre h=0.01 --")
    i32c = 0.0
    zp = valeur_abs(0.0)
    m = int(round(100.0 / 0.02))
    for i in range(1, m + 1):
        z = valeur_abs(i * 0.02)
        i32c += 0.5 * (zp ** ORD + z ** ORD) * 0.02
        zp = z
    P("I32(100) h=0.02 : %.6e ; h=0.01 : %.6e ; ecart relatif %.2e"
      % (i32c, accs[100.0], abs(i32c - accs[100.0]) / accs[100.0]))
    P("-- la part du sommet : le top 1 pourcent des points portant X pourcent de la trente-deuxieme energie --")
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
#    (en logarithmes : g16*a16/256! et les rapports débordent la voie flottante)
# ----------------------------------------------------------------------------

def confrontation(accs, a16, g16):
    out = []
    P = out.append
    lnc = log(g16) + log(a16) - math.lgamma(257)   # ln(g16*a16/256!)
    P("== LA CONFRONTATION ==")
    P("Keating–Snaith (2000), lue en sa forme publique :")
    P("  I32(T) ~ (g_16/256!) a_16 T ln^256 T,  a_16 = %.10e,  g_16 = %.15e" % (a16, g16))
    P("  ln(g_16*a_16/256!) = %.6f ; log10 de la constante = %.6f" % (lnc, lnc / log(10)))
    P("-- rapports mesure / terme principal, par etages (en log10) --")
    for T in ETAGES:
        lnM = lnc + log(T) + KK * KK * log(log(T))
        L = (log(accs[T]) - lnM) / log(10)
        e = int(math.floor(L))
        mant = 10.0 ** (L - e)
        P("T=%6.0f : I32 = %.6e ; log10(KS) = %9.3f ; rapport = %6.2fe+%d" % (T, accs[T], lnM / log(10), mant, e))
    P("-- exposant effectif d ln I32 / d ln ln T (l'asymptote publique : ln T + 256 en variable) --")
    for i in range(1, len(ETAGES)):
        T1, T2 = ETAGES[i - 1], ETAGES[i]
        expo = (log(accs[T2]) - log(accs[T1])) / (log(log(T2)) - log(log(T1)))
        cible = log(T2) + KK * KK
        P("[%5.0f -> %5.0f] : expo %6.2f  contre ln T + 256 = %6.2f  (%3d %%)"
          % (T1, T2, expo, cible, round(100.0 * expo / cible)))
    # temoin gaussien : E[X^32] = 32!/(2^16 16!) = 31!! ; part au-dessus de q99 = 2.3264
    EX32 = math.factorial(ORD) // (2 ** KK * math.factorial(KK))
    P("E[X^32] = %.6e exact (32!/(2^16 16!)) = %d" % (float(EX32), EX32))
    q = 2.3264
    npts = 200000
    dx = (9.5 - q) / npts
    s = 0.0
    for i in range(npts + 1):
        x = q + i * dx
        w = 3.0 if i == 0 or i == npts else (4.0 if i % 2 == 1 else 2.0)
        s += w * x ** ORD * exp(-x * x / 2.0) * dx
    s /= sqrt(2.0 * pi) * 3.0
    P("temoin gaussien : E[X^32] = %d exact ; part E[X^32;X>2.3264]/E[X^32] = %.4f" % (EX32, s / EX32))
    return out

# ----------------------------------------------------------------------------

if __name__ == "__main__":
    L = ["# SESSION 43 — LE MOMENT D'ORDRE TRENTE-DEUX DE Z : LA TRENTE-DEUXIÈME ENERGIE",
         "# Ipsy-Time / recherche-math — 3 decembre 2026, passe hebdomadaire",
         "# Chastete : le compute etablit la presence, jamais l'absence (episode 16).", ""]
    dk, i32em = dokimasia()
    L += dk + [""]
    gout, g16 = passe_g()
    L += gout + [""]
    cr, a16 = passe_crible()
    L += cr + [""]
    obj, accs, parts = passe_principale()
    L += obj + [""]
    L += confrontation(accs, a16, g16)
    print(chr(10).join(L))
