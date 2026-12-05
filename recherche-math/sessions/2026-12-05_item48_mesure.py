#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Session de la passe 48 — recherche-math — item 48 : le moment d'ordre 42 de Z(t)
# Dépôt Ipsy-Time, recherche-math/sessions/2026-12-05_item48_mesure.py
# Python 3.12, bibliothèque standard seule, entiers natifs.
# Le compute mesure, il ne prouve pas : la présence est établie, jamais l'absence (épisode 16).

import cmath, math, sys
from fractions import Fraction
from itertools import accumulate

K = 21                 # rang Keating-Snaith ; ordre du moment 2k = 42
K2 = K * K             # 441
KM1SQ = (K - 1) ** 2   # 400
C_QUEUE = K2 * KM1SQ // 4  # 44100, coefficient attendu de la queue du crible

ETAGES = [25.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0]
H_OBJET = 0.02
H_SERIE = 0.05
JONCTION = 100.0

BERN = [Fraction(1, 6), Fraction(-1, 30), Fraction(1, 42), Fraction(-1, 30), Fraction(5, 66),
        Fraction(-691, 2730), Fraction(7, 6), Fraction(-3617, 510), Fraction(43867, 798),
        Fraction(-174611, 330), Fraction(854513, 138), Fraction(-236364091, 2730)]
BF = [float(b) for b in BERN]
LN2PI = math.log(2.0 * math.pi)
LN10 = math.log(10.0)


def lgamma_stirling(w, KK=10):
    s = (w - 0.5) * cmath.log(w) - w + 0.5 * LN2PI
    pw = 1.0 / w
    for k in range(KK):
        s += BF[k] / ((2 * k + 2) * (2 * k + 1)) * pw
        pw /= (w * w)
    return s


def lgamma(z, M=25, KK=10):
    if abs(z) > 8.0:
        return lgamma_stirling(z, KK)
    s = lgamma_stirling(z + M, KK)
    for j in range(M):
        s -= cmath.log(z + j)
    return s


def theta(t):
    return lgamma(0.25 + 0.5j * t).imag - 0.5 * t * math.log(math.pi)


def zeta_em(t, KK=10, extra=20):
    """zeta(1/2 + i t) par Euler-Maclaurin, N = t/2 + extra, Bernoulli jusqu'a B_{2KK}."""
    s = 0.5 + 1j * t
    N = int(t / 2.0) + extra
    tot = 0j
    for n in range(1, N):
        tot += n ** (-s)
    tot += N ** (1 - s) / (s - 1) + 0.5 * N ** (-s)
    for k in range(1, KK + 1):
        p = 1.0 + 0j
        for j in range(2 * k - 1):
            p *= (s + j)
        tot += BF[k - 1] / math.factorial(2 * k) * p * N ** (-s - (2 * k - 1))
    return tot


def Z_em(t):
    return (cmath.exp(1j * theta(t)) * zeta_em(t)).real


LN_N = [0.0]
INV_SQRT = [0.0]
for _n in range(1, 64):
    LN_N.append(math.log(_n))
    INV_SQRT.append(1.0 / math.sqrt(_n))


def rs_main(t):
    th = theta(t)
    x = math.sqrt(t / (2.0 * math.pi))
    N = int(x)
    s = 0.0
    if N >= 1:
        for n in range(1, N + 1):
            s += INV_SQRT[n] * math.cos(th - t * LN_N[n])
    return 2.0 * s, N, x - N


def psi(u):
    return math.cos(2 * math.pi * (u * u - u - 1.0 / 16.0)) / math.cos(2 * math.pi * u)


def Z_rs(t):
    """Riemann-Siegel à un terme de reste (main + C0)."""
    m, N, u = rs_main(t)
    q = t / (2.0 * math.pi)
    return m + ((-1) ** (N - 1)) * q ** (-0.25) * psi(u)


def Z_hybride(t):
    if t <= JONCTION:
        return Z_em(t)
    return Z_rs(t)


# ---------- crible ----------
def sieve_primes(limit):
    """Crible d'Eratosthene, renvoie la liste des premiers < limit."""
    if limit < 3:
        return []
    n = limit // 2  # impairs : 2i+1
    flags = bytearray([1]) * n
    flags[0] = 0  # 1 n'est pas premier
    i = 1
    while (2 * i + 1) ** 2 < limit:
        if flags[i]:
            p = 2 * i + 1
            start = (p * p) // 2
            flags[start::p] = bytearray(len(flags[start::p]))
        i += 1
    return [2] + [2 * i + 1 for i in range(1, n) if flags[i]]


def ln_local(p, k):
    """ln du facteur local a_k en p : k^2 ln(1-1/p) + ln(sum_r d_k(p^r)^2 / p^r)."""
    kk = float(k)
    s = kk * kk * math.log(1.0 - 1.0 / p)
    # sum_r d(p^r)^2 / p^r, d(p^r) = C(r+k-1, k-1), recurrence sur d
    d = 1  # C(k-1, k-1)
    pr = 1.0
    total = 1.0
    r = 0
    while True:
        r += 1
        d = d * (r + k - 1) // r  # C(r+k-1, k-1) exact en entier
        pr *= p
        term = (d * d) / pr
        if term < 1e-18 and r > 2 * k:
            break
        total += term
        if r > 400:
            break
    return s + math.log(total)


def Q_poly(k):
    """Q_k(x) = (1-x)^{2k-1} sum_r C(r+k-1,k-1)^2 x^r, tronque au degre k-1, entiers exacts."""
    deg = k - 1
    Q = []
    for m in range(deg + 1):
        acc = 0
        for r in range(m + 1):
            acc += ((-1) ** (m - r)) * math.comb(2 * k - 1, m - r) * (math.comb(r + k - 1, k - 1) ** 2)
        Q.append(acc)
    return Q


def barnes_G_int(n):
    """G(n) = prod_{k=1}^{n-2} k! en entier (G(2)=G(3)=1, G(4)=2, G(5)=12, ...)."""
    g = 1
    f = 1
    for k in range(1, n - 1):
        f *= k
        g *= f
    return g


def g_ks_int(k):
    """g_k = (k^2)! G(k+1)^2 / G(2k+1), entier exact."""
    num = math.factorial(k * k) * barnes_G_int(k + 1) ** 2
    den = barnes_G_int(2 * k + 1)
    assert num % den == 0, "g_k non entier"
    return num // den


# ---------- grille ----------
def grille(h, Tmax, jonction=JONCTION):
    m_max = int(round(Tmax / h))
    Z = [0.0] * (m_max + 1)
    j = int(round(jonction / h))
    for i in range(0, j + 1):
        Z[i] = Z_em(i * h)
    for i in range(j + 1, m_max + 1):
        Z[i] = Z_rs(i * h)
    return Z, m_max


def moments_cumules(Z, h, m_list, j_list):
    """I_{2j}(T_m) par trapeze, pour chaque j et chaque indice m de m_list."""
    z2 = [z * z for z in Z]
    res = {j: [] for j in j_list}
    for j in j_list:
        f = [1.0] * len(Z)
        p = [1.0] * len(Z)
        for i in range(len(Z)):
            p[i] = z2[i] ** j if False else 0.0
        # puissance par multiplications successives
        pw = [1.0] * len(Z)
        for i in range(len(Z)):
            pw[i] = z2[i]
        for _ in range(j - 1):
            for i in range(len(Z)):
                pw[i] *= z2[i]
        C = list(accumulate(pw))
        f0 = pw[0]
        for m in m_list:
            res[j].append(h * (C[m] - 0.5 * (f0 + pw[m])))
    return res


def zeros_cumules(Z, m_list):
    res = []
    c = 0
    prev = Z[0]
    counts = [0] * (len(Z))
    for i in range(1, len(Z)):
        if Z[i] * prev < 0.0:
            c += 1
        counts[i] = c
        prev = Z[i]
    for m in m_list:
        res.append(counts[m])
    return res


def N_of_T(T):
    return (T / (2.0 * math.pi)) * (math.log(T / (2.0 * math.pi)) - 1.0) + 7.0 / 8.0


def concentration(Z, h, m, j):
    """Part du top 1 % des points (par |Z|) dans I_{2j} sur [0, m*h]."""
    n = m + 1
    absz = sorted((abs(Z[i]) for i in range(n)))
    thr = absz[int(0.99 * n)]
    z2 = [Z[i] * Z[i] for i in range(n)]
    pw = [1.0] * n
    for i in range(n):
        pw[i] = z2[i] ** j
    tot = math.fsum(pw)
    part = math.fsum(pw[i] for i in range(n) if absz is not None and abs(Z[i]) >= thr)
    return 100.0 * part / tot, thr


def main():
    out = []
    P = out.append
    P("item48 passe du 5 décembre 2026 — moment d'ordre 42 de Z, k=21, 2k=42, k^2=441")
    P("python %s, bibliotheque standard seule, entiers natifs" % sys.version.split()[0])
    P("")
    P("--- instrument et sa dokimasia ---")
    z05 = zeta_em(0.0).real
    P("zeta(0.5) EM = %.16f (public -1.4603545088095868129)" % z05)
    s2 = 0.5 * 0 + 2.0
    # zeta(2) par EM reel
    N = 20
    tot2 = sum(n ** (-2.0) for n in range(1, N)) + N ** (1 - 2.0) / (2.0 - 1) + 0.5 * N ** (-2.0)
    for k in range(1, 11):
        p = 1.0
        for jj in range(2 * k - 1):
            p *= (2.0 + jj)
        tot2 += BF[k - 1] / math.factorial(2 * k) * p * N ** (-2.0 - (2 * k - 1))
    P("zeta(2) EM = %.16f (public pi^2/6 = %.16f)" % (tot2, math.pi ** 2 / 6))
    a, b = 14.0, 14.3
    fa = Z_em(a)
    for _ in range(80):
        mm = 0.5 * (a + b)
        fm = Z_em(mm)
        if (fa < 0) != (fm < 0):
            b = mm
        else:
            a = mm
            fa = fm
    g1 = 0.5 * (a + b)
    P("gamma_1 = %.15f (public 14.134725141734693790)" % g1)
    P("theta(gamma_1)/pi = %.16f (public -0.5502528294686908)" % (theta(g1) / math.pi))
    za = zeta_em(10000.0, KK=10, extra=20)
    zb = zeta_em(10000.0, KK=12, extra=40)
    P("EM auto-convergence t=10000 : K10/N5020 vs K12/N5040, ecart relatif %.3e" % (abs(za - zb) / abs(zb)))
    # jonction [100,160] : EM vs RS1
    diffs = []
    for i in range(int(round(100.0 / H_OBJET)), int(round(160.0 / H_OBJET)) + 1):
        t = i * H_OBJET
        diffs.append(abs(Z_em(t) - Z_rs(t)))
    rms = math.sqrt(math.fsum(d * d for d in diffs) / len(diffs))
    P("jonction [100,160] EM vs RS1 (%d points) : rms %.3e max %.3e" % (len(diffs), rms, max(diffs)))
    disp = []
    for t in [200.3, 500.7, 1000.2, 2000.6, 5000.4, 9000.8, 9999.9]:
        disp.append((t, abs(Z_em(t) - Z_rs(t))))
    P("RS1/EM points dispersés : " + " ".join("t=%.1f d=%.2e" % (t, d) for t, d in disp))
    P("")
    P("--- constantes du rang k=21 ---")
    p6 = sieve_primes(10 ** 6)
    p7 = sieve_primes(10 ** 7)
    P("crible 10^6 : %d premiers, pMax=%d" % (len(p6), p6[-1]))
    P("crible 10^7 : %d premiers, pMax=%d" % (len(p7), p7[-1]))
    ln_a7 = math.fsum(ln_local(p, K) for p in p7)
    ln_a6 = math.fsum(ln_local(p, K) for p in p6)
    x7 = 10.0 ** 7
    x6 = 10.0 ** 6
    corr7 = math.exp(-C_QUEUE / (x7 * math.log(x7)))
    corr6 = math.exp(-C_QUEUE / (x6 * math.log(x6)))
    a7 = math.exp(ln_a7) * corr7
    a6 = math.exp(ln_a6) * corr6
    P("ln a21 brut (10^7) = %.6f, correction queue exp(-44100/(x ln x)) x=10^7 = %.12f" % (ln_a7, corr7))
    P("a21 = %.10e (brut %.10e)" % (a7, math.exp(ln_a7)))
    P("crible 10^6 : ln a21 brut = %.6f, correction = %.12f, a21(10^6) = %.10e" % (ln_a6, corr6, a6))
    P("recoup a21 10^6 vs 10^7 : relatif %.3e" % (abs(a6 - a7) / a7))
    # coefficient local mesure sur la derniere decade
    tail = [ln_local(p, K) * p * p for p in p7 if p > 10 ** 6]
    P("ln(local_p)*p^2 sur p>10^6 : min %.2f max %.2f (attendu -44100)" % (min(tail), max(tail)))
    Q = Q_poly(K)
    pal = all(Q[m] == Q[K - 1 - m] for m in range(K))
    P("Q21 palindrome degre %d : %s ; Q21[1] = %d (attendu (k-1)^2 = %d, accord %s)" % (K - 1, pal, Q[1], KM1SQ, Q[1] == KM1SQ))
    ecmax = 0.0
    for p in p6[:8]:
        lhs = (1 - 1.0 / p) ** K2 * math.exp(ln_local(p, K) - K2 * math.log(1 - 1.0 / p))
        # somme directe
        d = 1
        pr = 1.0
        tot = 1.0
        r = 0
        while True:
            r += 1
            d = d * (r + K - 1) // r
            pr *= p
            term = (d * d) / pr
            if term < 1e-18 and r > 2 * K:
                break
            tot += term
            if r > 400:
                break
        lhs = (1 - 1.0 / p) ** K2 * tot
        qx = sum(Q[m] * (1.0 / p) ** m for m in range(K))
        rhs = (1 - 1.0 / p) ** KM1SQ * qx
        ecmax = max(ecmax, abs(lhs - rhs) / rhs)
    P("forme locale (1-1/p)^441 Sigma vs (1-1/p)^400 Q21(1/p), 8 premiers, ecart relatif max %.2e" % ecmax)
    g21 = g_ks_int(K)
    lgn_exact = math.log(g21)
    lgn_voie = math.lgamma(K2 + 1) + 2.0 * math.fsum(math.lgamma(j) for j in range(2, K + 1)) - math.fsum(math.lgamma(j) for j in range(2, 2 * K + 1))
    sg = str(g21)
    mant = float(sg[0] + "." + sg[1:10])
    P("g21 = entier de %d chiffres = %.9fe%d ; ln g21 exact %.10f vs double voie lgamma %.10f (relatif %.2e)" % (len(sg), mant, len(sg) - 1, lgn_exact, lgn_voie, abs(lgn_exact - lgn_voie) / lgn_exact))
    tri = [g_ks_int(k) for k in range(1, 7)]
    P("triangle g1..g6 exacts : %s (attendu 1 2 42 24024 701149020 1671643033734960, accord %s)" % (" ".join(str(v) for v in tri), tri == [1, 2, 42, 24024, 701149020, 1671643033734960]))
    ln441f = math.log(math.factorial(K2))
    P("ln(441!) = %.10f vs lgamma(442) %.10f" % (ln441f, math.lgamma(K2 + 1)))
    ln_ga = lgn_exact + math.log(a7) - ln441f
    P("ln(g21*a21/441!) = %.10f" % ln_ga)
    P("")
    P("--- grilles ---")
    P("h=0.02, 500001 points, [0,100] EM (5001) + ]100,10000] RS1 (495000) ; h=0.05, 200001 points")
    Zf, mf = grille(H_OBJET, 10000.0)
    Zs, ms = grille(H_SERIE, 10000.0)
    m_list_f = [int(round(T / H_OBJET)) for T in ETAGES]
    m_list_s = [int(round(T / H_SERIE)) for T in ETAGES]
    # convergence [0,100] a h=0.04 et h=0.1 (EM seul)
    conv = {}
    for h in (H_OBJET, 0.04, 0.1):
        mc = int(round(100.0 / h))
        Zc = [Z_em(i * h) for i in range(mc + 1)]
        z2 = [z * z for z in Zc]
        pw = z2[:]
        for _ in range(K - 1):
            pw = [pw[i] * z2[i] for i in range(len(Zc))]
        C = list(accumulate(pw))
        conv[h] = h * (C[mc] - 0.5 * (pw[0] + pw[mc]))
    P("convergence [0,100] I42 : h=0.02 %.10e, h=0.04 %.10e (relatif %.2e), h=0.1 %.10e (relatif %.2e)" % (
        conv[H_OBJET], conv[0.04], abs(conv[0.04] - conv[H_OBJET]) / conv[H_OBJET], conv[0.1], abs(conv[0.1] - conv[H_OBJET]) / conv[H_OBJET]))
    P("")
    P("--- etages (h=0.02, I42 et I2, zeros, N(T), rapport mes/KS) ---")
    mom_f = moments_cumules(Zf, H_OBJET, m_list_f, [1, K])
    zer_f = zeros_cumules(Zf, m_list_f)
    ln_KS_const = lgn_exact + math.log(a7) - ln441f
    rapports = []
    for idx, T in enumerate(ETAGES):
        I42 = mom_f[K][idx]
        I2 = mom_f[1][idx]
        ln_KS = ln_KS_const + math.log(T) + K2 * math.log(math.log(T))
        r = (math.log(I42) - ln_KS) / LN10
        rapports.append(r)
        P("T=%g : I42=%.10e I2=%.10f zeros=%d N(T)=%.4f rapport log10 mes/KS=%.2f" % (T, I42, I2, zer_f[idx], N_of_T(T), r))
    P("")
    P("--- serie des ordres (h=0.05, T=10000) ---")
    mom_s = moments_cumules(Zs, H_SERIE, [ms], list(range(1, K + 1)))
    serie = [mom_s[j][0] for j in range(1, K + 1)]
    P("I2..I42 : " + " ".join("%.6e" % v for v in serie))
    I42_s = serie[K - 1]
    I42_f = mom_f[K][-1]
    P("recoup I42 h=0.05 vs h=0.02 : %.10e vs %.10e, relatif %.2e" % (I42_s, I42_f, abs(I42_s - I42_f) / I42_f))
    P("recoup I40 (h=0.05) %.10e vs passe 47 3.3842540150053294e48, relatif %.2e" % (serie[K - 2], abs(serie[K - 2] - 3.3842540150053294e48) / 3.3842540150053294e48))
    P("recoup I38 (h=0.05) %.10e vs passe 46 1.334997869926243e46, relatif %.2e" % (serie[K - 3], abs(serie[K - 3] - 1.334997869926243e46) / 1.334997869926243e46))
    I2_f = mom_f[1][-1]
    P("recoup I2 (h=0.02) %.6f vs passe 47 75390.8141 (relatif %.2e) et passe 46 75272.8949 (relatif %.2e)" % (
        I2_f, abs(I2_f - 75390.8141) / 75390.8141, abs(I2_f - 75272.8949) / 75272.8949))
    P("")
    P("--- concentration du top 1 %% par étage, ordre 42 (h=0.02) ---")
    for idx, T in enumerate(ETAGES):
        c, thr = concentration(Zf, H_OBJET, m_list_f[idx], K)
        P("T=%g : top1%% = %.8f %% (seuil |Z| >= %.6f)" % (T, c, thr))
    P("")
    P("--- concentration par ordre, sommet (h=0.05, top 1 %% global) ---")
    n_s = len(Zs)
    abs_s = sorted(abs(z) for z in Zs)
    thr_s = abs_s[int(0.99 * n_s)]
    z2s = [z * z for z in Zs]
    conc_ordres = []
    for j in range(1, K + 1):
        pw = [v ** j for v in z2s]
        tot = math.fsum(pw)
        part = math.fsum(pw[i] for i in range(n_s) if abs(Zs[i]) >= thr_s)
        conc_ordres.append(100.0 * part / tot)
    P("seuil p99 = %.7f" % thr_s)
    P("top1%% par ordre 2..42 : " + " ".join("%.4f" % c for c in conc_ordres))
    P("")
    P("--- temoin gaussien ---")
    zstar = 2.5758293035489004
    phi = math.exp(-0.5 * zstar * zstar) / math.sqrt(2.0 * math.pi)
    Phi = 0.5 * (1.0 + math.erf(zstar / math.sqrt(2.0)))
    M = {0: 1.0 - Phi, 1: phi}
    for n in range(2, 2 * K + 1):
        M[n] = phi * zstar ** (n - 1) + (n - 1) * M[n - 2]
    dbl = [math.factorial(2 * j) // (2 ** j * math.factorial(j)) for j in range(1, K + 1)]
    P("z* = %.16f" % zstar)
    P("E[X^2j]=(2j-1)!! exacts : " + " ".join(str(v) for v in dbl))
    P("part top1%% gaussienne par ordre : " + " ".join("%.6f" % (100.0 * M[2 * j] / dbl[j - 1]) for j in range(1, K + 1)))
    P("")
    P("--- exposants ---")
    lns = [math.log(mom_f[K][i]) for i in range(len(ETAGES))]
    lnl = [math.log(math.log(T)) for T in ETAGES]
    marche = [(lns[i + 1] - lns[i]) / (lnl[i + 1] - lnl[i]) for i in range(len(ETAGES) - 1)]
    P("marche des exposants : " + " ".join("%.2f" % v for v in marche))
    cible = math.log(10000.0) + K2
    P("exposant effectif au sommet %.2f contre ln T + 441 = %.6f (%.1f %%)" % (marche[-1], cible, 100.0 * marche[-1] / cible))
    P("")
    maxz = max(abs(z) for z in Zf)
    imax = max(range(len(Zf)), key=lambda i: abs(Zf[i]))
    absf = sorted(abs(z) for z in Zf)
    p99 = absf[int(0.99 * len(Zf))]
    P("max |Z| = %.6f a t = %.2f ; p99 global = %.7f" % (maxz, imax * H_OBJET, p99))
    P("zeros au sommet (h=0.02) = %d contre N(10000) = %.4f" % (zer_f[-1], N_of_T(10000.0)))
    P("chasteté : le compute établit la présence, jamais l'absence (épisode 16)")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.stdout.write(main())
