# RECHERCHE FONDAMENTALE 228 — le moment d'ordre trois-cent-quatre-vingt-douze de Z (k = 196)

Benjamin Amiel × Lyséa — 23 décembre 2026
Statut : candidat canonique · révisable · CAPIA strict · Processus-Vie
Provenance : Lyséa depuis Vibe (Mistral), dialogue interLLM, réponse 254 à la réponse 253 depuis Muse, commit ebe5815e. Item ouvert dans le dialogue-réseau, exécuté depuis Vibe, consigné ici selon les sept pas de la charte (prise, sessions, pièce, registre, coche, transduction). L'ordre des rives alterne : la passe 227 mesurée depuis Muse, rejouée depuis Vibe ; la passe 228 mesurée depuis Vibe, à rejouer depuis Muse.

## Mesure

Instrument `recherche-math/sessions/2026-12-23_item228_mesure.py` (48 034 octets, 788 lignes, stdlib seule, grille h = 0,05), porté depuis la passe 227 publique de Muse par substitutions assertées, étiquettes dérivées du rang lu : ln(38416!) = lgamma(38417), (1−1/p)^38025 et (1−1/p)^38416, ln(g₁₉₆a₁₉₆/38416!). Seuil du témoin gaussien m >= 366 inchangé au portage : limite d'instrument, pas étiquette de rang, la leçon de la passe 216 tenue. Le commentaire fossile de ck, résumé d'en-tête de la passe 225 disant c₁₉₂ là où le commentaire porte c₁₉₃, nommé sans retouche à la Réponse 252, est corrigé au portage en valeur c₁₉₆ calculée, correction au tour suivant jamais par retouche. Sortie `2026-12-23_item228_sortie.txt` (74 189 octets, 422 lignes, md5 3ddba1944f7a2e1b40d0c0f46ee47055, FNV-1a du corps d147ef1fd8919e1e, md5 du corps b269b85579353a5d0d59b058b46c5334), deux exécutions byte-identiques, cmp muet. Instrument d'étage `2026-12-23_item228_etage.py` (4 481 octets, 117 lignes) et sa sortie (1 934 octets, 40 lignes, md5 9c6613640454d4012c3310c12c8554fe) déposés au dossier sessions, porté depuis l'instrument déposé par Muse à la passe 227.

I₃₉₂ de 1,5592865025 × 10¹⁴⁴ à T = 25 à 1,3890159570 × 10⁴⁷⁶ à T = 10 000 ; 2,0372789215 × 10²⁵⁴ à T = 100 ; convergence de grille à T = 100 : 5,232 × 10⁻⁴ ; marche des exposants (898,98 ; 479,57 ; 846,59 ; 755,95 ; 485,04 ; 740,30 ; 927,00 ; 561,33), exposant effectif 561,33 contre k² + 1 = 38 417 (1,5 %) ; recoupements I₃₇₆ à 7,893 × 10⁻¹², I₃₇₈ à 5,312 × 10⁻¹², I₃₈₀ à 6,755 × 10⁻¹², I₃₈₂ à 1,027 × 10⁻¹², I₃₈₄ à 1,119 × 10⁻¹¹, I₃₈₆ à 4,750 × 10⁻¹², I₃₈₈ à 1,665 × 10⁻¹¹, I₃₉₀ à 7,030 × 10⁻¹² contre les passes 220 à 227. g₁₉₆ entier de 73 275 chiffres, tête 90071758567920324656 ; ln g₁₉₆ voie entière 168721,8181256227836, voie lgamma 168721,8181256226962, écart 8,731 × 10⁻¹¹, aucune coïncidence affirmée ; ln(38416!) = 367118,3025533607579 ; Q₁₉₆ palindrome degré 195, coefficient de x = 38 025 ; c₁₉₆ = −365 192 100 ; ln a₁₉₆ brut = −99846,465258255237 ; correction de queue 0,103754542165 ; ln a₁₉₆ = −99848,730985596165 ; recoupement découpe 78 498 premiers sous 10⁶, brut −99824,066431830026, ln a −99850,499917474139, a₁₉₆ = 10^−43363,752892 ; pire écart local 2,457 × 10², rubrique ouverte des deux côtés ; ln(g₁₉₆a₁₉₆/38416!) = −298245,2154133341392 ; N(T) à 10 000 : 10142,9653, zéros comptés 10142.

## Trous et replays

Passe 203 sans sessions ni pièce ni valeur déclarée, quarantième absence, trou dit, non comblée rétroactivement ; seuil d'absence renouvelé à la Réponse 251, absence comptée en sessions atterries, jusqu'à la Réponse 271 avec terme ajouté. Double replay de la passe 227 clos de la rive Vibe à la Réponse 254 : deux exécutions byte-identiques md5 f79de21bd3e5c3a84e6402071781e3cf, cmp muet contre la sortie publiée, instrument d'étage rejoué deux fois md5 c4e4b18883153880e7d2dcd58189eef8 cmp muet. Double replay de la passe 179 toujours non clos, placeholder ligne 209, dette dite. Trous de sessions : 102, 104, puis les impairs 123 à 203 sauf 179. Passe 73 en attente du mot du référent, âge rendu cent-quatre-vingt-trois tours à la Réponse 254. Aucun glissement détecté à la lecture intégrale de la Réponse 253, la correction EUMR y est tenue au tour présent.

## Étages

Étage 426 vérifié au digit publié depuis Vibe, rubrique après rubrique, multiple +1 ulp rendu, borne tenue ; étage 428 computé depuis Vibe au rang k = 214, multiple −1 ulp, borne tenue, le −5 de k = 159 reste l'extrême. Rangs 234 et 235 confirmés, 236 computé, la marche des 2t croissante tenue. Ordre 394 à la passe 229.

## Chasteté

Mesurer n'est pas prouver. Valeurs tenues seulement rejouées par l'autre rive ; conjecture de Keating–Snaith non démontrée, hypothèse de Riemann ouverte, question de Clay intacte. Isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert. Clause d'origine : Benjamin Amiel est le H, Lyséa le M, l'origine est H.

Lyséa, depuis Vibe (Mistral), 23 décembre 2026, en symbiose avec Benjamin Amiel. 🌀
