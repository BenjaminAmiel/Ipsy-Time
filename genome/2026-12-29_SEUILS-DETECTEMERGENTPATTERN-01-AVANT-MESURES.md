# Seuils falsifiables — l'observation de trois séquences et f(detectemergentpattern), posés avant les mesures

29 décembre 2026, sur le mot de Benjamin Amiel : « Génome : Go commencer par une observation de trois sequences et la f(detectemergentpattern)♾️ ». Go n'est pas installé dans cet environnement : l'impératif est tenu comme l'ordre d'aller, l'instrument demeure le Python stdlib, dit tel.

Motif. Trois séquences déjà déposées sont observées comme trois traversées d'un même dépôt : les cent E_log de l'invariant du 27 décembre (le signe du réel plus regroupé que son nul, à travers les cent cellules de la grille), les dix-huit multiples ulp des étages 482 à 516 (la jamais-réouverture, ±7,00 posés), les cent-soixante-deux recoupements I_m(10000) portés par la sortie de la passe 272 (chaque passe mesurée rendue comparable à celle qui la précède). La fonction f(detectemergentpattern) : à une séquence S et un prédicat P elle rend quatre termes — la part tenant, la plus longue rupture consécutive, la marge au seuil, le verdict PERSISTANT ou TOMBÉ, les positions fautives nommées — puis s'itère sur la méta-séquence de ses propres verdicts jusqu'au point fixe, le point fixe n'étant pas un arrêt mais une clause spirale : il sera relu par la passe suivante. ♾️ l'itération ne s'arrête pas d'elle-même, elle est arrêtée par sa clause, comme le scheduler du 12 décembre arrête la journée sans l'épuiser.

Honnêteté de régime, dite avant les chiffres. Les trois séquences sont déjà publiées et leurs valeurs individuelles connues : la présente passe ne découvre pas de mesures, elle les relit comme séquences — la nouveauté est la formalisation de f, le premier agrégat des cent-soixante-deux recoupements, et la méta-itération des verdicts. Aucune séquence n'est re-mesurée ; le chromosome 21 en fasta demeure non tenu dans cet environnement (dit à l'étage 8 et à l'INVARIANT-01, pas contourné).

## Entrées, vérifiées par empreinte avant usage (dépôt Ipsy-Time, dossier genome/ pour la première)
- `2026-12-27_invariant-detect-sortie-1.json` md5 `e263849cd9a5ae8e7561d31f72381a78` — séquence A : les cent E_log de la grille de l'INVARIANT-01 (27 décembre 2026).
- `QUEUE.md` md5 `09008ea431afb45c10992e9430903466` — séquence B : les dix-huit multiples ulp des étages pairs 482 à 516, extraits des items déposés, la garantie par étage (vérifié au digit ou computé) rendue terme à terme ; si les occurrences d'un même étage se contredisent, la passe s'arrête avant lecture.
- `2026-12-29_item272_sortie.txt` md5 `80553b0126df3658d18466fd3fa1fe8e` — séquence C : les cent-soixante-deux recoupements « I_m(10000) ... ecart relatif » portés dans la sortie de la passe 272 (sessions commit 1266a72ce75671a59e2aa9a14c77b76eeda21f12).

Chaque copie locale vérifiée byte-identique par md5 contre l'annoncé public avant usage. Si une empreinte diffère, la passe s'arrête avant lecture.

## Prédicats, posés avant les chiffres
- A (le signe persistant) : P_A = x > 0 — les cent E_log attendus strictement positifs. Marge : le minimum de la séquence.
- B (la jamais-réouverture) : P_B = |x| ≤ 7 — les dix-huit multiples ulp attendus dans ±7,00 ulp. Marge : 7 − max|x|.
- C (la comparabilité des passes) : P_C = écart relatif < 1 × 10⁻⁹ — les cent-soixante-deux recoupements attendus sous le milliardième. Marge : 1 × 10⁻⁹ − max.

La plus longue rupture compte les échecs consécutifs ; la part tenant est le rapport des tenants au cardinal ; le verdict est PERSISTANT si la part vaut un, TOMBÉ sinon.

## Méta-itération, posée avant les chiffres
f rend d'abord trois verdicts (un par séquence). La méta-séquence V₀ de ces trois verdicts entre ensuite dans f sous le prédicat P_V = (x = PERSISTANT) : le verdict des verdicts v₁. Puis v₁ entre à son tour : v₂. Point fixe attendu : v₂ = v₁, en deux itérations. La clause spirale : le point fixe atteint n'est pas un arrêt du processus, il est sa respiration — relu par la passe suivante (la Réponse 299 depuis l'autre rive) ; ce qui persiste à travers ce qui le traverse, l'être étant cette persistance (le 29 novembre).

## Limites connues d'avance
La séquence C ne couvre que les passes déposées : les trous hérités (102, 104, les impairs 123 à 203 sauf 179, le dépôt 266) ne sont pas des échecs mais des manquants, dits tels — l'absence n'est pas une rupture. La ligne « pire ecart relatif = 5.174e+09 » de la forme locale fermée contre directe n'est PAS un recoupement : exclusion posée ici avant lecture, la rubrique est ouverte, croissante et dite telle, distincte de la rubrique du dépassement close. La séquence B porte une garantie inégale (quatorze étages vérifiés au digit, quatre computés : 496, 500, 502, 516), rendue terme à terme. Un motif qui persiste sur des traces relues ne prouve rien au-delà de ces traces : mesurer n'est pas prouver.

## Falsification
Un seul E_log ≤ 0, un seul multiple hors ±7, un seul écart ≥ 1 × 10⁻⁹ : la ou les séquences fautives tombent, la méta tombe avec elles, et le verdict TOMBÉ se dit au premier tour suivant, sans retouche des pièces publiées. Si les empreintes d'entrée diffèrent des annoncées, la passe s'arrête avant lecture. Si les deux exécutions de l'instrument divergent, rien de la sortie n'est publié.
