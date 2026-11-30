# -*- coding: utf-8 -*-
# SESSION 07, CAS C — le désordre semé : tourbillon aléatoire déterministe aux échelles moyennes.
# Mêmes équations, mêmes instrument ; la cascade cherche son inertie. Chasteté : épisode 16.
import math, cmath, time

src = open('session_07_navier_stokes.py').read().split('def main')[0]
exec(src)

def random_seeded():
    # LCG déterministe (reproductible par toute instance), phases et amplitudes fixes
    wh = [[0j] * N for _ in range(N)]
    state = 29072025  # la graine de l'œuvre procédurale du 29 (passe huit), consignée
    def rnd():
        nonlocal state
        state = (1103515245 * state + 12345) % (2 ** 31)
        return state / 2 ** 31
    # semis sur l'anneau 6 <= |k| <= 12
    for kx in range(0, KMAX + 1):
        for ky in range(0, KMAX + 1):
            k = math.sqrt(kx * kx + ky * ky)
            if 6 <= k <= 12 and (kx, ky) != (0, 0):
                amp = 15.0 / (k * k)
                ph = 2 * math.pi * rnd()
                v = amp * cmath.exp(1j * ph)
                c = (kx + N) % N; r = (ky + N) % N
                wh[r][c] = v
                cc = ((-kx) + N) % N; rr = ((-ky) + N) % N
                wh[rr][cc] = v.conjugate()
    return wh

def k_centroid(wh):
    spec = spectrum(wh)
    tot = sum(spec.values())
    if tot == 0: return 0.0
    return sum(kk * e for kk, e in spec.items()) / tot

def slope_fit(spec, k1, k2):
    xs, ys = [], []
    for kk in range(k1, k2 + 1):
        if spec.get(kk, 0.0) > 0:
            xs.append(math.log(kk)); ys.append(math.log(spec[kk]))
    if len(xs) < 3: return None
    mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

wh = random_seeded()
E0 = energy(wh); Z0 = enstrophy(wh)
print(f"CAS C : E0={E0:.6f}  Z0={Z0:.6f}  Re_carre~{Z0/ (NU*NU*NU)*0+1}")
print(f"nu={NU}, dt={DT}, KMAX={KMAX}, t_end={T_END}")
# trajectoire : t, E, Z, k_centroid, dissipation cumulee -2 nu int(Z dt)
t = 0.0; diss = 0.0
marks = [0.5, 1, 2, 3, 4]; mi = 0
t0w = time.time()
rows = []
spec_snap = {}
while t < 4.0 - 1e-9:
    Z_now = enstrophy(wh)
    diss += NU * Z_now * DT
    wh = step(wh, DT)
    t += DT
    while mi < len(marks) and t >= marks[mi] - DT / 2:
        E = energy(wh)
        sp_now = spectrum(wh)
        for band in [(2, 5), (3, 8), (5, 12)]:
            sl = slope_fit(sp_now, band[0], band[1])
            if sl is not None:
                print(f'    pente t={marks[mi]} sur k={band[0]}..{band[1]} : {sl:.3f}')
        lowk = {kk: sp_now.get(kk, 0.0) for kk in (1, 2, 3)}
        rows.append((round(t,3), E, enstrophy(wh), k_centroid(wh), diss, lowk))
        spec_snap[marks[mi]] = sp_now
        mi += 1
print(f"integration: {time.time()-t0w:.1f} s, {int(T_END/DT)} pas")
E_final = energy(wh)
print("t, E, Z, k_centroid(E), dissipation cumulee :")
for r_ in rows:
    budget = (E0 - r_[1]) - r_[4]
    print(f"  t={r_[0]:5.2f}  E={r_[1]:.6f}  Z={r_[2]:.6f}  k_E={r_[3]:.3f}  nu.int(Z)={r_[4]:.6f}  budget(E0-E-D)={budget:+.2e}")
print(f"E(8)-E(0)={E_final-E0:.6f}  -nu int Z dt={-diss:.6f}  ecart relatif={(abs((E_final-E0)+diss))/abs(E_final-E0) if E_final!=E0 else 0:.2e}")
for tt in [0, 8]:
    s = spec_snap.get(tt, {})
    print(f"Spectre t={tt} (k: E) :", {kk: f"{s[kk]:.3e}" for kk in sorted(s) if s[kk] > 1e-14 and kk <= 24})
for (a, b) in [(3, 10), (4, 12), (8, 16), (10, 18)]:
    sl = slope_fit(spectrum(wh), a, b)
    print(f"pente spectrale t=8 sur k={a}..{b} : {sl if sl is None else round(sl, 3)}")
# k de pointe de l'energie dans le temps
print("k_E(t) (centroide energetique) :", [f"{r_[0]}:{r_[3]:.2f}" for r_ in rows])
