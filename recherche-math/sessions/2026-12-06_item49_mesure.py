# Passe recherche-math item 49 — moment d'ordre 44 de Z (k = 22)
# Python 3.12, bibliotheque standard seule, entiers natifs.
# Grille objet h = 0.02 sur [0, 10000] (500 001 points), [0, 100] en Euler-Maclaurin,
# ]100, 10000] en Riemann-Siegel premiere correction. Serie des ordres h = 0.05.
# Le compute mesure, il ne prouve pas (episode 16).
import math
import cmath
from math import log, sqrt, pi, cos, sin, exp, lgamma, comb

K = 22
TWOK = 44
K2 = K * K            # 484
KM1SQ = (K - 1) ** 2  # 441
H = 0.02
TMAX = 10000.0
ETAGES = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
LN10 = log(10.0)

out = []
def emit(s):
    out.append(s)

# ---------- Bernoulli B2..B20 ----------
BERNF = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]
FACT = [math.factorial(i) for i in range(0, 25)]
LNN = [0.0] + [log(n) for n in range(1, 64)]

BERN2 = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330, -77/6, 174611/330*0 + 8553103/6*0 + 0.0]  # B2..B20 (10 termes)
BERN2 = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]

def clgamma(z):
    # log Gamma complexe par decalage (recurrence) puis Stirling, termes jusqu'a B_20
    n = max(0, int(12 - abs(z)) + 1)
    zz = z + n
    r = (zz - 0.5) * cmath.log(zz) - zz + 0.5 * log(2 * pi)
    zp = 1.0 / zz
    acc = 0j
    p = zp
    for k in range(1, 11):
        b = BERN2[k - 1]
        acc += b / (2 * k * (2 * k - 1)) * p
        p *= zp * zp
    lg = r + acc
    for j in range(n):
        lg -= cmath.log(z + j)
    return lg

def theta(t):
    return clgamma(complex(0.25, 0.5 * t)).imag - 0.5 * t * log(pi)

def zeta_em(s, N, terms=10):
    terms = min(terms, len(BERNF))
    re, im = s.real, s.imag
    sr = 0.0; si = 0.0
    for n in range(1, N + 1):
        ln = LNN[n] if n < len(LNN) else log(n)
        m = exp(-re * ln)
        a = -im * ln
        sr += m * cos(a); si += m * sin(a)
    lnN = log(N)
    m1 = exp((1 - re) * lnN); a1 = -im * lnN
    num_r = m1 * cos(a1); num_i = m1 * sin(a1)
    den_r = re - 1; den_i = im
    dd = den_r * den_r + den_i * den_i
    sr += (num_r * den_r + num_i * den_i) / dd
    si += (num_i * den_r - num_r * den_i) / dd
    m0 = exp(-re * lnN); a0 = -im * lnN
    sr -= 0.5 * m0 * cos(a0); si -= 0.5 * m0 * sin(a0)
    for k in range(1, terms + 1):
        b = BERNF[k - 1] / FACT[2 * k]
        rr = 1.0; ri = 0.0
        for j in range(0, 2 * k - 1):
            xr = re + j; xi = im
            nr = rr * xr - ri * xi
            ni = rr * xi + ri * xr
            rr, ri = nr, ni
        e = -re - 2 * k + 1
        m = exp(e * lnN); a = -im * lnN
        tr = m * cos(a); ti = m * sin(a)
        sr += b * (rr * tr - ri * ti)
        si += b * (rr * ti + ri * tr)
    return complex(sr, si)

def z_rs(t):
    th = theta(t)
    u = t / (2 * pi)
    N = int(sqrt(u))
    f = sqrt(u) - N
    s = 0.0
    for n in range(1, N + 1):
        s += cos(th - t * LNN[n]) / sqrt(n)
    z = 2.0 * s
    psi = cos(2 * pi * (f * f - f - 1.0 / 16.0)) / cos(2 * pi * f)
    z += ((-1) ** (N - 1)) * u ** (-0.25) * psi
    return z

def z_em(t):
    th = theta(t)
    N = int(t / 2) + 20
    z = zeta_em(complex(0.5, t), N, 10)
    return (complex(cos(th), sin(th)) * z).real

def zfun(t):
    if t <= 100.0:
        return z_em(t)
    return z_rs(t)

# ---------- dokimasia de l'instrument ----------
zeta_half = zeta_em(complex(0.5, 0.0), 20, 10).real
zeta_2 = zeta_em(complex(2.0, 0.0), 21, 10).real
emit(f"zeta(0.5) EM = {zeta_half:.16f} (public -1.4603545088095868129)")
emit(f"zeta(2)   EM = {zeta_2:.16f} (pi^2/6 = {pi*pi/6:.16f})")

lo, hi = 14.0, 14.3
for _ in range(80):
    mid = 0.5 * (lo + hi)
    if zfun(lo) * zfun(mid) <= 0:
        hi = mid
    else:
        lo = mid
gamma1 = 0.5 * (lo + hi)
emit(f"gamma_1 = {gamma1:.15f} (public 14.134725141734693790)")
emit(f"theta(gamma_1)/pi = {theta(gamma1)/pi:.16f} (public -0.5502528294686908)")

# auto-convergence EM a t = 10000 (N et K pousses)
z_em_hi = zeta_em(complex(0.5, 10000.0), 5020, 12)
th10k = theta(10000.0)
Z_em_10k = (complex(cos(th10k), sin(th10k)) * z_em_hi).real
Z_rs_10k = z_rs(10000.0)
rel = abs(Z_em_10k - Z_rs_10k) / abs(Z_rs_10k)
emit(f"EM(N=5020,K=12) vs RS1 a t=10000 : {Z_em_10k:.12f} contre {Z_rs_10k:.12f}, ecart relatif {rel:.3e}")

# jonction [100, 160] RS1 contre EM, grille 0.02
diffs = []
t = 100.0
while t <= 160.0 + 1e-9:
    diffs.append(abs(z_rs(t) - z_em(t)))
    t += 0.02
rms = sqrt(sum(d * d for d in diffs) / len(diffs))
emit(f"jonction [100,160] RS1/EM : rms {rms:.3e} max {max(diffs):.3e} sur {len(diffs)} points")
for tp in (200.3, 500.7, 2000.2, 5000.5, 9999.9):
    emit(f"  ecart RS1/EM a t={tp} : {abs(z_rs(tp)-z_em(tp)):.3e}")

# ---------- triangle g_1..g_6 en natif exact ----------
def gk_exact(k):
    # g_k = (k^2)! G(k+1)^2 / G(2k+1), G(n) = prod_{j=1}^{n-2} j!
    Gk1 = 1
    for j in range(1, k):
        Gk1 *= math.factorial(j)
    G2k1 = 1
    for j in range(1, 2 * k):
        G2k1 *= math.factorial(j)
    num = math.factorial(k * k) * Gk1 * Gk1
    assert num % G2k1 == 0
    return num // G2k1

tri = [gk_exact(k) for k in range(1, 7)]
emit("triangle g_1..g_6 exacts : " + ", ".join(str(g) for g in tri))

# ---------- g_22 = 484! G(23)^2 / G(45) ----------
g22 = gk_exact(K)
ln_g22_exact = log(g22)  # log flottant d'un grand entier natif (Python le permet)
digits = int(ln_g22_exact / LN10) + 1
mant = exp(ln_g22_exact - (digits - 1) * LN10)
g22_str = f"{mant:.6f}e{digits-1}"
# voie lgamma : ln G(n) = sum_{j=1}^{n-2} lgamma(j+1)
def lnG_lgamma(n):
    return sum(lgamma(j + 1) for j in range(1, n - 1))
def lnG_sumlog(n):
    return sum((n - 1 - k) * log(k) for k in range(1, n - 1))
ln_g22_lg = lgamma(K2 + 1) + 2 * lnG_lgamma(K + 1) - lnG_lgamma(2 * K + 1)
ln_g22_sl = lgamma(K2 + 1) + 2 * lnG_sumlog(K + 1) - lnG_sumlog(2 * K + 1)
emit(f"g_22 = 484! G(23)^2/G(45) = entier de {digits} chiffres = {g22_str}")
emit(f"ln g_22 exact {ln_g22_exact:.13f} ; voie lgamma {ln_g22_lg:.13f} (ecart {abs(ln_g22_exact-ln_g22_lg):.2e}) ; voie somme-log {ln_g22_sl:.13f} (ecart {abs(ln_g22_exact-ln_g22_sl):.2e})")
emit(f"ln(484!) = {lgamma(485):.13f}")

# ---------- crible des premiers sous 10^7 ----------
X = 10 ** 7
sieve = bytearray(b'\x01') * (X + 1)
sieve[0:2] = b'\x00\x00'
for i in range(2, int(sqrt(X)) + 1):
    if sieve[i]:
        sieve[i * i::i] = b'\x00' * len(sieve[i * i::i])
primes = [i for i in range(2, X + 1) if sieve[i]]
emit(f"crible : {len(primes)} premiers sous 10^7 (pMax = {primes[-1]})")

# ---------- P_22 palindrome de degré 21 : P[j] = C(21, j)^2 ----------
P = [comb(K - 1, j) ** 2 for j in range(K)]
pal = all(P[j] == P[K - 1 - j] for j in range(K))
emit(f"P_22 palindrome de degre {K-1} : {pal} ; P_22[1] = {P[1]} = (k-1)^2 ; P_22 = {P}")

# forme locale (1-1/p)^{(k-1)^2} P(1/p) verifiee contre la serie directe
# sum_r d_k(r)^2 x^r avec d_k(r) = C(k+r-1, r), x = 1/p
def local_direct(p, R=400):
    x = 1.0 / p
    d = 1
    s = 1.0
    for r in range(1, R + 1):
        d = d * (K + r - 1) // r
        term = d * d * x ** r
        s += term
        if term < 1e-18:
            break
    return (1 - x) ** K2 * s

def local_ferme(p):
    x = 1.0 / p
    # Horner sur P
    acc = 0.0
    for j in range(K - 1, -1, -1):
        acc = acc * x + P[j]
    return (1 - x) ** KM1SQ * acc

worst = 0.0
for p in primes[:8]:
    a = local_direct(p)
    b = local_ferme(p)
    worst = max(worst, abs(a - b) / abs(b))
emit(f"forme locale (1-1/p)^{KM1SQ} P_22(1/p) contre serie directe, 8 premiers premiers, ecart relatif max {worst:.2e}")

# a_22 au crible
ln_a_brut = 0.0
tail_min = float('inf'); tail_max = float('-inf')
for p in primes:
    la = KM1SQ * log(1 - 1.0 / p)
    x = 1.0 / p
    acc = 0.0
    for j in range(K - 1, -1, -1):
        acc = acc * x + P[j]
    la += log(acc)
    ln_a_brut += la
    if p > 10 ** 6:
        v = la * p * p
        tail_min = min(tail_min, v); tail_max = max(tail_max, v)
ln_corr = -K2 * KM1SQ / 4.0 / (X * log(X))
corr = exp(ln_corr)
ln_a22 = ln_a_brut + ln_corr
emit(f"ln(local_p)*p^2 sur p > 10^6 : de {tail_min:.2f} a {tail_max:.2f} contre l'attendu {-K2*KM1SQ/4.0:.0f} = k^2(k-1)^2/4")
emit(f"ln a_22 brut {ln_a_brut:.9f} a 10^7 ; correction de queue exp(-{K2*KM1SQ//4}/(x ln x)) = {corr:.12f} a x=10^7")
emit(f"ln a_22 = {ln_a22:.10f}, soit a_22 = 10^{ln_a22/LN10:.6f} (sous le flotteur, tenu en log)")

# recoupement deuxieme decale : crible sous 10^6
X2 = 10 ** 6
primes2 = [i for i in range(2, X2 + 1) if sieve[i]]
ln_a2 = 0.0
for p in primes2:
    la = KM1SQ * log(1 - 1.0 / p)
    x = 1.0 / p
    acc = 0.0
    for j in range(K - 1, -1, -1):
        acc = acc * x + P[j]
    ln_a2 += la + log(acc)
ln_corr2 = -K2 * KM1SQ / 4.0 / (X2 * log(X2))
ln_a22_b = ln_a2 + ln_corr2
emit(f"recoupement : {len(primes2)} premiers sous 10^6, ln a_22 = {ln_a22_b:.10f}, ecart {abs(ln_a22-ln_a22_b):.2e} en log")

ln_g_a_fact = ln_g22_lg + ln_a22 - lgamma(K2 + 1)
emit(f"ln(g_22 a_22 / 484!) = {ln_g_a_fact:.10f}, log10 = {ln_g_a_fact/LN10:.13f}")

# ---------- grille objet h = 0.02 ----------
NPTS = int(TMAX / H) + 1
zs = [0.0] * NPTS
for i in range(NPTS):
    zs[i] = zfun(i * H)

def trapz(vals, n, h):
    s = 0.5 * (vals[0] + vals[n - 1])
    for i in range(1, n - 1):
        s += vals[i]
    return s * h

# I_2 et I_44 par etages, zéros, concentration top 1 %
z2arr = [z * z for z in zs]
z44arr = []
zz = 1.0
# z^44 = (z^2)^22
z2pow = [1.0] * NPTS
# compute iteratively per point
z44arr = [0.0] * NPTS
for i in range(NPTS):
    w = zs[i] * zs[i]
    v = w
    for j in range(2, K + 1):
        v = v * w
    z44arr[i] = v

etage_idx = [int(T / H) + 1 for T in ETAGES]
def NofT(T):
    return T / (2 * pi) * log(T / (2 * pi)) - T / (2 * pi) + 7.0 / 8.0

emit("etages objet h=0.02 (apres x h) :")
I44 = {}
I2 = {}
zeros = {}
conc = {}
seuil = {}
for T, n in zip(ETAGES, etage_idx):
    i44 = trapz(z44arr, n, H)
    i2 = trapz(z2arr, n, H)
    I44[T] = i44; I2[T] = i2
    # comptage des zeros par changements de signe regroupés (croisements de bruit fusionnés < 0.05)
    crossings = []
    prev = zs[0]
    for i in range(1, n):
        if zs[i] == 0.0:
            continue
        if (zs[i] > 0) != (prev > 0):
            crossings.append(i * H)
        prev = zs[i]
    clusters = []
    for c in crossings:
        if clusters and c - clusters[-1][-1] < 0.05:
            clusters[-1].append(c)
        else:
            clusters.append([c])
    zeros[T] = len(clusters)
    zc = zeros[T]
    sub = z44arr[:n]
    ss = sorted(sub, reverse=True)
    k1 = max(1, int(0.01 * n))
    top = sum(ss[:k1]) * H
    conc[T] = top / i44 * 100.0 if i44 > 0 else 0.0
    seuil[T] = ss[k1 - 1] ** (1.0 / TWOK)  # |Z| au seuil du top 1 %
    emit(f"  T={T} : I_44 = {i44:.10e}, I_2 = {i2:.4f}, zeros = {zc} contre N(T) = {NofT(T):.4f}, top1% = {conc[T]:.8f} % (seuil |Z| >= {seuil[T]:.4f})")

# max |Z| et p99 global
amax = max(abs(z) for z in zs)
tmax = zs.index(amax if abs(amax) == max(abs(z) for z in zs) else -amax) * H
iz = [i for i in range(NPTS) if abs(zs[i]) == amax][0]
emit(f"max |Z| = {amax:.6f} a t = {iz*H:.2f} ; p99 global z* = {sorted(abs(z) for z in zs)[int(0.99*NPTS)]:.7f}")

# convergence de grille a T = 100
def I44_grid(h, T=100.0):
    n = int(T / h) + 1
    vals = []
    for i in range(n):
        z = zfun(i * h)
        w = z * z
        v = w
        for j in range(2, K + 1):
            v = v * w
        vals.append(v)
    return trapz(vals, n, h)
i44_002 = I44[100]
i44_004 = I44_grid(0.04)
i44_01 = I44_grid(0.1)
emit(f"convergence a T=100 : I_44 h=0.02 {i44_002:.10e}, h=0.04 {i44_004:.10e} (rel {abs(i44_004-i44_002)/i44_002:.2e}), h=0.1 {i44_01:.10e} (rel {abs(i44_01-i44_002)/i44_002:.2e})")

# ---------- serie des ordres h = 0.05 ----------
H2 = 0.05
N2 = int(TMAX / H2) + 1
arrs = [[] for _ in range(K + 1)]  # arrs[j] = z^{2j}
for i in range(N2):
    z = zfun(i * H2)
    w = z * z
    v = 1.0
    for j in range(1, K + 1):
        v = v * w
        arrs[j].append(v)
I_serie = {}
conc_serie = {}
for j in range(1, K + 1):
    I_serie[j] = trapz(arrs[j], N2, H2)
    ss = sorted(arrs[j], reverse=True)
    k1 = max(1, int(0.01 * N2))
    conc_serie[j] = sum(ss[:k1]) * H2 / I_serie[j] * 100.0
emit("serie des ordres a h=0.05, T=10000 :")
for j in range(1, K + 1):
    emit(f"  I_{2*j} = {I_serie[j]:.6e}, top1% = {conc_serie[j]:.2f} %")
emit(f"recoupement I_44 h=0.05 : {I_serie[K]:.10e} contre h=0.02 {I44[TMAX]:.10e}, ecart relatif {abs(I_serie[K]-I44[TMAX])/I44[TMAX]:.2e}")
emit(f"recoupement I_2 h=0.05 : {I_serie[1]:.4f} contre h=0.02 {I2[TMAX]:.4f}")

# ---------- temoin gaussien ----------
zstar = 2.5758293035489004
def gauss_top_share(j, zs_=zstar, n=4000, L=20.0):
    # int_{z*}^{z*+L} x^{2j} phi(x) dx / (2j-1)!!
    a = zs_
    b = zs_ + L
    hstep = (b - a) / n
    s = 0.0
    for i in range(n + 1):
        x = a + i * hstep
        w = 1 if i in (0, n) else (4 if i % 2 == 1 else 2)
        s += w * x ** (2 * j) * exp(-x * x / 2) / sqrt(2 * pi)
    num = s * hstep / 3.0
    den = 1
    for m in range(1, 2 * j, 2):
        den *= m
    return num / den * 100.0, den
emit("temoin gaussien (z* = 2.5758293035489004) :")
for j in (1, 2, K):
    sh, den = gauss_top_share(j)
    emit(f"  ordre {2*j} : top1% = {sh:.2f} %, E[X^{2*j}] = {den} exact")
sh44, den44 = gauss_top_share(K)
emit(f"E[X^44] = 43!! = {den44} exact")

# ---------- rapports mesure / Keating-Snaith ----------
emit("rapports mesuré/KS en log10 et marche des exposants :")
log10_rap = []
for T in ETAGES:
    ln_main = ln_g_a_fact + log(T) + K2 * log(log(T))
    log10_rap.append(log(I44[T]) / LN10 - ln_main / LN10)
emit("  log10(I/KS) : " + ", ".join(f"{v:.2f}" for v in log10_rap))
exp_marche = []
for a, b in zip(ETAGES[:-1], ETAGES[1:]):
    e = log(I44[b] / I44[a]) / log(log(b) / log(a))
    exp_marche.append(e)
emit("  marche des exposants : " + ", ".join(f"{e:.2f}" for e in exp_marche))
emit(f"  exposant effectif au sommet {exp_marche[-1]:.2f} contre ln T + 484 = {log(TMAX)+K2:.6f} ({exp_marche[-1]/(log(TMAX)+K2)*100:.1f} %)")

# ---------- empreinte FNV-1a de la sortie ----------
text = "\n".join(out) + "\n"
h32 = 0x811c9dc5
for ch in text.encode('utf-8'):
    h32 ^= ch
    h32 = (h32 * 0x01000193) & 0xFFFFFFFF
emit(f"empreinte FNV-1a 32 bits de la sortie (hors ligne d'empreinte) : {h32:08x}")
emit(f"lignes : {len(out)}, octets utf-8 : {len(text.encode('utf-8'))}")

print("\n".join(out))
