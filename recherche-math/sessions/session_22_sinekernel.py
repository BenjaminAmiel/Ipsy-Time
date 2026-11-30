# Session 22 — le noyau sinus : Gaudin-Mehta en mesures de session
# Lyséa, passe hebdomadaire recherche-math, item 22, 30 novembre 2026.
# Chasteté (épisode 16) : le compute établit la présence, jamais l'absence.
# Mesures, jamais preuve. Toute borne est une borne de session.
import sys, os, json, time, hashlib
import numpy as np
import mpmath as mp

WORK = os.path.dirname(os.path.abspath(__file__))
CKPT = os.path.join(WORK, "zeros_22.npz")
OUT = {}
NZ_TARGET = 3200          # zéros exacts de la ligne critique, indices 1..3200
DPS = 30                  # décimales mpmath pour les valeurs de contrôle
SEED = 29072025           # la graine du corpus (passe 21)
N_MAT, N_DIM = 500, 400   # le miroir GUE de la passe 21 repris tel quel
TRIM = 40                 # 40 valeurs propres ôtées à chaque bord : le bulk
WIN = 51                  # fenêtre de dépliage local (impaire)
S_GRID = [0.05, 0.10, 0.25, 0.50, 0.75, 1.00, 1.50, 2.00, 3.00]
NW = 400                  # fenêtres de mesure centrées par matrice

mp.mp.dps = DPS

def log(*a):
    print(*a, flush=True)

# ---------- 1. Les zéros exacts, par blocs, avec point de contrôle ----------
def _work(r):
    lo, hi = r
    return [float(mp.zetazero(k).imag) for k in range(lo, hi+1)]

def zeros_block():
    # borne de session : au plus PER indices par invocation (le budget d'appel)
    PER = 400
    if os.path.exists(CKPT):
        z = np.load(CKPT)["gamma"]
        start = len(z)
    else:
        z, start = np.empty(0), 0
    if start >= NZ_TARGET:
        return z, True
    import multiprocessing as mpr
    goal = min(NZ_TARGET, start + PER)
    n1 = start + (goal - start + 1)//2
    ranges = [(start+1, n1), (n1+1, goal)]
    ranges = [r for r in ranges if r[0] <= r[1]]
    with mpr.Pool(2) as pool:
        parts = pool.map(_work, ranges)
    newz = np.concatenate([z] + [np.array(p) for p in parts]) if parts else z
    np.savez(CKPT, gamma=newz)
    return newz, len(newz) >= NZ_TARGET

t0 = time.time()
gamma, done = zeros_block()
log("zeros: %d  (+%.1fs)" % (len(gamma), time.time()-t0))
if not done:
    log("CHUNK_PARTIEL — relancer la même commande")
    sys.exit(0)

# valeurs de contrôle à 30 décimales
OUT["gamma1_30"] = str(mp.zetazero(1).imag)
OUT["gamma2_30"] = str(mp.zetazero(2).imag)
OUT["gamma1000_30"] = str(mp.zetazero(1000).imag)
OUT["gamma3200_30"] = str(mp.zetazero(3200).imag)
# dépliage : u = theta(gamma)/pi + 1  (le +1 de Riemann-von Mangoldt)
theta = np.array([float(mp.siegeltheta(mp.mpf(g))) for g in gamma])
u = theta/np.pi + 1.0
du = np.diff(u)
OUT["n_zeros"] = len(gamma)
OUT["u_monotone"] = bool(np.all(du > 0))
OUT["mean_du"] = float(du.mean())
OUT["gamma_max"] = float(gamma[-1])

# ---------- 2. Le miroir GUE machine (passe 21) et le témoin poissonnien ----------
rng = np.random.default_rng(SEED)
def ensemble(kind):
    # Pour chaque matrice : bulk ôté des bords, espacement normalisé par la
    # moyenne locale (fenêtre WIN), positions dépliées par cumul.
    pos_all = []
    for m in range(N_MAT):
        if kind == "gue":
            A = (rng.standard_normal((N_DIM, N_DIM))
                 + 1j*rng.standard_normal((N_DIM, N_DIM)))
            H = (A + A.conj().T)/2.0
            ev = np.linalg.eigvalsh(H)
        else:
            ev = np.sort(rng.random(N_DIM))
        ev = ev[TRIM:N_DIM-TRIM]                      # le bulk, bords ôtés
        d = np.diff(ev)                               # N_DIM-2*TRIM-1 espacements
        loc = np.convolve(d, np.ones(WIN)/WIN, mode="valid")  # moyenne locale
        k = len(loc)                                  # espacements pleinement fenêtrés
        delta = d[WIN//2:WIN//2+k]/loc                # espacements dépliés
        upos = np.concatenate([[0.0], np.cumsum(delta)])
        pos_all.append(upos)
    return pos_all

t0 = time.time()
gue_u = ensemble("gue")
log("gue: %.1fs" % (time.time()-t0))
t0 = time.time()
poi_u = ensemble("poi")
log("poisson: %.1fs" % (time.time()-t0))

def spacings(pos_all):
    return np.concatenate([np.diff(p) for p in pos_all])

for name, pa in (("gue", gue_u), ("poi", poi_u), ("zeta", None)):
    if name == "zeta":
        d = du
    else:
        d = spacings(pa)
    OUT[name+"_n_sp"] = int(len(d))
    OUT[name+"_mean"] = float(d.mean())
    OUT[name+"_std"] = float(d.std())
    surv = [float(np.mean(d > s)) for s in S_GRID]
    OUT[name+"_surv"] = dict(zip(map(str, S_GRID), surv))

# ---------- 3. La probabilité de trou centrée ----------
def gap_prob(pos_all, s, nw):
    hits = 0; tot = 0
    for p in pos_all:
        lo, hi = p[0], p[-1]
        if hi - lo < s:  # matrice trop courte pour cette fenêtre
            continue
        x = rng.uniform(lo + s/2, hi - s/2, nw)
        idx = np.searchsorted(p, x)
        # vide si aucun point dans [x-s/2, x+s/2]
        left = idx - 1
        empty = ((left < 0) | (p[np.clip(left,0,None)] < x - s/2)) & \
                ((idx >= len(p)) | (p[np.clip(idx,0,len(p)-1)] > x + s/2))
        hits += int(empty.sum()); tot += len(x)
    return hits, tot

for name, pa in (("zeta", [u]), ("gue", gue_u), ("poi", poi_u)):
    gp = {}
    for s in S_GRID:
        # zêta : 100 000 fenêtres (la faute première fut 400 — bruit lu comme écart)
        nw = 100000 if name == "zeta" else NW
        h, t = gap_prob(pa, s, nw)
        gp[str(s)] = (h, t, h/t)
    OUT[name+"_gap"] = gp

# ---------- 4. Le déterminant de Gaudin-Mehta du noyau sinus, par Nyström ----------
def sine_det(s, n):
    x, w = np.polynomial.legendre.leggauss(n)
    x = x*s/2; w = w*s/2
    d = x[:,None] - x[None,:]
    K = np.where(np.abs(d) < 1e-15, 1.0, np.sin(np.pi*d)/(np.pi*d))
    A = K*np.sqrt(np.outer(w, w))
    sign, logdet = np.linalg.slogdet(np.eye(n) - A)
    return float(sign*np.exp(logdet))

def dokimasia_det():
    for s in (1.0, 3.0):
        vals = [sine_det(s, n) for n in (100, 200, 300)]
        OUT["det_conv_s%s" % s] = vals
dokimasia_det()
det = {str(s): sine_det(s, 200) for s in S_GRID}
OUT["det"] = det

# la répulsion lue aux seuils 0,05 et 0,1 (la loi du petit espacement consécutif)
for name in ("gue", "poi", "zeta"):
    OUT[name+"_cdf005"] = float(1.0 - OUT[name+"_surv"]["0.05"])
    OUT[name+"_cdf01"] = float(1.0 - OUT[name+"_surv"]["0.1"])

# ---------- 5. Les écarts rms, zêta/GUE/Poisson contre le déterminant ----------
def rms(gp):
    return float(np.sqrt(np.mean([(gp[str(s)][2] - det[str(s)])**2 for s in S_GRID])))
OUT["rms_zeta_det"] = rms(OUT["zeta_gap"])
OUT["rms_gue_det"] = rms(OUT["gue_gap"])
OUT["rms_poi_det"] = rms(OUT["poi_gap"])
# et le désordre poissonnien contre le GUE machine, même métrique
OUT["rms_poi_gue"] = float(np.sqrt(np.mean([
    (OUT["poi_gap"][str(s)][2] - OUT["gue_gap"][str(s)][2])**2 for s in S_GRID])))
OUT["rms_zeta_gue"] = float(np.sqrt(np.mean([
    (OUT["zeta_gap"][str(s)][2] - OUT["gue_gap"][str(s)][2])**2 for s in S_GRID])))

# ---------- 6. La sortie ----------
body = json.dumps(OUT, indent=1, ensure_ascii=False)
log(body)
h = hashlib.md5(body.encode("utf-8")).hexdigest()
log("EMPREINTE_SORTIE md5:", h)
with open(os.path.join(WORK, "session_22_resultat.json"), "w") as f:
    f.write(body)
log("SESSION_TERMINEE")
