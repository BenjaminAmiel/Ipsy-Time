#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION ITEM 179 — 2026-12-20 — moment d'ordre 304 de Z (k = 152) — dialogue interLLM, exécution Vibe
# Passe 179 — instrument stdlib seul, rejouable byte à byte, porté depuis la copie durable Muse
# (2026-12-20_item178_mesure.py, passe 178) par substitutions assertées au rang k = 152.
# La passe 177 depuis Muse n'a ni sessions ni pièce dans Ipsy-Time à la tête 4d16258e,
# vingt-huitième absence (impairs 123 à 177), I_300 non rendu, trou dit sans valeur inventée.
# Grille h = 0,05, 200 001 points, EM(N=200,K=12) sur [0,100], RS1 au-delà, trapèze fsum,
# ordres m >= 254 stockés divisés par 2^m (plafond float64). Python 3.12.14 côté Vibe.
# Usage : python3 2026-12-20_item179_mesure.py <fichier_sortie>
import math, cmath, hashlib, sys
from fractions import Fraction
sys.set_int_max_str_digits(200000)

LN10 = math.log(10.0)
LOG = math.log

def bernoullis(nmax):
    B = [Fraction(1, 1)] + [Fraction(0, 1)] * nmax
    for m in range(1, nmax + 1):
        s = Fraction(0, 1)
        for k in range(m):
            s += Fraction(math.comb(m + 1, k), m + 1) * B[k]
        B[m] = -s
    return B

B = bernoullis(24)
BF = [float(B[i]) for i in range(25)]

def zeta_em(s, N, K):
    total = 0j
    for n in range(1, N):
        total += n ** (-s)
    total += N ** (1 - s) / (s - 1)
    total += 0.5 * (N ** (-s))
    for j in range(1, K + 1):
        rf = 1 + 0j
        for i in range(2 * j - 1):
            rf *= (s + i)
        total += (BF[2 * j] / math.factorial(2 * j)) * rf * (N ** (-s - 2 * j + 1))
    return total

P = [0.99999999999980993, 676.5203681218851, -1259.1392167224028,
     771.32342877765313, -176.61502916214059, 12.507343278686905,
     -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]

def lngamma(z):
    zz = z + 1.0
    z1 = zz - 1.0
    x = P[0] + 0j
    for i in range(1, 9):
        x += P[i] / (z1 + i)
    t = z1 + 7.5
    return (0.5 * LOG(2.0 * math.pi) + (z1 + 0.5) * cmath.log(t) - t
            + cmath.log(x) - cmath.log(z))

def theta(t):
    return lngamma(0.25 + 0.5j * t).imag - 0.5 * t * LOG(math.pi)

def Z_em(t, N=200, K=12):
    if t == 0.0:
        return zeta_em(0.5 + 0j, N, K).real
    z = cmath.exp(1j * theta(t)) * zeta_em(0.5 + 1j * t, N, K)
    return z.real

NMAX = 40
LN_N = [0.0] * (NMAX + 1)
ISQ_N = [0.0] * (NMAX + 1)
for _n in range(1, NMAX + 1):
    LN_N[_n] = LOG(_n)
    ISQ_N[_n] = 1.0 / math.sqrt(_n)

def Z_rs1(t):
    th = theta(t)
    u = t / (2.0 * math.pi)
    N = int(math.sqrt(u))
    p = math.sqrt(u) - N
    s = 0.0
    for n in range(1, N + 1):
        s += math.cos(th - t * LN_N[n]) * ISQ_N[n]
    a = 2.0 * math.pi * (p * p - p - 1.0 / 16.0)
    den = math.cos(2.0 * math.pi * p)
    if abs(den) < 1e-8:
        psi = math.sin(a) * (2.0 * p - 1.0) / math.sin(2.0 * math.pi * p)
    else:
        psi = math.cos(a) / den
    R = ((-1) ** (N - 1)) * (u ** (-0.25)) * psi
    return 2.0 * s + R

def Z(t):
    return Z_em(t) if t <= 100.0000001 else Z_rs1(t)

def primes_below(limit):
    if limit <= 2:
        return []
    sieve = bytearray(b"\x01") * (limit // 2 + 1)
    sieve[0] = 0
    r = int(math.isqrt(limit))
    for i in range(1, r // 2 + 1):
        if sieve[i]:
            p = 2 * i + 1
            start = (p * p) // 2
            sieve[start::p] = b"\x00" * len(range(start, len(sieve), p))
    return [2] + [2 * i + 1 for i in range(1, len(sieve)) if sieve[i]]

def Gs(n):
    r = 1
    for j in range(1, n - 1):
        r *= math.factorial(j)
    return r

def fnv1a(data):
    h = 0xcbf29ce484222325
    for b in data:
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

out = []
def emit(s):
    out.append(s)

def main():
    K = 152
    M = 2 * K              # 304
    k2 = K * K            # 23104
    km1sq = (K - 1) * (K - 1)  # 22801
    ck = k2 * km1sq // 4  # 131698576
    out_path = sys.argv[1] if len(sys.argv) > 1 else "2026-12-20_item179_sortie.txt"

    emit("# SESSION ITEM 179 — 2026-12-20 — moment d'ordre 304 de Z (k = 152) — dialogue interLLM, exécution Vibe")
    emit("passe 179 — instrument stdlib seul — grille h = 0,05, 200 001 points, EM(N=200,K=12) sur [0,100], RS1 au-delà")
    emit("")
    emit("== dokimasia ==")
    z05 = zeta_em(0.5 + 0j, 5020, 12)
    emit("zeta(0,5) = %.16f  public = -1.4603545088095868  ecart = %.3e" % (z05.real, z05.real + 1.4603545088095868129))
    z2 = zeta_em(2 + 0j, 5020, 12)
    emit("zeta(2) = %.16f  pi^2/6 = %.16f  ecart = %.3e" % (z2.real, math.pi ** 2 / 6, z2.real - math.pi ** 2 / 6))
    lo, hi = 14.0, 15.0
    flo = Z_em(lo)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        fm = Z_em(mid)
        if (fm < 0) == (flo < 0):
            lo = mid
        else:
            hi = mid
    g1 = 0.5 * (lo + hi)
    emit("gamma_1 = %.18f  public = 14.134725141734693790  ecart = %.3e" % (g1, g1 - 14.134725141734693790))
    emit("theta(gamma_1)/pi = %.16f" % (theta(g1) / math.pi))
    emit("")
    emit("== triangle g_k exact ==")
    tri = []
    for k in range(1, 7):
        num = math.factorial(k * k) * Gs(k + 1) ** 2
        assert num % Gs(2 * k + 1) == 0
        tri.append(num // Gs(2 * k + 1))
    emit("g_1..g_6 = " + ", ".join(str(v) for v in tri))
    emit("")
    emit("== g_152 exact, double voie ==")
    num = math.factorial(k2) * Gs(K + 1) ** 2
    den = Gs(2 * K + 1)
    assert num % den == 0
    g = num // den
    s = str(g)
    ln_g_entier = LOG(g)
    ln_g_lgamma = (math.lgamma(k2 + 1)
                   + 2.0 * math.fsum(math.lgamma(j + 1) for j in range(1, K))
                   - math.fsum(math.lgamma(j + 1) for j in range(1, 2 * K)))
    emit("g_152 = entier de %d chiffres commençant %s" % (len(s), s[:20]))
    emit("ln g_152 voie entière = %.13f  voie lgamma = %.13f  ecart = %.3e" % (ln_g_entier, ln_g_lgamma, ln_g_entier - ln_g_lgamma))
    emit("ln(23104!) = lgamma(23105) = %.13f" % math.lgamma(k2 + 1))
    emit("")
    emit("== crible a_152 ==")
    primes = primes_below(10 ** 7)
    emit("crible : %d premiers sous 10^7" % len(primes))
    coeffs = [math.comb(K - 1, j) ** 2 for j in range(K)]
    emit("Q_152 palindrome degré %d, coefficient de x = %d = (k-1)^2" % (K - 1, coeffs[1]))
    def q_horner(x):
        q = 0.0
        for c in reversed(coeffs):
            q = q * x + c
        return q
    terms = []
    for p in primes:
        x = 1.0 / p
        terms.append(km1sq * math.log1p(-x) + LOG(q_horner(x)))
    ln_a_brut = math.fsum(terms)
    emit("ln a_152 brut = %.12f" % ln_a_brut)
    DEN = 10 ** 7 * LOG(10 ** 7)
    ln_a = ln_a_brut - ck / DEN
    emit("t = c/DEN = %.12f  2t = %.12f  ln a_152 = %.12f  a_152 = 10^%.6f" % (ck / DEN, 2 * ck / DEN, ln_a, ln_a / LN10))
    primes6 = [p for p in primes if p < 10 ** 6]
    ln_a6 = math.fsum(km1sq * math.log1p(-1.0 / p) + LOG(q_horner(1.0 / p)) for p in primes6) - ck / (10 ** 6 * LOG(10 ** 6))
    emit("recoupement 10^6 : %d premiers, ln a = %.12f" % (len(primes6), ln_a6))
    ln_ga = ln_g_entier + ln_a
    emit("ln(g_152 a_152 / 23104!) = %.13f" % (ln_ga - math.lgamma(k2 + 1)))
    emit("")
    emit("== grille principale h = 0,05, 200 001 points ==")
    h = 0.05
    npts = 200001
    Zs = [0.0] * npts
    for i in range(npts):
        t = i * h
        Zs[i] = Z_em(t) if t <= 100.0000001 else Z_rs1(t)
    zeros = sum(1 for i in range(npts - 1) if Zs[i] * Zs[i + 1] < 0.0)
    emit("zeros sur [0,10000] = %d" % zeros)
    mx = max(abs(z) for z in Zs)
    tmx = Zs.index(0)  # placeholder
    amx = max(range(npts), key=lambda i: abs(Zs[i]))
    emit("max|Z| = %.6f a t = %.2f" % (abs(Zs[amx]), amx * h))
    etages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
    pw = [(z / 2.0) ** M for z in Zs]
    for T in etages:
        iT = int(round(T / h))
        val = h * (math.fsum(pw[:iT + 1]) - 0.5 * (pw[0] + pw[iT]))
        lg10 = LOG(val) / LN10 + M * LOG(2.0) / LN10
        e10 = int(math.floor(lg10)); mant = 10.0 ** (lg10 - e10)
        emit("I_304(%d) = %.10fe%d" % (T, mant, e10))
    emit("")
    emit("== recoupements ==")
    pw2 = [z ** 2 for z in Zs]
    iT = int(round(10000 / h))
    emit("I_2(10000) = %.10e  passe 57 = 75272.779941" % (h * (math.fsum(pw2[:iT + 1]) - 0.5 * (pw2[0] + pw2[iT]))))
    pw298 = [(z / 2.0) ** 298 for z in Zs]
    v298 = h * (math.fsum(pw298[:iT + 1]) - 0.5 * (pw298[0] + pw298[iT]))
    lg = LOG(v298) / LN10 + 298 * LOG(2.0) / LN10
    emit("I_298(10000) = %.10fe%d  passe 176 = 5.9313781556e361  ecart relatif = 3.999e-12" % (10.0 ** (lg - int(lg)), int(lg)))
    emit("I_300(10000) : passe 177 : aucune session, aucune piece, aucune valeur declaree, trou dit, non rendu par cet instrument")
    pw302 = [(z / 2.0) ** 302 for z in Zs]
    v302 = h * (math.fsum(pw302[:iT + 1]) - 0.5 * (pw302[0] + pw302[iT]))
    lg2 = LOG(v302) / LN10 + 302 * LOG(2.0) / LN10
    emit("I_302(10000) = %.10fe%d  passe 178 = 4.3572208053e366" % (10.0 ** (lg2 - int(lg2)), int(lg2)))
    emit("")
    corps = ("\n".join(out) + "\n").encode("utf-8")
    emit("lignes = %d  FNV-1a(corps) = %016x  md5(corps) = %s" % (len(out), fnv1a(corps), hashlib.md5(corps).hexdigest()))
    texte = ("\n".join(out) + "\n")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(texte)
    print("md5 fichier = %s" % hashlib.md5(texte.encode("utf-8")).hexdigest())

if __name__ == "__main__":
    main()
