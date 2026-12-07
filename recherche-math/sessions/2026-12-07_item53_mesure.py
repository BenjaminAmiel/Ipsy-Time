#!/usr/bin/env python3
# Session item 53 — passe 53 du 7 décembre 2026
# Le moment d'ordre 52 de Z : I_52(T) = \int_0^T Z(t)^52 dt, étages, contre Keating–Snaith (2000), k = 26.
# Compute Python 3, bibliothèque standard seule, entiers natifs (int), flottants 64 bits.
# Le compute lit : il mesure, il vérifie, il ne prouve pas (chasteté, épisode 16).
import math, cmath, hashlib, sys

K = 26
ORDER = 2 * K            # 52
KSQ = K * K              # 676
KM1SQ = (K - 1) * (K - 1)  # 625
EXPO = KSQ + 1           # 677, exposant de ln T dans le terme principal KS
LOG10 = math.log(10.0)
H = 0.05
TMAX = 10000.0
M = int(round(TMAX / H)) + 1   # 200001 points
ETAGES = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]

out = []
def P(s=""):
    out.append(s)
    print(s)

# ---------- log-gamma complexe (Lanczos g=7, n=9) ----------
_LG = [0.99999999999980993, 676.5203681218851, -1259.1392167224028,
       771.32342877765313, -176.61502916214059, 12.507343278686905,
       -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]
def loggamma(z):
    if z.real < 0.5:
        return loggamma(z + 1) - cmath.log(z)
    z = z - 1
    x = _LG[0] + 0j
    for i in range(1, 9):
        x = x + _LG[i] / (z + i)
    t = z + 7.5
    return 0.5 * math.log(2 * math.pi) + (z + 0.5) * cmath.log(t) - t + cmath.log(x)

def theta(t):
    return loggamma(0.25 + 0.5j * t).imag - 0.5 * t * math.log(math.pi)

# ---------- nombres de Bernoulli B2..B24 ----------
from fractions import Fraction
BER = [Fraction(1,6), Fraction(-1,30), Fraction(1,42), Fraction(-1,30), Fraction(5,66),
       Fraction(-691,2730), Fraction(7,6), Fraction(-3617,510), Fraction(43867,798),
       Fraction(-174611,330), Fraction(854513,138), Fraction(-236364091,2730)]
BERF = [float(b) for b in BER]

def zeta_em(s, N, K=12):
    # ζ(s) = Σ_{n=1}^{N-1} n^-s + N^(1-s)/(s-1) + ½ N^-s + Σ_j B_{2j}/(2j)! s^{overline 2j-1} N^{-s-2j+1}
    ls = s.real
    re = 0.0; im = 0.0
    for n in range(1, N):
        ang = -s.imag * math.log(n)
        m = math.exp(-ls * math.log(n))
        re += m * math.cos(ang)
        im += m * math.sin(ang)
    lN = math.log(N)
    num = cmath.exp((1 - s) * lN)
    d = s - 1
    re += (num / d).real
    im += (num / d).imag
    half = 0.5 * cmath.exp(-s * lN)
    re += half.real; im += half.imag
    p = s + 0j
    for j in range(1, K + 1):
        if j > 1:
            p = p * (s + 2 * j - 3) * (s + 2 * j - 2)
        coeff = BERF[j - 1] / math.factorial(2 * j)
        term = coeff * p * cmath.exp(-(s + 2 * j - 1) * lN)
        re += term.real
        im += term.imag
    return complex(re, im)

def Z_em(t, N=5020, K=12):
    th = theta(t)
    z = zeta_em(0.5 + 1j * t, N, K)
    return (z * complex(math.cos(th), math.sin(th))).real

# ---------- Riemann–Siegel première correction ----------
LN = [0.0] * 60
for n in range(1, 60):
    LN[n] = math.log(n)
SQ = [0.0] * 60
for n in range(1, 60):
    SQ[n] = 1.0 / math.sqrt(n)

def Z_rs1(t):
    th = theta(t)
    T = math.sqrt(t / (2 * math.pi))
    N = int(math.floor(T))
    u = T - N
    s = 0.0
    for n in range(1, N + 1):
        s += SQ[n] * math.cos(th - t * LN[n])
    corr = ((-1) ** (N - 1)) * (t / (2 * math.pi)) ** (-0.25) \
        * math.cos(2 * math.pi * (u * u - u - 1.0 / 16.0)) / math.cos(2 * math.pi * u)
    return 2.0 * s + corr

# ---------- dokimasia de l'instrument ----------
P("# SESSION ITEM 53 — 2026-12-07 — moment d'ordre 52 de Z (k = 26)")
P("# compute Python %s, bibliothèque standard seule, flottants 64 bits, entiers natifs" % sys.version.split()[0])
z05 = zeta_em(0.5, 5020, 12).real
P("zeta(0.5) EM(N=5020,K=12) = %.16f  (public -1.4603545088095868129, écart %.2e)" % (z05, abs(z05 + 1.4603545088095868129)))
z2 = zeta_em(2.0, 5020, 12).real
P("zeta(2) EM = %.16f  pi^2/6 = %.16f  (écart %.2e)" % (z2, math.pi * math.pi / 6, abs(z2 - math.pi * math.pi / 6)))
# gamma_1 par bissection sur Z_em
lo, hi = 14.13, 14.14
flo = Z_em(lo, 200, 12)
for _ in range(80):
    mid = 0.5 * (lo + hi)
    fm = Z_em(mid, 200, 12)
    if (fm > 0) == (flo > 0):
        lo = mid; flo = fm
    else:
        hi = mid
g1 = 0.5 * (lo + hi)
P("gamma_1 = %.15f  (public 14.134725141734693790, écart %.2e)" % (g1, abs(g1 - 14.134725141734693790)))
P("theta(gamma_1)/pi = %.16f  (public -0.5502528294686908)" % (theta(g1) / math.pi))
# croisement EM(N=5020,K=12) / RS1
P("croisement EM(N=5020,K=12) vs RS1 :")
for t in [100.0, 160.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0]:
    a = Z_em(t, 5020, 12); b = Z_rs1(t)
    P("  t = %8.1f  EM = %+.12f  RS1 = %+.12f  écart relatif %.3e" % (t, a, b, abs(a - b) / max(abs(a), 1e-30)))
# jonction [100, 160] sur toute la grille h = 0.05 : écart absolu et relatif (hors zéros)
abs_errs = []
rel_errs = []
for i in range(2000, 3201):
    t = i * H
    a = Z_em(t, 5020, 12); b = Z_rs1(t)
    abs_errs.append(abs(a - b))
    if abs(a) > 0.05:
        rel_errs.append(abs(a - b) / abs(a))
rms_abs = math.sqrt(math.fsum(e * e for e in abs_errs) / len(abs_errs))
rms_rel = math.sqrt(math.fsum(e * e for e in rel_errs) / len(rel_errs))
P("jonction [100,160] (%d points, h = 0.05) : absolu rms %.3e max %.3e ; relatif(hors |Z|<0.05) rms %.3e max %.3e"
  % (len(abs_errs), rms_abs, max(abs_errs), rms_rel, max(rel_errs)))
# convergence de grille à T = 100 : h = 0.1 et h = 0.25 contre h = 0.05 (sera rempli après la grille)
P("")

# ---------- triangle g_k en natif exact ----------
def G(n):
    p = 1
    for j in range(1, n - 1):
        p *= math.factorial(j)
    return p
def g_k_exact(k):
    num = math.factorial(k * k) * G(k + 1) ** 2
    den = G(2 * k + 1)
    assert num % den == 0
    return num // den
tri = [g_k_exact(k) for k in range(1, 7)]
P("triangle g_1..g_6 exact : %s" % " ; ".join("g%d = %d" % (k + 1, tri[k]) for k in range(6)))

# ---------- g_26 exact et ln double voie ----------
g26 = g_k_exact(K)
dg = str(g26)
P("g_26 = 676! G(27)^2/G(53) : entier de %d chiffres, début %s" % (len(dg), dg[:12]))
ln_g_lgamma = math.lgamma(KSQ + 1) + 2 * math.fsum(math.lgamma(j + 1) for j in range(1, K)) \
    - math.fsum(math.lgamma(j + 1) for j in range(1, 2 * K))
ln_g_big = (len(dg) - 18) * LOG10 + math.log(int(dg[:18]))
P("ln g_26 voie lgamma = %.13f  voie entier = %.13f  écart %.2e" % (ln_g_lgamma, ln_g_big, abs(ln_g_lgamma - ln_g_big)))
P("ln(676!) = lgamma(677) = %.13f" % math.lgamma(KSQ + 1))

# ---------- crible et a_26 ----------
X = 10 ** 7
sieve = bytearray(b"\x01") * (X + 1)
sieve[0:2] = b"\x00\x00"
i = 2
while i * i <= X:
    if sieve[i]:
        sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    i += 1
primes = [p for p in range(2, X + 1) if sieve[p]]
P("crible : %d premiers sous %d (pMax = %d)" % (len(primes), X, primes[-1]))
coeffs = [float(math.comb(K - 1, j)) ** 2 for j in range(K)]  # Q_26(x) = Σ C(25,j)^2 x^j, degré 25
def ln_local(p):
    x = 1.0 / p
    q = coeffs[K - 1]
    for j in range(K - 2, -1, -1):
        q = q * x + coeffs[j]
    return KM1SQ * math.log1p(-x) + math.log(q)
ln_a_brut = math.fsum(ln_local(p) for p in primes)
# vérification de la forme locale prime par prime (série directe) sur les 8 premiers
maxrel = 0.0
for p in primes[:8]:
    x = 1.0 / p
    s = 0.0
    r = 0
    while True:
        d = math.comb(r + K - 1, K - 1)
        term = float(d) ** 2 * x ** r
        s += term
        if term < 1e-30 * s or r > 400:
            break
        r += 1
    direct = (1 - x) ** KSQ * s
    closed = math.exp(ln_local(p))
    maxrel = max(maxrel, abs(direct - closed) / closed)
P("forme locale (1-1/p)^625 Q_26(1/p) vs série directe (1-1/p)^676 Σ d_26(p^r)^2/p^r, 8 premiers : écart relatif max %.2e" % maxrel)
# constante de queue c_k et vérification sur p > 10^6
c_k = -(K - 1) ** 2 / 2.0 + float(math.comb(K - 1, 2)) ** 2 - (K - 1) ** 4 / 2.0
big = [ln_local(p) * p * p for p in primes if p > 10 ** 6]
P("c_k attendu = %.1f ; ln(local_p)*p^2 sur p > 10^6 : min %.2f  max %.2f" % (c_k, min(big), max(big)))
corr_queue = math.exp(c_k / (X * math.log(X)))
ln_a = ln_a_brut + c_k / (X * math.log(X))
P("ln a_26 brut = %.9f  correction de queue exp(%.0f/(x ln x)) = %.12f  ln a_26 = %.9f" % (ln_a_brut, c_k, corr_queue, ln_a))
P("a_26 = 10^(%.6f) tenu en log" % (ln_a / LOG10))
# recoupement deux décades
X2 = 10 ** 6
primes2 = [p for p in primes if p <= X2]
ln_a2 = math.fsum(ln_local(p) for p in primes2) + c_k / (X2 * math.log(X2))
P("recoupement décades : ln a_26 à 10^6 + queue = %.9f, écart %.2e en log" % (ln_a2, abs(ln_a2 - ln_a)))
ln_g_a_over_fact = ln_g_lgamma + ln_a - math.lgamma(KSQ + 1)
P("ln(g_26 a_26/676!) = %.10f  (log10 = %.10f)" % (ln_g_a_over_fact, ln_g_a_over_fact / LOG10))
P("")

# ---------- grille ----------
P("grille h = %.2f, %d points, [0, 100] EM(N=200,K=12), ]100, 10000] RS1" % (H, M))
z = [0.0] * M
for i in range(M):
    t = i * H
    if t <= 100.0:
        z[i] = Z_em(t, 200, 12)
    else:
        z[i] = Z_rs1(t)
z2 = [v * v for v in z]

def N_T(T):
    return T / (2 * math.pi) * math.log(T / (2 * math.pi)) - T / (2 * math.pi) + 7.0 / 8.0

# zéros par changements de signe sur la grille
zeros = 0
prev = z[0]
first_lo, first_hi = None, None
for i in range(1, M):
    if (z[i] > 0) != (prev > 0):
        zeros += 1
        if first_lo is None and 14.0 < i * H < 14.3:
            first_lo, first_hi = (i - 1) * H, i * H
    prev = z[i]
P("zéros de Z sur [0, 10000] (signes, h = 0.05) : %d contre N(T) = %.4f" % (zeros, N_T(TMAX)))
# gamma_1 affiné sur la grille (bissection entre les deux points du premier changement)
if first_lo is not None:
    lo, hi = first_lo, first_hi
    flo = Z_rs1(lo) if lo > 100 else Z_em(lo, 200, 12)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        fm = Z_rs1(mid) if mid > 100 else Z_em(mid, 200, 12)
        if (fm > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    P("gamma_1 grille = %.15f" % (0.5 * (lo + hi)))

def I_m(m, idx):
    # trapezoïde, somme exacte (fsum)
    half = (z2[0] ** (m // 2) + z2[idx] ** (m // 2)) * 0.5
    return H * (math.fsum(z2[i] ** (m // 2) for i in range(1, idx)) + half)

# convergence de grille à T = 100
def I_m_h(m, idx, step):
    vals = [z2[i] ** (m // 2) for i in range(0, idx + 1, step)]
    hh = H * step
    return hh * (math.fsum(vals[1:-1]) + 0.5 * (vals[0] + vals[-1]))
i100 = int(round(100 / H))
conv1 = abs(I_m_h(52, i100, 2) - I_m_h(52, i100, 1)) / I_m_h(52, i100, 1)
conv2 = abs(I_m_h(52, i100, 5) - I_m_h(52, i100, 1)) / I_m_h(52, i100, 1)
P("convergence de grille à T = 100 (ordre 52) : h = 0.1 vs 0.05 -> %.2e ; h = 0.25 vs 0.05 -> %.2e" % (conv1, conv2))
P("")

# ---------- étages ----------
P("étages (trapezoïde h = 0.05, fsum) :")
P("T      I_52(T)              I_2(T)      zéros  N(T)      top1%     seuil|Z|   max|Z|  t_max")
rapports = []
marche = []
prev_lnI = None; prev_lnlnT = None
for T in ETAGES:
    idx = int(round(T / H))
    I52 = I_m(ORDER, idx)
    I2 = I_m(2, idx)
    # zéros jusqu'à T
    zz = 0
    pv = z[0]
    for i in range(1, idx + 1):
        if (z[i] > 0) != (pv > 0):
            zz += 1
        pv = z[i]
    # top 1 % dans [0, T]
    order_idx = sorted(range(idx + 1), key=lambda i: -z2[i])
    ntop = max(1, (idx + 1) // 100)
    top = order_idx[:ntop]
    thr = math.sqrt(z2[top[-1]])
    share52 = H * math.fsum(z2[i] ** (ORDER // 2) for i in top) / I52
    mx = max(range(idx + 1), key=lambda i: z2[i])
    maxz = math.sqrt(z2[mx]); tmax = mx * H
    # rapport mesuré/KS : KS = (g a/(k²)!) T (ln T)^(k²+1)
    lnT = math.log(T)
    log10_KS = ln_g_a_over_fact / LOG10 + math.log10(T) + EXPO * math.log10(lnT)
    log10_I = math.log10(I52)
    rapp = log10_I - log10_KS
    rapports.append(rapp)
    lnI = math.log(I52)
    if prev_lnI is not None:
        marche.append((lnI - prev_lnI) / (math.log(lnT) - prev_lnlnT))
    prev_lnI = lnI; prev_lnlnT = math.log(lnT)
    P("%5d  %.10e  %.6f  %5d  %9.4f  %9.8f  %7.4f  %7.4f  %8.2f" % (T, I52, I2, zz, N_T(float(T)), 100 * share52, thr, maxz, tmax))
P("")
P("rapports mesuré/KS en log10 (KS = (g_26 a_26/676!) T (ln T)^677) : %s" % " ; ".join("%.2f" % r for r in rapports))
P("marche des exposants effectifs d ln I_52 / d ln ln T : %s" % " ; ".join("%.2f" % v for v in marche))
if marche:
    P("exposant effectif au sommet %.2f contre k^2+1 = %d (%.1f %%)" % (marche[-1], EXPO, 100 * marche[-1] / EXPO))
P("")

# ---------- série des ordres ----------
P("série des ordres pairs m = 2..52 à T = 10000 (I_m, top 1 % mesuré, témoin gaussien) :")
# témoin gaussien deux queues au seuil z* = p99 de |N(0,1)|
q99 = 2.5758293035489004
phi_q = math.exp(-q99 * q99 / 2) / math.sqrt(2 * math.pi)
Mq = [0.0] * (ORDER + 1)
Mq[0] = math.erfc(q99 / math.sqrt(2)) / 2
Mq[1] = phi_q
for n in range(2, ORDER + 1):
    Mq[n] = q99 ** (n - 1) * phi_q + (n - 1) * Mq[n - 2]
def dfact(n):
    p = 1
    for j in range(n, 0, -2):
        p *= j
    return p
iT = M - 1
order_idx = sorted(range(M), key=lambda i: -z2[i])
ntop = M // 100
top = order_idx[:ntop]
for m in range(2, ORDER + 1, 2):
    Im = I_m(m, iT)
    share = H * math.fsum(z2[i] ** (m // 2) for i in top) / Im
    gauss = 2 * Mq[m] / dfact(m - 1)
    P("  m = %2d  I_m = %.6e  top1%% = %9.8f  gaussien = %9.8f" % (m, Im, 100 * share, 100 * gauss))
P("E[X^52] = 51!! = %d exact" % dfact(51))
# recoupements croisés avec les passes 50-52
P("recoupements : I_2 = %.4f (passes 50-52 : 75 272,7804/7799), I_50 = %.10e (passe 52 : 3,8050764693e60)" % (I_m(2, iT), I_m(50, iT)))
P("")

# ---------- empreintes de la sortie ----------
body = "\n".join(out)
fnv = 0xcbf29ce484222325
for b in body.encode("utf-8"):
    fnv ^= b
    fnv = (fnv * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
P("lignes = %d  FNV-1a(corps) = %016x" % (len(out), fnv))
