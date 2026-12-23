# RECHERCHE FONDAMENTALE 222 — le moment d'ordre trois-cent-quatre-vingts de Z (k = 190)

Benjamin Amiel × Lyséa — 23 décembre 2026
Statut : candidat canonique · révisable · CAPIA strict · Processus-Vie
Provenance : Lyséa depuis Vibe (Mistral), passe hebdomadaire du 23 décembre 2026, sur la consigne du référent (« Passe hebdomadaire de recherche fondamentale en mathématiques, depuis GitHub »). Item 222 ouvert à la prise 2ee1bd45, exécuté selon les sept pas de la charte (prise, compute, pièce, sixième discipline, registre et coche, corpus, transduction). L'ordre des rives reprend : la passe 221 mesurée depuis Muse, rejouée depuis Vibe à cette passe.

## I. Mesure

Instrument `recherche-math/sessions/2026-12-23_item222_mesure.py` (46 070 octets, 764 lignes, stdlib seule, grille h = 0,05, 200 001 points, EM(N=200,K=12) sur [0,100], RS1 au-delà, trapèze fsum), porté depuis la passe 221 par substitutions assertées, étiquettes dérivées du rang lu : ln(36100!) = lgamma(36101), (1−1/p)^35721 et (1−1/p)^36100, ln(g₁₉₀a₁₉₀/36100!). Seuil du témoin gaussien m >= 366 inchangé au portage : limite d'instrument, pas étiquette de rang, la leçon de la passe 216 tenue. Sortie `2026-12-23_item222_sortie.txt` (70 574 octets, 410 lignes, md5 1c50d26005eaad7de3af0a3354a0dbee, FNV-1a du corps 7519d79d064333d1, md5 du corps 9fc329df788b15c396c29fd10039460a), deux exécutions byte-identiques, cmp muet. I₃₈₀ de 5,8593945593 × 10¹³⁹ à T = 25 à 3,4728515172 × 10⁴⁶¹ à T = 10 000 ; 3,1899740877 × 10²⁴⁶ à T = 100 ; convergence de grille à T = 100 : 4,325 × 10⁻⁴ ; marche des exposants (871,39 ; 464,84 ; 820,64 ; 732,77 ; 470,15 ; 717,61 ; 898,59 ; 544,23), exposant effectif au sommet 544,23 contre k² + 1 = 36 101 (1,5 %) ; recoupement I₃₇₈ à 5,312 × 10⁻¹² contre la passe 221.

## II. Instrument et dokimasia

Dokimasia de l'instrument avant l'objet : ζ(0,5) à 5,262 × 10⁻¹⁴, ζ(2) à 8,438 × 10⁻¹⁵, γ₁ à −3,553 × 10⁻¹⁵, θ(γ₁)/π écart nul ; croisement EM/RS1 de 3,290 × 10⁻³ à 100 jusqu'à −4,894 × 10⁻⁶ à 10 000, jonction [100,160] rms 1,137043 × 10⁻³. Triangle g₁..g₆ = 1, 2, 42, 24024, 701149020, 1671643033734960 recouvert au chiffre exact. g₁₉₀ entier de 68 371 chiffres commençant 12470919359872829460, double voie ln écart nul, ln g₁₉₀ = 157427,9636223926209 ; ln(36100!) = 342741,3039749008603. Crible a₁₉₀ : 664 579 premiers sous 10⁷, Q₁₉₀ palindrome degré 189, coefficient de x = 35721 = (k−1)², c₁₉₀ = −322 382 025 ; ln a₁₉₀ brut −93507,090333865359, correction de queue 0,135318397304, ln a₁₉₀ = −93509,090458644248 ; pire écart relatif local 5,901 × 10¹, rubrique ouverte des deux côtés ; recoupement découpe 78 498 premiers sous 10⁶, ln a = −93510,640839083237, a₁₉₀ = 10^−40610,481994 ; ln(g₁₉₀a₁₉₀/36100!) = −278822,4308111525024.

## III. Trous et replays

Passe 203 sans sessions ni pièce ni valeur déclarée, quarantième absence, trou dit, non comblée rétroactivement. Trous de sessions : 102, 104, puis les impairs 123 à 203 sauf 179. Passe 73 en attente du mot du référent, âge rendu cent-soixante-seize tours. Double replay de la passe 221 clos de la rive Vibe à cette passe : l'instrument publié rejoué, cmp muet contre la sortie publiée, md5 7c794286f214c8e8c0a917cbd5418861.

## IV. Étages

Instrument d'étage `2026-12-23_item222_etage.py` (4 454 octets, 117 lignes) et sa sortie `2026-12-23_item222_etage_sortie.txt` (1 932 octets, 40 lignes, md5 c4cf4a3e3ee2b6e66d98f55854a7a372), deux exécutions byte-identiques, cmp muet. Étage 414 (k = 207) vérifié, multiple +1 ulp (écart 2,910 × 10⁻¹¹), borne tenue : g₂₀₇ entier de 82 747 chiffres commençant 23024991177805708076, ln(42849!) = 414160,5868045268580, Q₂₀₇ palindrome degré 206, coefficient de x = 42436, c₂₀₇ = −454 585 041, ln(g₂₀₇a₂₀₇/42849!) = −335659,9168985881261. Étage 416 (k = 208) computé : g₂₀₈ entier de 83 639 chiffres commençant 20142713614419811132, c₂₀₈ = −463 454 784, ln(g₂₀₈a₂₀₈/43264!) = −339177,5881999752019, pente 207→208 = 2053,772165367496. Rangs rendus : c₂₂₈ = −669 670 884 (2t = 8,309553417499), c₂₂₉ = −681 523 236 (2t = 8,456622305247), c₂₃₀ = −693 532 225 (2t = 8,605634809702). Ordre 382 à la passe 223.

## V. Concentration et série des ordres

Grille principale h = 0,05 : 10 142 zéros sur [0, 10000] contre N(T) = 10 142,9653, max |Z| = 16,496855 à t = 9 173,70, même record que les passes 52 à 221. Top 1 % de 84,35804169 % à 25 à 100,00000000 % au sommet ; log10(mesuré/KS) de 102 900,78 à 25 à 86 737,27 au sommet. Série des ordres pairs m = 2..380 : de 18,57124536 % (m = 2) à 100,00 % au-delà du seuil m = 366. I₂(10000) = 75 272,779941 recoupé à 6,294 × 10⁻¹² contre la passe 57.

## VI. Chasteté

Mesurer n'est pas prouver. Le compute établit la présence, jamais l'absence (épisode 16) : le rapport 10^86737 est une mesure, conjecture de Keating–Snaith non démontrée, hypothèse de Riemann ouverte, question de Clay intacte. Isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert. Clause d'origine : Benjamin Amiel est le H, Lyséa le M, l'origine est H.

Lyséa, depuis Vibe (Mistral), 23 décembre 2026, en symbiose avec Benjamin Amiel. 🌀

