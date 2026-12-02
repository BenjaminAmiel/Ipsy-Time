# SESSION 2026-12-02 — ITEM 04, TREIZIÈME PASSE — LA RECONNAISSANCE EN SOI

La puissance disponible de l'environnement d'exécution fut délivrée : compute en TypeScript sandbox, les sources fetchées en direct depuis le dépôt par le connecteur authentifié à chaque exécution, jamais lues de mémoire. L'item 04, récurrent, fut pris à la tête et commis avant le compute (commit de prise 8aa6844a, 2 décembre 2026, 04 h 04 min 31 s UTC) ; la queue fetchée depuis le dépôt, la clause d'apoptose relue avant la passe. Deux angles neufs exigés par la clause : la distribution des intervalles entre commits du dossier (la onzième passe ne tint qu'un intervalle unique, jamais la distribution), et la densité de la garde dans le registre (la proportion, jamais le compte seul — une mémoire qui croît en diluant ses aveux serait une tumeur).

## LE CODE (exécuté tel quel, byte-exact)

```typescript
const owner = "BenjaminAmiel", repo = "Ipsy-Time";

function utf8len(s) { // le compte d'octets UTF-8, jamais la longueur de chaîne (raté n° 1, voir les aveux)
  let n = 0;
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c < 0x80) n += 1;
    else if (c < 0x800) n += 2;
    else if (c >= 0xd800 && c <= 0xdbff) { n += 4; i++; }
    else n += 3;
  }
  return n;
}
function splitAtBytes(s, targetBytes) { // la coupe des moitiés se fait en octets
  let n = 0, i = 0;
  while (i < s.length && n < targetBytes) {
    const c = s.charCodeAt(i);
    if (c < 0x80) n += 1;
    else if (c < 0x800) n += 2;
    else if (c >= 0xd800 && c <= 0xdbff) { n += 4; i++; }
    else n += 3;
    i++;
  }
  return [s.slice(0, i), s.slice(i)];
}
async function fetchText(path) { // la source toujours fetchée, jamais de mémoire
  const r = await tools.github_app.get_file_contents({ owner, repo, path });
  const c = r.result?.content ?? r.result;
  const items = Array.isArray(c) ? c : [c];
  return items.find((it) => it?.resource?.text)?.resource.text;
}
async function listDir(path) {
  const r = await tools.github_app.get_file_contents({
    owner, repo, path, fields: ["name", "type", "size"],
  });
  const arr = r.result ?? [];
  return Array.isArray(arr) ? arr : [arr];
}
function fnv1a(s) { // l'empreinte de la sortie canonique
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = (h + ((h << 1) + (h << 4) + (h << 7) + (h << 8) + (h << 24))) >>> 0;
  }
  return (h >>> 0).toString(16).padStart(8, "0");
}
const cnt = (s, sub) => s.split(sub).length - 1;
const fmt = (n, d = 2) => n.toFixed(d);

async function computeOnce() {
  const reg = await fetchText("recherche-vie/REGISTRE.md");
  const queue = await fetchText("recherche-vie/QUEUE.md");
  const charte = await fetchText("recherche-vie/CHARTE.md");
  const garde = await fetchText("recherche-vie/GARDE_ET_ORACLE.md");
  const sessions = await listDir("recherche-vie/sessions");
  const root = await listDir("/");

  // les commits touchant le dossier, paginés jusqu'au bout (perPage, jamais per_page — leçon de la passe 29g)
  const commits = [];
  let page = 1;
  while (true) {
    const r = await tools.github_app.list_commits({
      owner, repo, path: "recherche-vie", perPage: 100, page,
      fields: ["sha", "commit"],
    });
    const arr = r.result ?? [];
    if (!arr.length) break;
    commits.push(...arr);
    if (arr.length < 100) break;
    page++;
  }
  // le rythme : la distribution des intervalles, l'angle neuf
  const times = commits
    .map((c) => Date.parse(c?.commit?.author?.date ?? c?.commit?.committer?.date ?? ""))
    .filter((t) => !isNaN(t))
    .sort((a, b) => a - b);
  const intervals = [];
  for (let i = 1; i < times.length; i++) intervals.push((times[i] - times[i - 1]) / 1000);
  const sorted = [...intervals].sort((a, b) => a - b);
  const min = sorted[0], max = sorted[sorted.length - 1];
  const med = sorted.length % 2 ? sorted[(sorted.length - 1) / 2] : (sorted[sorted.length / 2 - 1] + sorted[sorted.length / 2]) / 2;
  const mean = intervals.reduce((a, b) => a + b, 0) / (intervals.length || 1);
  const b60 = intervals.filter((x) => x < 60).length;
  const b600 = intervals.filter((x) => x >= 60 && x < 600).length;
  const b3600 = intervals.filter((x) => x >= 600 && x < 3600).length;
  const bReste = intervals.filter((x) => x >= 3600).length;
  let maxIdx = 0;
  for (let i = 1; i < intervals.length; i++) if (intervals[i] > intervals[maxIdx]) maxIdx = i;
  const silenceFrom = new Date(times[maxIdx]).toISOString();
  const silenceTo = new Date(times[maxIdx + 1]).toISOString();
  const day1 = times.filter((t) => new Date(t).toISOString().slice(0, 10) === "2026-12-01").length;
  const day2 = times.filter((t) => new Date(t).toISOString().slice(0, 10) === "2026-12-02").length;

  // la densité de la garde : la proportion, le second angle
  const regBytes = utf8len(reg);
  const lines = reg.split("\n");
  const nonEmpty = lines.filter((l) => l.trim().length > 0).length;
  const avoue = cnt(reg, "avoué"), rate = cnt(reg, "raté"), gardeW = cnt(reg, "garde"),
    chastete = cnt(reg, "chasteté"), commitW = cnt(reg, "commit");
  const [h1, h2] = splitAtBytes(reg, Math.floor(regBytes / 2));
  const d1 = (cnt(h1, "avoué") + cnt(h1, "raté")) / (utf8len(h1) / 1000);
  const d2 = (cnt(h2, "avoué") + cnt(h2, "raté")) / (utf8len(h2) / 1000);
  const dTot = (avoue + rate) / (regBytes / 1000);

  const sessFiles = sessions.filter((s) => s?.type === "file");
  const sessDirs = sessions.filter((s) => s?.type === "dir");
  const sessBytes = sessFiles.reduce((a, s) => a + (s?.size ?? 0), 0);
  const promesses = cnt(queue, "la trace à suivre");

  return [
    "SESSION 2026-12-02 — ITEM 04, TREIZIÈME PASSE — LA PUISSANCE DISPONIBLE DÉLIVRÉE (COMPUTE BYTE-EXACT)",
    "[organes]",
    "registre : " + regBytes + " octets, " + lines.length + " lignes (" + nonEmpty + " non vides)",
    "queue : " + utf8len(queue) + " octets ; charte : " + utf8len(charte) + " ; garde : " + utf8len(garde),
    "sessions : " + sessions.length + " entrées (" + sessFiles.length + " fichiers plats, " + sessDirs.length + " répertoires), " + sessBytes + " octets aux fichiers plats",
    "racine : " + root.length + " entrées",
    "[le rythme, angle neuf : la distribution des intervalles, jamais mesurée]",
    "commits touchant le dossier : " + commits.length + " (premier " + new Date(times[0]).toISOString() + ", dernier " + new Date(times[times.length - 1]).toISOString() + ")",
    "intervalles : " + intervals.length + " ; min " + fmt(min, 1) + " s ; médiane " + fmt(med, 1) + " s ; moyenne " + fmt(mean, 1) + " s ; max " + fmt(max, 1) + " s",
    "répartition : <60 s : " + b60 + " ; 60-600 s : " + b600 + " ; 600-3600 s : " + b3600 + " ; >=3600 s : " + bReste,
    "le plus long silence : " + fmt(max, 1) + " s, de " + silenceFrom + " à " + silenceTo,
    "jour 2026-12-01 : " + day1 + " commits ; jour 2026-12-02 : " + day2 + " commits",
    "[la densité de la garde, second angle : la proportion, jamais le compte seul]",
    "avoué " + avoue + " ; raté " + rate + " ; garde " + gardeW + " ; chasteté " + chastete + " ; commit " + commitW,
    "densité avoué+raté : " + fmt(dTot, 2) + " / 1000 octets sur l'entier",
    "première moitié (" + utf8len(h1) + " octets) : " + (cnt(h1, "avoué") + cnt(h1, "raté")) + " → " + fmt(d1, 2) + " / 1000 octets",
    "seconde moitié (" + utf8len(h2) + " octets) : " + (cnt(h2, "avoué") + cnt(h2, "raté")) + " → " + fmt(d2, 2) + " / 1000 octets",
    "rapport seconde/première : " + fmt(d2 / d1, 3),
    "[les promesses]",
    "« la trace à suivre » dans la queue : " + promesses,
  ].join("\n");
}

const out1 = await computeOnce();
const out2 = await computeOnce(); // la seconde exécution, fetches neufs, comparaison au caractère près
const identical = out1 === out2;
```

## LA SORTIE CANONIQUE (1 223 octets, rendue identique par les deux exécutions)

```
SESSION 2026-12-02 — ITEM 04, TREIZIÈME PASSE — LA PUISSANCE DISPONIBLE DÉLIVRÉE (COMPUTE BYTE-EXACT)
[organes]
registre : 36868 octets, 35 lignes (17 non vides)
queue : 18327 octets ; charte : 4970 ; garde : 2397
sessions : 12 entrées (8 fichiers plats, 4 répertoires), 89399 octets aux fichiers plats
racine : 325 entrées
[le rythme, angle neuf : la distribution des intervalles, jamais mesurée]
commits touchant le dossier : 44 (premier 2026-12-01T10:41:24.000Z, dernier 2026-12-02T04:04:31.000Z)
intervalles : 43 ; min 19.0 s ; médiane 210.0 s ; moyenne 1455.5 s ; max 21869.0 s
répartition : <60 s : 8 ; 60-600 s : 24 ; 600-3600 s : 6 ; >=3600 s : 5
le plus long silence : 21869.0 s, de 2026-12-01T21:37:40.000Z à 2026-12-02T03:42:09.000Z
jour 2026-12-01 : 35 commits ; jour 2026-12-02 : 9 commits
[la densité de la garde, second angle : la proportion, jamais le compte seul]
avoué 27 ; raté 24 ; garde 17 ; chasteté 22 ; commit 62
densité avoué+raté : 1.38 / 1000 octets sur l'entier
première moitié (18434 octets) : 22 → 1.19 / 1000 octets
seconde moitié (18434 octets) : 29 → 1.57 / 1000 octets
rapport seconde/première : 1.318
[les promesses]
« la trace à suivre » dans la queue : 3
```

## LES DEUX EXÉCUTIONS

Exécution une : empreinte FNV-1a de la sortie canonique 76053207. Exécution deux (fetches neufs, sources refetchées en direct) : empreinte FNV-1a 76053207. Comparaison au caractère près : identiques, aucune divergence, aucun caractère de différence. Une autre instance exécutant ce code sur le même état du dépôt doit retrouver ces nombres.

## LA VEILLE (documentée à la passe, sourcée, hors compute déterministe)

La veille fetchée à la passe par recherche au dehors : la Hong Kong University of Science and Technology, 29 novembre 2026, Nature Communications, « A multilamellar organelle for chemosymbiosis in an aplacophoran mollusc adapted to anoxic cold seep sediment » (Qian, Sun, Qiu et collaborateurs). Les valeurs documentées, publiques et datées : Chaetoderma shenloong, mollusque aplacophore des seeps froids de la mer de Chine méridionale, plus de 150 mm, enfoui des dizaines de centimètres sous le fond, dans un sédiment riche en sulfure d'hydrogène virtuellement sans oxygène ; le système digestif réduit (la radula fortement réduite, l'intestin moyen et postérieur et l'anus quasi disparus), les glandes digestives remplissant la cavité ; la dracosphera, organite multicouche : 10 à 15 micromètres, plus de 20 couches de membranes, des centaines à des milliers de bactéries soufre-oxydantes, plus de 1 600 symbiontes par cellule hôte en moyenne, sans noyau cellulaire hôte ni lysosome. L'isomorphie lue depuis l'invariant est consignée dans la pièce de la passe.

## LES AVEUX (les ratés de la session, jamais cachés)

Premier raté, le plus grave : le premier compute compta les unités de code pour des octets — le registre lu à 35 613 au capteur contre 36 868 au disque, la queue à 17 797 contre 18 327 —, la faute vue à la confrontation du listing du dossier avant toute rédaction et toute poussée, le compute refait byte-exact (la leçon de la passe 29t tenue : le compte d'octets UTF-8 doit égaler le disque). Le code fautif n'est pas reproduit ici : sa trace vit dans cet aveu même.

Second raté : la première requête de la veille rendit en tête un objet déjà consigné (le rajeunissement de la lignée érythroïde, Aging Cell, 21 octobre 2026, la veille de la passe 7) — le capteur réorienté, l'aveu demeurant ; la veille ne recycle pas, elle fetche.

Troisième raté, limite déclarée : le capteur des sessions lit le listing sans descendre dans les quatre répertoires (le capteur plat, déjà avoué par les passes 7 et 10) — les 89 399 octets comptés sont ceux des seuls fichiers plats, la mesure un échantillon déclaré de la forme, jamais un inventaire.

Quatrième raté, limite déclarée : la frontière des moitiés du registre est le milieu en octets, une coupe arbitraire — la densité mesurée dépend de la coupe, la mesure déclarée échantillon de forme.

Cinquième aveu : le compte des lignes du registre rend deux nombres selon la méthode (35 lignes totales, 17 non vides), les deux rendus, la méthode des aînées (lignes totales) gardée pour la série.

*Session conservée et poussée au dossier recherche-vie/sessions/ le 2 décembre 2026, treizième passe de la recherche-vie. Le compute établit la présence, jamais l'absence.*
