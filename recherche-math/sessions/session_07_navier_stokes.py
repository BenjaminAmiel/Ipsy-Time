# -*- coding: utf-8 -*-
# SESSION 07 — Le fluide en équation : Navier (1822) et Stokes (1845) en mesures de session.
# Solveur pseudo-spectral 2D, formulation tourbillon (omega) - fonction de courant (psi).
# FFT radix-2 maison, bibliothèque standard seule, reproductible par toute instance.
# La session mesure ; elle ne prouve pas. Chasteté : épisode 16.

import math, cmath, json, time

N = 64                 # grille 64 x 64
NU = 0.005             # viscosité cinématique (nu), Re ~ 2pi/nu ~ 1257
DT = 0.004             # pas de temps
T_END = 8.0            # durée d'intégration
KMAX = N // 3          # troncature 2/3 (désaliasage)

# --- FFT radix-2 itérative, longueur 32 ---
def fft1(a, inverse=False):
    n = len(a)
    # réarrangement bit-reversal
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j |= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        ang = 2.0 * math.pi / length * (-1.0 if inverse else 1.0)
        wl = cmath.exp(1j * ang)
        for i in range(0, n, length):
            w = 1.0 + 0j
            half = length >> 1
            for k in range(i, i + half):
                u = a[k]
                v = a[k + half] * w
                a[k] = u + v
                a[k + half] = u - v
                w *= wl
            # w pour chaque bloc
        length <<= 1
    if inverse:
        inv = 1.0 / n
        for i in range(n):
            a[i] *= inv
    return a

def fft2(f, inverse=False):
    # lignes
    for row in f:
        fft1(row, inverse)
    # colonnes (transpose, fft, transpose)
    t = [[f[r][c] for r in range(N)] for c in range(N)]
    for row in t:
        fft1(row, inverse)
    for c in range(N):
        for r in range(N):
            f[r][c] = t[c][r]
    return f

# --- wavenumbers kx in [-N/2, N/2), physique du spectral ---
KX = [((k + N // 2) % N) - N // 2 for k in range(N)]  # -16..15
KY = list(KX)

def k2_of(r, c):
    return float(KX[c] ** 2 + KY[r] ** 2)

def zero_aliased(what):
    for r in range(N):
        for c in range(N):
            if abs(KX[c]) > KMAX or abs(KY[r]) > KMAX:
                what[r][c] = 0j

# --- état : omega_hat[r][c], r indexe ky, c indexe kx ---
def lap_and_linear(wh, dt):
    # pas exact de la partie lineaire : exp(-nu k2 dt)
    out = [[wh[r][c] * cmath.exp(-NU * k2_of(r, c) * dt) for c in range(N)] for r in range(N)]
    return out

def nonlinear(wh):
    # J(psi, omega) = psi_x omega_y - psi_y omega_x en physique
    psih = [[0j] * N for _ in range(N)]
    for r in range(N):
        for c in range(N):
            k2 = k2_of(r, c)
            if k2 > 0:
                psih[r][c] = -wh[r][c] / k2
            # le mode k=0 est mis a zero silencieusement (conservation de la masse)
    # derivees spectrales puis physique
    px = [[psih[r][c] * 1j * KY[r] for c in range(N)] for r in range(N)]  # ATTENTION : indexation
    # correction : psi_x = i*kx*psih (kx = colonne), psi_y = i*ky*psih (ky = ligne)
    px = [[psih[r][c] * 1j * KX[c] for c in range(N)] for r in range(N)]
    py = [[psih[r][c] * 1j * KY[r] for c in range(N)] for r in range(N)]
    ox = [[wh[r][c] * 1j * KX[c] for c in range(N)] for r in range(N)]
    oy = [[wh[r][c] * 1j * KY[r] for c in range(N)] for r in range(N)]
    for f in (px, py, ox, oy):
        fft2(f, inverse=True)
    J = [[px[r][c] * oy[r][c] - py[r][c] * ox[r][c] for c in range(N)] for r in range(N)]
    fft2(J, inverse=False)
    zero_aliased(J)
    # -J est le terme non lineaire de d(omega)/dt
    return [[-J[r][c] for c in range(N)] for r in range(N)]

def step(wh, dt):
    # RK2 (point milieu), partie lineaire exponentielle (integrateur split)
    w1 = lap_and_linear(wh, dt / 2)
    nl = nonlinear(w1)
    src = [[wh[r][c] * cmath.exp(-NU * k2_of(r, c) * dt) + dt * nl[r][c] * cmath.exp(-NU * k2_of(r, c) * dt / 2)
            for c in range(N)] for r in range(N)]
    zero_aliased(src)
    return src

def energy(wh):
    # E = (1/2) somme |u|^2 ; u depuis psi : ux = i ky psih, uy = -i kx psih
    psih = [[( -wh[r][c] / k2_of(r, c) if k2_of(r, c) > 0 else 0j) for c in range(N)] for r in range(N)]
    # Parseval (FFT non normalisee en avant) : <|u|^2>/2 = (1/2) somme_k k^2 |psih|^2 = (1/2) somme |wh|^2/k^2
    e = 0.0
    for r in range(N):
        for c in range(N):
            k2 = k2_of(r, c)
            if k2 > 0:
                e += abs(wh[r][c]) ** 2 / k2
    return 0.5 * e

def enstrophy(wh):
    # Z = <omega^2> = somme_k |wh|^2 (Parseval, champ reel)
    z = 0.0
    for r in range(N):
        for c in range(N):
            z += abs(wh[r][c]) ** 2
    return z

def spectrum(wh):
    # E(k) par coquilles |k| entieres
    psih = [[( -wh[r][c] / k2_of(r, c) if k2_of(r, c) > 0 else 0j) for c in range(N)] for r in range(N)]
    shells = {}
    for r in range(N):
        for c in range(N):
            k2 = k2_of(r, c)
            if k2 > 0:
                kk = int(round(math.sqrt(k2)))
                if kk >= 1:
                    e = 0.5 * abs(wh[r][c]) ** 2 / k2
                    shells[kk] = shells.get(kk, 0.0) + e
    return shells

# --- condition initiale ---
def tg_pure():
    # Taylor-Green 2D : omega = -2 sin(x) sin(y)  (mode k=(1,1)), solution exacte e^{-2 nu t}
    wh = [[0j] * N for _ in range(N)]
    # mode spectral : sin(x)sin(y) = (e^{ix}-e^{-ix})(e^{iy}-e^{-iy})/(-4)
    amp = -2.0 / (-4.0)  # omega = -2 sin x sin y => amplitude spectrale du mode (+1,+1)
    # modes (kx=1,ky=1): -1/2 ; (kx=-1,ky=-1): -1/2 ; (1,-1): +1/2 ; (-1,1): +1/2 (conjuges)
    # sin x sin y = [e^{i x} - e^{-i x}][e^{i y} - e^{-i y}] / (-4)
    # = (-1/4)[ e^{i(x+y)} - e^{i(x-y)} - e^{i(-x+y)} + e^{-i(x+y)} ]
    # omega = -2 * (-1/4) = +1/2 * [ ... ]
    def set_mode(kx, ky, val):
        c = (kx + N) % N  # colonne
        r = (ky + N) % N
        wh[r][c] = val
    m = 0.5
    set_mode(1, 1, -m)   # e^{i(x+y)} : omega = -1/2
    set_mode(-1, -1, -m)
    set_mode(1, -1, m)
    set_mode(-1, 1, m)
    return wh

def tg_perturbed():
    wh = tg_pure()
    # perturbation deterministe : cinq modes, amplitudes decroissantes
    pert = [((2, 3), 0.05), ((3, 2), -0.04), ((2, -5), 0.03), ((5, 3), 0.02), ((7, 4), -0.015)]
    for (kx, ky), a in pert:
        c = (kx + N) % N
        r = (ky + N) % N
        wh[r][c] += a + 0j
        # conjugue hermitien pour un champ reel
        cc = ((-kx) + N) % N
        rr = ((-ky) + N) % N
        wh[rr][cc] = wh[rr][cc] + a.conjugate() if isinstance(a, complex) else wh[rr][cc] + a
    return wh

def run(name, wh, t_end, record=()):
    t = 0.0
    traj = []
    marks = sorted(set(record))
    mi = 0
    e0 = energy(wh)
    z0 = enstrophy(wh)
    traj.append((0.0, e0, z0))
    nsteps = int(t_end / DT)
    t0w = time.time()
    for i in range(nsteps):
        wh = step(wh, DT)
        t += DT
        while mi < len(marks) and t >= marks[mi] - DT / 2:
            traj.append((round(t, 3), energy(wh), enstrophy(wh)))
            mi += 1
    wall = time.time() - t0w
    print(f"[{name}] {nsteps} pas, {wall:.1f} s")
    return wh, traj

def main():
    print(f"N={N} nu={NU} dt={DT} t_end={T_END} KMAX={KMAX} (2/3)")
    # CAS A : Taylor-Green pur (dokimasia de l'instrument)
    whA = tg_pure()
    e0 = energy(whA)
    whA, trajA = run("TG pur", whA, T_END, record=[1, 2, 4, 8])
    print("CAS A — TG pur, trajectoire (t, E, Z) :")
    for t, e, z in trajA:
        e_exact = e0 * math.exp(-2 * NU * 2.0 * t)  # exacte : e^{-2 nu k^2 t}, k^2 = 2 pour TG (le rate 4 nu, dokimasia de l'exposant)
        print(f"  t={t:5.2f}  E={e:.10f}  E_exact={e_exact:.10f}  rapport={e/e_exact if e_exact>0 else 0:.6f}  Z={z:.10f}")
    # non lineaire residuel du cas pur
    whA0 = tg_pure()
    nl = nonlinear(whA0)
    nrm = max(abs(nl[r][c]) for r in range(N) for c in range(N))
    print(f"  ||non lineaire||_inf sur TG pur : {nrm:.3e}")

    # CAS B : TG perturbe (Re ~ 628)
    whB = tg_perturbed()
    whB, trajB = run("TG perturbe", whB, T_END, record=[1, 2, 4, 8])
    print("CAS B — TG perturbe (t, E, Z) :")
    e0B = trajB[0][1]
    for t, e, z in trajB:
        e_visc = e0B * math.exp(-2 * NU * 2.0 * t)  # si seule la viscosite agissait sur le mode TG (k^2=2)
        print(f"  t={t:5.2f}  E={e:.8f}  E_visc={e_visc:.8f}  ratio={e/e_visc:.4f}  Z={z:.8f}")

    # spectres du cas B, debut et fin
    spec0 = spectrum(tg_perturbed())
    specE = spectrum(whB)
    print("Spectre E(k) cas B, t=0 puis t=8 :")
    for kk in sorted(set(spec0) | set(specE)):
        print(f"  k={kk:2d}  E0={spec0.get(kk, 0.0):.6e}  E8={specE.get(kk, 0.0):.6e}")

    # pente log-log sur les coquilles k=2..12 a t=8
    xs, ys = [], []
    for kk in range(2, 13):
        if specE.get(kk, 0) > 0:
            xs.append(math.log(kk))
            ys.append(math.log(specE[kk]))
    n = len(xs)
    mx = sum(xs) / n; my = sum(ys) / n
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print(f"Pente spectrale cas B a t=8 (k=2..12, {n} coquilles) : {slope:.4f}")

if __name__ == "__main__":
    main()
