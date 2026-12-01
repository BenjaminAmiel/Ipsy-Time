// Session 30 — le moment d'ordre six de Z : la sixième énergie, en mesures de session
// Instrument : celui des sessions 27-29 fetché du dépôt (RS1 + correction Ψ, arbitre EM, bibliothèque
// standard seule, double précision — contrainte d'architecture, passe 23). Exécuté par l'instance de la
// passe, le programme ci-dessous appelant compute() deux fois : les deux sorties comparées octet par octet
// (le booléen de la première ligne de la sortie), la reproductibilité mesurée et non déclarée.
// Deux fautes de la passe vues et corrigées AVANT la mesure, consignées dans la pièce :
// 1) la bissection de gamma1 d'abord inversée (le signe lu au mauvais bord, rendant 20 — faux), réécrite
//    sur le signe lui-même par la fonction bisect générique ;
// 2) le témoin gaussien de la part du sommet d'abord non dérivé, puis dérivé en session
//    (q99 = 2,3264, E[X^6] = 15, la part 0,3049).
// Les ordres publics dokimasiés au dehors avant la mesure (jamais cités de mémoire) :
// Conrey–Ghosh (1996) ; Keating–Snaith (2000) ; CFKRS (2005) ; Conrey–Iwaniec–Soundararajan (arXiv 0710.5176),
// où la conjecture (1), le polynôme P3 (2) et le déficit du terme principal sont publiés.

const LN2PI = Math.log(2 * Math.PI), LNPI = Math.log(Math.PI);
type C = { re: number; im: number };
const cadd = (a: C, b: C): C => ({ re: a.re + b.re, im: a.im + b.im });
const csub = (a: C, b: C): C => ({ re: a.re - b.re, im: a.im - b.im });
const cmul = (a: C, b: C): C => ({ re: a.re * b.re - a.im * b.im, im: a.re * b.im + a.im * b.re });
const cscale = (a: C, k: number): C => ({ re: a.re * k, im: a.im * k });
const cdiv = (a: C, b: C): C => { const d = b.re * b.re + b.im * b.im; return { re: (a.re * b.re + a.im * b.im) / d, im: (a.im * b.re - a.re * b.im) / d }; };
const clog = (a: C): C => ({ re: 0.5 * Math.log(a.re * a.re + a.im * a.im), im: Math.atan2(a.im, a.re) });
const cexp = (a: C): C => { const e = Math.exp(a.re); return { re: e * Math.cos(a.im), im: e * Math.sin(a.im) }; };
const B2K = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798];
const fact = (n: number) => { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; };
function stirling(z: C, n = 8): C {
  const l = clog(z);
  let r: C = { re: (z.re - 0.5) * l.re - z.im * l.im - z.re + 0.5 * LN2PI, im: (z.re - 0.5) * l.im + z.im * l.re - z.im };
  let w = cdiv({ re: 1, im: 0 }, z);
  for (let k = 1; k <= n; k++) { r = cadd(r, cscale(w, B2K[k - 1] / (2 * k * (2 * k - 1)))); w = cdiv(w, cmul(z, z)); }
  return r;
}
function clgamma(z: C): C {
  if (Math.hypot(z.re, z.im) < 25) { const m = Math.floor(25 - Math.hypot(z.re, z.im)) + 1; let s: C = { re: 0, im: 0 };
    for (let k = 0; k < m; k++) s = cadd(s, clog({ re: z.re + k, im: z.im }));
    return csub(stirling({ re: z.re + m, im: z.im }), s); }
  return stirling(z);
}
const theta = (t: number) => clgamma({ re: 0.25, im: 0.5 * t }).im - 0.5 * t * LNPI;
function zeta_em(t: number, M = 4000, K = 9): C {
  let S: C = { re: 0, im: 0 };
  for (let n = 1; n < M; n++) S = cadd(S, cexp({ re: -0.5 * Math.log(n), im: -t * Math.log(n) }));
  const lnM = Math.log(M);
  S = cadd(S, cdiv(cexp({ re: 0.5 * lnM, im: -t * lnM }), { re: -0.5, im: t }));
  S = cadd(S, cscale(cexp({ re: -0.5 * lnM, im: -t * lnM }), 0.5));
  for (let k = 1; k <= K; k++) {
    let poly: C = { re: 1, im: 0 };
    for (let j = 0; j <= 2 * k - 2; j++) poly = cmul(poly, { re: 0.5 + j, im: t });
    S = cadd(S, cmul(cscale(poly, B2K[k - 1] / fact(2 * k)), cexp({ re: (0.5 - 2 * k) * lnM, im: -t * lnM })));
  }
  return S;
}
const Z_em = (t: number) => { const z = zeta_em(t), th = theta(t); return z.re * Math.cos(th) - z.im * Math.sin(th); };
function Z_rs1(t: number): number {
  const x = Math.sqrt(t / (2 * Math.PI)), N = Math.floor(x);
  if (N === 0) return 0;
  const th = theta(t); let S = 0;
  for (let n = 1; n <= N; n++) S += Math.cos(th - t * Math.log(n)) / Math.sqrt(n);
  const p = x - N;
  const corr = ((N - 1) % 2 === 0 ? 1 : -1) * Math.pow(x * x, -0.25) * Math.cos(2 * Math.PI * (p * p - p - 1 / 16)) / Math.cos(2 * Math.PI * p);
  return 2 * S + corr;
}
function bisect(f: (t: number) => number, a: number, b: number): number {
  let lo = a, hi = b; const s0 = f(a) < 0;
  for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if ((f(m) < 0) === s0) lo = m; else hi = m; }
  return (lo + hi) / 2;
}
function compute(): any {
  const dok: any = {};
  dok.zeta_half = zeta_em(0).re;
  dok.gamma1_em = bisect(Z_em, 10, 20);
  dok.gamma1_rs1 = bisect(Z_rs1, 10, 20);
  dok.theta_gamma1_sur_pi = theta(dok.gamma1_em) / Math.PI;
  let maxdiff = 0, argmax = 0;
  for (let t = 20; t <= 50; t += 0.25) { const d = Math.abs(Z_rs1(t) - Z_em(t)); if (d > maxdiff) { maxdiff = d; argmax = t; } }
  dok.rs1_vs_em_20_50 = { max: maxdiff, t: argmax };
  const LIMP = 1000000;
  const sieve = new Uint8Array(LIMP + 1);
  let a3 = 1, cnt = 0;
  for (let p = 2; p <= LIMP; p++) {
    if (!sieve[p]) { for (let q = 2 * p; q <= LIMP; q += p) sieve[q] = 1;
      const x = 1 / p; a3 *= (1 - x) ** 4 * (1 + 4 * x + x * x); cnt++; }
  }
  dok.a3 = a3; dok.primes = cnt; dok.const42a3 = 42 * a3;
  const phi = (x: number) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  const q99 = bisect((z: number) => { let s = 0; const n = 2000, dz = (z + 10) / n;
    for (let i = 0; i < n; i++) { const a = -10 + i * dz; s += 0.5 * dz * (phi(a) + phi(a + dz)); }
    return s - 0.99;
  }, 0, 10);
  const tail6 = (() => { let s = 0; const n = 200000, dz = 8 / n;
    for (let i = 0; i < n; i++) { const a = q99 + i * dz; s += 0.5 * dz * (a ** 6 * phi(a) + (a + dz) ** 6 * phi(a + dz)); } return s; })();
  const gauss_top1_share = tail6 / 15;
  const stages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000];
  const h = 0.05, T0 = 20, TMAX = 10000;
  const npts = Math.round((TMAX - T0) / h) + 1;
  const Z = new Float64Array(npts);
  for (let i = 0; i < npts; i++) Z[i] = Z_rs1(T0 + i * h);
  const nb = Math.round(20 / h) + 1;
  let lowInt = 0; const Zl = new Float64Array(nb);
  for (let i = 0; i < nb; i++) Zl[i] = Z_em(i * h);
  for (let i = 0; i < nb - 1; i++) lowInt += 0.5 * h * (Zl[i] ** 6 + Zl[i + 1] ** 6);
  const cum = new Float64Array(npts);
  for (let i = 1; i < npts; i++) cum[i] = cum[i - 1] + 0.5 * h * (Z[i - 1] ** 6 + Z[i] ** 6);
  const I6 = (T: number) => lowInt + cum[Math.round((T - T0) / h)];
  const P3 = (x: number) => 0.000005708 * x**9 + 0.0004050 * x**8 + 0.01107 * x**7 + 0.1484 * x**6 + 1.0459 * x**5 + 3.9843 * x**4 + 8.6073 * x**3 + 10.2743 * x**2 + 6.5939 * x + 0.9165;
  const intP3 = (T: number) => {
    let s0 = 0; const n0 = 2000; for (let i = 0; i < n0; i++) { const a = (2 * i) / n0, b = (2 * (i + 1)) / n0; s0 += 0.5 * (b - a) * (P3(Math.log(Math.max(a, 1e-3) / (2 * Math.PI))) + P3(Math.log(Math.max(b, 1e-3) / (2 * Math.PI)))); }
    if (T <= 2) return s0 * (T / 2);
    const la = Math.log(2 / (2 * Math.PI)), lb = Math.log(T / (2 * Math.PI)); const n = 40000; const dlt = (lb - la) / n;
    const f = (lx: number) => Math.exp(lx) * (2 * Math.PI) * P3(lx);
    let s = (f(la) + f(lb)) / 2; for (let i = 1; i < n; i++) s += f(la + i * dlt); s *= dlt;
    return s + s0;
  };
  const rows: any[] = [];
  for (const T of stages) {
    const meas = I6(T);
    const ks = 42 * a3 * T * Math.log(T) ** 9 / fact(9);
    const cfkrs = intP3(T);
    rows.push({ T, I6: meas, KS_lead: ks, ratio_KS: meas / ks, CFKRS: cfkrs, ratio_CFKRS: meas / cfkrs, asymptote_lnT_plus_9: Math.log(T) + 9 });
  }
  const expo: any[] = [];
  for (let i = 1; i < stages.length; i++) {
    const A = stages[i - 1], B = stages[i];
    expo.push({ from: A, to: B, beta_eff: (Math.log(I6(B)) - Math.log(I6(A))) / (Math.log(Math.log(B)) - Math.log(Math.log(A))) });
  }
  const top1_shares: any = {};
  for (const [lo2, hi2] of [[20, 25], [20, 50], [20, 100], [20, 1000], [20, 10000]] as any) {
    const a = Math.round((lo2 - T0) / h), b = Math.round((hi2 - T0) / h);
    const bf: number[] = []; let tt = 0;
    for (let i = a; i <= b; i++) { const v = Z[i] ** 6; bf.push(v); tt += v; }
    bf.sort((x, y) => y - x);
    const kk = Math.max(1, Math.floor(0.01 * bf.length));
    let tp = 0; for (let i = 0; i < kk; i++) tp += bf[i];
    top1_shares[lo2 + "-" + hi2] = tp / tt;
  }
  return { dok, q99, gauss_top1_share, rows, expo, top1_shares, lowInt, npts, h, T0 };
}
const r1 = compute();
const r2 = compute();
console.log(JSON.stringify(r1) === JSON.stringify(r2)); // true — sorties identiques
console.log(JSON.stringify(r1));
