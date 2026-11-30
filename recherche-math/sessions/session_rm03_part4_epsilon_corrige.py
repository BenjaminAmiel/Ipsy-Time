# Session rm03 — partie 4 : epsilon spectral corrigee (la faute de la partie 1, réparation)
# La faute : exposant du facteur 2pi/U inverse — (2pi/U)^{2/3} au lieu de (U/2pi)^{2/3},
# et conversion km->m (x1e6) manquante sur l'amplitude. La premiere valeur (350) etait
# coïncidence numérique ; la formule refaite ici rend 51,4 (median, 4 segments).
# Dokimasia de l'instrument avant l'objet (passe 30a) ; le raté avoué dans la pièce.
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from scipy.signal import welch
df = pd.read_csv("/home/user/rm03/omni_min2026.asc", sep=r"\s+", header=None, usecols=[7,21],
                 names=["nsw","V"], engine="c")
df.loc[df.V>=99999.0,"V"]=np.nan
good = ((~df.V.isna()) & (df.nsw>=1) & (df.V>200)).to_numpy()
g=np.where(good)[0]; br=np.where(np.diff(g)>1)[0]; idx=np.r_[0,br+1,len(g)]
runs=[g[idx[i]:idx[i+1]] for i in range(len(idx)-1) if idx[i+1]-idx[i]>=128]
V=df.V.to_numpy(); eps=[]
for r in runs:
    v=V[r]; U=np.mean(v)*1e3
    f,S=welch(v-np.mean(v),fs=1/60.0,nperseg=128)
    b=(f>=5e-4)&(f<=3e-3)
    if b.sum()<4: continue
    amp_km=np.exp(np.mean(np.log(S[b])+(5/3)*np.log(f[b])))   # (km/s)^2 Hz^{2/3}
    amp_si=1e6*amp_km
    A=(18/55)*1.6*(U/(2*np.pi))**(2/3)                        # formule corrigee
    eps.append((amp_si/A)**1.5)
eps=np.array(eps)
print("segments:",len(eps))
print("epsilon spectral corrigee: median %.1f  geomean %.1f m^2/s^3"%(np.median(eps),np.exp(np.mean(np.log(eps)))))
print("par segment:", np.round(eps,1))
