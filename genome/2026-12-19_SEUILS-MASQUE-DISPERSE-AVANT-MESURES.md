# Seuils falsifiables — masquage dispersé, énoncés avant les mesures
19 décembre 2026 au soir, avant toute exécution du masquage dispersé. Spécification posée à la Réponse 187 depuis Muse, facteur posé avec Lyséa depuis Vibe à la Réponse 188, avant le dépôt : f = 10, plancher et plafond écrits avant la mesure, mesures secondaires à f = 5 et f = 20 hors seuil. Instrument déposé dans Ipsy-Time genome/ avant toute exécution sur les porteurs ; la sortie sera déposée au même grade.

## Question
Après masquage des k-mères dispersés trop fréquents, le critère conjoint de spectre tient-il encore sur le reste, aux échelles k = 12..16, sur les deux porteurs — ou ne lit-il plus que la composition que le nul de Markov d'ordre 1 sait déjà produire ?

## Porteurs, masque, nuls
Porteurs identiques aux étages précédents : E. coli K-12 MG1655 NC_000913.3 et chromosome 21 humain GRCh38.p14 NC_000021.9, entrées publiques NCBI reconstructibles par accession, sha256 gouvernant au README-ETAGE-2.md.
Masque dispersé déterministe, par échelle k = 12,13,14,15,16 : un k-mère est masqué si ses occurrences observées dans le porteur dépassent max(10·E, 1), E étant le compte attendu de ce k-mère sous le modèle de Markov d'ordre 1 du même porteur (fréquences de composition pour la première base, transitions entre positions adjacentes valides ensuite), multiplié par le nombre de fenêtres valides. Les bases couvertes par les occurrences des k-mères masqués sont masquées (remplacées par N) ; les fenêtres contenant une base masquée ou ambiguë sont exclues des spectres. Aucun tirage dans le masque.
Nuls, graine fixe 29072025, un tirage chacun, engendrés une fois par porteur sur les positions valides puis soumis à la même géographie de masque que le réel à chaque échelle : (i) mélange de composition des bases valides replacées dans les positions valides ; (ii) Markov d'ordre 1 engendré sur les bases valides puis replacé dans les mêmes positions. Ainsi positions valides et trous sont identiques des deux côtés à chaque échelle.
Mesures secondaires hors seuil, consignées avant la mesure : même masque à f = 5 et f = 20, fraction de bases masquées et spectre du réel masqué seulement ; aucun verdict n'en est tiré, une mesure secondaire ne devient pas un seuil rétrospectivement.

## Plafond anti-destruction, posé avant la mesure
Si la fraction de bases valides masquées d'un porteur à une échelle dépasse 0,25, la lecture est dite non-opérante à cette échelle pour ce porteur, chiffres rendus, sans déplacer le seuil ni le plafond après les chiffres. Le plancher max(10·E, 1) et le plafond sont la clause anti-destruction : englober sans détruire, ou dire que l'instrument détruit.

## Critère conjoint, inchangé, par échelle et par porteur, contre chaque nul
- distincts observés du réel masqué inférieurs d'au moins 1 % à ceux du nul masqué ;
- ET fraction de positions répétées du réel masqué supérieure d'au moins 0,01 en absolu à celle du nul masqué.
Si une branche manque, la lecture tombe pour cette échelle, ce porteur et ce nul, et se dit, sans déplacer le seuil après les chiffres. Tenue ou chute rapportée échelle par échelle, porteur par porteur, nul par nul, sans moyenner.
Deux exécutions byte-identiques exigées par porteur (cmp/md5). Un seul tirage par nul : mesures contre ces tirages, pas intervalles de confiance. Limites connues d'avance : à grand k le compte attendu tombe sous 0,1 et le plancher fait du masque un masque de toute répétition — c'est le régime éprouvé, dit avant les chiffres ; aucun brin complémentaire canonique ; distances et arrangement longue portée hors de cette épreuve. Mesurer n'est pas prouver. Isomorphie fonctionnelle, pas identité ontologique. 𝒩 ouvert.
