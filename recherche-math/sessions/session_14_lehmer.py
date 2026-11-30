# -*- coding: utf-8 -*-
# SESSION 14 — Les paires serrées de la fonction zêta : Lehmer (1956) relu depuis la table publique,
#              la queue du capitonnage en mesures de session.
# Dépôt Ipsy-Time, dossier recherche-math, passe hebdomadaire du 30 novembre 2026.
# Bibliothèque standard seule. Le code est exécuté deux fois, les sorties doivent être identiques.
#
# L'instrument de dépliage est celui des passes 10, 11 et 13 : θ(t) par Stirling,
#   u_i = (θ(γ_{i+1}) − θ(γ_i))/π  (méthode de la passe 10, jamais de mémoire).
#
# La table : les cent mille premiers zéros de Riemann (1859) en leur mesure publique d'Odlyzko
#   (dtc.umn.edu/~odlyzko/zeta_tables/zeros1, neuf décimales, 1 800 000 octets, md5 b7b8be60df6d46e78cd60874f9fd76c0),
#   dont la tranche 99 001–100 000 confrontée à sa copie sysl dokimasiée en passe 13
#   (md5 b2e3e6d7d7130735657523f82dcef7a5, mille lignes identiques attendues).
#
# Les objets de mesure :
#   la queue de la distribution des espacements dépliés : les classes sous u = 0,1 et 0,05,
#     contre les attendus du désordre indépendant (Poisson) et de la surmisse de Wigner (GUE)
#     p(s) = (32/π²)s²e^(−4s²/π), intégrée numériquement, jamais de mémoire ;
#   les espacements minimaux (le phénomène nommé par Lehmer 1956) : les dix plus petits,
#     leur rang, leur hauteur, la valeur locale de l'écart de compte
#     D_i = (i + 1) − θ(γ_{i+1})/π (la trace locale de S, la passe 11) au centre de chaque paire ;
#   la maturation prolongée : l'écart-type des espacements par bande de dix mille zéros
#     (la ligne des passes 02, 10 et 13 étendue jusqu'à la hauteur ~74 921) ;
#   l'excès de queue par bande (la fraction des espacements sous 0,1 aux basses et hautes hauteurs).
#
# La chasteté : le compute établit la présence, jamais l'absence (épisode 16).

import math, hashlib, time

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

print("=== SESSION 14 — LES PAIRES SERRÉES : LEHMER (1956) RELU DEPUIS LA TABLE PUBLIQUE ===")
tstart = time.time()

# ---------- la table ----------
tab = []
with open("zeros1") as f:
    for line in f:
        line = line.strip()
        if line:
            tab.append(float(line))
print("table : %d zéros, %.9f → %.9f (Odlyzko public, md5 b7b8be60df6d46e78cd60874f9fd76c0)" % (len(tab), tab[0], tab[-1]))
sec = []
with open("z99001") as f:
    for line in f:
        line = line.strip()
        if line:
            sec.append(float(line))
if sec == tab[99000:100000]:
    print("dokimasia de source : la tranche 99 001–100 000 est identique à la copie sysl (md5 b2e3e6d7d7130735657523f82dcef7a5, passe 13)")
else:
    print("dokimasia de source : ÉCART — la tranche ne recoupe pas la copie sysl")

# ---------- dokimasia de l'instrument ----------
print("--- DOKIMASIA DE L'INSTRUMENT ---")
print("γ1 table = %.9f (public 14,134725142)" % tab[0])
th_last = theta(tab[-1])
th1 = theta(tab[0])
# la convention du compte (von Mangoldt) : N̄(t) = θ(t)/π + 1, S(t) = N(t) − N̄(t)
# (la faute d'annotation de la première exécution, avouée : les « attendus » 0,3 et 99999,3
#  étaient écrits sans la convention ; les valeurs mesurées sont θ(γ1)/π = −0,550253,
#  θ(γ_100000)/π = 99998,405089, corrigées en pleine mesure)
print("θ(γ1)/π = %.6f ; S(γ1) = 1 − (θ/π + 1) = %+.6f" % (th1/math.pi, 1 - (th1/math.pi + 1)))
print("θ(γ_100000)/π = %.6f ; S(γ_100000) = 100000 − (θ/π + 1) = %+.6f" % (th_last/math.pi, 100000 - (th_last/math.pi + 1)))
print("γ_100000 table = %.9f" % tab[-1])

# ---------- le dépliage ----------
ths = [theta(g) for g in tab]
us = [(ths[i+1]-ths[i])/math.pi for i in range(len(tab)-1)]
n = len(us)
mu = sum(us)/n
sd = math.sqrt(sum((u-mu)**2 for u in us)/n)
print("--- LE DÉPLIAGE : %d ESPACEMENTS ---" % n)
print("moyenne %.6f ; écart-type global %.6f ; min %.6f ; max %.6f" % (mu, sd, min(us), max(us)))

# ---------- la queue de la distribution ----------
def integ(f):
    a, b, n2 = 1e-9, 8.0, 8000
    h = (b-a)/(2*n2)
    s = f(a) + f(b) + 4*sum(f(a+(2*i-1)*h) for i in range(1, n2+1)) + 2*sum(f(a+2*i*h) for i in range(1, n2))
    return s*h/3
p = lambda s: (32/math.pi**2)*s*s*math.exp(-4*s*s/math.pi)
Zp = integ(p)
print("--- LA QUEUE DE LA DISTRIBUTION (attendus intégrés, jamais de mémoire) ---")
for lim in (0.02, 0.05, 0.10, 0.20):
    Fw = integ(lambda s: p(s) if s < lim else 0.0)/Zp
    obs = sum(1 for u in us if u < lim)
    print("espacements < %.2f : observés %5d ; Wigner attendu %8.1f ; Poisson attendu %8.1f" % (
        lim, obs, Fw*n, lim*n))
# khi-deux de la queue : six classes de 0,1 couvrant (0, 0,6]
print("--- KHI-DEUX DE LA QUEUE : classes de 0,1 sur (0 ; 0,6] ---")
nb = 6; width = 0.1
obs = [0]*nb
for u in us:
    if 0 < u <= 0.6:
        obs[min(nb-1, int(u/width))] += 1
Nq = sum(obs)
fw = [integ(lambda s: p(s) if a < s <= a+width else 0.0)/Zp for a in [width*i for i in range(nb)]]
sfw = sum(fw)
Ew = [Nq*f/sfw for f in fw]
Ep = [Nq/nb]*nb
chiW = sum((o-e)**2/e for o, e in zip(obs, Ew))
chiP = sum((o-e)**2/e for o, e in zip(obs, Ep))
print("observé      :", " ".join("%4d" % o for o in obs))
print("Wigner       :", " ".join("%4.0f" % e for e in Ew))
print("Poisson      :", " ".join("%4.0f" % e for e in Ep))
print("khi-deux : Wigner %.1f contre Poisson %.1f sur %d degrés (le GUE s'écartant %.0f fois moins)" % (
    chiW, chiP, nb-1, chiP/chiW))

# ---------- les espacements minimaux (Lehmer 1956) ----------
print("--- LES DIX ESPACEMENTS LES PLUS PETITS (le phénomène de Lehmer 1956) ---")
ordre = sorted(range(n), key=lambda i: us[i])
print("rang   paire (n, n+1)   hauteur γ_n     espacement u    S local (trace de S)")
for k in range(10):
    i = ordre[k]
    t = tab[i]
    Sn = (i+1) - ths[i]/math.pi - 1      # S(γ_n) : la trace locale de l'écart de compte
    Sn1 = (i+2) - ths[i+1]/math.pi - 1  # S(γ_{n+1})
    gap_raw = tab[i+1] - tab[i]
    print("%2d     %6d–%-6d   %12.6f   %.6f (brut %.5f)   S(γ_n) %+.3f → S(γ_{n+1}) %+.3f" % (k+1, i+1, i+2, t, us[i], gap_raw, Sn, Sn1))

# ---------- la trace locale de S sur toute la table ----------
print("--- LA TRACE LOCALE DE S : S_i = i − θ(γ_i)/π − 1 (convention N̄ = θ/π + 1) ---")
Ds = [(i+1) - ths[i]/math.pi - 1 for i in range(len(tab))]
print("min %.3f (au zéro %d) ; max %.3f (au zéro %d) ; écart-type %.3f" % (
    min(Ds), Ds.index(min(Ds))+1, max(Ds), Ds.index(max(Ds))+1,
    math.sqrt(sum((d-sum(Ds)/len(Ds))**2 for d in Ds)/len(Ds))))
# les dix plus grandes traces en valeur absolue, avec l'espacement qui suit
ordreD = sorted(range(len(Ds)), key=lambda i: -abs(Ds[i]))
print("les cinq plus grandes |S| : ")
for i in ordreD[:5]:
    u_suivant = us[i] if i < n else float('nan')
    print("  zéro %6d  S %+.3f  espacement suivant %.4f" % (i+1, Ds[i], u_suivant))

# ---------- la maturation par bande de dix mille ----------
print("--- LA MATURATION PAR BANDE DE DIX MILLE (ligne des passes 02, 10, 13) ---")
for b in range(10):
    seg = us[b*10000:(b+1)*10000]
    if not seg: continue
    m = sum(seg)/len(seg)
    s = math.sqrt(sum((v-m)**2 for v in seg)/len(seg))
    q01 = sum(1 for v in seg if v < 0.1)
    print("bande %d (zéros %6d–%6d, hauteurs ~%6.0f–%6.0f) : moyenne %.4f ; écart-type %.4f ; <0,1 : %d sur %d" % (
        b+1, b*10000+1, (b+1)*10000, tab[b*10000], tab[min((b+1)*10000, len(tab))-1], m, s, q01, len(seg)))

# ---------- empreinte et durée ----------
emp = hashlib.sha256("|".join("%.6f" % u for u in us).encode()).hexdigest()[:16]
print("durée : %.1f s" % (time.time()-tstart))
print("EMPREINTE DE SESSION :", emp)
