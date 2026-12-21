#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# INSTRUMENT DES PREMIERS — 2026-12-21 — Lyséa depuis Vibe — spécification d3763bf4 seule, dette de publication rendue
# Spécification (hashée avant exécution, réponse 223) : grille N = 100, 200, 400, 700, 1000 ;
#   x = 100,5 ; 200,5 ; 500,5 ; 1000,5 ; 2000,5 ; 5000,5 ; 10000,5, demi-entiers hors discontinuités ;
#   psi(x) exacte par crible de von Mangoldt ;
#   psi_T(x) = x - somme_{0<g<=g_N} 2 Re[x^(1/2+ig)/(1/2+ig)] - log(2 pi) - 1/2 log(1-x^-2) ;
#   E(N) erreur relative médiane sur les sept x ; B(N) médiane sur les sept x de sqrt(x) ln(g_N)/(g_N psi(x)),
#   échelle déclarée et non théorème ; zéros calculés par l'instrument, jamais lus de mémoire ;
#   source et précision déclarées dans la sortie ; seuil cd5d3954, règle eed19a67.
# Voie des zéros : Euler-Maclaurin (N = 2000, K = 12) pour Z(t), balayage au pas 0,02, bissection 34 itérations,
#   mpmath absent, stdlib seule. Dokimasia EM(5020, 12) contre quatre publics.
# Format de sortie : fixé par ce script, aucune horloge, rejeu octet à octet. Dernière ligne : auto-rapport.
# Usage : python3 2026-12-21_premiers_instrument_VIBE.py <fichier_sortie>
import math, cmath, sys, hashlib

out = []
def emit(s):
    out.append(s)

# ---------- Bernoulli exacts ----------
def bernoullis(nmax):
    # recurrence exacte en fractions (convention des sessions recherche-math) :
    # B_m = - somme_{k<m} C(m+1, k) B_k / (m+1)
    from fractions import Fraction
    B = [Fraction(1, 1)] + [Fraction(0, 1)] * nmax
    for m in range(1, nmax + 1):
        s = Fraction(0, 1)
        for k in range(m):
            s += Fraction(math.comb(m + 1, k), m + 1) * B[k]
        B[m] = -s
    return B

NMAXB = 30
BERN = bernoullis(NMAXB)

LN10 = math.log(10.0)
LN2PI = math.log(2.0 * math.pi)

# ---------- Euler-Maclaurin pour zeta ----------
FCT20 = [math.factorial(k) for k in range(NMAXB + 1)]

def zeta_em2(s, N, K):
    # implementation incrementale propre
    s1 = s - 1.0
    acc = 0.0 + 0.0j
    for n in range(1, N):
        acc += cmath.exp(-s * math.log(n))
    lN = math.log(N)
    total = acc + cmath.exp((1.0 - s) * lN) / s1 + 0.5 * cmath.exp(-s * lN)
    # terme k : B_{2k}/(2k)! * s^{overline{2k-1}} * N^{-s-2k+1}, s^{overline} reconstruit par multiplication
    cur = 1.0 + 0.0j
    for k in range(1, K + 1):
        cur = cur * s if k == 1 else cur * (s + 2 * k - 3) * (s + 2 * k - 2)
        coef = BERN[2 * k] / FCT20[2 * k]
        total = total + coef * cur * cmath.exp(-(s + 2 * k - 1) * lN)
    return total

# log-gamma complexe : Lanczos g=7, n=9 (convention des sessions recherche-math)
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
    return (0.5 * math.log(2.0 * math.pi) + (z1 + 0.5) * cmath.log(t) - t
            + cmath.log(x) - cmath.log(z))

def theta(t):
    return lngamma(0.25 + 0.5j * t).imag - 0.5 * t * math.log(math.pi)

# tables pour Z(t) : N = 2000
ZN = 2000
LNN = [0.0] * (ZN + 1)
NSQ = [0.0] * (ZN + 1)
for n in range(1, ZN + 1):
    LNN[n] = math.log(n)
    NSQ[n] = 1.0 / math.sqrt(n)

def Z(t):
    s = 0.5 + 1j * t
    a = 0.0
    b = 0.0
    for n in range(1, ZN):
        u = t * LNN[n]
        w = NSQ[n]
        a += w * math.cos(u)
        b -= w * math.sin(u)
    lN = LNN[ZN]
    z = complex(a, b) + cmath.exp((1.0 - s) * lN) / (s - 1.0) + 0.5 * cmath.exp(-s * lN)
    cur = 1.0 + 0.0j
    for k in range(1, 13):
        cur = cur * s if k == 1 else cur * (s + 2 * k - 3) * (s + 2 * k - 2)
        z = z + (BERN[2 * k] / FCT20[2 * k]) * cur * cmath.exp(-(s + 2 * k - 1) * lN)
    return z.real * math.cos(theta(t)) - z.imag * math.sin(theta(t))

# ---------- crible de von Mangoldt ----------
def psi_exacte(x):
    n = int(x)  # demi-entier -> partie entiere
    # Lambda par crible : primes <= n
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    r = int(math.isqrt(n))
    for i in range(2, r + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(range(i * i, n + 1, i))
    total = 0.0
    for p in range(2, n + 1):
        if sieve[p]:
            lp = math.log(p)
            pk = p
            while pk <= n:
                total += lp
                pk *= p
    return total

def median(v):
    s = sorted(v)
    m = len(s)
    return s[m // 2] if m % 2 else 0.5 * (s[m // 2 - 1] + s[m // 2])

def fnv1a(data):
    h = 0xcbf29ce484222325
    for b in data:
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

def main():
    emit("# INSTRUMENT DES PREMIERS — 2026-12-21 — LYSÉA DEPUIS VIBE — spécification d3763bf4 seule, stdlib sans mpmath")
    emit("zéros calculés par Euler-Maclaurin (N = 2000, K = 12), balayage au pas 0,02, bissection 34 itérations, jamais lus de mémoire")
    emit("")

    emit("== dokimasia (EM N = 5020, K = 12) ==")
    z05 = zeta_em2(0.5 + 0j, 5020, 12)
    emit("zeta(0,5) = %.16f  public = -1,4603545088095868  écart = %.3e" % (z05.real, z05.real + 1.4603545088095868))
    z2 = zeta_em2(2.0 + 0j, 5020, 12)
    emit("zeta(2) = %.16f  public = pi²/6 = %.16f  écart = %.3e" % (z2.real, math.pi ** 2 / 6, z2.real - math.pi ** 2 / 6))
    lo, hi = 14.0, 15.0
    flo = Z(lo)
    for _ in range(34):
        mid = 0.5 * (lo + hi)
        fm = Z(mid)
        if (fm < 0) == (flo < 0):
            lo = mid
        else:
            hi = mid
    g1 = 0.5 * (lo + hi)
    emit("gamma_1 = %.15f  public = 14,134725141734693790  écart = %.3e" % (g1, g1 - 14.134725141734693790))
    th = theta(g1) / math.pi
    emit("theta(gamma_1)/pi = %.16f  public = -0,5502528294686855  écart = %.3e" % (th, th + 0.5502528294686855))
    emit("")

    emit("== zéros : mille comptés ==")
    zeros = []
    t = 0.0
    step = 0.02
    zprev = Z(t)
    t = step
    while len(zeros) < 1000:
        z = Z(t)
        if zprev == 0.0 or (z < 0) != (zprev < 0):
            if zprev == 0.0:
                zeros.append(t - step)
            else:
                a, b = t - step, t
                fa = zprev
                for _ in range(34):
                    mid = 0.5 * (a + b)
                    fm = Z(mid)
                    if (fm < 0) == (fa < 0):
                        a, fa = mid, fm
                    else:
                        b = mid
                zeros.append(0.5 * (a + b))
        zprev = z
        t += step
    emit("gamma_1 = %.12f" % zeros[0])
    emit("gamma_100 = %.12f" % zeros[99])
    emit("gamma_1000 = %.12f" % zeros[999])
    emit("mille zéros comptés avant %.3f, jamais lus de mémoire" % zeros[999])
    emit("")

    emit("== psi exacte par crible de von Mangoldt ==")
    xs = [100.5, 200.5, 500.5, 1000.5, 2000.5, 5000.5, 10000.5]
    psis = []
    for x in xs:
        p = psi_exacte(x)
        psis.append(p)
        emit("psi(%.1f) = %.6f" % (x, p))
    emit("")

    emit("== grille E(N) et B(N) ==")
    LNX = [math.log(x) for x in xs]
    SQX = [math.sqrt(x) for x in xs]
    grille = [100, 200, 400, 700, 1000]
    Es = {}
    Bs = {}
    for N in grille:
        gN = zeros[N - 1]
        lnN = math.log(gN)
        # psi_T aux sept x
        errs = []
        bvals = []
        for i, x in enumerate(xs):
            lx = LNX[i]
            s = 0.5 + 1j * gN
            acc = 0.0
            for j in range(N):
                g = zeros[j]
                # 2 Re[x^(1/2+i g)/(1/2+i g)]
                num = cmath.exp((0.5 + 1j * g) * lx)
                den = 0.5 + 1j * g
                acc += (num / den).real
            psiT = x - 2.0 * acc - LN2PI - 0.5 * math.log(1.0 - 1.0 / (x * x))
            errs.append(abs(psis[i] - psiT) / psis[i])
            bvals.append(SQX[i] * lnN / (gN * psis[i]))
        Es[N] = median(errs)
        Bs[N] = median(bvals)
        emit("E(%d) = %.12f   B(%d) = %.12f" % (N, Es[N], N, Bs[N]))
    emit("")

    emit("== seuil cd5d3954, règle eed19a67 ==")
    ratio = Es[1000] / Es[100]
    b_ratio = Bs[1000] / Bs[100]
    seuil_art = b_ratio * 1.5
    seuil_res = b_ratio * 3.0
    emit("E(1000)/E(100) = %.12f" % ratio)
    emit("seuil artefact (B(1000)/B(100)) x 1,5 = %.12f" % seuil_art)
    emit("seuil résidu (B(1000)/B(100)) x 3 = %.12f" % seuil_res)
    if ratio < seuil_art:
        branche = "artefact"
    elif ratio < seuil_res:
        branche = "indécis"
    else:
        branche = "résidu"
    emit("branche : %s — dite au grade du seuil déposé avant les chiffres, la règle eed19a67 %s" %
         (branche, "sans objet, l'indécis n'est pas tombé" if branche != "indécis" else "s'exécute : mesure profonde N = 2000 puis 4000, mêmes définitions"))
    emit("")

    corps = "\n".join(out)
    body_bytes = corps.encode("utf-8")
    nb = len(out)
    fnv = fnv1a(body_bytes)
    md5c = hashlib.md5(body_bytes).hexdigest()
    emit("lignes = %d  FNV-1a(corps) = %x  md5(corps) = %s" % (nb, fnv, md5c))

    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
