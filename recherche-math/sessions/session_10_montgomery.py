# -*- coding: utf-8 -*-
# Session du 30 novembre 2026 — passe 10, Montgomery (1973) : la corrélation de paires en mesures de session.
# Objet public : Montgomery 1973 (The pair correlation of zeros of the zeta function,
#   Analytic Number Theory, Proc. Sympos. Pure Math. 24, St. Louis 1972, publié 1973, 181-193) :
#   la conjecture de corrélation de paires F(u) = 1 − (sin πu / πu)², la liaison au GUE de Dyson 1962,
#   l'espacement mesuré par Odlyzko 1987. Sources croisées : la passe 02 (les espacements normalisés,
#   six bandes), la passe 08 (l'instrument dokimasié), la passe 04 (la loi de Gram, 13 ruptures en 500).
# Instrument : zêta par Euler-Maclaurin (celui de la passe 05, corrigé, repris tel quel de la passe 08),
#   Hardy Z par rotation θ, les points de Gram par bissection sur θ (la passe 04), le recensement
#   par cinq nœuds par intervalle de Gram, les racines par fausse position (Illinois), tolérance 1e-9.
# Dépliage : u = (θ(γ_j) − θ(γ_i))/π (la densité locale exacte, Odlyzko 1987).
# Le compute mesure la présence, il ne prouve pas (épisode 16).
# Environnement : bibliothèque standard seule, aucun paquet (la frontière des passes 07 et 08).
import math, time

T0 = time.time()

# ===== instrument (passe 08, repris tel quel ; tables précalculées pour le coût) =====
BERN = {2: 1/6, 4: -1/30, 6: 1/42, 8: -1/30, 10: 5/66, 12: -691/2730,
        14: 7/6, 16: -3617/510, 18: 43867/798, 20: -174611/330}
FACT = [math.factorial(k) for k in range(0, 22)]
LMAX = 12000
LNTAB = [0.0]*(LMAX+1)
WTAB = [0.0]*(LMAX+1)
for n in range(1, LMAX+1):
    LNTAB[n] = math.log(n)
    WTAB[n] = math.exp(-0.5*LNTAB[n])

def zeta(s, K=10):
    a, b = s
    t = abs(b)
    N = max(40, int(0.9*t) + 10)
    sr = 0.0; si = 0.0
    for n in range(1, N):
        L = LNTAB[n]; w = WTAB[n]
        sr += w*math.cos(b*L); si -= w*math.sin(b*L)
    L = LNTAB[N] if N <= LMAX else math.log(N)
    ea = math.exp((1-a)*L)
    er = ea*math.cos(-b*L); ei = ea*math.sin(-b*L)
    denr = a - 1.0
    d = denr*denr + b*b
    sr += (er*denr + ei*b)/d; si += (ei*denr - er*b)/d
    p = math.exp(-a*L)
    sr += 0.5*p*math.cos(-b*L); si += 0.5*p*math.sin(-b*L)
    cur_r = p*math.cos(-b*L); cur_i = p*math.sin(-b*L)
    n1 = math.exp(-L)
    cur_r *= n1; cur_i *= n1
    n2r = math.exp(-2*L)
    spr = 1.0; spi = 0.0; m = 0
    for k in range(1, K+1):
        while m < 2*k-1:
            nr = spr*(a+m) - spi*b; ni = spr*b + spi*(a+m)
            spr, spi = nr, ni; m += 1
        coef = BERN[2*k]/FACT[2*k]
        ar = coef*cur_r; ai = coef*cur_i
        sr += spr*ar - spi*ai
        si += spr*ai + spi*ar
        cur_r *= n2r; cur_i *= n2r
    return (sr, si)

def theta_t(t):
    return 0.5*t*math.log(t/(2*math.pi*math.e)) - math.pi/8 + 1/(48*t) + 7/(5760*t**3)

def hardy_Z(t):
    z = zeta((0.5, t))
    th = theta_t(t)
    return z[0]*math.cos(th) - z[1]*math.sin(th)

def root_illinois(f, a, b, tol=1e-9):
    fa = f(a); fb = f(b)
    if fa == 0: return a
    if fb == 0: return b
    side = 0
    for _ in range(80):
        m = (a*fb - b*fa)/(fb - fa)
        fm = f(m)
        if abs(m - a) < tol or abs(m - b) < tol or fm == 0:
            return m
        if fa*fm < 0:
            b, fb = m, fm
            if side == 1: fa *= 0.5
            side = 1
        else:
            a, fa = m, fm
            if side == -1: fb *= 0.5
            side = -1
    return 0.5*(a+b)

print("== dokimasia de l'instrument ==")
print("zeta(0.5)      = %.16f   public : -1.4603545088095868   ecart : %.2e" % (zeta((0.5,0.0))[0], abs(zeta((0.5,0.0))[0] + 1.4603545088095868)))
g1 = root_illinois(hardy_Z, 14.0, 15.0)
g2 = root_illinois(hardy_Z, 21.0, 22.0)
g1000 = root_illinois(hardy_Z, 1419.0, 1420.0)
print("gamma_1     = %.12f   public : 14.134725141735   ecart : %.2e" % (g1, abs(g1 - 14.134725141735)))
print("gamma_2     = %.12f   public : 21.022039638772   ecart : %.2e" % (g2, abs(g2 - 21.022039638772)))
print("gamma_1000  = %.12f   public : 1419.4224809460   ecart : %.2e" % (g1000, abs(g1000 - 1419.4224809460)))
print("Z(gamma_1)  = %.3e" % hardy_Z(g1))
print("theta(g_0)/pi = %.10f   public : 0 (g_0 = 17.84559954, passe 04)" % (theta_t(17.84559954)/math.pi))
print("Z(17.84559954) = %.5f   public : 2.33952 (passe 04)" % hardy_Z(17.84559954))

# ===== les points de Gram, marchés depuis g_0 (passe 04) =====
def theta_fun(t): return theta_t(t)
NGRAM = 10180
gram = [0.0]*NGRAM  # gram[n] = g_n pour n = 0..NGRAM-1
# g_0 par bissection (theta(g_0) = 0)
a, b = 10.0, 30.0
for _ in range(60):
    m = 0.5*(a+b)
    if theta_fun(m) < 0: a = m
    else: b = m
gram[0] = 0.5*(a+b)
for n in range(1, NGRAM):
    lo = gram[n-1]; hi = lo + 8.0
    target = n*math.pi
    for _ in range(80):
        m = 0.5*(lo+hi)
        if theta_fun(m) < target: lo = m
        else: hi = m
    gram[n] = 0.5*(lo+hi)
    if abs(theta_fun(gram[n]) - target) > 1e-9 or not (0 < gram[n] - gram[n-1] < 8):
        raise SystemExit("marche de Gram fautive au n=%d" % n)
print("g_0 = %.8f   g_126 = %.6f   g_500 = %.6f   public (passe 04) : 17.84559954 / 282.454721 / 813.386105" % (gram[0], gram[126], gram[500]))

# ===== le recensement : cinq nœuds par intervalle de Gram, racines par Illinois =====
zeros = []          # liste croissante des gamma
zinterval = []      # indice de l'intervalle de Gram contenant chaque racine
census = {}         # n -> nb de racines dans [g_n, g_{n+1}]
violations = []      # loi de Gram : signe Z(g_n) != (-1)^n
sgn_prev = None

def sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)

cache = {}
def Zg(n):
    if n not in cache:
        cache[n] = hardy_Z(gram[n])
    return cache[n]

nmax_census = NGRAM - 1
for n in range(0, nmax_census):
    fa = Zg(n); fb = Zg(n+1)
    if (fa > 0) != ((-1)**n > 0) and n < 500:
        violations.append(n)
    nodes = [gram[n]]
    vals = [fa]
    for q in (0.25, 0.5, 0.75):
        tt = gram[n] + q*(gram[n+1]-gram[n])
        nodes.append(tt); vals.append(hardy_Z(tt))
    nodes.append(gram[n+1]); vals.append(fb)
    roots = []
    for i in range(len(vals)-1):
        if vals[i] == 0.0:
            roots.append(nodes[i])
        elif (vals[i] > 0) != (vals[i+1] > 0):
            roots.append(root_illinois(hardy_Z, nodes[i], nodes[i+1]))
    if vals[-1] == 0.0:
        roots.append(nodes[-1])
    # dédoublonner (nœud exactement nul partagé)
    dedup = []
    for r in roots:
        if not dedup or r - dedup[-1] > 1e-7:
            dedup.append(r)
    census[n] = len(dedup)
    for r in dedup:
        zeros.append(r); zinterval.append(n)
    if len(zeros) >= 10105:
        break

NZ = len(zeros)
print("\n== le recensement ==")
print("zeros comptes : %d (borne : 10105)" % NZ)
print("theta(g_500)/pi = %.7f ; zeros sous g_500 = %d (passe 04 : 500)" % (theta_t(gram[500])/math.pi, sum(census.get(k,0) for k in range(0,500))))
# loi de Gram sur n=0..499 (recoup de la passe 04)
print("loi de Gram rompue en n < 500 : %d fois, en : %s" % (len(violations), ",".join(str(v) for v in violations)))
# types d'intervalles dans les bandes mesurées
bandranges = [(0,500),(500,1000),(1900,2100),(3900,4100),(7900,8100),(9900,10100)]
for (g0,g1i) in bandranges:
    v = [census.get(k,0) for k in range(g0,g1i)]
    print("intervalles %5d-%5d : vides %3d, simples %3d, doubles %3d" % (g0, g1i, v.count(0), v.count(1), v.count(2)))

# ===== les bandes de la passe 02, recoupées =====
bands = [(1,500),(501,1000),(1901,2100),(3901,4100),(7901,8100),(9901,10100)]
thz = [theta_t(g) for g in zeros]
print("\n== recoup de la passe 02 (espacements normalises par theta) ==")
band_stats = []
for (i0,i1) in bands:
    seg = list(range(i0-1, i1))
    sp = [(thz[k+1]-thz[k])/math.pi for k in range(i0-1, i1-1)]
    n = len(sp)
    mean = sum(sp)/n
    var = sum((s-mean)**2 for s in sp)/n
    band_stats.append((i0, i1, zeros[i0-1], zeros[i1-1], n, mean, math.sqrt(var)))
    print("zeros %5d-%5d : hauteurs %9.1f-%9.1f, n=%d, moyenne %.4f, ecart-type %.4f" % (i0, i1, zeros[i0-1], zeros[i1-1], n, mean, math.sqrt(var)))
print("public (passe 02) : moyennes 0.9977 a 1.0023 ; ecarts-types 0.3729 / 0.3863 / 0.3855 / 0.3960 / 0.3945 / 0.4006")

# ===== la corrélation de paires, dépliée par theta =====
def F_mont(u):
    if abs(u) < 1e-12: return 0.0
    x = math.pi*u
    return 1.0 - (math.sin(x)/x)**2

NB = 30
UBIN = 0.1
UMAX = 3.0
pooled = [0]*NB
Ntot = 0
per_band = []
for (bi,(i0,i1)) in enumerate(bands):
    idx = list(range(i0-1, i1))
    nb = len(idx)
    counts = [0]*NB
    npairs = 0
    for ii in range(nb):
        gi = idx[ii]
        for jj in range(ii+1, nb):
            gj = idx[jj]
            u = (thz[gj] - thz[gi])/math.pi
            if u <= UMAX:
                b_ = int(u/UBIN)
                if b_ < NB:
                    counts[b_] += 1; npairs += 1
    per_band.append(counts)
    for b_ in range(NB):
        pooled[b_] += counts[b_]
    Ntot += nb
    per_band.append(nb)  # marqueur
print("\n== la corrélation de paires R(u), dépliée par theta, six bandes poolées (%d zeros, %d paires) ==" % (Ntot, sum(pooled)))
print("u (centre)    R(u) mesuré    F(u) Montgomery    rapport R/F")
rows = []
for b_ in range(NB):
    u = (b_+0.5)*UBIN
    R = pooled[b_]/(Ntot*UBIN)
    F = F_mont(u)
    rap = R/F if F > 1e-9 else float('nan')
    rows.append((u, R, F, rap))
    print("%6.2f        %8.3f        %8.4f          %6.3f" % (u, R, F, rap))

# khi-deux : bins de 0.25, modèles F (Montgomery) et 1 (Poisson)
def chi2(bins_w, model):
    chi = 0.0; df = 0
    for bstart in range(0, NB, bins_w):
        obs = sum(pooled[bstart:bstart+bins_w])
        u = (bstart + bins_w/2.0)*UBIN
        exp_ = 0.0
        for b_ in range(bstart, bstart+bins_w):
            uc = (b_+0.5)*UBIN
            exp_ += Ntot*UBIN*(model(uc))
        if exp_ >= 5:
            chi += (obs-exp_)**2/exp_; df += 1
    return chi, df
chiF, dfF = chi2(3, F_mont)   # bins 0.3? non : 3 bins de 0.1 = 0.3 -> prendre 0.25 impossible avec 0.1 ; on garde 0.3
chiP, dfP = chi2(3, lambda u: 1.0)
print("\nkhi-deux (10 bins de 0.3, u = 0.1 a 3.0) :")
print("  modele Montgomery F : chi2 = %.1f (ddl %d)" % (chiF, dfF))
print("  modele Poisson (R=1) : chi2 = %.1f (ddl %d)" % (chiP, dfP))
print("  rapport des ecarts : le modele F s'ecarte %.1f fois moins que le desordre independant" % (chiP/chiF if chiF>0 else float('nan')))

# maturité avec la hauteur : bande 1 contre bande 6
print("\nmaturite avec la hauteur (khi-deux vs F par bande, bins de 0.3) :")
for (bi,(i0,i1)) in enumerate(bands):
    counts = per_band[2*bi]; nb = per_band[2*bi+1]
    chi = 0.0; df = 0
    for bstart in range(0, NB, 3):
        obs = sum(counts[bstart:bstart+3])
        exp_ = sum(nb*UBIN*F_mont((b_+0.5)*UBIN) for b_ in range(bstart, bstart+3))
        if exp_ >= 5:
            chi += (obs-exp_)**2/exp_; df += 1
    print("  zeros %5d-%5d : chi2 = %7.1f sur %d bins" % (i0, i1, chi, df))

# lecture quantitative : le creux (repulsion) et le retour a 1
print("\nlecture : creux (0.1-0.6) R moyen = %.4f vs F moyen = %.4f ; plateau (1.5-3.0) R moyen = %.4f vs F = %.4f" % (
    sum(pooled[1:6])/(5*Ntot*UBIN), sum(F_mont((b_+0.5)*UBIN) for b_ in range(1,6))/5,
    sum(pooled[15:30])/(15*Ntot*UBIN), sum(F_mont((b_+0.5)*UBIN) for b_ in range(15,30))/15))
print("premier bin (0-0.1) : R = %.4f (F = %.4f) ; bin (0.9-1.0) : R = %.4f (F = %.4f)" % (
    pooled[0]/(Ntot*UBIN), F_mont(0.05), pooled[9]/(Ntot*UBIN), F_mont(0.95)))

print("\nduree du compute : %.1f s ; sortie regenerable : executer deux fois, comparer." % (time.time()-T0))
print("Le compute mesure la presence, il ne prouve pas (episode 16).")
