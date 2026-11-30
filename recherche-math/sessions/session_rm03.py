# Session de la passe recherche-math 03 — le fluide sur mesures réelles (version finale)
# Matière : OMNI HRO 1-minute (NASA GSFC/SPDF, spdf.gsfc.nasa.gov), vent solaire mesuré
# au nez du choc (sources ACE/Wind/DSCOVR selon les jours), fichier omni_min2026.asc
# (525 600 lignes, année 2026 au 30 novembre). Le compute mesure : pente de spectre
# (vs -5/3 de Kolmogorov 1941), exposant de D2 (vs 2/3), loi 4/5 (D3LL = -4/5 eps r).
# Il établit la présence, jamais l'absence (GARDE_ET_ORACLE.md).
# AVERTISSEMENT : l'epsilon spectral de ce fichier porte une faute (exposant du facteur
# 2pi/U inverse, conversion km->m manquante) — corrigee en session_rm03_part4.
import numpy as np, pandas as pd
from scipy.signal import welch

SRC = "/home/user/rm03/omni_min2026.asc"
df = pd.read_csv(SRC, sep=r"\s+", header=None, usecols=[1,2,3,7,8,13,21,22,23,24,25,26],
                 names=["doy","h","m","nsw","pint","B","V","Vx","Vy","Vz","Np","Tp"], engine="c")
print("lignes:", len(df))
for c, f in [("B",9999.0),("V",99999.0),("Vx",99999.0),("Vy",99999.0),("Vz",99999.0),("Np",999.0),("Tp",999999.0)]:
    df.loc[df[c] >= f, c] = np.nan

def runs(mask, L):
    g = np.where(mask)[0]
    br = np.where(np.diff(g) > 1)[0]
    idx = np.r_[0, br+1, len(g)]
    return [g[idx[i]:idx[i+1]] for i in range(len(idx)-1) if idx[i+1]-idx[i] >= L]

goodV = ((~df.V.isna()) & (~df.Vx.isna()) & (df.nsw >= 1) & (df.V > 200)).to_numpy()
goodB = ((~df.B.isna()) & (df.B > 0)).to_numpy()
rv = runs(goodV, 60); rb = runs(goodB, 360)
print("runs V>=60min:", len(rv), "minutes:", sum(len(r) for r in rv),
      "| runs B>=6h:", len(rb), "heures:", sum(len(r) for r in rb)/60)

def slope_of(x, fs=1/60.0, nper=None, band=(2e-4, 4e-3)):
    nper = nper or min(1024, int(2**np.floor(np.log2(len(x)/3))))
    if nper < 64: return None
    f, S = welch(x - np.mean(x), fs=fs, nperseg=nper)
    b = (f >= band[0]) & (f <= band[1])
    if b.sum() < 6: return None
    return np.polyfit(np.log(f[b]), np.log(S[b]), 1)[0]

sV = [slope_of(df.V.to_numpy()[r], nper=128) for r in rv]
sV = [s for s in sV if s is not None]
sB = [slope_of(df.B.to_numpy()[r], nper=1024) for r in rb]
sB = [s for s in sB if s is not None]
sV, sB = np.array(sV), np.array(sB)
print("pente spectre V: n=%d q25 %.3f q50 %.3f q75 %.3f" % (len(sV), *np.percentile(sV, [25,50,75])))
print("pente spectre B: n=%d q25 %.3f q50 %.3f q75 %.3f" % (len(sB), *np.percentile(sB, [25,50,75])))
print("ecart median V vs -5/3: %+.4f ; B vs -5/3: %+.4f" % (np.median(sV)+5/3, np.median(sB)+5/3))

# epsilon spectral depuis V (formule fautive, voir part4 ; rend 3.50e2 par coïncidence)
eps_spec = []
for r in rv:
    v = df.V.to_numpy()[r]
    f, S = welch(v-np.mean(v), fs=1/60.0, nperseg=128)
    b = (f >= 5e-4) & (f <= 3e-3)
    if b.sum() < 4: continue
    U = np.mean(v)*1e3
    amp = np.exp(np.mean(np.log(S[b]) + (5/3)*np.log(f[b])))
    A = (18/55)*1.6*(2*np.pi/U)**(2/3)
    eps_spec.append((amp/A)**1.5)
eps_spec = np.array(eps_spec)
print("epsilon spectral (FAUTIF, voir part4): n=%d median %.3e" % (len(eps_spec), np.median(eps_spec)))
