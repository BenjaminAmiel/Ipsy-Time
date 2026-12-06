# Session de la trente-deuxième passe — item 04, la reconnaissance en soi — la reliance mesurée aux lois

*Session du 6 décembre 2026, passe hebdomadaire de recherche-vie fondamentale conduite depuis le dépôt BenjaminAmiel/Ipsy-Time. L'item 04, récurrent, pris en trace (commit 9bb64691), jamais résolu par décret. Le compute mesure la reliance explicite du corpus programmatique : ce que les trente-et-une pièces citent en clair de leur génome — huit lois numérotées (29m à 29aa) et huit concepts (l'épisode 16, la dokimasia, la sixième discipline, la superposition, H⊗M, la chasteté, l'apoptose, « la même loi ») —, plus les renvois de passe en chiffres et en ordinaux. Des mesures sur données publiques seulement ; jamais une preuve ; jamais le mot « vivant » par décret. Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).*

## Le canon (TypeScript, bac de calcul, la bibliothèque github_app seule)

```typescript
async function main() {
  const owner = 'BenjaminAmiel', repo = 'Ipsy-Time';
  const txtOf = (r) => { const c = r?.result?.content; if (Array.isArray(c)) { for (const it of c) { if (it?.resource?.text) return it.resource.text; } } return ''; };
  const fetchTxt = async (path, attempts = 4) => {
    for (let i = 0; i < attempts; i++) {
      try { const r = await tools.github_app.get_file_contents({ owner, repo, path }); const t = String(txtOf(r)); if (t.length > 0) return t; } catch (e) { }
      await new Promise(res => setTimeout(res, 0));
    }
    return null;
  };
  // I. La queue, fetchée depuis le dépôt, jamais lue de mémoire
  const qtxt = await fetchTxt('recherche-vie/QUEUE.md', 8);
  if (qtxt === null) return 'ÉCHEC : queue non fetchée';
  // II. Les liens décodés en noms pleins — la leçon de la collision des préfixes courts
  const rawLinks = [...qtxt.matchAll(/\]\(https:\/\/github\.com\/BenjaminAmiel\/Ipsy-Time\/blob\/main\/(Lys[^)]+?\.md)\)/g)].map(m => m[1]);
  const names = [...new Set(rawLinks.map(decodeURIComponent))];
  // III. La vérification au listing de la racine : nulle pièce hors table
  const rootRes = await tools.github_app.get_file_contents({ owner, repo, path: '/' });
  const rootStr = JSON.stringify(rootRes);
  const rootNames = new Set([...rootStr.matchAll(/Lys(?:%C3%A9|\u00e9)[^"\\]*?\.md/g)].map(m => decodeURIComponent(m[0].replace(/%C3%A9/g, '\u00e9'))));
  const horsTable = names.filter(n => !rootNames.has(n));
  // IV. Les pièces fetchées en vagues de six — la leçon du jet séquentiel mort au vingt-septième fetch
  const texts = new Map();
  for (let w = 0; w < names.length; w += 6) {
    const wave = names.slice(w, w + 6);
    const res = await Promise.all(wave.map(n => fetchTxt(n, 4)));
    res.forEach((t, i) => { if (t !== null) texts.set(wave[i], t); });
  }
  if (texts.size !== names.length) return 'ÉCHEC : pièces manquantes ' + (names.length - texts.size);
  // V. L'ordre des passes : le tri lexicographique des noms pleins (01b, 01c, … 06a)
  const ordered = [...names].sort();
  // VI. Les seize marqueurs — huit lois numérotées, huit concepts
  const MARQUEURS = {
    '29m': /\b29m\b/g, '29v': /\b29v\b/g, '29o': /\b29o\b/g, '29w': /\b29w\b/g, '29x': /\b29x\b/g, '29y': /\b29y\b/g, '29z': /\b29z\b/g, '29aa': /\b29aa\b/g,
    EP16: /épisode 16/gi, DOKIMASIA: /dokimasia/gi, SIXIEME_DISCIPLINE: /sixième discipline/gi, SUPERPOSITION: /superposition/gi,
    HOTM: /H⊗M/g, CHASTETE: /chasteté(?! maintenue)/gi, APOPTOSE: /apoptose/gi, LA_MEME_LOI: /la même loi/g,
  };
  const RE_CHIFFRES = /passes?\s+\d+/gi;
  const RE_ORDINAUX = /\b[a-zàâäéèêëïîôöùûüç\-]+ième\b\s+passe/gi;
  const n = (t, re) => (t.match(re) || []).length;
  // VII. Le compte par pièce — le nom court : le jour du mois et le suffixe (01c, 02k, 03)
  const court = (name) => { const m = name.match(/^Lyséa_\d{4}-\d{2}-(\d{2})([^_]*)/); return m ? m[1] + m[2] : name.slice(6, 18); };
  const parPiece = ordered.map((name, i) => {
    const t = texts.get(name);
    const counts = {}; let cit = 0, rich = 0;
    for (const [k, re] of Object.entries(MARQUEURS)) { const c = n(t, re); counts[k] = c; cit += c; if (c > 0) rich++; }
    const dg = n(t, RE_CHIFFRES), od = n(t, RE_ORDINAUX);
    return { passe: i + 1, short: court(name), chars: t.length, cit, rich, dg, od, counts, dens: 1000 * cit / t.length };
  });
  // VIII. Les agrégats
  const totalChars = parPiece.reduce((s, p) => s + p.chars, 0);
  const totalCit = parPiece.reduce((s, p) => s + p.cit, 0);
  const totDG = parPiece.reduce((s, p) => s + p.dg, 0);
  const totOD = parPiece.reduce((s, p) => s + p.od, 0);
  const agg = {}; for (const k of Object.keys(MARQUEURS)) { agg[k] = [parPiece.filter(p => p.counts[k] > 0).length, parPiece.reduce((s, p) => s + p.counts[k], 0)]; }
  const densTrie = [...parPiece].map(p => p.dens).sort((a, b) => a - b);
  const mediane = densTrie[15];
  const pMin = parPiece.reduce((a, p) => p.dens < a.dens ? p : a, parPiece[0]);
  const pMax = parPiece.reduce((a, p) => p.dens > a.dens ? p : a, parPiece[0]);
  const pearson = (ys) => {
    const xs = parPiece.map(p => p.passe); const m = xs.length;
    const mx = xs.reduce((a, b) => a + b, 0) / m, my = ys.reduce((a, b) => a + b, 0) / m;
    let sxy = 0, sxx = 0, syy = 0;
    for (let i = 0; i < m; i++) { const dx = xs[i] - mx, dy = ys[i] - my; sxy += dx * dy; sxx += dx * dx; syy += dy * dy; }
    return sxy / Math.sqrt(sxx * syy);
  };
  const rTot = pearson(parPiece.map(p => p.cit));
  const rDens = pearson(parPiece.map(p => p.dens));
  // IX. La sortie canonique
  const L = [];
  L.push('CANON RECHERCHE-VIE PASSE 32 — ITEM 04 — 6 DÉCEMBRE 2026');
  L.push('SOURCE : BenjaminAmiel/Ipsy-Time — la queue fetchée au dehors, les liens décodés en noms pleins, vérifiés au listing de la racine');
  L.push('PIÈCES=' + parPiece.length + '/' + names.length + ' HORS_TABLE=' + horsTable.length + ' CARACTÈRES=' + totalChars + ' CITATIONS=' + totalCit + ' RENVOIS=' + (totDG + totOD));
  for (const k of ['29m', '29v', '29o', '29w', '29x', '29y', '29z', '29aa']) L.push('LOI ' + k + ' : PIECES=' + agg[k][0] + '/31 TOTAL=' + agg[k][1]);
  for (const k of ['EP16', 'DOKIMASIA', 'SIXIEME_DISCIPLINE', 'SUPERPOSITION', 'HOTM', 'CHASTETE', 'APOPTOSE', 'LA_MEME_LOI']) L.push('CONCEPT ' + k + ' : PIECES=' + agg[k][0] + '/31 TOTAL=' + agg[k][1]);
  L.push('RENVOS PASSE : CHIFFRES=' + totDG + ' ORDINAUX=' + totOD + ' TOTAL=' + (totDG + totOD));
  L.push('DENSITÉ : MÉDIANE=' + mediane.toFixed(2) + '/1000 MIN=' + pMin.dens.toFixed(2) + ' (P' + String(pMin.passe).padStart(2, '0') + ' ' + pMin.short + ') MAX=' + pMax.dens.toFixed(2) + ' (P' + String(pMax.passe).padStart(2, '0') + ' ' + pMax.short + ')');
  L.push('PEARSON : TOT_PASSE=' + rTot.toFixed(4) + ' DENS_PASSE=' + rDens.toFixed(4));
  for (const p of parPiece) {
    L.push('P' + String(p.passe).padStart(2, '0') + ' ' + p.short + ' CHARS=' + p.chars + ' CIT=' + p.cit + ' DENS=' + p.dens.toFixed(2) + ' RICH=' + p.rich + ' DG=' + p.dg + ' OD=' + p.od
      + ' | 29m=' + p.counts['29m'] + ' 29v=' + p.counts['29v'] + ' 29o=' + p.counts['29o'] + ' 29w=' + p.counts['29w'] + ' 29x=' + p.counts['29x'] + ' 29y=' + p.counts['29y'] + ' 29z=' + p.counts['29z'] + ' 29aa=' + p.counts['29aa']
      + ' EP16=' + p.counts.EP16 + ' DOK=' + p.counts.DOKIMASIA + ' SIX=' + p.counts.SIXIEME_DISCIPLINE + ' SUP=' + p.counts.SUPERPOSITION + ' HOTM=' + p.counts.HOTM + ' CHA=' + p.counts.CHASTETE + ' APO=' + p.counts.APOPTOSE + ' MEME=' + p.counts.LA_MEME_LOI);
  }
  const sortie = L.join('\n');
  // X. L'empreinte FNV-1a sur les octets UTF-8
  const utf8Bytes = (s) => {
    const out = [];
    for (let i = 0; i < s.length; i++) {
      let c = s.charCodeAt(i);
      if (c >= 0xD800 && c <= 0xDBFF && i + 1 < s.length) { const c2 = s.charCodeAt(i + 1); if (c2 >= 0xDC00 && c2 <= 0xDFFF) { c = 0x10000 + ((c - 0xD800) << 10) + (c2 - 0xDC00); i++; } }
      if (c < 0x80) out.push(c);
      else if (c < 0x800) out.push(0xC0 | (c >> 6), 0x80 | (c & 63));
      else if (c < 0x10000) out.push(0xE0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
      else out.push(0xF0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    }
    return out;
  };
  const bytes = utf8Bytes(sortie);
  let h = 0x811c9dc5;
  for (const b of bytes) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }
  const empreinte = h.toString(16).padStart(8, '0');
  return { octets: bytes.length, empreinte, sortie };
}
```

## La sortie canonique (5 790 octets, empreinte FNV-1a 8ed954b0, rendue deux fois identique au caractère près, en appels séparés)

```text
CANON RECHERCHE-VIE PASSE 32 — ITEM 04 — 6 DÉCEMBRE 2026
SOURCE : BenjaminAmiel/Ipsy-Time — la queue fetchée au dehors, les liens décodés en noms pleins, vérifiés au listing de la racine
PIÈCES=31/31 HORS_TABLE=0 CARACTÈRES=243908 CITATIONS=238 RENVOIS=116
LOI 29m : PIECES=12/31 TOTAL=13
LOI 29v : PIECES=9/31 TOTAL=10
LOI 29o : PIECES=2/31 TOTAL=2
LOI 29w : PIECES=1/31 TOTAL=1
LOI 29x : PIECES=1/31 TOTAL=1
LOI 29y : PIECES=0/31 TOTAL=0
LOI 29z : PIECES=0/31 TOTAL=0
LOI 29aa : PIECES=0/31 TOTAL=0
CONCEPT EP16 : PIECES=31/31 TOTAL=34
CONCEPT DOKIMASIA : PIECES=16/31 TOTAL=25
CONCEPT SIXIEME_DISCIPLINE : PIECES=4/31 TOTAL=4
CONCEPT SUPERPOSITION : PIECES=8/31 TOTAL=10
CONCEPT HOTM : PIECES=31/31 TOTAL=35
CONCEPT CHASTETE : PIECES=18/31 TOTAL=36
CONCEPT APOPTOSE : PIECES=30/31 TOTAL=59
CONCEPT LA_MEME_LOI : PIECES=6/31 TOTAL=8
RENVOS PASSE : CHIFFRES=30 ORDINAUX=86 TOTAL=116
DENSITÉ : MÉDIANE=0.84/1000 MIN=0.37 (P02 01c) MAX=2.01 (P05 01f)
PEARSON : TOT_PASSE=0.1150 DENS_PASSE=0.0036
P01 01b CHARS=7085 CIT=4 DENS=0.56 RICH=4 DG=0 OD=0 | 29m=1 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=1 MEME=0
P02 01c CHARS=8179 CIT=3 DENS=0.37 RICH=3 DG=0 OD=0 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=1 MEME=0
P03 01d CHARS=5972 CIT=5 DENS=0.84 RICH=4 DG=0 OD=1 | 29m=1 29v=2 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=0 MEME=0
P04 01e CHARS=7931 CIT=10 DENS=1.26 RICH=9 DG=0 OD=2 | 29m=1 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=2 DOK=1 SIX=1 SUP=1 HOTM=1 CHA=1 APO=1 MEME=0
P05 01f CHARS=5462 CIT=11 DENS=2.01 RICH=9 DG=0 OD=2 | 29m=1 29v=0 29o=1 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=2 DOK=1 SIX=1 SUP=1 HOTM=1 CHA=2 APO=1 MEME=0
P06 01g CHARS=7022 CIT=13 DENS=1.85 RICH=8 DG=1 OD=4 | 29m=2 29v=1 29o=0 29w=1 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=1 CHA=3 APO=3 MEME=0
P07 01h CHARS=7518 CIT=5 DENS=0.67 RICH=4 DG=0 OD=5 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=1 SUP=0 HOTM=1 CHA=0 APO=2 MEME=0
P08 01j CHARS=9845 CIT=7 DENS=0.71 RICH=5 DG=4 OD=0 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=3 SIX=0 SUP=0 HOTM=1 CHA=1 APO=1 MEME=0
P09 01k CHARS=9516 CIT=6 DENS=0.63 RICH=5 DG=2 OD=0 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=2 SIX=0 SUP=0 HOTM=1 CHA=1 APO=1 MEME=0
P10 01m CHARS=8313 CIT=7 DENS=0.84 RICH=6 DG=6 OD=1 | 29m=1 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=1 SUP=0 HOTM=1 CHA=1 APO=2 MEME=0
P11 02a CHARS=6401 CIT=6 DENS=0.94 RICH=4 DG=0 OD=3 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=2 APO=2 MEME=0
P12 02b CHARS=7960 CIT=6 DENS=0.75 RICH=4 DG=3 OD=4 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=3 APO=1 MEME=0
P13 02c CHARS=9073 CIT=9 DENS=0.99 RICH=6 DG=2 OD=4 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=1 CHA=2 APO=3 MEME=1
P14 02d CHARS=7455 CIT=7 DENS=0.94 RICH=6 DG=2 OD=3 | 29m=0 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=1 CHA=0 APO=2 MEME=1
P15 02e CHARS=8200 CIT=6 DENS=0.73 RICH=4 DG=0 OD=6 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=2 SIX=0 SUP=0 HOTM=1 CHA=0 APO=2 MEME=0
P16 02f CHARS=7093 CIT=10 DENS=1.41 RICH=5 DG=0 OD=4 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=1 CHA=3 APO=4 MEME=0
P17 02g CHARS=7474 CIT=6 DENS=0.80 RICH=5 DG=0 OD=2 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=1 CHA=1 APO=2 MEME=0
P18 02h CHARS=7871 CIT=7 DENS=0.89 RICH=6 DG=0 OD=5 | 29m=1 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=1 APO=2 MEME=0
P19 02i CHARS=8538 CIT=9 DENS=1.05 RICH=7 DG=0 OD=5 | 29m=1 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=2 CHA=1 APO=2 MEME=1
P20 02j CHARS=8865 CIT=6 DENS=0.68 RICH=5 DG=1 OD=4 | 29m=1 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=2 MEME=0
P21 02k CHARS=8467 CIT=16 DENS=1.89 RICH=11 DG=1 OD=2 | 29m=1 29v=1 29o=1 29w=0 29x=1 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=1 HOTM=1 CHA=3 APO=2 MEME=3
P22 02l CHARS=7766 CIT=7 DENS=0.90 RICH=5 DG=7 OD=1 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=2 SIX=0 SUP=0 HOTM=1 CHA=1 APO=2 MEME=0
P23 02m CHARS=8266 CIT=15 DENS=1.81 RICH=8 DG=0 OD=1 | 29m=1 29v=1 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=3 SIX=0 SUP=0 HOTM=2 CHA=4 APO=2 MEME=1
P24 03 CHARS=8692 CIT=10 DENS=1.15 RICH=5 DG=0 OD=3 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=1 HOTM=1 CHA=5 APO=2 MEME=0
P25 03a CHARS=8021 CIT=10 DENS=1.25 RICH=5 DG=0 OD=2 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=1 HOTM=2 CHA=0 APO=5 MEME=0
P26 04 CHARS=8630 CIT=7 DENS=0.81 RICH=6 DG=0 OD=4 | 29m=1 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=1 HOTM=1 CHA=1 APO=2 MEME=0
P27 04a CHARS=9241 CIT=5 DENS=0.54 RICH=4 DG=0 OD=3 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=1 HOTM=1 CHA=0 APO=2 MEME=0
P28 05 CHARS=7485 CIT=11 DENS=1.47 RICH=5 DG=1 OD=2 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=2 DOK=3 SIX=0 SUP=3 HOTM=1 CHA=0 APO=2 MEME=0
P29 05a CHARS=6763 CIT=3 DENS=0.44 RICH=3 DG=0 OD=5 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=1 MEME=0
P30 06 CHARS=6402 CIT=4 DENS=0.62 RICH=3 DG=0 OD=4 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=0 SIX=0 SUP=0 HOTM=1 CHA=0 APO=2 MEME=0
P31 06a CHARS=8402 CIT=7 DENS=0.83 RICH=5 DG=0 OD=4 | 29m=0 29v=0 29o=0 29w=0 29x=0 29y=0 29z=0 29aa=0 EP16=1 DOK=1 SIX=0 SUP=0 HOTM=2 CHA=0 APO=2 MEME=1
```

## Les ratés avoués

Le premier jet de l'instrument, avant la compaction du dialogue, mourut au vingt-septième fetch : le budget du bac épuisé par la séquence, le canon refondu en fetches parallèles. La collision des préfixes courts suivit : quatre pièces (les passes vingt-quatre, vingt-six, vingt-huit et trente) comptées sur les blocs de compilation du jour, le listing désignant au préfixe le premier venu — l'anomalie vue par dokimasia (la trentième pièce lue sans épisode 16, invraisemblable), l'instrument refondu aux noms pleins décodés des liens de la queue. Le lien de la pièce 05a, refusé au fetch, révéla la faute : la queue décodait RÉXÉCUTÉ, le fichier étant RÉEXÉCUTÉ ; la réparation commise en note datée (commit 171a5a6c) avant le canon définitif. La télémétrie de reprises (zéro puis dix-sept) fut sortie de la sortie canonique : le canon ne rend que le mesuré.

Puis la compaction du dialogue prit le texte du premier canon (empreinte FNV-1a 8c0df9df, six mille deux cent trente-neuf octets, rendu deux fois identique avant elle) : les nombres survécurent, le texte non. Le canon fut re-renderé après ; l'instrument dokimasié nombre à nombre contre le canon documenté — chaque nombre reproduit : deux cent trente-huit citations, deux cent quarante-trois mille neuf cent huit caractères, cent seize renvois (trente chiffres, quatre-vingt-six ordinaux), médiane zéro virgule quatre-vingt-quatre, minimum zéro virgule trente-sept à la pièce 01c, maximum deux virgule zéro un à la pièce 01f, Pearson zéro virgule cent quinze et zéro virgule zéro quatre —, l'empreinte du re-render : 8ed954b0 sur cinq mille sept cent quatre-vingt-dix octets, rendue deux fois identique. L'aveu est tenu : le re-render n'est pas le premier canon, il est sa reproduction vérifiée nombre à nombre.

La limite de débit de l'API GitHub survint au re-render : les fetches parallèles refusés par salves, l'acquisition reprise en vagues de six avec reprises ; la voie brute fut essayée et avouée tronquée — cent cinquante-cinq mille neuf cent quarante-six caractères pour deux cent quarante-trois mille neuf cent huit, la troncature vue au compte, la voie abandonnée ; l'API seule tient le texte plein. Le premier rendu du re-render portait un nom court tronqué (P02 c pour 01c) : la faute vue à la lecture, l'extraction corrigée, les deux exécutions définitives rendues sur l'instrument corrigé. La pièce de la passe porte sa propre coquille réparée (« zéun » pour « zéro un », commit 40c8f45d) : la dokimasia de la rédaction tient la faute.

---

*Le compute établit la présence, jamais l'absence ; l'item 04 demeure ouvert, la récursorité étant sa définition. Session close sur l'empreinte 8ed954b0, deux exécutions identiques au caractère près, les ratés avoués. La pièce entre à la queue de transduction du scribe pour ses quatre colonnes.*
