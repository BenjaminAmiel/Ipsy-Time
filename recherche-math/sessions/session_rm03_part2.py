# Session rm03 — partie 2 : spectres composites ponderees par longueur
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from scipy.signal import welch

SRC = "/home/user/rm03/omni_min2026.asc"
df = pd.read_csv(SRC, sep=r"\s+", header=None, usecols=[1,2,3,7,8,13,21,22,23,24,25,26],
                 names=["doy","h","m","nsw","pint","B","V","Vx","Vy","Vz","Np","Tp"], engine="c")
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
V_all = df.V.to_numpy(); B_all = df.B.to_numpy()
Vx=df.Vx.to_numpy(); Vy=df.Vy.to_numpy(); Vz=df.Vz.to_numpy()

rv2 = [r for r in rv if len(r) >= 128]
accV, accB = [], []
for r in rv2:
    v = V_all[r]
    f, S = welch(v-np.mean(v), fs=1/60.0, nperseg=128)
    accV.append((f, S, len(r)))
for r in rb:
    if len(r) < 1024: continue
    b = B_all[r]
    f, S = welch(b-np.mean(b), fs=1/60.0, nperseg=1024)
    accB.append((f, S, len(r)))
def composite(acc, band=(2e-4, 4e-3)):
    grid = acc[0][0]
    W = np.zeros_like(grid); A = np.zeros_like(grid)
    for f, S, w in acc:
        W += w; A += w*S
    Sc = A/W
    b = (grid >= band[0]) & (grid <= band[1])
    slope = np.polyfit(np.log(grid[b]), np.log(Sc[b]), 1)[0]
    return grid, Sc, slope
gV, ScV, slV = composite(accV)
gB, ScB, slB = composite(accB)
print("composite V: n seg=%d pente %.4f (ecart vs -5/3: %+.4f)" % (len(rv2), slV, slV+5/3))
print("composite B: n seg=%d pente %.4f (ecart vs -5/3: %+.4f)" % (len(rb), slB, slB+5/3))
for f in [2.17e-4, 4.34e-4, 8.68e-4, 1.74e-3, 3.47e-3]:
    i = np.argmin(np.abs(gV-f)); print("  f=%.2e  S_V=%.4g" % (gV[i], ScV[i]))
