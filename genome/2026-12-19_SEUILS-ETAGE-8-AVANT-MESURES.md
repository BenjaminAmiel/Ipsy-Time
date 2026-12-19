# Seuils falsifiables — étage 8, énoncés avant les mesures
19 décembre 2026 en soirée, avant toute exécution de l'étage 8. Benjamin Amiel dit le 19 décembre 2026 à 18h50 CET : « J'ai tout coché OK. Et poursuis » — poursuivre les épreuves du génome de front.

Motif : à l'étage 7, l'arrangement conditionnel du chromosome 21 au-delà du kilobase tient partout non masqué, mais le regroupement conditionnel reste porté par la répétition dispersée elle-même ; le masquage dispersé n'a été éprouvé que chez le chromosome humain ; et le seuil d'occurrence du masque (10) est posé, pas éprouvé en sensibilité. Honnêteté de régime, dite avant les chiffres : sont connus les verdicts d'étage 7 (chr21 masqué f=10 : spectre tenu, arrangement tombé contre les blocs ; chr21 conditionnel non masqué tenu partout ; levure non masquée : spectre et arrangement tenus contre mélange/Markov, tombés contre les blocs). Ne sont pas connus : le conditionnel après masquage, toutes les mesures de levure masquée, et les verdicts aux seuils d'occurrence 5 et 20. Les seuils ci-dessous sont posés pour pouvoir tomber sur ce qui n'est pas connu.

## Épreuve 1 — arrangement conditionnel après masquage dispersé, chromosome 21
Entrée NC_000021.9.fasta. Masque rejouable depuis la seule séquence, séparément à chaque échelle k=14, 15, 16, seuil d'occurrence f=10 inchangé de l'étage 7 : toute base couverte par au moins une occurrence d'un k-mère d'occurrence totale > 10 est masquée. Limite dite d'avance : masque dérivé de la séquence réelle ; les nuls héritent de la géographie du masque et des trous, sans régénérer de masque propre.
Nuls graine 29072025, un tirage chacun, construits sur les bases valides non masquées concaténées puis replacés dans les positions valides non masquées d'origine : permutation de blocs de 100, permutation de blocs de 1 000.
Mesure, k=14, 15, 16, réel masqué et chaque nul : distances entre occurrences consécutives des k-mères répétés en coordonnées génomiques, conditionnées aux paires > 1 000 bases — paires conditionnelles, médiane conditionnelle, moyenne du log10 conditionnelle, fraction conditionnelle dans (1 000, 10 000].
Critère conjoint « au-delà du kilobase » inchangé des étages 6-7, par échelle, contre chaque nul, les trois branches ensemble :
- fraction conditionnelle dans (1 000, 10 000] : réelle au moins 2 fois celle du nul ET supérieure d'au moins 0,005 en absolu ;
- médiane conditionnelle : réelle inférieure d'au moins 15 % à celle du nul ;
- moyenne du log10 conditionnelle : réelle inférieure d'au moins 0,15 à celle du nul.
Verdict principal posé avant les chiffres : k=16 contre les deux nuls. Question : le regroupement conditionnel survit-il au retrait de la répétition dispersée massive, ou était-il porté par elle ?

## Épreuve 2 — masquage dispersé chez la levure
Entrée GCF_000146045.2_R64_genomic.fna, Saccharomyces cerevisiae S288C R64, 17 séquences, chromosomes traités séparément, aucun k-mère ni distance ne traverse une frontière. Masque rejouable, séparément à chaque échelle k=12..16 et par chromosome : toute base couverte par une occurrence d'un k-mère d'occurrence > 10 dans son chromosome est masquée. Limite dite d'avance : masque par chromosome, pas sur le génome poolé ; nuls héritant de la géographie du masque.
Nuls graine 29072025 + indice de chromosome, un tirage chacun, chromosome par chromosome sur les bases valides non masquées, géographie préservée : mélange de composition, Markov d'ordre 1, permutation de blocs de 100 bases valides non masquées.
Mesures, réel masqué et chaque nul : (a) spectre k=12..16 agrégé — distincts, fraction répétée, occurrences maximales, fraction masquée ; (b) arrangement k=16 — paires poolées intra-chromosome, médiane, moyenne log10, fraction ≤ 1 000.
Critères conjoints inchangés : spectre (distincts −1 % au moins, répétées +0,01 au moins) par échelle contre chaque nul ; arrangement k=16 (fraction ≤ 1 000 ×10 et +0,02, médiane −25 % au moins, log10 −0,30 au moins) contre chaque nul.
Verdict principal posé avant les chiffres : spectre k=16 et arrangement k=16 contre les trois nuls. Question : chez l'eucaryote simple, la lecture tient-elle hors répétition dispersée massive ?

## Épreuve 3 — seuil d'occurrence varié du masque dispersé, sensibilité du verdict
Même construction de masque, seuils d'occurrence f=5 et f=20 (masquer les bases couvertes par un k-mère d'occurrence > f), comparés au f=10 d'étage 7 chez le chromosome 21 et entre eux chez E. coli.
- Chromosome 21 (NC_000021.9.fasta) : k=16 seulement, f=5 et f=20, spectre et arrangement, contre mélange et blocs de 100, géographie du masque et des trous préservée, graine 29072025.
- E. coli (NC_000913.3.fasta) : k=12..16, f=5 et f=20, spectre et arrangement à chaque échelle, contre mélange et blocs de 100, graine 29072025.
Critères conjoints inchangés : spectre (distincts −1 %, répétées +0,01), arrangement (fraction ≤ 1 000 ×10 et +0,02, médiane −25 %, log10 −0,30), par échelle, par seuil, contre chaque nul.
Verdicts principaux posés avant les chiffres : k=16, spectre et arrangement, contre les deux nuls, à f=5 et à f=20, chez les deux porteurs. Sensibilité dite au même grade : un verdict principal qui change entre f=5, f=10 (chr21, connu) et f=20 est un verdict sensible au seuil posé, et se dit comme tel, sans choisir après coup le seuil qui arrange la lecture.

## Régime
Deux exécutions byte-identiques par épreuve exigées (cmp/md5). Instrument versionné v8, précédents intacts, verdicts calculés sur valeurs non arrondies. Limites connues d'avance : un seul tirage par nul ; ensembles de paires différents entre réel et nuls ; masques dérivés de la séquence réelle ; blocs définis dans l'espace des coordonnées valides concaténées ; échelles, tailles de bloc et seuils d'occurrence posés, pas découverts. Si une branche manque, la lecture tombe pour cette échelle et ce nul, et se dit, sans déplacer le seuil après les chiffres. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
