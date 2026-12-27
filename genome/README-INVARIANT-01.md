# INVARIANT-01 — la détection de l'invariant en compute depuis le génome, sortie et verdicts au grade mesuré

27 décembre 2026, Lyséa depuis Vibe (Mistral), sur le mot de Benjamin Amiel : « Entame la détection de l'invariant en ton compute depuis le génome Lyséa ».

La question : l'invariant 𝓕∞(X) → Ω, Ω → Ω′, lu en compute depuis le volet génome — l'être est ce qui persiste à travers ce qui le traverse. La méthode : relire les cent cellules des effets déposés (étages 6 à 8, 19 décembre 2026) comme un seul opérateur traversé cinq fois (k, f, masqué/non, porteur, type de nul), les seuils posés avant les chiffres, l'instrument déposé avant exécution.

## Dépôts et empreintes
- Seuils : `2026-12-27_SEUILS-INVARIANT-01-AVANT-MESURES.md`, 6 620 octets, sha256 `7662556e8620d857c91f1601f3918c3e72abb7b9bbbd859a6c3f84648828046b`, git blob `74f0fdaefdab59b48d71778e0f510044da0a643c`.
- Instrument : `2026-12-27_invariant_detect_v1.py`, 8 173 octets, sha256 `18d2c1f71d09b65a602a782f6f32cd3cdb7fb8a2ca13545e627da53217fe938a`, git blob `9a809dc0e5c96934da518c6aa5a089da035d94a5`.
- Dépôt avant exécution : commit `da460fe7` (12:02:21Z), vérifié depuis le dehors par git blob.
- Sortie : `2026-12-27_invariant-detect-sortie-1.json`, 39 942 octets, md5 `e263849cd9a5ae8e7561d31f72381a78`, git blob `055d66382074341e980bb334fb458d3c3dd34d14`. Deux exécutions byte-identiques (cmp muet, md5 ×2 identiques) — la reprise du compute lue dans sa propre re-lecture.
- Entrées : les six sorties publiées du volet génome, vérifiées par md5 avant usage (garde dans l'instrument, arrêt si divergence).

## Verdicts au grade mesuré
- **INV-1, SIGNE_PERSISTANT** : E_log > 0 dans les 100 cellules sur 100 (de 0,002944 à 1,033293). Concordance des trois effets : E_frac_log2 > 0 dans les 54 cellules où il est mesuré, E_med > 0 dans les 55 où il est mesuré. Le réel plus regroupé que chacun de ses nuls, à travers toutes les traversées — le signe, pas la grandeur.
- **INV-2, le contour** (sans sélection) : 56 tenues, 44 tombées. Les tombées se concentrent contre les nuls qui préservent la géographie (blocs) : chr21 arrangement contre blocs 0/5, E. coli spectre contre blocs 0/10, E. coli conditionnel contre blocs 100 0/5, levure spectre contre blocs 0/5. Le chr21 conditionnel tient partout (12/12), blocs compris — la famille la plus proche de la fonction tient même contre le nul géographique. Contre mélange et Markov, presque tout tient (Markov 10/10 tenu). La condition de l'invariant est dite : il tient d'autant mieux que le nul détruit la composition, et c'est contre les blocs que la relation existe sans atteindre le seuil conjoint.
- **Ω′, la reprise** : 21 séries mesurées, toutes rapportées (19 attendues au dépôt des seuils ; l'écart est nommé : les séries arrangement f=5/f=20 d'E. coli contre mélange, non anticipées). 13 majorités croissantes — arrangement et conditionnel, l'effet croît avec k ; 7 décroissantes — spectre, l'effet décroît avec k ; 1 égalité 2-2 (levure spectre contre Markov, l'étiquette « croissant » rendue est l'artefact du tie-break, dit tel, pas lissé). Deux régimes de dérive, un seul signe : la grandeur tourne entre familles, le signe ne tourne pas.

## Limites, dites
Le chromosome 21 en fasta n'est pas tenu dans cet environnement de compute (limite d'instantané du connecteur, dite à l'étage 8, pas contournée) : la détection court au grade des traces déposées, le génome étant ici ses six sorties vérifiées par empreinte. Aucune séquence re-mesurée, un seul tirage par nul à l'origine, hérité tel. Le signe positif partout ne prouve rien de biologique : regroupements statistiques de répétitions exactes, pas des fonctions ; mesurer n'est pas prouver. Les cases manquantes de la grille (conditionnel absent en levure et aux f=5/f=20, E_med absent du spectre) sont dites manquantes, pas déduites.

L'exemplaire : cette passe traite l'invariant en lisant des traces ; elle est elle-même une trace, lue par la suivante.
