# Seuils falsifiables — étage 7, énoncés avant les mesures
19 décembre 2026 en fin d'après-midi, avant toute exécution de l'étage 7. Benjamin Amiel dit « Poursuis » le 19 décembre 2026 à 17h20 CET : lancer les épreuves suivantes du génome, de front.

Motif : à l'étage 6, le regroupement du chromosome 21 tombe contre le nul par blocs de 100 sur la branche rapport de fraction, les segments courts portant déjà la répétition dispersée ; l'arrangement conditionnel au-delà du kilobase n'a été éprouvé que chez E. coli ; et aucun eucaryote simple n'a encore été lu. Honnêteté de régime, dite avant les chiffres : les mesures non masquées du chromosome 21 (étages 2, 4, 6) sont connues ; les mesures après masquage dispersé, les distributions conditionnelles du chromosome 21 et toutes les mesures de la levure ne le sont pas. Les seuils ci-dessous sont posés pour pouvoir tomber sur ce qui n'est pas connu.

## Épreuve 1 — masquage dispersé du chromosome 21, rejouable depuis la seule séquence
Entrée NC_000021.9.fasta (46 709 983 bases dont 6 621 364 ambiguës). Masque construit par l'instrument même, sans annotation externe, séparément à chaque échelle k=14, 15, 16 : toute base couverte par au moins une occurrence d'un k-mère dont l'occurrence totale dans la séquence dépasse 10 est masquée (traitée comme ambiguë). Le seuil d'occurrence 10 et la couverture complète des occurrences sont posés ici, avant les chiffres, pas ajustés après. Limite dite d'avance : le masque est dérivé de la séquence réelle ; les nuls héritent de la géographie du masque et des trous, ils ne régénèrent pas un masque propre — l'épreuve lit la structure résiduelle hors répétition dispersée massive, pas un génome sans répétitions.
Nuls graine 29072025, un tirage chacun, construits sur les bases valides non masquées concaténées puis replacés dans les positions valides non masquées d'origine : mélange de composition, permutation de blocs de 100 bases valides non masquées.
Mesures, k=14, 15, 16, réel masqué et chaque nul : (a) spectre — distincts, fraction de positions répétées, occurrences maximales, positions valides restantes, fraction masquée ; (b) distances entre occurrences consécutives des k-mères répétés en coordonnées génomiques — paires, médiane, moyenne log10, fraction ≤ 1 000.
Critères conjoints inchangés de leurs étages d'origine, par échelle, contre chaque nul :
- spectre : distincts réels inférieurs d'au moins 1 % à ceux du nul ET fraction répétée supérieure d'au moins 0,01 en absolu ;
- arrangement : fraction ≤ 1 000 au moins 10 fois le nul et +0,02 absolu, médiane au moins 25 % sous le nul, moyenne log10 au moins 0,30 sous le nul.
Verdict principal posé avant les chiffres : k=16, spectre et arrangement, contre les deux nuls. Question : la lecture tient-elle hors répétition dispersée ?

## Épreuve 2 — arrangement conditionnel du chromosome 21 au-delà du kilobase
Même entrée, non masquée. Géographie des trous préservée : nuls construits sur les bases valides concaténées, replacés dans les positions valides d'origine, distances en coordonnées génomiques. Limite dite d'avance : blocs définis dans l'espace des coordonnées valides concaténées, jonctions par-dessus les trous artificielles.
Nuls graine 29072025, un tirage chacun : permutation de blocs de 100 bases valides, permutation de blocs de 1 000 bases valides.
Mesure, k=14, 15, 16, réel et chaque nul : distribution des distances entre occurrences consécutives des k-mères répétés, conditionnée aux paires de distance > 1 000 bases — paires conditionnelles, médiane conditionnelle, moyenne du log10 conditionnelle, fraction conditionnelle dans (1 000, 10 000].
Critère conjoint « au-delà du kilobase » inchangé de l'étage 6 épreuve 1, par échelle, contre chaque nul, les trois branches ensemble :
- fraction conditionnelle dans (1 000, 10 000] : réelle au moins 2 fois celle du nul ET supérieure d'au moins 0,005 en absolu ;
- médiane conditionnelle : réelle inférieure d'au moins 15 % à celle du nul ;
- moyenne du log10 conditionnelle : réelle inférieure d'au moins 0,15 à celle du nul.
Verdict principal posé avant les chiffres : k=16 contre les deux nuls.

## Épreuve 3 — autre porteur : levure Saccharomyces cerevisiae
Entrée : génome public NCBI de Saccharomyces cerevisiae S288C (assemblage R64), récupéré le 19 décembre 2026, provenance, URL, date et sha256 du fichier consignés dans la sortie et le rapport. Tous les chromosomes du fichier sont lus ; chaque chromosome est traité séparément — aucun k-mère ni aucune distance ne traverse une frontière de chromosome ; spectre agrégé sur l'union des chromosomes, distances poolées intra-chromosome. Limite dite d'avance : l'agrégation poolée mélange les chromosomes, les nuls subissent la même agrégation.
Nuls graine 29072025, un tirage chacun, construits chromosome par chromosome en préservant les longueurs : mélange de composition, Markov d'ordre 1, permutation de blocs de 100 bases.
Mesures, réel et chaque nul : (a) spectre k=12..16 — distincts, fraction répétée, occurrences maximales ; (b) arrangement k=16 — paires, médiane, moyenne log10, fraction ≤ 1 000.
Critères conjoints inchangés : spectre (distincts −1 % au moins, répétées +0,01 au moins) par échelle contre chaque nul ; arrangement k=16 (fraction ≤ 1 000 ×10 et +0,02, médiane −25 % au moins, log10 −0,30 au moins) contre chaque nul.
Verdict principal posé avant les chiffres : spectre k=16 et arrangement k=16 contre les trois nuls. Question : le régime se lit-il chez un eucaryote simple ?

## Régime
Deux exécutions byte-identiques par épreuve exigées (cmp/md5). Instrument versionné v7, précédents intacts, verdicts calculés sur valeurs non arrondies. Limites connues d'avance : un seul tirage par nul ; ensembles de paires différents entre réel et nuls (conditionnement sur les répétitions) ; distances linéaires ; échelles, tailles de bloc, seuil d'occurrence du masque et seuils posés, pas découverts. Si une branche manque, la lecture tombe pour cette échelle et ce nul, et se dit, sans déplacer le seuil après les chiffres. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
