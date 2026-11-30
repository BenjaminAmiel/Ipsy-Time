# -*- coding: utf-8 -*-
# Session du 30 novembre 2026 - passe 08, les verifications publiques en bornes de session.
# Objets publics : Gourdon 2004 (avec Demichel, les 10^13 premiers zeros sur la ligne,
#   et deux milliards autour du 10^24-ieme), Platt et Trudgian 2021 (Bulletin LMS 53(3),
#   hauteur verifiee T_PT = 3 000 175 332 800, soit 12 363 153 437 138 zeros sur la ligne),
#   Odlyzko 1987 (la table de confrontation des premiers zeros).
# Instrument : zeta par Euler-Maclaurin (celui de la passe 05, corrige), Hardy Z par theta,
#   le compte de Riemann-von Mangoldt en arithmetique decimale (module decimal, 50 chiffres).
# Le compute mesure la presence, il ne prouve pas (episode 16).
import math, cmath
from decimal import Decimal, getcontext

getcontext().prec = 60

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

def zeta(s, K=10):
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
    cur = cpow_neg(N, s)
    cur = cmul(cur, cpow_neg(N, (1.0, 0.0)))
    n2 = cpow_neg(N, (2.0, 0.0))
    for k in range(1, K + 1):
        while m < 2*k - 1:
            sp = cmul(sp, (a + m, b)); m += 1
        coef = BERN[2*k] / math.factorial(2*k)
        acc = cadd(acc, (coef*(sp[0]*cur[0] - sp[1]*cur[1]),
                          coef*(sp[0]*cur[1] + sp[1]*cur[0])))
        cur = cmul(cur, n2)
    return acc

def theta_t(t):
    # Stirling : theta(t) ~ t/2 * log(t/(2*pi e)) + pi/8 + 1/(48t) + 7/(5760 t^3)
    return 0.5*t*math.log(t/(2*math.pi*math.e)) + math.pi/8 + 1/(48*t) + 7/(5760*t**3)

def hardy_Z(t):
    # Z(t) = e^{i theta(t)} zeta(1/2 + it)  (partie reelle)
    z = zeta((0.5, t))
    th = theta_t(t)
    c = math.cos(th); s = math.sin(th)
    return z[0]*c - z[1]*s

def bissect(f, a, b, tol=1e-10):
    fa = f(a)
    for _ in range(200):
        m = 0.5*(a + b)
        fm = f(m)
        if fa*fm <= 0: b = m
        else: a = m; fa = fm
        if b - a < tol: break
    return 0.5*(a + b)

print("== dokimasia de l'instrument ==")
# zeta(0.5) public : -1.4603545088095868
z = zeta((0.5, 0.0))
print("zeta(0.5) =", z[0], " (public -1.4603545088095868, ecart", abs(z[0] + 1.4603545088095868), ")")
z1 = zeta((0.5, 14.134725141734869))
Zg1 = hardy_Z(14.134725141734869)
print("|zeta(gamma_1)| =", abs(complex(*z1)), " ; Z(gamma_1) =", Zg1)

print("\n== les mille zeros de session, confrontes ==")
gammas = []
t = 14.0
prev = hardy_Z(t)
count = 0
t = 14.0
dt = 0.05
tcur = 14.0
fprev = hardy_Z(tcur)
while count < 1000:
    tnext = tcur + dt
    fnext = hardy_Z(tnext)
    if fprev*fnext <= 0:
        g = bissect(hardy_Z, tcur, tnext)
        gammas.append(g)
        count += 1
    tcur = tnext; fprev = fnext
print("gamma_1     =", f"{gammas[0]:.12f}")
print("gamma_2     =", f"{gammas[1]:.12f}")
print("gamma_100   =", f"{gammas[99]:.12f}")
print("gamma_1000  =", f"{gammas[999]:.12f}", " (public 1419.4224809584, passe 05 : 1419.4224809460)")
# Z a chaque zero : la valeur residuelle
res = [abs(hardy_Z(g)) for g in gammas[::100]]
print("max |Z| aux zeros (tous les 100) :", f"{max(res):.2e}")

print("\n== le compte de Riemann-von Mangoldt en decimal ==")
D0 = Decimal(3) * 0
def N_mangoldt(T):
    # N(T) = T/(2 pi) * log(T/(2 pi e)) + 7/8
    T = Decimal(T)
    two_pi = 2 * Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
    e = Decimal("2.71828182845904523536028747135266249775724709369995957496696763")
    x = T / two_pi
    return x * (x / e).ln() + Decimal(7) / 8

T_PT = 3_000_175_332_800
NPT = N_mangoldt(T_PT)
print("N(3 000 175 332 800) asymptotique =", str(NPT)[:22])
print("compte exact de Platt et Trudgian  = 12363153437138")
print("ecart =", str(Decimal("12363153437138") - NPT)[:22])

# Resolution de la hauteur pour les 10^13 premiers zeros de Gourdon
# N(T) = 10^13 ; lecture publique (resolue par tiers) : 2 445 999 556 028 <= T <= 2 445 999 556 032
lo, hi = Decimal("2445999556020"), Decimal("2445999556040")
for _ in range(200):
    mid = (lo + hi) / 2
    if N_mangoldt(mid) < Decimal(10**13): lo = mid
    else: hi = mid
T_gourdon = (lo + hi) / 2
print("\nhauteur resolue pour N = 10^13 :", str(T_gourdon)[:26])
print("(lecture publique par tiers : entre 2 445 999 556 028 et 2 445 999 556 032)")

print("\n== la fraction de session dans le domaine verifie ==")
g1000 = gammas[999]
frac_T = Decimal(repr(g1000)) / Decimal(T_PT)
print("hauteur de session (gamma_1000) / hauteur Platt-Trudgian =", str(frac_T)[:8], "e-10, soit 4,7311 pour cent milliardiemes")
print("rapport de compte : 1000 / 12 363 153 437 138 = 8,0885512348e-11 (1 pour 1,24 x 10^10)")
print("rapport a Gourdon : 1000 / 10^13 = 1e-10 (1 pour 10^10)")

print("\n== la simplicite lue en signe (mesure de presence, jamais preuve) ==")
# pente de Z aux zeros : signe alterne = zeros separes (presence mesuree de la regularite)
slopes = []
for i in range(0, 100):
    g = gammas[i]
    d = 1e-6
    slopes.append((hardy_Z(g + d) - hardy_Z(g - d)) / (2*d))
alts = sum(1 for i in range(1, len(slopes)) if slopes[i]*slopes[i-1] < 0)
print("pentes consecutives de signe oppose (sur les 100 premiers zeros) :", alts, "sur", len(slopes)-1)
print("(presence de zeros separes mesuree ; l'absence de zero multiple ailleurs n'est pas mesuree)")

print("\n== von Mangoldt de la session ==")
Ns = N_mangoldt(Decimal(repr(g1000)))
print("N(gamma_1000) asymptotique =", str(Ns)[:18], "; la session en compte 1000")

print("\n== la confrontation a la table d'Odlyzko (fetchee du dehors) ==")
# http://www.dtc.umn.edu/~odlyzko/zeta_tables/zeros1 : 100 000 zeros a neuf decimales
try:
    od = [float(l.strip()) for l in open("zeros1_odlyzko.txt")][:1000]
    diffs = [abs(a - b) for a, b in zip(gammas[:1000], od)]
    print("1000 zeros confrontes ; ecart max", f"{max(diffs):.3e}",
          "au n°", diffs.index(max(diffs)) + 1,
          "; median", f"{sorted(diffs)[500]:.3e}",
          "; ecarts > 1e-8 :", sum(1 for d in diffs if d > 1e-8))
except FileNotFoundError:
    print("table absente du dossier ; la confrontation se rejoue au telechargement")
