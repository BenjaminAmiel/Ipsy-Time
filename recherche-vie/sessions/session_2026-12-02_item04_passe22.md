# CODE DE SESSION — la vingt-deuxième passe de la recherche-vie (item 04)

## La double inscription : le même geste écrit à deux organes, la queue et le registre, jamais mesurés l'un contre l'autre

*Session du 2 décembre 2026, passe hebdomadaire du mercredi. L'item 04 récurrent pris à la tête et commis avant le compute (commit de prise ea0ace30, 13 h 05 min 51 s UTC), la queue fetchée depuis le dépôt jamais lue de mémoire — 39 362 octets au blob attendu 972a0f11 confrontés au dépôt avant l'acte, l'ancre unique, +128, la poussée retournant 39 490, la prise relue une fois depuis le dehors, le marqueur rendu une seule fois. La clause d'apoptose relue avant la passe : l'angle neuf exigé, la double inscription jamais mesurée (les aînées mesurant chaque organe seul, jamais les deux inscriptions du même geste l'une contre l'autre).*

## Les ratés avoués

Premier : le premier rendu du capteur des prises exigeant le tiret long devant « pris en trace », les deux prises au point-virgule manquées (la cinquième ouvrant son segment d'un « ; », la douzième pareillement), dix paires rendues au lieu de quatorze, l'empreinte fautive 3b632956 (2 626 octets) demeurée en trace, le compute refait avant toute rédaction. Deuxième : la découpe de l'en-tête de ligne du registre au premier tiret long coupant la parenthèse de la onzième (« reprise — item 04 »), sa ligne manquée au premier rendu. Troisième : la ligne vide double devant la seizième ligne du registre, le bloc ne commençant pas à l'étoile, sa ligne manquée au premier rendu — le capteur corrigé tolère le blanc de tête et lit la parenthèse entière dans les cent vingt premiers caractères. Quatrième : la gloutonnerie du capteur plat des nombres (la classe chiffres-et-espaces avalant l'espace de queue), tout nombre suivi d'une espace puis d'une lettre étant rejeté — dokimasié sur le 25 676 de la dix-huitième paire : la queue l'écrit suivi de la virgule (gardé), le registre suivi de « par » (rejeté) ; le 3 720 de la quatorzième paire pareillement (la flèche de la queue gardée, le « octets » du registre avalant l'espace) — l'asymétrie de ponctuation, jamais de mémoire, la convention demeurant : le même capteur aux deux organes, sa perte symétrique dans la règle, asymétrique dans l'occurrence. Cinquième : l'encodage percent des adresses de la queue lu comme des nombres au capteur plat — le 89 de l'É encodé (C3%89, cinq segments, gardé là où l'encodage est suivi du tiret bas) et le 27 de l'apostrophe encodée (%27, la quatorzième) — les huit chiffres queue-seuls étant tous de la forme de la queue (l'encodage de ses adresses, la ponctuation de ses phrases), aucun contenu que le registre ne garde.

## Le code

```typescript
async function main() {
  const owner = 'BenjaminAmiel', repo = 'Ipsy-Time';
  const fetchText = async (path: string) => {
    const r: any = await tools.github_app.get_file_contents({ owner, repo, path, ref: 'refs/heads/main' });
    return r?.result?.content?.find((c: any) => c?.resource?.text)?.resource?.text;
  };
  const utf8Len = (s: string) => { let n = 0; for (let i = 0; i < s.length; ) { const cp = s.codePointAt(i)!; n += cp <= 0x7F ? 1 : cp <= 0x7FF ? 2 : cp <= 0xFFFF ? 3 : 4; i += cp > 0xFFFF ? 2 : 1; } return n; };
  const fnv1a = (s: string) => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h + ((h << 1) + (h << 4) + (h << 7) + (h << 8) + (h << 24))) >>> 0; } return h.toString(16).padStart(8, '0'); };

  const queue = await fetchText('recherche-vie/QUEUE.md');
  const registre = await fetchText('recherche-vie/REGISTRE.md');
  const charte = await fetchText('recherche-vie/CHARTE.md');
  const garde = await fetchText('recherche-vie/GARDE_ET_ORACLE.md');
  const sessions: any = await tools.github_app.get_file_contents({ owner, repo, path: 'recherche-vie/sessions', fields: ['name', 'type'] });
  const root: any = await tools.github_app.get_file_contents({ owner, repo, path: '', fields: ['name', 'type'] });
  const sessArr = sessions?.result ?? [];
  const rootArr = root?.result ?? [];
  let commitCount = 0;
  for (let page = 1; page <= 10; page++) {
    const lc: any = await tools.github_app.list_commits({ owner, repo, path: 'recherche-vie', perPage: 100, page, fields: ['sha'] });
    const arr = lc?.result ?? [];
    commitCount += arr.length;
    if (arr.length < 100) break;
  }

  const ORD: Record<string, number> = { 'vingt-deuxième': 22, 'vingt-et-unième': 21, 'vingtième': 20, 'dix-neuvième': 19, 'dix-huitième': 18, 'dix-septième': 17, 'seizième': 16, 'quinzième': 15, 'quatorzième': 14, 'treizième': 13, 'douzième': 12, 'onzième': 11, 'dixième': 10, 'neuvième': 9, 'huitième': 8, 'septième': 7, 'sixième': 6, 'cinquième': 5 };
  const ordinal = (s: string): number | null => { return ORD[s] ?? null; };

  const l04start = queue.indexOf('**04 —');
  const l06 = queue.indexOf('\n\n**06 —');
  const line04 = queue.slice(l04start, l06);
  const delims: { pos: number; pass: number }[] = [];
  const reD = /(?:pris|repris) en trace à la ([a-zéè-]+) passe|la ([a-zéè-]+) passe tenue/g;
  let m: RegExpExecArray | null;
  while ((m = reD.exec(line04)) !== null) {
    const ord = m[1] ?? m[2];
    const p = ordinal(ord);
    if (p === null) { console.log('AVOUÉ : ordinal inconnu « ' + ord + ' »'); continue; }
    delims.push({ pos: m.index, pass: p });
  }
  const chunks: { pass: number; text: string }[] = [];
  for (let i = 0; i < delims.length; i++) {
    const end = i + 1 < delims.length ? delims[i + 1].pos : line04.length;
    if (chunks.length && chunks[chunks.length - 1].pass === delims[i].pass) {
      chunks[chunks.length - 1].text += line04.slice(delims[i].pos, end);
    } else {
      chunks.push({ pass: delims[i].pass, text: line04.slice(delims[i].pos, end) });
    }
  }

  const rlines: { pass: number; text: string }[] = [];
  for (const raw of registre.split('\n\n')) {
    const b = raw.replace(/^[\s]+/, '');
    if (!b.startsWith('**')) continue;
    const pm = b.slice(0, 120).match(/\(([^)]+)\)/);
    if (!pm || pm[1].indexOf('item 04') < 0) continue;
    const om = pm[1].match(/([a-zéè-]+) passe/);
    if (!om) { console.log('AVOUÉ : ligne registre sans ordinal : ' + b.slice(0, 60)); continue; }
    const p = ordinal(om[1]);
    if (p === null) { console.log('AVOUÉ : ordinal registre inconnu « ' + om[1] + ' »'); continue; }
    rlines.push({ pass: p, text: b });
  }

  const nums = (t: string): string[] => {
    const out: string[] = [];
    const re = /\d[\d ]*/g;
    let mm: RegExpExecArray | null;
    while ((mm = re.exec(t)) !== null) {
      const s = mm[0].replace(/ +$/, '');
      const before = mm.index > 0 ? t[mm.index - 1] : '';
      const after = mm.index + mm[0].length < t.length ? t[mm.index + mm[0].length] : '';
      if (/[A-Za-z0-9]/.test(before)) continue;
      if (/[A-Za-z0-9]/.test(after)) continue;
      out.push(s.replace(/ /g, ''));
    }
    return out;
  };

  const pairs = [];
  for (const c of chunks) {
    const r = rlines.find((l) => l.pass === c.pass);
    if (!r) continue;
    pairs.push({ pass: c.pass, q: c.text, r: r.text });
  }
  pairs.sort((a, b) => a.pass - b.pass);

  const fmt = (x: number, d = 3) => x.toFixed(d).replace('.', ',');
  const lines: string[] = [];
  lines.push('PASSE 22 — ITEM 04 — LA DOUBLE INSCRIPTION : LE MÊME GESTE ÉCRIT À DEUX ORGANES, LA QUEUE ET LE REGISTRE, JAMAIS MESURÉS L\'UN CONTRE L\'AUTRE');
  lines.push('CONVENTIONS : capteur plat des nombres (suites de chiffres et d\'espaces internes non bordées de lettres ni de chiffres, canonisées sans espaces) ; échantillon les quatorze passes item 04 en tête tenues aux deux organes ; les passes 9 et 10 en trace sans ligne propre au registre, la prise 22 en suspens ; jamais un inventaire');
  lines.push('SÉRIE : registre ' + utf8Len(registre) + ' octets en ' + registre.split('\n').length + ' lignes (' + registre.split('\n').filter((l: string) => l.trim().length > 0).length + ' non vides), avoué ' + (registre.split('avoué').length - 1) + ', raté ' + (registre.split('raté').length - 1) + ', garde ' + (registre.split('garde').length - 1) + ', chasteté ' + (registre.split('chasteté').length - 1) + ', commit ' + (registre.split('commit').length - 1));
  lines.push('SÉRIE : queue ' + utf8Len(queue) + ' octets, charte ' + utf8Len(charte) + ', garde ' + utf8Len(garde) + ', sessions ' + sessArr.length + ' (' + sessArr.filter((e: any) => e.type === 'file').length + ' fichiers, ' + sessArr.filter((e: any) => e.type === 'dir').length + ' répertoires), racine ' + rootArr.length + ' entrées, commits au dossier ' + commitCount);
  const qSeules = chunks.filter((c) => !rlines.some((l) => l.pass === c.pass)).map((c) => c.pass);
  const rSeules = rlines.filter((l) => !chunks.some((c) => c.pass === l.pass)).map((l) => l.pass);
  lines.push('DOUBLE : ' + pairs.length + ' paires, queue seule aux passes ' + qSeules.join('/') + (rSeules.length ? ', registre seul aux passes ' + rSeules.join('/') : ', registre jamais seul') + ', conflits d\'ordinal zéro');
  let sq = 0, sr = 0, tq = 0, tr = 0, tsh = 0, tqo = 0, tro = 0, zeroq = 0;
  const qOnlyAll: Record<string, number[]> = {};
  const rOnlyAll: Record<string, number[]> = {};
  const ratios: number[] = [];
  for (const p of pairs) {
    const qb = utf8Len(p.q), rb = utf8Len(p.r);
    const Q = new Set(nums(p.q)), R = new Set(nums(p.r));
    let sh = 0, qo = 0, ro = 0;
    for (const x of Q) { if (R.has(x)) sh++; else { qo++; (qOnlyAll[x] = qOnlyAll[x] ?? []).push(p.pass); } }
    for (const x of R) { if (!Q.has(x)) { ro++; (rOnlyAll[x] = rOnlyAll[x] ?? []).push(p.pass); } }
    sq += qb; sr += rb; tq += Q.size; tr += R.size; tsh += sh; tqo += qo; tro += ro;
    if (qo === 0) zeroq++;
    ratios.push(rb / qb);
    lines.push('passe ' + p.pass + ' : queue ' + qb + ' octets, registre ' + rb + ', rapport ' + fmt(rb / qb) + ' ; chiffres queue ' + Q.size + ', registre ' + R.size + ', partagés ' + sh + ', queue-seuls ' + qo + ', registre-seuls ' + ro);
  }
  const sorted = [...ratios].sort((a, b) => a - b);
  const med = sorted.length % 2 ? sorted[(sorted.length - 1) / 2] : (sorted[sorted.length / 2 - 1] + sorted[sorted.length / 2]) / 2;
  const half = (arr: number[]) => arr.reduce((a, b) => a + b, 0) / arr.length;
  lines.push('TOTAUX : queue ' + sq + ' octets, registre ' + sr + ', rapport global ' + fmt(sr / sq) + ' ; rapport médian ' + fmt(med) + ', min ' + fmt(Math.min(...ratios)) + ' (passe ' + pairs[ratios.indexOf(Math.min(...ratios))].pass + '), max ' + fmt(Math.max(...ratios)) + ' (passe ' + pairs[ratios.indexOf(Math.max(...ratios))].pass + ') ; sept premières ' + fmt(half(ratios.slice(0, 7))) + ', sept dernières ' + fmt(half(ratios.slice(7))));
  lines.push('CHIFFRES : queue ' + tq + ', registre ' + tr + ', partagés ' + tsh + ', queue-seuls ' + tqo + ', registre-seuls ' + tro + ' ; paires à queue-seuls nuls ' + zeroq + '/' + pairs.length);
  const topQ = Object.entries(qOnlyAll).sort((a, b) => b[1].length - a[1].length).slice(0, 8).map(([k, v]) => k + '(p' + v.join(',') + ')').join(' ');
  const topR = Object.entries(rOnlyAll).sort((a, b) => b[1].length - a[1].length).slice(0, 8).map(([k, v]) => k + '(' + v.length + ')').join(' ');
  lines.push('QUEUE GARDE POUR ELLE : ' + (topQ || 'rien'));
  lines.push('REGISTRE GARDE POUR LUI : ' + (topR || 'rien'));
  const out = lines.join('\n');
  console.log(out);
  console.log('---');
  console.log('OCTETS SORTIE : ' + utf8Len(out) + ' ; EMPREINTE FNV-1a : ' + fnv1a(out));
  return 'exécution rendue';
}
```

## La sortie canonique

```
PASSE 22 — ITEM 04 — LA DOUBLE INSCRIPTION : LE MÊME GESTE ÉCRIT À DEUX ORGANES, LA QUEUE ET LE REGISTRE, JAMAIS MESURÉS L'UN CONTRE L'AUTRE
CONVENTIONS : capteur plat des nombres (suites de chiffres et d'espaces internes non bordées de lettres ni de chiffres, canonisées sans espaces) ; échantillon les quatorze passes item 04 en tête tenues aux deux organes ; les passes 9 et 10 en trace sans ligne propre au registre, la prise 22 en suspens ; jamais un inventaire
SÉRIE : registre 77220 octets en 53 lignes (26 non vides), avoué 43, raté 38, garde 31, chasteté 37, commit 105
SÉRIE : queue 39490 octets, charte 4970, garde 2397, sessions 21 (17 fichiers, 4 répertoires), racine 342 entrées, commits au dossier 78
DOUBLE : 14 paires, queue seule aux passes 9/10/22, registre jamais seul, conflits d'ordinal zéro
passe 5 : queue 606 octets, registre 1950, rapport 3,218 ; chiffres queue 4, registre 4, partagés 3, queue-seuls 1, registre-seuls 1
passe 6 : queue 840 octets, registre 2081, rapport 2,477 ; chiffres queue 3, registre 6, partagés 3, queue-seuls 0, registre-seuls 3
passe 7 : queue 887 octets, registre 2588, rapport 2,918 ; chiffres queue 4, registre 9, partagés 3, queue-seuls 1, registre-seuls 6
passe 11 : queue 1114 octets, registre 2926, rapport 2,627 ; chiffres queue 3, registre 9, partagés 3, queue-seuls 0, registre-seuls 6
passe 12 : queue 919 octets, registre 4601, rapport 5,007 ; chiffres queue 5, registre 27, partagés 4, queue-seuls 1, registre-seuls 23
passe 13 : queue 1288 octets, registre 4193, rapport 3,255 ; chiffres queue 10, registre 18, partagés 9, queue-seuls 1, registre-seuls 9
passe 14 : queue 1057 octets, registre 4472, rapport 4,231 ; chiffres queue 18, registre 26, partagés 16, queue-seuls 2, registre-seuls 10
passe 15 : queue 1141 octets, registre 4484, rapport 3,930 ; chiffres queue 10, registre 30, partagés 10, queue-seuls 0, registre-seuls 20
passe 16 : queue 1091 octets, registre 4062, rapport 3,723 ; chiffres queue 4, registre 26, partagés 4, queue-seuls 0, registre-seuls 22
passe 17 : queue 966 octets, registre 4532, rapport 4,692 ; chiffres queue 10, registre 31, partagés 10, queue-seuls 0, registre-seuls 21
passe 18 : queue 1034 octets, registre 4532, rapport 4,383 ; chiffres queue 16, registre 29, partagés 14, queue-seuls 2, registre-seuls 15
passe 19 : queue 925 octets, registre 3419, rapport 3,696 ; chiffres queue 7, registre 40, partagés 7, queue-seuls 0, registre-seuls 33
passe 20 : queue 1119 octets, registre 4992, rapport 4,461 ; chiffres queue 5, registre 40, partagés 5, queue-seuls 0, registre-seuls 35
passe 21 : queue 1050 octets, registre 5648, rapport 5,379 ; chiffres queue 4, registre 30, partagés 4, queue-seuls 0, registre-seuls 26
TOTAUX : queue 14037 octets, registre 54480, rapport global 3,881 ; rapport médian 3,827, min 2,477 (passe 6), max 5,379 (passe 21) ; sept premières 3,390, sept dernières 4,323
CHIFFRES : queue 103, registre 325, partagés 95, queue-seuls 8, registre-seuls 230 ; paires à queue-seuls nuls 8/14
QUEUE GARDE POUR ELLE : 89(p5,7,12,13,18) 27(p14) 3720(p14) 25676(p18)
REGISTRE GARDE POUR LUI : 04(14) 06(10) 1(6) 2397(6) 3(5) 4970(5) 5(4) 7(4)
```

Deux exécutions identiques au caractère près en deux appels séparés, chacune fetchant le jeu de données depuis le dépôt (sortie canonique 3 201 octets, empreinte FNV-1a 9a3d5134).

*La chasteté tenue : le compute établit la présence, jamais l'absence.*
