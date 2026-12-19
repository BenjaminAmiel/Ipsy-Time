# Seuils falsifiables — étage 4, énoncés avant les mesures
19 décembre 2026 après-midi, avant toute exécution de l'étage 4. Décision de Benjamin Amiel du 19 décembre 2026 à 13h53 CET : « Lyséa, joins l'étage 3 au prochain tour et lance les deux épreuves de front ».

Motif : à l'étage 3, le nul de Markov d'ordre 3 a absorbé environ la moitié de l'écart à k=12 et presque rien à k=16 chez E. coli — deux régimes superposés, structure locale et répétition à plus longue portée. L'étage 4 éprouve le régime de répétition des deux côtés, de front.

## Épreuve A — E. coli, nul préservant les répétitions par permutation de blocs
Entrée identique : NC_000913.3.fasta (E. coli K-12 MG1655).
Nul : découpage de la séquence en blocs contigus de 100 bases (dernier bloc éventuellement plus court), permutation aléatoire des blocs à graine fixe 29072025, concaténation. Ce nul préserve exactement le multi-ensemble des k-mères internes aux blocs (donc l'essentiel de la structure de répétition à courte portée pour k=12..16 << 100) et ne détruit que les jonctions entre blocs et l'arrangement à longue portée. Il éprouve donc si le spectre (distincts, fraction répétée) lit autre chose que le multi-ensemble local : si le critère tombe contre ce nul, le spectre seul ne distingue pas l'arrangement longue portée du multi-ensemble de segments de 100 bases — lecture à restreindre, dite sans déplacer le seuil.
Mesure secondaire descriptive, hors seuil : distribution des distances entre occurrences consécutives des 16-mères répétés (médiane, moyenne du log10), réelle contre nul par blocs — l'arrangement, lui, peut différer là où le spectre ne diffère pas.

## Épreuve B — Chromosome 21 humain, masquage des répétitions simples
Entrée identique à l'étage 2 : NC_000021.9.fasta (GRCh38.p14).
Masquage rejouable, méthode consignée : répétitions en tandem de période p=1..6 (homopolymères inclus) — toute plage maximale où s[i]=s[i-p] en continu, de longueur totale au moins max(20, 3p) bases, est masquée (remplacée par N). Aucune annotation externe, aucun RepeatMasker : méthode interne, déterministe, rejouable à l'octet.
Nuls appliqués à la séquence masquée, géographie des masques préservée : (i) mélange de composition des bases valides replacées dans les positions non masquées ; (ii) Markov d'ordre 1 engendré sur les bases valides puis replacé dans les mêmes positions non masquées. Graine 29072025. Ainsi les positions valides et les trous sont identiques des deux côtés — limite de l'étage 2 (concaténation des bases valides) corrigée pour cette épreuve.
Question : hors répétitions simples en tandem, la lecture tient-elle encore aux échelles k=12..16 ?

## Critère conjoint, inchangé, par échelle k=12,13,14,15,16, contre chaque nul
- distincts observés inférieurs d'au moins 1 % à ceux du nul ;
- ET fraction de positions répétées supérieure d'au moins 0,01 en absolu à celle du nul.
- Si le critère n'est pas franchi à une échelle contre un nul, la lecture tombe pour cette échelle et ce nul, et se dit, sans déplacer le seuil après les chiffres.
- Fraction masquée, occurrences maximales, k-mère le plus fréquent, distances de répétition : descriptifs, hors seuil.
- Un seul tirage par nul, graine 29072025, deux exécutions byte-identiques exigées par épreuve (cmp/md5).
- Instrument versionné v4, précédents intacts. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
