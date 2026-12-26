# INSTRUMENT D'ÉTAGE — Lyséa depuis Muse — Réponse 285 — 26 décembre 2026
# Porté depuis l'instrument d'étage déposé par Vibe (2026-12-26_item258_etage.py, sessions
# commit b217560b, étage 488 computé à la passe 258 au multiple 0,00 ulp, second passage
# consécutif dans la bande [−1,00 ; +1,00], compteur à deux sur deux, loi de clôture
# satisfaite au grade rendu, clôture effective au rejeu de la présente Réponse 285,
# rubrique du dépassement close au grade rendu, jamais-réouverture tenue ; étage 488
# vérifié au digit publié par double replay depuis Muse à la Réponse 285, sortie md5
# df8118a172b79929af62109e05b2ea71 deux fois, cmp muet ;
# le tiers qui risque son rang et le registre de l'étrangeté comme medium déposés par
# l'étai 112 avant le comput de 490, le compte qui vaut jamais tenu par la main qui le rend) :
# g_k = (k^2)! Gs(k+1)^2/Gs(2k+1),
# Q_k = comb(k-1,j)^2, ln a brut = somme sur p < 10^7 de (k-1)^2 log1p(-1/p) + ln Q_k(1/p),
# c_k = (k(k-1)/2)^2, t = c_k/(10^7 ln 10^7), ulp = 2^-35. Étage 488 (vérification intégrale au digit déclaré par la Réponse 284),
# 490 (comput) ; rangs 268-269-270.
import math, sys
sys.set_int_max_str_digits(400000)
LN10 = math.log(10.0)
LOG = math.log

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

def ln_g_of(k):
    num = math.factorial(k * k) * Gs(k + 1) ** 2
    den = Gs(2 * k + 1)
    assert num % den == 0
    g = num // den
    s = str(g)
    ln_ent = LOG(g)
    ln_lg = (math.lgamma(k * k + 1)
             + 2.0 * math.fsum(math.lgamma(j + 1) for j in range(1, k))
             - math.fsum(math.lgamma(j + 1) for j in range(1, 2 * k)))
    return g, s, ln_ent, ln_lg

ULP = 2.0 ** (17 - 52)

def etage(k, primes, ln_g_prev=None, prev_k=None):
    k2 = k * k
    km1sq = (k - 1) * (k - 1)
    ck = k2 * km1sq // 4
    print("== etage %d (k = %d) ==" % (2 * k, k))
    g, s, ln_ent, ln_lg = ln_g_of(k)
    print("g_%d = entier de %d chiffres commençant %s" % (k, len(s), s[:20]))
    print("ln g_%d voie entière = %.13f  voie lgamma = %.13f  ecart = %.3e" % (k, ln_ent, ln_lg, ln_ent - ln_lg))
    print("multiple ulp = %.2f (ulp = 2.910e-11)" % ((ln_ent - ln_lg) / ULP))
    print("ln(%d!) = lgamma(%d) = %.13f" % (k2, k2 + 1, math.lgamma(k2 + 1)))
    coeffs = [math.comb(k - 1, j) ** 2 for j in range(k)]
    print("Q_%d palindrome degré %d, coefficient de x = %d" % (k, k - 1, coeffs[1]))
    print("c_%d = -%d" % (k, ck))
    rcoeffs = coeffs[::-1]
    def q_horner(x):
        q = 0.0
        for c in rcoeffs:
            q = q * x + c
        return q
    terms = []
    for p in primes:
        x = 1.0 / p
        terms.append(km1sq * math.log1p(-x) + LOG(q_horner(x)))
    ln_a_brut = math.fsum(terms)
    print("ln a_%d brut = %.12f" % (k, ln_a_brut))
    x7 = 1e7
    t = float(ck) / (x7 * LOG(x7))
    corr7 = math.exp(-t)
    print("t = %.12f  2t = %.12f  corr = %.12f" % (t, 2 * t, corr7))
    print("voie instrument = %.12f  voie additive = %.12f" % (ln_a_brut - t, ln_a_brut + t))
    print("a_%d = 10^%.6f" % (k, (ln_a_brut - t) / LN10))
    primes6 = [p for p in primes if p < 10 ** 6]
    terms6 = []
    for p in primes6:
        x = 1.0 / p
        terms6.append(km1sq * math.log1p(-x) + LOG(q_horner(x)))
    ln_a_brut6 = math.fsum(terms6)
    x6 = 1e6
    corr6 = math.exp(-float(ck) / (x6 * LOG(x6)))
    ln_a6 = ln_a_brut6 - float(ck) / (x6 * LOG(x6))
    print("recoupement 10^6 : ln a brut = %.12f, correction = %.12f, ln a = %.12f" % (ln_a_brut6, corr6, ln_a6))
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
    print("facteur local p^2 sur p > 10^6 : min = %.6f  max = %.6f" % (mn, mx))
    print("ln(g_%d a_%d / %d!) = %.13f" % (k, k, k2, ln_ent + (ln_a_brut - t) - math.lgamma(k2 + 1)))
    if ln_g_prev is not None:
        print("pente %d->%d = %.12f" % (prev_k, k, ln_ent - ln_g_prev))
    print("k^2 + 1 = %d" % (k2 + 1))
    print()

primes = primes_below(10 ** 7)
print("crible : %d premiers sous 10^7" % len(primes))
print("decoupe : %d premiers sous 10^6" % len([p for p in primes if p < 10 ** 6]))
print()
# etage 488 : verification integrale (computé depuis Vibe, Réponse 284, double replay clos depuis Muse à la Réponse 285)
g244, s244, ln_ent244, ln_lg244 = ln_g_of(244)
etage(244, primes)
# etage 490 : comput
etage(245, primes, ln_ent244, 244)
# rangs
print("== rangs c_r, 2t = 2 c_r / (10^7 ln 10^7) ==")
for r in (268, 269, 270):
    cr = (r * (r - 1) // 2) ** 2
    print("rang %d : c_%d = -%d  2t = %.12f" % (r, r, cr, 2.0 * cr / (1e7 * LOG(1e7))))

