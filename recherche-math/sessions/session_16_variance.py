# -*- coding: utf-8 -*-
# SESSION 16 — La variance du compte Σ²(L) : la rigidité spectrale de la chaîne GUE en mesures de session.
# Dépôt Ipsy-Time, dossier recherche-math, passe hebdomadaire du 30 novembre 2026 (item 16, prise commit 9d99c46e).
# Bibliothèque standard seule. Le code est exécuté deux fois, les sorties doivent être identiques.
#
# L'instrument de dépliage est celui des passes 10, 11, 13 et 14 (session_14_lehmer.py, fetchée du dépôt) :
#   θ(t) par Stirling, u_n = θ(γ_n)/π, les espacements dépliés s = u_{n+1} − u_n de moyenne 1.
#
# La table : les cent mille premiers zéros de Riemann (1859) en leur mesure publique d'Odlyzko
#   (www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1, neuf décimales, 1 800 000 octets,
#   md5 b7b8be60df6d46e78cd60874f9fd76c0 — vérifié dans la session avant l'objet).
#
# Les objets de mesure :
#   la variance du compte Σ²(L) : la variance du nombre de zéros dépliés dans des fenêtres de longueur L,
#     contre le désordre indépendant (Poisson : Σ² = L) et le GUE (Montgomery 1973, noyau (sin πu/πu)²,
#     Σ²(L) = L − 2∫₀^L (L−u)(sin πu/πu)² du, intégrée en session, jamais de mémoire) ;
#   la rigidité spectrale Δ₃(L) de Dyson et Mehta (1963) : l'écart moyen de l'escalier du compte à sa
#     meilleure droite par fenêtre, l'instrument dokimasié sur le cas public du désordre indépendant
#     (Δ₃ = L/15) par simulation en session avant l'objet ;
#   la maturation : Σ²(L = 5) par bande de dix mille zéros (la ligne des passes 02, 10, 13 et 14).
#
# La chasteté : le compute établit la présence, jamais l'absence (épisode 16).

import math, hashlib, time, random, bisect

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

print("=== SESSION 16 — LA VARIANCE DU COMPTE Σ²(L) : LA RIGIDITÉ SPECTRALE EN MESURES DE SESSION ===")
tstart = time.time()

# ---------- la table ----------
raw = open("zeros1", "rb").read()
md5 = hashlib.md5(raw).hexdigest()
print("table : %d octets, md5 %s" % (len(raw), md5))
assert md5 == "b7b8be60df6d46e78cd60874f9fd76c0", "md5 de la table non conforme"
tab = [float(l) for l in raw.decode().split()]
print("table : %d zéros, %.9f → %.9f (Odlyzko public)" % (len(tab), tab[0], tab[-1]))

# ---------- dokimasia de l'instrument (passes 13 et 14, valeurs publiées au registre) ----------
print("--- DOKIMASIA DE L'INSTRUMENT (reprise des sessions 13-14) ---")
th1 = theta(tab[0]); thL = theta(tab[-1])
print("θ(γ1)/π = %.6f (attendu −0,550253)" % (th1/math.pi))
print("θ(γ_100000)/π = %.6f (attendu 99998,405089)" % (thL/math.pi))
assert abs(th1/math.pi + 0.550253) < 1e-4 and abs(thL/math.pi - 99998.405089) < 1e-3

# ---------- le dépliage ----------
ths = [theta(g) for g in tab]
u = [th/math.pi for th in ths]
us = [u[i+1]-u[i] for i in range(len(u)-1)]
mu = sum(us)/len(us)
print("--- LE DÉPLIAGE : %d ESPACEMENTS ---" % len(us))
print("moyenne %.6f ; écart-type %.6f (recoupant la passe 14 : 1,000000 / 0,400931)" % (
    mu, math.sqrt(sum((v-mu)**2 for v in us)/len(us))))

# ---------- la variance du compte ----------
# fenêtres non chevauchantes ancrées à u_1 : N_k = #{n : u_1 + kL ≤ u_n < u_1 + (k+1)L}
def sigma2(L):
    a0 = u[0]
    T = u[-1] - a0
    nw = int(T/L)
    cnt = []
    for k in range(nw):
        lo = a0 + k*L
        hi = lo + L
        i = bisect.bisect_left(u, lo)
        j = bisect.bisect_left(u, hi)
        cnt.append(j - i)
    m = sum(cnt)/len(cnt)
    v = sum((c-m)**2 for c in cnt)/len(cnt)
    return len(cnt), m, v

# le GUE : Σ²(L) = L − 2∫₀^L (L−u)(sin πu/πu)² du, intégré en session (Simpson, noyau de Montgomery 1973)
def kernel(uu):
    if uu == 0.0: return 1.0
    return (math.sin(math.pi*uu)/(math.pi*uu))**2
def sigma2_gue(L):
    n2 = 4000
    h = L/(2*n2)
    f = lambda uu: (L-uu)*kernel(uu)
    s = f(0.0) + f(L) + 4*sum(f((2*i-1)*h) for i in range(1, n2+1)) + 2*sum(f(2*i*h) for i in range(1, n2))
    return L - 2.0*(s*h/3.0)

print("--- LA VARIANCE DU COMPTE Σ²(L) : OBSERVÉ, POISSON (Σ² = L), GUE (NOYAU DE MONTGOMERY 1973) ---")
print("  L    fenêtres   compte moyen   Σ² observé    Σ² Poisson    Σ² GUE    obs/GUE   obs/Poisson")
res_s2 = {}
for L in (0.5, 1.0, 2.0, 3.0, 5.0, 8.0, 10.0, 15.0):
    nw, m, v = sigma2(L)
    g = sigma2_gue(L)
    res_s2[L] = (nw, m, v, g)
    print("%5.1f  %8d   %10.5f   %11.5f   %11.5f  %9.5f  %8.3f  %9.3f" % (
        L, nw, m, v, L, g, v/g, v/L))

# ---------- la rigidité spectrale Δ₃ (Dyson et Mehta 1963) ----------
# par fenêtre : l'escalier N(x) du compte déplié, sa meilleure droite (a + bx) aux moindres carrés
#   en norme L², Δ₃ = (1/L) min ∫₀^L (N(x) − a − bx)² dx, minimisation exacte par système 2×2.
def delta3_window(xs, L):
    # xs : points dépliés dans (0, L), triés
    m = len(xs)
    S0 = sum(L - x for x in xs)              # ∫ N dx
    S1 = sum((L*L - x*x)/2.0 for x in xs)    # ∫ x N dx
    # ∫ N² dx : marches de hauteur k sur (x_k, x_{k+1})
    S2 = 0.0
    prev = 0.0
    for k in range(m+1):
        nxt = xs[k] if k < m else L
        h = nxt - prev
        S2 += (k*k)*h
        prev = nxt
    # min sur (a, b) :  aL + bL²/2 = S0 ;  aL²/2 + bL³/3 = S1
    det = L**4*(1.0/3.0 - 0.25)
    ra = (S0*L**3/3.0 - S1*L**2/2.0)/det
    rb = (S1*L - S0*L**2/2.0)/det
    J = S2 - 2*ra*S0 - 2*rb*S1 + ra*ra*L + ra*rb*L*L + rb*rb*L**3/3.0
    return J/L

def delta3(L, ug=u):
    a0 = ug[0]; T = ug[-1] - a0
    nw = int((T - L)/L)  # fenêtres intérieures
    tot = 0.0
    for k in range(nw):
        lo = a0 + k*L
        hi = lo + L
        i = bisect.bisect_left(ug, lo)
        j = bisect.bisect_left(ug, hi)
        tot += delta3_window([x-lo for x in ug[i:j]], L)
    return nw, tot/nw

# la dokimasia de l'instrument Δ₃ : le cas public du désordre indépendant (Δ₃ = L/15)
print("--- DOKIMASIA DE Δ₃ : LE CAS PUBLIC DU DÉSORDRE INDÉPENDANT (Δ₃ = L/15) ---")
rng = random.Random(29072025)
# un flux poissonnien long de moyenne 1
NN = 200000
pois = [0.0]
for _ in range(NN):
    pois.append(pois[-1] + rng.expovariate(1.0))
for L in (3.0, 5.0, 10.0):
    nw, d = delta3(L, pois)
    print("Poisson simulé : L = %4.1f : Δ₃ = %.5f ; attendu public L/15 = %.5f ; écart relatif %+.2f %%" % (
        L, d, L/15.0, 100.0*(d - L/15.0)/(L/15.0)))

print("--- LA RIGIDITÉ SPECTRALE Δ₃(L) : OBSERVÉ, POISSON (Δ₃ = L/15) ---")
print("  L    fenêtres    Δ₃ observé    Δ₃ Poisson    obs/Poisson")
res_d3 = {}
for L in (2.0, 3.0, 5.0, 8.0, 10.0, 15.0):
    nw, d = delta3(L)
    res_d3[L] = (nw, d)
    print("%5.1f  %8d   %11.5f   %11.5f   %9.3f" % (L, nw, d, L/15.0, d/(L/15.0)))

# ---------- la maturation : Σ²(5) par bande de dix mille ----------
print("--- LA MATURATION : Σ²(L = 5) PAR BANDE DE DIX MILLE ZÉROS (ligne des passes 02, 10, 13, 14) ---")
for b in range(10):
    seg = u[b*10000:(b+1)*10000]
    if len(seg) < 100: continue
    a0 = seg[0]; T = seg[-1] - a0
    nw = int(T/5.0)
    cnt = []
    for k in range(nw):
        i = bisect.bisect_left(seg, a0 + k*5.0)
        j = bisect.bisect_left(seg, a0 + (k+1)*5.0)
        cnt.append(j-i)
    m = sum(cnt)/len(cnt)
    v = sum((c-m)**2 for c in cnt)/len(cnt)
    print("bande %2d (hauteurs ~%6.0f–%6.0f) : fenêtres %5d ; compte moyen %.4f ; Σ²(5) = %.4f ; GUE %.4f ; Poisson 5" % (
        b+1, tab[b*10000], tab[min((b+1)*10000, len(tab))-1], nw, m, v, sigma2_gue(5.0)))

# ---------- empreinte et durée ----------
emp = hashlib.sha256("|".join("%.6f" % (res_s2[L][2]) for L in sorted(res_s2) ).encode()).hexdigest()[:16]
print("durée : %.1f s" % (time.time()-tstart))
print("EMPREINTE DE SESSION :", emp)
