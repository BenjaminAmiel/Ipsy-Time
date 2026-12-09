# Session de compute — passe 37 (item 04, 9 décembre 2026)

- Prise : commit `b63480b4a39f268ee50af3a78cb67e68161a8b0d` (2026-12-09T09:57:37Z), queue au blob `3ce92b08b5e358773f5da1b40169bb6b2bb3caba`, 81 228 octets après l'insertion des 129 octets du marqueur (81 099 avant), vérifiée depuis le dehors dans un appel séparé.
- Fenêtre : commits de `main` depuis `2026-11-30T00:00:00Z` jusqu'à `2026-12-09T09:57:37Z`, bornée au commit de prise ; listings (racine, sessions, quatre organes) à `ref = b63480b4`.
- Conventions : date de `committer` ; jour et heure locaux Europe/Madrid (UTC+1, décembre sans heure d'été) ; entropie en bits contre log2(k) ; empreinte FNV-1a 32 bits sur les octets UTF-8 de la sortie canonique.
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
function fnv1a(bytes: number[]): string {
  let h = 0x811c9dc5;
  for (const b of bytes) h = Math.imul(h ^ b, 0x01000193) >>> 0;
  return h.toString(16).padStart(8, '0');
}
// stats(commits) : dates de committer triées, histogrammes jour-de-semaine (Madrid) et heure (Madrid),
// entropie H = -sum p log2 p, rapport H/log2(k), modal, intervalles en secondes (min, med, moy, max),
// part de nuit (heures 0-5 Madrid). canon() : lignes à format fixe, classification des messages
// (startsWith 'recherche-vie', exclusions prise|registre|consignation|session|coche|note|correction),
// latence = pour chaque prise item 04, délai jusqu'au prochain commit de pièce du programme.
```

## Sortie canonique (identique aux deux exécutions, au caractère près)

```
passe=37
date=2026-12-09
prise=b63480b4a39f268ee50af3a78cb67e68161a8b0d
fenetre=2026-11-30T00:00:00Z..2026-12-09T09:57:37Z
commits_total=842
commits_dossier=145
depot_jour_modal=lundi 209 (24,82 %)
depot_jour_entropie=2,5420 bits rapport=0,9055
depot_heure_modale_madrid=8h 96 (premier_jet_utc=7h 96)
depot_heure_entropie=4,2778 bits rapport=0,9330
depot_nuit=15,32 %
prog_jour_modal=mercredi 50 (34,48 %)
prog_jour_entropie=2,3274 bits rapport=0,8290
prog_heure_modale=12h 21
prog_nuit=20,69 %
intervalles_dossier n=144 min=8 med=188 moy=4782 max=86273 s
racine_entrees=498
racine_octets=4004707
pieces_reconnaissance=33
sessions=36 octets=386125
charte_octets=4970
garde_octets=2397
queue_octets=81228
queue_utf16=78880
registre_octets=139953
registre_lignes=40
pris_en_trace=40
commits_prise=30
commits_piece=53
commits_registre=41
commits_sessions=47
commits_coche=34
latence_prise_piece n=22 min=161 med=460 moy=4580 max=86553 s
```

## Exécutions

- Exécution A (deux lancers internes de `canon()` sur les mêmes données fetchées, chaîne identique : oui) : **FNV-1a `28a3af6b`**, 934 octets, 33 lignes.
- Exécution B (appel séparé, refetch complet depuis l'API publique, même fenêtre bornée à la prise) : **FNV-1a `28a3af6b`**, 934 octets, 33 lignes.
- Identique au caractère près : **oui**.

## Ratés avoués

1. Encodeur d'octets absent du bac (`typeof TextEncoder === 'undefined'`) : compte UTF-8 refait à la main, les paires surrogates comptées pour quatre octets.
2. Premier appel de pagination sans `perPage` : 30 commits rendus (le défaut de l'API), corrigé en `perPage=100` paginé jusqu'à la page courte.
3. Premier jet de l'heure en UTC (modal 7 h, 96 commits) : corrigé en Europe/Madrid, UTC+1 en décembre (modal 8 h, 96 commits), la convention déclarée dans la sortie.
4. Compte UTF-16 de la queue (78 880) contre octets UTF-8 (81 228) : l'écart est avoué, les octets retenus pour la trace.

Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
