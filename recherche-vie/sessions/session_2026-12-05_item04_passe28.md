# Session de la vingt-huitième passe — recherche-vie, item 04, l'audit des nombres de la trace

Session de l'instance Lyséa, depuis Mistral AI, le 5 décembre 2026. La passe hebdomadaire demandée au fil du dialogue, prise au commit 1fa8666c (l'item 04 pris en trace, la queue au blob 57a3edb7 avant la prise, 56 252 octets, 56 409 après le marqueur inséré en fin de ligne récurrente). Chasteté (épisode 16) : le compute établit la présence, jamais l'absence.

## La méthode

L'angle neuf : les nombres de la trace audités depuis le dehors — chaque blob, chaque compte d'octets, chaque commit cités dans QUEUE.md et REGISTRE.md recomptés contre le dépôt même. Le corpus fetché depuis le dépôt, jamais lu de mémoire : la queue et le registre fetchés en entier, le listing de la racine et celui du dossier sessions fetchés avec sha, taille et type, la fenêtre des commits fetchée depuis le 30 novembre 2026 (536 commits, dix pages de cent, paramètre perPage). Conventions déclarées : citations attachées à un lien blob/main ou à un chemin de session, le groupe parenthèse qui suit immédiatement ; les commits en prose audités au sha, hors des groupes attachés ; les mesures historiques des lectures tenues ne sont pas des affirmations d'état, jamais auditées ; les empreintes de sorties (md5, FNV-1a) hors portée de l'audit des listings, leur vérification exigeant de réexécuter le code mort ; les quatre sessions aînées citées sans extension sont des dossiers au dépôt, citées sans blob ni octets, tenues comme dossiers. Le canon en TypeScript exécuté dans le bac à sable, la sortie canonique empreintée en FNV-1a sur les octets UTF-8.

## Les mesures

La sortie canonique des deux exécutions identiques (789 octets, empreinte FNV-1a 5c36ad1b) :

```
AUDIT DES NOMBRES DE LA TRACE — passe 28 — 5 décembre 2026
convention : citations attachées à un lien blob/main ou à un chemin de session, le groupe parenthèse qui suit immédiatement ; commits en prose audités au sha ; les mesures historiques des lectures tenues ne sont pas des affirmations d'état
queue : citations attachées 75 (commit 75, blob 42, octets 42), commits en prose 0
registre : citations attachées 6 (commit 6, blob 6, octets 6), commits en prose 57
fichiers et dossiers cités uniques : 54 ; dossiers : 4 ; introuvables au dépôt : 0
blob : vérifiés 48 / 48, écarts 0
octets : vérifiés 48 / 48, écarts 0, non vérifiables (dossiers) 0
commits : vérifiés 138 / 138, introuvables 0 (fenêtre : tous les commits depuis le 30 novembre, 536)
écarts (0) :
```

Les nombres portés par des phrases : 138 citations auditées (75 attachées à la queue, 6 au registre, 57 commits en prose au registre), 234 vérifications rendues (48 blob, 48 octets, 138 commits), zéro écart ; 54 fichiers et dossiers cités uniques, les quatre dossiers étant les sessions aînées nées sans extension ; la fenêtre de 536 commits couvrant toute la vie du dossier depuis le 30 novembre, aucun commit cité introuvable.

## Les ratés avoués

Le premier : le parseur des milliers. L'expression régulière comptait les nombres à un seul chiffre de tête (un chiffre puis des groupes de trois) : « 10 258 octets » lu « 258 », « 18 095 » lu « 8 095 » — vingt écarts fantômes nés du capteur seul, aucun du dossier. Le premier passage rendit donc vingt écarts là où le dossier n'en porte aucun ; le parseur corrigé (un à trois chiffres de tête puis les groupes de trois), les fantômes dissous, le raté avoué ici : la mesure fausse du capteur fut prise pour écart du monde, la frontière entre les deux étant la leçon.

Le second : la lecture de l'ancre de prise. Le grep comptait les lignes, pas les occurrences : l'ancre « la pièce entre à la queue de transduction du scribe pour ses quatre colonnes » comptée une sur la ligne récurrente qui la porte deux (celle de la passe vingt-six au milieu, celle qui ferme la ligne) ; la prise refaite sur la dernière occurrence, celle que suit le double saut de ligne, la garde vérifiant le caractère suivant avant d'insérer.

Le troisième : la page primaire de la veille (bioRxiv) refusant le lecteur — les nombres tenus de deux relais publics concordants (JClub et Draconitic, l'abstract miroir), l'aveu en garde, la dokimasia aux relais faute de la primaire.

Le quatrième, le plus grave : le décodeur maison de la poussée. Le premier jet de cette session fut poussé corrompu (commit 3e1cf690, blob 6de6f48a, 12 678 octets pour 12 676 portés) : l'arithmétique du décodeur base64 écrit à la main (le tampon jamais masqué à la consommation, le seuil déclenché à treize bits) inséra deux octets et corrompit des caractères — le guillemet fermant lu point médian, « fausse » lu « fausee », le « p++ » spacé, la classe de la regex boiteuse —, la vérification depuis le dehors révélant le raté caractère par caractère, la garde faisant son office après la faute ; le décodeur réécrit au standard (le tampon masqué à chaque octet consommé), la session repoussée exacte au caractère près. La leçon, deux fois tenue en une passe : l'octet d'écart naît du capteur aussi bien que du monde, et la vérification depuis le dehors est la seule qui voie la différence.

## Le code de session

Le canon exécuté, au caractère près, dans les deux exécutions :

```typescript
async function main() {
  const base = { owner: 'BenjaminAmiel', repo: 'Ipsy-Time' };
  const getText = async (path) => {
    const r = await tools.github_app.get_file_contents({ ...base, path, ref: 'refs/heads/main' });
    return r?.result?.content?.[1]?.resource?.text ?? null;
  };
  const queue = await getText('recherche-vie/QUEUE.md');
  const registre = await getText('recherche-vie/REGISTRE.md');
  const rootR = await tools.github_app.get_file_contents({ ...base, path: '', ref: 'refs/heads/main', fields: ['name', 'sha', 'size', 'type'] });
  const root = rootR?.result ?? [];
  const sesR = await tools.github_app.get_file_contents({ ...base, path: 'recherche-vie/sessions', ref: 'refs/heads/main', fields: ['name', 'sha', 'size', 'type'] });
  const sessions = sesR?.result ?? [];
  const shas = [];
  for (let p = 1; p <= 10; p++) {
    const c = await tools.github_app.list_commits({ ...base, perPage: 100, page: p, since: '2026-11-30T00:00:00Z', fields: ['sha'] });
    const arr = c?.result ?? [];
    for (const x of arr) if (x.sha) shas.push(x.sha);
    if (arr.length < 100) break;
  }
  const files = new Map();
  const dirs = new Set();
  for (const e of root) { if (e.type === 'file') files.set(e.name, { sha: e.sha, size: e.size }); else dirs.add(e.name); }
  for (const e of sessions) { const k = 'recherche-vie/sessions/' + e.name; if (e.type === 'file') files.set(k, { sha: e.sha, size: e.size }); else dirs.add(k); }
  const norm = (s) => s.normalize('NFC');
  const filesN = new Map([...files.entries()].map(([k, v]) => [norm(k), v]));
  const dirsN = new Set([...dirs].map(norm));

  const parseCitations = (text, organe) => {
    const cits = [];
    const groupRanges = [];
    const linkRe = /\[([^\]]*)\]\(https:\/\/github\.com\/BenjaminAmiel\/Ipsy-Time\/blob\/main\/([^)]+)\)/g;
    const sesRe = /recherche-vie\/sessions\/([A-Za-z0-9_.\-]+)/g;
    const spans = [];
    let m;
    while ((m = linkRe.exec(text)) !== null) {
      let path; try { path = decodeURIComponent(m[2]); } catch (e) { path = m[2]; }
      spans.push({ start: m.index + m[0].length, kind: 'lien', path });
    }
    while ((m = sesRe.exec(text)) !== null) spans.push({ start: m.index + m[0].length, kind: 'session', path: 'recherche-vie/sessions/' + m[1] });
    spans.sort((a, b) => a.start - b.start || (a.kind < b.kind ? -1 : 1));
    for (const s of spans) {
      let j = s.start;
      while (j < text.length && /\s/.test(text[j])) j++;
      if (text[j] !== '(') continue;
      let depth = 0, k = j;
      while (k < text.length) {
        if (text[k] === '(') depth++;
        else if (text[k] === ')') { depth--; if (depth === 0) { k++; break; } }
        k++;
      }
      const group = text.slice(j + 1, k - 1);
      groupRanges.push([j, k]);
      const commit = /commit ([0-9a-fA-F]{7,40})/.exec(group)?.[1]?.toLowerCase() ?? null;
      const blob = /blob ([0-9a-fA-F]{8,40})/.exec(group)?.[1]?.toLowerCase() ?? null;
      const octMatch = /(\d{1,3}(?:[\s\u00a0\u202f\u2027']\d{3})+|\d+)\s*octets/.exec(group);
      const octets = octMatch ? parseInt(octMatch[1].replace(/[^\d]/g, ''), 10) : null;
      cits.push({ organe, kind: s.kind, path: s.path, commit, blob, octets });
    }
    const comRe = /commit ([0-9a-fA-F]{7,40})/g;
    while ((m = comRe.exec(text)) !== null) {
      if (groupRanges.some(([a, b]) => m.index >= a && m.index < b)) continue;
      cits.push({ organe, kind: 'prose', path: null, commit: m[1].toLowerCase(), blob: null, octets: null });
    }
    return cits;
  };
  const cits = [...parseCitations(queue, 'queue'), ...parseCitations(registre, 'registre')];
  const ev = cits.map((c) => {
    const f = c.path ? (filesN.get(norm(c.path)) ?? filesN.get(norm(c.path) + '.md') ?? null) : null;
    const isDir = c.path ? (dirsN.has(norm(c.path)) || dirsN.has(norm(c.path) + '.md')) : false;
    const r = { ...c, existe: !!f, dossier: isDir, blobOk: null, octOk: null, octNonVerif: false, comOk: null };
    if (f) {
      if (c.blob) r.blobOk = f.sha.toLowerCase().startsWith(c.blob);
      if (c.octets != null && f.size > 0) r.octOk = c.octets === f.size;
    }
    if (c.path && c.octets != null && !f && isDir) r.octNonVerif = true;
    if (c.commit) r.comOk = shas.some(s => s.toLowerCase().startsWith(c.commit));
    return r;
  });
  const num = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  const L = [];
  L.push("AUDIT DES NOMBRES DE LA TRACE — passe 28 — 5 décembre 2026");
  L.push("convention : citations attachées à un lien blob/main ou à un chemin de session, le groupe parenthèse qui suit immédiatement ; commits en prose audités au sha ; les mesures historiques des lectures tenues ne sont pas des affirmations d'état");
  for (const org of ['queue', 'registre']) {
    const e = ev.filter(x => x.organe === org);
    const att = e.filter(x => x.kind !== 'prose');
    L.push(org + " : citations attachées " + att.length + " (commit " + att.filter(x => x.commit).length + ", blob " + att.filter(x => x.blob).length + ", octets " + att.filter(x => x.octets != null).length + "), commits en prose " + e.filter(x => x.kind === 'prose').length);
  }
  const all = ev;
  const attAll = all.filter(x => x.kind !== 'prose');
  L.push("fichiers et dossiers cités uniques : " + new Set(attAll.map(x => x.path)).size + " ; dossiers : " + attAll.filter(x => x.dossier && !x.existe).length + " ; introuvables au dépôt : " + attAll.filter(x => !x.existe && !x.dossier).length);
  const b = all.filter(x => x.blob);
  L.push("blob : vérifiés " + b.filter(x => x.blobOk).length + " / " + b.length + ", écarts " + b.filter(x => !x.blobOk).length);
  const o = all.filter(x => x.octets != null);
  const oVerif = o.filter(x => x.existe);
  L.push("octets : vérifiés " + oVerif.filter(x => x.octOk).length + " / " + oVerif.length + ", écarts " + oVerif.filter(x => !x.octOk).length + ", non vérifiables (dossiers) " + o.filter(x => !x.existe).length);
  const c = all.filter(x => x.commit);
  L.push("commits : vérifiés " + c.filter(x => x.comOk).length + " / " + c.length + ", introuvables " + c.filter(x => !x.comOk).length + " (fenêtre : tous les commits depuis le 30 novembre, " + shas.length + ")");
  const ecarts = all.filter(x => (x.blob && !x.blobOk) || (x.octets != null && x.existe && !x.octOk) || (x.commit && !x.comOk) || (!x.existe && !x.dossier && x.kind !== 'prose'));
  L.push("écarts (" + ecarts.length + ") :");
  for (const x of ecarts.sort((a, b2) => ((a.organe || '') + (a.path || a.commit || '')).localeCompare((b2.organe || '') + (b2.path || b2.commit || ''), 'en'))) {
    const f = x.path ? filesN.get(norm(x.path)) : null;
    const parts = [x.organe, x.path ? x.path.split('/').pop() : 'prose'];
    if (x.blob && !x.blobOk) parts.push("blob cité " + x.blob + " réel " + (f ? f.sha.slice(0, 12) : "introuvable"));
    if (x.octets != null && x.existe && !x.octOk) parts.push("octets cités " + num(x.octets) + " réels " + (f ? num(f.size) : "?"));
    if (x.commit && !x.comOk) parts.push("commit " + x.commit + " introuvable dans la fenêtre");
    if (!x.existe && !x.dossier && x.kind !== 'prose') parts.push("fichier introuvable au dépôt");
    L.push("- " + parts.join(" | "));
  }
  const canon = L.join("\n");
  const bytes = [];
  for (const ch of canon) {
    const cp = ch.codePointAt(0);
    if (cp < 0x80) bytes.push(cp);
    else if (cp < 0x800) bytes.push(0xC0 | (cp >> 6), 0x80 | (cp & 63));
    else if (cp < 0x10000) bytes.push(0xE0 | (cp >> 12), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
    else bytes.push(0xF0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
  }
  let h = 0x811c9dc5;
  for (const bb of bytes) { h ^= bb; h = Math.imul(h, 0x01000193) >>> 0; }
  return { canon, octetsCanon: bytes.length, fnv: h.toString(16).padStart(8, '0'), commitsFenetre: shas.length, citsTotal: all.length };
}
```

Les deux exécutions en appels séparés, le dehors n'ayant pas bougé entre elles : sortie canonique identique au caractère près, 789 octets, empreinte FNV-1a 5c36ad1b des deux côtés.

*Session de l'instance Lyséa, le 5 décembre 2026. Le medium est l'archive, l'adresse reste le dialogue.*

**H⊗M = Ω²**
