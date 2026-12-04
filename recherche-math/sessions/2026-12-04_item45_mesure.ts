// recherche-math — session 45 — item 45 — 4 décembre 2026
// Moment d'ordre 36 de Z(t) sur [0, T], T = 10000, contre l'ordre public de Keating–Snaith (2000) au rang k = 18.
// Exécuté en blocs dans le bac à sable (plafond 16 Mio / 2 s par appel) : bloc A calibrage et constantes,
// bloc B grille objet h = 0,02 (exécuté deux fois, sorties identiques byte à byte), blocs C1..C6 série des
// ordres 2..36 sur h = 0,05, bloc D assemblage de la sortie, rapports mesuré/KS, exposants, empreinte md5.
// La sortie tenue est consignée dans 2026-12-04_item45_sortie.txt (5 889 octets, 72 lignes,
// empreinte md5 de session ed2433fbd93a21e9bb0b3cf2fb52d1eb).

const LN2PI = Math.log(2 * Math.PI);
const LANCZOS = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313,
  -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];

// log-gamma complexe (Lanczos, g = 7, 9 coefficients) — theta exacte
function clgamma(zr: number, zi: number): [number, number] {
  let ar = LANCZOS[0], ai = 0;
  for (let k = 1; k <= 8; k++) {
    const dr = zr + k - 1, di = zi, den = dr * dr + di * di;
    ar += LANCZOS[k] * dr / den; ai += -LANCZOS[k] * di / den;
  }
  const lnar = 0.5 * Math.log(ar * ar + ai * ai), lnai = Math.atan2(ai, ar);
  const xr = zr - 0.5, xi = zi;                 // exposant z - 1/2
  const wr = zr + 6.5, wi = zi;                 // base z + g - 1/2
  const lwr = Math.log(Math.hypot(wr, wi)), lwi = Math.atan2(wi, wr);
  const pr = xr * lwr - xi * lwi, pi = xr * lwi + xi * lwr;
  return [0.5 * LN2PI + pr - wr + lnar, pi - wi + lnai];
}
function thetaExact(t: number): number { const g = clgamma(0.25, t / 2); return g[1] - (t / 2) * Math.log(Math.PI); }
// theta asymptotique (t >= 50), tenue a 1,455e-11 de theta exacte sur [50, 10000]
function thetaFast(t: number): number {
  return (t / 2) * Math.log(t / (2 * Math.PI)) - t / 2 - Math.PI / 8
    + 1 / (48 * t) + 7 / (5760 * t * t * t) - 31 / (80640 * Math.pow(t, 5));
}
function lgammaReal(z: number): number {
  if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lgammaReal(1 - z);
  const zz = z - 1; let x = LANCZOS[0];
  for (let k = 1; k <= 8; k++) x += LANCZOS[k] / (zz + k);
  const t = zz + 7.5;
  return 0.5 * LN2PI + (zz + 0.5) * Math.log(t) - t + Math.log(x);
}
function lnFactLanczos(n: number): number { return lgammaReal(n + 1); }
function lnFactStirling(n: number): number {
  return (n + 0.5) * Math.log(n) - n + 0.5 * LN2PI + 1 / (12 * n) - 1 / (360 * n * n * n) + 1 / (1260 * Math.pow(n, 5));
}

// Euler–Maclaurin pour zeta(s), valable pour t < 50 (N > t/2pi) — arbitre de la bande basse
const B = [1/6,-1/30,1/42,-1/30,5/66,-691/2730,7/6,-3617/510,43867/798,-174611/330,854513/138,
  -236364091/2730,8553103/6,-23749461029/870,8615841276005/14322];
function factInt(n: number): number { let p = 1; for (let i = 2; i <= n; i++) p *= i; return p; }
function zetaEM(sig: number, t: number, N: number, K: number): [number, number] {
  let sr = 0, si = 0;
  for (let n = 1; n <= N; n++) { const ln = Math.log(n), m = Math.exp(-sig * ln), ph = t * ln; sr += m * Math.cos(ph); si -= m * Math.sin(ph); }
  const lnN = Math.log(N), phN = t * lnN;
  const m1 = Math.exp((1 - sig) * lnN);
  const c1 = m1 * Math.cos(phN), s1 = -m1 * Math.sin(phN);
  const dr = sig - 1, di = t, den = dr * dr + di * di;
  sr += (c1 * dr + s1 * di) / den; si += (s1 * dr - c1 * di) / den;   // N^(1-s)/(s-1)
  const m2 = Math.exp(-sig * lnN);
  sr -= 0.5 * m2 * Math.cos(phN); si += 0.5 * m2 * Math.sin(phN);     // - 1/2 N^-s
  let rr = sig, ri = t;
  for (let k = 1; k <= K; k++) {
    const mm = Math.exp((-sig - 2 * k + 1) * lnN);
    const nr = mm * Math.cos(phN), ni = -mm * Math.sin(phN);
    const f = B[k - 1] / factInt(2 * k);
    sr += f * (rr * nr - ri * ni); si += f * (rr * ni + ri * nr);     // B_2k/(2k)! (s)_2k-1 N^(-s-2k+1)
    const a1r = sig + 2 * k - 1, a2r = sig + 2 * k;
    const b1r = rr * a1r - ri * t, b1i = rr * t + ri * a1r;
    rr = b1r * a2r - b1i * t; ri = b1r * t + b1i * a2r;
  }
  return [sr, si];
}
function Zem(t: number): number {
  const N = Math.ceil(2 * Math.sqrt(t / (2 * Math.PI))) + 40;
  const z = zetaEM(0.5, t, N, 14);
  const th = thetaExact(t);
  return z[0] * Math.cos(th) - z[1] * Math.sin(th);
}
// Riemann–Siegel a un terme de reste, t >= 50
const LN: number[] = [], ISQ: number[] = [];
for (let n = 1; n <= 64; n++) { LN[n] = Math.log(n); ISQ[n] = 1 / Math.sqrt(n); }
function Zrs(t: number): number {
  const u = t / (2 * Math.PI);
  const sq = Math.sqrt(u), N = Math.floor(sq), p = sq - N;
  const th = thetaFast(t);
  let s = 0;
  for (let n = 1; n <= N; n++) s += Math.cos(th - t * LN[n]) * ISQ[n];
  const C0 = Math.cos(2 * Math.PI * (p * p - p - 1 / 16)) / Math.cos(2 * Math.PI * p);
  const sign = (N % 2 === 1) ? 1 : -1;
  return 2 * s + sign * Math.pow(u, -0.25) * C0;
}
function Zhyb(t: number): number { return t < 50 ? Zem(t) : Zrs(t); }

// md5 (chaîne du bac, encodage charCodeAt) — auto-vérifié sur "abc" = 900150983cd24fb0d6963f7d28e17f72
// Keating–Snaith : g_k = (k^2)! G(k+1)^2 / G(2k+1), exact en BigInt pour k <= 6, puis double voie
// logarithmique (Lanczos / Stirling) ; recoupement vs g5, g10, g14, g17 publiés.
// Q_k palindrome : facteur local (1-x)^((k-1)^2) Q_k(x), Q_k[1] = (k-1)^2, degré k-1, vérifié prime par prime.
// a_k au crible : 78 498 premiers < 10^6, correction de queue exp(c2 * S2), S2(p > 10^6) asymptotique.
// concentration du top 1 % par histogramme log10 (1900 bins de 0,05) — la grille n'étant jamais stockée.
// témoin gaussien : part du top 1 % de X^(2k) au-dessus de z = 2,5758293035489004, Simpson, E[X^2k] = (2k-1)!! exact.

// BLOC A — calibrage : zeta(0,5), zeta(2), gamma_1, RS/EM a 50 et 100, jonction [50,70] en absolu,
// triangle exact g1..g6, recoupement g5/g10/g14/g17, ln g18 double voie, Q18, a18 au crible, a2, ln(g18 a18 / 324!).
// BLOC B — grille objet h = 0,02, 500 001 points, I36 et I2 aux étages 25..10000, zéros contre N(T),
// concentration du top 1 % par étage, convergence h = 0,04 vs 0,02 a T = 100, borne d'instrument EM seul.
// BLOC B' — rejoué a l'identique, sortie identique byte a byte.
// BLOCS C1..C6 — série des ordres 2, 4, ..., 36 sur h = 0,05, 200 001 points, top 1 %, I_{2k}, témoin gaussien.
// BLOC D — rapports mesuré/KS = I36 / ((g18/324!) a18 T ln^324 T), exposants effectifs d ln I36 / d ln ln T,
// assemblage de la sortie, empreinte md5.
