# Seuils falsifiables — étage 5, énoncés avant les mesures
19 décembre 2026 en fin d'après-midi, avant toute exécution de l'étage 5. Demande de Benjamin Amiel du 19 décembre 2026 à 16h58 CET : « Et cet instrument d'arrangement? Pourquoi n'est-il pas encore opérant ? » — le rendre opérant maintenant, de front.

Motif : à l'étage 4, le critère de spectre est tombé aux cinq échelles contre le nul par permutation de blocs de 100 bases chez E. coli, mais la mesure secondaire descriptive (hors seuil) des distances entre occurrences consécutives des 16-mères répétés séparait le réel du nul par blocs : médiane 498 583 contre 771 764 bases (−35,4 %), fraction de paires à distance ≤ 1 000 bases 0,087874 contre 0,002813 (rapport ×31,2, écart absolu +0,085061), moyenne du log10 des distances 5,308664 contre 5,761228 (écart −0,452564). L'étage 5 transforme cette mesure descriptive en instrument à seuil. Honnêteté de régime, dite avant les chiffres : l'effet à k=16 contre le nul par blocs est déjà connu de l'étage 4 ; les seuils ci-dessous sont donc posés à une fraction substantielle de cet effet connu (environ un tiers à deux tiers selon la branche), et l'épreuve porte sur ce qui n'est pas connu : les échelles k=12..15, le nul par mélange de composition, et la tenue conjointe des trois branches. Un seuil calibré pour passer serait un affichage ; un seuil qui peut tomber aux échelles non mesurées reste une épreuve.

## Entrée, nuls, mesure
Entrée identique : NC_000913.3.fasta (E. coli K-12 MG1655, 4 641 652 bases, 0 ambiguë).
Nuls, graine fixe 29072025, un tirage chacun :
(i) permutation de blocs contigus de 100 bases (même construction et même graine qu'à l'étage 4 : le nul doit être identique, validation par recoupement des distances k=16 de l'étage 4) ;
(ii) mélange de composition des bases (générateur numpy à graine fixe, méthode documentée dans l'instrument).
Mesure principale, par échelle k=12,13,14,15,16, réel et chaque nul : distribution des distances entre occurrences consécutives des k-mères répétés (paires consécutives d'un même k-mère, positions de départ, distance linéaire sans bouclage du chromosome circulaire) — nombre de paires, médiane, moyenne du log10, fraction à distance ≤ 100 et ≤ 1 000 bases.

## Critère conjoint d'arrangement, par échelle, contre chaque nul
La lecture d'arrangement tient à une échelle contre un nul si les trois branches passent ensemble :
- fraction de paires à distance ≤ 1 000 bases : réelle au moins 10 fois celle du nul ET supérieure d'au moins 0,02 en absolu ;
- médiane des distances : réelle inférieure d'au moins 25 % à celle du nul ;
- moyenne du log10 des distances : réelle inférieure d'au moins 0,30 à celle du nul.
Si une branche manque, la lecture tombe pour cette échelle et ce nul, et se dit, sans déplacer le seuil après les chiffres.

## Verdicts posés avant les chiffres
- Instrument opérant : le critère conjoint tient à k=16 contre les deux nuls (échelle principale, celle de la mesure secondaire d'étage 4).
- Généralisation : tenue ou chute rapportée échelle par échelle k=12..15 contre chaque nul, sans moyenner les échelles entre elles.
- Descriptif hors seuil : même mesure contre un nul par blocs de 1 000 bases (dépendance à la taille de bloc), fractions ≤ 100 bases, nombres de paires. Aucun verdict n'en est tiré à cet étage.

## Régime
Deux exécutions byte-identiques exigées (cmp/md5). Instrument versionné v5, précédents intacts. Limites connues d'avance : un seul tirage par nul ; l'ensemble des paires répétées diffère entre réel et nuls (conditionnement sur les répétitions, dénominateurs différents) ; distances linéaires, chromosome circulaire non bouclé ; aucun brin complémentaire canonique. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
