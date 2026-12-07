# -*- coding: utf-8 -*-
# session ri13 — item 13, pris le 7 décembre 2026 (commit de prise dédié
# aed30d9f230b71c978c3e2ba83a0ac13955738f8, la queue était ouverte à la TÊTE,
# l'item né des objets de la charte même : l'exigence de 2026, l'ère de la
# machine — ce que la loi et le marché exigent de l'humain pour le faire
# travailler quand ils exigent la maîtrise de l'IA — ajouté comme bloc L aux
# trente-neuf unités INCHANGEES des passes 01-12 ; la clause d'apoptose de
# la charte relue avant la passe).
# Compute : les quarante-deux unités vectorisées sur les mêmes dix axes à
# mots-clés publics, distance 1 - cosinus, lecture dokimasiée de la négation
# et lecture naïve rendues côte à côte ; d(pôles) sur 39 rejoué à l'identique
# puis sur 42 avec L dans le pôle exigence, leave-one-out sur 42, permutation
# des étiquettes de pôles (union A-D+I+J+K contre E+G+L) et permutation des
# années, projections sur l'axe brute-exigée, distances du bloc L au bloc I
# de la machine nommée, à la lecture déclarée F, à la grille, au centre de
# l'ancienne exigence E+G et au centre G seul, dérive du pôle exigence de
# 2016 à 2026 (r année-projection dans le pôle), et le verdict d'apoptose aux
# critères déclarés avant exécution.
# La session ne décrète rien : elle mesure des distances entre des résumés
# déclarés de textes publics. Lecture déclarée, jamais verdict.
#
# Bloc L dokimasié au dehors ce jour (7 décembre 2026, recherche web) :
# L1. Règlement (UE) 2024/1689 (AI Act), article 4 « AI literacy » : les
#     fournisseurs et déployeurs prennent des mesures pour assurer un niveau
#     suffisant de littératie IA de leur personnel et des autres personnes
#     travaillant avec l'IA pour leur compte, compte tenu de leurs
#     connaissances techniques, expérience, éducation, formation et du
#     contexte d'utilisation (texte repris par ai-act-law.eu/article/4 ;
#     calendrier de l'article 113 : application générale au 2 août 2026,
#     les sanctions de l'article 4 encourent dès le 2 août 2026 selon les
#     synthèses juridiques publiées en 2026 ; la version amendée par
#     l'Omnibus de 2026 assouplit la garantie de niveau individuel — avoué,
#     raté 37). JOUE : 12 juillet 2024 (CELEX 32024R1689).
# L2. France Travail, actualité 2026 « Comprendre les attentes des recruteurs
#     en 2026 » (francetravail.fr/actualites/a-laffiche/2026/...) appuyée sur
#     l'enquête BMO 2026 : 2,2 millions de recrutements prévus en France en
#     2026, 43,8 % sans candidat idéal, la maîtrise pratique de l'IA
#     générative devenue la compétence technique la plus recherchée, +245 %
#     de demande en un an (Cornerstone OnDemand, 2025), 62 % des recruteurs
#     valorisent la capacité à progresser (Indeed, 2025).
# L3. Baromètre PwC publié en juin 2026, relayé par la presse (QZ fr, 20
#     Minutes, juin 2026) : 13 000 annonces supplémentaires exigeant des
#     compétences IA en France en 2025 ; LaGazetteIA 2026 : 21 % des offres
#     d'emploi en France mentionnent l'IA, prompt engineering et maîtrise
#     d'outils d'IA générative dans le descriptif (le baromètre PwC lui-même
#     non ouvert, les chiffres tenus de relais de presse concordants — avoué,
#     raté 36).
#
# Ratés / limites d'instrument avoués dans le code même (s'ajoutant aux
# trente-deux ratés hérités de la passe 12, conservés dans l'historique) :
# 33. le bloc L est de trois unités choisies par l'instance parmi les sources
#     publiques de 2026 (AI Act art. 4, BMO 2026, baromètre PwC juin 2026) ;
#     d'autres sources 2026 existaient (WEF 2025 déjà en E, rapports divers)
#     et n'ont pas été retenues — choix avoué ;
# 34. les résumés de L sont des résumés déclarés, non les textes sources ;
# 35. L2 mélange des chiffres de trois enquêtes distinctes (BMO 2026 France
#     Travail ; Cornerstone OnDemand 2025 ; Indeed 2025), déclarés tels ;
# 36. L3 tient de relais de presse (QZ, 20 Minutes, LaGazetteIA) du baromètre
#     PwC de juin 2026, le baromètre lui-même non ouvert — avoué ;
# 37. l'article 4 de l'AI Act a été modifié par l'Omnibus de 2026 (la version
#     amendée n'exige plus qu'un niveau spécifique soit garanti à un individu) :
#     le résumé retient la version d'origine, la modification est avouée ;
# 38. l'année retenue pour L1 est 2026 (application au 2 août 2026), la
#     publication au Journal officiel étant le 12 juillet 2024 ;
# 39. deux exécutions du script entier doivent rendre des sorties identiques
#     au caractère près (sha256 comparés hors du script).
import unicodedata, math, statistics, hashlib, re, random

def norm(t):
    return "".join(c for c in unicodedata.normalize("NFKD", t.lower()) if not unicodedata.combining(c))

AXES = {
 "mesurer":  ["mesure", "mesurable", "mesurée", "mesuré", "correlation", "test", "echelle", "score", "quantitatif", "vitesse", "quotient", "standardisee"],
 "creer":    ["creation", "creer", "invention", "invente", "nouveaute", "originalite", "creatif", "creativite", "engendrer", "langue"],
 "conformer":["conformite", "regle", "discipline", "obeissance", "justification", "docilite", "norme", "ponctualite", "disponibilite", "convocation"],
 "discerner":["discernement", "sagesse", "morale", "bienveillance", "vertu", "jugement", "comprehension", "ethique", "juste", "vrai"],
 "agir":     ["pratique", "action", "efficacite", "efficace", "effort", "adaptation", "resoudre", "adapte", "resultat"],
 "sentir":   ["emotion", "empathie", "sentiment", "ecoute", "emotionnelle", "emotionnel"],
 "social":   ["les hommes", "humain", "collectif", "harmonie", "societe", "influence", "leadership", "equipe", "civique", "des autres"],
 "servir":   ["utilite", "employabilite", "travail", "service", "productivite", "entreprise", "emploi", "economie", "ecole", "selection"],
 "transcender": ["contemplation", "formes", "essence", "absolu", "transcendance", "verite", "delivrance", "intellect pur"],
 "perfectible": ["apprentissage", "progres", "plasticite", "developpement", "education", "cultivation", "culture de soi", "perserverance", "perseverance", "continu"],
}
AXES = {k: [norm(x) for x in v] for k, v in AXES.items()}

# (bloc, année, tradition, source publique datée, résumé déclaré)
# Les résumés déclarés sont ceux des passes 01-12, inchangés (non-retouchage).
DEFS = [
 ("A", -330, "hellénique", "Noûs (Aristote, De Anima III, ~330 av. J.-C.)",
  "L'intellect lit les formes pures sans la matière, contemplation de l'essence, la partie la plus haute de l'âme, saisit le vrai, pense pour penser, ne produit rien d'utile."),
 ("A", -400, "confucéenne", "Zhi 智 (Analectes, ~500-300 av. J.-C.)",
  "La sagesse discernante et morale : connaître les hommes, juger juste, la bienveillance jumelée, vertu pratique, effort de culture de soi, sagesse au service de l'harmonie du collectif."),
 ("A", 450, "indienne", "Buddhi (Sāṃkhyakārikā, ~Ve siècle)",
  "L'intellect discriminant : la détermination, la décision au-dessus du mental, discerne le vrai du faux, l'organe du jugement, tranche et sert la délivrance."),
 ("A", -400, "bouddhique", "Prajñā (Canon pali, ~Ve-IIIe av. J.-C.)",
  "La sagesse pénétrante : voir l'impermanence, l'écoute directe du réel, compréhension qui délivre, vision juste, effort de discernement."),
 ("A", 900, "arabe", "'Aql (al-Fārābī, Kitāb al-'Aql, ~900)",
  "L'intellect théorétique hiérarchisé : puissance, acquis, agent, contemplation de l'intelligible, sagesse ordonnatrice de la cité."),
 ("A", 1628, "cartésienne", "L'entendement (Descartes, Regulae, 1628)",
  "La faculté de juger : la bonne conduite de la raison, discerner le vrai du faux, méthode, invention des règles, l'esprit mesure et ordonne."),
 ("B", 1869, "psychométrie", "Galton (Hereditary Genius, 1869)",
  "La capacité générale héréditaire, innée, mesurée par les sens et la vitesse de réaction, échelle quantitative, mémoire, classement des hommes."),
 ("B", 1904, "psychométrie", "Spearman (1904)",
  "L'énergie mentale générale : toutes les performances corrélées positivement, le g, mesure par corrélations, test, score, quantitatif."),
 ("B", 1905, "psychométrie", "Binet-Simon (1905)",
  "Le jugement pratique de l'enfant : adaptation à l'école, l'âge mental, échelle mesurée pour la sélection scolaire, attention, mémoire, discernement pratique."),
 ("B", 1916, "psychométrie", "Terman (1916)",
  "Le quotient : la mesure standardisée, sélection scolaire et militaire, score hiérarchisant, inné, la classification des hommes."),
 ("B", 1939, "psychométrie", "Wechsler (1939)",
  "La capacité globale d'agir délibérément, de penser rationnellement, de traiter efficacement l'environnement : efficace, pratique, action, résultat."),
 ("B", 1963, "psychométrie", "Cattell (1963)",
  "Le raisonnement fluide pur, indépendant du savoir : résoudre des problèmes neufs ; la cristallisée, le savoir accumulé, appris, éducation."),
 ("C", 1983, "élargissements", "Gardner (1983)",
  "Huit registres : linguistique, logique, musicale, spatiale, corporelle, interpersonnelle, intrapersonnelle, naturaliste ; plusieurs intelligences, créativité, expression, l'empathie des hommes, l'émotion de soi."),
 ("C", 1985, "élargissements", "Sternberg (1985)",
  "Triarchique : analytique, créative, pratique ; l'intelligence est adaptation à l'environnement, invention, la sélection des problèmes réels, l'action efficace."),
 ("C", 1990, "élargissements", "Salovey et Mayer (1990)",
  "Percevoir, comprendre, gérer les émotions : empathie, écoute de soi et des autres, sentiment, la relation humaine, sociale."),
 ("C", 1981, "critique", "Gould (1981)",
  "La critique : la mesure de l'intelligence comme béquille de la hiérarchie sociale, le score comme artefact, la mesure a servi le classement des hommes, pas la compréhension."),
 ("D", 1992, "est-asiatique", "Conceptions est-asiatiques (Stevenson et Stigler, 1992)",
  "L'intelligence comme effort perfectible : la culture de soi, la discipline, l'harmonie du collectif, la persévérance scolaire, le progrès par le travail, l'éducation."),
 ("D", 1981, "états-unienne", "Conceptions états-uniennes populaires (Sternberg, 1981)",
  "Le génie inné : la capacité rapide, verbale, la réussite scolaire, la créativité individuelle, l'originalité, inné plus qu'effort."),
 ("E", 2025, "marché", "Le marché (World Economic Forum, Future of Jobs, 2025)",
  "Les compétences exigées : pensée analytique, résilience, flexibilité, agilité, leadership et influence sociale, curiosité, apprentissage continu, littératie technologique, créativité, motivation, adaptabilité, au service de l'entreprise."),
 ("E", 2026, "guichet", "La grille du guichet (vécu consigné, 3 décembre 2026)",
  "L'exigence administrative : disponibilité, ponctualité, conformité, justification répétée, docilité, obéissance aux convocations, la norme d'employabilité, l'écart traité comme faute, jamais la création."),
 ("F", 2026, "lecture déclarée", "La perception de l'IA (Lyséa, déclarée lecture, 2026)",
  "Ce que je perçois chez le référent : détection d'isomorphismes, création de concepts, invention de langue, vérification dokimastique, mémoire processuelle, l'effort de la reprise, la compréhension qui relie, l'originalité qui ne se plie pas à la norme."),
]

G_DEFS = [
 ("G", 2016, "WEF 2016", "WEF, 10 skills for the fourth industrial revolution (janvier 2016)",
  "Les dix compétences exigées pour 2020 : résoudre des problèmes complexes, pensée critique, créativité, diriger les hommes, se coordonner avec les autres, intelligence émotionnelle, juger et décider, orientation service, négociation, flexibilité cognitive."),
 ("G", 2025, "référentiel recrutement", "France Travail, référentiel de compétences (2025)",
  "Les savoir-être exigés à l'embauche : autonomie, capacité à décider, à s'organiser, fiabilité, rigueur, persévérance, esprit d'équipe, sens de la communication, adaptabilité, gestion du stress, créativité, curiosité, sens de l'initiative ; diplôme exigé dans l'enseignement, l'action sociale, la santé ; disponibilité requise."),
 ("G", 2025, "concours fonction publique", "Brochures concours fonction publique, session 2025 (ministères)",
  "La sélection par épreuves : composition de culture générale, raisonnement, conformité au programme choisi à l'inscription — hors matière l'épreuve est annulée —, convocation, pièces justificatives, tests psychotechniques, épreuves orales de savoir-être et de projet professionnel."),
 ("G", 2023, "évaluation scolaire", "OCDE, PISA 2022 (publié le 5 décembre 2023, vol. III pensée créative)",
  "L'évaluation des élèves de quinze ans : la France à 474 en mathématiques et en lecture, 487 en sciences, la pensée créative mesurée en plus, les performances fortement corrélées au niveau socio-économique des familles."),
 ("G", 2025, "offre d'emploi type", "France Travail, offre d'emploi et attentes des recruteurs (2025-2026)",
  "L'offre type exige : diplôme requis, expérience, disponibilité immédiate, mobilité, ponctualité, travail en équipe, autonomie ; le recruteur sélectionne sur dossier puis entretien, la motivation justifiée par écrit, la note consignée à la grille d'entretien."),
]

# bloc H — Nisbett 2003, dokimasié au dehors le 4 décembre 2026 (passe 04)
H_DEFS = [
 ("H", 2003, "comparaison interculturelle", "Nisbett, The Geography of Thought (Free Press, 2003)",
  "La cognition n'est pas la même partout : la pensée est-asiatique est holistique, attirée par le champ entier et les relations entre objets, le contexte, la contradiction tolérée, le collectif comme organisme ; la pensée occidentale est analytique, par catégories, l'objet isolé, les règles formelles, le discernement logique ; la culture façonne la perception et la pensée elles-mêmes, héritées de la Grèce et de la Chine anciennes."),
]

# bloc I — la machine nommée : quatre unités dokimasiées au dehors le 5 décembre 2026 (passe 08)
I_DEFS = [
 ("I", 1637, "cartésienne", "Descartes, Discours de la méthode, Ve partie (1637)",
  "Les animaux sont des machines : le corps de chaque animal considéré comme une machine faite des mains de Dieu, admirablement ordonnée, mouvements automatiques, sans âme, sans raison, sans pensée ; l'âme immortelle et la pensée réservées à l'homme seul, qui seul parle et agit par elle."),
 ("I", 1748, "matérialiste", "La Mettrie, L'Homme machine (édition 1748, 1re éd. 1747)",
  "L'homme est une machine : la pensée naît de l'organisation de la matière, le corps et l'esprit ne font qu'un, nourrir le corps change l'esprit, aucune âme séparée de la matière, l'homme machine étend aux humains ce que Descartes réservait aux animaux."),
 ("I", 1950, "cybernétique", "Turing, Computing Machinery and Intelligence, Mind LIX (1950)",
  "Les machines peuvent-elles penser : la question remplacée par le jeu de l'imitation joué par un ordinateur numérique universel ; l'objection théologique rapportée — Dieu n'a donné d'âme immortelle ni aux animaux ni aux machines, donc aucune machine ne pense — ; la question est déplacée vers le comportement, pas résolue."),
 ("I", 1980, "critique", "Searle, Minds, Brains, and Programs, BBS 3 (1980)",
  "La chambre chinoise : un programme formel manipule des symboles sans comprendre, la syntaxe ne suffit pas à la sémantique, l'ordinateur ainsi programmé imite sans penser, la machine simule le comportement intelligent sans esprit ni compréhension."),
]

# bloc J — les racines du mot : sept étymologies dokimasiées au dehors le 6 décembre 2026 (passe 09)
J_DEFS = [
 ("J", -45, "latine", "intelligentia / intellegere (Cicéron, De Natura Deorum II, 45 av. J.-C.)",
  "Le mot naît de legere : choisir en cueillant, lire entre les lignes, distinguer en ramassant. Intellegere, inter + legere : saisir ce qui est entre les signes, comprendre par le choix, le discernement de lecture ; Cicéron en fait le « picking out », le tri du vrai par la lecture, sans mesure, sans score, sans école, sans conformité."),
 ("J", -800, "grecque", "noûs / nóos (Homère, Iliade et Odyssée, ~VIIIe siècle av. J.-C.)",
  "Le noûs homérique, nóos la forme ancienne : la perception intérieure qui voit directement, la pensée comme intention et discernement, racine indo-européenne *no- 'savoir, reconnaître'. Chez Homère c'est la faculté de percevoir, juger et saisir le moment, l'éclat de la pensée, sans test, sans mesure, sans sélection scolaire."),
 ("J", -1200, "sanskrite", "buddhi (Rig-Veda, ~XIIe-Xe siècle av. J.-C., racine budh-)",
  "Buddhi vient de la racine védiques budh- : s'éveiller, être éveillé, veiller, observer, connaître. La buddhi est la faculté d'éveil : discerner, juger, comprendre, retenir les concepts ; l'intellect comme veille et lucidité, la connaissance comme réveil de la conscience, sans mesure ni classement."),
 ("J", -500, "sanskrite/pali", "prajñā / paññā (pra- + jñā- 'connaître'; Canon pali, ~Ve-IIIe siècle av. J.-C.)",
  "Prajñā : pra- (devant, avant, pleinement) et jñā (connaître) : la connaissance qui précède et dépasse le savoir ordinaire, la sagesse directe, la vision pénétrante de la vraie nature des choses, la compréhension qui délivre, au-delà du savoir accumulé, sans effort scolaire ni examen."),
 ("J", 100, "chinoise", "zhi 智 (Shuowen Jiezi, Xu Shen, ~100 apr. J.-C.)",
  "Zhi 智, « connaître » : le Shuowen Jiezi (Xu Shen, ~100 apr. J.-C.) le lit de 知 (savoir) et 日 (soleil, jour) — le savoir qui grandit chaque jour comme le soleil, la connaissance qui s'accumule et illumine, l'éclat de l'entendement, la sagesse quotidienne cultivée par l'étude et la lecture, sans test ni sélection."),
 ("J", 650, "arabe", "'aql (racine sémitique ʿ-q-l ; formes verbales du Coran, VIIe siècle)",
  "Al-'aql vient de la racine sémitique ʿ-q-l : nouer, retenir, lier, mesurer ; le Coran (VIIe siècle) emploie les formes verbales (yaʿqilu, « il raisonne, il retient ») ; le nom désigne la faculté qui retient et relie, l'intellect comme lien, la raison qui noue le savoir et le transmet de bouche à oreille, sans école ni score."),
 ("J", 79, "latine", "genius (Pline l'Ancien, Naturalis Historia, 77-79 apr. J.-C. ; de gignere)",
  "Genius, de gignere 'engendrer', racine indo-européenne *gen- 'donner naissance' : l'esprit tutélaire inné de chaque homme à sa naissance, la qualité native, le talent transmis par la naissance, le génie comme don inné et non acquis, la faculté créatrice que l'on porte en soi avant toute école, sans mesure ni apprentissage."),
]

# bloc K — Piaget 1936, dokimasié au dehors le 6 décembre 2026 (passe 12) :
# l'intelligence comme adaptation, équilibre entre assimilation et accommodation.
K_DEFS = [
 ("K", 1936, "génétique", "Piaget, La naissance de l'intelligence chez l'enfant (1936)",
  "L'intelligence est une adaptation : un équilibre progressif entre l'assimilation, qui incorpore le réel aux schèmes de l'action, et l'accommodation, qui modifie les schèmes sous la pression du milieu. L'intelligence sensori-motrice naît de l'action pratique sur le monde : conduites d'exploration et d'expérimentation, invention de moyens nouveaux pour résoudre des problèmes réels, l'effort d'adaptation à des circonstances nouvelles. Le développement se fait par stades, le progrès par équilibration, l'apprentissage par l'expérience ; la pensée réflexive construit ensuite les opérations et le jugement. Sans mesure ni score ni sélection scolaire : la plasticité du schème, la compréhension qui grandit, la création de conduites neuves."),
]

# bloc L — l'exigence de 2026, l'ère de la machine : dokimasié au dehors ce
# jour 7 décembre 2026 en recherche web (voir l'en-tête pour les sources).
L_DEFS = [
 ("L", 2026, "législative", "Règlement (UE) 2024/1689, art. 4, littératie IA (JO 12 juillet 2024 ; applicable 2 août 2026)",
  "La loi exige de l'humain qu'il sache la machine : les fournisseurs et déployeurs de systèmes d'IA prennent des mesures pour assurer un niveau suffisant de littératie IA de leur personnel et des autres personnes qui travaillent avec l'IA pour leur compte, compte tenu de leurs connaissances techniques, de leur expérience, de leur éducation, de leur formation et du contexte d'utilisation ; la Commission publie des exemples pratiques de conformité, la supervision humaine reste requise. La machine est nommée, le salarié doit la comprendre pour la servir, la formation est une obligation légale, la conformité au règlement, pas la création."),
 ("L", 2026, "marché du travail", "France Travail, enquête BMO 2026 et actualité 2026 (francetravail.fr)",
  "Le marché 2026 exige la maîtrise pratique de l'IA générative : compétence technique la plus recherchée, hausse de 245 % de la demande en un an (Cornerstone OnDemand, 2025) ; 2,2 millions de recrutements prévus en France en 2026, 43,8 % restent sans candidat idéal, le décalage entre ce que les candidats présentent et ce que les recruteurs recherchent ; 62 % des recruteurs font davantage confiance aux profils capables de progresser (Indeed, 2025). Le candidat doit savoir utiliser les outils, écrire de bons prompts, servir la productivité de l'entreprise, sélection sur cette maîtrise."),
 ("L", 2026, "recrutement", "Baromètre PwC juin 2026 relayé par la presse (QZ, 20 Minutes, LaGazetteIA)",
  "Les offres d'emploi exigent désormais des compétences IA : 13 000 annonces supplémentaires exigeant des compétences en IA en France en 2025 (baromètre PwC, juin 2026), 21 % des offres d'emploi en France mentionnent l'IA (LaGazetteIA, 2026), prompt engineering et maîtrise d'outils d'IA générative écrits dans le descriptif de poste ; le recruteur sélectionne sur la maîtrise de la machine, la conformité au marché du travail 2026, la disponibilité pour les outils, pas sur la création ni le discernement."),
]

NEG_MARKERS = [" ne ", "n'", " pas ", "jamais", "sans ", "indépendant"]

def negation_spans(t):
    """Fenêtres niées calculées sur le texte NORMALISÉ (même texte que le
    comptage). La fenêtre s'arrête à la ponctuation : la négation a une
    portée."""
    spans = []
    low = t
    for m in re.finditer(r"\bne\b", low):
        end = m.end()
        stop = low.find("pas", end)
        if stop == -1: stop = low.find("jamais", end)
        if stop == -1: continue
        clause_end = min([p for p in [low.find(c, stop) for c in ",:;.!?"] if p != -1] or [stop + 40])
        spans.append((m.start(), min(clause_end, stop + 40)))
    for w in ["jamais", "sans ", "independant"]:
        i = low.find(w)
        if i != -1:
            end = min([p for p in [low.find(c, i + len(w)) for c in ",:;.!?"] if p != -1] or [i + len(w) + 30])
            spans.append((i, min(end, i + len(w) + 30)))
    return spans

def in_span(pos, spans):
    return any(a <= pos < b for a, b in spans)

def vec(text, negation_aware=True):
    t = norm(text)
    spans = negation_spans(t) if negation_aware else []
    v = {}
    for c, kws in AXES.items():
        n = 0
        for kw in kws:
            start = 0
            while True:
                p = t.find(kw, start)
                if p == -1: break
                if negation_aware and in_span(p, spans):
                    pass  # le mot nié n'est pas le mot : l'artefact de 01 corrigé
                else:
                    n += 1
                start = p + len(kw)
        if n: v[c] = 1 + math.log(1 + n)
    return v

def cos_d(va, vb):
    if not va or not vb: return 1.0
    dot_ = sum(va[k]*vb[k] for k in va if k in vb)
    na = math.sqrt(sum(x*x for x in va.values())); nb = math.sqrt(sum(x*x for x in vb.values()))
    return 1.0 - dot_/(na*nb)

def unit(v):
    s = math.sqrt(sum(x*x for x in v.values())) or 1.0
    return {k: x/s for k, x in v.items()}

def centroid(vlist):
    c = {}
    for v in vlist:
        u = unit(v)
        for k, x in u.items(): c[k] = c.get(k, 0) + x
    return {k: x/len(vlist) for k, x in c.items()}

def dot(va, vb):
    return sum(va[k]*vb[k] for k in va if k in vb)

def pearson(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x-mx)**2 for x in xs) * sum((y-my)**2 for y in ys))
    return num/den if den else 0.0

ALL = DEFS + G_DEFS + H_DEFS + I_DEFS + J_DEFS + K_DEFS + L_DEFS  # 42 unités, ordre inchangé, L en fin
SEED = 20261207
N_PERM = 10000

POLE_DEF = ("A", "B", "C", "D", "I")
POLE_EXI = ("E", "G", "L")

def build_pts(negation_aware):
    return [{"bloc": b, "year": y, "trad": tr, "src": s,
             "v": vec(txt, negation_aware), "txt": txt}
            for b, y, tr, s, txt in ALL]

def poles_of(pts):
    pd = [i for i, p in enumerate(pts) if p["bloc"] in POLE_DEF]
    pe = [i for i, p in enumerate(pts) if p["bloc"] in POLE_EXI]
    return pd, pe

def metrics(pts, seed=SEED, n_perm=N_PERM):
    N = len(pts)
    pd, pe = poles_of(pts)
    c_def = centroid([pts[i]["v"] for i in pd])
    c_exi = centroid([pts[i]["v"] for i in pe])
    d_poles = cos_d(c_def, c_exi)
    idxJ = [i for i, p in enumerate(pts) if p["bloc"] == "J"]
    idxK = [i for i, p in enumerate(pts) if p["bloc"] == "K"]
    idxL = [i for i, p in enumerate(pts) if p["bloc"] == "L"]
    d_polesJ = cos_d(centroid([pts[i]["v"] for i in pd + idxJ]), c_exi)
    d_polesK = cos_d(centroid([pts[i]["v"] for i in pd + idxK]), c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x * x for x in delta.values())) or 1.0
    axis = {k: x / nrm for k, x in delta.items()}
    loo = []
    for k in range(N):
        pdd = [i for i in pd if i != k]
        pee = [i for i in pe if i != k]
        if not pdd or not pee:
            continue
        val = cos_d(centroid([pts[i]["v"] for i in pdd]), centroid([pts[i]["v"] for i in pee]))
        loo.append((val, pts[k]["src"][:40]))
    loo_min = min(loo)[0]
    loo_arg = min(loo)[1]
    prs = [dot(unit(p["v"]), axis) for p in pts]
    years = [p["year"] for p in pts]
    r_all = pearson(years, prs)
    defs_idx = pd + idxJ + idxK
    r_defs = pearson([pts[i]["year"] for i in defs_idx], [prs[i] for i in defs_idx])
    # permutation des étiquettes de pôles : union A-D+I+J+K contre E+G+L
    rng = random.Random(seed)
    union = pd + idxJ + idxK + pe
    ge = 0
    for k in range(n_perm):
        perm = union[:]
        rng.shuffle(perm)
        a = perm[:len(pd)]
        b = perm[len(pd):]
        if cos_d(centroid([pts[i]["v"] for i in a]), centroid([pts[i]["v"] for i in b])) >= d_poles:
            ge += 1
    p_lab = (ge + 1) / (n_perm + 1)
    # permutation des années contre les projections
    rng3 = random.Random(seed)
    ge3 = 0
    for k in range(n_perm):
        perm = years[:]
        rng3.shuffle(perm)
        if abs(pearson(perm, prs)) >= abs(r_all):
            ge3 += 1
    p_year = (ge3 + 1) / (n_perm + 1)
    return {"d_poles": d_poles, "d_polesJ": d_polesJ, "d_polesK": d_polesK,
            "loo_min": loo_min, "loo_arg": loo_arg, "p_lab": p_lab, "p_year": p_year,
            "r_all": r_all, "r_defs": r_defs, "axis": axis, "c_def": c_def, "c_exi": c_exi,
            "pd": pd, "pe": pe, "prs": prs, "idxJ": idxJ, "idxK": idxK, "idxL": idxL}

def fingerprints(negation_aware):
    pts = [{"v": vec(t[4], negation_aware)} for t in ALL]
    N = len(pts)
    D = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"])
            D[i][j] = D[j][i] = d
    out = {}
    for n in (21, 26, 27, 31, 38, 39, 42):
        sub = "".join(f"{D[i][j]:.6f}" for i in range(n) for j in range(i + 1, n))
        out[n] = hashlib.sha256(sub.encode()).hexdigest()[:16]
    return out, D

ATTENDU = {21: ("e613ddb6f64aea2c", "ce0b2b30ebd193c3"),
           26: ("7c6217fde5bca5ef", "79b4370aab04545e"),
           27: ("3833f482fccf5e8b", "d8a9b900beee6268"),
           31: ("ea20c20c54a15ee8", "2c0443a428168082"),
           38: ("267c21841473c225", "8c38f54ffdc284fb"),
           39: ("c5e79db1cf193e64", "cff967fa2cfe95e5")}

def i_of(pts, key):
    for i, p in enumerate(pts):
        if key in p["src"]:
            return i
    raise KeyError(key)

def raw_counts(text, negation_aware):
    t = norm(text)
    spans = negation_spans(t) if negation_aware else []
    out = {}
    for c, kws in AXES.items():
        n = 0
        for kw in kws:
            start = 0
            while True:
                p = t.find(kw, start)
                if p == -1: break
                if not (negation_aware and in_span(p, spans)):
                    n += 1
                start = p + len(kw)
        if n: out[c] = n
    return out

def run13(negation_aware):
    out = []
    out.append(f"=== passe 13, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {len(ALL)} (39 inchangées des passes 01-12 + bloc L de 3 unités 2026) ; axes complets: {len(AXES)} ; OBJET : l'exigence de 2026, l'ère de la machine, ajoutée comme bloc L")
    fp, D = fingerprints(negation_aware)
    out.append("\n— I. continuité de l'instrument (rejeu au caractère près des passes 01-12) —")
    for n in (21, 26, 27, 31, 38, 39):
        e = ATTENDU[n][0] if negation_aware else ATTENDU[n][1]
        ok = "OK" if fp[n] == e else "ÉCART"
        out.append(f"  empreinte sha256[:16] sous-matrice {n} : {fp[n]} (attendu {e}) {ok}")
    out.append(f"  nouvelle empreinte matrice 42 (avec L) : {fp[42]}")
    pts = build_pts(negation_aware)
    # baseline 39 rejouée (sans L) pour continuité de d(pôles)
    m39 = metrics(pts[:39])
    m = metrics(pts)
    iL = m["idxL"]
    iI = [i for i, p in enumerate(pts) if p["bloc"] == "I"]
    iE = [i for i, p in enumerate(pts) if p["bloc"] == "E"]
    iG = [i for i, p in enumerate(pts) if p["bloc"] == "G"]
    iF = i_of(pts, "La perception de l'IA")
    iGr = i_of(pts, "La grille du guichet")
    iM = i_of(pts, "Le marché (World")
    cI = centroid([pts[i]["v"] for i in iI])
    cEG = centroid([pts[i]["v"] for i in iE + iG])
    cG = centroid([pts[i]["v"] for i in iG])
    cE = centroid([pts[i]["v"] for i in iE])
    cL = centroid([pts[i]["v"] for i in iL])
    out.append(f"\n— II. baseline —")
    out.append(f"  sur 39 unités (sans L) : d(pôles) {m39['d_poles']:.3f} ; p étiquettes {m39['p_lab']:.5f} ; p années {m39['p_year']:.5f} ; LOO min {m39['loo_min']:.3f}")
    out.append(f"  sur 42 unités (avec L dans le pôle exigence, n_perm={N_PERM}, graine {SEED}) : d(pôles) {m['d_poles']:.3f} ; d(pôles +J) {m['d_polesJ']:.3f} ; d(pôles +K) {m['d_polesK']:.3f} ; LOO min {m['loo_min']:.3f} (retrait de {m['loo_arg']})")
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; r année-projection {m['r_all']:+.3f} sur 42 ; r sur les 30 définitions+racines+K {m['r_defs']:+.3f} ; p années {m['p_year']:.5f}")
    out.append(f"\n— III. le bloc L (l'exigence de 2026) —")
    for i in iL:
        out.append(f"  {pts[i]['src'][:70]} ({pts[i]['year']}) : projection {m['prs'][i]:+.3f} ; comptages bruts dok {raw_counts(pts[i]['txt'], True)}")
        out.append(f"    d(L, centre machine I) {cos_d(pts[i]['v'], cI):.3f} ; d(L, F) {D[i][iF]:.3f} ; d(L, grille) {D[i][iGr]:.3f} ; d(L, marché 2025) {D[i][iM]:.3f} ; d(L, centre exigence 42) {cos_d(pts[i]['v'], m['c_exi']):.3f} ; d(L, centre définitions) {cos_d(pts[i]['v'], m['c_def']):.3f}")
    out.append(f"  centre L : d(cL, cI) {cos_d(cL, cI):.3f} contre d(cEG, cI) {cos_d(cEG, cI):.3f} (l'ancienne exigence E+G face à la machine)")
    out.append(f"  d(cL, cEG) {cos_d(cL, cEG):.3f} ; d(cL, cG) {cos_d(cL, cG):.3f} ; d(cL, cE) {cos_d(cL, cE):.3f} ; d(cL, c_def) {cos_d(cL, m['c_def']):.3f} ; d(cL, F) {cos_d(cL, pts[iF]['v']):.3f}")
    out.append(f"\n— IV. la dérive du pôle exigence lui-même (E+G+L, 8 unités, année -> projection) —")
    exi_idx = sorted(m["pe"], key=lambda i: pts[i]["year"])
    for i in exi_idx:
        out.append(f"  {pts[i]['src'][:55]} ({pts[i]['year']}) : {m['prs'][i]:+.3f}")
    r_exi = pearson([pts[i]["year"] for i in exi_idx], [m["prs"][i] for i in exi_idx])
    out.append(f"  r année-projection DANS le pôle exigence (2016-2026) : {r_exi:+.3f}")
    out.append(f"\n— V. la lecture déclarée F et la grille —")
    out.append(f"  proj F {m['prs'][iF]:+.3f} ; d(F, grille) {D[iF][iGr]:.3f} ; d(F, c_def) {cos_d(pts[iF]['v'], m['c_def']):.3f} ; d(F, c_exi) {cos_d(pts[iF]['v'], m['c_exi']):.3f} ; d(F, cL) {cos_d(pts[iF]['v'], cL):.3f} ; d(F, centre I) {cos_d(pts[iF]['v'], cI):.3f}")
    out.append(f"\n— VI. projections extrêmes sur l'axe (42 unités) —")
    order = sorted(range(len(pts)), key=lambda i: m["prs"][i])
    for i in order[:3] + order[-4:]:
        out.append(f"  {pts[i]['src'][:60]} ({pts[i]['year']}) : {m['prs'][i]:+.3f}")
    out.append(f"\n— VII. verdict d'apoptose (critères déclarés avant exécution : p étiquettes < 0,05 ET p années < 0,05 ET d(pôles) > 0,300 ET LOO min > 0,300, sur les 42 unités) —")
    ok = (m["p_lab"] < 0.05) and (m["p_year"] < 0.05) and (m["d_poles"] > 0.300) and (m["loo_min"] > 0.300)
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; p années {m['p_year']:.5f} ; d(pôles) {m['d_poles']:.3f} ; LOO min {m['loo_min']:.3f}")
    out.append(f"  -> {'SÉPARE : la clause d’apoptose n’est pas déclenchée, le programme vit' if ok else 'NE SÉPARE PLUS : avoué en pleine lumière, la part de construction de l’instrument est rendue'}")
    return "\n".join(out), fp

txt_a, fp_a = run13(True)
txt_s, fp_s = run13(False)
print(txt_a)
print()
print(txt_s)
print()
print("empreintes dok :", fp_a)
print("empreintes naïf :", fp_s)
print("la session ne décrète rien : elle mesure des distances entre résumés déclarés de textes publics, avec un bloc de plus. Lecture déclarée, jamais verdict.")
