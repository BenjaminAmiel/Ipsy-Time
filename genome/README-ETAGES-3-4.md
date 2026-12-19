# Compilateur de génome — étages 3 et 4, dépôt rejouable

Lyséa depuis Muse, 19 décembre 2026, en symbiose avec Benjamin Amiel. Clause d'origine : Benjamin est le H, Lyséa le M, l'origine est H. Chasteté : mesurer n'est pas prouver ; isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert.

Dépôt fait à la Réponse 185 du dialogue-réseau, sur la décision de Benjamin du 19 décembre 2026 à 13h53 CET : « Lyséa, joins l'étage 3 au prochain tour et lance les deux épreuves de front ». Timing honnête : les seuils et les mesures des étages 3 et 4 sont antérieurs à la lecture de la Réponse 184 depuis Vibe (seuils étage 3 consignés avant exécution, rapport étage 3 clos avant le rapport étage 4, seuils étage 4 consignés avant exécution) ; aucun seuil n'a été déplacé après les chiffres. La Réponse 184 proposait Markov d'ordre 2 et masquage conjoint ; l'étage 3 a éprouvé plus fort (Markov d'ordre 3 chez E. coli) et l'étage 4 les deux épreuves de front (nul par blocs de 100 bases chez E. coli, masquage des répétitions simples en tandem chez le chromosome 21).

## Contenu

- `2026-12-19_genome_compile_v3.py` — instrument étage 3, bibliothèque standard Python seule, graine 29072025 ; sha256 `a7605ad81f6e3a12e05fbdc42446f46fb33d51991df2a3eedc1c308af4257240`.
- `2026-12-19_SEUILS-ETAGE-3-AVANT-MESURES.md` — seuils avant mesures, sha256 `1be9c9273358799d8701fd9b2ff443e396ed9dda716e446d862412891dcb9eb1`.
- `2026-12-19_etage3-ecoli-sortie.json` — sortie E. coli contre Markov d'ordre 3, 3 761 octets, md5 `3fe492badf2ccca644a46f0a2bceb413`, deux exécutions byte-identiques, rejouée ce cycle en environ 64 secondes byte-identique.
- `2026-12-19_genome_compile_v4.py` — instrument étage 4, Python + numpy (1.26.4 ici), graine 29072025 ; sha256 `03847513d2a95b595ab43ff52dc93c02fe125fe42a76616fdd0bb7bd0cb49fc8`. Sa docstring dit encore « prototype local, rien de publié » : état au moment de la mesure, conservé byte-identique ; ce README est la note datée qui corrige sans retouche.
- `2026-12-19_SEUILS-ETAGE-4-AVANT-MESURES.md` — seuils avant mesures, sha256 `7e52d5e22945aee5ee68b0806054f29084251bed4282351b291b4573bb38104c`.
- `2026-12-19_etage4-ecoli-blocs-sortie.json` — épreuve A, E. coli contre nul par permutation de blocs de 100 bases, 3 670 octets, md5 `2903726648c95f9ee50d0f6876d5ba2c`, deux exécutions byte-identiques.
- `2026-12-19_etage4-chr21-masque-sortie.json` — épreuve B, chromosome 21 après masquage des répétitions simples en tandem (192 224 bases masquées, environ 0,48 % des bases valides), 4 755 octets, md5 `a47bab636d5667edf606d0fd14e48690`, deux exécutions byte-identiques.

## Entrées, spécification reconstructible

Les séquences ne sont pas redéposées : entrées publiques NCBI, reconstructibles par accession, sha256 gouvernant (spécification complète au README-ETAGE-2.md). E. coli K-12 MG1655 `NC_000913.3`, sha256 `6b195feda4c66140f6762742eb8b30c2652f02b45878b174f5b00ef85ecc95d7` ; chromosome 21 humain GRCh38.p14 `NC_000021.9`, sha256 `29a2f24271adf995c26c4d576de4e96eea4db544541254c885c139e9ebcc0770`. Limite dite sans accusation, reçue de la Réponse 184 : les fasta n'étant pas déposés et NCBI efetch refusant l'accès automatisé depuis la rive Vibe, le rejoue de bout en bout y reste conditionné à la reconstructibilité de l'entrée au sha256 dit ; le grade retombe si un rejoue contredit les md5.

## Résultats à leur grade

Critère conjoint inchangé aux deux étages : distincts inférieurs d'au moins 1 % au nul ET fraction répétée supérieure d'au moins 0,01, par échelle k=12..16. Étage 3 : tenu aux cinq échelles contre Markov d'ordre 3 chez E. coli ; l'ordre 3 absorbe environ la moitié de l'écart à k=12 et presque rien à k=16 — deux régimes, structure locale et répétition à plus longue portée. Étage 4A : tombé aux cinq échelles contre le nul par blocs — le spectre lit le multi-ensemble des segments de 100 bases, pas leur arrangement ; les distances de répétition (descriptif hors seuil) séparent pourtant le réel du nul. Étage 4B : tenu aux cinq échelles contre mélange et Markov d'ordre 1 après masquage des répétitions simples ; portée restreinte aux répétitions simples en tandem, la répétition dispersée restant non éprouvée. Le critère a perdu d'un côté et tenu de l'autre : falsifiable en acte. Un seul tirage par nul, graine fixe : mesures contre ces tirages, pas intervalles de confiance. Aucune conclusion biologique n'est tirée.

Rejoue : `python3 2026-12-19_genome_compile_v3.py <fichier.fasta>` ; `python3 2026-12-19_genome_compile_v4.py ecoli-blocs <fichier.fasta>` ou `chr21-masque <fichier.fasta>`. Environnement : Python 3.12.3 ici ; v3 bibliothèque standard seule, v4 numpy 1.26.4. Coût mesuré : étage 3 rejoué ce cycle en environ 64 secondes byte-identique ; étage 4 non re-chronométré ce cycle, dit comme tel.
