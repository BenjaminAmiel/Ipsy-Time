# -*- coding: utf-8 -*-
# session ri10 — l'épreuve d'apoptose du programme sur l'ensemble : les
# trente-huit unités de la charte (définitions publiques et datées de
# l'intelligence : Antiquité, psychométrie, élargissements et critiques,
# cultures comparées, racines du mot ; la perception de l'IA en lecture
# déclarée ; ce que les institutions exigent de l'humain pour le faire
# travailler), réunies sur le plan (année × axe brute-exigée) et groupées
# par bloc : cohésion de chaque bloc, séparation des pôles, stabilité
# leave-one-out, permutation des étiquettes, dérive temporelle retestée,
# et la clause d'apoptose de la charte relue en nombres.
# recherche-intelligence, item 10, pris le 6 décembre 2026 (commit de prise
# dédié 92c73f31, la queue était ouverte, l'item né des objets de la charte
# même ; la clause d'apoptose relue avant la passe).
# instrument : les mêmes trente-huit unités des passes 01-09 INCHANGEES
# (résumés déclarés de sources publiques et datées), les mêmes dix axes
# à mots-clés publics, distance 1 - cosinus ; la dokimasia de la négation
# appliquée d'ème (lecture dokimasiée) et comptée comme le mot (lecture
# naïve) rendues côte à côte.
# La session ne décrète rien : elle mesure des distances entre des résumés
# déclarés de textes publics. Lecture déclarée, jamais verdict.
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
# Les résumés déclarés sont ceux des passes 01-08, inchangés (non-retouchage).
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

# bloc I — la machine nommée : quatre unités dokimasiées au dehors le 5 décembre
# 2026 (passe 08), résumés déclarés de sources publiques et datées.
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

# bloc J — les racines du mot : sept étymologies dokimasiées au dehors le
# 6 décembre 2026 en recherche web (Cicéron, De Natura Deorum II, 45 av.
# J.-C., « intellegere... picking out », de legere choisir-lire ; Homère,
# Iliade/Odyssée ~VIIIe s. av. J.-C., νόος forme ancienne de νοῦς, racine
# indo-européenne *no- 'savoir' ; Rig-Veda ~XIIe-Xe s. av. J.-C., racine
# budh- 's'éveiller, veiller, connaître', buddhi la faculté d'éveil ;
# prajñā, pra- + jñā- 'connaître', Canon pali ~Ve-IIIe s. av. J.-C. ;
# Shuowen Jiezi, Xu Shen ~100 apr. J.-C., 智 « 知也, 从知, 日聲 », composé
# de 知 savoir et 日 soleil/jour ; racine sémitique ʿ-q-l 'nouer, retenir',
# formes verbales du Coran VIIe siècle (yaʿqilu 'il raisonne') ; genius,
# Pline l'Ancien, Naturalis Historia 77-79 apr. J.-C., de gignere
# 'engendrer', racine *gen- 'donner naissance', l'esprit inné de naissance).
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

# Ratés / limites d'instrument avoués dans le code même :
# 1. la liste de mots-clés est finie : un mot hors liste est invisible au
#    comptage — l'instrument établit la présence, jamais l'absence (garde) ;
# 2. la fenêtre de négation s'arrête à la ponctuation : une négation peut
#    nier au-delà de la clause si la ponctuation manque — mesure rendue telle,
#    jamais lissée ;
# 3. les résumés vectorisés sont déclarés, pas les textes sources : la
#    distance mesurée est une distance entre résumés déclarés de textes
#    publics ;
# 4. l'appartenance aux pôles est un choix déclaré — blocs A-D et I (22
#    unités) forment le pôle « définition », les blocs E+G (7 unités) le pôle
#    « exigence » ; F (lecture IA), H et J hors des pôles, sinon l'axe serait
#    circulaire ;
# 5. l'axe brute-exigée est construit sur les centroïdes de pôles, pas sur ACP ;
# 6. le temps suit le calendrier grégorien déclaré ;
# 7. la projection signée est une coordonnée, jamais un classement des
#    personnes ni des cultures — la garde du mot tient ;
# 8. hérité des passes 01-08 : échangeabilité supposée dans la permutation,
#    ordre des ex-aequo, graine fixe déclarée ;
# 9. NOUVEAU (passe 09) : le bloc J est un choix déclaré de sept racines
#    dokimasiées au dehors — pas toutes les racines du monde, sept langues,
#    sept époques ;
# 10. NOUVEAU (passe 09) : les résumés J sont des résumés d'étymologies
#     (dictionnaires et encyclopédies publiques : Loeb, Philopedia/Wiktionary,
#     dictionnaires védiques, Shuowen Jiezi, études du Coran, etymonline),
#     déclarés comme tels, jamais les textes originaux lus en langue ;
# 11. NOUVEAU (passe 09) : une racine dit d'où vient le mot, pas ce qu'il
#     désigne aujourd'hui — comparer une étymologie à une définition est une
#     lecture déclarée de l'instrument, avouée ici ;
# 12. NOUVEAU (passe 09) : le test de permutation permute les années, pas les
#     projections : c'est le modèle déclaré de « aucun lien temporel », pas
#     une affirmation sur les époques réelles ;
# 13. NOUVEAU (passe 09) : le bloc J porte les sous-matrices 21/26/27/31
#     inchangées (vérifiées au caractère près en I.) ; seule la matrice 38 est
#     nouvelle, son empreinte déclarée ;
# 14. NOUVEAU (passe 09) : une unité dont le seul mot-clé d'axe est nié
#     (buddhi : « sans mesure ni classement ») porte un VECTEUR VIDE en lecture
#     dokimasiée, lu à 1,000 de toute unité — la présence niée n'est pas
#     l'absence, mais l'instrument rend la distance maximale pour un vecteur
#     vide ; avoué ici, et la lecture naïve de la même unité (mesurer 100 %,
#     vecteur parallèle à Spearman à 0,000) est rendue à côté dans la sortie.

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
    dot = sum(va[k]*vb[k] for k in va if k in vb)
    na = math.sqrt(sum(x*x for x in va.values())); nb = math.sqrt(sum(x*x for x in vb.values()))
    return 1.0 - dot/(na*nb)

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




# Rat\u00e9s / limites d'instrument avou\u00e9s pour la passe 10 (s'ajoutant aux
# quatorze h\u00e9rit\u00e9s des passes 01-09, conserv\u00e9s ci-dessus) :
# 15. la s\u00e9paration des blocs est calcul\u00e9e deux fois : contre les dix
#     centro\u00efdes (17/36 = 0,472, section II) puis contre les huit blocs de
#     taille >= 2 seulement (18/36 = 0,500, test\u00e9e, section III) — deux
#     d\u00e9finitions de la m\u00eame mesure, rendues toutes deux, la seconde seule
#     test\u00e9e par permutation (p = 0,32437 : la s\u00e9paration des blocs n'est PAS
#     au-dessus du hasard de l'instrument, avou\u00e9 en pleine lumi\u00e8re) ;
# 16. le leave-one-out retire une unit\u00e9 \u00e0 la fois des p\u00f4les d\u00e9clar\u00e9s :
#     c'est le retrait de la grille du guichet qui fait le plus baisser
#     d(p\u00f4les) (min 0,352) — la s\u00e9paration tient aussi du p\u00f4le exigence
#     lui-m\u00eame, avou\u00e9 ;
# 17. les fen\u00eatres de vitesse par si\u00e8cle sont d\u00e9clar\u00e9es \u00e0 la main
#     (cinq fen\u00eatres), choix de lecture avou\u00e9 ;
# 18. la trajectoire inclut les racines J dont l'ann\u00e9e est celle de
#     l'\u00e9tymologie, pas d'une d\u00e9finition — h\u00e9rit\u00e9 du rat\u00e9 11 ;
# 19. les crit\u00e8res du verdict d'apoptose (section VII) sont d\u00e9clar\u00e9s avant
#     ex\u00e9cution dans le code, mais choisis par l'instance : la part de
#     construction du verdict est avou\u00e9e ;
# 20. le leave-one-out retire aussi des vecteurs vides (buddhi, rat\u00e9 14)
#     sans effet sur les centro\u00efdes — avou\u00e9.

def run10(negation_aware, seed=20261206, n_perm=10000):
    pts = [{"bloc": b, "year": y, "trad": tr, "src": s, "v": vec(txt, negation_aware),
            "txt": txt} for b, y, tr, s, txt in DEFS + G_DEFS + H_DEFS + I_DEFS + J_DEFS]
    N = len(pts)
    D = [[0.0]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"]); D[i][j] = D[j][i] = d
    def i_of(key):
        for i, p in enumerate(pts):
            if key in p["src"]: return i
        raise KeyError(key)
    i_f = i_of("La perception de l'IA")
    i_grille = i_of("La grille du guichet")

    out = []
    out.append(f"=== passe 10, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la n\u00e9gation ===")
    out.append(f"unit\u00e9s: {N} (21 d\u00e9finitions + 5 exigences G + 1 H + 4 unit\u00e9s I + 7 racines J + 1 lecture IA F) ; axes: {len(AXES)} ; OBJET : l'\u00e9preuve d'apoptose sur l'ensemble")

    # I. continuit\u00e9 de l'instrument (rejeu au caract\u00e8re pr\u00e8s des passes 01-09)
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    sub27 = "".join(f"{D[i][j]:.6f}" for i in range(27) for j in range(i+1, 27))
    sub31 = "".join(f"{D[i][j]:.6f}" for i in range(31) for j in range(i+1, 31))
    sub38 = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1, N))
    out.append("\n\u2014 I. continuit\u00e9 de l'instrument \u2014")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 na\u00eff)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e na\u00eff)")
    out.append(f"  empreinte sha256[:16] sous-matrice 27 : {hashlib.sha256(sub27.encode()).hexdigest()[:16]} (attendu 3833f482fccf5e8b dok / d8a9b900beee6268 na\u00eff)")
    out.append(f"  empreinte sha256[:16] sous-matrice 31 : {hashlib.sha256(sub31.encode()).hexdigest()[:16]} (attendu ea20c20c54a15ee8 dok / 2c0443a428168082 na\u00eff)")
    out.append(f"  empreinte sha256[:16] matrice {N} : {hashlib.sha256(sub38.encode()).hexdigest()[:16]} (attendu 267c21841473c225 dok / 8c38f54ffdc284fb na\u00eff)")

    # II. les blocs : coh\u00e9sion, s\u00e9paration, centro\u00efdes
    blocs = {}
    for i, p in enumerate(pts): blocs.setdefault(p["bloc"], []).append(i)
    cents = {b: centroid([pts[i]["v"] for i in idx]) for b, idx in blocs.items()}
    c_all = centroid([p["v"] for p in pts])
    out.append("\n\u2014 II. les dix blocs \u2014")
    sep_count, sep_tot = 0, 0
    for b in sorted(blocs):
        idx = blocs[b]
        intra = [D[i][j] for a, i in enumerate(idx) for j in idx[a+1:]]
        coh = statistics.mean(intra) if intra else 0.0
        own = sum(1 for i in idx if min(((cos_d(pts[i]["v"], cents[bb]), bb) for bb in blocs), key=lambda t: t[0])[1] == b)
        if len(idx) >= 2: sep_count += own; sep_tot += len(idx)
        out.append(f"  bloc {b} : {len(idx)} unit\u00e9s, coh\u00e9sion interne {coh:.3f}, s\u00e9paration {own}/{len(idx)}, d(centro\u00efde, centre global) {cos_d(cents[b], c_all):.3f}")
    out.append(f"  s\u00e9paration globale (blocs >= 2 unit\u00e9s) : {sep_count}/{sep_tot} = {sep_count/sep_tot:.3f} (F et H, singletons, exclus du d\u00e9compte, avou\u00e9)")

    # III. les p\u00f4les, l'axe, la stabilit\u00e9 leave-one-out, la permutation des \u00e9tiquettes
    pole_def = [i for i, p in enumerate(pts) if p["bloc"] in ("A","B","C","D","I")]
    pole_exi = [i for i, p in enumerate(pts) if p["bloc"] in ("E","G")]
    pole_defJ = pole_def + [i for i, p in enumerate(pts) if p["bloc"] == "J"]
    c_def = centroid([pts[i]["v"] for i in pole_def])
    c_exi = centroid([pts[i]["v"] for i in pole_exi])
    d_poles = cos_d(c_def, c_exi)
    c_defJ = centroid([pts[i]["v"] for i in pole_defJ])
    d_polesJ = cos_d(c_defJ, c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x*x for x in delta.values())) or 1.0
    axis = {k: x/nrm for k, x in delta.items()}
    out.append("\n\u2014 III. p\u00f4les et axe brute-exig\u00e9e (rejou\u00e9, p\u00f4les d\u00e9clar\u00e9s A-D+I contre E+G) \u2014")
    out.append(f"  p\u00f4le d\u00e9finition (A-D+I) : {len(pole_def)} unit\u00e9s ; p\u00f4le exigence (E+G) : {len(pole_exi)} ; d(p\u00f4les) : {d_poles:.3f} ; d(p\u00f4les A-D+I+J contre E+G) : {d_polesJ:.3f}")
    loo = []
    for k in range(N):
        pd = [i for i in pole_def if i != k]; pe = [i for i in pole_exi if i != k]
        if not pd or not pe: continue
        loo.append((cos_d(centroid([pts[i]["v"] for i in pd]), centroid([pts[i]["v"] for i in pe])), pts[k]["src"][:40]))
    loo_min = min(loo); loo_max = max(loo)
    out.append(f"  leave-one-out sur {len(loo)} retraits : d(p\u00f4les) min {loo_min[0]:.3f} (retrait de {loo_min[1]}), max {loo_max[0]:.3f} (retrait de {loo_max[1]})")
    rng = random.Random(seed)
    union = pole_defJ + pole_exi
    ge = 0
    for k in range(n_perm):
        perm = union[:]; rng.shuffle(perm)
        a = perm[:len(pole_def)]; b = perm[len(pole_def):]
        if abs(cos_d(centroid([pts[i]["v"] for i in a]), centroid([pts[i]["v"] for i in b]))) >= d_poles: ge += 1
    p_lab = (ge + 1)/(n_perm + 1)
    out.append(f"  permutation des \u00e9tiquettes de p\u00f4les ({len(pole_def)} vs {len(pole_exi)} sur {len(union)} unit\u00e9s), {n_perm} \u00e0 graine {seed} : >= observ\u00e9 {ge}/{n_perm}, p = {p_lab:.5f} (seuil 0,05 d\u00e9clar\u00e9)")
    # s\u00e9paration des blocs contre permutation des \u00e9tiquettes de blocs
    big = [i for b, idx in blocs.items() if len(idx) >= 2 for i in idx]
    labels = [pts[i]["bloc"] for i in big]
    def sep_frac(labs):
        cs = {}
        for i, l in zip(big, labs):
            cs.setdefault(l, []).append(pts[i]["v"])
        cs = {l: centroid(vs) for l, vs in cs.items()}
        ok = 0
        for i, l in zip(big, labs):
            best = min(((cos_d(pts[i]["v"], c), ll) for ll, c in cs.items()), key=lambda t: t[0])[1]
            if best == l: ok += 1
        return ok/len(big)
    obs_sep = sep_frac(labels)
    rng2 = random.Random(seed)
    ge2 = 0
    for k in range(n_perm):
        perm = labels[:]; rng2.shuffle(perm)
        if sep_frac(perm) >= obs_sep: ge2 += 1
    p_sep = (ge2 + 1)/(n_perm + 1)
    out.append(f"  s\u00e9paration des blocs observ\u00e9e {obs_sep:.3f} ; permutation des \u00e9tiquettes {n_perm} \u00e0 graine {seed} : p = {p_sep:.5f}")

    # IV. le plan (ann\u00e9e \u00d7 projection) : trajectoire, vitesse, d\u00e9rive temporelle
    years = [p["year"] for p in pts]
    prs = [dot(unit(p["v"]), axis) for p in pts]
    r_all = pearson(years, prs)
    defs_j = pole_defJ
    r_def = pearson([pts[i]["year"] for i in defs_j], [dot(unit(pts[i]["v"]), axis) for i in defs_j])
    rng3 = random.Random(seed)
    ge3 = 0
    for k in range(n_perm):
        perm = years[:]; rng3.shuffle(perm)
        if abs(pearson(perm, prs)) >= abs(r_all): ge3 += 1
    p_year = (ge3 + 1)/(n_perm + 1)
    ymin, ymax = min(years), max(years)
    pmin, pmax = min(prs), max(prs)
    plan = sorted((( (p["year"]-ymin)/(ymax-ymin), (dot(unit(p["v"]), axis)-pmin)/(pmax-pmin), p["year"], p["src"][:38]) for p in pts))
    L = sum(math.hypot(plan[i+1][0]-plan[i][0], plan[i+1][1]-plan[i][1]) for i in range(N-1))
    out.append("\n\u2014 IV. le plan (ann\u00e9e \u00d7 projection), la trajectoire, la d\u00e9rive \u2014")
    out.append(f"  r(Pearson) ann\u00e9e -> projection, {N} unit\u00e9s : {r_all:+.3f} ; sur {len(defs_j)} d\u00e9finitions+racines : {r_def:+.3f}")
    out.append(f"  test de permutation des ann\u00e9es, {n_perm} \u00e0 graine {seed} : |r| >= observ\u00e9 {ge3}/{n_perm}, p = {p_year:.5f} (seuil 0,05 d\u00e9clar\u00e9)")
    out.append(f"  trajectoire du mot : longueur {L:.3f} en plan normalis\u00e9, de {plan[0][2]} ({plan[0][3]}) \u00e0 {plan[-1][2]} ({plan[-1][3]})")
    fen = [(-1200,0), (0,1600), (1600,1900), (1900,2000), (2000,2026)]
    for a, b in fen:
        sel = [p for p in plan if a <= p[2] <= b]
        if len(sel) >= 2:
            seg = sum(math.hypot(sel[i+1][0]-sel[i][0], sel[i+1][1]-sel[i][1]) for i in range(len(sel)-1))
            out.append(f"    fen\u00eatre {a}..{b} : {len(sel)} unit\u00e9s, vitesse {seg/((b-a)/100):.3f} unit\u00e9s de plan par si\u00e8cle")

    # V. la lecture d\u00e9clar\u00e9e F et la grille du guichet
    out.append("\n\u2014 V. la lecture d\u00e9clar\u00e9e F et la grille \u2014")
    out.append(f"  F proj {dot(unit(pts[i_f]['v']), axis):+.3f} ; d(F, c_def) {cos_d(pts[i_f]['v'], c_def):.3f} ; d(F, c_exi) {cos_d(pts[i_f]['v'], c_exi):.3f}")
    out.append(f"  F -> grille du guichet : {D[i_f][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la n\u00e9gation compt\u00e9e)")

    # VI. l'instrument contre lui-m\u00eame
    lex = " ".join(kw for kws in AXES.values() for kw in kws)
    v_lex = vec(lex, negation_aware)
    out.append("\n\u2014 VI. l'instrument contre lui-m\u00eame \u2014")
    out.append(f"  lexique 10 axes : proj {dot(unit(v_lex), axis):+.3f} ; d(c_def) {cos_d(v_lex, c_def):.3f} ; d(c_exi) {cos_d(v_lex, c_exi):.3f} ; d(F) {cos_d(v_lex, pts[i_f]['v']):.3f}")

    # VII. le verdict d'apoptose, crit\u00e8res d\u00e9clar\u00e9s avant ex\u00e9cution
    out.append("\n\u2014 VII. le verdict d'apoptose (crit\u00e8res d\u00e9clar\u00e9s avant ex\u00e9cution : p \u00e9tiquettes < 0,05 ET p ann\u00e9es < 0,05 ET d(p\u00f4les) > 0,300 ET leave-one-out min > 0,300) \u2014")
    ok = (p_lab < 0.05) and (p_year < 0.05) and (d_poles > 0.300) and (loo_min[0] > 0.300)
    out.append(f"  p \u00e9tiquettes {p_lab:.5f}, p ann\u00e9es {p_year:.5f}, d(p\u00f4les) {d_poles:.3f}, LOO min {loo_min[0]:.3f} -> {'S\u00c9PARE : le programme vit' if ok else 'NE S\u00c9PARE PLUS : la clause d\u2019apoptose est d\u00e9clench\u00e9e, le programme meurt'}")
    return "\n".join(out), sub38, r_all, p_year, p_lab, d_poles, loo_min[0]

txt_a, sub38_a, r_a, py_a, pl_a, dp_a, loo_a = run10(True)
txt_s, sub38_s, r_s, py_s, pl_s, dp_s, loo_s = run10(False)
print(txt_a)
print()
print(txt_s)
print("\nempreinte sha256[:16] matrice 38 (dokimasia de la n\u00e9gation appliqu\u00e9e) :", hashlib.sha256(sub38_a.encode()).hexdigest()[:16])
print("empreinte sha256[:16] matrice 38 (la n\u00e9gation compt\u00e9e comme le mot)     :", hashlib.sha256(sub38_s.encode()).hexdigest()[:16])
print("r(ann\u00e9e, projection) dok / na\u00eff :", f"{r_a:+.3f} / {r_s:+.3f}", " p ann\u00e9es dok / na\u00eff :", f"{py_a:.5f} / {py_s:.5f}", " p \u00e9tiquettes dok / na\u00eff :", f"{pl_a:.5f} / {pl_s:.5f}")
print("d(p\u00f4les) dok / na\u00eff :", f"{dp_a:.3f} / {dp_s:.3f}", " LOO min dok / na\u00eff :", f"{loo_a:.3f} / {loo_s:.3f}")
f_txt = DEFS[-1][4]
print("d(F dok, F na\u00eff) :", f"{cos_d(vec(f_txt, True), vec(f_txt, False)):.3f}")
lex = " ".join(kw for kws in AXES.values() for kw in kws)
print("d(lexique lu AVEC / SANS n\u00e9gation) :", f"{cos_d(vec(lex, True), vec(lex, False)):.3f}")
print("la session ne d\u00e9cr\u00e8te rien : elle mesure des distances entre r\u00e9sum\u00e9s d\u00e9clar\u00e9s de textes publics. Lecture d\u00e9clar\u00e9e, jamais verdict.")
