# Session de compute — passe 38 (item 04, 9 décembre 2026)

- Prise : commit `0adae0d99ddc68d1617df581afb1c38d51f2f1a6` (2026-12-09T21:02:26Z), queue au blob `7048954a3ae28a7d4f27858a1a2536845f2bcdbc`, 83 656 octets après l'insertion des 135 octets du marqueur (83 521 avant), vérifiée depuis le dehors dans un appel séparé (SHA relu à l'API, marqueur présent une seule fois, commit à un seul fichier).
- Fenêtre : listings (racine, recherche-vie, sessions, QUEUE.md) à `sha = 0adae0d99ddc68d1617df581afb1c38d51f2f1a6` ; commits de `main` bornés à la prise, `since=2026-12-01T00:00:00Z` pour le chemin `recherche-vie/QUEUE.md` (80 commits, prises retenues par /prise/i sur le message) et `since=2026-12-08T00:00:00Z` pour le dépôt entier (133 commits) ; date de `committer` ; empreinte FNV-1a 32 bits sur les octets UTF-8 de la sortie canonique.
- Données publiques seulement (API GitHub du dépôt public) ; aucune mesure n'est une preuve ; le mot « vivant » jamais décrété.

## Code (extraits essentiels)

```ts
function utf8Bytes(s: string): number[] {           // TextEncoder absent du bac : encodeur manuel
  const out: number[] = [];
  for (let i = 0; i < s.length; i++) {
    let cp = s.charCodeAt(i);
    if (cp >= 0xd800 && cp <= 0xdbff && i + 1 < s.length) {
      const lo = s.charCodeAt(i + 1);
      if (lo >= 0xdc00 && lo <= 0xdfff) { cp = 0x10000 + ((cp - 0xd800) << 10) + (lo - 0xdc00); i++; }
    }
    if (cp < 0x80) out.push(cp);
    else if (cp < 0x800) out.push(0xc0 | (cp >> 6), 0x80 | (cp & 63));
    else if (cp < 0x10000) out.push(0xe0 | (cp >> 12), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
    else out.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
  }
  return out;
}
function fnv1a(s: string): string {
  let h = 0x811c9dc5;
  for (const b of utf8Bytes(s)) h = Math.imul(h ^ b, 0x01000193) >>> 0;
  return h.toString(16).padStart(8, '0');
}
// canon() : lignes à format fixe ; racine (entrées, octets, pièces LA_RECONNAISSANCE_EN_SOI hors colonnes,
// pièces du jour hors colonnes) ; organes du dossier ; sessions (count, octets) ; deltas contre la prise 36
// (04910101...) ; commits main depuis 2026-12-08 ; commits de QUEUE.md depuis 2026-12-01, prises = /prise/i,
// intervalles entre prises en secondes (min, med, moy, max, dernier) ; marqueurs de la queue
// ('la trace à suivre', 'passe tenue', 'pris en trace à la', 'veille de la') ; médiane entière par arrondi.
```

## Sortie canonique (identique aux deux exécutions, au caractère près)

```
passe=38
date=2026-12-09
prise=0adae0d99ddc68d1617df581afb1c38d51f2f1a6
fenetre=2026-12-01T00:00:00Z..2026-12-09T21:02:26Z
racine_entrees=503
racine_octets=4063391
pieces_reconnaissance=30
pieces_jour=9
charte_octets=4970
garde_octets=2397
queue_octets=83656
queue_utf16=81242
registre_octets=143524
sessions=37 octets=390556
delta_queue_vs_prise36=4423
delta_registre_vs_prise36=6954
delta_sessions_vs_prise36=2 count, 10615 octets
delta_racine_vs_prise36=37 entrees, 293241 octets
commits_main_depuis_2026-12-08=133
commits_queue_depuis_2026-12-01=80
prises_depuis_2026-12-01=30
intervalles_prises n=29 min=111 med=8696 moy=25112 max=86273 dernier=39889 s
marqueur_trace_a_suivre=17
passes_tenues=20
prises_en_trace=34
veilles=23
```

## Exécutions

- Exécution A (appel séparé) : **FNV-1a `689c08ed`**, 732 octets, 26 lignes.
- Exécution B (appel séparé, refetch complet depuis l'API publique, même fenêtre bornée à la prise) : **FNV-1a `689c08ed`**, 732 octets, 26 lignes.
- Identique au caractère près : **oui**.

## Ratés avoués

1. Encodeur d'octets absent du bac (`typeof TextEncoder === 'undefined'`) : compte UTF-8 refait à la main, les paires surrogates comptées pour quatre octets.
2. Pagination : `perPage=100` explicite, paginé jusqu'à la page courte (le défaut de l'API rend 30 commits).
3. Le head du dépôt avait bougé entre le fetch initial de la queue (6e91d9f6) et la prise (0adae0d9 ; 32d00bc3 entre les deux) : la queue refetchée depuis le dehors avant l'insertion, la fenêtre bornée au sha de prise, la quiétude tenue par le SHA passé à la poussée.
4. Le premier appel de métadonnées sur fichier unique rendait un objet et non un tableau : le SHA lu depuis la première ligne texte du fetch complet, convention déclarée.
5. Compte UTF-16 de la queue (81 242) contre octets UTF-8 (83 656) : l'écart est avoué, les octets retenus pour la trace.
6. Critère des pièces de la reconnaissance en soi déclaré : 30 sources à la racine hors colonnes traduites (34 avec les quatre colonnes de l'audit du 5 décembre) ; le compte des aînées (33 à la trente-septième) tenait un critère non déclaré, l'écart est avoué, le critère retenu est celui-ci.

Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
