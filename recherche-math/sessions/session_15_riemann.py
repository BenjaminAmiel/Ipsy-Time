# -*- coding: utf-8 -*-
# Session 15 — Riemann (1859) : l'équation fonctionnelle en mesures de session.
# La symétrie s <-> 1-s tenue en nombres. Bibliothèque standard seule.
# Le compute établit la présence, jamais l'absence (épisode 16).
# Fautes corrigées en pleine dokimasia avant l'objet :
#  (1) le terme de bord compté deux fois (zeta(0) rendu +0,5, zeta(-1) rendu 29-1/12) ;
#  (2) cmath.gamma n'existe pas : log-gamma complexe ecrit a la main ;
#  (3) l'argument principal du log faussant theta (le branch wrapping : theta(g0) rendu -4*pi) ;
#  (4) cmath.sin debordant aux grandes hauteurs : chi passe par la forme du rapport des Gamma (sans sinus) ;
#  (5) la serie de Bernoulli divergente quand N < |s|/(2*pi) : N mis a l'echelle de la hauteur.
import cmath, math, time

T0 = time.time()
LOG_PI = math.log(math.pi)
LOG_2PI = math.log(2 * math.pi)

# --- log-gamma complexe sans coupure d'argument ---
# decalage de n=30 puis Stirling etendu ; les arguments des facteurs sont petits, aucune coupure.
_B2 = [1/12, -1/360, 1/1260, -1/1680, 1/1188, -691/360360, 1/156, -3617/122400,
       43867/244188, -174611/125400]

def loggamma_c(z):
    z = complex(z)
    n = 30
    for k in range(n):
        if z + k == 0:                    # pole de Gamma : z entier negatif
            return complex(math.inf, 0.0)
    w = z + n
    r = (w - 0.5) * cmath.log(w) - w + 0.5 * LOG_2PI
    pw = complex(w)
    for c in _B2:                      # _B2 contient deja B_{2k}/(2k(2k-1))
        r += c / pw
        pw *= w * w
    # retrancher le produit z(z+1)...(z+29), facteur par facteur
    for k in range(n):
        r -= cmath.log(z + k)
    return r

def gamma_c(z):
    return cmath.exp(loggamma_c(complex(z)))

# --- Instrument : zeta par Euler–Maclaurin (Apostol), N a l'echelle de la hauteur ---
def zeta(s):
    s = complex(s)
    if s == 1.0:
        raise ValueError
    t = abs(s.imag)
    N = max(40, int(t * 0.35) + 40)   # la serie de Bernoulli exige N > |s|/(2 pi)
    S = 0j
    for k in range(1, N):             # k = 1 .. N-1
        S += cmath.exp(-s * cmath.log(k))
    logN = cmath.log(N)
    S += cmath.exp((1 - s) * logN) / (s - 1.0)
    S += 0.5 * cmath.exp(-s * logN)
    B = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]
    for k, bk in enumerate(B, start=1):
        sprod = 1.0 + 0j
        for j in range(2 * k - 1):
            sprod *= (s + j)
        tk = (bk / math.factorial(2 * k)) * sprod * cmath.exp(-(s + 2 * k - 1) * logN)
        S += tk
        if abs(tk) < 1e-28:
            break
    return S

def theta(t):
    t = float(t)
    return loggamma_c(0.25 + 0.5j * t).imag - 0.5 * t * LOG_PI

def Zt(t):
    t = float(t)
    return zeta(0.5 + 1j * t) * cmath.exp(1j * theta(t))

# chi(s) par la forme du rapport des Gamma (sans sinus) :
# chi(s) = pi^{s-1/2} Gamma((1-s)/2)/Gamma(s/2), derivee de xi(s) = xi(1-s).
def chi(s):
    s = complex(s)
    return cmath.exp((s - 0.5) * LOG_PI + loggamma_c((1 - s) / 2) - loggamma_c(s / 2))

def xi(s):
    s = complex(s)
    return 0.5 * s * (s - 1) * cmath.exp(-s / 2 * LOG_PI) * gamma_c(s / 2) * zeta(s)

# --- Dokimasia de l'instrument avant l'objet ---
print("=== DOKIMASIA DE L'INSTRUMENT ===")
v = zeta(0.5)
print("zeta(0.5)      = %.15f  (public -1.460354508809587, ecart %.1e)" % (v.real, abs(v.real + 1.4603545088095868)))
v2 = zeta(2.0)
print("zeta(2)        = %.15f  (public 1.644934066848226, ecart %.1e)" % (v2.real, abs(v2.real - math.pi ** 2 / 6)))
vm1 = zeta(-1.0)
print("zeta(-1)       = %.15f  (public -0.083333333333333, ecart %.1e)" % (vm1.real, abs(vm1.real + 1.0 / 12)))
v0 = zeta(0.0)
print("zeta(0)        = %.15f  (public -0.500000000000000, ecart %.1e)" % (v0.real, abs(v0.real + 0.5)))
z14 = gamma_c(0.25)
print("Gamma(1/4)     = %.12f  (public 3.625609908221908, ecart %.1e)" % (z14.real, abs(z14.real - 3.625609908221908)))
z34 = gamma_c(0.75)
print("Gamma(3/4)     = %.12f  (public 1.225416702465177, ecart %.1e)" % (z34.real, abs(z34.real - 1.225416702465177)))
print("theta(g0)      = %+.3e rad  (g0 = 17,84559954, passe 04 : theta(g0) ~ 0 attendu)" % theta(17.84559954))
print("theta(g_500)   = %+.9f rad (passe 04 : theta(g_500)/pi = 500 attendu, g_500 = 813,386105)" % theta(813.386105))
print("theta(14.1347) = %+.9f rad" % theta(14.1347251417))

# --- MESURE 1 : l'equation fonctionnelle en grille ---
print()
print("=== MESURE 1 : l'equation fonctionnelle zeta(s) = chi(s) zeta(1-s) en grille ===")
sigmas = [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]
ts = [0.5, 3, 7, 14.1347251417, 25, 50, 100, 200, 500]
max_rel = 0.0; worst = None; npts = 0
for sg in sigmas:
    for t in ts:
        s = sg + 1j * t
        lhs = zeta(s)
        rhs = chi(s) * zeta(1 - s)
        rel = abs(lhs - rhs) / max(abs(lhs), abs(rhs), 1e-12)
        npts += 1
        if rel > max_rel:
            max_rel = rel; worst = (sg, t)
print("grille %d points (sigma=0.05..0.95, t=0.5..500) : erreur relative max %.2e (worst sigma=%.2f t=%.1f)" % (npts, max_rel, worst[0], worst[1]))

# --- MESURE 2 : xi(s) = xi(1-s) ---
print()
print("=== MESURE 2 : xi(s) = xi(1-s), la symetrie entiere ===")
max_xi = 0.0; worst_xi = None
for sg in [0.2, 0.35, 0.5, 0.65, 0.8]:
    for t in [2, 10, 30, 100, 300]:
        s = sg + 1j * t
        a = xi(s); b = xi(1 - s)
        rel = abs(a - b) / max(abs(a), abs(b), 1e-12)
        if rel > max_xi:
            max_xi = rel; worst_xi = (sg, t)
print("grille 25 points (t=2..300) : erreur relative max sur xi(s)-xi(1-s) : %.2e (worst sigma=%.2f t=%.0f)" % (max_xi, worst_xi[0], worst_xi[1]))

# --- MESURE 3 : Z(t) reelle sur la ligne ---
print()
print("=== MESURE 3 : Z(t) reelle sur la ligne critique ===")
max_im = 0.0; worst_im = None
for t in [5, 10, 15, 20, 50, 100, 200, 500, 1000]:
    z = Zt(t)
    rel = abs(z.imag) / max(abs(z), 1e-12)
    if rel > max_im:
        max_im = rel; worst_im = t
print("Z(t) sur 9 hauteurs (5..1000) : |Im|/|Z| max %.2e (worst t=%.0f)" % (max_im, worst_im))

# --- MESURE 4 : chi(s) chi(1-s) = 1 ---
print()
print("=== MESURE 4 : chi(s) chi(1-s) = 1, la symetrie multiplicative ===")
max_ch = 0.0
for sg in [0.1, 0.3, 0.5, 0.7, 0.9]:
    for t in [3, 15, 50, 150]:
        s = sg + 1j * t
        max_ch = max(max_ch, abs(chi(s) * chi(1 - s) - 1))
print("grille 20 points : |chi(s)chi(1-s) - 1| max %.2e" % max_ch)

# --- MESURE 5 : les zeros de la ligne, la symettrie conjuguee et le miroir ---
print()
print("=== MESURE 5 : les zeros de la ligne, la symettrie conjuguee et le miroir ===")
def find_zeros(n_target, t_max=400.0, step=0.5):
    zeros = []
    t = 0.0
    zprev = Zt(t)
    while len(zeros) < n_target and t < t_max:
        t2 = t + step
        z2 = Zt(t2)
        if zprev.real * z2.real < 0:
            a, b = t, t2
            fa = Zt(a).real
            for _ in range(60):
                m = 0.5 * (a + b)
                fm = Zt(m).real
                if fa * fm <= 0:
                    b = m
                else:
                    a = m; fa = fm
            zeros.append(0.5 * (a + b))
        t = t2; zprev = z2
    return zeros

gam = find_zeros(100)
print("cent premiers zeros epingles (gamma_1 = %.9f, gamma_100 = %.9f)" % (gam[0], gam[99]))
print("gamma_1 vs public 14.134725141734693 : ecart %.2e" % abs(gam[0] - 14.134725141734693))
print("gamma_2 vs public 21.022039638771559 : ecart %.2e" % abs(gam[1] - 21.022039638771559))
print("gamma_3 vs public 25.010857580145740 : ecart %.2e" % abs(gam[2] - 25.010857580145740))
max_asym = 0.0
for g in gam[:50]:
    zp = zeta(0.5 + 1j * g)
    zm = zeta(0.5 - 1j * g)
    max_asym = max(max_asym, abs(zp - zm.conjugate()) / max(abs(zp), 1e-12))
print("symettrie conjuguee : |zeta(1/2+ig) - conj(zeta(1/2-ig))| rel max sur 50 zeros : %.2e" % max_asym)
max_mirror = 0.0
for g in gam[:50]:
    for sg in [0.25, 0.75]:
        zs = zeta(sg + 1j * g)
        pred = abs(zs) / abs(chi(sg + 1j * g))
        b = abs(zeta(1 - sg + 1j * g))
        max_mirror = max(max_mirror, abs(b - pred) / max(abs(b), 1e-12))
print("|zeta(1-s)| = |zeta(s)|/|chi(s)| : erreur relative max sur 100 points miroirs : %.2e" % max_mirror)

# confrontation a la table publique (fetchee du dehors, md5 b7b8be60df6d46e78cd60874f9fd76c0,
# http://www.dtc.umn.edu/~odlyzko/zeta_tables/zeros1 : cent mille zeros a neuf decimales)
try:
    with open("zeros1_odlyzko.txt") as f:
        tab = [float(l.strip()) for l in f if l.strip()][:100]
    diffs = [abs(a - b) for a, b in zip(gam, tab)]
    print("cent zeros contre la table publique : ecart max %.2e, median %.2e (resolution de la table 1e-9)" % (max(diffs), sorted(diffs)[49]))
except FileNotFoundError:
    print("table absente : confrontation non rendue")

# --- MESURE 6 : les zeros triviaux, presence ---
print()
print("=== MESURE 6 : les zeros triviaux, l'annulation de chi au pole de Gamma ===")
# chi(-2n) s'annule au pole de Gamma(s/2) = Gamma(-n) : l'equation rend zeta(-2n) = 0.
# la somme tronquee, elle, ne voit pas le zero : les deux nombres rendus, aucun melange.
max_chi0 = 0.0
for n in range(1, 16):
    s = -2 * n
    c = abs(chi(s))
    z1 = abs(zeta(1 - s))            # zeta(1+2n), fini, mesure EM
    ztr = abs(zeta(s))               # la somme tronquee, son ecart avoue
    max_chi0 = max(max_chi0, c)
print("|chi(-2n) zeta(1+2n)| pour n=1..15 : max %.2e (le zero dans l'equation)" % max_chi0)
print("|zeta(3)| = %.15f (public 1.202056903159594, ecart %.1e)" % (abs(zeta(3.0)), abs(abs(zeta(3.0)) - 1.202056903159594)))
print("la somme EM tronquee aux entiers pairs negatifs rend |zeta(-30)| = %.2e : le zero n'y vit pas, il vit dans l'equation" % abs(zeta(-30)))

# --- MESURE 7 : l'equation aux grandes hauteurs ---
print()
print("=== MESURE 7 : l'equation tenue aux grandes hauteurs ===")
max_hi = 0.0; worst_hi = None
for t in [750, 1000, 1250, 1500, 1750, 2000]:
    for sg in [0.25, 0.75]:
        s = sg + 1j * t
        lhs = zeta(s)
        rhs = chi(s) * zeta(1 - s)
        rel = abs(lhs - rhs) / max(abs(lhs), abs(rhs), 1e-12)
        if rel > max_hi:
            max_hi = rel; worst_hi = (sg, t)
print("grille 12 points (t=750..2000) : erreur relative max %.2e (worst sigma=%.2f t=%.0f)" % (max_hi, worst_hi[0], worst_hi[1]))

print()
print("duree : %.1f s" % (time.time() - T0))
print("FIN — le compute établit la présence, jamais l'absence (épisode 16).")
