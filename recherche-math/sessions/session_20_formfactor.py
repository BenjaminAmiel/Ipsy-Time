# -*- coding: utf-8 -*-
# session_20_formfactor.py — passe 20, le facteur de forme spectral.
# Item 20 : la transformée de Fourier du noyau de Montgomery, la rampe et le plateau du GUE en mesures de session.
# Sources publiques : Montgomery 1973 (le noyau 1 − (sin πu/πu)²), Dyson et Mehta 1963 (les statistiques du GUE),
# Odlyzko 1987 (la table publique des cent mille zéros, fetchée à son adresse publique,
# md5 b7b8be60df6d46e78cd60874f9fd76c0, 1 800 000 octets, l'empreinte des passes 14 à 19).
# Prise : commit 156ba382, l'item 20 ouvert à la queue (recherche-math/QUEUE.md).
#
# LE RATÉ DE LA PREMIÈRE VERSION, CONSIGNÉ ICI EN PLEINE MESURE. L'estimateur direct
# K = |somme_n exp(2 pi i tau y_n)|²/L par bande fut essayé le premier : il rendit K(1,0) = 71,9,
# interdit par le plateau du GUE (la borne de session : K ne dépasse pas l'ordre de 1 hors tau = 0).
# La cause tenue : la densité moyenne dépliée a ses pics de Bragg aux tau entiers — la trace lente de S
# (l'ordonnée y_n ≈ n − 1,55 de la passe 14) s'aliase en tau = 1 et 2, et les tau commensurables à la bande
# (tau = m/L) annulent la part cohérente (K(0,02) = K(0,05) = 0,0000). Le désordre indépendant, lui, y passait
# sa dokimasia (K moyen 1,028) : la faute n'était visible que sur le spectre raide. L'instrument corrigé
# mesure la corrélation de paires R₂(u) elle-même (la diagonale et la moyenne retirées avant la transformée),
# puis la transforme : K(tau) = 1 − 2 intégrale_0^U (1 − R₂(u)) cos(2 pi tau u) du — l'inverse exact
# de la passe 10. Les nombres de la première version restent en sortie, section ARTEFACT, la trace du raté.
# Seconde faute, triviale, prise en flagrant par l'arrêt même : la boucle des paires suppose la suite rangée,
# les bandes poissonniennes ne l'étaient pas — triées avant l'histogramme, l'aveu ici, le garde-fous en code.
# Troisième faute, tenue par la dokimasia : l'intégrande passée fut R₂, la formule exigeant 1 − R₂ — la courbe
# rendue 2 − tau au lieu de tau, la signature lue en dix points ; la même faute cachée dans les transformées
# par bande, tenue à la relecture avant la poussée, corrigée en toute dernière passe du code.
# Bibliothèque standard seule. Exécuté trois fois aux sorties identiques (seule la ligne de durée variant).
import hashlib, math, cmath, random, time

T0 = time.time()

# ---------- la table ----------
raw = open("zeros1", "rb").read()
md5 = hashlib.md5(raw).hexdigest()
nbytes = len(raw)
gammas = [float(line) for line in raw.decode().split()]
N = len(gammas)
print("table : md5 %s, %d octets, %d zéros" % (md5, nbytes, N))
print("gamma_1 = %.9f   gamma_%d = %.6f" % (gammas[0], N, gammas[-1]))

# ---------- l'instrument : theta par Stirling ----------
BERN = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510]
def log_gamma(z):
    w = (z - 0.5) * cmath.log(z) - z + 0.5 * math.log(2 * math.pi)
    s = 0j
    zz = z * z
    p = 1 / z
    for i, b in enumerate(BERN):
        k = i + 1
        if i > 0:
            p = p / zz
        s += b / (2 * k * (2 * k - 1)) * p
    return w + s

def theta(t):
    return log_gamma(0.25 + 0.5j * t).imag - 0.5 * t * math.log(math.pi)

# dokimasia avant l'objet : les cas publics des passes 14, 16 et 18
print("dokimasia : theta(gamma_1)/pi = %.6f (public -0.550253)" % (theta(gammas[0]) / math.pi))
print("dokimasia : theta(gamma_100000)/pi = %.6f (public 99998.405089)" % (theta(gammas[-1]) / math.pi))

ys = [theta(g) / math.pi for g in gammas]
d = [ys[i + 1] - ys[i] for i in range(N - 1)]
nd = len(d)
mean_d = sum(d) / nd
std_d = math.sqrt(sum((x - mean_d) ** 2 for x in d) / nd)
p01 = sum(1 for x in d if x < 0.1) / nd
print("dokimasia : espacements dépliés n=%d moyenne=%.6f écart-type=%.6f (passes 14/16 : 1.000000 / 0.400931)" % (nd, mean_d, std_d))
print("dokimasia : P(delta<0.1) = %.5f (passe 18 : 0.00079)" % p01)

NB = 20
LB = 5000
bands = [ys[i * LB:(i + 1) * LB] for i in range(NB)]

# ---------- ARTEFACT : la première version consignée en nombres ----------
def ff_direct(bands, taus):
    out = []
    for tau in taus:
        w = 2 * math.pi * tau
        acc = 0.0
        for yband in bands:
            L = len(yband)
            re = 0.0
            im = 0.0
            for y in yband:
                a = w * y
                re += math.cos(a)
                im += math.sin(a)
            acc += (re * re + im * im) / L
        out.append(acc / len(bands))
    return out

taus_artefact = [0.02, 0.05, 0.10, 0.50, 0.90, 1.00, 1.25, 2.00]
Kart = ff_direct(bands, taus_artefact)
print("--- ARTEFACT (première version, le raté en trace) : estimateur direct |S|²/L ---")
for i, t in enumerate(taus_artefact):
    print("K_direct(%.2f) = %.4f" % (t, Kart[i]))

# ---------- l'instrument corrigé : la corrélation de paires mesurée ----------
U = 20.0          # fenetre de la corrélation (la queue de troncature du noyau : 2/(pi²U) = 0.010)
DB = 0.005        # largeur des bins
NBINS = int(U / DB)
sinc2 = lambda u: (math.sin(math.pi * u) / (math.pi * u)) ** 2 if u > 0 else 1.0

def r2_hist(band):
    """histogramme des differences depliees u = y_m - y_n > 0, u <= U ; R2(u) = compte/(N*DB)"""
    h = [0] * NBINS
    n = len(band)
    for i in range(n):
        yi = band[i]
        j = i + 1
        while j < n and band[j] - yi <= U:
            b = int((band[j] - yi) / DB)
            if b >= NBINS: continue
            h[b] += 1
            j += 1
    return [c / (n * DB) for c in h]

# R2 moyenne sur les bandes
hist_total = [0] * NBINS
per_band_hists = []
for band in bands:
    hh = r2_hist(band)
    per_band_hists.append(hh)
    for i in range(NBINS):
        hist_total[i] += hh[i]
R2 = [hist_total[i] / NB for i in range(NBINS)]

# dokimasia de la corrélation mesurée contre le noyau (Montgomery 1973)
dev_kernel = [R2[i] - (1.0 - sinc2((i + 0.5) * DB)) for i in range(NBINS)]
rms_r2 = math.sqrt(sum(x * x for x in dev_kernel) / NBINS)
print("--- la corrélation de paires mesurée (bins de %.3f, fenêtre %.0f) ---" % (DB, U))
print("rms de R2 mesuré au noyau de Montgomery sur la fenêtre : %.4f" % rms_r2)
# creux et plateau, recoupant la passe 10
def moy(lo, hi, arr):
    idx = [i for i in range(NBINS) if lo <= (i + 0.5) * DB < hi]
    return sum(arr[i] for i in idx) / len(idx)
print("creux [0.1,0.6] : R2 mesuré %.4f, noyau %.4f (passe 10 : 0.2967 contre 0.3580)" % (
    moy(0.1, 0.6, R2), moy(0.1, 0.6, [1.0 - sinc2((i + 0.5) * DB) for i in range(NBINS)])))
print("plateau [1.5,3.0] : R2 mesuré %.4f, noyau %.4f (passe 10 : 0.9748 contre 0.9882)" % (
    moy(1.5, 3.0, R2), moy(1.5, 3.0, [1.0 - sinc2((i + 0.5) * DB) for i in range(NBINS)])))

# ---------- la transformée : le facteur de forme ----------
def cos_transform(integrand):
    """K(tau) = 1 - 2*integrale_0^U f(u) cos(2 pi tau u) du, Simpson sur les bins"""
    h = DB
    out = []
    us = [(i + 0.5) * h for i in range(NBINS)]
    taus = [0.01 * i for i in range(1, 201)]   # 0.01 a 2.00
    for tau in taus:
        w = 2 * math.pi * tau
        s = 0.0
        for i in range(NBINS):
            wt = 4.0 if i % 2 == 0 else 2.0
            s += wt * integrand[i] * math.cos(w * us[i])
        integ = s * h / 3.0
        out.append(1.0 - 2.0 * integ)
    return taus, out

taus, K = cos_transform([1.0 - r for r in R2])

# le noyau passe par la même transformée tronquée : la dokimasia du biais de fenêtre
sinc2_bins = [sinc2((i + 0.5) * DB) for i in range(NBINS)]
taus_k, Kk = cos_transform(sinc2_bins)
kg = lambda tau: tau if tau <= 1.0 else 1.0
max_bias = max(abs(Kk[i] - kg(taus[i])) for i in range(len(taus)))
print("--- la transformée dokimasiée ---")
print("le noyau par la même fenêtre : biais maximal de troncature |K_noyau − GUE| = %.4f (queue 2/(pi²U) = %.3f)" % (max_bias, 2 / (math.pi ** 2 * U)))

# le désordre indépendant par le même pipeline (graine 29072025)
rng = random.Random(29072025)
poisson_bands = [sorted([rng.uniform(0.0, 5000.0) for _ in range(LB)]) for _ in range(NB)]
hist_p = [0] * NBINS
for band in poisson_bands:
    hh = r2_hist(band)
    for i in range(NBINS):
        hist_p[i] += hh[i]
R2p = [hist_p[i] / NB for i in range(NBINS)]
taus_p, Kp = cos_transform([1.0 - r for r in R2p])
dev_p = [Kp[i] - 1.0 for i in range(len(Kp))]
rms_p = math.sqrt(sum(x * x for x in dev_p) / len(dev_p))
print("dokimasia Poisson : K moyen = %.4f, rms de l'écart à 1 = %.4f (graine 29072025)" % (sum(Kp) / len(Kp), rms_p))

# ---------- les mesures ----------
print("--- mesures : facteur de forme des zéros (R2 mesurée sur 20 bandes de 5000, transformée en 100 tau) ---")
sel = [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0]
for t in sel:
    i = [j for j, tt in enumerate(taus) if abs(tt - t) < 1e-9][0]
    print("K(%.2f) = %.4f   GUE %.2f   Poisson 1.00" % (t, K[i], kg(t)))

# la rampe : pente par moindres carrés sur [0.1, 0.9]
pts = [(taus[i], K[i]) for i in range(len(taus)) if 0.1 - 1e-9 <= taus[i] <= 0.9 + 1e-9]
mx = sum(p[0] for p in pts) / len(pts)
my = sum(p[1] for p in pts) / len(pts)
pente = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
print("rampe : pente mesurée = %.4f (GUE : 1), ordonnée à l'origine %.4f" % (pente, my - pente * mx))

# le plateau
plat = [K[i] for i in range(len(taus)) if taus[i] >= 1.1 - 1e-9]
print("plateau : K moyen au-delà de 1.1 = %.4f (GUE : 1)" % (sum(plat) / len(plat)))

# les écarts : au GUE exact, au noyau tronqué (le biais de fenêtre retiré), au désordre indépendant
rms_gue = math.sqrt(sum((K[i] - kg(taus[i])) ** 2 for i in range(len(taus))) / len(taus))
rms_kern = math.sqrt(sum((K[i] - Kk[i]) ** 2 for i in range(len(taus))) / len(taus))
rms_poi = math.sqrt(sum((K[i] - 1.0) ** 2 for i in range(len(taus))) / len(taus))
print("rms à la rampe-plateau GUE = %.4f ; au noyau tronqué = %.4f ; au désordre indépendant = %.4f" % (rms_gue, rms_kern, rms_poi))
print("le désordre s'écartant du GUE %.1f fois plus que les zéros" % (rms_poi / rms_gue))

# le tremblé par bande : la transformée de chaque bande seule
half = []
for hh in per_band_hists:
    tb, kb = cos_transform([1.0 - x for x in hh])
    half.append(kb[[j for j, tt in enumerate(tb) if abs(tt - 0.5) < 1e-9][0]])
m = sum(half) / len(half)
print("tremblé : K(0.5) par bande : min %.3f, max %.3f, moyenne %.4f, écart-type %.3f" % (
    min(half), max(half), m, math.sqrt(sum((x - m) ** 2 for x in half) / len(half))))
print("maturation : K(0.5) des dix premières bandes %.4f, des dix dernières %.4f" % (sum(half[:10]) / 10, sum(half[10:]) / 10))

for t in [0.25, 0.75, 1.0]:
    per = []
    for hh in per_band_hists:
        tb, kb = cos_transform([1.0 - x for x in hh])
        per.append(kb[[j for j, tt in enumerate(tb) if abs(tt - t) < 1e-9][0]])
    print("tremblé : K(%.2f) par bande : min %.3f, max %.3f, moyenne %.4f" % (t, min(per), max(per), sum(per) / len(per)))

print("durée : %.1f s" % (time.time() - T0))
