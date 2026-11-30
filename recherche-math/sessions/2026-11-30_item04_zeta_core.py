# -*- coding: utf-8 -*-
# Session du 30 novembre 2026 - passe 04, la loi de Gram. Instrument corrige.
# Implementation pure bibliotheque standard (mpmath indisponible) :
# zeta(s) par Euler-Maclaurin (complexes en tuples, N = 0.9|t|+10, 4 termes
# de Bernoulli — le premier instrument employait N = 0.35|t| et un pas N^{-1}
# par terme au lieu de N^{-2} : divergent au-dela de t = 100, corrige en
# pleine mesure, l'aveu consigne dans la piece), theta(t) par Stirling.
# Le compute mesure, il ne prouve pas.
import math

def cadd(p, q): return (p[0] + q[0], p[1] + q[1])
def cmul(p, q): return (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])
def cdiv(p, q):
    d = q[0]*q[0] + q[1]*q[1]
    return ((p[0]*q[0] + p[1]*q[1])/d, (p[1]*q[0] - p[0]*q[1])/d)
def cexp(p):
    e = math.exp(p[0]); return (e*math.cos(p[1]), e*math.sin(p[1]))
def cpow_neg(base, s):
    L = math.log(base)
    return cexp((-s[0]*L, -s[1]*L))

BERN = {2: 1/6, 4: -1/30, 6: 1/42, 8: -1/30, 10: 5/66, 12: -691/2730,
        14: 7/6, 16: -3617/510, 18: 43867/798, 20: -174611/330,
        22: 854513/138, 24: -236364091/2730, 26: 8553103/6,
        28: -23749461029/870, 30: 8615841276005/14322}

def zeta(s, K=4):
    a, b = s
    t = abs(b)
    N = max(40, int(0.9*t) + 10)
    acc = (0.0, 0.0)
    for n in range(1, N):
        acc = cadd(acc, cpow_neg(n, s))
    L = math.log(N)
    acc = cadd(acc, cdiv(cexp(((1 - a)*L, -b*L)), (a - 1.0, b)))
    p = cpow_neg(N, s)
    acc = cadd(acc, (0.5*p[0], 0.5*p[1]))
    sp = (1.0, 0.0); m = 0
    cur = cpow_neg(N, s)
    n2 = cpow_neg(N, (2.0, 0.0))
    for k in range(1, K + 1):
        while m < 2*k - 1:
            sp = cmul(sp, (a + m, b)); m += 1
        cur = cmul(cur, n2)
        coef = BERN[2*k] / math.factorial(2*k)
        acc = cadd(acc, (coef*(sp[0]*cur[0] - sp[1]*cur[1]),
                          coef*(sp[0]*cur[1] + sp[1]*cur[0])))
    return acc

def theta(t):
    x, y = 0.25, t/2
    zr, zi = x, y
    L = 0.5*math.log(zr*zr + zi*zi)
    A = math.atan2(zi, zr)
    ar, ai = zr - 0.5, zi
    sr = ar*L - ai*A + 0.5*math.log(2*math.pi) - zr
    si = ar*A + ai*L - zi
    z = (zr, zi)
    z2 = cmul(z, z)
    pow_term = cdiv((1.0, 0.0), z)
    acc = (0.0, 0.0)
    for k in range(1, 13):
        coef = BERN[2*k] / (2*k*(2*k - 1))
        acc = cadd(acc, (coef*pow_term[0], coef*pow_term[1]))
        pow_term = cdiv(pow_term, z2)
    s = cadd((sr, si), acc)
    return s[1] - 0.5*t*math.log(math.pi)

def Z(t):
    return zeta((0.5, t))[0]

if __name__ == "__main__":
    errs = [abs(zeta((2.0, 0.0))[0] - math.pi*math.pi/6),
            abs(zeta((-1.0, 0.0))[0] - (-1/12)),
            abs(zeta((0.0, 0.0))[0] - (-0.5))]
    print("verification zeta, erreurs absolues:", ["%.2e" % e for e in errs])
    print("theta(g_0) attendu ~0, obtenu %.2e" % abs(theta(17.8455995404)))
    for t, name in [(14.134725141734693, "gamma_1"), (21.022039638771554, "gamma_2"),
                    (236.5242294597268, "gamma_100")]:
        print("Z(%s) = %.5f" % (name, Z(t)))

# Correction du 30 novembre 2026 (seconde faute de l'instrument) :
# Z de Hardy = Re(e^{i theta(t)} zeta(1/2+it)), la rotation par theta manquait.
def Zh(t):
    z = zeta((0.5, t))
    th = theta(t)
    return math.cos(th)*z[0] - math.sin(th)*z[1]
