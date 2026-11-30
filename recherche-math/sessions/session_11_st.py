# -*- coding: utf-8 -*-
# SESSION 11 — S(T), l'erreur du compte de zéros : von Mangoldt (1905) en mesures de session
# Dépôt Ipsy-Time, dossier recherche-math, passe hebdomadaire du 30 novembre 2026.
# Bibliothèque standard seule. Le code est exécuté deux fois, les sorties doivent être identiques.
# Sources fetchées au dehors pendant la session :
#   - Riemann–von Mangoldt : N(T) = (T/2π)ln(T/2π) − T/2π + 7/8 + S(T) + O(1/T), énoncé Riemann 1859, démontré von Mangoldt 1905.
#   - Backlund : |N(T) − (T/2π ln T/2π − T/2π − 7/8)| < 0,137 ln T + 0,443 ln ln T + 4,350 (forme explicite, Wikipedia fetché).
#   - Riemann–Siegel (Siegel 1932, via O'Sullivan, "A generalization of the Riemann-Siegel formula", fetché) :
#     Ψ(u) := cos(π(u²/2 − u − 1/8))/cos(πu), C0(a) = Ψ(2a),
#     C1(a) = −(1/3)(2π)^(−3/2) Ψ'''(2a), C2(a) = (1/18)(2π)^(−3) Ψ⁽⁶⁾(2a) + (1/4)(2π)^(−1) Ψ''(2a),
#     C3(a) = −(1/162)(2π)^(−9/2) Ψ⁽⁹⁾(2a) − (2/15)(2π)^(−5/2) Ψ⁽⁵⁾(2a) − (1/8)(2π)^(−1/2) Ψ⁽¹⁾(2a),
#     Z(t) = 2 Σ_{n≤N} cos(θ − t ln n)/√n + (−1)^(N−1) (2π/t)^(1/4) [C0(a) + C1(a)/t + C2(a)/t² + C3(a)/t³] + O(t^(−13/4)),
#     N = ⌊√(t/2π)⌋, a = √(t/2π) − N.
# La chasteté : le compute établit la présence, jamais l'absence (épisode 16).
# Six fautes trouvées par la dokimasia avant l'objet, corrigées en pleine mesure :
#   le module pris pour le logarithme dans Stirling (a = lr au lieu de ln lr) ;
#   la double comptabilité de ζ en Euler–Maclaurin (Σ jusqu'à N et non N−1) ;
#   l'exponentielle complexe donnée à math.exp au lieu de cmath.exp ;
#   l'intégrale de Cauchy comptant deux fois le cercle (2π/M au lieu de π/M), doublant tous les C_m ;
#   la série de correction écrite en t^m au lieu de t^(m/2) ;
#   le pas de six nœuds par intervalle de Gram cachant les paires serrées dès que l'intervalle
#   rétrécit avec la hauteur (le déficit croissant de S en était la signature) — corrigé :
#   balayage à 0,05, la troncature de la série à C2 bornant l'écart de Z à ~10⁻⁸ aux grandes hauteurs.

import math, cmath, hashlib, time

# ---------- les nombres de Bernoulli par récurrence (jamais de mémoire) ----------
def bernoullis(nmax):
    B = [0.0]*(nmax+2)
    B[0] = 1.0
    for n in range(1, nmax+1):
        s = 0.0
        for k in range(n):
            s += math.comb(n+1, k)*B[k]
        B[n] = -s/(n+1)
    return B
Bv = bernoullis(30)

# ---------- θ(t) = Im log Γ(1/4 + it/2) − (t/2) ln π, Stirling ----------
def theta(t):
    zr, zi = 0.25, 0.5*t
    lr = math.hypot(zr, zi)
    larg = math.atan2(zi, zr)
    lnr = math.log(lr)                    # le logarithme, pas le module (faute corrigée)
    wr, wi = zr-0.5, zi
    im = wr*larg + wi*lnr                 # Im[(z−1/2) log z]
    im -= zi                              # − Im z
    for k in range(1, 13):
        c = Bv[2*k]/(2*k*(2*k-1))
        p = 2*k-1
        im += c*(lr**(-p))*math.sin(-p*larg)
    return im - (t/2)*math.log(math.pi)

# ---------- ζ(s) par Euler–Maclaurin (dokimasia aux points fixes seulement) ----------
def zeta_em(s, N=40, K=14):
    sr, si = s.real, s.imag
    su_r, su_i = 0.0, 0.0
    for n in range(1, N):                 # n = 1..N−1 (faute corrigée)
        ln = math.log(n)
        e = math.exp(-sr*ln)
        su_r += e*math.cos(si*ln)
        su_i += -e*math.sin(si*ln)
    lnN = math.log(N)
    e1 = math.exp((1-sr)*lnN)
    n1r, n1i = e1*math.cos(-si*lnN), e1*math.sin(-si*lnN)
    dr, di = sr-1, si
    dd = dr*dr+di*di
    t1r = (n1r*dr + n1i*di)/dd
    t1i = (n1i*dr - n1r*di)/dd
    e2 = math.exp(-sr*lnN)
    r_r = su_r + t1r + 0.5*e2*math.cos(-si*lnN)
    r_i = su_i + t1i + 0.5*e2*math.sin(-si*lnN)
    for k in range(1, K+1):
        pr, pi = 1.0, 0.0
        for j in range(2*k-1):
            ar, ai = sr+j, si
            nr = pr*ar - pi*ai
            ni = pr*ai + pi*ar
            pr, pi = nr, ni
        c = Bv[2*k]/math.factorial(2*k)
        e = math.exp(-(sr+2*k-1)*lnN)
        wr, wi = e*math.cos(-si*lnN), e*math.sin(-si*lnN)
        r_r += c*(pr*wr - pi*wi)
        r_i += c*(pr*wi + pi*wr)
    return complex(r_r, r_i)

# ---------- Ψ et ses dérivées : intégrale de Cauchy sur cercle (Ψ est entière) ----------
def psi_k(u0, k, R=1.0, M=96):
    s = 0.0
    factk = math.factorial(k)
    for j in range(M):
        phi = 2*math.pi*j/M
        cph, sph = math.cos(phi), math.sin(phi)
        z = u0 + R*cph + 1j*R*sph
        val = cmath.cos(math.pi*(z*z/2.0 - z - 0.125))/cmath.cos(math.pi*z)
        s += (val*cmath.exp(-1j*k*phi)).real
    return s*(1.0/M)*factk/(R**k)

# ---------- Z(t) : Riemann–Siegel ----------
def psi(u):
    return math.cos(math.pi*(u*u/2.0 - u - 0.125))/math.cos(math.pi*u)

def Z(t):
    al = math.sqrt(t/(2*math.pi))
    N = int(al)
    a = al - N
    th = theta(t)
    S = 0.0
    for n in range(1, N+1):
        S += math.cos(th - t*math.log(n))/math.sqrt(n)
    S *= 2.0
    u0 = 2.0*a
    C0 = psi(u0)                       # forme close (O'Sullivan 1.7)
    C1 = -(1.0/3.0)*(2*math.pi)**(-1.5)*psi_k(u0, 3)
    C2 = (1.0/18.0)*(2*math.pi)**(-3.0)*psi_k(u0, 6) + 0.25*(2*math.pi)**(-1.0)*psi_k(u0, 2)
    R = ((-1.0)**(N-1))*((2*math.pi)/t)**0.25*(C0 + C1/t**0.5 + C2/t)
    return S + R

# ---------- dokimasia de l'instrument avant l'objet ----------
print("=== DOKIMASIA DE L'INSTRUMENT ===")
z05 = zeta_em(0.5+0j)
print("zeta(0.5) = %.15f  (public −1,4603545088095868 ; écart %.2e)" % (z05.real, abs(z05.real + 1.4603545088095868)))
z2 = zeta_em(2.0+0j)
print("zeta(2) = %.13f  (public 1,6449340668482 ; écart %.2e)" % (z2.real, abs(z2.real - 1.6449340668482)))
zm1 = zeta_em(-1.0+0j)
print("zeta(−1) = %.12f  (public −0,083333333333)" % zm1.real)

def bisect_theta(n, lo, hi):
    target = n*math.pi
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if theta(mid) < target: lo = mid
        else: hi = mid
    return 0.5*(lo+hi)

g0 = bisect_theta(0, 14.0, 20.0)
print("g0 = %.8f  (passe 04 : 17,84559954)" % g0)
g126 = bisect_theta(126, 282.0, 283.0)
print("g126 = %.6f  (passe 04 : 282,454721)" % g126)
g500 = bisect_theta(500, 813.0, 814.0)
print("g500 = %.6f  (passe 04 : 813,386105)" % g500)
print("theta(g500)/pi = %.7f  (passe 04 : 500,0000000)" % (theta(g500)/math.pi))

def false_position(f, a, b, tol=1e-10, itmax=100):
    fa, fb = f(a), f(b)
    if fa*fb > 0: return None
    c = b
    for _ in range(itmax):
        c = b - fb*(b-a)/(fb-fa)
        fc = f(c)
        if abs(fc) < 1e-12 or abs(c-b) < tol: return c
        if fa*fc < 0: b, fb = c, fc
        else: a, fa = c, fc
    return c

def find_zeros_between(f, a, b, nodes=6):
    roots = []
    xs = [a + (b-a)*j/nodes for j in range(nodes+1)]
    vs = [f(x) for x in xs]
    for j in range(nodes):
        if vs[j] == 0.0: roots.append(xs[j])
        elif vs[j]*vs[j+1] < 0:
            r = false_position(f, xs[j], xs[j+1])
            if r is not None: roots.append(r)
    return sorted(roots)

gamma1 = find_zeros_between(Z, 2.0, g0, nodes=40)
print("zéros sous g0 :", ["%.12f" % r for r in gamma1])
print("  (public/passe 05 : γ1 = 14,134725141735)")

# γ1000 attendu par la passe 05 : 1419,4224809460 — dokimasia au vol
tstart = time.time()

# ---------- le recensement : Gram, zéros, S(g_n) ----------
TMAX = 10000.0
grams = [g0]
n = 1
lo = g0
while True:
    hi = lo + 2.5
    while theta(hi) < n*math.pi:
        hi += 2.5
    gn = bisect_theta(n, lo, hi)
    grams.append(gn)
    lo = gn
    n += 1
    if gn > TMAX: break
NG = len(grams)-1
print("=== LE RECENSEMENT ===")
print("points de Gram g_0..g_%d, g_%d = %.4f" % (NG, NG, grams[-1]))

allzeros = list(gamma1)
counts = []
Sn_list = []
for n_ in range(NG):
    width = grams[n_+1] - grams[n_]
    nodes = max(6, math.ceil(width/0.05))
    roots = find_zeros_between(Z, grams[n_], grams[n_+1], nodes=nodes)
    counts.append(len(roots))
    allzeros.extend(roots)
    Sn_list.append((n_+1, len(allzeros)))
print("zéros comptés ≤ g_%d : %d" % (NG, len(allzeros)))
print("intervalles de Gram : %d ; à 0 zéro %d ; à 1 %d ; à 2 %d ; à 3+ %d" % (
    NG, counts.count(0), counts.count(1), counts.count(2), sum(1 for c in counts if c > 2)))
print("γ1000 de session = %.10f  (passe 05 : 1419,4224809460)" % allzeros[999])

# S(g_m) = N(g_m) − m − 1
Sg = [(m, grams[m], Nm - m - 1.0) for (m, Nm) in Sn_list]

# ---------- les mesures ----------
BANDS = [(0, 1700), (1700, 3400), (3400, 5100), (5100, 6800), (6800, 8500), (8500, NG)]
def stats(vals):
    mu = sum(vals)/len(vals)
    var = sum((v-mu)**2 for v in vals)/len(vals)
    sd = math.sqrt(var)
    sk = sum(((v-mu)/sd)**3 for v in vals)/len(vals)
    ku = sum(((v-mu)/sd)**4 for v in vals)/len(vals) - 3.0
    return mu, sd, min(vals), max(vals), sk, ku

print("=== S(T) AUX POINTS DE GRAM, SIX BANDES ===")
print("bande | m | hauteur | S moyen | σ(S) | S min | S max | σ² | (1/2π²)lnln | skew | kurtosis")
for (i, (m1, m2)) in enumerate(BANDS):
    sub = [s for (m, t, s) in Sg if m1 < m <= m2]
    tm = grams[(m1+m2)//2]
    mu, sd, vmin, vmax, sk, ku = stats(sub)
    sel = math.log(math.log(tm))/(2*math.pi**2)
    print("%d | %d–%d | %.0f | %+.4f | %.4f | %+.2f | %+.2f | %.4f | %.4f | %+.2f | %+.2f" % (
        i+1, m1+1, m2, tm, mu, sd, vmin, vmax, sd*sd, sel, sk, ku))

allS = [s for (m, t, s) in Sg]
mu, sd, vmin, vmax, sk, ku = stats(allS)
smax = max(Sg, key=lambda x: x[2]); smin = min(Sg, key=lambda x: x[2])
print("GLOBAL : %d points de Gram, S moyen %+.4f, écart-type %.4f" % (len(Sg), mu, sd))
print("GLOBAL : S min %+.2f (m=%d, t=%.1f) ; S max %+.2f (m=%d, t=%.1f)" % (
    smin[2], smin[0], smin[1], smax[2], smax[0], smax[1]))
print("GLOBAL : skew %+.3f, kurtosis %+.3f" % (sk, ku))

tm = grams[NG]
bound = 0.137*math.log(tm) + 0.443*math.log(math.log(tm)) + 4.350
mmax = max(abs(smin[2]), abs(smax[2]))
print("BORNE Backlund explicite à t=%.0f : %.3f ; max|S| mesuré %.3f ; la mesure tient %.0f fois sous la borne" % (
    tm, bound, mmax, bound/mmax))

vm = (tm/(2*math.pi))*math.log(tm/(2*math.pi)) - tm/(2*math.pi) + 7.0/8.0
print("VON MANGOLDT à g_%d : terme principal (avec 7/8) %.3f ; N mesuré %d ; S mesuré %+.3f" % (
    NG, vm, len(allzeros), len(allzeros) - vm))

h = {}
for s in allS:
    key = round(s*2)/2
    h[key] = h.get(key, 0) + 1
print("HISTOGRAMME S (pas 0,5, classes ≥ 8 points) :")
mx = max(h.values())
for k in sorted(h):
    if h[k] >= 8:
        print("  %+.1f : %5d  %s" % (k, h[k], "#"*int(60*h[k]/mx)))

# la loi de Gram recoupée (passe 04 : 13 ruptures aux n = 126, 134, 195, 211, 232, 254, 288, 367, 377, 379, 397, 400, 461)
atyp = [n_+1 for n_ in range(min(NG, 500)) if counts[n_] != 1]
print("intervalles atypiques n≤500 (passe 04 : 13 ruptures de la loi de Gram) :", atyp)

print("durée : %.1f s" % (time.time()-tstart))
print("EMPREINTE DE SESSION :", hashlib.sha256(("|".join("%.6f" % x for x in allS)).encode()).hexdigest()[:16])
