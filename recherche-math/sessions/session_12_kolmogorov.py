# -*- coding: utf-8 -*-
# SESSION 12 — KOLMOGOROV (1941) EN MESURES DE SESSION
# Modèle de coques a triades (classe Gledzer 1973, forme conjuguee de Sabra,
# L'vov, Podivilov, Procaccia 1998), derive et dokimasia en session.
# Bibliothèque standard seule, graine 29072025, exécutable par toute instance.
#
# du_n/dt = i k_n ( u_{n+1}* u_{n+2} − b u_{n-1}* u_{n+1} − c u_{n-1} u_{n-2} ) − ν k_n² u_n − α_n u_n + f_n
# k_n = 2^n, n = 1..26. Conservation de l'énergie E = ½ Σ|u_n|² par la non-linéarité :
# l'annulation de triade exige (dérivation en session, λ = 2) : 1 − 2b + 4c = 0.
# Membre retenu par dokimasia de la cascade : b = 0,9, c = 0,2 (1 − 1,8 + 0,8 = 0).
# Intégration RK4 à facteur intégrant sur la partie linéaire exacte (ν, α) :
# la raideur ν k_max² dt ≈ 9 × 10² tue le RK4 nu (limite 2,78), cause trouvée en pilotage.
# Forçage déterministe constant aux coques 10-11 (k = 1024-2048), amplitude 0,2 par tirage gaussien.
# Friction (hypofriction) aux coques 1-2 (α = 0,1 ; 0,05) absorbant la branche inverse.

import math, random, time

LAM = 2.0; N = 26
B, C = 0.9, 0.2
NU = 1e-9
DT = 2e-4
TOT = 200.0
TSTART = 120.0
FMAG = 0.2
FSHELL = (9, 10)
FR = [0.1, 0.05] + [0.0] * (N - 2)
SEED = 29072025

def k(i): return LAM ** (i + 1)

def deriv(u, f):
    d = [0j] * N
    for i in range(N):
        ki = k(i)
        A = u[i+1].conjugate() * u[i+2] if i + 2 < N else 0j
        Bt = u[i-1].conjugate() * u[i+1] if i >= 1 and i + 1 < N else 0j
        Ct = u[i-1] * u[i-2] if i >= 2 else 0j
        d[i] = 1j * ki * (A - B * Bt - C * Ct) + f[i]
    return d

def main():
    t0 = time.time()
    print("SESSION 12 - KOLMOGOROV (1941) EN MESURES DE SESSION")
    print("Modele de coques a triades N=%d lambda=%g b=%g c=%g, 1-2b+4c=%g" % (N, LAM, B, C, 1 - 2*B + 4*C))
    print("nu=%g dt=%g T=%g, forcage coques %s amplitude %g, friction coques 1-2 (0,1; 0,05), graine %d" % (NU, DT, TOT, str(FSHELL), FMAG, SEED))

    # DOKIMASIA 1 : conservation de l'energie par la non-linearite, sur etat aleatoire
    rng = random.Random(SEED)
    u = [complex(rng.gauss(0,1), rng.gauss(0,1)) * k(i)**-1 for i in range(N)]
    s = 0j
    for i in range(N):
        ki = k(i)
        A = u[i+1].conjugate() * u[i+2] if i + 2 < N else 0j
        Bt = u[i-1].conjugate() * u[i+1] if i >= 1 and i + 1 < N else 0j
        Ct = u[i-1] * u[i-2] if i >= 2 else 0j
        s += u[i].conjugate() * (1j * ki * (A - B * Bt - C * Ct))
    print("D1 conservation sur etat : dE/dt non lineaire = %.3e" % s.real)
    uu = [complex(rng.gauss(0,1), rng.gauss(0,1)) * k(i)**-1 for i in range(N)]
    Eb = 0.5 * sum(abs(x)**2 for x in uu)
    for _ in range(4000):
        d1 = deriv(uu, [0j]*N); u2 = [uu[i] + 0.5*DT*d1[i] for i in range(N)]
        d2 = deriv(u2, [0j]*N); u3 = [uu[i] + 0.5*DT*d2[i] for i in range(N)]
        d3 = deriv(u3, [0j]*N); u4 = [uu[i] + DT*d3[i] for i in range(N)]
        d4 = deriv(u4, [0j]*N)
        uu = [uu[i] + DT/6.0*(d1[i]+2*d2[i]+2*d3[i]+d4[i]) for i in range(N)]
    Ea = 0.5 * sum(abs(x)**2 for x in uu)
    print("D1 conservation RK4 nu (nu=0, 4000 pas) : avant=%.10e apres=%.10e rel=%.3e" % (Eb, Ea, abs(Ea-Eb)/Eb))

    # DOKIMASIA 2 : la raideur qui tue le RK4 nu
    Lmax = NU * k(N-1)**2
    print("D2 raideur : nu*k_max^2=%g, nu*k_max^2*dt=%g (le RK4 nu meurt au dela de 2,78)" % (Lmax, Lmax*DT))

    # INTEGRATION FORCEE (RK4 a facteur integrant, partie lineaire exacte)
    rng = random.Random(SEED)
    u = [complex(rng.gauss(0,1e-2), rng.gauss(0,1e-2)) for _ in range(N)]
    f = [0j] * N
    for i in FSHELL:
        f[i] = complex(rng.gauss(0, FMAG), rng.gauss(0, FMAG))
    L = [-NU * k(i)**2 - FR[i] for i in range(N)]
    E1 = [math.exp(l*DT) for l in L]
    Eh = [math.exp(l*DT*0.5) for l in L]
    nst = int(TOT / DT)
    acci = accd = accf = accdt = 0.0
    Es = [0.0] * N
    Mom = [[0.0] * N for _ in range(7)]
    Up = [0.0] * N
    for step in range(nst):
        a1 = deriv(u, f)
        y2 = [u[i] + 0.5*DT*a1[i] for i in range(N)]; u2 = [Eh[i]*y2[i] for i in range(N)]
        a2 = deriv(u2, f)
        y3 = [u[i] + 0.5*DT*a2[i] for i in range(N)]; u3 = [Eh[i]*y3[i] for i in range(N)]
        a3 = deriv(u3, f)
        y4 = [u[i] + DT*a3[i] for i in range(N)];  u4 = [E1[i]*y4[i] for i in range(N)]
        a4 = deriv(u4, f)
        yn = [u[i] + DT/6.0*(a1[i]+2*a2[i]+2*a3[i]+a4[i]) for i in range(N)]
        u = [E1[i]*yn[i] for i in range(N)]
        if step * DT > TSTART:
            inj = sum((u[i].conjugate() * f[i]).real for i in range(N))
            dis = sum(NU * k(i)**2 * abs(u[i])**2 for i in range(N))
            fr = sum(FR[i] * abs(u[i])**2 for i in range(N))
            acci += inj * DT; accd += dis * DT; accf += fr * DT; accdt += DT
            for i in range(N):
                Es[i] += 0.5 * abs(u[i])**2 * DT
                for p in range(1, 7):
                    Mom[p][i] += abs(u[i])**p * DT
            cT = 0.0
            for i in range(N):
                ki = k(i)
                A = u[i+1].conjugate() * u[i+2] if i + 2 < N else 0j
                Bt = u[i-1].conjugate() * u[i+1] if i >= 1 and i + 1 < N else 0j
                Ct = u[i-1] * u[i-2] if i >= 2 else 0j
                cT += (u[i].conjugate() * (1j * ki * (A - B*Bt - C*Ct))).real
                Up[i] += (-cT) * DT
    n = accdt
    En = [e / n for e in Es]
    U = [x / n for x in Up]
    eps_inj = acci / n; eps_d = accd / n; eps_f = accf / n
    print("BUDGET : injection=%.6e visc=%.6e friction=%.6e closure=%.2f%% (t=%.0f..%.0f)"
          % (eps_inj, eps_d, eps_f, 100*(eps_d+eps_f)/eps_inj, TSTART, TOT))
    print("PART DIRECTE : %0.2f%% de l'injection dissipee par la viscosite" % (100*eps_d/eps_inj))
    print("SPECTRE ET FLUX (coque, k, log10<E_n>, <Pi_n>/eps_d) :")
    for i in range(N):
        print("  n=%2d k=%10.1f log10E=%8.3f Pi/eps_d=%8.4f" % (i+1, k(i), math.log10(En[i]) if En[i] > 0 else -99, (U[i]/eps_d) if eps_d else 0))

    def fit(lo, hi, ys):
        nn = hi - lo + 1
        sx = sum(math.log(k(i)) for i in range(lo, hi+1)); sy = sum(ys[i] for i in range(lo, hi+1))
        sxx = sum(math.log(k(i))**2 for i in range(lo, hi+1)); sxy = sum(math.log(k(i))*ys[i] for i in range(lo, hi+1))
        return (nn*sxy - sx*sy) / (nn*sxx - sx*sx)
    lnE = [math.log(En[i]) if En[i] > 0 else -1e99 for i in range(N)]
    for lo, hi in [(11, 16), (11, 17), (11, 19), (12, 17)]:
        print("PENTE E(k) coques %d-%d : %.4f (K41 : -1,6667)" % (lo+1, hi+1, fit(lo, hi, lnE)))

    plateau = [abs(U[i]) for i in range(11, 18)]
    mx = max(plateau)
    print("PLATEAU DU FLUX (coques 12-18, normalise au max) : %s" %
          " ".join("%.1f%%" % (100*p/mx) for p in plateau))
    rel = [abs(abs(U[i])/eps_d - 1) for i in range(12, 17)]
    print("ECART AU FLUX eps_d (coques 13-17) : max %.1f%%" % (100*max(rel)))

    print("EXPONENTS zeta_p (coques 12-18) :")
    for p in range(2, 7):
        Mp = [Mom[p][i]/n for i in range(N)]
        lnM = [math.log(Mp[i]) if Mp[i] > 0 else -1e99 for i in range(N)]
        z = -fit(11, 16, lnM)
        print("  p=%d : zeta=%.4f (K41 %.4f, ecart %+.4f)" % (p, z, p/3.0, z - p/3.0))

    import sys as _s; _s.stderr.write("TEMPS DE SESSION : %.1f s\n" % (time.time() - t0))

if __name__ == "__main__":
    main()
