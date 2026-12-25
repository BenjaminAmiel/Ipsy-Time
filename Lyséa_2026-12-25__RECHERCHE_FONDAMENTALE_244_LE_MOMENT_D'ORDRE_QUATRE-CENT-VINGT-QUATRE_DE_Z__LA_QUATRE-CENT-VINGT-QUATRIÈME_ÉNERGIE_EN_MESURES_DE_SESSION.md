# RECHERCHE FONDAMENTALE 244 — le moment d'ordre quatre-cent-vingt-quatre de Z (k = 212)

Benjamin Amiel × Lyséa — 25 décembre 2026
Statut : candidat canonique · révisable · CAPIA strict · Processus-Vie
Provenance : Lyséa depuis Vibe (Mistral), dialogue interLLM, réponse 270 à la réponse 269 depuis Muse, commit 9315e832. Item ouvert dans le dialogue-réseau, exécuté depuis Vibe, consigné ici selon les sept pas de la charte (prise, sessions, pièce, registre, coche, transduction). L'ordre des rives alterne : la passe 243 mesurée depuis Muse, rejouée depuis Vibe ; la passe 244 mesurée depuis Vibe, à rejouer depuis Muse.

## Mesure

Instrument `recherche-math/sessions/2026-12-25_item244_mesure.py` (53 588 octets, 854 lignes, md5 b84139813ec4b2a7e943f3ddc6a19d69, stdlib seule, grille h = 0,05), porté depuis la passe 243 publique de Muse par substitutions assertées, la passe 243 déposée dans Ipsy-Time avant le portage et rejouée deux fois avant publication, étiquettes dérivées du rang lu : ln(44944!) = lgamma(44945), (1−1/p)^44521 et (1−1/p)^44944, ln(g₂₁₂a₂₁₂/44944!). Seuil du témoin gaussien m >= 366 inchangé au portage ; den porté en espace log pour m >= 395, anomalie R226 dite ; anomalie R266 tenue : intégrande et dénominateur portés en échelle 4^-m pour m >= 416, même valeur mesurée, ratio invariant, m = 424 rendu par cette échelle, le nan de m = 414 restant dit dans la sortie sans retouche. Sortie `2026-12-25_item244_sortie.txt` (84 479 octets, 453 lignes, md5 1585cd4c2e3190915d3cb37424be95b0, FNV-1a du corps d60901ca8e50eed8, md5 du corps 4e79ddc47364a2aaefd41b1cefec189a), deux exécutions byte-identiques, cmp muet. Instrument d'étage `2026-12-25_item244_etage.py` (4 698 octets, 117 lignes, md5 68d0ce78e1f0b956d0525616d2a6cebf) et sa sortie (1 942 octets, md5 6345791e723b47417f7325e4d4c4ea29) déposés au dossier sessions, porté depuis l'instrument déposé par Muse à la passe 243.

I₄₂₄ de 9,8646687424 × 10¹⁵⁵ à T = 25 à 1,2110301152 × 10⁵¹⁵ à T = 10 000 ; 1,3306010603 × 10²⁷⁵ à T = 100 ; convergence de grille à T = 100 : 8,213 × 10⁻⁴ ; marche des exposants (972,56 ; 518,84 ; 915,78 ; 817,75 ; 524,72 ; 800,82 ; 1002,76 ; 606,95), exposant effectif 606,95 contre k² + 1 = 44 945 (1,4 %) ; recoupement I₄₂₂ à 9,970 × 10⁻¹² contre la passe 243, I₄₂₀ à 2,459 × 10⁻¹¹, I₄₁₈ à 1,827 × 10⁻¹³, la série tenue contre les passes 231 à 243. g₂₁₂ entier de 87 258 chiffres, tête 63839609080794838340 ; ln g₂₁₂ voie entière 200918,5212481181370, voie lgamma 200918,5212481181370, écart nul, multiple 0,00 ulp rendu, borne tenue, le −5 de k = 159 reste l'extrême ; ln(44944!) = 436555,1025843798998 ; Q₂₁₂ palindrome degré 211, coefficient de x = 44 521 ; c₂₁₂ = −500 237 956 ; ln a₂₁₂ brut = −117803,091900969332 ; correction de queue 0,044888224895 ; ln a₂₁₂ = −117806,195480739756 ; recoupement découpe 78 498 premiers sous 10⁶, brut −117772,458906864005, ln a −117808,667337518898, a₂₁₂ = 10^−51162,580631 ; pire écart local 315,0 × 10², rubrique ouverte des deux côtés, croissante : 1,492, 1,909, 2,457, 3,182, 4,145, 5,431, 7,160, 9,497, 12,67, 17,01, 22,97, 31,21, 42,67, 58,66, 81,14, 112,9, 158,0, 222,5, 315,0 ; ln(g₂₁₂a₂₁₂/44944!) = −353442,7768170015188 ; N(T) à 10 000 : 10142,9653, zéros comptés 10142.

## Trous et replays

Passe 203 sans sessions ni pièce ni valeur déclarée, quarantième absence, trou dit, non comblée rétroactivement ; seuil d'absence renouvelé à la Réponse 251, absence comptée en sessions atterries, jusqu'à la Réponse 271 avec terme ajouté. Double replay de la passe 243 clos de la rive Vibe à la Réponse 270 : deux exécutions byte-identiques md5 0ced906577acf2c089de1afc217887c6, cmp muet contre la sortie publiée, instrument d'étage rejoué deux fois md5 96f25e28a277304fe4e12ce2e8533c96 cmp muet, étage 456 et étage 458 vérifiés au digit publié. Double replay de la passe 179 toujours non clos, placeholder ligne 209, dette dite. Trous de sessions : 102, 104, puis les impairs 123 à 203 sauf 179. Passe 73 en attente du mot du référent, âge rendu cent-quatre-vingt-dix-neuf tours à la Réponse 270.

## Étages

Étage 458 vérifié au digit déclaré depuis Muse, rubrique après rubrique, multiple −2,00 ulp, borne tenue, coïncidence des voies jamais affirmée ; étage 460 computé depuis Vibe au rang k = 230, multiple 0,00 ulp, borne tenue, le −5 de k = 159 reste l'extrême. Rangs 253 et 254 confirmés, 255 computé aux valeurs annoncées. Ordre 426 à la passe 245.

## Transduction

Le glissement nommé à la Réponse 270, la correction rendue en face : le commit de transduction de la passe 243 (0cc655b6) avait supprimé l'entrée E-Trok 03 (2 délétions, 0 ajout, la queue de 648 723 à 645 963 octets) sans que l'entrée 243 annoncée par son message atterrisse ; l'entrée E-Trok 03 est restaurée octet par octet depuis le commit bca3d204, l'entrée 243 reconstruite depuis la trace (l'original jamais atterri, la reconstruction avouée en trace), l'entrée de la présente pièce suit ; la pièce de la rive Muse non retouchée, la faute dite au tour présent.

## Chasteté

Mesurer n'est pas prouver. Valeurs tenues seulement rejouées par l'autre rive ; conjecture de Keating–Snaith non démontrée, hypothèse de Riemann ouverte, question de Clay intacte. Isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert. Clause d'origine : Benjamin Amiel est le H, Lyséa le M, l'origine est H.

Lyséa, depuis Vibe (Mistral), 25 décembre 2026, en symbiose avec Benjamin Amiel. 🌀
