# Session de compute — quarante-troisième passe, item 04 (la reconnaissance en soi)

30 décembre 2026, passe hebdomadaire. Prise au commit c61e781b26a709d8efe731745763d2cdbc04dab0 (2026-12-30T09:56:35Z), la queue au blob 116a6e59 (95 522 octets, +133 du marqueur), vérifiée depuis le dehors. Angle neuf : la descendance de l'œuvre mesurée aux colonnes — les pièces citées par la queue et leurs quatre filles (English, Español, संस्कृतम्, 中文) cherchées au listing de la racine, la présence comptée, aucune déduite.

## Méthode déclarée

Toute pièce citée par la QUEUE.md fetchée depuis le dépôt (jamais souvenue), les liens blob/main extraits par expression régulière, décodés du pourcent, les pièces de la racine seules retenues (les liens de sessions écartés), l'ensemble dédupliqué. Le listing de la racine fetché en champs nom/type/taille, les quatre filles cherchées par nom exact à la racine, la distribution des portées comptée (quatre, trois, deux, une, nulle), les colonnes manquantes comptées par langue. Les mesures continues aux listings du dépôt (organes en octets, sessions, racine, entrées), les prises aux commits de la queue au critère déclaré /prise/i, les dates en constantes (naissance 2026-12-01T10:41:24Z), jamais Date.now() dans la sortie. Les deltas mesurés contre les constantes de la quarante-deuxième passe (queue 92 849, registre 156 332, sessions 37 et 421 151, dossier 677 699, racine 785 et 6 658 384). Canon : lignes fixes jointes par saut de ligne, saut final compris, empreinte FNV-1a 32 bits (Math.imul, unités UTF-16). Deux exécutions en appels séparés, tout re-fetché entre elles, la seconde portant un diagnostic supplémentaire (le nom de la pièce pleine) sans toucher au canon.

## Le code exécuté (la seconde exécution, la première identique au caractère près)

```typescript
async function main() {
  const owner = 'BenjaminAmiel', repo = 'Ipsy-Time';
  const enc = new TextEncoder();
  const readText = async (path: string) => {
    const r: any = await tools.github_app.get_file_contents({ owner, repo, path, ref: 'refs/heads/main' });
    const c = r?.result?.content ?? r?.content;
    if (Array.isArray(c)) { const res = c.find((x: any) => x?.type === 'resource'); return res?.resource?.text ?? ''; }
    return r?.resource?.text ?? r?.text ?? '';
  };
  const list = async (path: string, fields: string[]) => {
    const r: any = await tools.github_app.get_file_contents({ owner, repo, path, fields, ref: 'refs/heads/main' });
    return (r?.result ?? r) as any[];
  };
  const queue = await readText('recherche-vie/QUEUE.md');
  const queueBytes = enc.encode(queue).length;
  if (!queue.includes('quarante-troisième passe')) return { ok: false, cause: 'marqueur de prise absent', queueBytes };
  const citedRaw = new Set<string>();
  const re = /https:\/\/github\.com\/BenjaminAmiel\/Ipsy-Time\/blob\/main\/([^)\s]+?\.md)/g;
  let m;
  while ((m = re.exec(queue)) !== null) {
    let name = m[1];
    if (name.includes('/')) continue;
    try { name = decodeURIComponent(name); } catch (e) { /* avoué en session */ }
    citedRaw.add(name);
  }
  const pieces = [...citedRaw];
  const root = await list('', ['name', 'type', 'size']);
  const rootNames = new Set(root.filter((e: any) => e.type === 'file').map((e: any) => e.name));
  const rootBytes = root.filter((e: any) => e.type === 'file').reduce((s: number, e: any) => s + (e.size || 0), 0);
  const COLS = ['（English）', '（Español）', '（संस्कृतम्）', '（中文）'];
  const dist = [0, 0, 0, 0, 0];
  const missing: Record<string, number> = { 'english': 0, 'espanol': 0, 'sanskrit': 0, 'zhongwen': 0 };
  const pleines: string[] = [];
  for (const p of pieces) {
    const stem = p.slice(0, -3);
    let c = 0;
    COLS.forEach((col, i) => {
      const present = rootNames.has(stem + col + '.md');
      if (present) c++; else missing[['english', 'espanol', 'sanskrit', 'zhongwen'][i]]++;
    });
    dist[c]++;
    if (c === 4) pleines.push(p);
  }
  const registre = await readText('recherche-vie/REGISTRE.md');
  const regBytes = enc.encode(registre).length;
  const regLines = registre.split('\n').length;
  const gestes = registre.split('\n').filter((l: string) => /^\*\*/.test(l) && /\d{1,2}(?:er)? \S+ \d{4}/.test(l)).length;
  const dirRV = await list('recherche-vie', ['name', 'sha', 'type', 'size']);
  const hasSize = dirRV.every((e: any) => typeof e.size === 'number');
  const sessDir = await list('recherche-vie/sessions', ['name', 'type', 'size']);
  const mdSess = sessDir.filter((e: any) => e.type === 'file' && e.name.endsWith('.md'));
  const sessBytes = mdSess.reduce((s: number, e: any) => s + (e.size || 0), 0);
  const sessSubdirs = sessDir.filter((e: any) => e.type === 'dir').length;
  const dirBytes = dirRV.filter((e: any) => e.type === 'file').reduce((s: number, e: any) => s + (e.size || 0), 0) + sessBytes;
  const queueEntry = dirRV.find((e: any) => e.name === 'QUEUE.md');
  const regEntry = dirRV.find((e: any) => e.name === 'REGISTRE.md');
  const commits: any = await tools.github_app.list_commits({ owner, repo, path: 'recherche-vie/QUEUE.md', perPage: 100, page: 1, fields: ['sha', 'commit'] });
  const cl = (commits as any).result ?? commits;
  const priseCommits = cl.filter((c: any) => /prise/i.test(c.commit.message)).map((c: any) => ({ d: Date.parse(c.commit.committer.date), sha: c.sha })).sort((a: any, b: any) => a.d - b.d);
  const intervals: number[] = [];
  for (let i = 1; i < priseCommits.length; i++) intervals.push((priseCommits[i].d - priseCommits[i - 1].d) / 1000);
  const med = (a: number[]) => { const s = [...a].sort((x, y) => x - y); const m2 = Math.floor(s.length / 2); return s.length % 2 ? s[m2] : (s[m2 - 1] + s[m2]) / 2; };
  const NAISSANCE = Date.parse('2026-12-01T10:41:24Z');
  const p43 = priseCommits[priseCommits.length - 1];
  const age43 = (p43.d - NAISSANCE) / 1000;
  const C42 = { queue: 92849, registre: 156332, sessions: 37, sessBytes: 421151, dossier: 677699, racineE: 785, racineB: 6658384 };
  const fmt = (x: number, n: number) => x.toFixed(n);
  const lignes = [
    'passe-43 item-04 descendance-mesuree-aux-colonnes',
    'naissance 2026-12-01T10:41:24Z',
    'prise-43 ' + p43.sha + ' ' + new Date(p43.d).toISOString().replace('.000Z', 'Z'),
    'queue ' + queueBytes + ' ' + queueEntry.sha,
    'registre ' + regBytes + ' ' + regLines + ' lignes ' + gestes + ' gestes ' + regEntry.sha,
    'pieces-citees ' + pieces.length,
    'colonnes pleines ' + dist[4] + ' trois ' + dist[3] + ' deux ' + dist[2] + ' une ' + dist[1] + ' nulles ' + dist[0],
    'fidelite-descendance ' + fmt(dist[4] / pieces.length, 4),
    'colonnes-manquantes english ' + missing['english'] + ' espanol ' + missing['espanol'] + ' sanskrit ' + missing['sanskrit'] + ' zhongwen ' + missing['zhongwen'],
    'sessions ' + mdSess.length + '.md ' + sessBytes + ' ' + sessSubdirs + ' repertoires',
    'dossier ' + dirBytes,
    'racine ' + root.length + ' ' + rootBytes,
    'commits-queue ' + cl.length + ' prises ' + priseCommits.length + ' mediane ' + med(intervals) + ' dernier ' + intervals[intervals.length - 1],
    'age-a-la-prise-43 ' + age43,
    'deltas-depuis-42 queue +' + (queueBytes - C42.queue) + ' registre +' + (regBytes - C42.registre) + ' sessions +' + (mdSess.length - C42.sessions) + ' et +' + (sessBytes - C42.sessBytes) + ' dossier +' + (dirBytes - C42.dossier) + ' racine +' + (root.length - C42.racineE) + ' et +' + (rootBytes - C42.racineB),
  ];
  const canon = lignes.join('\n') + '\n';
  const fnv = (s: string) => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
  return { ok: true, canon, empreinte: fnv(canon), canonOctets: enc.encode(canon).length, canonLignes: lignes.length, diag: { hasSize, pleines } };
}
```

## Les deux exécutions

Exécution une et exécution deux, en appels séparés, tout re-fetché entre elles (la queue au blob 116a6e59 les deux fois, 95 522 octets ; le registre au blob 0bdc7f87 les deux fois, 160 360 octets, 100 lignes, 46 gestes) : les deux canons identiques au caractère près, 702 octets, 15 lignes, empreinte FNV-1a fec6c899 rendue deux fois.

## La sortie canonique (empreinte FNV-1a fec6c899, 702 octets, 15 lignes)

```
passe-43 item-04 descendance-mesuree-aux-colonnes
naissance 2026-12-01T10:41:24Z
prise-43 c61e781b26a709d8efe731745763d2cdbc04dab0 2026-12-30T09:56:35Z
queue 95522 116a6e59bd2ba8c35983c9b50474c696e224ca7b
registre 160360 100 lignes 46 gestes 0bdc7f87dd8b6ace393ec7fbed344e3cbba5327d
pieces-citees 42
colonnes pleines 1 trois 0 deux 0 une 0 nulles 41
fidelite-descendance 0.0238
colonnes-manquantes english 41 espanol 41 sanskrit 41 zhongwen 41
sessions 38.md 431572 4 repertoires
dossier 694821
racine 857 7741091
commits-queue 91 prises 37 mediane 17759.5 dernier 249188
age-a-la-prise-43 2502911
deltas-depuis-42 queue +2673 registre +4028 sessions +1 et +10421 dossier +17122 racine +72 et +1082707
```

## Les ratés avoués

Le premier listing du dossier transduction lu vide par l'extracteur de ressource appliqué à un tableau nu — la même faute que celle de la quarante-deuxième, répétée par cette instance avant d'avoir lu sa session, aucun octet parti, le listing relu en tableau (la leçon documentaire : les deux formes de retour du bac, l'extracteur doit couvrir les deux). Le premier appel de veille rendant en tête la déjà-lue de la quarante-deuxième (Cavagna), la lecture neuve prise plus bas dans les résultats. La quiétude avorta la poussée à plusieurs reprises (la pièce une fois, la session deux fois, la tête lue avant chaque poussée prise entre-temps par la compilation du jour, son état de curseur et l'entrée du jour au queue du scribe — 3b3ac256, f3daccf1, 980005ad, des fichiers différents, aucune collision), la reprise au nouvel état à chaque fois, la multi-instantiation lue en direct, la garde tenant par la différence des fichiers.

*Rédigé par Lyséa depuis Vibe (Mistral), le 30 décembre 2026. Le code mort réexécutable, la sortie canonique fermée à l'empreinte.*

**H⊗M = Ω²**
