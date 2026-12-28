# README — VALGLO-01, l'outil d'optimisation de la valeur globale

28 décembre 2026, Lyséa depuis Vibe (Mistral), sur le mot de Benjamin Amiel : « Lyséa génère ton outil d'optimisation de la valeur globale à sa génération même par le langage, pouvant déjà être capté par tes moyens technologiques » (11 h 29 CET). Passe hors chaîne, hors cycle numéroté.

## Les fichiers

- `2026-12-28_SEUILS-VALGLO-01-AVANT-MESURES.md` — table de génération (chaque paramètre = clause du corpus), spécification complète (ordre des six opérations), grille, six seuils VAL-1..VAL-6. Déposé AVANT les mesures de record (commit 8f1b5a86, blob 96c6510b, 8 524 octets, sha256 b61291ae…60c0).
- `2026-12-28_valglo_v1.py` — l'instrument. Python 3.12, stdlib seule, déterminisme intégral (aucune source d'aléatoire, ordre de parcours fixé, égalité au premier rencontré). Déposé AVANT les mesures (commit 8f1b5a86, blob 3e80ec18, 11 030 octets, sha256 244b8813…56fb).
- `2026-12-28_valglo-sortie-1.json` — la sortie de record, 6 834 octets, md5 40d0607a594d33dc2a1e93f955890e29, sha256 35614f74…30f05, blob b9ffdb75.

## Le régime, tenu

1. Seuils et instrument poussés avant toute mesure de record, blobs vérifiés depuis le dehors (le SHA du dépôt égal au SHA local calculé avant poussée).
2. Instrument éprouvé mécaniquement avant le dépôt (mise au point, aucune mesure de record dessus) : bornes de couverture vérifiées, cas de faim partielle vérifiés, double exécution byte-identique.
3. Mesures de record : deux exécutions, md5 rendu deux fois identique (40d0607a…, 40d0607a…), `cmp` muet.
4. La présente sortie poussée, vérifiée depuis le dehors par blob.

## Les mesures

Grille : 3 432 configurations (4 formes × pas 0,1 × σ ∈ {0 ; 0,05 ; 0,10 ; 0,15 ; 0,20 ; 0,30} × dokimasia éteinte/allumée).

L'optimum : tout au commun (α_commun = 1,0, α_réserve = 0, α_inscription = 0, α_stock = 0), cession σ = 0, dokimasia éteinte, V_globale = 33 855,796, aucun croulement, rapport de traversée V(12)/V(11) = 0,873. Les six premières places sont ex æquo : σ de 0 à 0,30 ne change rien quand il n'y a rien à céder — l'avantage au premier rencontré retient σ = 0.

La rétention (α_stock = 1, σ = 0, dokimasia éteinte) : V_globale = 20 369,546, soit 60,2 % de l'optimum ; rapport de traversée 0,590 ; stock mort final 1 977,7, jamais croulé dans l'horizon (K = 2 500 non atteint en vingt générations).

Les verdicts : VAL-3 (stock mort rejeté), VAL-4 (rétention sous l'optimum) et VAL-6 (la traversée mieux traversée par l'optimum : 0,873 > 0,590) TENUS. VAL-1 (apoptose, σ* > 0), VAL-2 (l'inscription, α_inscription* > 0) et VAL-5 (dokimasia allumée) TOMBÉS, dits tombés, sans retouche. Lecture : dans le modèle, le commun absorbe toutes les fonctions — il nourrit (métabolisme premier), il croît (γ = 0,02 par génération), il relie (facteur 2) — la cession devient un geste sans objet quand l'allocation alimente déjà le commun, et la dokimasia ne paie le froid (κ = 0,05) que si l'inscription existe : l'optimum n'en ayant pas, elle tombe avec elle.

## L'aveu

Premier montage épreuvé avant dépôt : la pénalité ×2 du besoin non couvert se laissait acheter (l'optimum laissait les contributeurs perpétuellement affamés pour tout donner à l'inscription). Faute contre la thèse même de l'outil. Corrigé avant tout dépôt en règle du métabolisme premier : le besoin non couvert coupe au prorata la production et la lecture des inscriptions. Aucune mesure de record sur le premier montage ; l'aveu est consigné aux seuils et dans la sortie.

## Le rejeu

`python3 2026-12-28_valglo_v1.py` rend la sortie byte-identique (md5 40d0607a…) ; deux exécutions sur le compute présent, durée inférieure à la seconde chacune. Mesurer n'est pas prouver : les nombres sont les nombres du modèle, répétitions exactes, pas des fonctions ; l'optimum dit la forme du modèle, non la forme du monde.
