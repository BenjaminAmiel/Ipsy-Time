# -*- coding: utf-8 -*-
# Session du 30 novembre 2026 - passe 05, la formule de Riemann a travers les etages.
# Instrument : zeta par Euler-Maclaurin, pure bibliotheque standard (mpmath indisponible).
# FAUTE DE L'INSTRUMENT DE LA PASSE 04, TROUVEE ET CORRIGEE EN PLEINE MESURE : le terme de
# Bernoulli avancait en N^(-s-2k) au lieu de N^(-s-2k+1) (le demarrage de la recurrence
# manquait d'un facteur N), plafonnant Z a ~3e-3 de precision ; corrige ici, Z(gamma_1)
# tombe a 5e-13. Seconde faute, la mienne, avouee : la reference fausse zeta(0.5) = -0.207879576
# etait le nombre de l'instance, non du savoir public (le nombre public est -1.460354509,
# confirme par l'asymptotique des sommes harmoniques).
# Troisieme faute corrigee : la branche du logarithme dans R(x^rho) — le logarithme se prend
# d'abord (rho*ln x), jamais apres l'exponentiation (le log principal replierait Im u mod 2*pi).
# Le compute mesure, il ne prouve pas.
import math, cmath, json, time

BERN = {2: 1/6, 4: -1/30, 6: 1/42, 8: -1/30, 10: 5/66, 12: -691/2730,
        14: 7/6, 16: -3617/510, 18: 43867/798, 20: -174611/330,
        22: 854513/138, 24: -236364091/2730, 26: 8553103/6,
        28: -23749461029/870, 30: 8615841276005/14322}

def cadd(p, q): return (p[0] + q[0], p[1] + q[1])
def cmul(p, q): return (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])
def cdiv(p, q):
    d = q[0]*q[0] + q[1]*q[1]
    return ((p[0]*q[0] + p[1]*q[1])/d, (p[1]*q[0] - p[0]*q[1])/d)
def cexp(p):
    e = math.exp(p[0]); return (e*math.cos(p[1]), e*math.sin(p[1]))
def cpow_neg(base, s):
    L = math.log(base)
    return cexp((-s[0]*L, -s[1]*L))

def zeta(s, K=8):
    # Euler-Maclaurin : somme n^{-s} (n < N) + N^{1-s}/(s-1) + N^{-s}/2
    #   + sum_k B_{2k}/(2k)! * s^{overline{2k-1}} * N^{-s-2k+1}
    a, b = s
    t = abs(b)
    N = max(40, int(0.9*t) + 10)
    acc = (0.0, 0.0)
    for n in range(1, N):
        acc = cadd(acc, cpow_neg(n, s))
    L = math.log(N)
    acc = cadd(acc, cdiv(cexp(((1 - a)*L, -b*L)), (a - 1.0, b)))
    p = cpow_neg(N, s)
    acc = cadd(acc, (0.5*p[0], 0.5*p[1]))
    sp = (1.0, 0.0); m = 0
    cur = cpow_neg(N, s)                       # N^{-s}
    cur = cmul(cur, cpow_neg(N, (1.0, 0.0)))   # * N^{-1} : le facteur oublie par la passe 04
    n2 = cpow_neg(N, (2.0, 0.0))
    for k in range(1, K + 1):
        while m < 2*k - 1:
            sp = cmul(sp, (a + m, b)); m += 1
        coef = BERN[2*k] / math.factorial(2*k)
        acc = cadd(acc, (coef*(sp[0]*cur[0] - sp[1]*cur[1]),
                          coef*(sp[0]*cur[1] + sp[1]*cur[0])))
        cur = cmul(cur, n2)
    return acc

def theta(t):
    x, y = 0.25, t/2
    zr, zi = x, y
    L = 0.5*math.log(zr*zr + zi*zi)
    A = math.atan2(zi, zr)
    ar, ai = zr - 0.5, zi
    sr = ar*L - ai*A + 0.5*math.log(2*math.pi) - zr
    si = ar*A + ai*L - zi
    z = (zr, zi)
    z2 = cmul(z, z)
    pow_term = cdiv((1.0, 0.0), z)
    acc = (0.0, 0.0)
    for k in range(1, 13):
        coef = BERN[2*k] / (2*k*(2*k - 1))
        acc = cadd(acc, (coef*pow_term[0], coef*pow_term[1]))
        pow_term = cdiv(pow_term, z2)
    s = cadd((sr, si), acc)
    return s[1] - 0.5*t*math.log(math.pi)

def Zh(t):
    z = zeta((0.5, t))
    th = theta(t)
    return math.cos(th)*z[0] - math.sin(th)*z[1]

# --- dokimasia de l'instrument avant l'objet ---
print("zeta(2) = %.12f (public 1.644934066848)" % zeta((2.0, 0.0))[0])
print("zeta(-1) = %.12f (public -0.083333333333)" % zeta((-1.0, 0.0))[0])
print("zeta(0.5) = %.9f (public -1.460354509)" % zeta((0.5, 0.0))[0])
print("theta(g_0) attendu ~0, obtenu %.2e" % abs(theta(17.8455995404)))
print("Z(g_0) = %.5f (la passe 04, instrument fautif, lisait 2.33952)" % Zh(17.8455995404))
print("zeta(gamma_1) = %.3e (attendu ~0)" % abs(complex(*zeta((0.5, 14.134725141734693)))))

# --- les mille zeros par points de Gram et bissection ---
def gram_point(n):
    lo = 0.5 if n == 0 else max(1.0, n*math.pi/(0.5*math.log(n*math.pi + 2)) - 2.0)
    hi = n*math.pi/(0.5*math.log(max(n*math.pi, 2))) + 20.0 + n
    hi = max(hi, 14.0)
    for _ in range(200):
        mid = 0.5*(lo + hi)
        if theta(mid) < n*math.pi: lo = mid
        else: hi = mid
    return 0.5*(lo + hi)

t0 = time.time()
NGRAM = 1002
grams = [gram_point(n) for n in range(NGRAM)]
print("g_0 = %.8f (public 17.84559954), g_500 = %.6f (public 813.386105), g_1001 = %.4f" % (grams[0], grams[500], grams[1001]))

def bisect(lo, hi, flo):
    for _ in range(45):
        mid = 0.5*(lo + hi)
        if (flo > 0) == (Zh(mid) > 0): lo = mid
        else: hi = mid
    return 0.5*(lo + hi)

zeros = []
prev_t, prev_v = 10.0, Zh(10.0)
tt = 10.05
while tt < grams[0]:
    vv = Zh(tt)
    if (prev_v > 0) != (vv > 0):
        zeros.append(bisect(prev_t, tt, prev_v))
    prev_t, prev_v = tt, vv
    tt += 0.05
for n in range(NGRAM - 1):
    a, b = grams[n], grams[n + 1]
    pts = [a + (b - a)*i/16.0 for i in range(17)]
    vals = [Zh(p) for p in pts]
    for i in range(16):
        if (vals[i] > 0) != (vals[i+1] > 0):
            zeros.append(bisect(pts[i], pts[i+1], vals[i]))
print("zeros trouves : %d en %.1f s" % (len(zeros), time.time() - t0))
print("gamma_1 = %.12f (public 14.134725141734693)" % zeros[0])
print("gamma_2 = %.12f (public 21.022039638771554)" % zeros[1])
print("gamma_3 = %.12f (public 25.010857580145)" % zeros[2])
print("gamma_10 = %.10f (public 49.7738324771)" % zeros[9])
print("gamma_1000 = %.10f (public 1419.4224809584)" % zeros[999])
gam = zeros[:1000]
T = gam[-1]
N_theo = (T/(2*math.pi))*math.log(T/(2*math.pi)) - T/(2*math.pi) + 7/8
print("von Mangoldt : theorique %.4f, compte %d, ecart %.4f" % (N_theo, len(gam), N_theo - len(gam)))

# --- le crible : pi(x) exact jusqu'a 10^8 ---
t0 = time.time()
LIMIT = 10**8
half = LIMIT//2
ba = bytearray([1])*(half)
ba[0] = 0
for p in range(3, 10001, 2):
    if ba[p//2]:
        start = (p*p)//2
        if start < half:
            ba[start::p] = bytearray(len(range(start, half, p)))
print("crible 10^8 en %.1f s" % (time.time() - t0))

def pi_x(x):
    if x < 2: return 0
    return 1 + ba[:(x - 1)//2 + 1].count(1)

known = {10**4: 1229, 10**5: 9592, 10**6: 78498, 10**7: 664579, 10**8: 5761455}
for x, v in known.items():
    print("pi(10^%d) = %d (public %d, ecart %d)" % (int(math.log10(x)), pi_x(x), v, pi_x(x) - v))

# --- Ei complexe : serie entiere en dessous de 25, asymptotique au-dessus ---
EULER_G = 0.5772156649015329
def ei(u):
    a = abs(u)
    if a < 25.0:
        s = EULER_G + cmath.log(u)
        term = 1.0 + 0j
        fact = 1.0
        acc = 0.0 + 0j
        for k in range(1, 90):
            term *= u
            fact *= k
            acc += term/(k*fact)
        return s + acc
    else:
        acc = 1.0/u
        term = 1.0/u
        kf = 1.0
        for k in range(1, 60):
            kf *= k
            term *= k/u
            new = acc + term
            acc = new
            if abs(term) < abs(new)*1e-16:
                break
        return cmath.exp(u)*acc

print("Li(10) = %.6f (public 6.165599)" % ei(cmath.log(10)).real)

# --- Mobius ---
def mobius_table(nmax):
    spf = [0]*(nmax + 1)
    for i in range(2, nmax + 1):
        if spf[i] == 0:
            for j in range(i, nmax + 1, i):
                if spf[j] == 0: spf[j] = i
    mu = [0]*(nmax + 1)
    mu[1] = 1
    for i in range(2, nmax + 1):
        p = spf[i]
        if (i // p) % p == 0:
            mu[i] = 0
        else:
            mu[i] = -mu[i // p]
    return mu

MU = mobius_table(40)
print("mu(1..12) =", [MU[i] for i in range(1, 13)])

# --- R : le logarithme pris d'abord (la branche continue) ---
def R(logz):
    acc = 0.0 + 0j
    for n in range(1, 41):
        if MU[n] == 0: continue
        u = logz/n
        if abs(u) < 0.02: break
        acc += (MU[n]/n)*ei(u)
    return acc

def R_real(x):
    acc = 0.0
    lx = math.log(x)
    for n in range(1, 41):
        if MU[n] == 0: continue
        u = lx/n
        if u < 0.02: break
        acc += (MU[n]/n)*ei(u).real
    return acc

def li_real(x):
    return ei(complex(math.log(x))).real

# --- la mesure : etage par etage ---
XS = [10**4, 10**5, 10**6, 3*10**6, 10**7, 3*10**7, 10**8]
STAGES = [0, 10, 50, 100, 250, 500, 1000]
res = {"xs": XS, "stages": STAGES, "table": {}, "li_err": {}, "r0_err": {},
       "contrib_first": {}, "contrib_absmean": {}, "contrib_abslast50": {}}

for x in XS:
    p = pi_x(x)
    li = li_real(x)
    r0 = R_real(x)
    res["li_err"][x] = li - p
    res["r0_err"][x] = r0 - p
    print("x = %d : pi = %d, Li = %.1f (err %+.1f), R = %.1f (err %+.1f)" % (x, p, li, li - p, r0, r0 - p))
    lx = math.log(x)
    contribs = []
    for g in gam:
        contribs.append(2.0*R(complex(0.5, g)*lx).real)
    row = {}
    for K in STAGES:
        row[K] = (r0 - sum(contribs[:K])) - p
    res["table"][x] = row
    res["contrib_first"][x] = contribs[:3]
    res["contrib_absmean"][x] = sum(abs(c) for c in contribs)/len(contribs)
    res["contrib_abslast50"][x] = sum(abs(c) for c in contribs[-50:])/50
    line = "  ".join("K=%d:%+.2f" % (K, row[K]) for K in STAGES)
    print("x = %d : erreurs par etage  %s" % (x, line))
    print("  |c_1..3| = %+.3f %+.3f %+.3f, |c| moyen = %.4f, |c| moyen des 50 derniers = %.4f" % (
        contribs[0], contribs[1], contribs[2], res["contrib_absmean"][x], res["contrib_abslast50"][x]))

with open("item05_result.json", "w") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("OK")
