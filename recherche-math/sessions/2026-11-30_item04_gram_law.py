# -*- coding: utf-8 -*-
# Session du 30 novembre 2026 - passe 04, la loi de Gram. Mesure.
from zeta_core import zeta, theta, Zh as Z
import math, json, time

N = 500
PI = math.pi

t0 = time.time()
# --- points de Gram g_n : theta(g_n) = n*pi, theta croissante ---
grams = []
prev = 1.0
for n in range(0, N + 1):
    target = n * PI
    a = prev
    b = a + 0.5
    while theta(b) < target:
        a = b; b += 0.5
    lo, hi = a, b
    for _ in range(60):
        mid = (lo + hi) / 2
        if theta(mid) < target: lo = mid
        else: hi = mid
    g = (lo + hi) / 2
    grams.append(g); prev = g
t_grams = time.time() - t0

t1 = time.time()
# --- loi de Gram : signe de Z(g_n) attendu (-1)^n ---
violations = []; holds = 0; marginals = []
for n in range(1, N + 1):
    z = Z(grams[n])
    s = 1 if z > 0 else -1
    expected = -1 if n % 2 == 1 else 1
    if abs(z) < 0.01: marginals.append((n, z))
    if s == expected: holds += 1
    else: violations.append((n, s, expected, z))
t_signs = time.time() - t1

# --- dokimasia du comptage : zeros par intervalle [g_m, g_{m+1}] ---
def count_zeros(a, b, steps=120):
    zeros = []
    xs = [a + (b - a)*i/steps for i in range(steps + 1)]
    zs = [Z(x) for x in xs]
    for i in range(steps):
        if zs[i] == 0.0:
            zeros.append(xs[i]); continue
        if zs[i]*zs[i+1] < 0:
            lo, hi = xs[i], xs[i+1]; zlo = zs[i]
            for _ in range(50):
                mid = (lo + hi)/2; zm = Z(mid)
                if zm*zlo <= 0: hi = mid
                else: lo, zlo = mid, zm
            zeros.append((lo + hi)/2)
    return zeros

t2 = time.time()
census = {}
empty, single, double, other = [], 0, [], 0
zero_total = 0
first_zero_seen = None
for m in range(0, N - 1):
    zs = count_zeros(grams[m], grams[m+1])
    if m == 0:
        first_zero_seen = [round(z, 7) for z in zs]
    zero_total += len(zs)
    k = len(zs)
    if k == 0: empty.append(m + 1)
    elif k == 1: single += 1
    elif k == 2: double.append(m + 1)
    else: other += 1
    census[m + 1] = k
t_census = time.time() - t2

# premieres violations connues : verifier le voisinage (n, Z(g_n))
vdetail = [(n, round(z, 4)) for (n, s, e, z) in violations[:12]]

# von Mangoldt sans S(T)
T = grams[N]
vm = T/(2*PI)*math.log(T/(2*PI)) - T/(2*PI) + 7.5

out = {
  "instrument": "zeta Euler-Maclaurin + theta Stirling + rotation Z de Hardy, doubles, dokimasi : theta(g_0)=5.7e-12, Z(g_0)=2.33952 (public 2.3396), Z(gamma_1..3, gamma_100) < 3e-3",
  "N": N,
  "g_0": round(grams[0], 9),
  "g_1": round(grams[1], 9),
  "g_126": round(grams[126], 9),
  "g_500": round(grams[500], 6),
  "loi_tient": holds,
  "loi_rompue": len(violations),
  "premieres_violations_n_et_Z": vdetail,
  "signes_marginaux_absZ_lt_0.01": [(n, round(z, 5)) for (n, z) in marginals],
  "census": {"vides": empty[:20], "nb_vides": len(empty),
              "simples": single, "doubles": double[:20], "nb_doubles": len(double),
              "autres": other},
  "zeros_dans_g0_g1": first_zero_seen,
  "zeros_comptes_g0_g500": zero_total,
  "von_mangoldt_sans_S": round(vm, 3),
  "ecart": round(zero_total - vm, 3),
  "temps_s": {"grams": round(t_grams,1), "signes": round(t_signs,1), "census": round(t_census,1)},
}
print(json.dumps(out, ensure_ascii=False, indent=1))
with open("gram_law_result.json", "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
