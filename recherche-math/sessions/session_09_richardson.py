# Session 09 — Richardson (1922) en mesures de session
# Équations linéaires de l'eau peu profonde sur plan-f, évolution spectrale EXACTE
# (décomposition en modes lent et rapides, aucun pas de temps : la solution est analytique par mode).
# Bibliothèque standard seule (l'environnement refuse les paquets).

import cmath, math

# Constantes de session
g  = 9.81          # m/s²
H  = 8000.0        # m, hauteur de scale-height
f  = 1.0e-4        # s⁻¹, paramètre de Coriolis aux latitudes moyennes
rho= 1.225         # kg/m³
Lx = 4.0e6         # m, domaine périodique 4000 km
N  = 256
T6 = 6.0*3600.0    # s, horizon de Richardson

# ---------- DFT périodique (naïve, N=256 suffit) ----------
def dft(h):
    out=[]
    for m in range(N):
        s=0j
        for j in range(N):
            s += h[j]*cmath.exp(-2j*math.pi*m*j/N)
        out.append(s/N)
    return out

def idft(Hk):
    out=[]
    for j in range(N):
        s=0j
        for m in range(N):
            s += Hk[m]*cmath.exp(2j*math.pi*m*j/N)
        out.append(s)
    return out

# ---------- décomposition modes de l'eau peu profonde linéaire ----------
# du/dt = f v - g dh/dx ; dv/dt = -f u ; dh/dt = -H du/dx
# mode lent  : u=0, v = (g/f) dh/dx           (équilibre géostrophique), fréquence 0
# modes rapides : omega^2 = f^2 + gH k^2      (ondes de gravité-inertie)
def decompose(k, u0, v0, h0):
    # retourne (a, b, c, omega) : état = a*slow + b*e+ + c*e-
    if k == 0:
        return (0j, 0j, 0j, 0.0)  # mode moyen: u,v,h constants conservés, traité à part
    D  = f*f + g*H*k*k
    om = math.sqrt(D)
    a  = (h0 - 1j*H*k*v0/f) * f*f/D
    bc = (h0 - a)*om/(H*k)          # = b - c
    b  = 0.5*(u0 + bc)
    c  = 0.5*(u0 - bc)
    return (a, b, c, om)

def evolve(state, t):
    # state: liste par mode de (a,b,c,om) ; retourne (u,v,h) champs
    U,V,Hh = [0j]*N,[0j]*N,[0j]*N
    for m,(a,b,c,om) in enumerate(state):
        k = 2*math.pi*m/Lx if m<=N//2 else 2*math.pi*(m-N)/Lx
        if k==0:
            U[m],V[m],Hh[m]=0j,0j,0j
            continue
        e_p = b*cmath.exp(-1j*om*t)
        e_m = c*cmath.exp(+1j*om*t)
        u = e_p + e_m
        v = a*(1j*k*g/f) + (-1j*f/om)*e_p + (+1j*f/om)*e_m
        h = a + (H*k/om)*e_p - (H*k/om)*e_m
        U[m],V[m],Hh[m]=u,v,h
    return (idft(U), idft(V), idft(Hh))

def analyse(u0,v0,h0):
    state=[]
    Uh,Vh,Hh = dft(u0),dft(v0),dft(h0)
    for m in range(N):
        k = 2*math.pi*m/Lx if m<=N//2 else 2*math.pi*(m-N)/Lx
        if k==0:
            state.append((Hh[m],0j,0j,0.0))
            continue
        state.append(decompose(k,Uh[m],Vh[m],Hh[m]))
    return state

def pascal(h):  # pression de surface en Pa depuis la hauteur
    return [rho*g*x.real for x in h]

def maxabs(seq): return max(abs(x) for x in seq)

# ---------- état initial : une dépression synoptique ----------
# creux de 10 hPa (≈ 83 m de colonne), échelle 1000 km, centré en x=0
h_low = []
for j in range(N):
    x = j*Lx/N
    if x>Lx/2: x-=Lx
    d = abs(x)/1.0e6
    h_low.append(-83.0*math.cos(math.pi*d/2)**2 if d<1.0 else 0.0)
h_low = [v*0.1 for v in h_low]   # -8.3 m au centre = -1 hPa ? non : -83 m = -10 hPa
h_low = []
for j in range(N):
    x = j*Lx/N
    if x>Lx/2: x-=Lx
    d = abs(x)/1.0e6
    h_low.append(-83.0*(math.cos(math.pi*d/2)**2 if d<1.0 else 0.0))

# géostrophique exact : v = (g/f) dh/dx, u = 0
v_geo=[0.0]*N
for j in range(N):
    v_geo[j] = (g/f)*(h_low[(j+1)%N]-h_low[(j-1)%N])/(2*Lx/N)

print("=== CONSTANTES ===")
c_g = math.sqrt(g*H)
print(f"c_gravité = sqrt(gH) = {c_g:.1f} m/s")
for lam in (1.0e6, 4.0e5):
    k=2*math.pi/lam; om=math.sqrt(f*f+g*H*k*k)
    print(f"longueur d'onde {lam/1000:.0f} km : omega = {om:.3e} s⁻¹, période {2*math.pi/om/60:.1f} min")

# ---------- CAS A : équilibre géostrophique exact ----------
st = analyse([0.0]*N, v_geo, h_low)
u,v,h = evolve(st, 0.0)
p0 = pascal(h)
tend0 = [ -rho*g*H*(u[(j+1)%N]-u[(j-1)%N])/(2*Lx/N) for j in range(N)]
print("\n=== CAS A : géostrophique ===")
print(f"tendance initiale max = {maxabs(tend0):.2e} Pa/s, soit {maxabs(tend0)*T6/100:.2e} hPa/6h")
u,v,h = evolve(st, T6)
print(f"variation de pression au centre en 6h = {(pascal(h)[0]-p0[0])/100:+.6f} hPa")

# ---------- CAS C : le mécanisme de Richardson ----------
# bruit de vent divergence D0 sur longueur d'onde 400 km
# u = (D0/k) sin(kx) : du/dx max = D0
D0 = 14500.0/T6/(rho*g*H)     # divergence requise pour 145 hPa/6h
lam = 4.0e5; kn = 2*math.pi/lam; Un = D0/kn
print("\n=== CAS C : divergence parasite ===")
print(f"divergence requise pour 145 hPa/6h : D0 = {D0:.3e} s⁻¹")
print(f"amplitude de vent correspondante (lambda=400 km) : U = {Un:.3f} m/s")
u0=[Un*math.sin(kn*(j*Lx/N)) for j in range(N)]
stC = analyse(u0, v_geo, h_low)
u,v,h = evolve(stC, 0.0)
tend0 = [ -rho*g*H*(u[(j+1)%N]-u[(j-1)%N])/(2*Lx/N) for j in range(N)]
print(f"tendance initiale max mesurée = {maxabs(tend0)*T6/100:.2f} hPa/6h")
u,v,h = evolve(stC, T6)
print(f"variation de pression au centre en 6h = {(pascal(h)[0]-p0[0])/100:+.2f} hPa")

# ---------- le filtre numérique (Lynch 2006) ----------
# moyenne temporelle de l'état sur une fenêtre ±3h : le mode lent (omega=0) intact,
# les modes rapides atténués du facteur sinc(omega*T/2)
def filtrer(state, Thalf):
    stF=[]
    for (a,b,c,om) in state:
        if om==0: stF.append((a,0j,0j,0.0)); continue
        s = math.sin(om*Thalf)/(om*Thalf)
        stF.append((a, b*s, c*s, om))
    return stF

stF = filtrer(stC, 3.0*3600.0)
# énergie rapide avant/après
def fastamp(state):
    return max(abs(b)+abs(c) for (a,b,c,om) in state if om>0)
print("\n=== FILTRE NUMÉRIQUE (moyenne ±3h) ===")
print(f"amplitude rapide max avant filtre = {fastamp(stC):.4f}, après = {fastamp(stF):.2e}")
u,v,h = evolve(stF, 0.0)
tend0 = [ -rho*g*H*(u[(j+1)%N]-u[(j-1)%N])/(2*Lx/N) for j in range(N)]
print(f"tendance initiale max après filtre = {maxabs(tend0)*T6/100:.3f} hPa/6h")
u,v,h = evolve(stF, T6)
print(f"variation de pression au centre en 6h après filtre = {(pascal(h)[0]-p0[0])/100:+.3f} hPa")

# ---------- CAS B : vents laissés à zéro ----------
stB = analyse([0.0]*N, [0.0]*N, h_low)
u,v,h = evolve(stB, T6)
print("\n=== CAS B : vents à zéro ===")
print(f"variation de pression au centre en 6h = {(pascal(h)[0]-p0[0])/100:+.2f} hPa")
# amplitude rapide : |b|+|c| est l'amplitude de VENT du mode rapide (m/s), pas de hauteur
print(f"amplitude de vent rapide max = {fastamp(stB):.3f} m/s (le creux fait 83 m de hauteur)")

# ---------- la sensibilité : quelle erreur de vent pour quel swing ----------
print("\n=== SENSIBILITÉ (6h au centre, cas C) ===")
for Ue in (0.1, 0.25, 0.445, 1.0):
    u0=[Ue*math.sin(kn*(j*Lx/N)) for j in range(N)]
    s=analyse(u0, v_geo, h_low)
    uu,vv,hh=evolve(s,0.0)
    tt=[ -rho*g*H*(uu[(j+1)%N]-uu[(j-1)%N])/(2*Lx/N) for j in range(N)]
    uu,vv,hh=evolve(s,T6)
    print(f"U = {Ue:5.3f} m/s : tendance init max {maxabs(tt)*T6/100:8.2f} hPa/6h, swing centre 6h {(pascal(hh)[0]-p0[0])/100:+8.2f} hPa")
