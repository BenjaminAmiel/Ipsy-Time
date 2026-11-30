# -*- coding: utf-8 -*-
# SESSION 17 — La formule explicite de von Mangoldt sur psi(x) : l'oscillation portée par les zéros.
# Item 17 de la queue de recherche fondamentale (dépôt Ipsy-Time, dossier recherche-math).
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).

import math, time

t0 = time.time()

# ---------- LA TABLE PUBLIQUE ----------
# La table d'Odlyzko : cent mille premiers zéros non triviaux à neuf décimales,
# fetchée du dehors (www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1),
# 1 800 000 octets, md5 b7b8be60df6d46e78cd60874f9fd76c0 — la même empreinte que les passes 14, 15 et 16.
gammas = []
with open("zeros1.dat") as f:
    for line in f:
        s = line.strip()
        if s:
            gammas.append(float(s))
assert len(gammas) == 100000, len(gammas)
assert abs(gammas[0] - 14.134725142) < 5e-10, gammas[0]
assert abs(gammas[1] - 21.022039639) < 5e-10, gammas[1]
assert abs(gammas[99999] - 74920.827499) < 5e-4, gammas[99999]  # la table tranche : la mémoire de l'instance disait 74 921, fautive, l'aveu en pièce

# ---------- LE CRIBLE : psi(x) = somme de Lambda(n) pour n <= x ----------
X = 10 ** 7
L = math.log

# crible d'Ératosthène sur tableau d'octets
comp = bytearray(X + 1)
primes = []
for i in range(2, X + 1):
    if not comp[i]:
        primes.append(i)
        if i * i <= X:
            step = i
            start = i * i
            comp[start:X + 1:step] = b"\x01" * (((X - start) // step) + 1)

# Lambda(n) = L(p) si n = p^k, sinon 0 — par accumulation sur les puissances
lam = [0.0] * (X + 1)
for p in primes:
    lp = L(p)
    pk = p
    while pk <= X:
        lam[pk] = lp
        pk *= p

# prefix : psi[x] pour x entier
psi = [0.0] * (X + 1)
acc = 0.0
for n in range(1, X + 1):
    acc += lam[n]
    psi[n] = acc

# dokimasia du crible : psi(10) = ln(ppcm(1..10)) = ln 2520
psi10 = psi[10]
assert abs(psi10 - L(2520)) < 1e-12, (psi10, L(2520))
# recoupement public : psi(10^7) recoupe la passe 01
psi_1e7 = psi[X]

def psi_sieve(x):
    """psi(x) au crible, x réel >= 1."""
    fl = math.floor(x)
    return psi[fl]

# ---------- LA FORMULE EXPLICITE ----------
# psi_0(x) = x - sum_rho x^rho/rho - log(2 pi) - (1/2) log(1 - x^-2)
# zéros appariés sur la ligne : x^rho/rho + x^(1-rho)/(1-rho) = 2 Re(x^rho/rho)
CSTE = L(2 * math.pi)

def psi_expl(x, N):
    """Formule explicite tronquée aux N premiers zéros (appariés)."""
    s = 0.0
    lx = L(x)
    sqx = math.sqrt(x)
    for g in gammas[:N]:
        # x^rho = sqrt(x) e^{i g lx} ; rho = 1/2 + i g
        e = math.cos(g * lx)
        sn = math.sin(g * lx)
        # (x^rho)/rho = sqx * e^{i(g lx)} / (0.5 + i g)
        # partie réelle : sqx * (e*(0.5) + sn*g) / (0.25 + g*g)
        den = 0.25 + g * g
        s += sqx * (0.5 * e + g * sn) / den
    return x - 2.0 * s - CSTE - 0.5 * L(1.0 - 1.0 / (x * x))

out = []
def w(*a):
    out.append(" ".join(str(x) for x in a))

w("SESSION 17 — LA FORMULE EXPLICITE DE VON MANGOLDT SUR psi(x) — L'OSCILLATION PORTÉE PAR LES ZÉROS")
w("Item 17 — la queue fetchée (blob 73b34ee4), la prise commit fbd83c3d ; bibliothèque standard seule ; table d'Odlyzko fetchée du dehors.")
w("")
w("--- DOKIMASIA DE LA TABLE ET DU CRIBLE ---")
w("table : 100000 zéros, gamma_1 = %.9f, gamma_2 = %.9f, gamma_100000 = %.6f" % (gammas[0], gammas[1], gammas[99999]))
w("crible dokimasié : psi(10) = ln 2520 = %.6f exact" % psi10)
w("psi(10^7) = %.2f — la passe 01 rendait 9 998 539,40" % psi_1e7)
w("nombre de premiers sous 10^7 : %d" % len(primes))
w("")

# ---------- M1 : LA DÉVIATION psi(x) - x ----------
w("--- M1 : LA DÉVIATION psi(x) - x AUX ÉTAGES ---")
for k in range(2, 8):
    x = 10.0 ** k
    d = psi_sieve(x) - x
    w("x = 10^%d : psi(x) - x = %+.2f  (psi/x = %.6f)" % (k, d, psi_sieve(x) / x))
w("")

# ---------- M2 : LA CONVERGENCE TRONQUÉE ----------
w("--- M2 : |psi_explicite(N) - psi_crible| SELON N ET x ---")
xs = [10.0 ** 3.5, 10.0 ** 4.5, 10.0 ** 5.5, 10.0 ** 6.5]
Ns = [10, 30, 100, 300, 1000, 3000]
for x in xs:
    ps = psi_sieve(x)
    ligne = []
    for N in Ns:
        err = abs(psi_expl(x, N) - ps)
        ligne.append("N=%d: %.2f" % (N, err))
    w("x = 10^%.1f : %s" % (L(x) / L(10), "  ".join(ligne)))
w("")

# ---------- M3 : L'ONDE PORTE L'ERREUR ----------
w("--- M3 : L'ONDE DES ZÉROS PORTE L'ERREUR DU COMPTE ---")
M = 200
N3 = 1000
pts = []
i = 0
while len(pts) < M:
    lx = L(10.0 ** 4) + (L(10.0 ** 6.5) - L(10.0 ** 4)) * (i / (M - 1.0))
    pts.append(math.exp(lx))
    i += 1
errs = []
for x in pts:
    errs.append(psi_sieve(x) - x)
# onde = -(2 Re sum) - CSTE - 0.5 log(...) : la partie de droite moins x
waves = []
for x in pts:
    lx = L(x)
    sqx = math.sqrt(x)
    s = 0.0
    for g in gammas[:N3]:
        e = math.cos(g * lx)
        sn = math.sin(g * lx)
        den = 0.25 + g * g
        s += sqx * (0.5 * e + g * sn) / den
    waves.append(-2.0 * s - CSTE - 0.5 * L(1.0 - 1.0 / (x * x)))
n = len(errs)
me = sum(errs) / n
mw = sum(waves) / n
cov = sum((errs[i] - me) * (waves[i] - mw) for i in range(n))
ve = sum((e - me) ** 2 for e in errs)
vw = sum((v - mw) ** 2 for v in waves)
r = cov / math.sqrt(ve * vw)
rms_err = math.sqrt(ve / n)
rms_res = math.sqrt(sum((errs[i] - waves[i]) ** 2 for i in range(n)) / n)
w("200 points de 10^4 à 10^6.5, N = 1000 zéros :")
w("corrélation onde du compte / erreur vraie : r = %.4f" % r)
w("erreur rms psi(x) - x : %.2f ; résidu rms (erreur - onde tronquée) : %.2f" % (rms_err, rms_res))
w("")

# ---------- M4 : LA FORMULE PLEINE AUX CENT MILLE ZÉROS ----------
w("--- M4 : LA FORMULE PLEINE (100000 ZÉROS) SUR LA GRILLE ---")
pts4 = pts[:40]
mx = 0.0
sumres = 0.0
worst_x = 0
for x in pts4:
    e = psi_expl(x, 100000) - psi_sieve(x)
    if abs(e) > mx:
        mx = abs(e)
        worst_x = x
    sumres += e * e
w("40 points de 10^4 à 10^6.5 : erreur max = %.2f à x = %.0f ; rms = %.2f" % (mx, worst_x, math.sqrt(sumres / len(pts4))))
w("")

# ---------- M5 : LA MUSIQUE — LE POIDS DE CHAQUE ZÉRO ----------
w("--- M5 : LE POIDS DE CHAQUE ZÉRO À x = 10^6 ---")
x = 10.0 ** 6.5
w("amplitude du n-ième zéro ~ 2*sqrt(x)/|rho_n| ; à x = 10^6.5 :")
for n in (1, 10, 100, 1000, 10000, 100000):
    g = gammas[n - 1]
    amp = 2.0 * math.sqrt(x) / math.hypot(0.5, g)
    w("zéro %6d (gamma = %10.3f) : amplitude %.3f" % (n, g, amp))
w("")
# la fréquence dans l'octave logarithmique : la dérivée de phase est gamma
w("la phase de la n-ième onde est gamma_n * ln(x) : une fréquence pure dans la variable ln(x).")
w("")

# ---------- LE SPECTRE : QUEL ZÉRO RÈGNE À QUELLE HAUTEUR ----------
w("--- LE ZÉRO QUI RÈGNE : CONTRIBUTION MAXIMALE SUR LA GRILLE ---")
# mesure : à chaque x de la grille M3, le zéro de contribution (réelle) la plus grande en valeur absolue
count_first = 0
sample = pts[:100]
for x in sample:
    lx = L(x)
    sqx = math.sqrt(x)
    bestn = -1
    bestv = 0.0
    for n in range(1000):
        g = gammas[n]
        e = math.cos(g * lx)
        sn = math.sin(g * lx)
        den = 0.25 + g * g
        v = abs(sqx * (0.5 * e + g * sn) / den)
        if v > bestv:
            bestv = v
            bestn = n
    if bestn == 0:
        count_first += 1
w("sur 100 points de la grille, le zéro 1 domine l'onde en %d cas" % count_first)
w("(les bas zéros dominent le registre grave ; chaque étage sonore le sien — la lecture, pas une loi)")

w("")
w("durée : %.1f s" % (time.time() - t0))
w("le compute établit la présence, jamais l'absence (épisode 16)")

with open("session_17_sortie.txt", "w") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
