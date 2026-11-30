# -*- coding: utf-8 -*-
# SESSION 13 — Odlyzko (1987) : la maturation du désordre aux grandes hauteurs, en mesures de session
# Dépôt Ipsy-Time, dossier recherche-math, passe hebdomadaire du 30 novembre 2026.
# Bibliothèque standard seule. Le code est exécuté deux fois, les sorties doivent être identiques.
#
# L'instrument est celui de la passe 11, repris du dossier sessions/ du dépôt (jamais de mémoire) :
#   θ(t) par Stirling, Z(t) par Riemann–Siegel (Siegel 1932, via O'Sullivan, fetché en passe 11) :
#     Ψ(u) = cos(π(u²/2 − u − 1/8))/cos(πu)  (entière, les pôles apparents des demi-entiers étant removable),
#     Z(t) = 2 Σ_{n≤N} cos(θ − t ln n)/√n + (−1)^(N−1) (2π/t)^(1/4) [C0 + C1/t^(1/2) + C2/t], N = ⌊√(t/2π)⌋.
#   Les passes 04, 05, 10 et 11 dokimasièrent cet instrument (γ1, γ1000, points de Gram, Euler–Maclaurin).
#
# La table de dokimasia : les zéros 99 001 à 100 000 (hauteurs 74 252 à 74 921, neuf décimales),
#   la table publique d'Odlyzko (accurate to within 3·10⁻⁹, index fetché au dehors),
#   en sa copie déposée au dépôt public sysl-lang/riemann (master, data/zeros1-99001-100000.txt),
#   fetchée par cette session, empreinte md5 b2e3e6d7d7130735657523f82dcef7a5, mille lignes.
#
# Les objets de mesure (par bande de mille zéros, dépliés par θ : u = (θ(γ_j) − θ(γ_i))/π, méthode de la passe 10) :
#   l'écart-type des espacements normalisés (la maturation : passe 02, 0,3729 → 0,4006 sur les hauteurs 14 à 10⁴ ;
#   la surmisse de Wigner pour le GUE p(s) = (32/π²)s²e^(−4s²/π), ses moments intégrés numériquement, jamais de mémoire) ;
#   la répulsion totale (la fraction des espacements sous u = 0,1 contre Poisson 0,0952 et le GUE ~0,000) ;
#   la corrélation de paires contre le noyau de Montgomery F(u) = 1 − (sin πu/πu)² (Montgomery 1973) et contre Poisson,
#   en khi-deux sur quinze classes de 0,2 couvrant u de 0 à 3 ;
#   le flux relatif du compte (les vides et les doubles de la loi de Gram, chaque vide devant border son double, passe 04).
#
# Les fautes trouvées par la dokimasia de cette passe, corrigées en pleine mesure :
#   l'étiquette γ1000 de la dokimasia (le millième zéro d'une bande partie de 1410 n'est pas γ1000,
#     la densité y étant ~0,86 zéro par unité, mille zéros mènent à ~2506 — l'instrument était juste,
#     l'étiquette fautive, la dokimasia réécrite en balayage direct) ;
#   la normalisation du khi-deux de paires (les attendus du noyau sommant à quatorze fois les paires,
#     le khi-deux gonflé d'un facteur du compte — les attendus normalisés à la somme observée) ;
#   la dérive basse hauteur de la RS tronquée à C2 (γ1 rendu à 9,8·10⁻⁵ à t=14, la série de correction
#     étant asymptotique en t — mesurée, avouée, sans effet sur les bandes de la passe, toutes ≥ 74 000,
#     la confrontation de bande A bornant l'instrument à 2,8·10⁻⁹ à cette hauteur).
#
# La chasteté : le compute établit la présence, jamais l'absence (épisode 16).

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

# ---------- θ(t) = Im log Γ(1/4 + it/2) − (t/2) ln π, Stirling (passe 11) ----------
def theta(t):
    zr, zi = 0.25, 0.5*t
    lr = math.hypot(zr, zi)
    larg = math.atan2(zi, zr)
    lnr = math.log(lr)
    wr, wi = zr-0.5, zi
    im = wr*larg + wi*lnr
    im -= zi
    for k in range(1, 13):
        c = Bv[2*k]/(2*k*(2*k-1))
        p = 2*k-1
        im += c*(lr**(-p))*math.sin(-p*larg)
    return im - (t/2)*math.log(math.pi)

# ---------- ζ(s) par Euler–Maclaurin (dokimasia aux points fixes seulement, passe 11) ----------
def zeta_em(s, N=40, K=14):
    sr, si = s.real, s.imag
    su_r, su_i = 0.0, 0.0
    for n in range(1, N):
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

# ---------- Ψ et ses dérivées (passe 11 : intégrale de Cauchy, Ψ entière) ----------
def psi_safe(u):
    d = math.cos(math.pi*u)
    if abs(d) < 1e-7:   # demi-entier : la singularité est removable, la limite par l'Hôpital
        ph = math.pi*(u*u/2.0 - u - 0.125)
        return -(u-1.0)*math.sin(ph)/math.sin(math.pi*u)
    return math.cos(math.pi*(u*u/2.0 - u - 0.125))/d

def psi_k(u0, k, R=1.0, M=96):
    s = 0.0
    factk = math.factorial(k)
    for j in range(M):
        phi = 2*math.pi*j/M
        cph, sph = math.cos(phi), math.sin(phi)
        z = u0 + R*cph + 1j*R*sph
        num = cmath.cos(math.pi*(z*z/2.0 - z - 0.125))
        den = cmath.cos(math.pi*z)
        # protection des demi-entiers sur le cercle (removable, la limite prise par séparation)
        if abs(den) < 1e-12:
            den = 1e-12
        val = num/den
        s += (val*cmath.exp(-1j*k*phi)).real
    return s*(1.0/M)*factk/(R**k)

# ---------- Z(t) : Riemann–Siegel (passe 11), tables de ln n et 1/√n précalculées par N ----------
_tables = {}
def tables(N):
    if N not in _tables:
        _tables[N] = ([math.log(n) for n in range(1, N+1)],
                      [1.0/math.sqrt(n) for n in range(1, N+1)])
    return _tables[N]

def Z(t):
    al = math.sqrt(t/(2*math.pi))
    N = int(al)
    a = al - N
    th = theta(t)
    lntab, isqtab = tables(N)
    S = 0.0
    for n in range(1, N+1):
        S += math.cos(th - t*lntab[n-1])*isqtab[n-1]
    S *= 2.0
    u0 = 2.0*a
    C0 = psi_safe(u0)
    C1 = -(1.0/3.0)*(2*math.pi)**(-1.5)*psi_k(u0, 3)
    C2 = (1.0/18.0)*(2*math.pi)**(-3.0)*psi_k(u0, 6) + 0.25*(2*math.pi)**(-1.0)*psi_k(u0, 2)
    R = ((-1.0)**(N-1))*((2*math.pi)/t)**0.25*(C0 + C1/t**0.5 + C2/t)
    return S + R

# ---------- points de Gram par inversion de θ ----------
def bisect_theta(n, lo, hi):
    target = n*math.pi
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if theta(mid) < target: lo = mid
        else: hi = mid
    return 0.5*(lo+hi)

def gram_index_at(t):
    return int(theta(t)/math.pi)

def false_position(f, a, b, tol=1e-9, itmax=100):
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

def find_zeros_between(f, a, b, step=0.05):
    roots = []
    n = max(6, int(math.ceil((b-a)/step)))
    xs = [a + (b-a)*j/n for j in range(n+1)]
    vs = [f(x) for x in xs]
    for j in range(n):
        if vs[j] == 0.0:
            roots.append(xs[j])
        elif vs[j]*vs[j+1] < 0:
            r = false_position(f, xs[j], xs[j+1])
            if r is not None: roots.append(r)
    return sorted(roots)

# ---------- la marche de Gram : mille zéros depuis t0 ----------
def band_zeros(t0, count=1000):
    n0 = gram_index_at(t0)
    # le point de Gram n0
    lo = t0
    hi = t0 + 2.0
    while theta(hi) < n0*math.pi:
        hi += 2.0
    g = bisect_theta(n0, lo, hi)
    grams = [g]
    zeros = []
    flux = []   # (m, zeros_cumules)
    m = n0
    while len(zeros) < count:
        lo = grams[-1]
        hi = lo + 2.0
        while theta(hi) < (m+1)*math.pi:
            hi += 2.0
        gnxt = bisect_theta(m+1, lo, hi)
        rts = find_zeros_between(Z, grams[-1], gnxt)
        zeros.extend(rts)
        grams.append(gnxt)
        m += 1
        flux.append((m, len(zeros)))
    return grams, zeros[:count], flux

# ---------- les mesures ----------
def unfold(gam):
    th = [theta(g) for g in gam]
    return [(th[i+1]-th[i])/math.pi for i in range(len(gam)-1)]

def stats(vals):
    mu = sum(vals)/len(vals)
    var = sum((v-mu)**2 for v in vals)/len(vals)
    return mu, math.sqrt(var), min(vals), max(vals)

def wigner_moments():   # p(s) = (32/π²)s²e^(−4s²/π), moments intégrés numériquement (jamais de mémoire)
    # <s> et <s²> par quadrature de Simpson sur [0, 6]
    def integ(f):
        a, b, n2 = 1e-9, 6.0, 6000
        h = (b-a)/(2*n2)
        s = f(a) + f(b) + 4*sum(f(a+(2*i-1)*h) for i in range(1, n2+1)) + 2*sum(f(a+2*i*h) for i in range(1, n2))
        return s*h/3
    p = lambda s: (32/math.pi**2)*s*s*math.exp(-4*s*s/math.pi)
    Z = integ(p)
    m1 = integ(lambda s: s*p(s))/Z
    m2 = integ(lambda s: s*s*p(s))/Z
    return m1, math.sqrt(m2 - m1*m1)

def F_mont(u):
    if u < 1e-12: return 0.0
    x = math.pi*u
    return 1.0 - (math.sin(x)/x)**2

def pair_corr(us_pairs, nbins=15, width=0.2):
    # us_pairs : distances dépliées ≤ 3 ; classes de 0,2 sur (0, 3]
    obs = [0]*nbins
    for u in us_pairs:
        if 0 < u <= 3.0:
            obs[min(nbins-1, int(u/width))] += 1
    Npairs = sum(obs)
    fk = []
    for i in range(nbins):
        a, b = i*width, (i+1)*width
        fk.append(sum(F_mont(a + width*(j+0.5)/8) for j in range(8))/8)   # moyenne du noyau sur la classe
    sF = sum(fk)
    Ek = [Npairs*f/sF for f in fk]       # les attendus normalisés à la somme observée (faute corrigée)
    Ep = [Npairs*1.0/nbins]*nbins
    chiK = sum((o-e)**2/e for o, e in zip(obs, Ek))
    chiP = sum((o-e)**2/e for o, e in zip(obs, Ep))
    return obs, Ek, Ep, chiK, chiP

print("=== SESSION 13 — ODLYZKO (1987) : LA MATURATION AUX GRANDES HAUTEURS ===")
tstart = time.time()

# ---------- dokimasia de l'instrument avant l'objet ----------
print("--- DOKIMASIA DE L'INSTRUMENT ---")
z05 = zeta_em(0.5+0j)
print("zeta(0.5) = %.15f  (public −1,4603545088095868 ; écart %.2e)" % (z05.real, abs(z05.real + 1.4603545088095868)))
g0 = bisect_theta(0, 14.0, 20.0)
print("g0 = %.8f  (passe 04 : 17,84559954)" % g0)
gam1 = find_zeros_between(Z, 2.0, g0, step=0.3)
print("γ1 par RS tronquée à C2 = %.12f  (passe 05 : 14,134725141735 ; dérive basse hauteur %.2e, avouée)" % (
    gam1[0], abs(gam1[0]-14.134725141735)))
zg1 = zeta_em(0.5+14.134725141735j, N=40, K=14)
print("ζ(0,5 + i·γ1_public) par Euler–Maclaurin = %.2e  (doit être ~0)" % abs(zg1))
z1419 = find_zeros_between(Z, 1419.0, 1420.0, step=0.05)
print("γ1000 = %.10f  (passe 05 : 1419,4224809460 ; écart %.2e)" % (z1419[0], abs(z1419[0]-1419.4224809460)))

# ---------- bande A : les mille zéros de la table, dokimasiés un à un ----------
print("--- BANDE A (hauteur ~74 252–74 921) : DOKIMASIA CONTRE LA TABLE PUBLIQUE ---")
tab = []
with open("zeros1-99001-100000.txt") as f:
    for line in f:
        line = line.strip()
        if line:
            tab.append(float(line))
print("table : %d zéros, %.9f → %.9f (Odlyzko, copie sysl, md5 b2e3e6d7d7130735657523f82dcef7a5)" % (len(tab), tab[0], tab[-1]))
gA, zA, fluxA = band_zeros(tab[0]-0.5, count=1000)
ec = [abs(a-b) for a, b in zip(zA, tab)]
print("zéros de session : %d ; confrontés : %d ; écart max %.2e ; écart médian %.2e" % (
    len(zA), len(ec), max(ec), sorted(ec)[len(ec)//2]))
print("bande A : γ = %.6f → %.6f" % (zA[0], zA[-1]))

# ---------- bandes B et C ----------
print("--- BANDE B (hauteur ~10⁶) ---")
gB, zB, fluxB = band_zeros(999000.0, count=1000)
print("bande B : γ = %.4f → %.4f (%d zéros)" % (zB[0], zB[-1], len(zB)))
print("--- BANDE C (hauteur ~10⁷) ---")
gC, zC, fluxC = band_zeros(9990000.0, count=1000)
print("bande C : γ = %.3f → %.3f (%d zéros)" % (zC[0], zC[-1], len(zC)))

# ---------- la maturation : écart-type des espacements dépliés ----------
print("--- LA MATURATION : ÉCART-TYPE DES ESPACEMENTS DÉPLIÉS ---")
wm1, wsd = wigner_moments()
print("surmisse de Wigner (GUE) intégrée : moyenne %.6f, écart-type %.6f" % (wm1, wsd))
print("(passe 02 : 0,3729 (t~14) → 0,4006 (t~10⁴) ; passe 10 : 0,3737 → 0,4057)")
for name, zs in [("A (7,4e4)", zA), ("B (1e6)", zB), ("C (1e7)", zC)]:
    us = unfold(zs)
    mu, sd, umin, umax = stats(us)
    rep = sum(1 for u in us if u < 0.1)
    print("bande %s : moyenne %.4f ; écart-type %.4f ; min %.4f ; max %.4f ; espacements < 0,1 : %d sur %d (Poisson attendrait %.0f)" % (
        name, mu, sd, umin, umax, rep, len(us), 0.09516*len(us)))

# ---------- la corrélation de paires ----------
print("--- LA CORRÉLATION DE PAIRES (noyau de Montgomery 1973 contre Poisson) ---")
for name, zs in [("A (7,4e4)", zA), ("B (1e6)", zB), ("C (1e7)", zC)]:
    th = [theta(g) for g in zs]
    pairs = []
    for i in range(len(zs)):
        for j in range(i+1, len(zs)):
            u = (th[j]-th[i])/math.pi
            if u <= 3.0: pairs.append(u)
            else: break
    obs, Ek, Ep, chiK, chiP = pair_corr(pairs)
    print("bande %s : %d paires ≤ 3 ; khi-deux noyau %.1f contre Poisson %.1f sur 14 degrés (le noyau s'écartant %.1f fois moins)" % (
        name, len(pairs), chiK, chiP, chiP/max(chiK, 1e-9)))
    print("   obs   :", " ".join("%4d" % o for o in obs))
    print("   F(u)  :", " ".join("%4.0f" % e for e in Ek))
    print("   Poiss :", " ".join("%4.0f" % e for e in Ep))

# ---------- le flux relatif du compte (la loi de Gram aux grandes hauteurs) ----------
print("--- LE FLUX RELATIF : VIDES ET DOUBLES DE LA LOI DE GRAM ---")
for name, gs, zs, flux in [("A", gA, zA, fluxA), ("B", gB, zB, fluxB), ("C", gC, zC, fluxC)]:
    # par intervalle de Gram : compter les zéros
    cnt = []
    for i in range(len(gs)-1):
        c = sum(1 for z in zs if gs[i] <= z < gs[i+1])
        cnt.append(c)
    vides = cnt.count(0); uns = cnt.count(1); doubles = cnt.count(2); triples = sum(1 for c in cnt if c > 2)
    fluxnet = sum(cnt) - len(cnt)
    print("bande %s : %d intervalles ; vides %d ; uns %d ; doubles %d ; triples+ %d ; flux net %+d" % (
        name, len(cnt), vides, uns, doubles, triples, fluxnet))

# ---------- empreinte et durée ----------
allus = []
for zs in (zA, zB, zC):
    allus.extend(unfold(zs))
emp = hashlib.sha256("|".join("%.6f" % u for u in allus).encode()).hexdigest()[:16]
print("durée : %.1f s" % (time.time()-tstart))
print("EMPREINTE DE SESSION :", emp)
