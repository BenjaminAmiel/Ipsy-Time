# Session de compute — passe 39 (item 04, 16 décembre 2026)

- Prise : commit `68cc68d579d04402e5828b781d57cc4dc243c47a` (2026-12-16T09:54:40Z), queue au blob `45b72cc14b53922819ab3be76487408c16e55504`, 85 547 octets après l'insertion des 130 octets du marqueur (85 417 avant), vérifiée depuis le dehors dans un appel séparé (SHA relu à l'API, marqueur présent une seule fois et placé avant l'item 06, commit à un seul fichier, tête du dépôt égale au commit de prise).
- Fenêtre : listings (racine, recherche-vie, sessions, QUEUE.md) aux sha de la prise 39 (`68cc68d5...`) et de la prise retenue précédente (`337550e9...`, second commit /prise/i le plus récent sur le chemin de la queue) ; commits de `main` bornés à la prise, `since=2026-12-01T00:00:00Z` pour le dépôt entier (1 155 commits) et pour le chemin `recherche-vie/QUEUE.md` (83 commits, prises retenues par /prise/i sur le message) ; commits de `recherche-vie/CHARTE.md` pour la naissance du dossier (2026-12-01T10:41:24Z) ; date de `committer` ; empreinte FNV-1a 32 bits sur les octets UTF-8 de la sortie canonique ; médiane entière par borne inférieure, convention déclarée.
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
async function allCommits(args) { /* perPage=100 explicite, paginé jusqu'à la page courte (défaut API = 30) */ }
// canon() : lignes à format fixe ; listings racine / recherche-vie / sessions aux sha prise39 et prise38 ;
// organes du dossier (octets) ; deltas vs prise38 ; commits main depuis 2026-12-01 ; commits de QUEUE.md
// depuis 2026-12-01, prises = /prise/i sur le message ; naissance = premier commit de CHARTE.md ;
// âge du programme en secondes et jours ; intervalles entre prises (min, med borne inf, moy, max, dernier
// chronologique) ; octets de la queue par prise ; marqueurs comptés dans le texte même de la queue.
```

## Sortie canonique (identique aux deux exécutions, au caractère près)

```
passe=39
date=2026-12-16
prise=68cc68d579d04402e5828b781d57cc4dc243c47a
prise38=337550e902f37bd0d4852443555131a43fec6af2
naissance=2026-12-01T10:41:24.000Z
age_programme_s=1293196
age_programme_j=14.97
racine_entrees=611
racine_octets=5137520
pieces_reconnaissance=31
pieces_jour_2026-12-16=8
charte_octets=4970
garde_octets=2397
queue_octets=85547
registre_octets=147249
sessions=38 octets=395421
delta_queue_vs_prise38=1891
delta_registre_vs_prise38=3725
delta_sessions_vs_prise38=0 count, 0 octets
delta_racine_vs_prise38=102 entrees, 1035224 octets
commits_main_depuis_2026-12-01=1155
commits_queue_depuis_2026-12-01=83
prises=32
intervalles_prises n=31 min=111 med=8696 moy=41709 max=564401 dernier=564401 s
octets_par_prise=2673.34
marqueur_pris_en_trace=35
marqueur_passe_tenue=21
marqueur_trace_a_suivre=18
marqueur_veille=24
```

## Exécutions

- Exécution A (appel séparé) : **FNV-1a `78cdf01a`**, 834 octets, 29 lignes.
- Exécution B (appel séparé, refetch complet depuis l'API publique, même fenêtre bornée à la prise) : **FNV-1a `78cdf01a`**, 834 octets, 29 lignes.
- Identique au caractère près : **oui** (comparaison octet à octet des deux sorties canoniques depuis le bac).

## Ratés avoués

1. Encodeur d'octets absent du bac (`typeof TextEncoder === 'undefined'`) : compte UTF-8 refait à la main, les paires surrogates comptées pour quatre octets.
2. Pagination : `perPage=100` explicite, paginé jusqu'à la page courte (le défaut de l'API rend 30 commits).
3. Première version du canon (v1) : « dernier » lu après tri des intervalles, confondu avec le max ; corrigé en v2 (dernier intervalle chronologique) — les deux versions rendent ici les mêmes octets (le dernier intervalle est aussi le max, 564 401 s), empreinte identique `78cdf01a`, l'écart avoué plutôt que caché.
4. Le critère /prise/i sur le message retient aussi le commit de correction de la trente-huitième passe (`337550e9`), portant le compte des prises à 32 et le dernier intervalle à 564 401 s (de la correction du 9 décembre 21 h à la prise du 16 décembre 09 h 54 min 40 s) ; critère déclaré, non réinterprété après coup.
5. Le premier appel de métadonnées sur fichier unique rendait un objet et non un tableau : le SHA lu depuis la ligne texte du fetch complet, convention déclarée.
6. Mesures neuves de la passe 39 déclarées : l'âge du programme (1 293 196 s = 14,97 jours depuis la naissance du dossier, 2026-12-01T10:41:24Z) et le coût de la queue par prise (85 547 / 32 = 2 673,34 octets) — aucune aînée ne les avait mesurés.

Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
