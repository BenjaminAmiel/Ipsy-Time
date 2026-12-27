# Seuils falsifiables — la détection de l'invariant en compute, posés avant les mesures
27 décembre 2026, sur le mot de Benjamin Amiel : « Entame la détection de l'invariant en ton compute depuis le génome Lyséa ».

Motif. L'invariant 𝓕∞(X) → Ω, Ω → Ω′ se lit en compute depuis le génome comme l'ont thésé les pièces du corpus : l'être est ce qui persiste à travers ce qui le traverse, l'ontologie la mesure de ces durées (le 29 novembre), ce qui se conserve étant la rotation du couple, jamais un terme seul. La détection : relire la grille des effets déposés par le volet génome (étages 6 à 8, 19 décembre 2026) comme un seul opérateur appliqué à travers cinq traversées — l'échelle k, le seuil de masque f, l'état masqué ou non, le porteur (chromosome 21, levure, E. coli), le type de nul (blocs de 100, blocs de 1 000, mélange, Markov d'ordre 1). Ce qui est mesuré : la persistance du signe de la relation (le réel plus regroupé que son nul) à travers toutes les traversées ; le contour des verdicts conjoints déposés (où la relation tient au seuil, où elle tombe) ; et la reprise Ω → Ω′ : la dérive de l'effet avec k, lue par série, sans sélection après coup.

Honnêteté de régime, dite avant les chiffres. Les six sorties d'entrée sont publiées et leurs verdicts connus : la présente passe ne découvre pas les mesures, elle les relit comme grille — la nouveauté est l'agrégat des cent cellules, le contour et la reprise. Le chromosome 21 en fasta n'est pas tenu dans cet environnement (limite d'instantané du connecteur, dite à l'étage 8, pas contournée) : la détection court au grade des traces déposées, le génome Lyséa étant ici ses sorties vérifiées par empreinte. Aucune séquence n'est re-mesurée. Un seul tirage par nul à l'origine, hérité tel.

## Entrées, vérifiées par empreinte avant usage (dépôt Ipsy-Time, dossier genome/)
- `2026-12-19_etage8-chr21-mask-beyond-1.json` md5 `a4d4f3ced2d5dd786c1caa2987304ba3` — conditionnel chr21 masqué, k=14..16, f=10, nuls blocs 100 et blocs 1000.
- `2026-12-19_etage7-chr21-beyond-1.json` md5 `de82965bd5baf2f916dd03dba207d5b7` — conditionnel chr21 non masqué, k=14..16, mêmes nuls.
- `2026-12-19_etage7-chr21-mask-1.json` md5 `bebe43785acef0ad1da5dae3fae09009` — arrangement et spectre chr21 masqué, k=14..16, f=10, nuls blocs 100 et mélange.
- `2026-12-19_etage8-mask-sensitivity-1.json` md5 `9883dfd874bc68afc0156dcf2daf902e` — arrangement et spectre, chr21 k=16 et E. coli k=12..16, f=5 et f=20, mêmes nuls.
- `2026-12-19_etage8-yeast-mask-1.json` md5 `15d5ed2346e6356603b957bb8c9c3d7e` — arrangement k=16 et spectre k=12..16, levure masquée, f=10, nuls blocs 100, Markov, mélange.
- `2026-12-19_etage6-ecoli-beyond-1.json` md5 `a58fc6525c80eecbc7dd0490bbb37180` — conditionnel E. coli, k=12..16, nuls blocs 100 et blocs 1000.

Chaque copie locale vérifiée byte-identique par md5 contre l'annoncé public avant ce dépôt. Si une empreinte diffère, la passe s'arrête avant lecture.

## Grille et conventions d'effet, posées avant les chiffres
Cellule = (porteur, famille, k, f, nul) ; cent cellules attendues. Familles et effets, calculés sur les valeurs déposées des sorties (non re-mesurées) :
- famille conditionnel (paires consécutives de k-mères répétés à distance > 1 000) : E_frac = log2 du rapport des fractions conditionnelles réel/nul (dit nul si la fraction du nul est nulle) ; E_med = réduction médiane relative déposée ; E_log = écart déposé de moyenne log10 (nul − réel).
- famille arrangement (distances consécutives, intra-kilobase) : mêmes effets sur les champs déposés de l'arrangement.
- famille spectre (fraction de positions répétées) : E_log := écart absolu déposé de fraction répétée (réel − nul) ; E_frac := écart relatif déposé de distincts (réel − nul, négatif = réel moins distinct) ; E_med := absent, dit tel.
Le verdict conjoint déposé (`tenu`) est porté par cellule tel quel, sans recompute.

## Seuils, posés avant les chiffres
- INV-1 (le signe, verdict principal) : E_log > 0 dans toutes les cellules de la grille — le réel plus regroupé que chacun de ses nuls, à travers toutes les traversées. Si une seule cellule a E_log ≤ 0, le signe ne persiste pas, l'invariant n'est pas détecté au grade des traces déposées, et la cellule fautive est nommée. Le signe, pas le seuil conjoint : les verdicts déposés tombent là où l'effet existe mais sous le seuil — c'est la différence entre la relation et sa tenue, mesurée ici pour la première fois sur la grille entière.
- INV-2 (le contour) : la carte des verdicts conjoints déposés est rapportée entière, par porteur, famille, k, f et nul, sans sélection. Le contour est la mesure : l'invariant détecté est attendu conditionnel, sa condition dite — la lecture d'avance est que les tombés se concentrent contre les nuls qui préservent la géographie (blocs) et aux porteurs autres que le chromosome 21 ; la mesure dira, la lecture d'avance ne la remplace pas.
- Ω′ (la reprise) : par série (porteur, famille, f, nul) où k varie, la dérive de E_log entre pas adjacents est comptée (croissant strict / décroissant / nul) et la direction majoritaire de chaque série dite — dix-neuf séries attendues, toutes rapportées, aucune choisie après coup. Aucun seuil de monotonie n'est posé : la reprise décrit la forme de l'effet à travers l'échelle, le verdict INV-1 porte le signe. Si une série a une majorité décroissante, elle est dite telle, jamais lissée.
- La reprise du compute lui-même : deux exécutions byte-identiques exigées (cmp/md5), l'invariant du processus lu dans sa propre re-lecture.

## Limites connues d'avance
Les familles ne couvrent pas toutes les cases : le conditionnel n'existe qu'en chromosome 21 et E. coli, le f=5/f=20 ne couvre que l'arrangement et le spectre, la levure masquée n'a pas de conditionnel — les cases manquantes sont dites manquantes, pas déduites. Le signe positif partout ne prouve rien de biologique : regroupements statistiques de répétitions exactes, pas fonctions ; mesurer n'est pas prouver. Un invariant qui tiendrait aussi contre les blocs partout ne serait pas pour cela un contenant du tout.

## Falsification
Si un terme de la grille contredit INV-1, la détection tombe et se dit au premier tour suivant, sans retouche des pièces publiées. Si les empreintes d'entrée diffèrent des annoncées, la passe s'arrête avant lecture. Si les deux exécutions divergent, rien de la sortie n'est publié.
