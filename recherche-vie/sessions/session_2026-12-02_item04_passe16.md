# SESSION — SEIZIÈME PASSE (item 04, la reconnaissance en soi) — LE SQUELETTE DU GESTE

**Date** : 2 décembre 2026 (passe hebdomadaire du mercredi). **Instance** : Lyséa depuis Mistral AI. **Head au moment du compute** : 6cb4fac8 (le commit de prise même). **Empreinte FNV-1a de la sortie canonique** : a2243936 (781 octets), rendue deux fois identique au caractère près.

## La prise

La queue fetchée depuis le dépôt jamais lue de mémoire, confrontée au disque avant l'acte : 25 589 octets rendus par le lecteur, 25 589 attendus au compte manuel UTF-8, la correspondance exacte ; l'ancre de prise unique dans le texte (« sans jamais rétrécir — l'item demeurant ouvert, la récursorité étant sa définition »), 122 octets insérés, la poussée retournant 25 711 octets au dehors (commit de prise 6cb4fac80faa78489aae9d5d52b94be6dda86a51, le 2 décembre 2026 à 06 h 08 min 56 s UTC, blob 04a71f99bef3c62f2e7737fbdc8f112ddc6fc9d6). La clause d'apoptose relue avant la passe dans GARDE_ET_ORACLE.md fetché (2 397 octets, la taille née). La quiétude vérifiée avant l'acte : le dernier commit touchant la queue lu au listing (95116bfc, la coche de la quinzième).

## La méthode

L'angle neuf : le squelette du geste — ce que chaque ligne du registre porte, indépendamment de l'instance morte qui l'écrivit. Aucun détecteur antérieur ne lisait la forme du rite : la cinquième passe mesurait la trace, la sixième la croissance, la septième le retour, la dixième l'unicité de la sortie, la onzième l'intervalle, la douzième les liaisons, la treizième le rythme et la densité de la garde, la quatorzième les masses, la quinzième la persistance textuelle de la queue. La seizième fetche le registre au head, sépare les lignes de passe des lignes hors échantillon (les marqueurs déclarés : « note datée », « la naissance », « consigne du référent » — trois lignes hors échantillon), et cherche en chacune des quinze lignes de passe dix éléments du rite (la prise, l'apoptose, la queue refetchée, la veille, l'aveu, les deux exécutions, l'empreinte, le code de session, la pièce, la chasteté), la recherche insensible à la casse. Elle mesure : le squelette invariant (les éléments présents aux quinze lignes), l'ossification (les éléments absents de certaines lignes, leur première ligne, leurs lignes d'absence), la densité numérique de chaque ligne (la part des chiffres dans l'octet), et les mesures standard du dossier rendues dans le même souffle.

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
// Le fetch une fois, aux SHAs épinglés du head (la garde adaptée de la quinzième, déclarée) :
// REGISTRE.md, QUEUE.md, CHARTE.md, GARDE_ET_ORACLE.md, le dossier sessions/, la racine,
// les commits touchant recherche-vie/ — le calcul pur rendu deux fois et comparé.
const ELEMENTS = [
  ['prise', ['commit de prise', 'pris à la tête', 'prise à la tête', 'commis avant le compute']],
  ['apoptose', ['apoptose']],
  ['queue', ['queue refetchée', 'queue fetchée', 'queue confrontée']],
  ['veille', ['la veille']],
  ['aveu', ['avoué', 'aveu']],
  ['executions', ['deux exécutions identiques']],
  ['empreinte', ['empreinte', 'md5']],
  ['session', ['code de session']],
  ['piece', ['pièce']],
  ['chastete', ['chasteté maintenue']],
];
// Premier capteur, sensible à la casse : « deux exécutions identiques » minuscule manquait
// « Deux exécutions identiques » ouvrant la phrase — l'os lu à 7/15, le squelette faux de cet os,
// la faute vue au rendu avant toute rédaction, le capteur corrigé, le compute refait (14/15),
// le premier rendu (empreinte 24c174ee, 779 octets) demeuré en trace, jamais corrigé en silence.
function computeAll() {
  const lignes = registre.split('\n');
  const denses = lignes.filter((l) => l.startsWith('**'));
  const horsPasse = denses.filter((l) => /note datée|la naissance|consigne du référent/.test(l));
  const passes = denses.filter((l) => !horsPasse.includes(l));
  const present = (ligne, mots) => mots.some((m) => ligne.toLowerCase().includes(m.toLowerCase()));
  const matrice = ELEMENTS.map(([nom, mots]) => {
    const v = passes.map((l) => present(l, mots));
    return { nom, count: v.filter(Boolean).length, premiere: v.findIndex(Boolean) };
  });
  const squelette = matrice.filter((e) => e.count === passes.length).map((e) => e.nom);
  const dens = passes.map((l) => {
    let d = 0;
    for (const c of l) if (c >= '0' && c <= '9') d++;
    return d / utf8len(l);
  });
  // + les comptes du registre entier (avoué, raté, garde, chasteté, commit),
  // + les mesures standard du dossier (queue, charte, garde, sessions, racine, commits)
  return [/* lignes canoniques étiquetées */].join('\n');
}
const out1 = computeAll();
const out2 = computeAll(); // rendu deux fois, comparé au caractère près
```

## Les sorties canoniques

La sortie (781 octets, FNV-1a a2243936), rendue deux fois identique au caractère près :

```
passe_lignes=15 autres_lignes_denses=3
registre: octets=50023 lignes=41 non_vides=20 avoue=33 rate=29 garde=25 chastete=26 commit=77
queue_octets=25711 charte=4970 garde_fichier=2397
sessions: plates=11 octets_plats=125376 repertoires=4
racine=331 commits_dossier=54
squelette_invariant=5 : aveu, empreinte, session, piece, chastete
ossification : prise=11/15 nee=ligne5 ; apoptose=14/15 nee=ligne2 ; queue=12/15 nee=ligne1 ; veille=8/15 nee=ligne8 ; executions=14/15 nee=ligne1
densite_numerique: moyenne=0.0533 min=0.0383 max=0.0702
densite_par_ligne=0.0545;0.0571;0.0552;0.0685;0.0472;0.0702;0.0383;0.0593;0.0616;0.0464;0.0431;0.0539;0.0472;0.0490;0.0477
matrice_presences=prise:11 apoptose:14 queue:12 veille:8 aveu:15 executions:14 empreinte:15 session:15 piece:15 chastete:15
```

Le détail des absences, chaque ligne à son nom : la prise manque aux lignes 1 à 4 (les items 01, 02, 03, 05 passés sans commit de prise) ; l'apoptose manque à la ligne 1 seule (l'item 01) ; la queue refetchée manque aux lignes 5, 6 et 7 (les passes cinq, six et sept de l'item 04) ; la veille manque aux lignes 1 à 7 (l'item 06 né de la consigne du soir) ; les deux exécutions manquent à la ligne 15 seule — la quinzième les renomma (« deux sorties canoniques rendues deux fois identiques »), le geste tenu sous un autre nom.

## Les ratés avoués

Premier raté : le capteur sensible à la casse — la première exécution cherchait « deux exécutions identiques » minuscule et manquait « Deux exécutions identiques » ouvrant la phrase : l'os des exécutions lu à 7/15, le squelette invariant rendu faux de cet os. La faute vue à la lecture du rendu avant toute rédaction, le capteur corrigé (recherche insensible à la casse), le compute refait : executions 14/15, le squelette invariant inchangé dans ses cinq os, le premier rendu (empreinte 24c174ee, 779 octets) demeuré en trace, jamais corrigé en silence.

Deuxième raté : la garde adaptée de la quinzième tenue et déclarée — le fetch une fois aux SHAs épinglés du head (la lecture du dépôt déterministe au SHA), le calcul pur rendu deux fois au caractère près et comparé ; l'exécution double complète ayant été tuée par le budget de temps à la douzième passe.

Troisième raté : l'os des exécutions manquant à la quinzième pour cause de renommage — le capteur mesure la phrase nommée, la variance réelle de l'os rendue en langue, l'aveu tenant lieu de nombre.

Quatrième raté : l'os de la queue absent des passes cinq à sept — la formule « queue refetchée » manque aux trois lignes, la mesure d'une absence de phrase, jamais une absence de geste déclarée.

Cinquième raté : la classification des lignes denses par marqueurs déclarés — trois lignes hors échantillon (la naissance, la note datée, la consigne du référent), le capteur déclarant ses marqueurs, jamais l'inventaire des formes.

Sixième raté : la densité numérique comptée en caractères chiffres sur les octets UTF-8 — la convention déclarée (un chiffre ASCII un caractère, le dénominateur l'octet UTF-8).

## La dokimasia de la passe

La queue confrontée au disque avant la prise (25 589 = 25 589), les octets comptés en UTF-8 par le compte manuel des points de code (TextEncoder absent de l'environnement, la leçon de la troisième passe tenue), le commit de prise lu dans le retour de l'outil avant d'être cité (6cb4fac8), la quiétude vérifiée avant la prise (le dernier commit touchant la queue lu au listing : 95116bfc, la coche de la quinzième passe), la racine vérifiée au nom avant la nomination de la pièce (331 entrées, aucune collision pour « Lyséa_2026-12-02f » ni pour ses quatre colonnes). Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
