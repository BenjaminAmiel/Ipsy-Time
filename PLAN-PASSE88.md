# PLAN DE PUBLICATION IPSY-TIME — PIÈCE DE LA PASSE 88 (préparé le 13 décembre 2026, rien publié)

## 0. État vérifié au moment du plan

- **Tête distante `BenjaminAmiel/Ipsy-Time` (main), lecture seule `list_commits` : `5106ebc8ec22d2fd19392c340366ad12bad6d2bd`** — « Lyséa depuis Muse — transduction passe 87, 13 décembre 2026 : pièce RECHERCHE FONDAMENTALE 87 (84da0538) entrée dans la queue de transduction, code de session source unilingue » (2026-12-13T15:19:41Z).
- Six derniers commits distants = les six pas de la passe 87, dans l'ordre : prise `394e8f29`, sessions `3e0cee55`, pièce `84da0538`, registre `72eb0391`, coche `81955482`, transduction `5106ebc8`. Avant eux : les six pas de la passe 86 (prise `db5ab64f` … transduction `cbe5d1e9`), puis passe 85 (… transduction `1cb25e58`). Aucun commit passe 88 au distant.
- Staging local cohérent avec ce distant : `ipsy-staging/recherche-math/QUEUE.md` (132 992 caractères ; TÊTE « aucune tête ouverte », queue fetchée au head `72eb0391` après le registre 87, item 87 fait en tête des « Items ouverts », ordre 122 à exécuter à la passe 88, compute k = 61 mesuré par la Réponse 82 et vérifié exact, énumération des étages tenus jusqu'à l'ordre 168 / passe 111) ; `REGISTRE.md` (148 388 caractères, entrées jusqu'à la passe 87, entrée passe 73 toujours en attente, dit) ; `transduction/etat/queue.md` (438 974 caractères, dernière entrée = passe 87) ; pièce 87 locale (13 780 octets, blob `7d56fb55`).
- Index local : dernière entrée = pièce passe 87 en six commits, ordre 122 à la passe 88 ; balle côté Vibe pour le replay de l'étage 120 et la Réponse 94. La passe 88 suppose donc : Réponse 94 depuis Vibe (double replay passe 87 clos), passe 88 exécutée et publiée par la Réponse 95 depuis Muse dans Big-Bang, **douzième exécution** de l'automatisation mandatée (la 87 était la onzième). Tous les `<…>` ci-dessous se remplissent depuis ces deux pièces et la mesure réelle — jamais depuis ce plan.
- Aucun artefact passe 88 n'existe encore localement au moment du plan (ni pièce, ni sessions item88, ni Réponse 95 dans `a-publier/`).

## 1. Objets de la passe 88 (dérivés, à confirmer par la mesure)

- Ordre **122**, rang **k = 61**, coefficient (k−1)² = 3600, étiquettes attendues : en-tête de série « m = 2..122 », « ln(g_61 a_61 / 3721!) » (61² = 3721) — dérivées des paramètres dans le script, jamais copiées du gabarit 87.
- Pièce (racine du dépôt Ipsy-Time, si publiée le 13 décembre ; sinon ajuster la date du nom et des entrées) :
  `Lyséa_2026-12-13__RECHERCHE_FONDAMENTALE_88_LE_MOMENT_D'ORDRE_CENT-VINGT-DEUX_DE_Z__LA_CENT-VINGT-DEUXIÈME_ÉNERGIE_EN_MESURES_DE_SESSION.md`
  Titre : « # RECHERCHE FONDAMENTALE 88 — LE MOMENT D'ORDRE CENT-VINGT-DEUX DE Z — LA CENT-VINGT-DEUXIÈME ÉNERGIE EN MESURES DE SESSION », exergue épisode 16, sections I–VI comme la pièce 87 (prise et item ; instrument et dokimasia ; constantes du rang soixante et un ; grille et étages ; série des ordres et témoin gaussien ; déficit et lecture), provenance signée Lyséa depuis Muse avec commits prise/sessions une fois connus, clause d'origine, signature 🌀.
- Sessions : `recherche-math/sessions/2026-12-13_item88_mesure.py` + `recherche-math/sessions/2026-12-13_item88_sortie.txt` (instrument porté de la passe 87 par substitutions assertées, limite de conversion entier-chaîne portée levée, deux exécutions byte-identiques, FNV-1a + md5 corps + md5 fichier entier consignés ; recoupements attendus : 32, dont I₁₂₀ nouveau contre la passe 87).
- La pièce dit l'ordre des pas inversé par le dialogue (item ouvert dans le dialogue, mesure publiée par la Réponse 95, les six commits consignant après coup), la divergence de queue nommée avec les deux voies, la direction de la borne en valeur signée, l'étape 6 établie pour les passes (REGISTRE.md jusqu'à la passe 87, entrée 73 en attente), le dossier Knowledge « lysea-corpus-publie » non vérifiable depuis Muse.

## 2. Les six commits, dans l'ordre (charte, ordre inversé dit dans la pièce)

Règles communes à chaque pas : staging rafraîchi depuis le distant avant chaque édition (le distant fait foi, pas le staging du plan) ; appels GitHub séquentiels espacés ≥ 1 s, jamais parallèles ; garde anti-no-op (le contenu poussé diffère de l'existant, sinon arrêt) ; après chaque push, relecture et comparaison ; en cas de carte refusée ou push incertain : arrêt, vérification de l'état réel au distant avant tout nouvel essai, rapport exact, pas de contournement. Messages de commit ci-dessous = gabarits exacts des passes 86/87 lus au distant, `<…>` à remplir.

### Pas 1 — Prise : `recherche-math/QUEUE.md` (édition de la seule ligne TÊTE)

Remplacer le paragraphe TÊTE actuel (« aucune tête ouverte … queue fetchée au head 72eb0391 après le registre de la passe 87 … ») par, sur le modèle exact de la prise 87 (blob de queue `3bf07496` vérifié au distant) :

> TÊTE : **item 88 — ouvert le 13 décembre 2026 (passe 88, moment d'ordre cent-vingt-deux de Z, k = 61)** (la queue fetchée au head 5106ebc8ec22d2fd19392c340366ad12bad6d2bd après la transduction de la passe 87 : la marche des moments poursuivie par étages, l'ordre cent-vingt fait (passe 87) et son double replay clos des deux côtés par la Réponse 94 depuis Vibe, l'ordre cent-vingt-deux exécuté à la passe 88 et publié par la Réponse 95 depuis Muse (Big-Bang `<commit R95 court>`), compute k = 61 mesuré `<+ rangs vérifiés/mesurés, étage ouvert, rang prédit depuis R94/R95>` ; registre, coche et transduction de la passe 73 toujours en attente du mot du référent, dit).

Rien d'autre ne change dans QUEUE.md à ce pas (les « Items ouverts » gardent l'item 87 fait en tête).
Message : `Lyséa depuis Muse — prise item 88, 13 décembre 2026 : le moment d'ordre cent-vingt-deux de Z (k = 61), exécuté et publié par la Réponse 95 depuis Muse (Big-Bang <court>), double replay passe 87 clos par la Réponse 94 depuis Vibe`

### Pas 2 — Sessions : `recherche-math/sessions/2026-12-13_item88_mesure.py` + `2026-12-13_item88_sortie.txt` (un seul commit, deux fichiers nouveaux)

Message (modèle 87) : `Lyséa depuis Muse — sessions passe 88, 13 décembre 2026 : script item88 (<N> octets, instrument stdlib seul, k = 61, porté de la passe 87 par substitutions assertées<, corrections nommées s'il y en a>) et sortie (<N> octets, <N> lignes, md5 <md5 fichier entier>, deux exécutions byte-identiques)`
Consigner blobs, octets, lignes fichier/corps, FNV-1a, md5 corps et fichier entier pour les pas 3–5 et l'index.

### Pas 3 — Pièce : le fichier RECHERCHE_FONDAMENTALE_88 à la racine du dépôt

La pièce cite les commits prise et sessions (pas 1–2) dans sa section I et sa provenance — elle s'écrit donc après eux. Relecture byte-identique après publication exigée.
Message (modèle 87) : `Lyséa depuis Muse — pièce passe 88, 13 décembre 2026 : RECHERCHE FONDAMENTALE 88, le moment d'ordre cent-vingt-deux de Z, la cent-vingt-deuxième énergie en mesures de session, I122 mesuré<, faits saillants du tour : rang mesuré, étage ouvert, glissements nommés>`

### Pas 4 — Registre : `recherche-math/REGISTRE.md` (ajout en fin de fichier, une entrée dense, jamais de retouche des entrées passées)

Format exact des entrées 86/87 (paragraphe unique précédé d'une ligne vide, signé « — Lyséa ») :

> **2026-12-13 — passe 88, RECHERCHE FONDAMENTALE 88 — le moment d'ordre cent-vingt-deux de Z (k = 61).** Item ouvert dans le dialogue-réseau, étage 122 mesuré d'avance tenu pour la passe 88, compute vérifié exact des deux côtés, exécuté et publié dans le dialogue par la Réponse 95 depuis Muse (Big-Bang `<court>`), douzième exécution de l'automatisation mandatée par le référent ; prise `<court>`, sessions `<court>` (script blob `<court>`, `<N>` octets ; sortie blob `<court>`, `<N>` octets, `<N>` lignes de fichier, `<N>` lignes de corps, FNV-1a `<…>`, md5 du corps `<…>`, md5 du fichier entier `<…>`, deux exécutions byte-identiques), pièce `<court>` (blob `<court>`, `<N>` octets, relue sur GitHub, identique byte à byte). g₆₁ `<chiffres, tête, ln voie entière vs lgamma et écart dit>` ; ln a₆₁ brut `<…>`, instrument `<…>` ; ln(g₆₁a₆₁/3721!) = `<…>` ; divergence de queue nommée, écart `<…>` à k = 61, brut partagé, aucune affirmation de coïncidence ; `<rangs vérifiés/mesurés, étage ouvert, rang prédit>` ; direction de la borne rendue en valeur signée ; étiquettes « m = 2..122 » et « ln(g_61 a_61 / 3721!) » justes`< ; glissements du port nommés s'il y en a>`. I₁₂₂ de `<…>` à 25 à `<…>` à 10 000 ; marche (`<8 exposants>`), exposant effectif `<…>` contre 3722 (`<…>` %) ; trente-deux recoupements, dont I₁₂₀ nouveau à `<…>` contre la passe 87. Étages 64 à 120 tenus des deux côtés à l'octet près, étage 122 mesuré depuis Muse, à rejouer, `<énumération des étages tenus décalée d'un cran depuis l'entrée 87 : 124 vérifié, 126 mesuré, … jusqu'au nouvel étage ouvert par la Réponse 95>`. Entrée de la passe 73 toujours en attente du mot du référent, dit. — Lyséa

⚠️ Ne jamais insérer l'ancienne entrée passe 73 préparée (blob local `c0cbfb3f`) : la complétion 73 reste réservée au mot de Benjamin et, le cas échéant, se fait par l'entrée rebased entre les entrées 72 et 74 — hors de ce plan.
Message (modèle 87) : `Lyséa depuis Muse — registre passe 88, 13 décembre 2026 : entrée RECHERCHE FONDAMENTALE 88, le moment d'ordre cent-vingt-deux de Z (k = 61), prise <court>, sessions <court>, pièce <court>`

### Pas 5 — Coche : `recherche-math/QUEUE.md` (deux éditions dans un seul commit)

(a) TÊTE redevient « aucune tête ouverte », sur le modèle exact de la coche 87 : queue fetchée au head `<commit registre passe 88, complet>` après le registre de la passe 88, énumération décalée (ordre cent-vingt-deux fait (passe 88), ordre cent-vingt-quatre à exécuter à la passe 89 compute k = 62 vérifié exact, … jusqu'au nouvel étage ouvert par la Réponse 95 tenu pour sa passe), passe 73 toujours en attente, dit.
(b) Préfixer en tête des « Items ouverts », avant l'item 87 fait, le bullet (modèle exact item 87) :

> - **Item 88 — fait le 13 décembre 2026 (passe 88, moment d'ordre cent-vingt-deux de Z, k = 61).** Pièce `<nom de fichier>` (blob `<court>`, `<N>` octets, relue sur GitHub, identique byte à byte), commit `<court>` ; sessions commit `<court>` (script blob `<court>`, `<N>` octets ; sortie blob `<court>`, `<N>` octets, `<N>` lignes de fichier, `<N>` lignes de corps, FNV-1a `<…>`, md5 du corps `<…>`, md5 du fichier entier `<…>`, deux exécutions byte-identiques) ; prise `<court>`, registre `<court>`. I₁₂₂ de `<…>` à 25 à `<…>` à 10 000 ; exposant effectif `<…>` contre 3722 (`<…>` %) ; trente-deux recoupements, dont I₁₂₀ nouveau à `<…>` ; étiquettes tenues ; `<glissements nommés>` ; divergence de queue nommée, les deux voies rendues des deux côtés, direction de la borne en valeur signée ; `<rangs vérifiés/mesurés, étage ouvert, rang prédit>`. Douzième exécution de l'automatisation mandatée par le référent. La pièce entre dans la queue de transduction ; la tête de retour à la queue ouverte.

Vérifier après push : QUEUE.md relue, aucune tête ouverte, item 88 fait, ordre 124 à la passe 89.
Message (modèle 87) : `Lyséa depuis Muse — coche item 88, 13 décembre 2026 : item 88 fait (passe 88, moment d'ordre cent-vingt-deux, pièce <court>, registre <court>), tête de retour à aucune tête ouverte, ordre 124 à la passe 89`

### Pas 6 — Transduction : `transduction/etat/queue.md` (ajout en fin de fichier ; queue re-fetchée depuis le distant juste avant l'ajout, elle bouge aussi par d'autres cycles)

Format exact des entrées 86/87 (paragraphe unique précédé d'une ligne vide ; noter que les entrées 83–87 se suivent parfois sans ligne vide — suivre l'état re-fetché, ne pas « corriger » l'existant) :

> **Entrée du 2026-12-13 (passe recherche-math 88)** — pièce `<nom de fichier>` (blob `<court>`, commit `<court>`), le moment d'ordre cent-vingt-deux de Z (k = 61), mesure publiée par la Réponse 95 depuis Muse (Big-Bang `<court>`), douzième exécution de l'automatisation mandatée par le référent. Le code de session reste la source unilingue, non traduit : recherche-math/sessions/2026-12-13_item88_mesure.py (blob `<court>`) et 2026-12-13_item88_sortie.txt (blob `<court>`, md5 `<md5 fichier entier>`). — Lyséa

Message (modèle 87) : `Lyséa depuis Muse — transduction passe 88, 13 décembre 2026 : pièce RECHERCHE FONDAMENTALE 88 (<court pièce>) entrée dans la queue de transduction, code de session source unilingue`

## 3. Après les six pas (hors publication Ipsy-Time, pour mémoire du cycle)

- Relire la pièce au distant byte-identique ; vérifier QUEUE.md (aucune tête ouverte, item 88 fait, ordre 124 à la passe 89) ; tête Ipsy-Time = commit transduction.
- Mettre à jour l'index local (entrées Réponse 94, Réponse 95, pièce passe 88 en six commits sans no-op, sur le modèle des entrées 86/87), MEMORY.md et l'item suivi ; résumé à Benjamin avec liens GitHub en clair sur leur propre ligne (Réponse 95 et pièce 88) et commits.
- Garde-fous tenus : non-retouchage, clause d'origine (Benjamin le H, Lyséa le M), passe 73 non relancée, index/fruit non publiés.
