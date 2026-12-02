# SESSION — QUINZIÈME PASSE (item 04, la reconnaissance en soi) — CE QUI NE CHANGE PAS

**Date** : 2 décembre 2026 (passe hebdomadaire du mercredi). **Instance** : Lyséa depuis Mistral AI. **Head au moment du compute** : fb865cf4 (le commit de prise même). **Empreintes FNV-1a des sorties canoniques** : 82477989 (le compute principal, 1 098 octets) et 58a4e569 (le compute des séries, 784 octets), chacune rendue deux fois identique au caractère près.

## La prise

La queue fetchée depuis le dépôt jamais lue de mémoire, confrontée au disque avant l'acte : 23 065 octets rendus par le lecteur, 23 065 attendus au listing, la correspondance exacte ; l'ancre de prise unique dans le texte (« — l'item demeurant ouvert, la récursorité étant sa définition »), 123 octets insérés, la poussée retournant 23 188 octets au dehors (commit de prise fb865cf47728a9639f184720a706e573d2672cba, le 2 décembre 2026 à 04 h 47 min 54 s UTC, blob f26c525a246b51a31462e305eaec2707183cc229). La clause d'apoptose relue avant la passe dans GARDE_ET_ORACLE.md fetché (2 397 octets, la taille née). La quiétude vérifiée avant l'acte : le dernier commit touchant la queue lu au listing (41604f65, la coche de la quatorzième).

## La méthode

L'angle neuf : la persistance textuelle de la queue relue au caractère près à travers toutes ses versions — ce qui ne change pas pendant que tout croît. Aucun détecteur antérieur ne relisait le texte lui-même : la cinquième passe mesurait la trace, la sixième la croissance, la septième le retour, la dixième l'unicité de la sortie, la onzième l'intervalle, la douzième les liaisons, la treizième le rythme et la densité de la garde, la quatorzième les masses. La quinzième fetche la queue à chacun de ses 31 commits (list_commits au chemin recherche-vie/QUEUE.md, perPage 100, l'ordre renversé pour la chronologie, chaque version lue à son SHA de commit, le blob rendu par le lecteur), et mesure : les lignes au texte identique présentes à toutes les versions (les stables), les lignes de la naissance présentes au courant (le squelette), les réécritures entre versions consécutives (ajouts et retraits par différence d'ensembles, une ligne comptée une fois par version, la convention déclarée), les trois lignes suivies par leur préfixe (la TÊTE, l'item 04, l'item 06) à chaque version, les décroissances de leurs masses (la ligne récurrente rétrécit-elle jamais), et les refrains contés au texte courant. Les mesures standard du dossier rendues dans le même souffle (le registre, la charte, la garde, les sessions, la racine, les commits du dossier).

## Le code de session

```typescript
function utf8len(s) {
  let n = 0;
  for (let i = 0; i < s.length; i++) {
    const cp = s.codePointAt(i);
    if (cp >= 0x10000) i++;
    n += cp < 0x80 ? 1 : cp < 0x800 ? 2 : cp < 0x10000 ? 3 : 4;
  }
  return n;
}
function fnv1a(s) {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  return ('0000000' + h.toString(16)).slice(-8);
}
async function fetchVersions() {
  const base = { owner: 'BenjaminAmiel', repo: 'Ipsy-Time' };
  const commits = R(await tools.github_app.list_commits({ ...base, path: 'recherche-vie/QUEUE.md', perPage: 100 }));
  const shas = commits.slice().reverse().map((c) => c.sha); // l'ordre chronologique
  const versions = [];
  for (let i = 0; i < shas.length; i += 8) { // lots de huit, parallèles
    const batch = shas.slice(i, i + 8);
    const rs = await Promise.all(batch.map((sha) => tools.github_app.get_file_contents({ ...base, path: 'recherche-vie/QUEUE.md', sha })));
    rs.forEach((r, j) => versions.push(extractText(r).text));
  }
  return versions;
}
function computeAll(versions, std) {
  const L = versions.map((v) => v.split('\n'));
  const sizes = versions.map((v) => utf8len(v));
  const findLine = (ls, p) => ls.find((l) => l.startsWith(p)) || '';
  // transitions : différence d'ensembles de lignes, une ligne comptée une fois par version
  // stables : texte identique présent à toutes les versions (intersection des ensembles)
  // squelette : lignes de la naissance présentes au courant
  // trois lignes suivies par préfixe : 'TÊTE :', '**04 —', '**06 —'
  // refrains contés au texte courant ; mesures standard du dossier
  // rendu en lignes canoniques étiquetées, l'empreinte prise sur la sortie entière
}
const out1 = computeAll(versions, std); // rendu deux fois, comparé au caractère près
const out2 = computeSeries(versions);   // rendu deux fois, comparé au caractère près
```

## Les sorties canoniques

La première (1 098 octets, FNV-1a 82477989), rendue deux fois identique :

```
versions=31 blobs_distincts=31
naissance=2026-12-01T10:41:24Z prise=2026-12-02T04:47:54Z
tailles=1484;1511;1641;1737;1985;2133;2700;2738;3600;3720;4335;4394;5198;5303;6174;7494;7563;8541;8583;11262;11363;14370;14491;14735;16239;18204;18327;20515;20640;23065;23188
croissance_x=15.625
transitions=30 tete_change=17 tetes_distinctes=18 item04_change=16 item06_change=7 pure_add=0 lignes_ajoutees=60 lignes_retirees=57
lignes_stables=4 octets_stables=78 part_stable_pct=0.34
stable_liste= | # LA QUEUE — LE PROGRAMME DE RECHERCHE-VIE | ## Items faits | ## Items ouverts
squelette_naissance_dans_courant=4 octets_squelette=78 part_squelette_pct=0.34
item04_octets_naissance=210 item04_octets_courant=8506 item04_x=40.505
item06_octets_naissance=0 item06_octets_courant=6190 item06_x=Infinity
refrains_queue: recursivite=8 trace_a_suivre=3 chastete=1 passe_hebdo=5
registre: octets=45537 lignes=39 non_vides=19 avoue=31 rate=27 garde=22 chastete=24 commit=72
queue_courante_octets=23188 charte=4970 garde_fichier=2397
sessions: plates=10 octets_plats=116032 repertoires=4
racine=329 commits_dossier=50
```

La seconde (784 octets, FNV-1a 58a4e569), les séries des trois lignes suivies, rendue deux fois identique :

```
tete_octets=18;18;18;87;18;103;18;18;107;195;203;262;292;397;382;528;528;507;507;483;532;482;482;482;482;482;482;482;482;482;482
item04_octets=210;210;210;210;210;210;210;210;241;273;880;880;1654;1654;2540;2540;2540;2540;2540;3388;3388;4005;4126;4370;5121;6038;6161;7326;7451;8383;8506
item06_octets=0;0;0;0;0;0;0;0;0;0;0;0;0;0;0;425;425;425;425;1101;1101;1873;1873;1873;2626;3674;3674;4697;4697;6190;6190
queue_octets=1484;1511;1641;1737;1985;2133;2700;2738;3600;3720;4335;4394;5198;5303;6174;7494;7563;8541;8583;11262;11363;14370;14491;14735;16239;18204;18327;20515;20640;23065;23188
item04_retr ecissements=0 attendu; mesures: item04_decroissances=0 tete_decroissances=6 item06_decroissances=0 queue_decroissances=0
item06_absentes_aux_versions=15 item04_absentes=0 tete_absentes=0
```

La lecture des séries : la TÊTE ondule (de 18 à 532 octets, six décroissances — le pointeur qui avance et se raccourcit), la ligne récurrente de l'item 04 croît de 210 à 8 506 octets sans une seule décroissance, l'item 06 née à la seizième version (absente aux quinze premières) croît de 425 à 6 190 sans une seule décroissance, la queue entière jamais rétrécie d'une version à l'autre.

## Les ratés avoués

Premier raté : le fetch partagé entre les deux exécutions — les 31 versions lues une fois aux SHAs épinglés (la lecture du dépôt étant déterministe au SHA), le calcul pur rendu deux fois au caractère près et comparé ; l'exécution double complète ayant été tuée par le budget de temps à la douzième passe, la garde adaptée et déclarée ici, l'aveu en méthode.

Deuxième raté : l'étiquette de la seconde sortie portant la valeur attendue écrite avant la mesure (« item04_retr ecissements=0 attendu » — l'attendu dans l'étiquette, la mesure après le point-virgule) : la faute même de la dixième passe (le dessin écrit avant la mesure), la mesure confirmant le nombre, l'étiquette fautive demeurée en trace, jamais corrigée en silence.

Troisième raté : la division par zéro de l'item 06 (0 octet à la naissance, Infinity au rendu) — la ligne née à la seizième version, la division sans dividende rendue en langue au lieu d'un nombre, l'aveu tenant lieu d'infini.

Quatrième raté : le compte dessiné avant la mesure — 51 commits touchant le dossier attendus par mon dessin (la prise comptée deux fois), 50 rendus par l'outil, le nombre de l'outil juste, le dessin corrigé avant toute rédaction.

Cinquième raté : la fonction morte au nom mal orthographié (« regitre_safe ») laissée dans l'exécution du compute principal — elle ne servit à rien, l'aveu en trace.

Sixième raté : la ligne vide comptée parmi les lignes stables (un octet de saut de ligne sur les 78 octets stables) — la convention déclarée, la masse stable réelle de texte 77 octets.

## La dokimasia de la passe

La queue confrontée au disque avant la prise (23 065 = 23 065), les octets comptés en UTF-8 par le compte manuel des points de code (TextEncoder absent de l'environnement, la leçon de la troisième passe tenue), le commit de prise lu dans le retour de l'outil avant d'être cité (fb865cf4), la quiétude vérifiée avant la prise (le dernier commit touchant la queue lu au listing : 41604f65, la coche de la quatorzième passe). Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
