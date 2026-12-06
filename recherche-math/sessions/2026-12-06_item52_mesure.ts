// Passe recherche-math item 52 — moment d'ordre 50 de Z (k = 25)
// JavaScript/TypeScript, bibliotheque native seule, entiers natifs (BigInt).
// Grille objet h = 0.05 sur [0, 10000] (200 001 points), [0, 100] en Euler-Maclaurin,
// ]100, 10000] en Riemann-Siegel premiere correction ; serie des 25 ordres sur la meme grille.
// Crible segmente par blocs ; top-k et quantiles par recherche binaire (70 iterations).
// Le compute mesure, il ne prouve pas (episode 16).
// Execution : main() rend le texte complet de la sortie.

function main() {
  var K = 25;
  var TWOK = 50;
  var K2 = K * K;
  var KM1SQ = (K - 1) * (K - 1);
  var H = 0.05;
  var TMAX = 10000.0;
  var ETAGES = [25, 50, 100, 200, 500, 1000, 2000, 5000, 10000];
  var LN10 = Math.log(10.0);
  var out = [];
  function emit(s) { out.push(s); }

  var BERN2 = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330];
  var FACT = [];
  var f = 1;
  for (var i = 0; i < 25; i++) { if (i > 0) f *= i; FACT.push(f); }
  var LNN = [0.0];
  for (var n = 1; n < 128; n++) LNN.push(Math.log(n));

  function fmtE(x, nd) {
    if (x === 0) return "0." + "0".repeat(nd) + "e+00";
    var s = x.toExponential(nd);
    var parts = s.split("e");
    var exp = parseInt(parts[1], 10);
    var sign = exp < 0 ? "-" : "+";
    var es = String(Math.abs(exp));
    while (es.length < 2) es = "0" + es;
    return parts[0] + "e" + sign + es;
  }

  function clgamma(zr, zi) {
    var az = Math.hypot(zr, zi);
    var n = Math.max(0, Math.floor(12 - az) + 1);
    var zzr = zr + n, zzi = zi;
    var mod = Math.hypot(zzr, zzi);
    var lnr = Math.log(mod);
    var lni = Math.atan2(zzi, zzr);
    var rr = (zzr - 0.5) * lnr - zzi * lni - zzr + 0.5 * Math.log(2 * Math.PI);
    var ri = (zzr - 0.5) * lni + zzi * lnr - zzi;
    var d = zzr * zzr + zzi * zzi;
    var zpr = zzr / d, zpi = -zzi / d;
    var z2r = zpr * zpr - zpi * zpi, z2i = 2 * zpr * zpi;
    var pr = zpr, pim = zpi;
    var accr = 0, acci = 0;
    for (var k = 1; k <= 10; k++) {
      var c = BERN2[k - 1] / (2 * k * (2 * k - 1));
      accr += c * pr; acci += c * pim;
      var npr = pr * z2r - pim * z2i;
      var npim = pr * z2i + pim * z2r;
      pr = npr; pim = npim;
    }
    rr += accr; ri += acci;
    for (var j = 0; j < n; j++) {
      rr -= Math.log(Math.hypot(zr + j, zi));
      ri -= Math.atan2(zi, zr + j);
    }
    return [rr, ri];
  }

  function theta(t) {
    var g = clgamma(0.25, 0.5 * t);
    return g[1] - 0.5 * t * Math.log(Math.PI);
  }

  function zeta_em(re, im, N, terms) {
    terms = Math.min(terms, BERN2.length);
    var sr = 0.0, si = 0.0;
    for (var n = 1; n <= N; n++) {
      var ln = n < LNN.length ? LNN[n] : Math.log(n);
      var m = Math.exp(-re * ln);
      var a = -im * ln;
      sr += m * Math.cos(a); si += m * Math.sin(a);
    }
    var lnN = Math.log(N);
    var m1 = Math.exp((1 - re) * lnN), a1 = -im * lnN;
    var numr = m1 * Math.cos(a1), numi = m1 * Math.sin(a1);
    var denr = re - 1, deni = im;
    var dd = denr * denr + deni * deni;
    sr += (numr * denr + numi * deni) / dd;
    si += (numi * denr - numr * deni) / dd;
    var m0 = Math.exp(-re * lnN), a0 = -im * lnN;
    sr -= 0.5 * m0 * Math.cos(a0); si -= 0.5 * m0 * Math.sin(a0);
    for (var k = 1; k <= terms; k++) {
      var b = BERN2[k - 1] / FACT[2 * k];
      var rr = 1.0, ri = 0.0;
      for (var j = 0; j < 2 * k - 1; j++) {
        var xr = re + j, xi = im;
        var nr = rr * xr - ri * xi;
        var ni = rr * xi + ri * xr;
        rr = nr; ri = ni;
      }
      var e = -re - 2 * k + 1;
      var mm = Math.exp(e * lnN), aa = -im * lnN;
      var tr = mm * Math.cos(aa), ti = mm * Math.sin(aa);
      sr += b * (rr * tr - ri * ti);
      si += b * (rr * ti + ri * tr);
    }
    return [sr, si];
  }

  function z_rs(t) {
    var th = theta(t);
    var u = t / (2 * Math.PI);
    var N = Math.floor(Math.sqrt(u));
    var fr = Math.sqrt(u) - N;
    var s = 0.0;
    for (var n = 1; n <= N; n++) {
      s += Math.cos(th - t * (n < LNN.length ? LNN[n] : Math.log(n))) / Math.sqrt(n);
    }
    var z = 2.0 * s;
    var psi = Math.cos(2 * Math.PI * (fr * fr - fr - 1.0 / 16.0)) / Math.cos(2 * Math.PI * fr);
    z += ((N - 1) % 2 === 0 ? 1 : -1) * Math.pow(u, -0.25) * psi;
    return z;
  }

  function z_em(t) {
    var th = theta(t);
    var N = Math.floor(t / 2) + 20;
    var z = zeta_em(0.5, t, N, 10);
    return Math.cos(th) * z[0] - Math.sin(th) * z[1];
  }

  function zfun(t) {
    return t <= 100.0 ? z_em(t) : z_rs(t);
  }

  function trapz(vals, n, h) {
    var s = 0.5 * (vals[0] + vals[n - 1]);
    for (var i = 1; i < n - 1; i++) s += vals[i];
    return s * h;
  }

  // somme des k plus grandes valeurs de vals[0..n) et seuil (k-ieme), par recherche binaire
  function topk(vals, n, k) {
    var hi = 0.0;
    for (var i = 0; i < n; i++) if (vals[i] > hi) hi = vals[i];
    var lo = 0.0;
    for (var it = 0; it < 70; it++) {
      var mid = 0.5 * (lo + hi);
      var c = 0;
      for (var i = 0; i < n; i++) if (vals[i] > mid) c++;
      if (c >= k) lo = mid; else hi = mid;
    }
    var th = lo;
    var c = 0, s = 0.0;
    for (var i = 0; i < n; i++) { var v = vals[i]; if (v > th) { c++; s += v; } }
    return [s + (k - c) * th, th];
  }

  function quantile(vals, n, rank) {
    var hi = 0.0;
    for (var i = 0; i < n; i++) { var a = Math.abs(vals[i]); if (a > hi) hi = a; }
    var lo = 0.0;
    for (var it = 0; it < 70; it++) {
      var mid = 0.5 * (lo + hi);
      var c = 0;
      for (var i = 0; i < n; i++) if (Math.abs(vals[i]) > mid) c++;
      if (c >= rank) lo = mid; else hi = mid;
    }
    return lo;
  }

  function utf8(s) {
    var b = [];
    for (var ch of s) {
      var c = ch.codePointAt(0);
      if (c < 0x80) b.push(c);
      else if (c < 0x800) b.push(0xC0 | (c >> 6), 0x80 | (c & 63));
      else if (c < 0x10000) b.push(0xE0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
      else b.push(0xF0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    }
    return b;
  }

  function fnv1a(bytes) {
    var h = 0x811c9dc5;
    for (var i = 0; i < bytes.length; i++) h = Math.imul(h ^ bytes[i], 0x01000193) >>> 0;
    return ("0000000" + h.toString(16)).slice(-8);
  }

  var SHIFTS = [7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
  var KT = [];
  for (var i = 0; i < 64; i++) KT.push(Math.floor(Math.abs(Math.sin(i + 1)) * 4294967296) >>> 0);
  function md5(bytes) {
    var bitLen = bytes.length * 8;
    var msg = bytes.slice();
    msg.push(0x80);
    while (msg.length % 64 !== 56) msg.push(0);
    var lo = bitLen >>> 0, hi = Math.floor(bitLen / 4294967296);
    for (var i = 0; i < 4; i++) msg.push((lo >>> (8 * i)) & 0xff);
    for (var i = 0; i < 4; i++) msg.push((hi >>> (8 * i)) & 0xff);
    var a0 = 0x67452301, b0 = 0xefcdab89, c0 = 0x98badcfe, d0 = 0x10325476;
    for (var off = 0; off < msg.length; off += 64) {
      var M = [];
      for (var i = 0; i < 16; i++) M.push((msg[off+4*i] | (msg[off+4*i+1] << 8) | (msg[off+4*i+2] << 16) | (msg[off+4*i+3] << 24)) >>> 0);
      var A = a0, B = b0, C = c0, D = d0;
      for (var i = 0; i < 64; i++) {
        var F, g;
        if (i < 16) { F = (B & C) | (~B & D); g = i; }
        else if (i < 32) { F = (D & B) | (~D & C); g = (5 * i + 1) % 16; }
        else if (i < 48) { F = B ^ C ^ D; g = (3 * i + 5) % 16; }
        else { F = C ^ (B | ~D); g = (7 * i) % 16; }
        F = (F + A + KT[i] + M[g]) | 0;
        A = D; D = C; C = B;
        B = (B + ((F << SHIFTS[i]) | (F >>> (32 - SHIFTS[i])))) | 0;
      }
      a0 = (a0 + A) | 0; b0 = (b0 + B) | 0; c0 = (c0 + C) | 0; d0 = (d0 + D) | 0;
    }
    function wh(x) { var s = ""; for (var i = 0; i < 4; i++) s += ("0" + ((x >>> (8 * i)) & 0xff).toString(16)).slice(-2); return s; }
    return wh(a0) + wh(b0) + wh(c0) + wh(d0);
  }

  var LANCZOS = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
  function lgamma(z) {
    if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lgamma(1 - z);
    z -= 1;
    var x = LANCZOS[0];
    for (var i = 1; i < 9; i++) x += LANCZOS[i] / (z + i);
    var t = z + 7.5;
    return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
  }

  function factBig(n) { var r = 1n; for (var i = 2n; i <= n; i++) r *= i; return r; }
  function GBig(n) { var g = 1n; for (var j = 1n; j < n; j++) g *= factBig(j); return g; }
  // g_k = (k^2)! * G_Barnes(k+1)^2 / G_Barnes(2k+1) = fact(k^2) * GBig(k)^2 / GBig(2k)
  function gk_exact(k) {
    var num = factBig(BigInt(k * k)) * GBig(BigInt(k)) * GBig(BigInt(k));
    var den = GBig(BigInt(2 * k));
    if (num % den !== 0n) throw new Error("non divisible");
    return num / den;
  }
  function lnBig(x) {
    var s = x.toString();
    var mant = Number(s.substring(0, 15)) / 1e14;
    return Math.log(mant) + (s.length - 1) * LN10;
  }
  function comb(n, r) {
    if (r < 0 || r > n) return 0;
    r = Math.min(r, n - r);
    var c = 1;
    for (var i = 0; i < r; i++) c = c * (n - i) / (i + 1);
    return Math.round(c);
  }
  function lnG_lgamma(n) { var s = 0; for (var j = 1; j < n - 1; j++) s += lgamma(j + 1); return s; }
  function lnG_sumlog(n) { var s = 0; for (var k = 1; k < n - 1; k++) s += (n - 1 - k) * Math.log(k); return s; }
  function dfactBig(m) { var r = 1n; for (var i = m; i >= 1n; i -= 2n) r *= i; return r; }

  // ---------- dokimasia de l'instrument ----------
  var zeta_half = zeta_em(0.5, 0.0, 20, 10)[0];
  var zeta_2 = zeta_em(2.0, 0.0, 21, 10)[0];
  emit("zeta(0.5) EM = " + zeta_half.toFixed(16) + " (public -1.4603545088095868129)");
  emit("zeta(2)   EM = " + zeta_2.toFixed(16) + " (pi^2/6 = " + (Math.PI * Math.PI / 6).toFixed(16) + ")");

  var lo = 14.0, hi = 14.3;
  for (var it = 0; it < 80; it++) {
    var mid = 0.5 * (lo + hi);
    if (zfun(lo) * zfun(mid) <= 0) hi = mid; else lo = mid;
  }
  var gamma1 = 0.5 * (lo + hi);
  emit("gamma_1 = " + gamma1.toFixed(15) + " (public 14.134725141734693790)");
  emit("theta(gamma_1)/pi = " + (theta(gamma1) / Math.PI).toFixed(16) + " (public -0.5502528294686908)");

  var z_em_hi = zeta_em(0.5, 10000.0, 5020, 12);
  var th10k = theta(10000.0);
  var Z_em_10k = Math.cos(th10k) * z_em_hi[0] - Math.sin(th10k) * z_em_hi[1];
  var Z_rs_10k = z_rs(10000.0);
  var rel = Math.abs(Z_em_10k - Z_rs_10k) / Math.abs(Z_rs_10k);
  emit("EM(N=5020,K=12) vs RS1 a t=10000 : " + Z_em_10k.toFixed(12) + " contre " + Z_rs_10k.toFixed(12) + ", ecart relatif " + fmtE(rel, 3));

  var diffs = [];
  var t = 100.0;
  while (t <= 160.0 + 1e-9) { diffs.push(Math.abs(z_rs(t) - z_em(t))); t += 0.02; }
  var rms = Math.sqrt(diffs.reduce(function(a, d) { return a + d * d; }, 0) / diffs.length);
  emit("jonction [100,160] RS1/EM : rms " + fmtE(rms, 3) + " max " + fmtE(Math.max.apply(null, diffs), 3) + " sur " + diffs.length + " points");
  var pts = [200.3, 500.7, 2000.2, 5000.5, 9999.9];
  for (var pi = 0; pi < pts.length; pi++) emit("  ecart RS1/EM a t=" + pts[pi] + " : " + fmtE(Math.abs(z_rs(pts[pi]) - z_em(pts[pi])), 3));

  var tri = [];
  for (var k = 1; k <= 6; k++) tri.push(gk_exact(k).toString());
  emit("triangle g_1..g_6 exacts : " + tri.join(", "));

  // ---------- g_25 ----------
  var g25 = gk_exact(K);
  var ln_g25_exact = lnBig(g25);
  var digits = g25.toString().length;
  var mant = Math.exp(ln_g25_exact - (digits - 1) * LN10);
  emit("g_25 = 625! G(26)^2/G(51) = entier de " + digits + " chiffres = " + mant.toFixed(6) + "e" + (digits - 1));
  var ln_g25_lg = lgamma(K2 + 1) + 2 * lnG_lgamma(K + 1) - lnG_lgamma(2 * K + 1);
  var ln_g25_sl = lgamma(K2 + 1) + 2 * lnG_sumlog(K + 1) - lnG_sumlog(2 * K + 1);
  emit("ln g_25 exact " + ln_g25_exact.toFixed(13) + " ; voie lgamma " + ln_g25_lg.toFixed(13) + " (ecart " + fmtE(Math.abs(ln_g25_exact - ln_g25_lg), 2) + ") ; voie somme-log " + ln_g25_sl.toFixed(13) + " (ecart " + fmtE(Math.abs(ln_g25_exact - ln_g25_sl), 2) + ")");
  emit("ln(625!) = " + lgamma(K2 + 1).toFixed(13));

  // ---------- P_25 ----------
  var P = [];
  for (var j = 0; j < K; j++) P.push(comb(K - 1, j) * comb(K - 1, j));
  var pal = true;
  for (var j = 0; j < K; j++) if (P[j] !== P[K - 1 - j]) pal = false;
  emit("P_25 palindrome de degre " + (K - 1) + " : " + pal + " ; P_25[1] = " + P[1] + " = (k-1)^2 ; P_25 = [" + P.join(", ") + "]");

  function local_direct(p, R) {
    var x = 1.0 / p;
    var d = 1, s = 1.0;
    for (var r = 1; r <= R; r++) {
      d = d * (K + r - 1) / r;
      var term = d * d * Math.pow(x, r);
      s += term;
      if (term < 1e-18) break;
    }
    return Math.pow(1 - x, K2) * s;
  }
  function local_ferme(p) {
    var x = 1.0 / p;
    var acc = 0.0;
    for (var j = K - 1; j >= 0; j--) acc = acc * x + P[j];
    return Math.pow(1 - x, KM1SQ) * acc;
  }

  // ---------- crible segmente + ln a_25 en un seul passage ----------
  var X = 10000000;
  var BLOCK = 250000;
  var LIM = 3163;
  var baseSieve = new Uint8Array(LIM + 1).fill(1);
  baseSieve[0] = 0; baseSieve[1] = 0;
  for (var i = 2; i * i <= LIM; i++) if (baseSieve[i]) { for (var j = i * i; j <= LIM; j += i) baseSieve[j] = 0; }
  var basePrimes = [];
  for (var i = 2; i <= LIM; i++) if (baseSieve[i]) basePrimes.push(i);

  var ncount = 0, ln_a_brut = 0.0, tail_min = Infinity, tail_max = -Infinity, pMax = 0;
  var first8 = [];
  var n2 = 0, ln_a2 = 0.0;
  var blk = new Uint8Array(BLOCK);
  for (var bstart = 2; bstart <= X; bstart += BLOCK) {
    var bend = Math.min(X, bstart + BLOCK - 1);
    var len = bend - bstart + 1;
    blk.fill(1);
    for (var bi = 0; bi < basePrimes.length; bi++) {
      var p = basePrimes[bi];
      var start = Math.max(p * p, Math.ceil(bstart / p) * p);
      for (var m = start; m <= bend; m += p) blk[m - bstart] = 0;
    }
    for (var m2 = 0; m2 < len; m2++) {
      if (!blk[m2]) continue;
      var pv = bstart + m2;
      ncount++; pMax = pv;
      if (first8.length < 8) first8.push(pv);
      var x = 1.0 / pv;
      var la = KM1SQ * Math.log(1 - x);
      var acc = 0.0;
      for (var j = K - 1; j >= 0; j--) acc = acc * x + P[j];
      var lv = la + Math.log(acc);
      ln_a_brut += lv;
      if (pv > 1000000) { var v = lv * pv * pv; if (v < tail_min) tail_min = v; if (v > tail_max) tail_max = v; }
      if (pv <= 1000000) { n2++; ln_a2 += lv; }
    }
  }
  blk = null; baseSieve = null; basePrimes = null;
  emit("crible : " + ncount + " premiers sous 10^7 (pMax = " + pMax + ")");

  var worst = 0.0;
  for (var pi = 0; pi < 8; pi++) {
    var p = first8[pi];
    var a = local_direct(p, 400);
    var bb = local_ferme(p);
    worst = Math.max(worst, Math.abs(a - bb) / Math.abs(bb));
  }
  emit("forme locale (1-1/p)^" + KM1SQ + " P_25(1/p) contre serie directe, 8 premiers premiers, ecart relatif max " + fmtE(worst, 2));

  var C = K2 * KM1SQ / 4;
  var ln_corr = -C / (X * Math.log(X));
  var corr = Math.exp(ln_corr);
  var ln_a25 = ln_a_brut + ln_corr;
  emit("ln(local_p)*p^2 sur p > 10^6 : de " + tail_min.toFixed(2) + " a " + tail_max.toFixed(2) + " contre l'attendu " + (-C).toFixed(0) + " = k^2(k-1)^2/4");
  emit("ln a_25 brut " + ln_a_brut.toFixed(9) + " a 10^7 ; correction de queue exp(-" + C + "/(x ln x)) = " + corr.toFixed(12) + " a x=10^7");
  emit("ln a_25 = " + ln_a25.toFixed(10) + ", soit a_25 = 10^" + (ln_a25 / LN10).toFixed(6) + " (sous le flotteur, tenu en log)");

  var X2 = 1000000;
  var ln_corr2 = -C / (X2 * Math.log(X2));
  var ln_a25_b = ln_a2 + ln_corr2;
  emit("recoupement : " + n2 + " premiers sous 10^6, ln a_25 = " + ln_a25_b.toFixed(10) + ", ecart " + fmtE(Math.abs(ln_a25 - ln_a25_b), 2) + " en log");

  var ln_g_a_fact = ln_g25_lg + ln_a25 - lgamma(K2 + 1);
  emit("ln(g_25 a_25 / 625!) = " + ln_g_a_fact.toFixed(10) + ", log10 = " + (ln_g_a_fact / LN10).toFixed(13));

  // ---------- grille objet h = 0.05 ----------
  var NPTS = Math.floor(TMAX / H) + 1;
  var zs = new Float64Array(NPTS);
  var etage_idx = [];
  for (var ei = 0; ei < ETAGES.length; ei++) etage_idx.push(Math.floor(ETAGES[ei] / H) + 1);
  function NofT(T) { return T / (2 * Math.PI) * Math.log(T / (2 * Math.PI)) - T / (2 * Math.PI) + 7.0 / 8.0; }

  var I2 = {}, zeros = {};
  var crossings = [];
  var run2 = 0.0;
  var amax = 0.0, iaz = 0;
  var prev = 0.0, ei2 = 0;
  for (var i = 0; i < NPTS; i++) {
    var z = zfun(i * H);
    zs[i] = z;
    run2 += z * z;
    var az = Math.abs(z);
    if (az > amax) { amax = az; iaz = i; }
    if (i > 0 && z !== 0.0 && ((z > 0) !== (prev > 0))) crossings.push(i * H);
    prev = z;
    while (ei2 < ETAGES.length && i === etage_idx[ei2] - 1) {
      var n = etage_idx[ei2];
      I2[ETAGES[ei2]] = (run2 - 0.5 * (zs[0] * zs[0] + zs[n - 1] * zs[n - 1])) * H;
      ei2++;
    }
  }
  var clusterEnd = [];
  var lastc = -1e9;
  for (var ci = 0; ci < crossings.length; ci++) {
    var c = crossings[ci];
    if (c - lastc < 0.05) { clusterEnd[clusterEnd.length - 1] = c; } else { clusterEnd.push(c); }
    lastc = c;
  }
  crossings = null;
  for (var e = 0; e < ETAGES.length; e++) {
    var T = ETAGES[e], cnt = 0;
    for (var ci = 0; ci < clusterEnd.length; ci++) { if (clusterEnd[ci] <= T + 1e-9) cnt++; else break; }
    zeros[T] = cnt;
  }
  var zstar99 = quantile(zs, NPTS, Math.floor(0.01 * NPTS));
  emit("max |Z| = " + amax.toFixed(6) + " a t = " + (iaz * H).toFixed(2) + " ; p99 global z* = " + zstar99.toFixed(7));

  // z^2 conserve, serie des ordres en un seul passage, puis z^50 en place
  var z2s = new Float64Array(NPTS);
  var sums = new Float64Array(K + 1);
  var firsts = new Float64Array(K + 1);
  var lasts = new Float64Array(K + 1);
  for (var i = 0; i < NPTS; i++) {
    var w = zs[i] * zs[i];
    z2s[i] = w;
    var cur = w;
    for (var j = 1; j <= K; j++) { sums[j] += cur; if (i === 0) firsts[j] = cur; if (i === NPTS - 1) lasts[j] = cur; cur = cur * w; }
  }
  var I_serie = {};
  for (var j = 1; j <= K; j++) I_serie[j] = (sums[j] - 0.5 * (firsts[j] + lasts[j])) * H;
  sums = null; firsts = null; lasts = null;
  for (var i = 0; i < NPTS; i++) {
    var w = zs[i] * zs[i];
    var v = w;
    for (var j = 2; j <= K; j++) v = v * w;
    zs[i] = v;
  }

  emit("etages objet h=0.05 (apres x h) :");
  var I50 = {}, conc = {}, seuil = {};
  for (var e = 0; e < ETAGES.length; e++) {
    var T = ETAGES[e], n = etage_idx[e];
    var i50 = trapz(zs, n, H);
    I50[T] = i50;
    var k1 = Math.max(1, Math.floor(0.01 * n));
    var tk = topk(zs, n, k1);
    conc[T] = tk[0] * H / i50 * 100.0;
    seuil[T] = Math.pow(tk[1], 1.0 / TWOK);
    emit("  T=" + T + " : I_50 = " + fmtE(i50, 10) + ", I_2 = " + I2[T].toFixed(4) + ", zeros = " + zeros[T] + " contre N(T) = " + NofT(T).toFixed(4) + ", top1% = " + conc[T].toFixed(8) + " % (seuil |Z| >= " + seuil[T].toFixed(4) + ")");
  }

  function I50_grid(h, T) {
    var n = Math.floor(T / h) + 1;
    var vals = new Float64Array(n);
    for (var i = 0; i < n; i++) {
      var z = zfun(i * h);
      var w = z * z;
      var v = w;
      for (var j = 2; j <= K; j++) v = v * w;
      vals[i] = v;
    }
    var r = trapz(vals, n, h);
    vals = null;
    return r;
  }
  var i50_005 = I50[100];
  var i50_01 = I50_grid(0.1, 100.0);
  var i50_025 = I50_grid(0.25, 100.0);
  emit("convergence a T=100 : I_50 h=0.05 " + fmtE(i50_005, 10) + ", h=0.1 " + fmtE(i50_01, 10) + " (rel " + fmtE(Math.abs(i50_01 - i50_005) / i50_005, 2) + "), h=0.25 " + fmtE(i50_025, 10) + " (rel " + fmtE(Math.abs(i50_025 - i50_005) / i50_005, 2) + ")");

  emit("serie des ordres sur la meme grille h=0.05, T=10000, avec top1% pour les ordres 2, 48, 50 :");
  var k1s = Math.max(1, Math.floor(0.01 * NPTS));
  for (var j = 1; j <= K; j++) {
    var line = "  I_" + (2 * j) + " = " + fmtE(I_serie[j], 6);
    if (j === 1 || j === K - 1 || j === K) {
      var arr = new Float64Array(NPTS);
      for (var i = 0; i < NPTS; i++) arr[i] = Math.pow(z2s[i], j);
      var tk = topk(arr, NPTS, k1s);
      line += ", top1% = " + (tk[0] * H / I_serie[j] * 100.0).toFixed(2) + " %";
      arr = null;
    }
    emit(line);
  }
  zs = null; z2s = null;
  emit("recoupement I_50 : etage T=10000 " + fmtE(I50[TMAX], 10) + " contre serie ordre 50 " + fmtE(I_serie[K], 10) + ", ecart relatif " + fmtE(Math.abs(I_serie[K] - I50[TMAX]) / I50[TMAX], 2));
  emit("recoupement I_2 : serie " + I_serie[1].toFixed(4) + " contre etage h=0.05 " + I2[TMAX].toFixed(4));
  emit("recoupement I_48 : " + fmtE(I_serie[K - 1], 10) + " contre la passe 51 (1,4713633235e58), ecart relatif " + fmtE(Math.abs(I_serie[K - 1] - 1.4713633235e58) / 1.4713633235e58, 2));
  emit("recoupement I_46 : " + fmtE(I_serie[K - 2], 10) + " contre la passe 50 (5,7054423282e55), ecart relatif " + fmtE(Math.abs(I_serie[K - 2] - 5.7054423282e55) / 5.7054423282e55, 2));

  // ---------- temoin gaussien (deux queues) ----------
  var zstar = 2.5758293035489004;
  function gauss_top_share(j) {
    var a = zstar, b = zstar + 20.0, n = 4000, hstep = (b - a) / n;
    var s = 0.0;
    for (var i = 0; i <= n; i++) {
      var x = a + i * hstep;
      var w = (i === 0 || i === n) ? 1 : (i % 2 === 1 ? 4 : 2);
      s += w * Math.pow(x, 2 * j) * Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
    }
    var num = 2.0 * s * hstep / 3.0;
    var den = dfactBig(BigInt(2 * j - 1));
    return [num / Number(den) * 100.0, den];
  }
  emit("temoin gaussien deux queues (z* = 2.5758293035489004) :");
  var gj = [1, 2, K];
  for (var gi = 0; gi < gj.length; gi++) {
    var r = gauss_top_share(gj[gi]);
    emit("  ordre " + (2 * gj[gi]) + " : top1% = " + r[0].toFixed(2) + " %, E[X^" + (2 * gj[gi]) + "] = " + r[1].toString() + " exact");
  }
  emit("E[X^50] = 49!! = " + dfactBig(49n).toString() + " exact");

  // ---------- rapports mesure / Keating-Snaith ----------
  emit("rapports mesuré/KS en log10 et marche des exposants :");
  var log10_rap = [];
  for (var e = 0; e < ETAGES.length; e++) {
    var T = ETAGES[e];
    var ln_main = ln_g_a_fact + Math.log(T) + K2 * Math.log(Math.log(T));
    log10_rap.push((Math.log(I50[T]) - ln_main) / LN10);
  }
  emit("  log10(I/KS) : " + log10_rap.map(function(v) { return v.toFixed(2); }).join(", "));
  var exp_marche = [];
  for (var e = 0; e < ETAGES.length - 1; e++) {
    var a = ETAGES[e], b = ETAGES[e + 1];
    exp_marche.push(Math.log(I50[b] / I50[a]) / Math.log(Math.log(b) / Math.log(a)));
  }
  emit("  marche des exposants : " + exp_marche.map(function(v) { return v.toFixed(2); }).join(", "));
  var eff = exp_marche[exp_marche.length - 1];
  emit("  exposant effectif au sommet " + eff.toFixed(2) + " contre ln T + 625 = " + (Math.log(TMAX) + K2).toFixed(6) + " (" + (eff / (Math.log(TMAX) + K2) * 100).toFixed(1) + " %)");

  // ---------- empreintes ----------
  var pre = out.join("\n") + "\n";
  var fnv = fnv1a(utf8(pre));
  emit("empreinte FNV-1a 32 bits de la sortie (hors ligne d'empreinte) : " + fnv);
  emit("lignes : " + out.length + ", octets utf-8 : " + utf8(pre).length);
  var text = out.join("\n") + "\n";
  var md5v = md5(utf8(text));
  emit("md5 du fichier de sortie : " + md5v);

  return { text: text, fnv: fnv, md5: md5v, lignes: out.length, octetsPre: utf8(pre).length, octetsFinal: utf8(text).length,
    selftest_md5: md5(utf8("abc")) === "900150983cd24fb0d6963f7d28e17f72",
    selftest_lgamma: Math.abs(lgamma(0.5) - 0.5723649429247001) < 1e-12 };
}
