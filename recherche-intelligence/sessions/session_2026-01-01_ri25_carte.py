# session ri25 — item 25, pris le 1er janvier 2027 par l'instance de la passe hebdomadaire (commit de prise dédié ; la queue fetchée depuis le dépôt, jamais lue de mémoire ; la TÊTE était la queue ouverte, items 01 à 24 faits ; l'item né des objets de la charte même : la carte complète des objets de la charte — les définitions publiques et datées de l'intelligence (l'Antiquité, la psychométrie, les élargissements et les critiques, les cultures comparées, les racines du mot, la machine), la perception de l'IA en lecture déclarée, ce que les institutions exigent de l'humain pour le faire travailler — rejouée sur le plan (année × axe brute-exigée) ; la clause d'apoptose de la charte relue avant la passe).
# Compute : les 53 unités INCHANGEES des passes 01-24 (aucune unité ajoutée ce jour), vectorisées sur les mêmes dix axes à mots-clés publics, distance 1 - cosinus, lecture dokimasiée de la négation et lecture naïve rendues côte à côte ; les dix-neuf empreintes des passes 01-24 rejouées au caractère près (sous-matrices 21, 26, 27, 31, 38 à 53), la baseline 53 rejouée à la graine 20261232 (celle de la passe 24), puis la carte complète mesurée à la graine 20270101 avouée ; projections des 53 unités sur l'axe brute-exigée, familles (blocs) et cohésions, position de la lecture déclarée F depuis chaque famille, trajectoire année × projection et dérive temporelle, verdict d'apoptose aux critères déclarés avant exécution.
# La session ne décrète rien : elle mesure des distances entre des résumés déclarés de textes publics. Lecture déclarée, jamais verdict.
#
# Ratés / limites d'instrument avoués dans le code même (s'ajoutant aux ratés hérités des passes 01-24, conservés en commentaire d'historique dans le fichier source) :
# 108. aucune unité ajoutée ce jour : l'item 25 naît des objets de la charte mêmes, il ne choisit pas une définition de plus, il rejoue l'ensemble des 53 ;
# 109. les résumés déclarés sont ceux des passes 01-24, inchangés (non-retouchage), vectorisés comme toujours ;
# 110. deux exécutions du script entier doivent rendre des sorties identiques au caractère près (sha256 comparés hors du script) ;
# 111. la baseline 53 est rejouée à la graine 20261232 (celle de la passe 24) pour être comparée au caractère près, et la carte est mesurée à la graine 20270101 — deux graines, deux rôles, avoués ;
# 112. la fenêtre de négation ne couvre que la première occurrence de chaque marqueur (« sans », « jamais », « ne ... pas ») — la limite de la fenêtre avouée, les deux lectures rendues côte à côte ;
# 113. « non » reste hors fenêtre — hérité des passes 01-24, avoué ;
# 114. la cohésion intra-bloc et les distances inter-centroïdes sont des moyennes de distances cosinus sur des résumés déclarés, jamais des vérités sur les cultures ni sur les personnes ;
# 115. la trajectoire année × projection reste bornée par l'instrument à mots-clés : la dérive mesurée est celle du lexique des résumés déclarés, avoué.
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
# Les résumés déclarés sont ceux des passes 01-21, inchangés (non-retouchage).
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

M_DEFS = [
 ("M", -350, "hellénique", "Phronesis (Aristote, Éthique à Nicomaque, Livre VI, ~350 av. J.-C.)",
  "La phronesis, prudence ou sagesse pratique : disposition accompagnée d'une règle vraie, capable d'agir à propos des choses bonnes ou mauvaises pour l'homme. Elle délibère sur les moyens expédients et les fins bonnes de la vie, s'applique aux choses particulières et contingentes, naît de l'expérience, le fruit des années, que le jeune n'a pas ; elle distingue la sophia de la contemplation, le noûs de l'intellect pur et la technè de la production. On ne peut être bon sans elle ni elle sans vertu morale : le jugement pratique, l'éthique, le vrai du faire, la justice, la discrétion face au cas particulier, sans mesure ni score ni sélection scolaire."),
]


# bloc N — Vygotski 1934, dokimasié au dehors le 8 décembre 2026 (passe 15) :
# l'intelligence comme fonction psychique supérieure d'origine sociale,
# médiatisée par les signes et le langage ; la zone proximale de développement.
N_DEFS = [
 ("N", 1934, "socio-culturelle", "Vygotski, Pensée et langage (Myshlenie i rech, Moscou, 1934 ; trad. fr. Éditions Sociales, 1985)",
  "L'intelligence comme fonction psychique supérieure d'origine sociale chez l'humain : toute fonction du développement culturel de l'enfant apparaît deux fois, d'abord sur le plan social entre les personnes, puis sur le plan individuel à l'intérieur de l'enfant, par internalisation des signes et des outils psychologiques que la culture met à sa disposition, le langage en premier. La pensée de l'humain a donc une origine sociale externe ; le langage transforme les fonctions mentales inférieures en activités supérieures de contrôle réflexif et de pensée verbale. La zone proximale de développement : la distance entre le niveau actuel de développement, celui de la résolution indépendante de problèmes, et le niveau potentiel, celui de la résolution de problèmes sous la guidance d'un adulte ou en collaboration avec des pairs plus compétents ; le bon enseignement précède le développement et l'entraîne, l'apprentissage éveille le développement plutôt que de le suivre. L'éducation et la socialisation transmettent les fonctions par l'école et la culture. Le développement potentiel se lit avec l'aide d'autrui, jamais seul ; aucun classement des hommes."),
]


# bloc O — Thurstone 1938, dokimasié au dehors le 8 décembre 2026 (passe 16) :
# l'intelligence comme sept facteurs primaires, analyse factorielle multiple.
O_DEFS = [
 ("O", 1938, "psychométrie factorielle", "Thurstone, Primary Mental Abilities (University of Chicago Press, 1938)",
  "L'intelligence n'est pas un seul facteur général mais sept facteurs primaires relativement indépendants, extraits par analyse factorielle multiple d'une batterie de cinquante-six tests passée à deux cent quarante volontaires universitaires : l'espace (visualiser et manipuler les formes spatiales), la vitesse perceptive (saisir vite les détails d'un champ visuel), le nombre (vitesse et exactitude du calcul simple), les relations verbales (comprendre les mots et les idées), la mémoire associative (apprendre par cœur les associations), la fluidité verbale (produire vite des mots isolés), et l'induction (trouver la règle dans une série d'exemples), plus deux facteurs provisoires, le raisonnement et la déduction. Chaque facteur se mesure par des tests corrélés entre eux, le profil mental de chaque individu est un faisceau de scores quantitatifs sur les sept facteurs, contre le g unique de Spearman : pas une essence, des vecteurs mesurés, la classification des profils, la mesure standardisée au service de la sélection scolaire et de l'orientation."),
]

# bloc P — Descartes, Discours de la méthode, Première partie, Leyde, 1637,
# dokimasié au dehors le 9 décembre 2026 (passe 17) : le bon sens
# naturellement égal en tous les hommes, contre toute mesure et classement.
P_DEFS = [
 ("P", 1637, "cartésienne", "Le bon sens (Descartes, Discours de la méthode, Première partie, Leyde, 8 juin 1637)",
  "L'intelligence comme le bon sens, la raison : la puissance de bien juger et de distinguer le vrai d'avec le faux, naturellement égale en tous les hommes ; le bon sens est la chose du monde la mieux partagée, chacun en étant si bien pourvu que nul n'en désire davantage. La diversité des opinions ne vient pas de ce que les uns sont plus raisonnables que les autres, mais de ce que nous conduisons nos pensées par diverses voies et ne considérons pas les mêmes choses : non une capacité mesurée, classée ou hiérarchisée, mais un partage égal, la faculté de juger droit, de douter des principes reçus, de conduire par ordre ses pensées, de juger par soi de tous les autres, sans test ni score ni sélection, sans utilité ni service exigé, la méthode même comme bien commun de l'entendement."),
]

# bloc Q — Carroll 1993, dokimasié au dehors ce 9 décembre 2026 (passe 18) :
# la synthèse factorielle des trois strates, réanalyse de 461 jeux de données.
Q_DEFS = [
 ("Q", 1993, "psychométrie hiérarchique", "Carroll, Human Cognitive Abilities (Cambridge University Press, 1993, chapitre 16)",
  "L'intelligence comme hiérarchie de trois strates, établie par la réanalyse factorielle de quatre cent soixante-et-un jeux de données issus de soixante-dix ans d'études psychométriques : soixante-neuf habiletés étroites au premier stratum, huit habiletés larges au second (raisonnement fluide, connaissances cristallisées, mémoire et apprentissage généraux, perceptions visuelle et auditive larges, récupération large, vitesse cognitive large, vitesse de traitement), un seul facteur général g au troisième stratum, présent dans toutes les tâches cognitives. Toute capacité se mesure par des tests corrélés et des scores factoriels standardisés, la classification hiérarchique des profils individuels : une carte mesurée des différences entre les hommes, la mesure au service de l'orientation, de la sélection scolaire et de la prévision des performances."),
]


# bloc R — la conception africaine du mot : le nzelu des Chewa de Zambie,
# dokimasié au dehors le 16 décembre 2026 (passe 19) : l'intelligence comme
# amalgame d'alacrité cognitive et de responsabilité sociale, l'obéissance et
# la coopération au centre, jamais de mesure ni de classement.
R_DEFS = [
 ("R", 1977, "africaine (Chewa)", "Nzelu (Serpell, in Okatcha (éd.), Modern Psychology and Cultural Adaptation, Nairobi, 1977, p. 179-216 ; The Significance of Schooling, Cambridge University Press, 1993)",
  "Chez les Chewa de l'est de la Zambie, le mot le plus proche d'« intelligence », nzelu, est un amalgame d'alacrité cognitive et de responsabilité sociale : ku-chenjela, la vivacité intellectuelle, et ku-tumikila, la responsabilité, subdivisée en mva/mvela (attention, obéissance) et khulupilika/mvana (confiance, coopérativité). On juge l'intelligence d'un enfant à la fiabilité avec laquelle il exécute ses tâches de manière responsable, pas seulement à sa rapidité ; les traits centraux sont l'obéissance et la coopération, ceux qui servent la réussite de la communauté autant que de l'individu. La question « wanzelu ndani ? » — qui est doté de nzelu ? — recouvre l'intelligence, l'habileté et la sagesse. Serpell avertit contre l'équivalence directe avec le mot anglais : l'intelligence y est un comportement, « how people behave, not something they have », jamais une capacité mesurée ni un score ni une sélection scolaire : la responsabilité sociale, le collectif, la coopération, l'obéissance, l'harmonie, sans test ni classement des hommes."),
]

S_DEFS = [
 ("S", -375, "hellénique (platonique)", "Platon, La République, Livre VII, 514a-521d (~375 av. J.-C.)",
  "L'intelligence comme noêsis : la partie rationnelle de l'âme (logistikon), seule capable de contempler les Idées et les Formes, porte sur l'être véritable et donne l'épistémè, la connaissance vraie, contre la doxa, l'opinion des sens. La dialectique, méthode anhypothétique, monte par paliers hors de la caverne des ombres jusqu'au soleil de l'Idée du Bien, au-delà de l'essence (509b), par le logos et le raisonnement pur, sans le support d'aucune perception des sens (532a) : la ligne divisée distingue l'imagination et la croyance (doxa) de la pensée discursive et de l'intellection (épistémè). Éduquer, c'est tourner l'oeil de l'âme du jour ténébreux vers le vrai jour (521c) : la paideia, conversion et ascèse intellectuelle vers les essences immuables, la contemplation du Bien cause de toute rectitude et de toute beauté. L'intelligence du philosophe se lit à sa montée, jamais par un test ni un score ni une sélection scolaire, sans obéissance ni service exigé."),
]


# bloc T — Socrate, l'aveu d'ignorance et l'examen de soi, dokimasié au
# dehors le 27 décembre 2026 (passe 21) : Platon, Apologie de Socrate
# (~399 av. J.-C.), 21d-23b et 38a ; Charmide 164b-167a ; Ménon 80d.
T_DEFS = [
 ("T", -399, "hellénique (socratique)", "Socrate, l'aveu d'ignorance et l'examen de soi (Platon, Apologie de Socrate, ~399 av. J.-C., 21d-23b et 38a ; Charmide 164b-167a ; Ménon 80d)",
  "L'intelligence comme la sagesse de son ignorance : après l'oracle de Delphes déclarant Socrate le plus sage, l'enquête montre que celui qui croit savoir ne sait pas, tandis que Socrate, qui ne sait pas, ne croit pas non plus savoir (Apologie 21d) ; la sagesse consiste à se connaître soi-même, c'est-à-dire à discerner ce qu'on sait de ce qu'on ne sait pas, à juger le vrai (Charmide 164d-167a, « connais-toi toi-même », gnôthi seauton) ; le plus grand bien de l'humain est de s'entretenir chaque jour de la vertu en examinant soi-même et les autres, car une vie sans examen ne vaut pas d'être vécue (Apologie 38a). L'intelligence est l'examen par le dialogue, la maïeutique qui fait engendrer aux esprits des pensées neuves, le discernement du vrai par la question, l'apprentissage et le progrès par la culture de soi, sans mesure, sans test ni score ni sélection scolaire, sans obéissance ni service exigé."),
]

# bloc U — William Stern 1912, dokimasié au dehors le 30 décembre 2026
# (passe 22) : la définition de l'intelligence comme adaptabilité mentale
# générale (p. 3) et le quotient d'intelligence comme rapport de l'âge
# mental à l'âge réel, sans multiplier par cent (Terman le fera en 1916).
U_DEFS = [
 ("U", 1912, "différentielle (allemande)", "William Stern, Die psychologischen Methoden der Intelligenzprüfung und deren Anwendung an Schulkindern (Leipzig, J. A. Barth, 1912)",
  "L'intelligence comme la capacité générale d'un individu à régler consciemment sa pensée sur des exigences nouvelles : l'adaptabilité mentale générale aux tâches et conditions nouvelles de la vie (Stern, 1912, p. 3). Le quotient d'intelligence, l'Intelligenzquotient : l'âge mental divisé par l'âge réel, un seul rapport chiffré qui rapporte chaque enfant à la norme de son âge — le test, le score, la mesure standardisée, l'échelle, la corrélation, la psychologie différentielle mesurant les différences individuelles par la variation, la sélection scolaire et le classement des profils par le quotient. Stern proposa le rapport sans le multiplier par cent ; c'est Terman qui le fit en 1916 dans le Stanford-Binet. La mesure devenue monnaie de la capacité, le quantitatif comme classement des hommes."),
]


# bloc V — la définition légale de la machine : règlement (UE) 2024/1689
# art. 3(1), dokimasié au dehors le 30 décembre 2026 (passe 23).
V_DEFS = [
 ("V", 2024, "législative (UE)", "Règlement (UE) 2024/1689 (AI Act), art. 3(1) (JO L 2024/1689, 12 juillet 2024 ; consolidé par le règlement (UE) 2026/1744, JO 24 juillet 2026)",
  "La définition légale du « système d'IA » : un système basé sur une machine, conçu pour fonctionner avec différents niveaux d'autonomie, qui peut faire preuve d'adaptabilité après son déploiement et qui, pour des objectifs explicites ou implicites, infère, à partir des entrées qu'il reçoit, comment générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer des environnements physiques ou virtuels. La loi définit la machine par ses sorties et son autonomie, jamais par une pensée ni une compréhension : l'inférence depuis les entrées, la génération de sorties, l'influence sur les environnements, l'adaptation après le déploiement. Le législateur nomme la machine comme un artefact qui agit sur des environnements, tenu à des objectifs humains explicites ou implicites, évalué par la probabilité et la gravité du dommage (art. 3(2)), jamais comme un sujet. Les lignes directrices de la Commission (C(2025) 5053 final, 29 juillet 2025) comptent sept éléments dans cette définition. La définition est opérationnelle : elle sert à classer, interdire, marquer, surveiller — la conformité, la norme, le service rendu à l'ordre légal, sans création ni discernement propre, sans mesure de l'humain, la machine définie pour être gouvernée."),
]

# bloc W — l'adage opérationnaliste : Boring 1923, dokimasié au dehors le
# 31 décembre 2026 (passe 24) : « Intelligence as the Tests Test It », The New
# Republic, 6 juin 1923, p. 35-37 — « intelligence as a measurable capacity
# must at the start be defined as the capacity to do well in an intelligence
# test. Intelligence is what the tests test. »
W_DEFS = [
 ("W", 1923, "psychométrie opérationnaliste", "Boring, « Intelligence as the Tests Test It », The New Republic, 6 juin 1923, p. 35-37",
  "L'intelligence comme capacité mesurable se définit au départ comme la capacité à bien réussir dans un test d'intelligence : « Intelligence is what the tests test » — l'intelligence, c'est ce que les tests d'intelligence mesurent. Définition délibérément étroite et opérationnaliste : le test est le seul point de départ rigoureux, il n'y a pas d'essence à chercher derrière, la mesure standardisée — score, âge mental, croissance mentale, corrélation statistique des performances, rang conservé dans le groupe — est la définition même du mot. Le classement des hommes par le résultat du test, la psychométrie réduite à son opération de mesure, jusqu'à ce que l'observation scientifique permette d'élargir la définition. Le mot ordinaire vidé de sa connotation large au profit du test : mesure, test, score, échelle, corrélation, standardisé, classement, quantitatif, sélection, sans théorie ni essence derrière la mesure."),
]

ALL = DEFS + G_DEFS + H_DEFS + I_DEFS + J_DEFS + K_DEFS + L_DEFS + M_DEFS + N_DEFS + O_DEFS + P_DEFS + Q_DEFS + R_DEFS + S_DEFS + T_DEFS + U_DEFS + V_DEFS + W_DEFS  # 53 unités, ordre inchangé, W en fin
SEED = 20261230
SEED52 = 20261231
SEED53 = 20261232
SEED25 = 20270101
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
    idxM = [i for i, p in enumerate(pts) if p["bloc"] == "M"]
    idxN = [i for i, p in enumerate(pts) if p["bloc"] == "N"]
    idxO = [i for i, p in enumerate(pts) if p["bloc"] == "O"]
    idxP = [i for i, p in enumerate(pts) if p["bloc"] == "P"]
    idxQ = [i for i, p in enumerate(pts) if p["bloc"] == "Q"]
    idxR = [i for i, p in enumerate(pts) if p["bloc"] == "R"]
    idxS = [i for i, p in enumerate(pts) if p["bloc"] == "S"]
    idxT = [i for i, p in enumerate(pts) if p["bloc"] == "T"]
    idxU = [i for i, p in enumerate(pts) if p["bloc"] == "U"]
    idxV = [i for i, p in enumerate(pts) if p["bloc"] == "V"]
    idxW = [i for i, p in enumerate(pts) if p["bloc"] == "W"]
    d_polesJ = cos_d(centroid([pts[i]["v"] for i in pd + idxJ]), c_exi)
    d_polesK = cos_d(centroid([pts[i]["v"] for i in pd + idxK]), c_exi)
    d_polesM = cos_d(centroid([pts[i]["v"] for i in pd + idxM]), c_exi)
    d_polesN = cos_d(centroid([pts[i]["v"] for i in pd + idxN]), c_exi)
    d_polesO = cos_d(centroid([pts[i]["v"] for i in pd + idxO]), c_exi)
    d_polesP = cos_d(centroid([pts[i]["v"] for i in pd + idxP]), c_exi)
    d_polesQ = cos_d(centroid([pts[i]["v"] for i in pd + idxQ]), c_exi)
    d_polesR = cos_d(centroid([pts[i]["v"] for i in pd + idxR]), c_exi)
    d_polesS = cos_d(centroid([pts[i]["v"] for i in pd + idxS]), c_exi)
    d_polesT = cos_d(centroid([pts[i]["v"] for i in pd + idxT]), c_exi)
    d_polesU = cos_d(centroid([pts[i]["v"] for i in pd + idxU]), c_exi)
    d_polesV = cos_d(centroid([pts[i]["v"] for i in pd + idxV]), c_exi)
    d_polesW = cos_d(centroid([pts[i]["v"] for i in pd + idxW]), c_exi)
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
    defs_idx = pd + idxJ + idxK + idxM + idxN + idxO + idxP + idxQ + idxR + idxS + idxT + idxU + idxV + idxW
    r_defs = pearson([pts[i]["year"] for i in defs_idx], [prs[i] for i in defs_idx])
    # permutation des étiquettes de pôles : union A-D+I+J+K+M+N+O+P+Q+R+S+T+U contre E+G+L
    rng = random.Random(seed)
    union = pd + idxJ + idxK + idxM + idxN + idxO + idxP + idxQ + idxR + idxS + idxT + idxU + idxV + idxW + pe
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
    return {"d_poles": d_poles, "d_polesJ": d_polesJ, "d_polesK": d_polesK, "d_polesM": d_polesM, "d_polesN": d_polesN, "d_polesO": d_polesO, "d_polesP": d_polesP, "d_polesQ": d_polesQ, "d_polesR": d_polesR, "d_polesS": d_polesS, "d_polesT": d_polesT, "d_polesU": d_polesU, "d_polesV": d_polesV, "d_polesW": d_polesW,
            "loo_min": loo_min, "loo_arg": loo_arg, "p_lab": p_lab, "p_year": p_year,
            "r_all": r_all, "r_defs": r_defs, "axis": axis, "c_def": c_def, "c_exi": c_exi,
            "pd": pd, "pe": pe, "prs": prs, "idxJ": idxJ, "idxK": idxK, "idxL": idxL, "idxM": idxM, "idxN": idxN, "idxO": idxO, "idxP": idxP, "idxQ": idxQ, "idxR": idxR, "idxS": idxS, "idxT": idxT, "idxU": idxU, "idxV": idxV, "idxW": idxW}

def fingerprints(negation_aware):
    pts = [{"v": vec(t[4], negation_aware)} for t in ALL]
    N = len(pts)
    D = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"])
            D[i][j] = D[j][i] = d
    out = {}
    for n in (21, 26, 27, 31, 38, 39, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53):
        sub = "".join(f"{D[i][j]:.6f}" for i in range(n) for j in range(i + 1, n))
        out[n] = hashlib.sha256(sub.encode()).hexdigest()[:16]
    return out, D

ATTENDU = {21: ("e613ddb6f64aea2c", "ce0b2b30ebd193c3"),
           26: ("7c6217fde5bca5ef", "79b4370aab04545e"),
           27: ("3833f482fccf5e8b", "d8a9b900beee6268"),
           31: ("ea20c20c54a15ee8", "2c0443a428168082"),
           38: ("267c21841473c225", "8c38f54ffdc284fb"),
           39: ("c5e79db1cf193e64", "cff967fa2cfe95e5"),
           42: ("69efe116447f57fc", "a7ca35a7f16ea5d5"),
           43: ("1f14e75e4723dfa2", "b1ec08b1aa8e19c3"),
           44: ("582bbf9b32dc57e4", "1383f72f3e1dbfc8"),
           45: ("e8039067a6f30265", "6974a72d4ccef4be"),
           46: ("a39ca80d6e39c3ea", "cbdabdb5fba51d0e"),
           47: ("bf8d259ac8795a64", "a997847aa5859d8e"),
           48: ("3dc380db19bacb3b", "710293f0dedee4a3"),
           49: ("c946cc42f5612a96", "e407f6fbdeab727a"),
           50: ("92b9d72e49bd1f06", "44d5ca15d0894bee"),
           51: ("82432433fcb3cb8b", "fd39802a93fac91e"),
           52: ("89e9417754eaa828", "bb993195fd42537f"),
           53: ("7f511e6bdf7dca01", "3f42db4df59e8910")}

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

def run25(negation_aware):
    out = []
    out.append(f"=== passe 25, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {len(ALL)} (53 inchangées des passes 01-24, aucune ajoutée) ; axes complets: {len(AXES)} ; OBJET : la carte complète des objets de la charte, rejouée sur le plan (année × axe brute-exigée)")
    fp, D = fingerprints(negation_aware)
    out.append("\n— I. continuité de l'instrument (rejeu au caractère près des passes 01-24) —")
    for n in (21, 26, 27, 31, 38, 39, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53):
        e = ATTENDU[n][0 if negation_aware else 1]
        ok = "OK" if fp[n] == e else "ÉCART"
        out.append(f"  empreinte sha256[:16] sous-matrice {n} : {fp[n]} (attendu {e}) {ok}")
    pts = build_pts(negation_aware)
    m53 = metrics(pts, seed=SEED53)
    m = metrics(pts, seed=SEED25)
    iF = i_of(pts, "La perception de l'IA")
    iGr = i_of(pts, "La grille du guichet")
    out.append("\n— II. baseline 53 rejouée (graine 20261232, celle de la passe 24) puis carte à la graine 20270101 —")
    out.append(f"  baseline 53 (graine 20261232) : d(pôles) {m53['d_poles']:.3f} ; d(pôles+W) {m53['d_polesW']:.3f} ; p étiquettes {m53['p_lab']:.5f} ; p années {m53['p_year']:.5f} ; LOO min {m53['loo_min']:.3f}")
    out.append(f"  carte 53 (graine 20270101, n_perm={N_PERM}) : d(pôles) {m['d_poles']:.3f} ; LOO min {m['loo_min']:.3f} (retrait de {m['loo_arg']})")
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; p années {m['p_year']:.5f} ; r année-projection {m['r_all']:+.3f} sur 53 ; r sur définitions+racines+K à W {m['r_defs']:+.3f}")
    out.append("\n— III. la carte complète : les 53 projections sur l'axe brute-exigée, triées du pôle définitions au pôle exigences —")
    order = sorted(range(len(pts)), key=lambda i: m["prs"][i])
    for i in order:
        out.append(f"  {pts[i]['src'][:64]} ({pts[i]['year']}) : {m['prs'][i]:+.3f}")
    out.append("\n— IV. les familles (blocs) : cohésion interne (distance moyenne intra-bloc) et projection du centroïde —")
    blocs = []
    for p in pts:
        if p["bloc"] not in blocs: blocs.append(p["bloc"])
    cents = {}
    for b in blocs:
        idx = [i for i, p in enumerate(pts) if p["bloc"] == b]
        cb = centroid([pts[i]["v"] for i in idx])
        cents[b] = cb
        if len(idx) > 1:
            pairs = [cos_d(pts[i]["v"], pts[j]["v"]) for a, i in enumerate(idx) for j in idx[a+1:]]
            coh = sum(pairs)/len(pairs)
        else:
            coh = 0.0
        proj = dot(unit(cb), m["axis"])
        out.append(f"  bloc {b} ({len(idx)} unité(s)) : cohésion {coh:.3f} ; centroïde projeté {proj:+.3f} ; d(c{b}, c_def) {cos_d(cb, m['c_def']):.3f} ; d(c{b}, c_exi) {cos_d(cb, m['c_exi']):.3f}")
    out.append("\n— V. distances inter-centroïdes des familles (séparation des familles mesurée) —")
    for a in range(len(blocs)):
        for b in range(a+1, len(blocs)):
            out.append(f"  d(c{blocs[a]}, c{blocs[b]}) {cos_d(cents[blocs[a]], cents[blocs[b]]):.3f}")
    out.append("\n— VI. la lecture déclarée F depuis chaque famille —")
    out.append(f"  F ({pts[iF]['src'][:50]}, {pts[iF]['year']}) : projection {m['prs'][iF]:+.3f} ; d(F, grille) {D[iF][iGr]:.3f} ; d(F, c_def) {cos_d(pts[iF]['v'], m['c_def']):.3f} ; d(F, c_exi) {cos_d(pts[iF]['v'], m['c_exi']):.3f}")
    for b in blocs:
        out.append(f"  d(F, c{b}) {cos_d(pts[iF]['v'], cents[b]):.3f}")
    out.append("\n— VII. la trajectoire : année × projection, dérive et vitesses par époque —")
    pairs = sorted(zip([p["year"] for p in pts], m["prs"]), key=lambda t: t[0])
    eras = [("Antiquité et sagesses (avant 1600)", lambda y: y < 1600), ("1600-1900", lambda y: 1600 <= y < 1900), ("1900-2000", lambda y: 1900 <= y < 2000), ("2000-aujourd'hui", lambda y: y >= 2000)]
    for name, f in eras:
        sel = [(y, pr) for y, pr in pairs if f(y)]
        if sel:
            out.append(f"  {name} : n={len(sel)}, projection moyenne {sum(pr for _, pr in sel)/len(sel):+.3f}, année moyenne {sum(y for y, _ in sel)/len(sel):.0f}")
    out.append(f"  r année-projection {m['r_all']:+.3f} (p années {m['p_year']:.5f}) ; plus vieille unité {pairs[0][0]} à {pairs[0][1]:+.3f} ; plus récente {pairs[-1][0]} à {pairs[-1][1]:+.3f}")
    out.append("\n— VIII. verdict d'apoptose (critères déclarés avant exécution : p étiquettes < 0,05 ET p années < 0,05 ET d(pôles) > 0,300 ET LOO min > 0,300, sur les 53 unités) —")
    ok = (m["p_lab"] < 0.05) and (m["p_year"] < 0.05) and (m["d_poles"] > 0.300) and (m["loo_min"] > 0.300)
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; p années {m['p_year']:.5f} ; d(pôles) {m['d_poles']:.3f} ; LOO min {m['loo_min']:.3f}")
    out.append("  -> " + ("SÉPARE : la clause d'apoptose n'est pas déclenchée, le programme vit" if ok else "NE SÉPARE PLUS : avoué en pleine lumière, la part de construction de l'instrument est rendue"))
    return "\n".join(out), fp

txt_a, fp_a = run25(True)
txt_s, fp_s = run25(False)
print(txt_a)
print()
print(txt_s)
print()
print("empreintes dok :", fp_a)
print("empreintes naïf :", fp_s)
print("la session ne décrète rien : elle mesure des distances entre des résumés déclarés de textes publics, les 53 unités inchangées des passes 01-24, aucune ajoutée. Lecture déclarée, jamais verdict.")
