// Session 29 — les pointes de Z : la hiérarchie des maxima, en mesures de session
// Instrument : celui des sessions 27-28 fetché du dépôt (RS1 + correction Ψ, arbitre EM, bibliothèque
// standard seule, double précision — contrainte d'architecture, passe 23). Portage au TypeScript de
// l'instance de la passe, exécuté deux fois aux sorties identiques.
// Deux fautes de portage vues et corrigées AVANT la mesure, consignées dans la pièce :
// 1) « 1/z » sur un couple de flottants n'est pas l'inverse complexe (NaN nommé, arithmétique réécrite) ;
// 2) le terme de Bernoulli de l'arbitre EM d'abord omis (ζ(0,5) rendait −1,460354674 ; réécrit selon
//    le code de la session 28, la dokimasia rendant le dernier chiffre : −1,460354509).
// Les ordres publics dokimasiés au dehors avant la mesure (jamais cités de mémoire) :
// Hardy–Littlewood 1918 (Acta Mathematica 41) ; Ingham 1926 (passe 28) ; Littlewood relu (arXiv 2403.17803, 2024).

const LN2PI = Math.log(2 * Math.PI), LNPI = Math.log(Math.PI);
type C = { re: number; im: number };
const cadd = (a: C, b: C): C => ({ re: a.re + b.re, im: a.im + b.im });
const csub = (a: C, b: C): C => ({ re: a.re - b.re, im: a.im - b.im });
const cmul = (a: C, b: C): C => ({ re: a.re * b.re - a.im * b.im, im: a.re * b.im + a.im * b.re });
const cscale = (a: C, k: number): C => ({ re: a.re * k, im: a.im * k });
const cdiv = (a: C, b: C): C => { const d = b.re * b.re + b.im * b.im; return { re: (a.re * b.re + a.im * b.im) / d, im: (a.im * b.re - a.re * b.im) / d }; };
const clog = (a: C): C => ({ re: 0.5 * Math.log(a.re * a.re + a.im * a.im), im: Math.atan2(a.im, a.re) });
const cabs = (a: C) => Math.hypot(a.re, a.im);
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
  if (cabs(z) < 25) { const m = Math.floor(25 - cabs(z)) + 1; let s: C = { re: 0, im: 0 };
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
function Z_em(t: number): number { const z = zeta_em(t); const th = theta(t); return z.re * Math.cos(th) - z.im * Math.sin(th); }
function Z_rs1(t: number): number {
  const x = Math.sqrt(t / (2 * Math.PI)), N = Math.floor(x);
  if (N === 0) return 0;
  const th = theta(t); let S = 0;
  for (let n = 1; n <= N; n++) S += Math.cos(th - t * Math.log(n)) / Math.sqrt(n);
  const p = x - N;
  const corr = ((N - 1) % 2 === 0 ? 1 : -1) * Math.pow(x * x, -0.25) * Math.cos(2 * Math.PI * (p * p - p - 1 / 16)) / Math.cos(2 * Math.PI * p);
  return 2 * S + corr;
}
function compute(): any {
  const stages = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000];
  const h = 0.05, D = 25, Nw = 500;
  const npts = Math.round((10000 - 20) / h) + 1;
  const Z = new Float64Array(npts);
  for (let i = 0; i < npts; i++) Z[i] = Z_rs1(20 + i * h);
  const nWin = Math.floor((10000 - 20) / D);
  const winMax = new Float64Array(nWin), winM2 = new Float64Array(nWin);
  const winEx = [new Int32Array(nWin), new Int32Array(nWin), new Int32Array(nWin)];
  for (let w = 0; w < nWin; w++) {
    let mx = 0, s2 = 0;
    for (let j = 0; j < Nw; j++) { const z = Z[w * Nw + j]; const v = Math.abs(z); s2 += z * z; if (v > mx) mx = v; }
    winMax[w] = mx; winM2[w] = s2 / Nw;
    const sg = Math.sqrt(s2 / Nw);
    for (let j = 0; j < Nw; j++) { const v = Math.abs(Z[w * Nw + j]); if (v > 3 * sg) winEx[0][w]++; if (v > 4 * sg) winEx[1][w]++; if (v > 5 * sg) winEx[2][w]++; }
  }
  const bands: any[] = [];
  for (let s = 0; s < stages.length; s++) {
    const lo = s === 0 ? 20 : stages[s - 1], hi = stages[s];
    const i0 = Math.round((lo - 20) / h), i1 = Math.round((hi - 20) / h);
    let m2 = 0, bMax = 0, bT = 0, n = 0;
    for (let i = i0; i <= i1 && i < npts; i++) { const z = Z[i]; m2 += z * z; n++; const v = Math.abs(z); if (v > bMax) { bMax = v; bT = 20 + i * h; } }
    m2 /= n;
    const w0 = Math.floor((lo - 20) / D), w1 = Math.ceil((hi - 20) / D);
    let e3 = 0, e4 = 0, e5 = 0, nW = 0, sumP = 0, mxP = 0;
    for (let w = w0; w < w1 && w < nWin; w++) {
      const sg = Math.sqrt(winM2[w]); const P = winMax[w] / sg;
      sumP += P; if (P > mxP) mxP = P;
      e3 += winEx[0][w]; e4 += winEx[1][w]; e5 += winEx[2][w]; nW++;
    }
    let tot4 = 0;
    for (let i = i0; i <= i1 && i < npts; i++) { const z2 = Z[i] * Z[i]; tot4 += z2 * z2; }
    const buf: number[] = [];
    for (let i = i0; i <= i1 && i < npts; i++) { const z2 = Z[i] * Z[i]; buf.push(z2 * z2); }
    buf.sort((a, b) => b - a);
    const k1 = Math.max(1, Math.floor(0.01 * buf.length));
    let top = 0; for (let i = 0; i < k1; i++) top += buf[i];
    bands.push({ lo, hi, m2, bMax, bT, e3, e4, e5, nW, meanP: sumP / nW, mxP, top1: top / tot4, nPts: n });
  }
  let runMax = 0, runT = 0;
  const records: any[] = [];
  let i = 0;
  for (const b of bands) {
    for (; i < npts && 20 + i * h <= b.hi; i++) { const v = Math.abs(Z[i]); if (v > runMax) { runMax = v; runT = 20 + i * h; } }
    records.push({ T: b.hi, max: runMax, t: runT });
  }
  const top10: { t: number; v: number }[] = [];
  for (let j = 0; j < npts; j++) {
    const v = Math.abs(Z[j]);
    if (top10.length < 10) { top10.push({ t: 20 + j * h, v }); top10.sort((a, b) => a.v - b.v); }
    else if (v > top10[0].v) { top10[0] = { t: 20 + j * h, v }; top10.sort((a, b) => a.v - b.v); }
  }
  top10.sort((a, b) => b.v - a.v);
  const zeros: any = {};
  let cnt = 0, prev = Z[0] < 0, idx = 0;
  for (const s of [100, 500, 1000]) {
    const lim = Math.round((s - 20) / h);
    for (; idx <= lim && idx < npts; idx++) { const cur = Z[idx] < 0; if (cur !== prev && idx > 0) cnt++; prev = cur; }
    zeros[s] = cnt;
  }
  return { bands, records, top10, zeros, npts, nWin };
}
const r1 = compute();
const r2 = compute();
console.log(JSON.stringify(r1) === JSON.stringify(r2)); // true — sorties identiques
console.log(JSON.stringify(r1));
