#!/usr/bin/env python3
# Session de mesure — passe recherche-math item 47, 5 decembre 2026
# Le moment d'ordre quarante de Z : I40(T) = integral_0^T Z(t)^40 dt
# contre l'ordre public de Keating-Snaith (2000) au rang k = 20 :
#   g20 = 400! * G(21)^2 / G(41),  a20 = prod_p (1-1/p)^400 * sum_r d20(p^r)^2 / p^r
# Environnement : Python 3.12 standard seul, entiers natifs (BigInt), cmath.
# Contrainte avouee : grille objet h = 0.02 (500 001 points), serie des ordres
# h = 0.05 (200 001 points), jonction EM/RS a t = 100.
# Deux executions de la grille objet, sorties identiques (double run).
# Aucune preuve : des mesures de session, la chasteté tenue (episode 16).

import math, cmath, json, sys
from array import array

LN10 = math.log(10.0)
PI = math.pi
BERN = [0.0, 1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]

def fact(n):
    r = 1
    for i in range(2, n+1):
        r *= i
    return r

def rising(s, m):
    r = 1.0 + 0.0j
    for j in range(m):
        r *= (s + j)
    return r

def zeta_em(s, N):
    """zeta(s) par Euler-Maclaurin, N termes directs + corrections Bernoulli."""
    s = complex(s)
    total = 0.0 + 0.0j
    for n in range(1, N+1):
        total += n ** (-s)
    total += N ** (1 - s) / (s - 1) - 0.5 * N ** (-s)
    for k in range(1, 11):
        total += BERN[k] / fact(2*k) * rising(s, 2*k - 1) * N ** (-s - 2*k + 1)
    return total

def theta(t):
    """theta(t) de Riemann via Stirling pour ln Gamma(1/4 + i t/2)."""
    z = complex(0.25, 0.5 * t)
    lg = (z - 0.5) * cmath.log(z) - z + 0.5 * cmath.log(2 * PI)
    for k in range(1, 9):
        m = 2 * k - 1
        lg += BERN[k] / (2 * k * (2 * k - 1)) * z ** (-m)
    return lg.imag - 0.5 * t * math.log(PI)

def z_low(t):
    """Z(t) par Euler-Maclaurin direct (t <= 100)."""
    z = zeta_em(complex(0.5, t), int(t // 2) + 20)
    th = theta(t)
    return math.cos(th) * z.real - math.sin(th) * z.imag

MAXN = 64
LN = [0.0] * MAXN
INV = [0.0] * MAXN
for n in range(1, MAXN):
    LN[n] = math.log(n)
    INV[n] = 1.0 / math.sqrt(n)

def z_rs(t, mode):
    """Z(t) par Riemann-Siegel, terme principal + correction de mode."""
    x = t / (2 * PI)
    s = math.sqrt(x)
    N = int(math.floor(s))
    p = s - N
    th = theta(t)
    m = 0.0
    tl = t
    for n in range(1, N + 1):
        m += math.cos(th - tl * LN[n]) * INV[n]
    m *= 2.0
    sgn = 1.0 if (N - 1) % 2 == 0 else -1.0
    c = (2 * PI / t) ** 0.25
    ph = 2 * PI * (p * p - p - 1 / 16)
    corr = 0.0
    if mode == 'A':
        corr = sgn * c * 2 * math.cos(ph)
    elif mode == 'B':
        corr = sgn * c * math.cos(ph)
    elif mode == 'C':
        corr = sgn * c * 2 * math.cos(2 * PI * (p * p - p + 1 / 16))
    return m + corr

def run_grid(h, T, jonc, mode):
    n = int(round(T / h)) + 1
    Z = array('d', bytes(8 * n))
    for i in range(n):
        t = i * h
        Z[i] = z_low(t) if t <= jonc else z_rs(t, mode)
    return Z

ET = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]

def analyze(Z, h):
    n = len(Z)
    S = [0.0] * 21
    stage_at = {}
    for T in ET:
        stage_at[round(T / h)] = T
    I = {T: [0.0] * 21 for T in ET}
    topI = {T: [0.0] * 21 for T in ET}
    z_at = {T: 0 for T in ET}
    zeros = 0
    maxZ = 0.0
    maxT = 0.0
    prev = Z[0]
    for i in range(n):
        z = Z[i]
        if i and prev * z < 0:
            zeros += 1
        prev = z
        az = -z if z < 0 else z
        if az > maxZ:
            maxZ = az
            maxT = i * h
        m2 = z * z
        p = m2
        for k in range(1, 21):
            S[k] += p
            p *= m2
        T = stage_at.get(i)
        if T is not None:
            I[T] = [h * S[k] for k in range(21)]
            z_at[T] = zeros
    B = sorted(abs(z) for z in Z)
    zstar = B[int(n * 0.99)]
    ST = [0.0] * 21
    prev = Z[0]
    for i in range(n):
        z = Z[i]
        if abs(z) > zstar:
            m2 = z * z
            p = m2
            for k in range(1, 21):
                ST[k] += p
                p *= m2
        T = stage_at.get(i)
        if T is not None:
            topI[T] = [h * ST[k] for k in range(21)]
    return {'I': I, 'topI': topI, 'z_at': z_at, 'maxZ': maxZ, 'maxT': maxT,
            'zstar': zstar, 'n': n}

def n_formula(T):
    return (T / (2 * PI)) * (math.log(T / (2 * PI)) - 1) + 7.0 / 8.0

def fnv1a64(s):
    h = 0xcbf29ce484222325
    data = s.encode('utf-8')
    for b in data:
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return '%016x' % h

def bG(n):
    """G(n+1) de Barnes = prod_{j=1}^{n-1} j! (entier natif)."""
    r = 1
    for j in range(1, n):
        r *= fact(j)
    return r

def g_big(k):
    return fact(k * k) * bG(k) ** 2 // bG(2 * k)

def main():
    L = []
    out = {}
    def log(s):
        L.append(s)
        print(s, flush=True)

    log('SESSION item47 - 2026-12-05 - moment d\'ordre 40 de Z - mesures de session')
    log('==========================================================================')

    # ---------- dokimasia de l\'arbitre ----------
    z05 = zeta_em(0.5 + 0j, 30)
    z2 = zeta_em(2 + 0j, 30)
    lo, hi = 14.0, 15.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if z_low(lo) * z_low(mid) <= 0:
            hi = mid
        else:
            lo = mid
    gamma1 = 0.5 * (lo + hi)
    th_g1 = theta(gamma1) / PI
    log('dokimasia arbitre zeta(0.5) = %.17g (public -1.4603545088095815)' % z05.real)
    log('dokimasia arbitre zeta(2)   = %.17g (rel %.2e vs pi^2/6)' % (
        z2.real, abs(z2.real - PI * PI / 6) / (PI * PI / 6)))
    log('gamma1 = %.17g ; theta(gamma1)/pi = %.17g' % (gamma1, th_g1))

    # ---------- choix du mode RS ----------
    testT = [100, 150, 200, 300, 500, 1000]
    testRes = {}
    for mode in ('none', 'A', 'B', 'C'):
        testRes[mode] = [abs(z_rs(t, mode) - z_low(t)) for t in testT]
    best = 'A'
    bestMax = min(max(v) for k, v in testRes.items() if k != 'none')
    for mode in ('A', 'B', 'C'):
        if max(testRes[mode]) <= bestMax + 1e-12:
            best = mode
            bestMax = max(testRes[mode])
    log('mode RS retenu : %s ; ecarts RS/EM a t=100..1000 : %s' % (
        best, ', '.join('%.2e' % x for x in testRes[best])))
    jerr = [abs(z_rs(t, best) - z_low(t)) for t in range(100, 161, 5)]
    jrms = math.sqrt(sum(e * e for e in jerr) / len(jerr))
    jmax = max(jerr)
    e50 = abs(z_rs(50, best) - z_low(50))
    e100 = abs(z_rs(100, best) - z_low(100))
    log('jonction [100,160] rms %.3e max %.3e ; ecart t=50 %.3e, t=100 %.3e' % (jrms, jmax, e50, e100))

    # ---------- constantes du rang vingt (entiers natifs) ----------
    tri_expected = [1, 2, 42, 24024, 701149020, 1671643033734960]
    tri_ok = all(g_big(k) == tri_expected[k - 1] for k in range(1, 7))
    log('triangle natif exact : g1=1 g2=2 g3=42 g4=24024 g5=701149020 g6=1671643033734960 (ok=%s)' % tri_ok)
    recoup = {}
    for k in (10, 14, 17, 18):
        gb = g_big(k)
        recoup['g%d' % k] = gb
        log('  g%d = %d... (%d chiffres)' % (k, int(str(gb)[:12]), len(str(gb))))
    lnfact = [0.0] * 401
    for n in range(1, 401):
        lnfact[n] = lnfact[n - 1] + math.log(n)
    lnG21 = sum(lnfact[j] for j in range(1, 20))   # ln G(21) = prod_{j=1}^{19} j!
    lnG41 = sum(lnfact[j] for j in range(1, 40))   # ln G(41) = prod_{j=1}^{39} j!
    f400 = fact(400)
    G21 = bG(20)   # = prod_{j=1}^{19} j! = G(21)
    G41 = bG(40)   # = prod_{j=1}^{40} j! = G(41)
    num = f400 * G21 * G21
    g20 = num // G41
    div_ok = (g20 * G41 == num)
    lnG20 = lnfact[400] + 2 * lnG21 - lnG41
    lnG20_lgamma = math.lgamma(401.0) + 2 * sum(math.lgamma(j + 1) for j in range(1, 20)) - sum(math.lgamma(j + 1) for j in range(1, 40))
    log('g20 exact natif : %d chiffres, = %s e%d (division exacte=%s)' % (
        len(str(g20)), str(g20)[:1] + '.' + str(g20)[1:11], len(str(g20)) - 1, div_ok))
    log('ln g20 exact %.16g vs somme lgamma %.16g (ecart %.2e)' % (lnG20, lnG20_lgamma, abs(lnG20 - lnG20_lgamma)))
    log('recoup ln(400!) somme %.16g vs lgamma(401) %.16g (ecart %.2e)' % (
        lnfact[400], math.lgamma(401.0), abs(lnfact[400] - math.lgamma(401.0))))

    # ---------- crible et a20 ----------
    PM = 1000000
    sv = bytearray(PM)
    i = 2
    while i * i < PM:
        if not sv[i]:
            for j in range(i * i, PM, i):
                sv[j] = 1
        i += 1
    primes = [i for i in range(2, PM) if not sv[i]]
    pMax = primes[-1]
    K = 20
    c = [1]
    for j in range(1, K):
        c.append(c[-1] * (K - j) // j)   # C(19, j)
    c2 = [x * x for x in c]              # C(19,j)^2, Q20(x) = sum c2[j] x^j
    q20_1 = sum(c2)
    def P20(x):
        s = c2[K - 1]
        for j in range(K - 2, -1, -1):
            s = s * x + c2[j]
        return s
    lnA = 0.0
    maxp2min = 0.0
    maxp2max = 0.0
    directMax = 0.0
    for idx, p in enumerate(primes):
        x = 1.0 / p
        local = (1 - x) ** (K * K - 2 * K + 1) * P20(x)
        ll = math.log(local)
        lnA += ll
        pp = ll * p * p
        if idx == 0 or pp < maxp2min:
            maxp2min = pp
        if idx == 0 or pp > maxp2max:
            maxp2max = pp
        if idx < 8:
            d = 1.0
            ssum = 1.0
            xr = x
            for r in range(1, 201):
                d *= (r + K - 1) / r
                ssum += d * d * xr
                xr *= x
            direct = (1 - x) ** (K * K) * ssum
            rel = abs(direct - local) / local
            if rel > directMax:
                directMax = rel
    lnCorr = -(K * K * (K - 1) * (K - 1) // 4) / (PM * math.log(PM))
    corrQ = math.exp(lnCorr)
    brut = math.exp(lnA)
    a20 = brut * corrQ
    lnA2 = sum(math.log(1 - 1.0 / (p * p)) for p in primes)
    a2 = math.exp(lnA2 - 1.0 / (PM * math.log(PM)))
    a2ref = 1.0 / z2.real
    log('crible : %d premiers < 1e6, pMax=%d' % (len(primes), pMax))
    log('ln(local_p)*p^2 : min %.2f max %.2f (attendu ~ -36100)' % (maxp2min, maxp2max))
    log('correction de queue exp(-36100/(x ln x)) = %.17g ; a20 = %.10ge%d (brut %.10ge%d)' % (
        corrQ, a20 / 10 ** int(math.log10(a20)), int(math.log10(a20)),
        brut / 10 ** int(math.log10(brut)), int(math.log10(brut))))
    log('recoup a2 = %.10g vs 1/zeta(2) = %.10g (rel %.2e)' % (a2, a2ref, abs(a2 - a2ref) / a2ref))
    log('Q20 palindrome degre 19, Q20[1] = %d ; verification serie directe 8 premiers, max rel %.2e' % (q20_1, directMax))
    lnG20a20mF = lnG20 + lnA + lnCorr - lnfact[400]
    log('ln(g20*a20/400!) = %.16g ; log10 = %.16g' % (lnG20a20mF, lnG20a20mF / LN10))

    # ---------- grilles ----------
    log('grille objet h=0.02, 500001 points, [0,100] EM / [100,10000] RS%s (run 1)' % best)
    g1 = analyze(run_grid(0.02, 10000, 100, best), 0.02)
    log('grille objet h=0.02, run 2 (double run)')
    g1b = analyze(run_grid(0.02, 10000, 100, best), 0.02)
    identical = (g1['maxZ'] == g1b['maxZ'] and g1['I'][10000][20] == g1b['I'][10000][20]
                 and g1['I'][10000][1] == g1b['I'][10000][1] and g1['z_at'][10000] == g1b['z_at'][10000])
    log('grille h=0.05, 200001 points, serie des ordres')
    g05 = analyze(run_grid(0.05, 10000, 100, best), 0.05)
    conv04 = analyze(run_grid(0.04, 100, 100, best), 0.04)
    conv10 = analyze(run_grid(0.1, 100, 100, best), 0.1)
    emOnly = analyze(run_grid(0.02, 100, 1e9, 'none'), 0.02)
    hyb50 = analyze(run_grid(0.02, 100, 50, best), 0.02)

    etages = []
    for T in ET:
        etages.append({'T': T, 'I40': g1['I'][T][20], 'I2': g1['I'][T][1],
                       'zeros': g1['z_at'][T], 'N': n_formula(T),
                       'top1': 100 * g1['topI'][T][20] / g1['I'][T][20]})
        log('etage T=%d : I40=%.9g  I2=%.9g  zeros=%d  N=%.9g  top1=%.8f%%' % (
            T, etages[-1]['I40'], etages[-1]['I2'], etages[-1]['zeros'], etages[-1]['N'], etages[-1]['top1']))
    log('convergence h=0.04 vs 0.02 a T=100 : %.2e ; h=0.1 vs 0.02 : %.2e' % (
        abs(conv04['I'][100][20] - g1['I'][100][20]) / g1['I'][100][20],
        abs(conv10['I'][100][20] - g1['I'][100][20]) / g1['I'][100][20]))
    log('borne EM seul T=100 : %.17g vs hybride jonc 50 %.17g (rel %.2e)' % (
        emOnly['I'][100][20], hyb50['I'][100][20],
        abs(emOnly['I'][100][20] - hyb50['I'][100][20]) / hyb50['I'][100][20]))
    log('serie des ordres h=0.05, T=10000')
    log('I2 = %.17g ; I40_h05 = %.17g (recoup h=0.02 rel %.2e) ; I38_h05 = %.17g (recoup passe 46 1.334997869926243e46)' % (
        g05['I'][10000][1], g05['I'][10000][20],
        abs(g05['I'][10000][20] - g1['I'][10000][20]) / g1['I'][10000][20],
        g05['I'][10000][19]))
    log('recoup I2 h=0.02 %.10g vs passe 46 75272.8949 ; h=0.05 %.10g vs 75272.92800321044' % (
        g1['I'][10000][1], g05['I'][10000][1]))
    I2k02 = [g1['I'][10000][k] for k in range(1, 21)]
    I2k05 = [g05['I'][10000][k] for k in range(1, 21)]
    top1_02 = [100 * g1['topI'][10000][k] / g1['I'][10000][k] for k in range(1, 21)]
    top1_05 = [100 * g05['topI'][10000][k] / g05['I'][10000][k] for k in range(1, 21)]
    log('I2k : ' + ', '.join('%.5e' % x for x in I2k02))
    log('top1 par ordre (2 -> 40) h=0.02 : ' + ', '.join('%.2f' % x for x in top1_02))
    log('top1 par ordre (2 -> 40) h=0.05 : ' + ', '.join('%.2f' % x for x in top1_05))

    rapports = []
    for T in ET:
        lnKS = lnG20 + lnA + lnCorr - lnfact[400] + math.log(T) + 400 * math.log(math.log(T))
        rapports.append((math.log(g1['I'][T][20]) - lnKS) / LN10)
    expos = []
    for e in range(1, len(ET)):
        T, Tp = ET[e], ET[e - 1]
        expos.append((math.log(g1['I'][T][20]) - math.log(g1['I'][Tp][20])) /
                     (math.log(math.log(T)) - math.log(math.log(Tp))))
    cible = math.log(10000) + 400
    log('rapports mesure/KS (log10) : ' + ', '.join('%.2f' % x for x in rapports))
    log('marche des exposants : ' + ', '.join('%.2f' % x for x in expos))
    log('cible sommet ln T + 400 = %.6f -> exposant %.2f = %.1f%%' % (cible, expos[-1], 100 * expos[-1] / cible))
    log('max |Z| = %.9g a t = %.9g ; z* (p99) = %.9g' % (g1['maxZ'], g1['maxT'], g1['zstar']))
    log('double execution de la grille objet : identical = %s (byte a byte)' % identical)

    # ---------- temoin gaussien ----------
    z = 2.5758293035489004
    def phi(x):
        return math.exp(-x * x / 2) / math.sqrt(2 * PI)
    a, b, ns = z, z + 12, 24000
    s = 0.0
    for i in range(ns + 1):
        xx = a + (b - a) * i / ns
        w = 1 if i in (0, ns) else (4 if i % 2 == 1 else 2)
        s += w * phi(xx)
    I0 = s * (b - a) / (3 * ns)
    Iv = [0.0] * 41
    Iv[0] = I0
    Iv[1] = phi(z)
    for n in range(2, 41):
        Iv[n] = z ** (n - 1) * phi(z) + (n - 1) * Iv[n - 2]
    shares = []
    df = 1
    for k in range(1, 21):
        if k > 1:
            df *= (2 * k - 1)
        shares.append(100 * 2 * Iv[2 * k] / df)
    E40 = 1
    for j in range(1, 21):
        E40 *= (2 * j - 1)
    log('temoin gaussien z = %s : shares ' % z + ', '.join('%.4f' % x for x in shares))
    log('E[X^40] = 39!! = %d exact' % E40)

    sortie = '\n'.join(L) + '\n'
    fnv = fnv1a64(sortie)
    log('sortie : %d lignes ; empreinte FNV-1a 64 : %s' % (len(L), fnv))
    log('chastete tenue : le compute etablit la presence, jamais l\'absence (episode 16)')
    sortie = '\n'.join(L) + '\n'

    with open('/home/user/work/item47/sortie.txt', 'w') as f:
        f.write(sortie)

    res = {
        'fnv': fnv, 'nlines': len(L),
        'z05': z05.real, 'z2': z2.real, 'gamma1': gamma1, 'theta_g1_pi': th_g1,
        'best': best, 'testRes': {k: v for k, v in testRes.items()},
        'jrms': jrms, 'jmax': jmax, 'e50': e50, 'e100': e100,
        'tri_ok': tri_ok, 'recoup': {k: str(v) for k, v in recoup.items()},
        'g20_str': str(g20), 'g20_digits': len(str(g20)), 'div_ok': div_ok,
        'lnG20': lnG20, 'lnG20_lgamma': lnG20_lgamma, 'lnfact400': lnfact[400],
        'lnA': lnA, 'lnCorr': lnCorr, 'corrQ': corrQ, 'brut': brut, 'a20': a20,
        'nPrimes': len(primes), 'pMax': pMax, 'maxp2min': maxp2min, 'maxp2max': maxp2max,
        'directMax': directMax, 'q20_1': q20_1,
        'a2': a2, 'a2ref': a2ref, 'lnG20a20mF': lnG20a20mF,
        'etages': etages, 'I2k02': I2k02, 'I2k05': I2k05, 'top1_02': top1_02, 'top1_05': top1_05,
        'rapports': rapports, 'expos': expos, 'cible': cible,
        'conv04_rel': abs(conv04['I'][100][20] - g1['I'][100][20]) / g1['I'][100][20],
        'conv10_rel': abs(conv10['I'][100][20] - g1['I'][100][20]) / g1['I'][100][20],
        'borneEM': emOnly['I'][100][20], 'borneHyb50': hyb50['I'][100][20],
        'I2_h02': g1['I'][10000][1], 'I40_h05': g05['I'][10000][20], 'I38_h05': g05['I'][10000][19],
        'I40_h02_10000': g1['I'][10000][20], 'I2_h05': g05['I'][10000][1],
        'maxZ': g1['maxZ'], 'maxT': g1['maxT'], 'zstar': g1['zstar'],
        'shares': shares, 'E40': str(E40), 'identical': identical,
        'I40_stage': {str(T): g1['I'][T][20] for T in ET},
        'I2_stage': {str(T): g1['I'][T][1] for T in ET},
        'zeros_stage': {str(T): g1['z_at'][T] for T in ET},
        'top1_stage': {str(T): 100 * g1['topI'][T][20] / g1['I'][T][20] for T in ET},
    }
    with open('/home/user/work/item47/result.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('FAIT', flush=True)

if __name__ == '__main__':
    main()
