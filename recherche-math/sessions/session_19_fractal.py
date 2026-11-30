# -*- coding: utf-8 -*-
# SESSION 19 — La lecture fractale de l'escalier : la fluctuation (psi(x) - x)/sqrt(x), stationnaire en ln(x).
# Item 19 de la queue de recherche fondamentale (dépôt Ipsy-Time, dossier recherche-math).
# Né de l'axiome de la pièce 30j (« toute lecture du réel est fractale »), relu depuis les objets de la charte.
# Bibliothèque standard seule. Le compute établit la présence, jamais l'absence (épisode 16).
# Raté de la première version consigné : le relevé de psi aux points de corrélation par la grille
# en u ajoutait un bruit de rampe (rms 2,19 au lieu de 0,21) — corrigé : un seul passage du crible,
# les points de corrélation relevés exactement comme les points de grille.

import math, time, hashlib

t0 = time.time()

# ---------- LA TABLE PUBLIQUE ----------
# La table d'Odlyzko : cent mille premiers zéros non triviaux à neuf décimales,
# fetchée du dehors (www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1),
# 1 800 000 octets, md5 b7b8be60df6d46e78cd60874f9fd76c0 — la même empreinte que les passes 14, 15, 16 et 17.
raw = open("zeros1.dat", "rb").read()
md5 = hashlib.md5(raw).hexdigest()
assert md5 == "b7b8be60df6d46e78cd60874f9fd76c0", md5
gammas = [float(s) for s in raw.decode().split()]
assert len(gammas) == 100000, len(gammas)
assert abs(gammas[0] - 14.134725142) < 5e-10, gammas[0]
assert abs(gammas[1] - 21.022039639) < 5e-10, gammas[1]
assert abs(gammas[99999] - 74920.827499) < 5e-4, gammas[99999]
print("TABLE : 100000 zéros, md5", md5, "| gamma_1 =", gammas[0], "| gamma_100000 =", gammas[99999])

# ---------- LE CRIBLE : psi(x) = somme de Lambda(n) pour n <= x ----------
X = 10 ** 7
L = math.log
Lam = [0.0] * (X + 1)
is_comp = bytearray(X + 1)
for p in range(2, X + 1):
    if not is_comp[p]:
        if p * p <= X:
            for m in range(p * p, X + 1, p):
                is_comp[m] = 1
        lp = L(p)
        m = p
        while m <= X:
            Lam[m] = lp
            m *= p
npr = sum(1 for n in range(2, X + 1) if not is_comp[n])
assert npr == 664579, npr
print("CRIBLE : 664579 premiers sous 10^7 (dokimasia)")

# ---------- LES DEUX GRILLES RELEVÉES EN UN SEUL PASSAGE ----------
# grille dense en u (statistique) : 4000 points de ln(100) a ln(10^7)
# grille de corrélation : 300 points exacts de ln(10^4) a ln(10^7)
U_MIN, U_MAX = L(100.0), L(float(X))
NG = 4000
du = (U_MAX - U_MIN) / (NG - 1)
grid_x = [math.exp(U_MIN + i * du) for i in range(NG)]
NC = 300
corr_x = [math.exp(L(1e4) + i * (L(1e7) - L(1e4)) / (NC - 1)) for i in range(NC)]
merged = sorted(set(grid_x) | set(corr_x))
psi_at = {}
s = 0.0
mi = 0
for n in range(1, X + 1):
    s += Lam[n]
    while mi < len(merged) and n >= merged[mi]:
        psi_at[merged[mi]] = s
        mi += 1
while mi < len(merged):
    psi_at[merged[mi]] = s
    mi += 1
print("DOKIMASIA : psi(10^7) =", round(s, 2), "(passe 17 : 9998539.40)")
print("RELEVE    : psi exact aux", NC, "points de corrélation et aux", NG, "points de grille (le raté de rampe corrigé)")

F_meas = [(psi_at[x] - x) / math.sqrt(x) for x in grid_x]
F_c = [(psi_at[x] - x) / math.sqrt(x) for x in corr_x]

def stats(vals):
    n = len(vals)
    mean = sum(vals) / n
    rms = math.sqrt(sum(v * v for v in vals) / n)
    return min(vals), max(vals), mean, rms

def corr(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((x - mb) ** 2 for x in b)
    return sum((a[i] - ma) * (b[i] - mb) for i in range(n)) / math.sqrt(va * vb)

# ---------- (a) LA BORNETUDE : F O(1) SUR CINQ ORDRES DE GRANDEUR ----------
print()
print("(a) LA FLUCTUATION NORMALISÉE PAR ÉTAGE : min / max / moyenne / rms de F")
etages = [(1e2, 1e3), (1e3, 1e4), (1e4, 1e5), (1e5, 1e6), (1e6, 1e7)]
for (a, b) in etages:
    vals = [F_meas[i] for i in range(NG) if a <= grid_x[i] <= b]
    lo, hi, mean, rms = stats(vals)
    print("   étage 10^%d-10^%d : n=%4d  min=%+7.3f  max=%+7.3f  moy=%+7.4f  rms=%.4f" %
          (round(L(a) / L(10)), round(L(b) / L(10)), len(vals), lo, hi, mean, rms))
print("   l'écart brut psi-x grandit comme sqrt(x) (passe 17 : -5,95 / +51,56 / -1460,60) ;")
print("   normalisé, F tient O(1) partout — la même amplitude à toute échelle")

# ---------- (b) LA STATIONNARITÉ EN u : rms locale par fenêtres ----------
print()
print("(b) LA STATIONNARITÉ EN ln(x) : rms de F par fenêtre de largeur du = 1.0")
W = 1.0
wins = []
lo_u = U_MIN
while lo_u + W <= U_MAX:
    vals = [F_meas[i] for i in range(NG) if lo_u <= U_MIN + i * du < lo_u + W]
    if len(vals) >= 20:
        wins.append((lo_u, math.sqrt(sum(v * v for v in vals) / len(vals))))
    lo_u += W
rms_w = [r for (_, r) in wins]
print("   fenêtres :", len(wins), "| rms min = %.4f | rms max = %.4f | rms moyen = %.4f | rapport max/min = %.2f" %
      (min(rms_w), max(rms_w), sum(rms_w) / len(rms_w), max(rms_w) / min(rms_w)))

# ---------- (c) LA VARIANCE THÉORIQUE ----------
print()
print("(c) LA VARIANCE DE LA FORMULE : Var(F) ~ somme 2/(1/4+gamma^2) sur la table")
var_th = sum(2.0 / (0.25 + g * g) for g in gammas)
print("   somme sur la table (100000 zéros) : %.5f  -> rms théorique %.4f" % (var_th, math.sqrt(var_th)))
print("   part du premier zéro : %.0f %% de la variance | des dix premiers : %.0f %%" %
      (100 * (2.0 / (0.25 + gammas[0] ** 2)) / var_th,
       100 * sum(2.0 / (0.25 + g * g) for g in gammas[:10]) / var_th))

# ---------- (d) LA RECONSTRUCTION : F_th AU N ZÉROS, CORRÉLATION AU MESURÉ ----------
print()
print("(d) LA RECONSTRUCTION : F mesuré (relevé exact) contre F formule, 300 points")
uc = [L(x) for x in corr_x]
for NZ in (1, 10, 100, 1000, 100000):
    Fth = []
    for u in uc:
        acc = 0.0
        for g in gammas[:NZ]:
            acc += 2.0 * math.cos(g * u - math.atan(2.0 * g)) / math.sqrt(0.25 + g * g)
        Fth.append(-acc)
    c = corr(F_c, Fth)
    err = [F_c[i] - Fth[i] for i in range(NC)]
    rms_err = math.sqrt(sum(e * e for e in err) / NC)
    print("   N=%6d zéros : corrélation = %.4f | rms(F_mes - F_th) = %.4f" % (NZ, c, rms_err))
_, _, _, rms_c = stats(F_c)
print("   rms(F mesuré) sur la plage = %.4f  (le résidu N=100000 étant le bruit de saut de l'escalier)" % rms_c)
# le sous-domaine haut : les sauts plus denses, le résidu attendu plus bas
i_mid = NC // 2
c100k_haute = None
Fth = []
for u in uc[i_mid:]:
    acc = 0.0
    for g in gammas:
        acc += 2.0 * math.cos(g * u - math.atan(2.0 * g)) / math.sqrt(0.25 + g * g)
    Fth.append(-acc)
c_h = corr(F_c[i_mid:], Fth)
err = [F_c[i_mid + k] - Fth[k] for k in range(len(Fth))]
print("   plage haute [10^5.5, 10^7], N=100000 : corrélation = %.4f | rms résidu = %.4f" %
      (c_h, math.sqrt(sum(e * e for e in err) / len(err))))

# ---------- (e) LE SPECTRE ----------
print()
print("(e) LE SPECTRE : amplitudes 2/|rho| et périodes en u des dix premiers zéros")
for k in range(10):
    g = gammas[k]
    print("   gamma_%d = %10.6f | amplitude 2/|rho| = %.4f | période en u = %.4f" %
          (k + 1, g, 2.0 / math.sqrt(0.25 + g * g), 2 * math.pi / g))

print()
print("TEMPS : %.1f s" % (time.time() - t0))
