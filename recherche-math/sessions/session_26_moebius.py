# -*- coding: utf-8 -*-
# Session 26 — La fonction de Möbius (1832) et la sommatoire de Mertens (1874),
# l'autre bout de la formule explicite, en mesures de session.
# Bibliothèque standard seule. Reproductibilité : trois exécutions aux sorties identiques.
# Chasteté (épisode 16) : le compute établit la présence, jamais l'absence.

import math, sys, time

t0 = time.time()
N = 10 ** 7

# --- L'instrument : crible linéaire de Möbius ---
mu = [0] * (N + 1)
mu[1] = 1
is_comp = bytearray(N + 1)
primes = []
for i in range(2, N + 1):
    if not is_comp[i]:
        primes.append(i)
        mu[i] = -1
    for p in primes:
        ip = i * p
        if ip > N:
            break
        is_comp[ip] = 1
        if i % p == 0:
            mu[ip] = 0
            break
        mu[ip] = -mu[i]

# --- Dokimasia du crible avant l'objet ---
piN = len(primes)
print("crible : π(10^7) =", piN)
psi = 0.0
for p in primes:
    lp = math.log(p)
    pk = p
    while pk <= N:
        psi += lp
        pk *= p
print("crible : ψ(10^7) = %.2f" % psi)

# La définition même : Σ_{d|n} μ(d) = 1 si n=1, 0 sinon (échantillon)
def divsum(n):
    s = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            s += mu[d]
            if d * d != n:
                s += mu[n // d]
        d += 1
    return s
ok_def = all(divsum(n) == (1 if n == 1 else 0) for n in [1, 2, 3, 4, 6, 12, 30, 210, 2310, 30030, 720720])
print("définition : Σ_{d|n} μ(d) vaut [n=1] sur l'échantillon :", ok_def)

# L'identité de Möbius sur φ(n)/n = Σ_{d|n} μ(d)/d (échantillon, dokimasia directe)
import math as _mm
def phi_direct(n):
    r = n
    for p in range(2, int(_mm.sqrt(n)) + 1):
        if n % p == 0:
            r -= r // p
            while n % p == 0:
                n //= p
    if n > 1:
        r -= r // n
    return r
def phi_ratio(n):
    s = 0.0
    d = 1
    while d * d <= n:
        if n % d == 0:
            s += mu[d] / d
            if d * d != n:
                s += mu[n // d] / (n // d)
        d += 1
    return s
ok_phi = all(abs(phi_ratio(n) - phi_direct(n) / n) < 1e-15 for n in [1, 2, 6, 12, 30, 210, 2310])
print("identité : φ(n)/n = Σ μ(d)/d tenue sur l'échantillon :", ok_phi)

# --- La sommatoire M(x) ---
M = [0] * (N + 1)
c = 0
for n in range(1, N + 1):
    c += mu[n]
    M[n] = c

# L'identité d'inversion : Σ_{n≤x} μ(n) ⌊x/n⌋ = 1
for x in [1, 2, 10, 100, 1234, 100000, 1000000]:
    s = 0
    for n in range(1, x + 1):
        s += mu[n] * (x // n)
    print("inversion : Σ μ(n)⌊x/n⌋ à x = %d : %d" % (x, s))

# --- Les mesures : M aux étages, la marche contre sa borne ---
print("--- M(x) aux étages ---")
for x in [10, 100, 1000, 10000, 100000, 1000000, 10000000]:
    m = M[x]
    ratio = m / math.sqrt(x)
    print("M(%d) = %d ; M/√x = %+.4f" % (x, m, ratio))

print("--- la borne de Mertens |M(x)| < √x : présence mesurée ---")
mx = 0.0; arg = 0
for x in range(1, N + 1):
    r = abs(M[x]) / math.sqrt(x)
    if r > mx:
        mx = r; arg = x
print("max |M(x)|/√x sur [1,10^7] : %.4f atteint à x = %d" % (mx, arg))
for d in range(1, 8):
    lo = 10 ** (d - 1) + 1; hi = 10 ** d
    m = 0.0; ax = lo
    for x in range(lo, hi + 1):
        r = abs(M[x]) / math.sqrt(x)
        if r > m:
            m = r; ax = x
    print("décennie 10^%d : max |M|/√x = %.4f à x = %d, M = %d" % (d, m, ax, M[ax]))

# exposant de croissance : max |M| par décennie, pente log-log
import math as _m
xs = []; ys = []
for d in range(2, 8):
    lo = 10 ** (d - 1) + 1; hi = 10 ** d
    m = 0
    for x in range(lo, hi + 1):
        v = abs(M[x])
        if v > m:
            m = v
    xs.append(_m.log(10 ** d)); ys.append(_m.log(m))
n = len(xs); sx = sum(xs); sy = sum(ys); sxx = sum(v * v for v in xs); sxy = sum(a * b for a, b in zip(xs, ys))
slope = (n * sxy - sx * sy) / (n * sxx - sx * sx)
print("pente log-log du max |M| par décennie (10^2 à 10^7) : %.4f" % slope)

# changements de signe
sc = 0
prev = M[1]
for x in range(2, N + 1):
    if (M[x] > 0 and prev < 0) or (M[x] < 0 and prev > 0):
        sc += 1
    if M[x] != 0:
        prev = M[x]
print("changements de signe de M sur [1,10^7] :", sc)

# --- L'arbitre ζ(s) : Euler–Maclaurin (réel, s > 1) ---
def zeta_em(s, Nn=30, K=8):
    # Euler–Maclaurin : ζ(s) = Σ_{n<Nn} n^-s + Nn^(1-s)/(s-1) + Nn^-s/2
    #   + Σ_k B_{2k}/(2k)! (s)_{2k-1} Nn^(-s-2k+1)
    tot = sum(1.0 / (k ** s) for k in range(1, Nn))
    tail = (Nn ** (1 - s)) / (s - 1) + 0.5 * (Nn ** (-s))
    B = {1: 1/6, 2: -1/30, 3: 1/42, 4: -1/30, 5: 5/66, 6: -691/2730, 7: 7/6, 8: -3617/510}
    fact = [1.0]
    for i in range(1, 2 * K + 1):
        fact.append(fact[-1] * i)
    for k in range(1, K + 1):
        rising = 1.0
        for j in range(2 * k - 1):
            rising *= (s + j)
        tail += B[k] / fact[2 * k] * rising * (Nn ** (-s - 2 * k + 1))
    return tot + tail

# dokimasia de l'arbitre avant l'objet
print("arbitre : ζ(2) = %.15f contre π²/6 = %.15f, écart %.2e" % (zeta_em(2.0), math.pi**2/6, abs(zeta_em(2.0)-math.pi**2/6)))
print("arbitre : ζ(4) = %.15f contre π⁴/90 = %.15f, écart %.2e" % (zeta_em(4.0), math.pi**4/90, abs(zeta_em(4.0)-math.pi**4/90)))

# --- 1/ζ(s) = Σ μ(n)/n^s : l'autre bout de l'équation d'Euler ---
print("--- 1/ζ(s) par les deux voies ---")
for s in [2.0, 3.0, 4.0, 1.5]:
    part = sum(mu[n] / (n ** s) for n in range(1, N + 1) if mu[n] != 0)
    zinv = 1.0 / zeta_em(s)
    print("s = %.1f : Σ μ(n)/n^s = %.15f ; 1/ζ = %.15f ; écart %.2e" % (s, part, zinv, abs(part - zinv)))

# --- Σ μ(n)/n → 0 : la marche effacée ---
print("--- Σ μ(n)/n aux étages ---")
cs = 0.0
marks = [100, 1000, 10000, 100000, 1000000, 10000000]
for n in range(1, N + 1):
    if mu[n] != 0:
        cs += mu[n] / n
    if n in marks:
        print("Σ_{n≤%d} μ(n)/n = %+.6f" % (n, cs))

# --- La moyenne de M : M(x)/x et le spectre de la marche ---
for x in [100, 10000, 1000000, 10000000]:
    print("M(%d)/%d = %+.3e" % (x, x, M[x] / x))

print("durée : %.1f s" % (time.time() - t0))
