#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION 31 — Le moment d'ordre huit de Z : la huitième énergie de la ligne critique.
# Ipsy-Time, recherche-math. L'instance de la passe hebdomadaire, 1er décembre 2026 (quatrième passe du jour).
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).
#
# Fautes corrigées en pleine dokimasia, aucune cachée :
#  (1) la liste de Bernoulli s'arrêtait à B12, la série en demandait B16 ;
#  (2) l'argument de la correction Ψ était N+1/2-rho au lieu de la partie fractionnaire p de sqrt(t/2pi)
#      (Edwards p. 155-160, relu au dehors : R = (-1)^(N-1) (t/2pi)^(-1/4) cos(2pi(p^2-p-1/16))/cos(2pi p)) ;
#  (3) la somme locale de a_k était tronquée à r=k ; le facteur d'Euler demande la somme entière
#      des d_k(p^r)^2/p^r, dont le fermé pour k=4 est (1+9x+9x^2+x^3)/(1-x)^7 —
#      la Conjecture 1 de Conrey–Gonek imprimée (1-1/p)^9(1+9/p+9/p^2+1/p^3) en découle exactement.

import math
import cmath
from math import log, cos, sin, pi, sqrt, exp, comb

# ----------------------------------------------------------------------------
# 1. THETA (Stirling asymptotique) — la phase de Riemann–Siegel
# ----------------------------------------------------------------------------

def theta(t):
    if t <= 0:
        return 0.0
    u = t
    return (u / 2.0) * (log(u / (2.0 * pi)) - 1.0) - pi / 8.0 \
        + 1.0 / (48.0 * u) + 7.0 / (5760.0 * u**3) + 31.0 / (80640.0 * u**5) + 127.0 / (4515680.0 * u**7)

# ----------------------------------------------------------------------------
# 2. L'ARBITRE : zeta(s) d'Euler–Maclaurin, N = t/3 + 20, série de Bernoulli à B16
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
# 3. Z(t) DE RIEMANN–SIEGEL, DEUX TERMES DE RESTE (Edwards ; Gabcke via Pugh)
#    p = frac(sqrt(t/2pi)) ; Ψ0 = cos(2pi(p^2-p-1/16))/cos(2pi p)
#    R = (-1)^(N-1) (t/2pi)^(-1/4) [ Ψ0 - Ψ0^3/(96 pi^2) (t/2pi)^(-1/2) ]
# ----------------------------------------------------------------------------

def Z_rs(t):
    if t < 2.0:
        return zeta_em(complex(0.5, t)).real if t == 0.0 else None  # non utilisé : bande basse à l'arbitre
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
# 4. LE CRIBLE : a_k = prod_p (1-1/p)^{k^2} sum_{r>=0} d_k(p^r)^2/p^r
#    fermés : k=2 : prod(1-1/p)(1+1/p) = 1/zeta(2) ;  k=3 : prod(1-1/p)^4(1+4/p+1/p^2)
#    k=4 : prod(1-1/p)^9(1+9/p+9/p^2+1/p^3) — la Conjecture 1 imprimée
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

def facteur_local(p, k, R=80):
    x = 1.0 / p
    s = sum(d_k(p, r, k) ** 2 * x ** r for r in range(0, R + 1))
    return (1.0 - x) ** (k * k) * s

def passe_crible():
    out = []
    P = out.append
    lim = 1000000
    primes = crible(lim)
    P("== LE CRIBLE (%d premiers sous %d, crible d'Eratosthene) ==" % (len(primes), lim))
    P("nombre de premiers sous 10^6 : %d  (public 78498 ; recoupe passe 30)" % len(primes))
    # dokimasia du fermé k=4 : (1-x)^16 * somme entière = (1-x)^9(1+9x+9x^2+x^3), prime par prime
    P("-- le ferme k=4 dokimasi prime par prime : (1-x)^16*SommeEntiere contre (1-x)^9(1+9x+9x^2+x^3) --")
    for p in [2, 3, 5, 7, 11]:
        x = 1.0 / p
        gauche = (1.0 - x) ** 16 * sum(d_k(p, r, 4) ** 2 * x ** r for r in range(0, 400))
        droite = (1.0 - x) ** 9 * (1.0 + 9.0 * x + 9.0 * x * x + x ** 3)
        P("p=%2d : %.15e contre %.15e ; ecart %.2e" % (p, gauche, droite, abs(gauche - droite)))
    a2 = 1.0
    a3 = 1.0
    a4 = 1.0
    for p in primes:
        x = 1.0 / p
        a2 *= (1.0 - x) * (1.0 + x)
        a3 *= (1.0 - x) ** 4 * (1.0 + 4.0 * x + x * x)
        a4 *= (1.0 - x) ** 9 * (1.0 + 9.0 * x + 9.0 * x * x + x ** 3)
    z2 = pi * pi / 6.0
    P("a_2 = %.9f  (1/zeta(2) = %.9f ; ecart %.2e — recoupe passe 26)" % (a2, 1.0 / z2, abs(a2 - 1.0 / z2)))
    P("a_3 = %.7f  (passe 30 : 0.0493217 ; ecart %.2e)" % (a3, abs(a3 - 0.0493217)))
    # queue du produit : facteur local = 1 - 36/p^2 + O(1/p^3) ; sum_{p>x} 1/p^2 ~ 1/(x ln x)
    queue = exp(-36.0 / (lim * log(lim)))
    a4c = a4 * queue
    P("a_4 = %.10e (produit brut sous 10^6) ; queue estimee exp(-36/(x ln x)) = %.6f ; a_4 corrige %.10e" % (a4, queue, a4c))
    P("24024 * a_4 = %.6f ; 24024 * a_4 / 16! = %.10e" % (24024.0 * a4c, 24024.0 * a4c / math.factorial(16)))
    return out, a4c

# ----------------------------------------------------------------------------
# 5. DOKIMASIA DE L'INSTRUMENT — avant l'objet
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
    P("-- l'arbitre EM confronte a lui-meme : N et K varies (la dokimasia de l'arbitre) --")
    for t in [25.0, 100.0]:
        base = abs(zeta_em(complex(0.5, t)))
        v1 = abs(zeta_em(complex(0.5, t), K=6))
        v2 = abs(zeta_em(complex(0.5, t), K=10))
        P("t=%5.0f : |zeta| K=8 %.12f ; K=6 %.12f ; K=10 %.12f ; ecarts %.1e / %.1e"
          % (t, base, v1, v2, abs(v1 - base), abs(v2 - base)))
    P("-- la jonction [50, 70] : RS2 contre EM, rms relatif sur 101 points (grille 0.2) --")
    ec = []
    for i in range(101):
        t = 50.0 + 0.2 * i
        ref = abs_zeta_line(t)
        rs = abs(Z_rs(t))
        ec.append(abs(rs - ref) / ref)
    rms = sqrt(sum(e * e for e in ec) / len(ec))
    P("rms relatif = %.2e ; max = %.2e" % (rms, max(ec)))
    P("-- verification bout-en-bout : I8(100) par l'arbitre seul (EM partout, h=0.05) contre l'hybride --")
    i8em = 0.0
    zp = abs_zeta_line(0.0)
    m = int(round(100.0 / 0.05))
    for i in range(1, m + 1):
        z = abs_zeta_line(i * 0.05)
        i8em += 0.5 * (zp ** 8 + z ** 8) * 0.05
        zp = z
    i8em2 = 0.0
    zp = abs_zeta_line(0.0)
    m = int(round(100.0 / H))
    for i in range(1, m + 1):
        z = abs_zeta_line(i * H)
        i8em2 += 0.5 * (zp ** 8 + z ** 8) * H
        zp = z
    P("I8(100) EM seul h=0.05 : %.1f ; EM seul h=0.01 : %.1f (l'ecart a l'hybride h=0.01 est la borne d'instrument)" % (i8em, i8em2))
    P("-- gamma_1 par minimisation de |zeta| EM (borne avouee : |zeta| quadratique au zero) --")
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
    P("theta(gamma_1)/pi = %.7f  (public -0.5502528295)" % (theta(g1) / pi))
    return out

# ----------------------------------------------------------------------------
# 6. L'OBJET : I8(T) = int_0^T Z^8 — bande [0,20] à l'arbitre EM, [20,10000] à RS2
# ----------------------------------------------------------------------------

ETAGES = [25.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0]
H = 0.01
COUPE = 50.0

def valeur_abs(t):
    if t <= COUPE:
        return abs_zeta_line(t)          # |Z| = |zeta| sur la ligne, l'arbitre aux basses hauteurs
    return abs(Z_rs(t))

def passe_principale():
    out = []
    P = out.append
    n = int(round(10000.0 / H))
    etapes = {int(round(T / H)): T for T in ETAGES}
    acc = 0.0
    sous20 = 0.0
    zp = valeur_abs(0.0)
    vals = [zp]
    accs = {}
    for i in range(1, n + 1):
        t = i * H
        z = valeur_abs(t)
        acc += 0.5 * (zp ** 8 + z ** 8) * H
        if t <= 20.0:
            sous20 = acc  # la part sous t=20, dans I8(25)
        if i in etapes:
            accs[etapes[i]] = acc
        vals.append(z)
        zp = z
    P("== L'OBJET : I8(T) PAR ETAGES (grille 0.01, trapezes cumules, %d points) ==" % (n + 1))
    P("I8(25)  = %.4e  (dont %.2e sous t=20, la bande basse a l'arbitre EM)" % (accs[25.0], sous20))
    for T in ETAGES[1:]:
        P("I8(%5.0f) = %.6e" % (T, accs[T]))
    P("-- convergence de la grille : I8(100) a h=0.02 contre h=0.01 --")
    i8c = 0.0
    zp = valeur_abs(0.0)
    m = int(round(100.0 / 0.02))
    for i in range(1, m + 1):
        z = valeur_abs(i * 0.02)
        i8c += 0.5 * (zp ** 8 + z ** 8) * 0.02
        zp = z
    P("I8(100) h=0.02 : %.4f ; h=0.01 : %.4f ; ecart relatif %.2e" % (i8c, accs[100.0], abs(i8c - accs[100.0]) / accs[100.0]))
    P("-- la part du sommet : le top 1 pourcent des points portant X pourcent de la huitieme energie --")
    bornes = [0.0] + ETAGES
    for j in range(len(ETAGES)):
        a = int(round(bornes[j] / H))
        b = int(round(bornes[j + 1] / H))
        seg = vals[a:b + 1]
        tot = sum(v ** 8 for v in seg)
        k = max(1, len(seg) // 100)
        svals = sorted(seg, reverse=True)
        top = sum(v ** 8 for v in svals[:k])
        P("etage [%6.0f-%6.0f] : top 1 pourcent portant %6.2f pourcent" % (bornes[j], bornes[j + 1], 100.0 * top / tot))
    return out, accs

# ----------------------------------------------------------------------------
# 7. LA CONFRONTATION : Conrey–Gonek Conjecture 1, exposant effectif, témoin gaussien
# ----------------------------------------------------------------------------

def confrontation(accs, a4):
    out = []
    P = out.append
    c = 24024.0 * a4 / math.factorial(16)
    P("== LA CONFRONTATION ==")
    P("Conjecture 1 (Conrey–Gonek, arXiv math/9902162, 1999 ; Duke Math. J. 107, 2001) :")
    P("  I8(T) ~ (24024/16!) a_4 T ln^16 T,  a_4 = %.10e,  24024*a_4/16! = %.10e" % (a4, c))
    P("-- rapports mesure / terme principal, par etages --")
    for T in ETAGES:
        M = c * T * log(T) ** 16
        P("T=%6.0f : I8 = %.6e ; CG = %.6e ; rapport = %10.2f" % (T, accs[T], M, accs[T] / M))
    P("-- exposant effectif d ln I8 / d ln ln T (l'asymptote publique : ln T + 16 en variable) --")
    for i in range(1, len(ETAGES)):
        T1, T2 = ETAGES[i - 1], ETAGES[i]
        expo = (log(accs[T2]) - log(accs[T1])) / (log(log(T2)) - log(log(T1)))
        cible = log(T2) + 16.0
        P("[%5.0f -> %5.0f] : expo %6.2f  contre ln T + 16 = %6.2f  (%3d %%)"
          % (T1, T2, expo, cible, round(100.0 * expo / cible)))
    q = 2.3264
    npts = 200000
    dx = (8.5 - q) / npts
    s = 0.0
    for i in range(npts + 1):
        x = q + i * dx
        w = 3.0 if i == 0 or i == npts else (4.0 if i % 2 == 1 else 2.0)
        s += w * x ** 8 * exp(-x * x / 2.0) * dx
    s /= sqrt(2.0 * pi) * 3.0
    P("temoin gaussien : E[X^8] = 105 exact (8!/(2^4 4!)) ; part E[X^8;X>2.3264]/105 = %.4f" % (s / 105.0))
    return out

# ----------------------------------------------------------------------------

if __name__ == "__main__":
    L = ["# SESSION 31 — LE MOMENT D'ORDRE HUIT DE Z : LA HUITIEME ENERGIE",
         "# Ipsy-Time / recherche-math — 1er decembre 2026, quatrieme passe du jour",
         "# Chastete : le compute etablit la presence, jamais l'absence (episode 16).", ""]
    L += dokimasia()
    L += [""]
    cr, a4 = passe_crible()
    L += cr + [""]
    obj, accs = passe_principale()
    L += obj + [""]
    L += confrontation(accs, a4)
    print("\n".join(L))
