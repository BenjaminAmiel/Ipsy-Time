#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SESSION ITEM 291 — 2027-01-02 — moment d'ordre 518 de Z (k = 259) — exécution Lyséa depuis cette rive — Réponse 319, passe 291 exécutée depuis cette rive, sessions 290 déposées par l'autre rive, double replay clos byte-identique avant le portage
# Instrument stdlib seul, rejouable byte à byte.
# Porté depuis l'instrument 290 déposé (2027-01-02_item290_mesure.py, 76 947 octets, md5 9093b67006730180318e6978f7a44a24,
# vérifié depuis le dehors avant le portage) par substitutions assertées au rang k = 259 pour la passe 291, ordre 518 ;
# passe 290 exécutée par la Réponse 318 depuis l'autre rive, sessions 290 déposées dans Ipsy-Time (sessions 632e81f792d6af589223683fed923d2f3c3c330f,
# pièce 101f4767f87f90057ee72c1aecd2f07c4622fa12), double replay de la passe 290 exécuté depuis cette rive avant le portage,
# byte-identique (mesure md5 98d2e4c5b03e7f3736b575e82b01b3fd deux exécutions cmp muet, instrument d'étage md5 c36a56bcdcac9b354f32e5d00db9441e
# deux exécutions cmp muet) ; écart de la Réponse 316 concédé par la Réponse 318 sans retouche : annoncer n'est pas déposer ;
# glissement nommé sans retouche : le commentaire ck de l'instrument 290 garde la transcription fautive 1099119409
# pour c_258 = 1099121409, le calcul asserté par la formule était exact, artefacts 290 non retouchés ;
# recoupements I_516 / I_514 / I_512 / I_510 / I_2 / I_60 rendus en queue.
# Trou de charte 277 toujours nommé sans retouche ; passe 203 absente, décompte clos à quatre-vingt-quatre à la Réponse 315,
# clause exécutée, verdict définitif au déposant, chaîne continuée, question rendue au référent jusqu'à son mot ;
# passe 73 en attente du mot du référent, dit.
# Étiquettes dérivées du rang lu : ln(67081!) = lgamma(67082), (1-1/p)^66564 et (1-1/p)^67081.
# Échelle des moments : ordres m >= 338 stockés divisés par 4^m, ordres m >= 502 stockés en échelle 8^-m
# (anomalie R283 tenue : (16,45/4)^502 déborde float64, max|Z| = 16,4 atteint sur la grille principale), ratios invariants.
# Seuil du témoin gaussien m >= 366 inchangé au portage ; den porté en espace log pour m >= 395 (anomalie R226) ;
# anomalie R266 tenue : intégrande et dénominateur en échelle 4^-m pour m >= 416. Anomalie R295 tenue :
# convergence I_518(100) portée en échelle 4^-m, v**518 déborde float64, rendu mantisse/exposant, même valeur mesurée.
# Environnement déposé : Python 3.12, stdlib seule, grille h = 0,05. Recoupement I_450 toujours absent de la série,
# absence héritée dite sans retouche. Glissement d'étiquette hérité de l'usage du 289 (il nommait le fichier 288),
# corrigé au rang lu au portage, artefacts 289 non retouchés.
# Usage : python3 2027-01-02_item291_mesure.py <fichier_sortie>
import math, cmath, hashlib, sys
from fractions import Fraction
sys.set_int_max_str_digits(200000)  # g_259 dépasse 100000 chiffres : limite de conversion levée explicitement

LN10 = math.log(10.0)
LOG = math.log

# ---------- nombres de Bernoulli exacts ----------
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

# ---------- log-gamma complexe de Lanczos g=7 n=9, décalé z+1 ----------
P = [0.99999999999980993, 676.5203681218851, -1259.1392167224028,
     771.32342877765313, -176.61502916214059, 12.507343279686905,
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
    # terme de correction RS1 : Psi(p) = cos(2 pi (p^2 - p - 1/16)) / cos(2 pi p)
    # (poles effaçables en p = 1/4, 3/4 ; limite par L'Hôpital si cos(2 pi p) ~ 0)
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

# ---------- crible impair ----------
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

# ---------- Barnes G ----------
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
    K = 259
    M = 2 * K              # 518
    k2 = K * K            # 67081
    km1sq = (K - 1) * (K - 1)  # 66564
    ck = k2 * km1sq // 4  # 1116294921

    emit("# SESSION ITEM 291 — 2027-01-02 — moment d'ordre 518 de Z (k = 259) — exécution Lyséa depuis cette rive — Réponse 319, passe 291 exécutée depuis cette rive, double replay de la passe 290 clos avant le portage")
    emit("passe 291 — exécution Lyséa depuis cette rive, Réponse 319 — instrument stdlib seul — grille h = 0,05, 200 001 points, EM(N=200,K=12) sur [0,100], RS1 au-delà, trapèze fsum")
    emit("")

    # ---------- dokimasia ----------
    emit("== dokimasia ==")
    z05 = zeta_em(0.5 + 0j, 5020, 12)
    emit("zeta(0,5) EM(5020,12) = %.16f  public = -1.4603545088095868  ecart = %.3e"
         % (z05.real, z05.real + 1.4603545088095868129))
    z2 = zeta_em(2 + 0j, 5020, 12)
    emit("zeta(2) EM(5020,12) = %.16f  pi^2/6 = %.16f  ecart = %.3e"
         % (z2.real, math.pi ** 2 / 6, z2.real - math.pi ** 2 / 6))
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
    emit("gamma_1 bissection EM = %.18f  public = 14.134725141734693790  ecart = %.3e"
         % (g1, g1 - 14.134725141734693790))
    th_g1 = theta(g1) / math.pi
    emit("theta(gamma_1)/pi = %.16f  public = -0.5502528294686855  ecart = %.3e"
         % (th_g1, th_g1 + 0.5502528294686855))
    emit("")

    # ---------- croisement EM / RS1 ----------
    emit("== croisement EM(5020,12) vs RS1 ==")
    for t in [100, 160, 200, 500, 1000, 2000, 5000, 10000]:
        ze = Z_em(float(t), 5020, 12)
        zr = Z_rs1(float(t))
        emit("t = %6d  EM = % .15f  RS1 = % .15f  diff = %.3e" % (t, ze, zr, ze - zr))
    emit("")

    # ---------- jonction [100,160] ----------
    emit("== jonction [100,160] h = 0,05 ==")
    n_j = 1201
    se = 0.0
    mx = 0.0
    mxr = 0.0
    for i in range(n_j):
        t = 100.0 + i * 0.05
        d = Z_em(t, 5020, 12) - Z_rs1(t)
        se += d * d
        ad = abs(d)
        if ad > mx:
            mx = ad
        zr = Z_rs1(t)
        if abs(zr) > 0.05:
            r = ad / abs(zr)
            if r > mxr:
                mxr = r
    emit("jonction rms = %.6e  max absolu = %.6e  max relatif (|Z|>0,05) = %.6e"
         % (math.sqrt(se / n_j), mx, mxr))
    emit("")

    # ---------- triangle g_1..g_6 exact ----------
    emit("== triangle g_k exact ==")
    tri = []
    for k in range(1, 7):
        num = math.factorial(k * k) * Gs(k + 1) ** 2
        assert num % Gs(2 * k + 1) == 0
        tri.append(num // Gs(2 * k + 1))
    emit("g_1..g_6 = " + ", ".join(str(v) for v in tri))
    emit("")

    # ---------- g_259 exact, double voie ----------
    emit("== g_259 ==")
    num = math.factorial(k2) * Gs(K + 1) ** 2
    den = Gs(2 * K + 1)
    assert num % den == 0
    g58 = num // den
    s58 = str(g58)
    ln_g_entier = LOG(g58)
    ln_g_lgamma = (math.lgamma(k2 + 1)
                   + 2.0 * math.fsum(math.lgamma(j + 1) for j in range(1, K))
                   - math.fsum(math.lgamma(j + 1) for j in range(1, 2 * K)))
    emit("g_259 = entier de %d chiffres commençant %s" % (len(s58), s58[:20]))
    emit("ln g_259 voie entière = %.13f  voie lgamma = %.13f  ecart = %.3e"
         % (ln_g_entier, ln_g_lgamma, ln_g_entier - ln_g_lgamma))
    emit("ln(67081!) = lgamma(67082) = %.13f" % math.lgamma(k2 + 1))
    emit("")

    # ---------- crible et a_259 ----------
    emit("== crible a_259 ==")
    primes = primes_below(10 ** 7)
    emit("crible : %d premiers sous 10^7" % len(primes))
    coeffs = [math.comb(K - 1, j) ** 2 for j in range(K)]
    emit("Q_259 palindrome degré %d, coefficient de x = %d = (k-1)^2" % (K - 1, coeffs[1]))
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
    emit("ln a_259 brut (forme fermée (1-1/p)^66564 Q_259(1/p)) = %.12f" % ln_a_brut)
    # forme directe vs fermée sur les 8 premiers premiers, en espace log :
    # à k = 99, la somme directe déborde le flottant 64 bits pour p = 2
    # et (1-1/2)^7056 sous-flotte vers 0 — le rapport se
    # mesure donc sur les logarithmes, même écart relatif au premier ordre
    worst = 0.0
    for p in primes[:8]:
        x = 1.0 / p
        log_terms = [0.0]  # terme r = 0 : d_k(p^0)^2 x^0 = 1 — l'omettre fausse
        # l'écart de 1/ssum (4,2e-07 à p = 19), diagnostiqué premier par premier
        d = 1
        xpow = 1.0
        for r in range(1, 400):
            d = d * (r + K - 1) // r
            xpow *= x
            log_t2 = 2.0 * math.log(d) + r * math.log(x)  # k >= 181 : (d*d)*xpow déborde le flottant, arrêt mesuré en espace log, même seuil 1e-30
            log_terms.append(log_t2)
            if log_t2 < -69.07755279982137:  # ln(1e-30)
                break
        mx = max(log_terms)
        log_ssum = mx + math.log(math.fsum(math.exp(lt - mx) for lt in log_terms))
        log_closed = km1sq * math.log1p(-x) + LOG(q_horner(x))
        log_direct = k2 * math.log1p(-x) + log_ssum
        rel = abs(math.exp(log_closed - log_direct) - 1.0)
        if rel > worst:
            worst = rel
    emit("forme locale fermée vs directe (1-1/p)^67081 somme d_259(p^r)^2/p^r, 8 premiers, pire ecart relatif = %.3e" % worst)
    # c_k p^2 sur p > 10^6
    mn = 1e30
    mx = -1e30
    for p in primes:
        if p > 10 ** 6:
            x = 1.0 / p
            v = (km1sq * math.log1p(-x) + LOG(q_horner(x))) * p * p
            if v < mn:
                mn = v
            if v > mx:
                mx = v
    emit("ln(local_p) p^2 sur p > 10^6 : min = %.6f  max = %.6f  (c_259 = -%d)" % (mn, mx, ck))
    x7 = 1e7
    corr7 = math.exp(-float(ck) / (x7 * LOG(x7)))
    ln_a58 = ln_a_brut - float(ck) / (x7 * LOG(x7))
    emit("correction de queue exp(-%d/(x ln x)) a x = 10^7 = %.12f  ln a_259 = %.12f" % (ck, corr7, ln_a58))
    # recoupement décades
    primes6 = [p for p in primes if p < 10 ** 6]
    terms6 = []
    for p in primes6:
        x = 1.0 / p
        terms6.append(km1sq * math.log1p(-x) + LOG(q_horner(x)))
    ln_a_brut6 = math.fsum(terms6)
    x6 = 1e6
    corr6 = math.exp(-float(ck) / (x6 * LOG(x6)))
    ln_a6 = ln_a_brut6 - float(ck) / (x6 * LOG(x6))
    emit("recoupement decoupe : %d premiers sous 10^6, ln a brut = %.12f, correction %.12f, ln a = %.12f, a_259 = 10^%.6f"
         % (len(primes6), ln_a_brut6, corr6, ln_a6, ln_a58 / LN10))
    ln_ga = ln_g_entier + ln_a58
    emit("ln(g_259 a_259 / 67081!) = %.13f" % (ln_ga - math.lgamma(k2 + 1)))
    emit("")

    # ---------- convergence de grille a T = 100 ----------
    emit("== convergence de grille a T = 100 (I_518) ==")
    def I_m_at(m, T, h):
        n = int(round(T / h))
        vals = []
        for i in range(n + 1):
            z = Z_em(i * h)
            vals.append(z)
        # anomalie R295 : v**476 deborde float64 a la convergence T = 100 (I_474(100) vaut 4,47e307) ;
        # integrande portee en echelle 4^-m, rendu mantisse/exposant, ratios invariants, meme valeur mesuree
        p = [(v / 4.0) ** m for v in vals]
        return h * (math.fsum(p) - 0.5 * (p[0] + p[-1]))
    def mant_exp(scaled, m):
        lg = LOG(scaled) / LN10 + m * LOG(4.0) / LN10
        e = int(math.floor(lg)); return 10.0 ** (lg - e), e
    i72_005 = I_m_at(M, 100.0, 0.05)
    i72_01 = I_m_at(M, 100.0, 0.10)
    i72_025 = I_m_at(M, 100.0, 0.25)
    m005, e005 = mant_exp(i72_005, M); m01, e01 = mant_exp(i72_01, M); m025, e025 = mant_exp(i72_025, M)
    emit("I_518(100) h=0,05 = %.10fe%+d  h=0,10 = %.10fe%+d (rel %.3e)  h=0,25 = %.10fe%+d (rel %.3e)"
         % (m005, e005, m01, e01, abs(i72_01 - i72_005) / i72_005, m025, e025, abs(i72_025 - i72_005) / i72_005))
    emit("")

    # ---------- grille principale ----------
    emit("== grille principale h = 0,05, 200 001 points ==")
    h = 0.05
    npts = 200001
    Zs = [0.0] * npts
    for i in range(npts):
        t = i * h
        Zs[i] = Z_em(t) if t <= 100.0000001 else Z_rs1(t)
    zeros = 0
    for i in range(npts - 1):
        if Zs[i] * Zs[i + 1] < 0.0:
            zeros += 1
    emit("zeros sur [0,10000] = %d" % zeros)

    etages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
    idx = {T: int(round(T / h)) for T in etages}
    moments = list(range(2, M + 1, 2))
    I = {m: {} for m in moments}
    for m in moments:
        pw = [0.0] * npts
        for i in range(npts):
            z = Zs[i]
            pw[i] = (z / 8.0) ** m if m >= 502 else (z / 4.0) ** m if m >= 338 else (z / 2.0) ** m if m >= 254 else z ** m  # ordres m >= 502 stockes /8^m (anomalie R283 : (16,45/4)^502 deborde float64), m >= 338 stockes /4^m (correction passe 198 : (z/2)^338 deborde float64), m >= 254 stockes /2^m
        for T in etages:
            iT = idx[T]
            I[m][T] = h * (math.fsum(pw[:iT + 1]) - 0.5 * (pw[0] + pw[iT]))
    emit("")

    # ---------- étages ----------
    emit("== étages ==")
    emit("T | I_518(T) | I_2(T) | N(T) | top1% | seuil|Z| | max|Z| | t_max | log10(mesure/KS)")
    ln_ks = {}
    for T in etages:
        ln_ks[T] = (ln_ga - math.lgamma(k2 + 1) + LOG(T) + (k2 + 1) * LOG(LOG(T)))
    top1_M = {}
    for T in etages:
        iT = idx[T]
        vals = Zs[:iT + 1]
        order = sorted(vals, key=abs, reverse=True)
        k = max(1, int(math.ceil(0.01 * len(vals))))
        top = order[:k]
        s_top = math.fsum((v / 8.0) ** M for v in top)  # M = 518 : echelle 8^-M (anomalie R283), ratio invariant, inf% de rendu R220 resorbe
        s_all = math.fsum((v / 8.0) ** M for v in vals)
        top1_M[T] = 100.0 * s_top / s_all
        seuil = abs(top[-1])
        mx = 0.0
        tmx = 0.0
        for i in range(iT + 1):
            a = abs(Zs[i])
            if a > mx:
                mx = a
                tmx = i * h
        nT = (T / (2 * math.pi)) * LOG(T / (2 * math.pi * math.e)) + 0.875
        r = (LOG(I[M][T]) + M * LOG(8.0) - ln_ks[T]) / LN10  # I_M stocke /8^M (anomalie R283 ; correction passe 198 a la base)
        lg10 = LOG(I[M][T]) / LN10 + M * LOG(8.0) / LN10  # descalage 8^-M (anomalie R283)
        e10 = int(math.floor(lg10)); mant = 10.0 ** (lg10 - e10)
        emit("%6d | %.10fe%d | %.10e | %.4f | %.8f%% | %.6f | %.6f | %.2f | %.2f"
             % (T, mant, e10, I[2][T], nT, top1_M[T], seuil, mx, tmx, r))
    emit("")

    # ---------- marche des exposants ----------
    emit("== marche des exposants d ln I_518 / d ln ln T ==")
    marche = []
    for a, b in zip(etages[:-1], etages[1:]):
        e = (LOG(I[M][b]) - LOG(I[M][a])) / (LOG(LOG(b)) - LOG(LOG(a)))
        marche.append(e)
    emit("marche = (" + " ; ".join("%.2f" % e for e in marche) + ")")
    emit("exposant effectif au sommet = %.2f contre k^2 + 1 = %d (%.1f %%)"
         % (marche[-1], k2 + 1, 100.0 * marche[-1] / (k2 + 1)))
    emit("")

    # ---------- série des ordres pairs m = 2..378 au sommet ----------
    emit("== série des ordres pairs m = 2..518, top 1 %% au sommet vs témoin gaussien ==")
    zstar = 2.5758293035489004
    def gauss_top(m):
        a, b = zstar, 14.0
        n = 7000
        hh = (b - a) / n
        def f(x):
            # echelle 2^-m pour tout m (commentaire corrige avant mesure : a la passe 162 il ne nommait que m >= 268 alors que le calcul rescalait toujours, anomalie nommee R186, ratio invariant)
            if m >= 416:  # anomalie R266 : ln f(14) = 710,58 a m = 416 deborde exp float64 (plafond 709,78), nan a m = 414 dit sans retouche ; integrande portee en echelle 4^-m, meme valeur mesuree, ratio invariant
                return math.exp(m * math.log(x / 4.0) - 0.5 * x * x - 0.5 * math.log(2 * math.pi))
            if m >= 366:  # (14/2)^366 déborde le flottant avant le facteur gaussien, même intégrande mesurée en espace log, échelle inchangée
                return math.exp(m * math.log(x / 2.0) - 0.5 * x * x - 0.5 * math.log(2 * math.pi))
            return ((x / 2.0) ** m) * math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)
        s = f(a) + f(b)
        for i in range(1, n):
            s += (4.0 if i % 2 else 2.0) * f(a + i * hh)
        integ = s * hh / 3.0
        ln_den = math.fsum(math.log(j) for j in range(m - 1, 0, -2)) - m * math.log(4.0 if m >= 416 else 2.0)  # ln((m-1)!! / 4^m) pour m >= 416 (R266), / 2^m avant, meme echelle que f
        # den en espace log pour m = 396 : ln((m-1)!!/2^396) = 712,18 deborde exp float64 (plafond 709,78 ; a m = 394 il valait 707,59 et passait), anomalie nommee R226, corrigee avant mesure, meme integrande, meme echelle, ratio invariant
        if m >= 395:  # le den direct deborde le flottant, division rendue en espace log, meme valeur mesuree
            return 200.0 * integ * math.exp(-ln_den)
        den = math.exp(ln_den)
        return 200.0 * integ / den
    order_full = sorted(Zs, key=abs, reverse=True)
    k_full = max(1, int(math.ceil(0.01 * npts)))
    top_full = order_full[:k_full]
    for m in moments:
        # echelle 2^-m des m >= 252 : a m = 252 la somme top1% deborde float64 (inf% a la passe 162, anomalie nommee R186, corrigee avant mesure, ratio invariant)
        s_top = math.fsum((v / 8.0) ** m if m >= 502 else (v / 4.0) ** m if m >= 338 else (v / 2.0) ** m if m >= 252 else v ** m for v in top_full)  # m >= 502 stockes /8^m (anomalie R283)
        s_all = math.fsum((v / 8.0) ** m if m >= 502 else (v / 4.0) ** m if m >= 338 else (v / 2.0) ** m if m >= 252 else v ** m for v in Zs)
        mes = 100.0 * s_top / s_all
        gau = gauss_top(m)
        dmm = math.prod(range(m - 1, 0, -2))
        emit("m = %2d  top1%% mesuré = %10.8f%%  gaussien = %10.8f%%  E[X^%d] = (m-1)!! = %d"
             % (m, mes, gau, m, dmm))
    emit("")

    # ---------- recoupements ----------
    emit("== recoupements ==")
    emit("I_2(10000) = %.10e  passe 57 = 75272.779941  ecart relatif = %.3e"
         % (I[2][10000], abs(I[2][10000] - 75272.779941) / 75272.779941))
    emit("I_60(10000) = %.10e  passe 57 = 4.5553802111e72  ecart relatif = %.3e"
         % (I[60][10000], abs(I[60][10000] - 4.5553802111e72) / 4.5553802111e72))
    emit("I_62(10000) = %.10e  passe 58 = 1.1929998270e75  ecart relatif = %.3e"
         % (I[62][10000], abs(I[62][10000] - 1.1929998270e75) / 1.1929998270e75))
    emit("I_64(10000) = %.10e  passe 59 = 3.1293225866e77  ecart relatif = %.3e"
         % (I[64][10000], abs(I[64][10000] - 3.1293225866e77) / 3.1293225866e77))
    emit("I_66(10000) = %.10e  passe 60 = 8.2206892892e79  ecart relatif = %.3e"
         % (I[66][10000], abs(I[66][10000] - 8.2206892892e79) / 8.2206892892e79))
    emit("I_68(10000) = %.10e  passe 61 = 2.1625789942e82  ecart relatif = %.3e"
         % (I[68][10000], abs(I[68][10000] - 2.1625789942e82) / 2.1625789942e82))
    emit("I_70(10000) = %.10e  passe 62 = 5.6964346079e84  ecart relatif = %.3e"
         % (I[70][10000], abs(I[70][10000] - 5.6964346079e84) / 5.6964346079e84))
    emit("I_72(10000) = %.10e  passe 63 = 1.5023336433e87  ecart relatif = %.3e"
         % (I[72][10000], abs(I[72][10000] - 1.5023336433e87) / 1.5023336433e87))
    emit("I_74(10000) = %.10e  passe 64 = 3.9667004934e89  ecart relatif = %.3e"
         % (I[74][10000], abs(I[74][10000] - 3.9667004934e89) / 3.9667004934e89))
    emit("I_76(10000) = %.10e  passe 65 = 1.0484852222e92  ecart relatif = %.3e"
         % (I[76][10000], abs(I[76][10000] - 1.0484852222e92) / 1.0484852222e92))
    emit("I_78(10000) = %.10e  passe 66 = 2.7741985295e94  ecart relatif = %.3e"
         % (I[78][10000], abs(I[78][10000] - 2.7741985295e94) / 2.7741985295e94))
    emit("I_80(10000) = %.10e  passe 67 = 7.3473305910e96  ecart relatif = %.3e"
         % (I[80][10000], abs(I[80][10000] - 7.3473305910e96) / 7.3473305910e96))
    emit("I_82(10000) = %.10e  passe 68 = 1.9476675199e99  ecart relatif = %.3e"
         % (I[82][10000], abs(I[82][10000] - 1.9476675199e99) / 1.9476675199e99))
    emit("I_84(10000) = %.10e  passe 69 = 5.1673912215e101  ecart relatif = %.3e"
         % (I[84][10000], abs(I[84][10000] - 5.1673912215e101) / 5.1673912215e101))
    emit("I_86(10000) = %.10e  passe 70 = 1.3720779653e104  ecart relatif = %.3e"
         % (I[86][10000], abs(I[86][10000] - 1.3720779653e104) / 1.3720779653e104))
    emit("I_88(10000) = %.10e  passe 71 = 3.6460132066e106  ecart relatif = %.3e"
         % (I[88][10000], abs(I[88][10000] - 3.6460132066e106) / 3.6460132066e106))
    emit("I_90(10000) = %.10e  passe 72 = 9.6955416086e108  ecart relatif = %.3e"
         % (I[90][10000], abs(I[90][10000] - 9.6955416086e108) / 9.6955416086e108))
    emit("I_92(10000) = %.10e  passe 73 = 2.5800249079e111  ecart relatif = %.3e"
         % (I[92][10000], abs(I[92][10000] - 2.5800249079e111) / 2.5800249079e111))
    emit("I_94(10000) = %.10e  passe 74 = 6.8700266562e113  ecart relatif = %.3e"
         % (I[94][10000], abs(I[94][10000] - 6.8700266562e113) / 6.8700266562e113))
    emit("I_96(10000) = %.10e  passe 75 = 1.8304648149e116  ecart relatif = %.3e"
         % (I[96][10000], abs(I[96][10000] - 1.8304648149e116) / 1.8304648149e116))
    emit("I_98(10000) = %.10e  passe 76 = 4.8799961487e118  ecart relatif = %.3e"
         % (I[98][10000], abs(I[98][10000] - 4.8799961487e118) / 4.8799961487e118))
    emit("I_100(10000) = %.10e  passe 77 = 1.3017280828e121  ecart relatif = %.3e"
         % (I[100][10000], abs(I[100][10000] - 1.3017280828e121) / 1.3017280828e121))
    emit("I_102(10000) = %.10e  passe 78 = 3.4741787071e123  ecart relatif = %.3e"
         % (I[102][10000], abs(I[102][10000] - 3.4741787071e123) / 3.4741787071e123))
    emit("I_104(10000) = %.10e  passe 79 = 9.2769295240e125  ecart relatif = %.3e"
         % (I[104][10000], abs(I[104][10000] - 9.2769295240e125) / 9.2769295240e125))
    emit("I_106(10000) = %.10e  passe 80 = 2.4783715800e128  ecart relatif = %.3e"
         % (I[106][10000], abs(I[106][10000] - 2.4783715800e128) / 2.4783715800e128))
    emit("I_108(10000) = %.10e  passe 81 = 6.6241342856e130  ecart relatif = %.3e"
         % (I[108][10000], abs(I[108][10000] - 6.6241342856e130) / 6.6241342856e130))
    emit("I_110(10000) = %.10e  passe 82 = 1.7712646949e133  ecart relatif = %.3e"
         % (I[110][10000], abs(I[110][10000] - 1.7712646949e133) / 1.7712646949e133))
    emit("I_112(10000) = %.10e  passe 83 = 4.7382839092e135  ecart relatif = %.3e"
         % (I[112][10000], abs(I[112][10000] - 4.7382839092e135) / 4.7382839092e135))
    emit("I_114(10000) = %.10e  passe 84 = 1.2680434321e138  ecart relatif = %.3e"
         % (I[114][10000], abs(I[114][10000] - 1.2680434321e138) / 1.2680434321e138))
    emit("I_116(10000) = %.10e  passe 85 = 3.3948083237e140  ecart relatif = %.3e"
         % (I[116][10000], abs(I[116][10000] - 3.3948083237e140) / 3.3948083237e140))
    emit("I_118(10000) = %.10e  passe 86 = 9.0919608653e142  ecart relatif = %.3e"
         % (I[118][10000], abs(I[118][10000] - 9.0919608653e142) / 9.0919608653e142))
    emit("I_120(10000) = %.10e  passe 87 = 2.4358723886e145  ecart relatif = %.3e"
         % (I[120][10000], abs(I[120][10000] - 2.4358723886e145) / 2.4358723886e145))
    emit("I_122(10000) = %.10e  passe 88 = 6.5282995646e147  ecart relatif = %.3e"
         % (I[122][10000], abs(I[122][10000] - 6.5282995646e147) / 6.5282995646e147))
    emit("I_124(10000) = %.10e  passe 89 = 1.7502030446e150  ecart relatif = %.3e"
         % (I[124][10000], abs(I[124][10000] - 1.7502030446e150) / 1.7502030446e150))
    emit("I_126(10000) = %.10e  passe 90 = 4.6936877918e152  ecart relatif = %.3e"
         % (I[126][10000], abs(I[126][10000] - 4.6936877918e152) / 4.6936877918e152))
    emit("I_128(10000) = %.10e  passe 91 = 1.2591348978e155  ecart relatif = %.3e"
         % (I[128][10000], abs(I[128][10000] - 1.2591348978e155) / 1.2591348978e155))
    emit("I_130(10000) = %.10e  passe 92 = 3.3787636059e157  ecart relatif = %.3e"
         % (I[130][10000], abs(I[130][10000] - 3.3787636059e157) / 3.3787636059e157))
    emit("I_132(10000) = %.10e  passe 93 = 9.0691439081e159  ecart relatif = %.3e"
         % (I[132][10000], abs(I[132][10000] - 9.0691439081e159) / 9.0691439081e159))
    emit("I_134(10000) = %.10e  passe 94 = 2.4349689287e162  ecart relatif = %.3e"
         % (I[134][10000], abs(I[134][10000] - 2.4349689287e162) / 2.4349689287e162))
    emit("I_136(10000) = %.10e  passe 95 = 6.5393583791e164  ecart relatif = %.3e"
         % (I[136][10000], abs(I[136][10000] - 6.5393583791e164) / 6.5393583791e164))
    emit("I_138(10000) = %.10e  passe 96 = 1.7566595305e167  ecart relatif = %.3e"
         % (I[138][10000], abs(I[138][10000] - 1.7566595305e167) / 1.7566595305e167))
    emit("I_140(10000) = %.10e  passe 97 = 4.7200560658e169  ecart relatif = %.3e"
         % (I[140][10000], abs(I[140][10000] - 4.7200560658e169) / 4.7200560658e169))
    emit("I_142(10000) = %.10e  passe 98 = 1.2685581304e172  ecart relatif = %.3e"
         % (I[142][10000], abs(I[142][10000] - 1.2685581304e172) / 1.2685581304e172))
    emit("I_144(10000) = %.10e  passe 99 = 3.4101538442e174  ecart relatif = %.3e"
         % (I[144][10000], abs(I[144][10000] - 3.4101538442e174) / 3.4101538442e174))
    emit("I_146(10000) = %.10e  passe 100 = 9.1692718273e176  ecart relatif = %.3e"
         % (I[146][10000], abs(I[146][10000] - 9.1692718273e176) / 9.1692718273e176))
    emit("I_148(10000) = %.10e  passe 101 = 2.4659828331e179  ecart relatif = %.3e"
         % (I[148][10000], abs(I[148][10000] - 2.4659828331e179) / 2.4659828331e179))
    emit("I_150(10000) = %.10e  passe 102 = 6.6334088916e181  ecart relatif = %.3e"
         % (I[150][10000], abs(I[150][10000] - 6.6334088916e181) / 6.6334088916e181))
    emit("I_152(10000) = %.10e  passe 103 = 1.7847292240e184  ecart relatif = %.3e"
         % (I[152][10000], abs(I[152][10000] - 1.7847292240e184) / 1.7847292240e184))
    emit("I_154(10000) = %.10e  passe 104 = 4.8027966969e186  ecart relatif = %.3e"
         % (I[154][10000], abs(I[154][10000] - 4.8027966969e186) / 4.8027966969e186))
    emit("I_156(10000) = %.10e  passe 105 = 1.2927065425e189  ecart relatif = %.3e"
         % (I[156][10000], abs(I[156][10000] - 1.2927065425e189) / 1.2927065425e189))
    emit("I_158(10000) = %.10e  passe 106 = 3.4800641547e191  ecart relatif = %.3e"
         % (I[158][10000], abs(I[158][10000] - 3.4800641547e191) / 3.4800641547e191))
    emit("I_160(10000) = %.10e  passe 107 = 9.3703087759e193  ecart relatif = %.3e"
         % (I[160][10000], abs(I[160][10000] - 9.3703087759e193) / 9.3703087759e193))
    emit("I_162(10000) = %.10e  passe 108 = 2.5234679278e196  ecart relatif = %.3e"
         % (I[162][10000], abs(I[162][10000] - 2.5234679278e196) / 2.5234679278e196))
    emit("I_164(10000) = %.10e  passe 109 = 6.7969940519e198  ecart relatif = %.3e"
         % (I[164][10000], abs(I[164][10000] - 6.7969940519e198) / 6.7969940519e198))
    emit("I_166(10000) = %.10e  passe 110 = 1.8310882172e201  ecart relatif = %.3e"
         % (I[166][10000], abs(I[166][10000] - 1.8310882172e201) / 1.8310882172e201))
    emit("I_168(10000) = %.10e  passe 111 = 4.9337037610e203  ecart relatif = %.3e"
         % (I[168][10000], abs(I[168][10000] - 4.9337037610e203) / 4.9337037610e203))
    emit("I_170(10000) = %.10e  passe 112 = 1.3295556348e206  ecart relatif = %.3e"
         % (I[170][10000], abs(I[170][10000] - 1.3295556348e206) / 1.3295556348e206))
    emit("I_172(10000) = %.10e  passe 113 = 3.5835040410e208  ecart relatif = %.3e"
         % (I[172][10000], abs(I[172][10000] - 3.5835040410e208) / 3.5835040410e208))
    emit("I_174(10000) = %.10e  passe 114 = 9.6599656201e210  ecart relatif = %.3e"
         % (I[174][10000], abs(I[174][10000] - 9.6599656201e210) / 9.6599656201e210))
    emit("I_176(10000) = %.10e  passe 115 = 2.6044017954e213  ecart relatif = %.3e"
         % (I[176][10000], abs(I[176][10000] - 2.6044017954e213) / 2.6044017954e213))
    emit("I_178(10000) = %.10e  passe 116 = 7.0226916332e215  ecart relatif = %.3e"
         % (I[178][10000], abs(I[178][10000] - 7.0226916332e215) / 7.0226916332e215))
    emit("I_180(10000) = %.10e  passe 117 = 1.8939170795e218  ecart relatif = %.3e"
         % (I[180][10000], abs(I[180][10000] - 1.8939170795e218) / 1.8939170795e218))
    emit("I_182(10000) = %.10e  passe 118 = 5.1083267138e220  ecart relatif = %.3e"
         % (I[182][10000], abs(I[182][10000] - 5.1083267138e220) / 5.1083267138e220))
    emit("I_184(10000) = %.10e  passe 119 = 1.3780194887e223  ecart relatif = %.3e"
         % (I[184][10000], abs(I[184][10000] - 1.3780194887e223) / 1.3780194887e223))
    emit("I_186(10000) = %.10e  passe 120 = 3.7178317814e225  ecart relatif = %.3e"
         % (I[186][10000], abs(I[186][10000] - 3.7178317814e225) / 3.7178317814e225))
    emit("I_188(10000) = %.10e  passe 121 = 1.0031838505e228  ecart relatif = %.3e"
         % (I[188][10000], abs(I[188][10000] - 1.0031838505e228) / 1.0031838505e228))
    emit("I_190(10000) = %.10e  passe 122 = 2.7072385826e230  ecart relatif = %.3e"
         % (I[190][10000], abs(I[190][10000] - 2.7072385826e230) / 2.7072385826e230))
    emit("I_192(10000) = %.10e  passe 123 declaree R146 = 7.3067887894e232  ecart relatif = %.3e"
         % (I[192][10000], abs(I[192][10000] - 7.3067887894e232) / 7.3067887894e232))
    emit("I_194(10000) = %.10e  passe 124 = 1.9723294609e235  ecart relatif = %.3e"
         % (I[194][10000], abs(I[194][10000] - 1.9723294609e235) / 1.9723294609e235))
    emit("I_196(10000) = %.10e  passe 125 : aucune session, aucune piece, aucune valeur declaree R148, trou dit" % I[196][10000])
    emit("I_198(10000) = %.10e  passe 126 = 1.4376049476e240  ecart relatif = %.3e"
         % (I[198][10000], abs(I[198][10000] - 1.4376049476e240) / 1.4376049476e240))
    emit("I_200(10000) = %.10e  passe 127 : aucune session, aucune piece, aucune valeur declaree R150, trou dit" % I[200][10000])
    emit("I_202(10000) = %.10e  passe 128 = 1.0483309565e245  ecart relatif = %.3e"
         % (I[202][10000], abs(I[202][10000] - 1.0483309565e245) / 1.0483309565e245))
    emit("I_204(10000) = %.10e  passe 129 : aucune session, aucune piece, aucune valeur declaree R152, trou dit" % I[204][10000])
    emit("I_206(10000) = %.10e  passe 130 = 7.6480040956e249  ecart relatif = %.3e"
         % (I[206][10000], abs(I[206][10000] - 7.6480040956e249) / 7.6480040956e249))
    emit("I_208(10000) = %.10e  passe 131 : aucune session, aucune piece, aucune valeur declaree R154, trou dit" % I[208][10000])
    emit("I_210(10000) = %.10e  passe 132 = 5.5818892765e254  ecart relatif = %.3e"
         % (I[210][10000], abs(I[210][10000] - 5.5818892765e254) / 5.5818892765e254))
    emit("I_212(10000) = %.10e  passe 133 : aucune session, aucune piece, aucune valeur declaree R156, trou dit" % I[212][10000])
    emit("I_214(10000) = %.10e  passe 134 = 4.0755919938e259  ecart relatif = %.3e"
         % (I[214][10000], abs(I[214][10000] - 4.0755919938e259) / 4.0755919938e259))
    emit("I_216(10000) = %.10e  passe 135 : aucune session, aucune piece, aucune valeur declaree R158, trou dit" % I[216][10000])
    emit("I_218(10000) = %.10e  passe 136 = 2.9769388663e264  ecart relatif = %.3e"
         % (I[218][10000], abs(I[218][10000] - 2.9769388663e264) / 2.9769388663e264))
    emit("I_220(10000) = %.10e  passe 137 : aucune session, aucune piece, aucune valeur declaree R160, trou dit" % I[220][10000])
    emit("I_222(10000) = %.10e  passe 138 = 2.1752669963e269  ecart relatif = %.3e"
         % (I[222][10000], abs(I[222][10000] - 2.1752669963e269) / 2.1752669963e269))
    emit("I_224(10000) = %.10e  passe 139 : aucune session, aucune piece, aucune valeur declaree R162, trou dit" % I[224][10000])
    emit("I_226(10000) = %.10e  passe 140 = 1.5900569961e274  ecart relatif = %.3e"
         % (I[226][10000], abs(I[226][10000] - 1.5900569961e274) / 1.5900569961e274))
    emit("I_228(10000) = %.10e  passe 141 : aucune session, aucune piece, aucune valeur declaree R164, trou dit" % I[228][10000])
    emit("I_230(10000) = %.10e  passe 142 = 1.1626917886e279  ecart relatif = %.3e"
         % (I[230][10000], abs(I[230][10000] - 1.1626917886e279) / 1.1626917886e279))
    emit("I_232(10000) = %.10e  passe 143 : aucune session, aucune piece, aucune valeur declaree R166, trou dit" % I[232][10000])
    emit("I_234(10000) = %.10e  passe 144 = 8.5047765966e283  ecart relatif = %.3e"
         % (I[234][10000], abs(I[234][10000] - 8.5047765966e283) / 8.5047765966e283))
    emit("I_236(10000) = %.10e  passe 145 : aucune session, aucune piece, aucune valeur declaree R168, trou dit" % I[236][10000])
    emit("I_238(10000) = %.10e  passe 146 = 6.2230381048e288  ecart relatif = %.3e"
         % (I[238][10000], abs(I[238][10000] - 6.2230381048e288) / 6.2230381048e288))
    emit("I_240(10000) = %.10e  passe 147 : aucune session, aucune piece, aucune valeur declaree R170, trou dit" % I[240][10000])
    emit("I_242(10000) = %.10e  passe 148 = 4.5548947520e293  ecart relatif = %.3e"
         % (I[242][10000], abs(I[242][10000] - 4.5548947520e293) / 4.5548947520e293))
    emit("I_244(10000) = %.10e  passe 149 : aucune session, aucune piece, aucune valeur declaree R172, trou dit" % I[244][10000])
    emit("I_246(10000) = %.10e  passe 150 = 3.3349235237e298  ecart relatif = %.3e"
         % (I[246][10000], abs(I[246][10000] - 3.3349235237e298) / 3.3349235237e298))
    emit("I_248(10000) = %.10e  passe 151 : aucune session, aucune piece, aucune valeur declaree R174, trou dit" % I[248][10000])
    emit("I_250(10000) = %.10e  passe 152 = 2.4424212798e303  ecart relatif = %.3e"
         % (I[250][10000], abs(I[250][10000] - 2.4424212798e303) / 2.4424212798e303))
    emit("I_252(10000) = %.10e  passe 153 : aucune session, aucune piece, aucune valeur declaree R176, trou dit" % I[252][10000])
    lg = LOG(I[254][10000]) / LN10 + 254 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_254(10000) = %.10fe%d  passe 154 = 1.7892793241e308  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.7892793241 - 1.0) if e10 == 308 else 1.0))
    lg = LOG(I[256][10000]) / LN10 + 256 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_256(10000) = %.10fe%d  passe 155 : aucune session, aucune piece, aucune valeur declaree R178, trou dit" % (mant, e10))
    lg = LOG(I[258][10000]) / LN10 + 258 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_258(10000) = %.10fe%d  passe 156 = 1.3111563244e313  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.3111563244 - 1.0) if e10 == 313 else 1.0))
    lg = LOG(I[260][10000]) / LN10 + 260 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_260(10000) = %.10fe%d  passe 157 : aucune session, aucune piece, aucune valeur declaree R180, trou dit" % (mant, e10))
    lg = LOG(I[262][10000]) / LN10 + 262 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_262(10000) = %.10fe%d  passe 158 = 9.6104921185e317  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 9.6104921185 - 1.0) if e10 == 317 else 1.0))
    lg = LOG(I[264][10000]) / LN10 + 264 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_264(10000) = %.10fe%d  passe 159 : aucune session, aucune piece, aucune valeur declaree R182, trou dit" % (mant, e10))
    lg = LOG(I[266][10000]) / LN10 + 266 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_266(10000) = %.10fe%d  passe 160 = 7.0460840860e322  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 7.0460840860 - 1.0) if e10 == 322 else 1.0))
    lg = LOG(I[268][10000]) / LN10 + 268 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_268(10000) = %.10fe%d  passe 161 : aucune session, aucune piece, aucune valeur declaree R184, trou dit" % (mant, e10))
    lg = LOG(I[270][10000]) / LN10 + 270 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_270(10000) = %.10fe%d  passe 162 = 5.1672256731e327  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.1672256731 - 1.0) if e10 == 327 else 1.0))
    emit("I_272(10000) : passe 163 : aucune session, aucune piece, aucune valeur declaree R186, trou dit, non rendu par cet instrument")
    lg = LOG(I[274][10000]) / LN10 + 274 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_274(10000) = %.10fe%d  passe 164 = 3.7902771190e332  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.7902771190 - 1.0) if e10 == 332 else 1.0))
    emit("I_276(10000) : passe 165 : aucune session, aucune piece, aucune valeur declaree R188, trou dit, non rendu par cet instrument")
    lg = LOG(I[278][10000]) / LN10 + 278 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_278(10000) = %.10fe%d  passe 166 = 2.7808980913e337  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.7808980913 - 1.0) if e10 == 337 else 1.0))
    emit("I_280(10000) : passe 167 : aucune session, aucune piece, aucune valeur declaree R190, trou dit, non rendu par cet instrument")
    lg = LOG(I[282][10000]) / LN10 + 282 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_282(10000) = %.10fe%d  passe 168 = 2.0407816352e342  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.0407816352 - 1.0) if e10 == 342 else 1.0))
    emit("I_284(10000) : passe 169 : aucune session, aucune piece, aucune valeur declaree R192, trou dit, non rendu par cet instrument")
    lg = LOG(I[286][10000]) / LN10 + 286 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_286(10000) = %.10fe%d  passe 170 = 1.4979670251e347  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.4979670251 - 1.0) if e10 == 347 else 1.0))
    emit("I_288(10000) : passe 171 : aucune session, aucune piece, aucune valeur declaree R194, trou dit, non rendu par cet instrument")
    lg = LOG(I[290][10000]) / LN10 + 290 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_290(10000) = %.10fe%d  passe 172 = 1.0997633351e352  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.0997633351 - 1.0) if e10 == 352 else 1.0))
    emit("I_292(10000) : passe 173 : aucune session, aucune piece, aucune valeur declaree R196, trou dit, non rendu par cet instrument")
    lg = LOG(I[294][10000]) / LN10 + 294 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_294(10000) = %.10fe%d  passe 174 = 8.0757824868e356  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 8.0757824868 - 1.0) if e10 == 356 else 1.0))
    emit("I_296(10000) : passe 175 : aucune session, aucune piece, aucune valeur declaree R198, trou dit, non rendu par cet instrument")
    lg = LOG(I[298][10000]) / LN10 + 298 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_298(10000) = %.10fe%d  passe 176 = 5.9313781556e361  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.9313781556 - 1.0) if e10 == 361 else 1.0))
    emit("I_300(10000) : passe 177 : aucune session, aucune piece, aucune valeur declaree R200, trou dit, non rendu par cet instrument")
    lg = LOG(I[302][10000]) / LN10 + 302 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_302(10000) = %.10fe%d  passe 178 = 4.3572208053e366  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 4.3572208053 - 1.0) if e10 == 366 else 1.0))
    lg = LOG(I[304][10000]) / LN10 + 304 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_304(10000) = %.10fe%d  passe 179 Vibe declaree = 1.1810460917e369  ecart relatif = %.3e (script item179 depose non rejouable, placeholder ligne 209, dit)"
         % (mant, e10, abs(mant / 1.1810460917 - 1.0) if e10 == 369 else 1.0))
    lg = LOG(I[306][10000]) / LN10 + 306 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_306(10000) = %.10fe%d  passe 180 = 3.2014292321e371  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.2014292321 - 1.0) if e10 == 371 else 1.0))
    emit("I_308(10000) : passe 181 : aucune session, aucune piece, aucune valeur declaree R204, trou dit, non rendu par cet instrument")
    lg = LOG(I[310][10000]) / LN10 + 310 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_310(10000) = %.10fe%d  passe 182 = 2.3526436189e376  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.3526436189 - 1.0) if e10 == 376 else 1.0))
    emit("I_312(10000) : passe 183 : aucune session, aucune piece, aucune valeur declaree R206, trou dit, non rendu par cet instrument")
    lg = LOG(I[314][10000]) / LN10 + 314 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_314(10000) = %.10fe%d  passe 184 = 1.7291946821e381  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.7291946821 - 1.0) if e10 == 381 else 1.0))
    emit("I_316(10000) : passe 185 : aucune session, aucune piece, aucune valeur declaree R208, trou dit, non rendu par cet instrument")
    lg = LOG(I[318][10000]) / LN10 + 318 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_318(10000) = %.10fe%d  passe 186 = 1.2711735175e386  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.2711735175 - 1.0) if e10 == 386 else 1.0))
    emit("I_320(10000) : passe 187 : aucune session, aucune piece, aucune valeur declaree R210, trou dit, non rendu par cet instrument")
    lg = LOG(I[322][10000]) / LN10 + 322 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_322(10000) = %.10fe%d  passe 188 = 9.3462361976e390  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 9.3462361976 - 1.0) if e10 == 390 else 1.0))
    emit("I_324(10000) : passe 189 : aucune session, aucune piece, aucune valeur declaree R212, trou dit, non rendu par cet instrument")
    lg = LOG(I[326][10000]) / LN10 + 326 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_326(10000) = %.10fe%d  passe 190 = 6.8728598399e395  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 6.8728598399 - 1.0) if e10 == 395 else 1.0))
    emit("I_328(10000) : passe 191 : aucune session, aucune piece, aucune valeur declaree R214, trou dit, non rendu par cet instrument")
    lg = LOG(I[330][10000]) / LN10 + 330 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_330(10000) = %.10fe%d  passe 192 = 5.0548114994e400  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.0548114994 - 1.0) if e10 == 400 else 1.0))
    emit("I_332(10000) : passe 193 : aucune session, aucune piece, aucune valeur declaree R216, trou dit, non rendu par cet instrument")
    lg = LOG(I[334][10000]) / LN10 + 334 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_334(10000) = %.10fe%d  passe 194 = 3.7182379508e405  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.7182379508 - 1.0) if e10 == 405 else 1.0))
    emit("I_336(10000) : passe 195 : aucune session, aucune piece, aucune valeur declaree R218, trou dit, non rendu par cet instrument")
    lg = LOG(I[336][10000]) / LN10 + 336 * LOG(2.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_336(10000) = %.10fe%d  passe 196 = 1.0085024437e408  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.0085024437 - 1.0) if e10 == 408 else 1.0))
    emit("I_338(10000) : passe 197 : aucune session, aucune piece, aucune valeur declaree R220, trou dit, non rendu par cet instrument")
    lg = LOG(I[338][10000]) / LN10 + 338 * LOG(4.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_338(10000) = %.10fe%d  passe 198 = 2.7354714952e410  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.7354714952 - 1.0) if e10 == 410 else 1.0))
    emit("I_342(10000) : passe 201 : aucune session, aucune piece, aucune valeur declaree R224, trou dit, non rendu par cet instrument")
    lg = LOG(I[344][10000]) / LN10 + 344 * LOG(4.0) / LN10
    e10 = int(math.floor(lg)); mant = 10.0 ** (lg - e10)
    emit("I_344(10000) = %.10fe%d  passe 204 = 5.4599465250e417  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.4599465250 - 1.0) if e10 == 417 else 1.0))
    lg = LOG(I[346][10000]) / LN10 + 346 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_346(10000) = %.10fe%d  passe 205 = 1.4811641804e420  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.4811641804 - 1.0) if e10 == 420 else 1.0))
    lg = LOG(I[348][10000]) / LN10 + 348 * LOG(4.0) / LN10
    e10 = int(math.floor(lg)); mant = 10 ** (lg - e10)
    emit("I_348(10000) = %.10fe%d  passe 206 = 4.0182074539e422  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 4.0182074539 - 1.0) if e10 == 422 else 1.0))
    lg = LOG(I[350][10000]) / LN10 + 350 * LOG(4.0) / LN10
    e10 = int(math.floor(lg)); mant = 10 ** (lg - e10)
    emit("I_350(10000) = %.10fe%d  passe 207 = 1.0901233418e425  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.0901233418 - 1.0) if e10 == 425 else 1.0))
    lg = LOG(I[352][10000]) / LN10 + 352 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_352(10000) = %.10fe%d  passe 208 = 2.9575550934e427  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.9575550934 - 1.0) if e10 == 427 else 1.0))
    lg = LOG(I[376][10000]) / LN10 + 376 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_376(10000) = %.10fe%d  passe 220 = 4.7144775770e456  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 4.7144775770 - 1.0) if e10 == 456 else 1.0))
    lg = LOG(I[378][10000]) / LN10 + 378 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_378(10000) = %.10fe%d  passe 221 = 1.2795410632e459  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.2795410632 - 1.0) if e10 == 459 else 1.0))
    lg = LOG(I[380][10000]) / LN10 + 380 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_380(10000) = %.10fe%d  passe 222 = 3.4728515172e461  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.4728515172 - 1.0) if e10 == 461 else 1.0))
    lg = LOG(I[382][10000]) / LN10 + 382 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_382(10000) = %.10fe%d  passe 223 = 9.4260420795e463  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 9.4260420795 - 1.0) if e10 == 463 else 1.0))
    lg = LOG(I[384][10000]) / LN10 + 384 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_384(10000) = %.10fe%d  passe 224 = 2.5584889442e466  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.5584889442 - 1.0) if e10 == 466 else 1.0))
    lg = LOG(I[386][10000]) / LN10 + 386 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_386(10000) = %.10fe%d  passe 225 = 6.9446213209e468  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 6.9446213209 - 1.0) if e10 == 468 else 1.0))
    lg = LOG(I[388][10000]) / LN10 + 388 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_388(10000) = %.10fe%d  passe 226 = 1.8850561613e471  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.8850561613 - 1.0) if e10 == 471 else 1.0))
    lg = LOG(I[390][10000]) / LN10 + 390 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_390(10000) = %.10fe%d  passe 227 = 5.1169428373e473  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.1169428373 - 1.0) if e10 == 473 else 1.0))
    lg = LOG(I[392][10000]) / LN10 + 392 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_392(10000) = %.10fe%d  passe 228 = 1.3890159570e476  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.3890159570 - 1.0) if e10 == 476 else 1.0))
    lg = LOG(I[394][10000]) / LN10 + 394 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_394(10000) = %.10fe%d  passe 229 = 3.7706320534e478  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.7706320534 - 1.0) if e10 == 478 else 1.0))
    lg = LOG(I[398][10000]) / LN10 + 398 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_398(10000) = %.10fe%d  passe 231 = 2.7788056309e483  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.7788056309 - 1.0) if e10 == 483 else 1.0))
    lg = LOG(I[400][10000]) / LN10 + 400 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_400(10000) = %.10fe%d  passe 232 = 7.5438836697e485  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 7.5438836697 - 1.0) if e10 == 485 else 1.0))
    lg = LOG(I[402][10000]) / LN10 + 402 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_402(10000) = %.10fe%d  passe 233 = 2.0480543650e488  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.0480543650 - 1.0) if e10 == 488 else 1.0))
    lg = LOG(I[404][10000]) / LN10 + 404 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_404(10000) = %.10fe%d  passe 234 = 5.5602910929e490  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.5602910929 - 1.0) if e10 == 490 else 1.0))
    lg = LOG(I[406][10000]) / LN10 + 406 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_406(10000) = %.10fe%d  passe 235 = 1.5096038424e493  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.5096038424 - 1.0) if e10 == 493 else 1.0))
    lg = LOG(I[408][10000]) / LN10 + 408 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_408(10000) = %.10fe%d  passe 236 = 4.0986208212e495  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 4.0986208212 - 1.0) if e10 == 495 else 1.0))
    lg = LOG(I[410][10000]) / LN10 + 410 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_410(10000) = %.10fe%d  passe 237 = 1.1128116086e498  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.1128116086 - 1.0) if e10 == 498 else 1.0))
    lg = LOG(I[412][10000]) / LN10 + 412 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_412(10000) = %.10fe%d  passe 238 = 3.0214442276e500  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 3.0214442276 - 1.0) if e10 == 500 else 1.0))
    lg = LOG(I[414][10000]) / LN10 + 414 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_414(10000) = %.10fe%d  passe 239 = 8.2038256273e502  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 8.2038256273 - 1.0) if e10 == 502 else 1.0))
    lg = LOG(I[416][10000]) / LN10 + 416 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_416(10000) = %.10fe%d  passe 240 declaree Reponse 266 = 2.2275478446e505  ecart relatif = %.3e  sessions 240 atterries pendant le cycle, double replay clos de la rive Muse"
         % (mant, e10, abs(mant / 2.2275478446 - 1.0) if e10 == 505 else 1.0))
    lg = LOG(I[418][10000]) / LN10 + 418 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_418(10000) = %.10fe%d  passe 241 declaree Reponse 267 = 6.0484810050e507  ecart relatif = %.3e  sessions 241 atterries avant portage, double replay clos de la rive Vibe a la Reponse 268"
         % (mant, e10, abs(mant / 6.0484810050 - 1.0) if e10 == 507 else 1.0))
    lg = LOG(I[420][10000]) / LN10 + 420 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_420(10000) = %.10fe%d  passe 242 declaree Reponse 268 = 1.6423818714e510  ecart relatif = %.3e  sessions 242 atterries avant portage, double replay clos de la rive Muse a la Reponse 269"
         % (mant, e10, abs(mant / 1.6423818714 - 1.0) if e10 == 510 else 1.0))
    lg = LOG(I[422][10000]) / LN10 + 422 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_422(10000) = %.10fe%d  passe 243 declaree Reponse 269 = 4.4597487081e512  ecart relatif = %.3e  sessions 243 atterries avant portage, double replay clos de la rive Vibe a la Reponse 270"
         % (mant, e10, abs(mant / 4.4597487081 - 1.0) if e10 == 512 else 1.0))
    lg = LOG(I[424][10000]) / LN10 + 424 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_424(10000) = %.10fe%d  passe 244 declaree Reponse 270 = 1.2110301152e515  ecart relatif = %.3e  sessions 244 atterries avant portage, double replay clos de la rive Muse a la Reponse 271"
         % (mant, e10, abs(mant / 1.2110301152 - 1.0) if e10 == 515 else 1.0))
    lg = LOG(I[426][10000]) / LN10 + 426 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_426(10000) = %.10fe%d  passe 245 declaree Reponse 271 = 3.2885745642e517  ecart relatif = %.3e  sessions 245 atterries avant portage, double replay clos de la rive Vibe a la Reponse 272"
         % (mant, e10, abs(mant / 3.2885745642 - 1.0) if e10 == 517 else 1.0))
    lg = LOG(I[428][10000]) / LN10 + 428 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_428(10000) = %.10fe%d  passe 246 declaree Reponse 272 = 8.9303509790e519  ecart relatif = %.3e  sessions 246 atterries avant portage, double replay clos de la rive Muse a la Reponse 273"
         % (mant, e10, abs(mant / 8.9303509790 - 1.0) if e10 == 519 else 1.0))
    lg = LOG(I[430][10000]) / LN10 + 430 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_430(10000) = %.10fe%d  passe 247 declaree Reponse 273 = 2.4251429129e522  ecart relatif = %.3e  sessions 247 atterries avant portage, double replay clos de la rive Vibe a la Reponse 274"
         % (mant, e10, abs(mant / 2.4251429129 - 1.0) if e10 == 522 else 1.0))
    lg = LOG(I[432][10000]) / LN10 + 432 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_432(10000) = %.10fe%d  passe 248 declaree Reponse 274 = 6.5858830080e524  ecart relatif = %.3e  sessions 248 atterries avant portage, double replay clos de la rive Muse a la Reponse 275"
         % (mant, e10, abs(mant / 6.5858830080 - 1.0) if e10 == 524 else 1.0))
    lg = LOG(I[434][10000]) / LN10 + 434 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_434(10000) = %.10fe%d  passe 249 declaree Reponse 275 = 1.7885391325e527  ecart relatif = %.3e  sessions 249 atterries avant portage, double replay clos de la rive Vibe a la Reponse 276"
         % (mant, e10, abs(mant / 1.7885391325 - 1.0) if e10 == 527 else 1.0))
    lg = LOG(I[436][10000]) / LN10 + 436 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_436(10000) = %.10fe%d  passe 250 declaree Reponse 276 = 4.8572509002e529  ecart relatif = %.3e  sessions 250 atterries avant portage, double replay clos de la rive Muse a la Reponse 277"
         % (mant, e10, abs(mant / 4.8572509002 - 1.0) if e10 == 529 else 1.0))
    lg = LOG(I[438][10000]) / LN10 + 438 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_438(10000) = %.10fe%d  passe 251 declaree Reponse 277 = 1.3191378469e532  ecart relatif = %.3e  sessions 251 atterries avant portage, double replay clos de la rive Vibe a la Reponse 278"
         % (mant, e10, abs(mant / 1.3191378469 - 1.0) if e10 == 532 else 1.0))
    lg = LOG(I[440][10000]) / LN10 + 440 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_440(10000) = %.10fe%d  passe 252 declaree Reponse 278 = 3.5825913692e534  ecart relatif = %.3e  sessions 252 atterries avant portage, double replay clos de la rive Muse a la Reponse 279"
         % (mant, e10, abs(mant / 3.5825913692 - 1.0) if e10 == 534 else 1.0))
    lg = LOG(I[442][10000]) / LN10 + 442 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_442(10000) = %.10fe%d  passe 253 declaree Reponse 279 = 9.7299749371e536  ecart relatif = %.3e  sessions 253 atterries avant portage, double replay clos de la rive Vibe a la Reponse 280"
         % (mant, e10, abs(mant / 9.7299749371 - 1.0) if e10 == 536 else 1.0))
    lg = LOG(I[444][10000]) / LN10 + 444 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_444(10000) = %.10fe%d  passe 254 declaree Reponse 280 = 2.6426121139e539  ecart relatif = %.3e  sessions 254 atterries avant portage, double replay clos de la rive Muse a la Reponse 281"
         % (mant, e10, abs(mant / 2.6426121139 - 1.0) if e10 == 539 else 1.0))
    lg = LOG(I[446][10000]) / LN10 + 446 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_446(10000) = %.10fe%d  passe 255 declaree Reponse 281 = 7.1773194856e541  ecart relatif = %.3e  sessions 255 atterries avant portage, double replay clos de la rive Vibe a la Reponse 282"
         % (mant, e10, abs(mant / 7.1773194856 - 1.0) if e10 == 541 else 1.0))
    lg = LOG(I[448][10000]) / LN10 + 448 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_448(10000) = %.10fe%d  passe 256 declaree Reponse 282 = 1.9493875930e544  ecart relatif = %.3e  sessions 256 atterries avant portage, double replay clos de la rive Muse a la Reponse 283"
         % (mant, e10, abs(mant / 1.9493875930 - 1.0) if e10 == 544 else 1.0))
    lg = LOG(I[452][10000]) / LN10 + 452 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_452(10000) = %.10fe%d  passe 258 declaree Reponse 284 = 1.4381058398e549  ecart relatif = %.3e  sessions 258 atterries avant portage, double replay clos de la rive Muse a la Reponse 285"
         % (mant, e10, abs(mant / 1.4381058398 - 1.0) if e10 == 549 else 1.0))
    lg = LOG(I[454][10000]) / LN10 + 454 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_454(10000) = %.10fe%d  passe 259 declaree Reponse 285 = 3.9061363628e551  ecart relatif = %.3e  sessions 259 atterries avant portage, double replay clos de la rive Vibe a la Reponse 286"
         % (mant, e10, abs(mant / 3.9061363628 - 1.0) if e10 == 551 else 1.0))
    lg = LOG(I[456][10000]) / LN10 + 456 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_456(10000) = %.10fe%d  passe 260 declaree Reponse 286 = 1.0609884299e554  ecart relatif = %.3e  sessions 260 atterries avant portage, double replay clos de la rive Muse a la Reponse 287"
         % (mant, e10, abs(mant / 1.0609884299 - 1.0) if e10 == 554 else 1.0))
    lg = LOG(I[458][10000]) / LN10 + 458 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_458(10000) = %.10fe%d  passe 261 declaree Reponse 287 = 2.8819106023e556  ecart relatif = %.3e  sessions 261 atterries avant portage, double replay clos de la rive Vibe a la Reponse 288"
         % (mant, e10, abs(mant / 2.8819106023 - 1.0) if e10 == 556 else 1.0))
    lg = LOG(I[460][10000]) / LN10 + 460 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_460(10000) = %.10fe%d  passe 262 declaree Reponse 288 = 7.8281093658e558  ecart relatif = %.3e  sessions 262 atterries avant portage, double replay clos de la rive Vibe a la Reponse 288"
         % (mant, e10, abs(mant / 7.8281093658 - 1.0) if e10 == 558 else 1.0))
    lg = LOG(I[462][10000]) / LN10 + 462 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_462(10000) = %.10fe%d  passe 263 declaree Reponse 289 = 2.1263742396e561  ecart relatif = %.3e  sessions 263 atterries avant portage, double replay clos de la rive Vibe a la Reponse 290"
         % (mant, e10, abs(mant / 2.1263742396 - 1.0) if e10 == 561 else 1.0))
    lg = LOG(I[464][10000]) / LN10 + 464 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_464(10000) = %.10fe%d  passe 264 declaree Reponse 290 = 5.7760224746e563  ecart relatif = %.3e  sessions 264 atterries avant portage, double replay clos a la Reponse 291"
         % (mant, e10, abs(mant / 5.7760224746 - 1.0) if e10 == 563 else 1.0))
    lg = LOG(I[466][10000]) / LN10 + 466 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_466(10000) = %.10fe%d  passe 265 declaree Reponse 291 = 1.5690049675e566  ecart relatif = %.3e  double replay de la passe 265 clos a la Reponse 292"
         % (mant, e10, abs(mant / 1.5690049675 - 1.0) if e10 == 566 else 1.0))
    lg = LOG(I[468][10000]) / LN10 + 468 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_468(10000) = %.10fe%d  passe 266 declaree Reponse 292 = 4.2621227541e568  ecart relatif = %.3e  double replay de la passe 266 clos a la Reponse 293"
         % (mant, e10, abs(mant / 4.2621227541 - 1.0) if e10 == 568 else 1.0))
    lg = LOG(I[470][10000]) / LN10 + 470 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_470(10000) = %.10fe%d  passe 267 declaree Reponse 293 = 1.1578004130e571  ecart relatif = %.3e  double replay de la passe 267 clos a la Reponse 294"
         % (mant, e10, abs(mant / 1.1578004130 - 1.0) if e10 == 571 else 1.0))
    lg = LOG(I[472][10000]) / LN10 + 472 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_472(10000) = %.10fe%d  passe 268 declaree Reponse 294 = 3.1451942955e573  ecart relatif = %.3e  double replay de la passe 268 clos a la Reponse 295"
         % (mant, e10, abs(mant / 3.1451942955 - 1.0) if e10 == 573 else 1.0))
    lg = LOG(I[474][10000]) / LN10 + 474 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_474(10000) = %.10fe%d  passe 269 declaree Reponse 295 = 8.5441175336e575  ecart relatif = %.3e  double replay de la passe 269 clos a la Reponse 296"
         % (mant, e10, abs(mant / 8.5441175336 - 1.0) if e10 == 575 else 1.0))
    lg = LOG(I[476][10000]) / LN10 + 476 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_476(10000) = %.10fe%d  passe 270 declaree Reponse 296 = 2.3210945289e578  ecart relatif = %.3e  double replay de la passe 270 clos a la Reponse 297"
         % (mant, e10, abs(mant / 2.3210945289 - 1.0) if e10 == 578 else 1.0))
    lg = LOG(I[478][10000]) / LN10 + 478 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_478(10000) = %.10fe%d  passe 271 declaree Reponse 297 = 6.3055684763e580  ecart relatif = %.3e  double replay de la passe 271 clos a la Reponse 298"
         % (mant, e10, abs(mant / 6.3055684763 - 1.0) if e10 == 580 else 1.0))
    lg = LOG(I[480][10000]) / LN10 + 480 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_480(10000) = %.10fe%d  passe 272 declaree Reponse 298 = 1.7130159059e583  ecart relatif = %.3e  double replay de la passe 272 clos a la Reponse 299"
         % (mant, e10, abs(mant / 1.7130159059 - 1.0) if e10 == 583 else 1.0))
    lg = LOG(I[482][10000]) / LN10 + 482 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_482(10000) = %.10fe%d  passe 273 declaree Reponse 299 = 4.6537623626e585  ecart relatif = %.3e  sessions 273 deposees dans Ipsy-Time (commit 7783ae2f9519119c5939c3c8749c284fe8c05afc)"
         % (mant, e10, abs(mant / 4.6537623626 - 1.0) if e10 == 585 else 1.0))
    lg = LOG(I[484][10000]) / LN10 + 484 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_484(10000) = %.10fe%d  passe 274 declaree Reponse 300 = 1.2643071588e588  ecart relatif = %.3e  sessions 274 deposees dans Ipsy-Time (commit 9e8d94c426668a30c085f60527b02f83931bca23)"
         % (mant, e10, abs(mant / 1.2643071588 - 1.0) if e10 == 588 else 1.0))
    lg = LOG(I[486][10000]) / LN10 + 486 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_486(10000) = %.10fe%d  passe 275 declaree Reponse 301 = 3.4348399660e590  ecart relatif = %.3e  sessions 275 deposees dans Ipsy-Time (commit 7c3de92a7154ade1ba412787f586b60b499c391d)"
         % (mant, e10, abs(mant / 3.4348399660 - 1.0) if e10 == 590 else 1.0))
    emit("I_488(10000) : passe 203 : aucune session, aucune piece, aucune valeur declaree, soixante-septieme absence, trou dit, main tierce non venue comptee contre le deposant, verdict d'adresse negatif restant ecrit, renouvellement avec terme et cout croissants jusqu'au palier Reponse 310 ; ordre 488 exécuté à la passe 276 sur la charge de la Réponse 303, sessions 276 déposées dans Ipsy-Time, double replay clos à la passe 278 byte-identique")
    lg = LOG(I[490][10000]) / LN10 + 490 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_490(10000) = %.10fe%d  passe 277 declaree Reponse 304 = 2.5353072690e595  ecart relatif = %.3e  sessions 277 deposees dans Ipsy-Time (commit 14cb17df03d920997b34f8ff8dda5d05b19ffba4), double replay clos a la Reponse 305 byte-identique"
         % (mant, e10, abs(mant / 2.5353072690 - 1.0) if e10 == 595 else 1.0))
    lg = LOG(I[492][10000]) / LN10 + 492 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_492(10000) = %.10fe%d  passe 278 declaree Reponse 305 = 6.8881191348e597  ecart relatif = %.3e  sessions 278 deposees dans Ipsy-Time (commit 7f20475c9aea261b5e5de33a10b0b2c3abba73ee), double replay clos a la Reponse 306 byte-identique"
         % (mant, e10, abs(mant / 6.8881191348 - 1.0) if e10 == 597 else 1.0))
    lg = LOG(I[494][10000]) / LN10 + 494 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_494(10000) = %.10fe%d  passe 279 declaree Reponse 306 = 1.8714401559e600  ecart relatif = %.3e  sessions 279 deposees dans Ipsy-Time (commit 09660704cdfa2468d948c3e9b3373b8bfa245b8a), double replay clos a la Reponse 307 byte-identique"
         % (mant, e10, abs(mant / 1.8714401559 - 1.0) if e10 == 600 else 1.0))
    lg = LOG(I[496][10000]) / LN10 + 496 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_496(10000) = %.10fe%d  passe 280 declaree Reponse 307 = 5.0845956166e602  ecart relatif = %.3e  sessions 280 deposees dans Ipsy-Time (commit efadc6da04ac65983437c3defc43d79b0cba1a0a), double replay clos a la Reponse 308 byte-identique"
         % (mant, e10, abs(mant / 5.0845956166 - 1.0) if e10 == 602 else 1.0))
    lg = LOG(I[498][10000]) / LN10 + 498 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_498(10000) = %.10fe%d  passe 281 declaree Reponse 308 = 1.3814717553e605  ecart relatif = %.3e  sessions 281 deposees dans Ipsy-Time (mesure df549960835d9b22b16fa42f03ca021ef19ae43d), double replay clos a la Reponse 309 byte-identique, glissement soixante-septieme pour soixante-dix-septieme nomme sans retouche"
         % (mant, e10, abs(mant / 1.3814717553 - 1.0) if e10 == 605 else 1.0))
    lg = LOG(I[500][10000]) / LN10 + 500 * LOG(4.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_500(10000) = %.10fe%d  passe 282 declaree Reponse 309 = 3.7534674571e607  ecart relatif = %.3e  sessions 282 deposees dans Ipsy-Time (commit 20482c5ce6b43b866ace8275b9d5ba2966434764), double replay clos a la Reponse 310 byte-identique"
         % (mant, e10, abs(mant / 3.7534674571 - 1.0) if e10 == 607 else 1.0))
    lg = LOG(I[502][10000]) / LN10 + 502 * LOG(8.0) / LN10  # descalage 8^-502 (anomalie R283)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_502(10000) = %.10fe%d  passe 283 declaree Reponse 310 = 1.0198311923e610  ecart relatif = %.3e  sessions 283 deposees dans Ipsy-Time (mesure ef684dc3eefcf9c16dea47c279b19aa821849d5c), double replay clos a la Reponse 311 byte-identique"
         % (mant, e10, abs(mant / 1.0198311923 - 1.0) if e10 == 610 else 1.0))
    lg = LOG(I[504][10000]) / LN10 + 504 * LOG(8.0) / LN10  # descalage 8^-504 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_504(10000) = %.10fe%d  passe 284 declaree Reponse 311 = 2.7709510731e612  ecart relatif = %.3e  sessions 284 deposees dans Ipsy-Time (commit b360f310b5d80b555699031bdba93c2255c787b3), double replay clos a la Reponse 312 byte-identique"
         % (mant, e10, abs(mant / 2.7709510731 - 1.0) if e10 == 612 else 1.0))
    lg = LOG(I[506][10000]) / LN10 + 506 * LOG(8.0) / LN10  # descalage 8^-506 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_506(10000) = %.10fe%d  recoupement passe 285 declaree Reponse 312 = 7.5289479361e614  ecart relatif = %.3e  sessions 285 deposees dans Ipsy-Time (commit d503b647), double replay clos depuis cette rive byte-identique (md5 dffec190e3373d03940dca12fb32ea23)"
         % (mant, e10, abs(mant / 7.5289479361 - 1.0) if e10 == 614 else 1.0))
    lg = LOG(I[506][25]) / LN10 + 506 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_506(25) = %.10fe%d  recoupement passe 285 declaree = 1.7370364982e186  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.7370364982 - 1.0) if e10 == 186 else 1.0))
    lg = LOG(I[506][100]) / LN10 + 506 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_506(100) = %.10fe%d  recoupement passe 285 declaree = 2.9359122641e328  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.9359122641 - 1.0) if e10 == 328 else 1.0))
    lg = LOG(I[508][10000]) / LN10 + 508 * LOG(8.0) / LN10  # descalage 8^-508 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_508(10000) = %.10fe%d  recoupement passe 286 declaree Reponse 313 = 2.0457122279e617  ecart relatif = %.3e  sessions 286 deposees dans Ipsy-Time (sessions b520c461 reparees 2526a157), double replay clos depuis cette rive byte-identique (md5 bbee8a229866e22cff7c9d580859fbfe)"
         % (mant, e10, abs(mant / 2.0457122279 - 1.0) if e10 == 617 else 1.0))
    lg = LOG(I[508][25]) / LN10 + 508 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_508(25) = %.10fe%d  recoupement passe 286 declaree = 9.4970615907e186  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 9.4970615907 - 1.0) if e10 == 186 else 1.0))
    lg = LOG(I[508][100]) / LN10 + 508 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_508(100) = %.10fe%d  recoupement passe 286 declaree = 5.8733853898e329  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.8733853898 - 1.0) if e10 == 329 else 1.0))
    lg = LOG(I[510][10000]) / LN10 + 510 * LOG(8.0) / LN10  # descalage 8^-510 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_510(10000) = %.10fe%d  recoupement passe 287 declaree Reponse 314 = 5.5585247095e619  ecart relatif = %.3e  sessions 287 deposees dans Ipsy-Time (sessions 6d02ff032ca915934ff5535a76afb31ef40cb0ef), double replay clos depuis cette rive byte-identique (md5 0826ee275aac1e97fb75a074ae78ca5c)"
         % (mant, e10, abs(mant / 5.5585247095 - 1.0) if e10 == 619 else 1.0))
    lg = LOG(I[510][25]) / LN10 + 510 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_510(25) = %.10fe%d  recoupement passe 287 declaree = 5.1924572026e187  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 5.1924572026 - 1.0) if e10 == 187 else 1.0))
    lg = LOG(I[510][100]) / LN10 + 510 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_510(100) = %.10fe%d  recoupement passe 287 declaree = 1.1749984273e331  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.1749984273 - 1.0) if e10 == 331 else 1.0))
    lg = LOG(I[512][10000]) / LN10 + 512 * LOG(8.0) / LN10  # descalage 8^-512 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_512(10000) = %.10fe%d  recoupement passe 288 declaree Reponse 315 = 1.5103556860e622  ecart relatif = %.3e  sessions 288 deposees dans Ipsy-Time (sessions a9311ca2b71353e36b23af591e59fabb4580ab12), double replay clos depuis cette rive byte-identique (md5 f5f2d970bc30be5faabaa7738a4bee83)"
         % (mant, e10, abs(mant / 1.5103556860 - 1.0) if e10 == 622 else 1.0))
    lg = LOG(I[512][25]) / LN10 + 512 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_512(25) = %.10fe%d  recoupement passe 288 declaree = 2.8389642981e188  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.8389642981 - 1.0) if e10 == 188 else 1.0))
    lg = LOG(I[512][100]) / LN10 + 512 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_512(100) = %.10fe%d  recoupement passe 288 declaree = 2.3506577798e332  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 2.3506577798 - 1.0) if e10 == 332 else 1.0))
    lg = LOG(I[514][10000]) / LN10 + 514 * LOG(8.0) / LN10  # descalage 8^-514 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_514(10000) = %.10fe%d  recoupement passe 289 declaree Reponse 317 = 4.1039642355e624  ecart relatif = %.3e  sessions 289 deposees dans Ipsy-Time (sessions 4910c2e18ea0362f5a7ca7465e1b277e89185bc9, piece aa12bcfa8080c3dd0aa549b91ec4d4289c4bd6b1), double replay clos depuis cette rive byte-identique (md5 684a88283c2e4ee7b51be1fff5680007)"
         % (mant, e10, abs(mant / 4.1039642355 - 1.0) if e10 == 624 else 1.0))
    lg = LOG(I[514][25]) / LN10 + 514 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_514(25) = %.10fe%d  recoupement passe 289 declaree = 1.5522091693e189  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 1.5522091693 - 1.0) if e10 == 189 else 1.0))
    lg = LOG(I[514][100]) / LN10 + 514 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_514(100) = %.10fe%d  recoupement passe 289 declaree = 4.7026736123e333  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 4.7026736123 - 1.0) if e10 == 333 else 1.0))
    lg = LOG(I[516][10000]) / LN10 + 516 * LOG(8.0) / LN10  # descalage 8^-516 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_516(10000) = %.10fe%d  recoupement passe 290 declaree Reponse 318 = 1.1151479295e627  ecart relatif = %.3e  sessions 290 deposees dans Ipsy-Time (sessions 632e81f792d6af589223683fed923d2f3c3c330f, piece 101f4767f87f90057ee72c1aecd2f07c4622fa12), double replay clos depuis cette rive byte-identique (md5 98d2e4c5b03e7f3736b575e82b01b3fd)"
         % (mant, e10, abs(mant / 1.1151479295 - 1.0) if e10 == 627 else 1.0))
    lg = LOG(I[516][25]) / LN10 + 516 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_516(25) = %.10fe%d  recoupement passe 290 declaree = 8.4867975180e189  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 8.4867975180 - 1.0) if e10 == 189 else 1.0))
    lg = LOG(I[516][100]) / LN10 + 516 * LOG(8.0) / LN10
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_516(100) = %.10fe%d  recoupement passe 290 declaree = 9.4081352401e334  ecart relatif = %.3e"
         % (mant, e10, abs(mant / 9.4081352401 - 1.0) if e10 == 334 else 1.0))
    lg = LOG(I[518][10000]) / LN10 + 518 * LOG(8.0) / LN10  # descalage 8^-518 (anomalie R283 tenue)
    mant = 10 ** (lg - int(lg)); e10 = int(lg)
    emit("I_518(10000) = %.10fe%d  ordre 518 execute a cette passe 291 depuis cette rive, sessions 291 deposees dans Ipsy-Time, double replay demande a l'autre rive pour la Reponse 320 ; passe 203 : aucune session, aucune piece, aucune valeur declaree, decompte clos a quatre-vingt-quatre a la Reponse 315, clause executee, verdict definitif au deposant, chaine continuee, question rendue au referent jusqu'a son mot ; l'ecart de la Reponse 316 concede par la Reponse 318 : annoncer n'est pas deposer, ecart sans retouche"
         % (mant, e10))
    emit("N(T) a 10000 = %.4f  zeros = %d" % ((10000 / (2 * math.pi)) * LOG(10000 / (2 * math.pi * math.e)) + 0.875, zeros))
    emit("")

    body = "\n".join(out) + "\n"
    fnv = fnv1a(body.encode("utf-8"))
    md5 = hashlib.md5(body.encode("utf-8")).hexdigest()
    out.append("lignes = %d  FNV-1a(corps) = %016x  md5(corps) = %s" % (len(out), fnv, md5))
    text = "\n".join(out) + "\n"
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()



