# Session 23 — L'ÉQUATION FONCTIONNELLE ET LA FONCTION Z : LE MIROIR DE RIEMANN EN MESURES DE SESSION
# Item 23 de la queue recherche-math (prise commit 36f1cfe).
# Bibliothèque standard seule : l'environnement d'exécution refuse l'installation de paquets
# (mpmath de la passe 22 indisponible ici) — borne de session consignée, double précision,
# Euler-Maclaurin et Lanczos écrits en ce fichier même. Graine 29072025.
# Chasteté : le compute établit la présence, jamais l'absence (épisode 16).

import math, cmath, random, json, time

PI = math.pi
GRAINE = 29072025

# ---------- Bernoulli (fractions exactes, récurrence binomiale) ----------
def bernoulli(nmax):
    from fractions import Fraction
    from math import comb
    B = [Fraction(0)] * (nmax + 1)
    B[0] = Fraction(1)
    for m in range(1, nmax + 1):
        B[m] = -sum(Fraction(comb(m + 1, k)) * B[k] for k in range(m)) / (m + 1)
    return B

B = bernoulli(50)

# ---------- Euler-Maclaurin : zêta pour tout s (sauf pôle s=1) ----------
def em_zeta(s, N=None, K=20):
    """N adaptatif : la serie de corrections ne decroit que si t/N < 2pi,
    donc N > |t|/(2 pi) — lecon de la presente session (l'ecart 404/444)."""
    if N is None:
        N = max(60, 2 * int(abs(s.imag) / (2 * PI)) + 24)
    acc = 0j
    for n in range(1, N):
        acc += n ** (-s)
    acc += N ** (1 - s) / (s - 1)
    acc += 0.5 * N ** (-s)
    spow = s
    ns = N ** (-s - 1)
    for k in range(1, K + 1):
        acc += (float(B[2 * k]) / math.factorial(2 * k)) * spow * ns
        spow *= (s + 2 * k) * (s + 2 * k - 1)
        ns *= N ** (-2)
    return acc

# ---------- Lanczos : gamma complexe ----------
LANCZOS_G = 7
LANCZOS_C = [0.99999999999999709182, 676.52036812188509856,
             -1259.13921672240287047, 771.32342877765307884,
             -176.61502914976927620, 12.50734324009056272,
             -0.13857195005235364915, 9.92710556034301091e-6,
             2.0594515787124e-7]

def lanczos_A(z):
    # A(z) = c0 + somme c_i/(z+i)  (Wikipedia, g=7, n=9)
    acc = LANCZOS_C[0] + 0j
    for i in range(1, len(LANCZOS_C)):
        acc += LANCZOS_C[i] / (z + i)
    return acc

def cgamma(z):
    if z.real < 0.5:
        return PI / (cmath.sin(PI * z) * cgamma(1 - z))
    z = z - 1
    x = z + LANCZOS_G + 0.5
    return math.sqrt(2 * PI) * x ** (z + 0.5) * cmath.exp(-x) * lanczos_A(z)

def clgamma(z):
    z = z - 1
    x = z + LANCZOS_G + 0.5
    return (z + 0.5) * cmath.log(x) - x + 0.5 * math.log(2 * PI) + cmath.log(lanczos_A(z))

# ---------- le miroir de Riemann (1859) ----------
def chi(s):
    return PI ** (s - 0.5) * cgamma((1 - s) / 2) / cgamma(s / 2)

def xi(s):
    return 0.5 * s * (s - 1) * PI ** (-s / 2) * cgamma(s / 2) * em_zeta(s, 60, 20)

def theta_phase(t):
    """theta deplie : Im ln Gamma(1/4 + i t/2) MOINS (t/2) ln pi, la forme log directe
    (sans reflexion) donnant l'argument continu, aucun rameau."""
    z = 0.25 + 0.5j * t - 1
    x = z + LANCZOS_G + 0.5
    imlg = ((z + 0.5) * cmath.log(x) - x + 0.5 * math.log(2 * PI)
            + cmath.log(lanczos_A(z))).imag
    return imlg - 0.5 * t * math.log(PI)

def theta_asymp(t):
    """la serie asymptotique de Riemann-Siegel, dokimasia croisee (t >= 10)."""
    return (0.5 * t * math.log(t / (2 * PI)) - 0.5 * t - PI / 8
            + 1 / (48 * t) + 7 / (5760 * t ** 3) + 31 / (80640 * t ** 5)
            + 127 / (430080 * t ** 7))

def theta(t):
    return theta_phase(t)

def Z(t):
    return Z2(t)

def Zr(t):
    # la partie réelle de Z : la partie imaginaire résiduelle est elle-même une mesure (C)
    return Z(t).real

def Z2(t):
    return em_zeta(0.5 + 1j * t) * cmath.exp(1j * theta_phase(t))

# ---------- dokimasia de l'instrument ----------
dok = {}
dok["zeta(2)_ecart"] = abs(em_zeta(2.0) - PI ** 2 / 6)
dok["zeta(0)_ecart"] = abs(em_zeta(0.0, 10, 8) + 0.5)
for val, expect, name in [(-1.0, -1/12, "zeta(-1)"), (-3.0, 1/120, "zeta(-3)"),
                         (-5.0, -1/252, "zeta(-5)"), (-7.0, 1/240, "zeta(-7)")]:
    dok[name + "_ecart"] = abs(em_zeta(val, 5, 8) - expect)
dok["Gamma(1/2)_ecart"] = abs(cgamma(0.5) - math.sqrt(PI))
dok["Gamma(-1/2)_ecart"] = abs(cgamma(-0.5) + 2 * math.sqrt(PI))
dok["Gamma(5)_ecart"] = abs(cgamma(5.0) - 24.0)

# theta dokimasié au premier zéro public d'Odlyzko (gamma_1 = 14.134725142, 9 décimales)
G1_PUB = 14.134725142
dok["theta(gamma1)/pi"] = theta(G1_PUB) / PI  # attendu ~ -0.550253 (passes 14 a 22)
dok["theta_asymp(gamma1)/pi"] = theta_asymp(G1_PUB) / PI
dok["gram_g0_theta"] = theta_phase(17.84559954)  # premier point de Gram public, attendu ~ 0
dok["phase_vs_asymp_ecart_max"] = max(
    abs(theta_phase(t) - theta_asymp(t))
    for t in [14.13, 20, 50, 100, 200, 500, 738.58])

# ---------- A. le miroir hors ligne : zeta(s) = chi(s) zeta(1-s) ----------
rng = random.Random(GRAINE)
gaps = []
n_pts = 0
while n_pts < 400:
    a = rng.uniform(-3.0, 3.0)
    b = rng.uniform(1.0, 60.0)
    if abs(a - 1.0) < 0.05:
        continue
    s = a + 1j * b
    n_pts += 1
    lhs = em_zeta(s, 60, 20)
    rhs = chi(s) * em_zeta(1 - s, 60, 20)
    gaps.append(abs(lhs - rhs) / (1.0 + abs(lhs) + abs(rhs)))
gaps.sort()
mir = {"n": 400, "ecart_max": max(gaps), "ecart_median": gaps[200]}

# ---------- B. xi(s) = xi(1-s) ----------
rng2 = random.Random(GRAINE + 23)
xig = []
n_xi = 0
while n_xi < 200:
    a = rng2.uniform(-2.0, 3.0)
    b = rng2.uniform(1.0, 50.0)
    if abs(a - 1.0) < 0.05:
        continue
    s = a + 1j * b
    n_xi += 1
    x = xi(s); xb = xi(1 - s)
    xig.append(abs(x - xb) / (1.0 + abs(x) + abs(xb)))
xig.sort()
xis = {"n": 200, "ecart_max": max(xig), "ecart_median": xig[100]}

# ---------- C. sur la ligne : Z réelle, |chi| = 1 ----------
rng3 = random.Random(GRAINE + 1)
imZ, chi1 = [], []
for _ in range(400):
    t = rng3.uniform(5.0, 80.0)
    z = Z(t)
    imZ.append(abs(z.imag) / (1.0 + abs(z)))
    chi1.append(abs(abs(chi(0.5 + 1j * t)) - 1.0))
ligne = {"n": 400, "max_ImZ_relatif": max(imZ), "max_|chi|-1": max(chi1)}

# ---------- D. l'axe trivial : la présence du facteur qui s'annule ----------
triv = []
for n in range(1, 9):
    s = -2.0 * n
    val = em_zeta(s, 5, 8)
    triv.append({"n": n, "|zeta(-2n)|": abs(val), "|sin(pi s/2)|": abs(math.sin(PI * s / 2))})
impairs = []
for n in range(1, 9):
    s = -(2.0 * n - 1)
    expect = -float(B[2 * n]) / (2 * n)
    impairs.append({"s": s, "ecart": abs(em_zeta(s, 5, 8) - expect)})

# ---------- E. les zéros recomptés contre la table publique ----------
t0 = time.time()
step = 0.05
zeros = []
t = 1.0
prev = Zr(t)
tmax = 745.0
while t < tmax:
    t += step
    cur = Zr(t)
    if prev == 0.0:
        zeros.append(t - step)
    elif prev * cur < 0:
        a, b = t - step, t
        fa = prev
        for _ in range(60):
            m = 0.5 * (a + b)
            fm = Zr(m)
            if fa * fm <= 0:
                b = m
            else:
                a, fa = m, fm
        zeros.append(0.5 * (a + b))
    prev = cur
duree = time.time() - t0

# la table publique d'Odlyzko, fetchée ce jour, hachée par le médium au-delà de la
# ligne 718 — le filtre (neuf décimales, monotonie, arrêt à la première rompue)
with open("odlyzko_zeros1_fetch.txt") as f:
    raw = f.read().strip()
table = []
for tok in raw.split(","):
    v = tok.strip()
    if not (("." in v) and (len(v.split(".")[1]) in (7, 8, 9)) and (v.replace(".", "").isdigit())):
        break
    x = float(v)
    if table and x <= table[-1]:
        break
    table.append(x)

comp = [abs(zeros[i] - table[i]) for i in range(min(len(zeros), len(table)))]
zs = {"n_recalcules": len(zeros), "n_table_propre": len(table), "n_compares": len(comp),
      "ecart_max": max(comp), "ecart_moyen": sum(comp) / len(comp),
      "g1_recalcule": zeros[0] if zeros else None}

the = []
for n in [1, 100, 300, 444]:
    if n - 1 < len(zeros):
        g = zeros[n - 1]
        the.append({"n": n, "theta(g)/pi": theta(g) / PI, "ecart_a_n-1.5": theta(g) / PI - (n - 1.5)})

# ---------- F. la comptabilisation : N(T) = theta(T)/pi + 1 + S(T) ----------
nT = {}
i_mid = len(table) - 1
if i_mid + 1 < len(zeros):
    T = 0.5 * (zeros[i_mid] + zeros[i_mid + 1])
    compte = i_mid + 1
    S_T = compte - theta(T) / PI - 1.0
    nT = {"T": T, "zeros_sous_T_mesures": compte,
          "theta(T)/pi+1": theta(T) / PI + 1.0, "S(T)": S_T}

out = {"dokimasia": dok, "miroir_hors_ligne": mir, "xi_symetrie": xis,
       "ligne_critique": ligne, "axe_trivial": triv, "impairs_exacts": impairs,
       "zeros_vs_table": zs, "theta_comptabilise": the, "comptage_NT": nT,
       "duree_s": round(duree, 2)}
print(json.dumps(out, indent=1, ensure_ascii=False))
