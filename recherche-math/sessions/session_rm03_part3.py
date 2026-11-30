# Session rm03 — partie 3 : fonctions de structure sur ensemble commun (segments >= 120 min)
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
SRC = "/home/user/rm03/omni_min2026.asc"
df = pd.read_csv(SRC, sep=r"\s+", header=None, usecols=[7,21,22,23,24],
                 names=["nsw","V","Vx","Vy","Vz"], engine="c")
for c, f in [("V",99999.0),("Vx",99999.0),("Vy",99999.0),("Vz",99999.0)]:
    df.loc[df[c] >= f, c] = np.nan
V=df.V.to_numpy(); Vx=df.Vx.to_numpy(); Vy=df.Vy.to_numpy(); Vz=df.Vz.to_numpy()
good = ((~df.V.isna()) & (~df.Vx.isna()) & (df.nsw >= 1) & (df.V > 200)).to_numpy()
g = np.where(good)[0]
br = np.where(np.diff(g) > 1)[0]
idx = np.r_[0, br+1, len(g)]
runs = [g[idx[i]:idx[i+1]] for i in range(len(idx)-1) if idx[i+1]-idx[i] >= 120]
print("ensemble commun : segments >= 120 min :", len(runs), "longueurs:", sorted(len(r) for r in runs))

taus = [2,4,8,16,32]
segD2, segD3L, segE = [], [], []
for r in runs:
    v = V[r]; vm = np.vstack([Vx[r],Vy[r],Vz[r]]).T
    bh = vm.mean(axis=0); bh /= np.linalg.norm(bh)
    uL = vm @ bh; U = np.mean(v)
    D2, D3L, e = [], [], []
    for tm in taus:
        if 3*tm > len(r): D2.append(np.nan); D3L.append(np.nan); e.append(np.nan); continue
        dV = v[tm:]-v[:-tm]; dL = uL[tm:]-uL[:-tm]
        D2.append(np.mean(dV**2)); D3L.append(np.mean(dL**3))
        e.append(-1.25*np.mean(dL**3)*1e6/(U*tm*60.0))
    segD2.append(D2); segD3L.append(D3L); segE.append(e)
segD2 = np.array(segD2); segD3L = np.array(segD3L); segE = np.array(segE)
D2m = np.nanmean(segD2,0); D3Lm = np.nanmean(segD3L,0)
print("tau(min)  D2_moy  D3LL_moy  eps45_moy(m2/s3)")
for j,tm in enumerate(taus):
    print("%6d %9.4f %10.4f %10.1f" % (tm, D2m[j], D3Lm[j], np.nanmean(segE[:,j])))
bnd = [1,2,3,4]
x = np.log([taus[j]*60.0 for j in bnd])
e2 = np.polyfit(x, np.log(D2m[bnd]), 1)[0]
e3 = np.polyfit(x, np.log(np.abs(D3Lm[bnd])), 1)[0]
print("exposant D2 (8-32 min): %.4f ; ecart vs 2/3: %+.4f" % (e2, e2-2/3))
print("exposant |D3LL| (8-32 min): %.4f (attendu 1)" % e3)
Us = [np.mean(V[r]) for r in runs]
eps45_tau = [-1.25*D3Lm[j]*1e6/(np.mean(Us)*taus[j]*60.0) for j in range(len(taus))]
print("epsilon 4/5 par tau:", np.round(eps45_tau,1))
print("epsilon 4/5 a 16 et 32 min: %.1f et %.1f m^2/s^3" % (eps45_tau[3], eps45_tau[4]))
print("U moyen ensemble: %.1f km/s" % np.mean(Us))
