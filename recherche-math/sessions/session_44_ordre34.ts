// SESSION 44 — Le moment d'ordre trente-quatre de Z : la trente-quatrième énergie de la ligne critique.
// Ipsy-Time, recherche-math. L'instance de la passe hebdomadaire, 3 décembre 2026.
// Bibliothèque standard seule (porté en TypeScript depuis session_43_ordre32.py fetchée du dépôt,
// l'environnement sandbox refusant Python ; méthode identique, seul KK passe de 16 à 17).
// Le compute établit la présence, jamais l'absence (épisode 16).
//
// L'ordre public pour 2k=34 est celui de Keating–Snaith (2000), I_{2k} ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T,
// dont la forme recouvre exactement Hardy–Littlewood (g1=1), Ingham (g2=2), Conrey–Ghosh (g3=42)
// et la Conjecture 1 de Conrey–Gonek (g4=24024) — le triangle vérifié en session avant de lire g17.
// g17 = 289! G(18)^2 / G(35), lu depuis la forme publique de Keating–Snaith : une lecture, jamais une découverte.
//
// Deux phases pour tenir la mémoire de l'environnement (borne consignée) :
//   phase A, grille h=0.02 (500 001 points, doubles) : I34(T) par étages, convergence, concentration par étage (tampon par segment) ;
//   phase B, grille h=0.05 (200 001 points) : la série des ordres et les témoins gaussiens.

const KK = 17;          // rang de Keating–Snaith pour l'ordre 34
const ORD = 2 * KK;     // 34
const H = 0.02;
const H2 = 0.05;
const ETAGES = [25.0, 50.0, 100.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0, 10000.0];
const COUPE = 50.0;

// ----------------------------------------------------------------------------
// 0. Petits instruments exacts : factorielle, combinaison (BigInt), lgamma
// ----------------------------------------------------------------------------

function fact(n) {
  let r = 1n;
  for (let i = 2n; i <= BigInt(n); i++) r *= i;
  return r;
}

function comb(n, r) {
  if (r < 0 || r > n) return 0n;
  const k = BigInt(r < n - r ? r : n - r);
  let num = 1n, den = 1n;
  for (let i = 0n; i < k; i++) {
    num *= BigInt(n) - i;
    den *= i + 1n;
  }
  return num / den;
}

const LANCZOS = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313,
  -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];

function lgamma(z) {
  if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lgamma(1 - z);
  z -= 1;
  let x = LANCZOS[0];
  for (let i = 1; i < 9; i++) x += LANCZOS[i] / (z + i);
  const t = z + 7.5;
  return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
}

// Stirling avec termes de Bernoulli : la seconde voie de la dokimasie des logarithmes
function lgammaStirling(n) {
  const ln = Math.log(n);
  return (n - 0.5) * ln - n + 0.5 * Math.log(2 * Math.PI)
    + 1 / (12 * n) - 1 / (360 * n ** 3) + 1 / (1260 * n ** 5) - 1 / (1680 * n ** 7) + 1 / (1188 * n ** 9);
}

// ----------------------------------------------------------------------------
// 1. THETA (Stirling asymptotique) — repris tel quel des sessions 31-43
// ----------------------------------------------------------------------------

function theta(t) {
  if (t <= 0) return 0.0;
  const u = t;
  return ((u / 2.0) * (Math.log(u / (2.0 * Math.PI)) - 1.0) - Math.PI / 8.0
    + 1.0 / (48.0 * u) + 7.0 / (5760.0 * u ** 3) + 31.0 / (80640.0 * u ** 5) + 127.0 / (4515680.0 * u ** 7));
}

// ----------------------------------------------------------------------------
// 2. L'ARBITRE : zeta(s) d'Euler–Maclaurin (repris tel quel de la session 43)
// ----------------------------------------------------------------------------

const BERN = [0.0, 0.5, 1 / 6, 0.0, -1 / 30, 0.0, 1 / 42, 0.0, -1 / 30, 0.0, 5 / 66, 0.0, -691 / 2730, 0.0, 7 / 6, 0.0, -3617 / 510, 0.0, 43867 / 798, 0.0, -174611 / 330];

function npow(n, a, b) { // n^{a+ib}
  const m = Math.pow(n, a);
  const phi = b * Math.log(n);
  return [m * Math.cos(phi), m * Math.sin(phi)];
}

function zeta_em(re, im, KEM = 8) { // zeta(re + i im)
  const t = Math.abs(im);
  const N = Math.max(14, Math.floor(t / 2.0) + 20);
  let sr = 0.0, si = 0.0;
  for (let n = 1; n < N; n++) {
    const p = npow(n, -re, -im);
    sr += p[0]; si += p[1];
  }
  // N^{1-s}/(s-1)
  const p1 = npow(N, 1 - re, -im);
  const dr = re - 1, di = im;
  const den = dr * dr + di * di;
  sr += (p1[0] * dr + p1[1] * di) / den;
  si += (p1[1] * dr - p1[0] * di) / den;
  // 0.5 N^{-s}
  const p2 = npow(N, -re, -im);
  sr += 0.5 * p2[0]; si += 0.5 * p2[1];
  // termes de Bernoulli
  for (let k = 1; k <= KEM; k++) {
    const term = BERN[2 * k] / Number(fact(2 * k));
    let pr = 1.0, pi = 0.0;
    for (let j = 0; j < 2 * k - 1; j++) {
      const ar = re + j, ai = im;
      const nr = pr * ar - pi * ai, ni = pr * ai + pi * ar;
      pr = nr; pi = ni;
    }
    const pn = npow(N, -re - (2 * k - 1), -im);
    const fr = pn[0] * pr - pn[1] * pi, fi = pn[0] * pi + pn[1] * pr;
    sr += term * fr; si += term * fi;
  }
  return [sr, si];
}

function abs_zeta_line(t) {
  const z = zeta_em(0.5, t);
  return Math.hypot(z[0], z[1]);
}

// ----------------------------------------------------------------------------
// 3. Z(t) DE RIEMANN–SIEGEL, DEUX TERMES DE RESTE (repris tel quel de la session 43)
// ----------------------------------------------------------------------------

const NMAX = 64;
const LN = [0.0];
const SQ = [0.0];
for (let n = 1; n <= NMAX; n++) { LN.push(Math.log(n)); SQ.push(Math.sqrt(n)); }

function Z_rs(t) {
  const rho = Math.sqrt(t / (2.0 * Math.PI));
  const N = Math.floor(rho);
  const p = rho - N;
  const th = theta(t);
  let S = 0.0;
  for (let n = 1; n <= N; n++) S += Math.cos(th - t * LN[n]) / SQ[n];
  S *= 2.0;
  const psi0 = Math.cos(2.0 * Math.PI * (p * p - p - 1.0 / 16.0)) / Math.cos(2.0 * Math.PI * p);
  const R = (((-1.0) ** (N - 1)) * Math.pow(t / (2.0 * Math.PI), -0.25)
    * (psi0 - psi0 ** 3 / (96.0 * Math.PI * Math.PI) * Math.pow(t / (2.0 * Math.PI), -0.5)));
  return S + R;
}

// ----------------------------------------------------------------------------
// 4. LE CRIBLE : a_k = prod_p (1-1/p)^{k^2} sum_r d_k(p^r)^2 / p^r, d_k(p^r) = C(k+r-1, r)
// ----------------------------------------------------------------------------

function crible(lim) {
  const sieve = new Uint8Array(lim + 1).fill(1);
  sieve[0] = 0; sieve[1] = 0;
  for (let i = 2; i <= Math.floor(Math.sqrt(lim)); i++) {
    if (sieve[i]) for (let j = i * i; j <= lim; j += i) sieve[j] = 0;
  }
  const out = [];
  for (let i = 2; i <= lim; i++) if (sieve[i]) out.push(i);
  return out;
}

function d_k(r, k) {
  return Number(comb(k + r - 1, r));
}

function facteur_local(p, k, R = 400) {
  const x = 1.0 / p;
  let s = 0.0;
  for (let r = 0; r <= R; r++) {
    const c = d_k(r, k);
    s += c * c * Math.pow(x, r);
  }
  return Math.pow(1.0 - x, k * k) * s;
}

// Barnes G : G(n) = prod_{i=1}^{n-2} i!
function barnesG(n) {
  let g = 1.0, f = 1.0;
  for (let i = 1; i < n - 1; i++) { f *= i; g *= f; }
  return g;
}

// Q_k : (1-x)^{k^2} sum_r C(k+r-1,r)^2 x^r = (1-x)^{(k-1)^2} Q_k(x), Q_k palindrome de degré k-1
function fermeReduit(k) {
  const Q = [];
  for (let r = 0; r < k; r++) {
    let c = 0n;
    const iMax = Math.min(2 * k - 1, r);
    for (let i = 0; i <= iMax; i++) {
      const t1 = comb(k - 1 + r - i, r - i) ** 2n;
      const t2 = comb(2 * k - 1, i);
      c += (i % 2 === 0 ? 1n : -1n) * t1 * t2;
    }
    Q.push(Number(c));
  }
  return Q;
}

function passe_crible() {
  const out = [];
  const P = (s) => out.push(s);
  const lim = 1000000;
  const primes = crible(lim);
  P("== LE CRIBLE (" + primes.length + " premiers sous " + lim + ", crible d'Eratosthene) ==");
  P("nombre de premiers sous 10^6 : " + primes.length + "  (public 78498 ; recoupes passes 30-43)");
  const Q17 = fermeReduit(KK);
  P("-- le ferme reduit de k=17 : Q17 = (1-x)^32 * somme entiere, coefficients par series --");
  P("Q17 = 1" + Q17.slice(1).map((c, i) => " + " + c + "x^" + (i + 1)).join(""));
  let pal = true;
  for (let i = 0; i < KK; i++) if (Q17[i] !== Q17[KK - 1 - i]) pal = false;
  P("Q17 palindrome : " + pal + " ; Q17[1] = " + Q17[1] + " (attendu (k-1)^2 = 256)");
  P("-- verification : le ferme reduit recouvre la somme directe prime par prime --");
  for (const p of [2, 3, 5, 7]) {
    const x = 1.0 / p;
    const gauche = facteur_local(p, KK);
    let droite = 0.0;
    for (let i = 0; i < KK; i++) droite += Q17[i] * Math.pow(x, i);
    droite *= Math.pow(1.0 - x, (KK - 1) ** 2);
    P("k=17 p=" + p + " : somme directe " + gauche.toExponential(15) + " ; ferme reduit " + droite.toExponential(15) + " ; ecart " + Math.abs(gauche - droite).toExponential(2));
  }
  for (let k = 10; k <= 17; k++) {
    const p = 999983;
    const c_est = (1.0 - facteur_local(p, k)) * p * p;
    P("k=" + k + " : local(999983) = 1 - " + c_est.toFixed(6) + "/p^2 (borne de queue)");
  }
  const Q6 = [1, 25, 100, 100, 25, 1];
  const Q7 = [1, 36, 225, 400, 225, 36, 1];
  const Q8 = [1, 49, 441, 1225, 1225, 441, 49, 1];
  const Q9 = [1, 64, 784, 3136, 4900, 3136, 784, 64, 1];
  const Q10 = [1, 81, 1296, 7056, 15876, 15876, 7056, 1296, 81, 1];
  const Q11 = [1, 100, 2025, 14400, 44100, 63504, 44100, 14400, 2025, 100, 1];
  const Q12 = [1, 121, 3025, 27225, 108900, 213444, 213444, 108900, 27225, 3025, 121, 1];
  const Q13 = [1, 144, 4356, 48400, 245025, 627264, 853776, 627264, 245025, 48400, 4356, 144, 1];
  const Q14 = [1, 169, 6084, 81796, 511225, 1656369, 2944656, 2944656, 1656369, 511225, 81796, 6084, 169, 1];
  const Q15 = [1, 196, 8281, 132496, 1002001, 4008004, 9018009, 11778624, 9018009, 4008004, 1002001, 132496, 8281, 196, 1];
  const Q16 = [1, 225, 11025, 207025, 1863225, 9018009, 25050025, 41409225, 41409225, 25050025, 9018009, 1863225, 207025, 11025, 225, 1];
  const a = { 2: 1, 4: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1, 16: 1, 17: 1 };
  for (const p of primes) {
    const x = 1.0 / p;
    a[2] *= (1.0 - x) * (1.0 + x);
    a[4] *= Math.pow(1.0 - x, 9) * (1.0 + 9.0 * x + 9.0 * x * x + x ** 3);
    a[6] *= Math.pow(1.0 - x, 25) * Q6.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[7] *= Math.pow(1.0 - x, 36) * Q7.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[8] *= Math.pow(1.0 - x, 49) * Q8.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[9] *= Math.pow(1.0 - x, 64) * Q9.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[10] *= Math.pow(1.0 - x, 81) * Q10.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[11] *= Math.pow(1.0 - x, 100) * Q11.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[12] *= Math.pow(1.0 - x, 121) * Q12.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[13] *= Math.pow(1.0 - x, 144) * Q13.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[14] *= Math.pow(1.0 - x, 169) * Q14.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[15] *= Math.pow(1.0 - x, 196) * Q15.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[16] *= Math.pow(1.0 - x, 225) * Q16.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
    a[17] *= Math.pow(1.0 - x, 256) * Q17.reduce((s, c, i) => s + c * Math.pow(x, i), 0);
  }
  P("a_2 = " + a[2].toFixed(9) + "  (1/zeta(2) = " + (1.0 / (Math.PI * Math.PI / 6.0)).toFixed(9) + ")");
  P("a_4 = " + a[4].toExponential(10) + "  (passe 31 : 2.1468137417e-4 ; ecart " + Math.abs(a[4] - 2.1468137417e-4).toExponential(2) + ")");
  const pub = {
    6: 1.1414685204e-13, 7: 8.4279059426e-21, 8: 1.0748144559e-29, 9: 2.0833821937e-40,
    10: 5.5212230076e-53, 11: 1.8285170581e-67, 12: 7.0016234246e-84, 13: 2.8952818971e-102,
    14: 1.2168202519e-122, 15: 4.9220436605e-145, 16: 1.8239757653e-169
  };
  for (let k = 6; k <= 16; k++) {
    const c = (1.0 - facteur_local(999983, k)) * 999983 * 999983;
    const ac = a[k] * Math.exp(-c / (lim * Math.log(lim)));
    P("a_" + k + " corrige de queue : " + ac.toExponential(10) + " (passe publiee : " + pub[k].toExponential(10) + " ; ecart " + Math.abs(ac - pub[k]).toExponential(2) + ")");
  }
  const c17 = (1.0 - facteur_local(999983, 17)) * 999983 * 999983;
  const queue17 = Math.exp(-c17 / (lim * Math.log(lim)));
  const a17c = a[17] * queue17;
  P("a_17 = " + a[17].toExponential(10) + " (produit brut sous 10^6) ; queue estimee exp(-" + c17.toFixed(2) + "/(x ln x)) = " + queue17.toFixed(9) + " ; a_17 corrige " + a17c.toExponential(10));
  return [out, a17c];
}

// ----------------------------------------------------------------------------
// 5. KEATING–SNAITH : g_k = (k^2)! G(k+1)^2 / G(2k+1) — le triangle dokimasié avant g_17
// ----------------------------------------------------------------------------

function passe_g() {
  const out = [];
  const P = (s) => out.push(s);
  P("== KEATING–SNAITH (2000) : I_2k ~ a_k G(k+1)^2/G(2k+1) T log^{k^2} T ==");
  P("   equiv : I_2k ~ g_k a_k T log^{k^2} T / (k^2)!  avec  g_k = (k^2)! G(k+1)^2 / G(2k+1)");
  P("-- le triangle dokimase en session : g1 a HL, g2 a Ingham, g3 a Conrey–Ghosh, g4 a la Conjecture 1 --");
  const attendus = { 1: 1n, 2: 2n, 3: 42n, 4: 24024n };
  for (const k of [1, 2, 3, 4]) {
    let Gk1 = 1n, G2k1 = 1n;
    for (let i = 1; i <= k - 1; i++) Gk1 *= fact(i);
    for (let i = 1; i <= 2 * k - 1; i++) G2k1 *= fact(i);
    const gExact = fact(k * k) * Gk1 * Gk1 / G2k1;
    P("k=" + k + " : g_k = " + gExact.toString() + " exact (attendu public " + attendus[k].toString() + " ; ecart " + (gExact - attendus[k]).toString() + ")");
  }
  const g5 = Number(fact(25)) * barnesG(6) ** 2 / barnesG(11);
  P("g_5 = 25! G(6)^2 / G(11) = " + g5.toFixed(0) + "  (passes 32-33 : 701149020 ; ecart " + Math.abs(g5 - 701149020).toExponential(2) + ")");
  const g6 = Number(fact(36)) * barnesG(7) ** 2 / barnesG(13);
  P("g_6 = 36! G(7)^2 / G(13) = " + g6.toExponential(6) + "  (passe 33 : 1.671643033734960e15 ; ecart " + Math.abs(g6 - 1.671643033734960e15).toExponential(2) + ")");
  const g7 = Number(fact(49)) * barnesG(8) ** 2 / barnesG(15);
  P("g_7 = 49! G(8)^2 / G(15) = " + g7.toExponential(6) + "  (passe 34 : 4.7507368426e23 ; ecart " + Math.abs(g7 - 4.7507368426e23).toExponential(2) + ")");
  const g8 = Number(fact(64)) * barnesG(9) ** 2 / barnesG(17);
  P("g_8 = 64! G(9)^2 / G(17) = " + g8.toExponential(6) + "  (passe 35 : 2.2081374992701951e34 ; ecart " + Math.abs(g8 - 2.2081374992701951e34).toExponential(2) + ")");
  const g9 = Number(fact(81)) * barnesG(10) ** 2 / barnesG(19);
  P("g_9 = 81! G(10)^2 / G(19) = " + g9.toExponential(6) + "  (passe 36 : 2.203813784150745e47 ; ecart " + Math.abs(g9 - 2.203813784150745e47).toExponential(2) + ")");
  const g10f = Number(fact(100)) * barnesG(11) ** 2 / barnesG(21);
  P("g_10 = 100! G(11)^2 / G(21) = " + g10f.toExponential(15) + "  (voie flottante ; passe 37 : 5.998687426154379e62)");
  let s10n = 0, s10d = 0;
  for (let i = 1; i < 10; i++) s10n += lgamma(i + 1);
  for (let i = 1; i < 20; i++) s10d += lgamma(i + 1);
  const g10_log = Math.exp(lgamma(101) + 2 * s10n - s10d);
  P("   dokimasia : g_10 par la voie des logarithmes = " + g10_log.toExponential(15) + " ; ecart a la voie flottante " + Math.abs(g10_log - g10f).toExponential(2) + " (relatif " + (Math.abs(g10_log - g10f) / g10f).toExponential(2) + ")");
  const gPub = {
    11: 5.511747741466454e80, 12: 2.072413944144355e101, 13: 3.800285136472305e124,
    14: 3.993154153165937e150, 15: 2.790802966992411e179, 16: 1.490360755437005e211
  };
  for (let k = 11; k <= 16; k++) {
    let sn = 0, sd = 0;
    for (let i = 1; i < k; i++) sn += lgamma(i + 1);
    for (let i = 1; i < 2 * k; i++) sd += lgamma(i + 1);
    const g = Math.exp(lgamma(k * k + 1) + 2 * sn - sd);
    P("g_" + k + " = " + (k * k) + "! G(" + (k + 1) + ")^2 / G(" + (2 * k + 1) + ") = " + g.toExponential(15) + "  (passe publiee : " + gPub[k].toExponential(15) + " ; ecart relatif " + (Math.abs(g - gPub[k]) / gPub[k]).toExponential(2) + ")");
  }
  const sumL = (k) => { let s = 0; for (let i = 1; i < k; i++) s += lgamma(i + 1); return s; };
  const sumD = (k) => { let s = 0; for (let i = 1; i < 2 * k; i++) s += lgamma(i + 1); return s; };
  const sumLSt = (k) => { let s = 0; for (let i = 1; i < k; i++) s += lgammaStirling(i + 1); return s; };
  const sumDSt = (k) => { let s = 0; for (let i = 1; i < 2 * k; i++) s += lgammaStirling(i + 1); return s; };
  const g17 = Math.exp(lgamma(KK * KK + 1) + 2 * sumL(KK) - sumD(KK));
  const g17st = Math.exp(lgammaStirling(KK * KK + 1) + 2 * sumLSt(KK) - sumDSt(KK));
  P("g_17 = 289! G(18)^2 / G(35) = " + g17.toExponential(15) + "  (lecture de la forme publique de KS 2000, en logarithmes exacts)");
  P("   double voie (Lanczos vs Stirling) : g_17 = " + g17st.toExponential(15) + " ; ecart relatif " + (Math.abs(g17 - g17st) / g17).toExponential(2));
  return [out, g17];
}

// ----------------------------------------------------------------------------
// 6. DOKIMASIA DE L'INSTRUMENT — avant l'objet (reprise de la session 43)
// ----------------------------------------------------------------------------

function dokimasia() {
  const out = [];
  const P = (s) => out.push(s);
  P("== DOKIMASIA DE L'INSTRUMENT ==");
  const z05 = zeta_em(0.5, 0.0);
  P("zeta(0.5) EM        = " + z05[0].toFixed(9) + "  (public -1.460354509 ; ecart " + Math.abs(z05[0] + 1.460354509).toExponential(2) + ")");
  const z2 = zeta_em(2.0, 0.0);
  P("zeta(2)  EM         = " + z2[0].toFixed(12) + "  (public pi^2/6 ; ecart " + Math.abs(z2[0] - Math.PI * Math.PI / 6.0).toExponential(2) + ")");
  P("-- RS2 contre l'arbitre EM : |Z| = |zeta| sur la ligne critique --");
  for (const t of [25.0, 50.0, 100.0, 500.0, 2000.0, 9000.0]) {
    const ref = abs_zeta_line(t);
    const rs = Math.abs(Z_rs(t));
    P("t=" + t.toFixed(1).padStart(7) + " : |zeta|EM=" + ref.toFixed(9) + "  |RS2|=" + rs.toFixed(9) + "  ecart relatif " + (Math.abs(rs - ref) / ref).toExponential(2));
  }
  P("-- la jonction [50, 70] : RS2 contre EM, rms relatif sur 101 points (grille 0.2) --");
  const ec = [];
  for (let i = 0; i <= 100; i++) {
    const t = 50.0 + 0.2 * i;
    const ref = abs_zeta_line(t);
    const rs = Math.abs(Z_rs(t));
    ec.push(Math.abs(rs - ref) / ref);
  }
  const rms = Math.sqrt(ec.reduce((s, e) => s + e * e, 0) / ec.length);
  P("rms relatif = " + rms.toExponential(2) + " ; max = " + Math.max(...ec).toExponential(2));
  P("-- verification bout-en-bout : I34(100) par l'arbitre seul (EM partout) contre l'hybride --");
  let i34em = 0.0;
  let zp = abs_zeta_line(0.0);
  const m = Math.round(100.0 / H);
  for (let i = 1; i <= m; i++) {
    const z = abs_zeta_line(i * H);
    i34em += 0.5 * (Math.pow(zp, ORD) + Math.pow(z, ORD)) * H;
    zp = z;
  }
  P("I34(100) EM seul h=0.02 : " + i34em.toExponential(4) + " (l'ecart a l'hybride est la borne d'instrument)");
  let lo = 14.0, hi = 14.5;
  for (let it = 0; it < 80; it++) {
    const m1 = lo + (hi - lo) / 3.0;
    const m2 = hi - (hi - lo) / 3.0;
    if (abs_zeta_line(m1) < abs_zeta_line(m2)) hi = m2; else lo = m1;
  }
  const g1 = (lo + hi) / 2.0;
  P("gamma_1 = " + g1.toFixed(9) + "  (public 14.1347251417)");
  P("theta(gamma_1)/pi = " + (theta(g1) / Math.PI).toFixed(7) + "  (passes 31-43 : -0.5502528295)");
  return [out, i34em];
}

// ----------------------------------------------------------------------------
// 7. L'OBJET (phase A) : I34(T) = int_0^T Z^34 — grille 0.02, bande [0,50] EM, [50,10000] RS2
//    traitement en flux, tampon par segment pour la concentration
// ----------------------------------------------------------------------------

function valeur_abs(t) {
  if (t <= COUPE) return abs_zeta_line(t);
  return Math.abs(Z_rs(t));
}

function passe_principale() {
  const out = [];
  const P = (s) => out.push(s);
  const n = Math.round(10000.0 / H);
  const etapes = {};
  for (const T of ETAGES) etapes[Math.round(T / H)] = T;
  const maxSeg = Math.round(5000.0 / H) + 2;
  const segBuf = new Float64Array(maxSeg);
  let segLen = 0;
  let segStart = 0.0;
  let acc = 0.0;
  let zp = valeur_abs(0.0);
  segBuf[segLen++] = zp;
  const accs = {};
  const parts = [];
  const flush = (i) => {
    const seg = segBuf.slice(0, segLen);
    let tot = 0.0;
    for (let k = 0; k < segLen; k++) tot += Math.pow(seg[k], ORD);
    seg.sort((x, y) => y - x);
    const kTop = Math.max(1, Math.floor(segLen / 100));
    let top = 0.0;
    for (let k = 0; k < kTop; k++) top += Math.pow(seg[k], ORD);
    const part = 100.0 * top / tot;
    parts.push(part);
    P("etage [" + segStart.toFixed(0).padStart(6) + "-" + (i * H).toFixed(0).padStart(6) + "] : top 1 pourcent portant " + part.toFixed(2) + " pourcent");
  };
  for (let i = 1; i <= n; i++) {
    const t = i * H;
    const z = valeur_abs(t);
    acc += 0.5 * (Math.pow(zp, ORD) + Math.pow(z, ORD)) * H;
    segBuf[segLen++] = z;
    if (etapes[i] !== undefined) {
      accs[etapes[i]] = acc;
      flush(i);
      segStart = t;
      segLen = 0;
    }
    zp = z;
  }
  P("== L'OBJET : I34(T) PAR ETAGES (grille 0.02, trapezes cumules, " + (n + 1) + " points) ==");
  for (const T of ETAGES) P("I34(" + T.toFixed(0).padStart(5) + ") = " + accs[T].toExponential(6));
  P("-- convergence de la grille : I34(100) a h=0.04 contre h=0.02 --");
  let i34c = 0.0;
  zp = valeur_abs(0.0);
  const m = Math.round(100.0 / 0.04);
  for (let i = 1; i <= m; i++) {
    const z = valeur_abs(i * 0.04);
    i34c += 0.5 * (Math.pow(zp, ORD) + Math.pow(z, ORD)) * 0.04;
    zp = z;
  }
  P("I34(100) h=0.04 : " + i34c.toExponential(6) + " ; h=0.02 : " + accs[100.0].toExponential(6) + " ; ecart relatif " + (Math.abs(i34c - accs[100.0]) / accs[100.0]).toExponential(2));
  return [out, accs, parts];
}

// ----------------------------------------------------------------------------
// 8. LA SERIE DES ORDRES (phase B, grille 0.05) et les temoins gaussiens
// ----------------------------------------------------------------------------

function serie_ordres() {
  const out = [];
  const P = (s) => out.push(s);
  P("== LA SERIE DES ORDRES (phase B, grille 0.05, top 1 pourcent de Z^{2j} sur [0,10000] et sur [5000,10000]) ==");
  const n2 = Math.round(10000.0 / H2);
  const vals = new Float64Array(n2 + 1);
  for (let i = 0; i <= n2; i++) vals[i] = valeur_abs(i * H2);
  const sorted = vals.slice();
  sorted.sort((x, y) => y - x);
  const kTop = Math.max(1, Math.floor(n2 / 100));
  const i5000 = Math.round(5000.0 / H2);
  const sub = vals.slice(i5000);
  sub.sort((x, y) => y - x);
  const kTop2 = Math.max(1, Math.floor(sub.length / 100));
  for (let j = 1; j <= KK; j++) {
    const ord = 2 * j;
    let tot = 0.0, top = 0.0, tot2 = 0.0, top2 = 0.0;
    for (let i = 0; i <= n2; i++) tot += Math.pow(vals[i], ord);
    for (let k = 0; k < kTop; k++) top += Math.pow(sorted[k], ord);
    for (let i = 0; i < sub.length; i++) tot2 += Math.pow(sub[i], ord);
    for (let k = 0; k < kTop2; k++) top2 += Math.pow(sub[k], ord);
    P("ordre " + ord + " : top 1 pourcent = " + (100.0 * top / tot).toFixed(2) + " pourcent sur [0,10000], " + (100.0 * top2 / tot2).toFixed(2) + " sur [5000,10000]");
  }
  P("-- temoins gaussiens : part de E[X^{2j}] au-dessus de q99 = 2.3264 --");
  const q = 2.3264;
  const npts = 200000;
  const dx = (9.5 - q) / npts;
  for (let j = 1; j <= KK; j++) {
    const ord = 2 * j;
    let s = 0.0;
    for (let i = 0; i <= npts; i++) {
      const x = q + i * dx;
      const w = (i === 0 || i === npts) ? 3.0 : (i % 2 === 1 ? 4.0 : 2.0);
      s += w * Math.pow(x, ord) * Math.exp(-x * x / 2.0) * dx;
    }
    s /= Math.sqrt(2.0 * Math.PI) * 3.0;
    const EX = Number(fact(ord)) / (Number(2n ** BigInt(j)) * Number(fact(j)));
    P("ordre " + ord + " : E[X^" + ord + "] = " + EX.toExponential(6) + " ; part au-dessus de 2.3264 = " + (100.0 * s / EX).toFixed(2) + " pourcent");
  }
  return out;
}

// ----------------------------------------------------------------------------
// 9. LA CONFRONTATION : KS terme principal, exposant effectif, temoin gaussien exact
// ----------------------------------------------------------------------------

function confrontation(accs, a17, g17) {
  const out = [];
  const P = (s) => out.push(s);
  const lnc = Math.log(g17) + Math.log(a17) - lgamma(KK * KK + 1); // ln(g17*a17/289!)
  P("== LA CONFRONTATION ==");
  P("Keating–Snaith (2000), lue en sa forme publique :");
  P("  I34(T) ~ (g_17/289!) a_17 T ln^289 T,  a_17 = " + a17.toExponential(10) + ",  g_17 = " + g17.toExponential(15));
  P("  ln(g_17*a_17/289!) = " + lnc.toFixed(6) + " ; log10 de la constante = " + (lnc / Math.log(10)).toFixed(6));
  P("-- rapports mesure / terme principal, par etages (en log10) --");
  for (const T of ETAGES) {
    const lnM = lnc + Math.log(T) + KK * KK * Math.log(Math.log(T));
    const L = (Math.log(accs[T]) - lnM) / Math.log(10);
    const e = Math.floor(L);
    const mant = Math.pow(10.0, L - e);
    P("T=" + T.toFixed(0).padStart(6) + " : I34 = " + accs[T].toExponential(6) + " ; log10(KS) = " + (lnM / Math.log(10)).toFixed(3) + " ; rapport = " + mant.toFixed(2) + "e+" + e);
  }
  P("-- exposant effectif d ln I34 / d ln ln T (l'asymptote publique : ln T + 289 en variable) --");
  for (let i = 1; i < ETAGES.length; i++) {
    const T1 = ETAGES[i - 1], T2 = ETAGES[i];
    const expo = (Math.log(accs[T2]) - Math.log(accs[T1])) / (Math.log(Math.log(T2)) - Math.log(Math.log(T1)));
    const cible = Math.log(T2) + KK * KK;
    P("[" + T1.toFixed(0).padStart(5) + " -> " + T2.toFixed(0).padStart(5) + "] : expo " + expo.toFixed(2) + "  contre ln T + 289 = " + cible.toFixed(2) + "  (" + Math.round(100.0 * expo / cible) + " %)");
  }
  const EX34 = fact(ORD) / (2n ** BigInt(KK) * fact(KK));
  P("E[X^34] = " + EX34.toString() + " exact (34!/(2^17 17!)) = " + Number(EX34).toExponential(6));
  return out;
}

// ----------------------------------------------------------------------------

function runSession() {
  const L = [
    "# SESSION 44 — LE MOMENT D'ORDRE TRENTE-QUATRE DE Z : LA TRENTE-QUATRIEME ENERGIE",
    "# Ipsy-Time / recherche-math — 3 decembre 2026, passe hebdomadaire",
    "# Porte en TypeScript depuis session_43_ordre32.py (fetchée du dépôt), KK 16 -> 17.",
    "# Phase A grille 0.02 (500 001 points) ; phase B grille 0.05 (borne memoire de l'environnement).",
    "# Chastete : le compute etablit la presence, jamais l'absence (episode 16).", ""
  ];
  const dk = dokimasia();
  L.push(...dk[0], "");
  const gout = passe_g();
  L.push(...gout[0], "");
  const cr = passe_crible();
  L.push(...cr[0], "");
  const obj = passe_principale();
  L.push(...obj[0], "");
  L.push(...serie_ordres(), "");
  L.push(...confrontation(obj[1], cr[1], gout[1]));
  return L;
}
