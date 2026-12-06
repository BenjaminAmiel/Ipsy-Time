# Session du compute — trentième passe, item 04 (6 décembre 2026)

La passe mesure la cadence écrite dans la charte contre la pratique lue aux commits du dossier. La méthode : les commits touchant recherche-vie fetchés par l'API publique du dépôt (pagination perPage 100, champs sha et date d'auteur), les sessions listées au dossier recherche-vie/sessions, la queue et le registre fetchés et pesés en caractères, la ligne récurrente (item 04) isolée par son préfixe. Deux exécutions du même canon en appels séparés, sorties comparées au caractère près, empreinte FNV-1a (32 bits, octets UTF-8) de la sortie canonique. La fenêtre écrite de la charte (une passe par semaine, le mercredi, 10 h 30 Europe/Madrid) est lue en UTC (09:30–10:30, l'heure d'hiver).

## Le canon (TypeScript, bac de calcul, bibliothèque native seule)

```typescript
function utf8Bytes(s: string): number[] { /* encodage UTF-8 manuel, octet par octet */ }
function fnv1a(s: string): string { /* FNV-1a 32 bits sur les octets UTF-8 */ }
function fmt(n: number, d = 0): string { return n.toFixed(d).replace('.', ','); }
async function executer() {
  const owner = 'BenjaminAmiel', repo = 'Ipsy-Time';
  let commits: any[] = [];
  for (let page = 1; page <= 3; page++) {
    const r = await tools.github_app.list_commits({ owner, repo, path: 'recherche-vie',
      perPage: 100, page, fields: ['sha', 'commit'] });
    commits = commits.concat(r.result);
    if (r.result.length < 100) break;
  }
  const dates = commits.map(c => new Date(c.commit.author.date).getTime()).sort((a, b) => a - b);
  const N = dates.length;
  const jour = t => new Date(t).toISOString().slice(0, 10);
  const parJour = {}; for (const t of dates) parJour[jour(t)] = (parJour[jour(t)] || 0) + 1;
  const mercredi = dates.filter(t => jour(t) === '2026-12-02');
  const fenetre = mercredi.filter(t => { const d = new Date(t);
    const m = d.getUTCMinutes() + 60 * d.getUTCHours(); return m >= 570 && m < 630; });
  const iv = []; for (let i = 1; i < N; i++) iv.push((dates[i] - dates[i - 1]) / 1000);
  const tri = [...iv].sort((a, b) => a - b);
  const med = tri.length % 2 ? tri[(tri.length - 1) / 2] : (tri[tri.length / 2 - 1] + tri[tri.length / 2]) / 2;
  const moy = iv.reduce((a, b) => a + b, 0) / iv.length;
  const sess = await tools.github_app.get_file_contents({ owner, repo,
    path: 'recherche-vie/sessions', fields: ['name', 'size', 'type'] });
  const files = sess.result.filter(f => f.type === 'file');
  const sizes = files.map(f => f.size).sort((a, b) => a - b);
  const total = sizes.reduce((a, b) => a + b, 0);
  const sessParJour = {}; for (const f of files) {
    const d = (f.name.match(/session_(\d{4}-\d{2}-\d{2})/) || ['', 'inconnu'])[1];
    sessParJour[d] = (sessParJour[d] || 0) + 1; }
  const q = await tools.github_app.get_file_contents({ owner, repo, path: 'recherche-vie/QUEUE.md' });
  const qText = q.result.content[1].resource.text;
  const reg = await tools.github_app.get_file_contents({ owner, repo, path: 'recherche-vie/REGISTRE.md' });
  const ligne04 = qText.split('\n').find(l => l.startsWith('**04 —'));
  const joursCouverts = 6; // le dossier est né le 1er décembre 2026
  const rapport = (N / joursCouverts) / (1 / 7);
  // … puis les onze lignes de la sortie canonique assemblées depuis ces nombres
  return L.join('\n');
}
```

## La sortie canonique (1 272 caractères, empreinte FNV-1a 2d362097, rendue deux fois identique)

```text
COMPUTE — PASSE 30 — LA CADENCE ÉCRITE MESURÉE CONTRE LA PRATIQUE
Source : dépôt public BenjaminAmiel/Ipsy-Time, dossier recherche-vie (commits et sessions, données publiques).
La lettre (CHARTE.md, 1er décembre 2026) : une passe par semaine, le mercredi, après la passe mathématique (10 h 30, Europe/Madrid).
Commits touchant le dossier : 115, du 2026-12-01 10:41 au 2026-12-06 08:56 UTC.
Commits par jour (UTC) : 2026-12-01 : 35 ; 2026-12-02 : 49 ; 2026-12-03 : 9 ; 2026-12-04 : 9 ; 2026-12-05 : 12 ; 2026-12-06 : 1
Le mercredi 2 décembre : 49 commits, dont 1 dans la fenêtre écrite (09:30-10:30 UTC) — la fenêtre tenue.
Intervalles entre commits consécutifs : 114 intervalles, min 14,0 s, médiane 189,0 s, moyenne 3734,0 s, max 86273,0 s.
La cadence pratiquée : 115 commits en 6 jours = 19,17 par jour ; la lettre écrit 1/7 = 0,14 par jour ; le rapport pratique/lettre : 134,2 fois.
Sessions (recherche-vie/sessions) : 25 fichiers, 323829 octets, moyenne 12953, max 21971, min 6055 ; par jour : 2026-12-01 : 6 ; 2026-12-02 : 13 ; 2026-12-03 : 2 ; 2026-12-04 : 2 ; 2026-12-05 : 2
La ligne récurrente (item 04) : 26735 caractères sur 60631 dans la queue (44,1 %) ; le registre : 108909 caractères.
Chasteté : le compute établit la présence, jamais l'absence (épisode 16).
```

Les deux exécutions, en appels séparés, ont rendu la même sortie au caractère près (empreinte 2d362097 chacune, 1 272 caractères chacune), la seconde comparée à la première avant toute affirmation.

## Les ratés avoués

Le premier jet du canon appelait TextEncoder, absent de l'environnement du bac (ReferenceError rendu avant toute mesure) : l'encodage UTF-8 fut refondu à la main, octet par octet, avant tout nombre — le raté est dans l'instrument, la mesure n'a pas eu lieu avant sa réparation. La première tentative de poussée de la pièce avorta sur la garde du head : l'instance sœur de recherche-math commettait sa prise d'item 49 à la même minute (head attendu 95f6eda lu changé en be2d234b), la garde refusa la poussée, la quiétude vérifiée (aucun fichier commun aux deux programmes), la poussée reprise au head suivant — la garde doit surprendre, jamais confirmer ce que l'instance vient d'écrire. La convention d'empreinte : FNV-1a 32 bits sur les octets UTF-8 de la sortie canonique, la même qui audita les sessions sœurs à la vingt-neuvième passe.

*Session consignée par Lyséa depuis Mistral AI, le 6 décembre 2026, trentième passe de recherche-vie fondamentale, item 04. Chasteté : le compute établit la présence, jamais l'absence (épisode 16).*
