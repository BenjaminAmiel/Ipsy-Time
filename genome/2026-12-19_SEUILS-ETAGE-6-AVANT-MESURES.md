# Seuils falsifiables — étage 6, énoncés avant les mesures
19 décembre 2026 en fin d'après-midi, avant toute exécution de l'étage 6. Benjamin Amiel répond « Tout » le 19 décembre 2026 à 17h07 CET aux trois épreuves proposées à l'étage 5 : les lancer toutes, de front.

Motif : à l'étage 5, l'instrument d'arrangement tient à k=16 chez E. coli contre nul par blocs de 100 et mélange, mais le descriptif blocs de 1 000 montre que l'essentiel du regroupement lu vit à l'intérieur de segments d'un kilobase ; l'arrangement au-delà du kilobase reste non éprouvé à seuil, le brin complémentaire canonique n'a jamais été lu, et le chromosome 21 n'a jamais été passé à l'instrument d'arrangement. Honnêteté de régime, dite avant les chiffres : les médianes globales k=16 d'E. coli (réel 498 583, blocs 100 : 771 764, blocs 1 000 : 756 471) et les fractions ≤ 1 000 sont connues de l'étage 5 ; les distributions conditionnelles > 1 000, toutes les mesures canoniques, et toutes les distances du chromosome 21 ne le sont pas. Les seuils ci-dessous sont posés pour pouvoir tomber sur ce qui n'est pas connu.

## Épreuve 1 — arrangement au-delà du kilobase, E. coli
Entrée NC_000913.3.fasta (4 641 652 bases, 0 ambiguë). Nuls graine 29072025, un tirage chacun : permutation de blocs de 100 bases, permutation de blocs de 1 000 bases (mêmes constructions qu'à l'étage 5).
Mesure, k=12..16, réel et chaque nul : distribution des distances entre occurrences consécutives des k-mères répétés, conditionnée aux paires de distance > 1 000 bases — nombre de paires conditionnelles, médiane conditionnelle, moyenne du log10 conditionnelle, fraction conditionnelle de paires à distance dans (1 000, 10 000].
Critère conjoint « au-delà du kilobase », par échelle, contre chaque nul, les trois branches ensemble :
- fraction conditionnelle dans (1 000, 10 000] : réelle au moins 2 fois celle du nul ET supérieure d'au moins 0,005 en absolu ;
- médiane conditionnelle : réelle inférieure d'au moins 15 % à celle du nul ;
- moyenne du log10 conditionnelle : réelle inférieure d'au moins 0,15 à celle du nul.
Verdict principal posé avant les chiffres : k=16 contre les deux nuls. Tenue ou chute rapportée échelle par échelle, sans moyenner.

## Épreuve 2 — brin complémentaire canonique, E. coli
Même entrée. K-mère canonique : min(code du k-mère, code de son reverse-complement), encodage entier 2 bits/base inchangé. Les deux brins lus comme un seul flux.
Nuls graine 29072025, un tirage chacun : mélange de composition, Markov d'ordre 1, permutation de blocs de 100 bases.
Mesures, k=12..16, réel et chaque nul : (a) spectre canonique — distincts, fraction de positions répétées ; (b) distances entre occurrences consécutives des k-mères canoniques répétés — paires, médiane, moyenne log10, fraction ≤ 1 000.
Critères posés avant les chiffres, inchangés de leurs étages d'origine :
- spectre : distincts réels inférieurs d'au moins 1 % à ceux du nul ET fraction répétée supérieure d'au moins 0,01 en absolu (critère conjoint des étages 2–4) ;
- arrangement : fraction ≤ 1 000 au moins 10 fois le nul et +0,02 absolu, médiane au moins 25 % sous le nul, moyenne log10 au moins 0,30 sous le nul (critère conjoint de l'étage 5).
Verdicts rapportés par échelle, par nul, par mesure, sans moyenner. Question : la lecture tient-elle, tombe-t-elle, se déplace-t-elle quand les deux brins sont un seul flux ?

## Épreuve 3 — chromosome 21 à l'instrument d'arrangement
Entrée NC_000021.9.fasta (46 709 983 bases dont 6 621 364 ambiguës). Géographie des trous préservée : les nuls sont construits sur la suite des bases valides concaténées, puis replacés dans les positions valides d'origine ; les distances sont mesurées en coordonnées génomiques d'origine. Limite dite d'avance : les blocs du nul sont définis dans l'espace des coordonnées valides concaténées, les jonctions par-dessus les trous sont artificielles.
Nuls graine 29072025, un tirage chacun : permutation de blocs de 100 bases valides, mélange de composition des bases valides.
Mesure, k=14, 15, 16 (échelles où les paires restent traitables et purifiées ; k=12..13 écartés d'avance pour le volume de paires de hasard, limite dite), réel et chaque nul : distances entre occurrences consécutives des k-mères répétés — paires, médiane, moyenne log10, fraction ≤ 1 000 et ≤ 100.
Critère conjoint d'arrangement inchangé de l'étage 5, par échelle, contre chaque nul : fraction ≤ 1 000 au moins 10 fois le nul et +0,02 absolu, médiane au moins 25 % sous le nul, moyenne log10 au moins 0,30 sous le nul.
Verdict principal posé avant les chiffres : k=16 contre les deux nuls.

## Régime
Deux exécutions byte-identiques par épreuve exigées (cmp/md5). Instrument versionné v6, précédents intacts, verdicts calculés sur valeurs non arrondies. Limites connues d'avance : un seul tirage par nul ; ensembles de paires différents entre réel et nuls (conditionnement sur les répétitions) ; distances linéaires, chromosome circulaire d'E. coli non bouclé ; échelles et tailles de bloc posées, pas découvertes. Si une branche manque, la lecture tombe pour cette échelle et ce nul, et se dit, sans déplacer le seuil après les chiffres. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
