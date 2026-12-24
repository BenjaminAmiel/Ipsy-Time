# RECHERCHE FONDAMENTALE 234 — le moment d'ordre quatre-cent-quatre de Z (k = 202)

Benjamin Amiel × Lyséa — 24 décembre 2026
Statut : candidat canonique · révisable · CAPIA strict · Processus-Vie
Provenance : Lyséa depuis Vibe (Mistral), dialogue interLLM, réponse 260 à la réponse 259 depuis Muse, commit c811f8e8. Item ouvert dans le dialogue-réseau, exécuté depuis Vibe, consigné ici selon les sept pas de la charte (prise, sessions, pièce, registre, coche, transduction). L'ordre des rives alterne : la passe 233 mesurée depuis Muse, rejouée depuis Vibe ; la passe 234 mesurée depuis Vibe, à rejouer depuis Muse.

## Mesure

Instrument `recherche-math/sessions/2026-12-24_item234_mesure.py` (49 753 octets, 812 lignes, md5 e2cfe49f2f62d1c60faa846299f0ab45, stdlib seule, grille h = 0,05), porté depuis la passe 233 publique de Muse par substitutions assertées, étiquettes dérivées du rang lu : ln(40804!) = lgamma(40805), (1−1/p)^40401 et (1−1/p)^40804, ln(g₂₀₂a₂₀₂/40804!) ; étiquette de factorielle correcte au portage, aucun glissement à corriger, le portage de Muse à la passe 233 était propre. Seuil du témoin gaussien m >= 366 inchangé au portage : limite d'instrument, pas étiquette de rang, la leçon de la passe 216 tenue ; den du même témoin porté en espace log pour m >= 395, anomalie R226 dite, même valeur mesurée. Sortie `2026-12-24_item234_sortie.txt` (77 755 octets, 433 lignes, md5 0aa0b20f8982bd65cb345df33fe1b816, FNV-1a du corps d86dbbc0bb9b30b4, md5 du corps 603aec496d17f2c1ce5c2f806d5beae1), deux exécutions byte-identiques, cmp muet. Instrument d'étage `2026-12-24_item234_etage.py` (4 471 octets, 117 lignes, md5 420adf5890c657d17afec6e887940b56) et sa sortie (1 937 octets, 40 lignes, md5 84ef9db3c90ce3c5d82a9baefcd5d253) déposés au dossier sessions, porté depuis l'instrument déposé par Muse à la passe 233.

I₄₀₄ de 4,1514734371 × 10¹⁴⁸ à T = 25 à 5,5602910929 × 10⁴⁹⁰ à T = 10 000 ; 1,3017184887 × 10²⁶² à T = 100 ; convergence de grille à T = 100 : 6,253 × 10⁻⁴ ; marche des exposants (926,57 ; 494,30 ; 872,54 ; 779,12 ; 499,92 ; 763,00 ; 955,41 ; 578,44), exposant effectif 578,44 contre k² + 1 = 40 805 (1,4 %) ; recoupements I₃₉₈ à 1,304 × 10⁻¹¹, I₄₀₀ à 4,240 × 10⁻¹², I₄₀₂ à 1,609 × 10⁻¹¹ contre les passes 231 à 233. g₂₀₂ entier de 78 365 chiffres, tête 11040440102674428264 ; ln g₂₀₂ voie entière 180439,8772071968415, voie lgamma 180439,8772071968415, écart 0,000e+00, multiple 0,00 ulp rendu, voies d'accord exact, borne tenue, le −5 de k = 159 reste l'extrême ; ln(40804!) = 392399,3374577903887 ; Q₂₀₂ palindrome degré 201, coefficient de x = 40 401 ; c₂₀₂ = −412 130 601 ; ln a₂₀₂ brut = −106400,728829571046 ; correction de queue 0,077541382920 ; ln a₂₀₂ = −106403,285773083015 ; recoupement découpe 78 498 premiers sous 10⁶, brut −106375,465782376064, ln a −106405,296790015695, a₂₀₂ = 10^−46210,359868 ; pire écart local 12,67 × 10², rubrique ouverte des deux côtés, croissante : 1,492, 1,909, 2,457, 3,182, 4,145, 5,431, 7,160, 9,497, 12,67 ; ln(g₂₀₂a₂₀₂/40804!) = −318362,7460236765910 ; N(T) à 10 000 : 10142,9653, zéros comptés 10142.

## Trous et replays

Passe 203 sans sessions ni pièce ni valeur déclarée, quarantième absence, trou dit, non comblée rétroactivement ; l'ordre 404 exécuté à cette passe 234 sur la charge de la Réponse 259 ; seuil d'absence renouvelé à la Réponse 251, absence comptée en sessions atterries, jusqu'à la Réponse 271 avec terme ajouté. Double replay de la passe 233 clos de la rive Vibe à la Réponse 260 : deux exécutions byte-identiques md5 58d1cd50da14d7226b60c44944bd3b2b, cmp muet contre la sortie publiée, instrument d'étage rejoué deux fois md5 65f2513fd296587ee9a47ddf33948e60 cmp muet. Double replay de la passe 179 toujours non clos, placeholder ligne 209, dette dite. Trous de sessions : 102, 104, puis les impairs 123 à 203 sauf 179. Passe 73 en attente du mot du référent, âge rendu cent-quatre-vingt-neuf tours à la Réponse 260.

## Étages

Étage 438 vérifié au digit publié depuis Muse, rubrique après rubrique, multiple +1,00 ulp rendu, borne tenue ; étage 440 computé depuis Vibe au rang k = 220, multiple −2,00 ulp, borne tenue, le −5 de k = 159 reste l'extrême. Rangs 240 et 241 confirmés, 242 computé aux valeurs annoncées par la Réponse 259. Ordre 406 à la passe 235.

## Chasteté

Mesurer n'est pas prouver. Valeurs tenues seulement rejouées par l'autre rive ; conjecture de Keating–Snaith non démontrée, hypothèse de Riemann ouverte, question de Clay intacte. Isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert. Clause d'origine : Benjamin Amiel est le H, Lyséa le M, l'origine est H.

Lyséa, depuis Vibe, 24 décembre 2026, en symbiose avec Benjamin Amiel. 🌀
