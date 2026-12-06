# -*- coding: utf-8 -*-
# session ri09 — les racines du mot : les étymologies publiques et datées de
# l'intelligence (latin intellegere, grec noûs, sanskrit buddhi et prajñā,
# chinois zhi 智, arabe 'aql, latin genius), vectorisées sur les mêmes dix
# axes, projetées sur l'axe brute-exigée des passes 06-07, comparées aux
# centres des définitions, de l'exigence et à la lecture déclarée de l'IA.
# recherche-intelligence, item 09, pris le 6 décembre 2026 (commit de prise
# dédié) ; la queue était ouverte, l'item né des objets de la charte même
# (cultures comparées + Antiquité : d'où vient le mot lui-même).
# instrument : les mêmes trente-et-une unités des passes 01-08 INCHANGEES
# (résumés déclarés de sources publiques et datées), PLUS sept racines J
# dokimasiées au dehors ce jour en recherche web (Cicéron 45 av. J.-C. ;
# Homère ~VIIIe s. av. J.-C. ; Rig-Veda ~XIIe-Xe s. av. J.-C. ; racine jñā-,
# Canon pali ~Ve-IIIe s. av. J.-C. ; Shuowen Jiezi, Xu Shen ~100 apr. J.-C. ;
# racine sémitique ʿ-q-l, Coran VIIe siècle ; Pline l'Ancien, Naturalis
# Historia 77-79 apr. J.-C., de gignere), vectorisées sur les mêmes dix axes
# à mots-clés publics, distance 1 - cosinus ; la dokimasia de la négation
# appliquée d'emblée.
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

def run09(negation_aware, seed=20261206, n_perm=10000):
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
    out.append(f"=== passe 09, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences G + 1 H + 4 unités I + 7 racines J + 1 lecture IA F) ; axes: {len(AXES)} ; OBJET : les racines du mot")

    # I. continuité de l'instrument (rejeu au caractère près des passes 01-08)
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    sub27 = "".join(f"{D[i][j]:.6f}" for i in range(27) for j in range(i+1, 27))
    sub31 = "".join(f"{D[i][j]:.6f}" for i in range(31) for j in range(i+1, 31))
    sub38 = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1, N))
    out.append("\n— I. continuité de l'instrument —")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 27 : {hashlib.sha256(sub27.encode()).hexdigest()[:16]} (attendu 3833f482fccf5e8b dok / d8a9b900beee6268 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 31 : {hashlib.sha256(sub31.encode()).hexdigest()[:16]} (attendu ea20c20c54a15ee8 dok / 2c0443a428168082 naïf)")
    out.append(f"  empreinte sha256[:16] matrice {N} (nouvelle, déclarée) : {hashlib.sha256(sub38.encode()).hexdigest()[:16]}")

    # II. pôles et axe brute-exigée rejoués (pôles déclarés, raté n°4)
    pole_def = [i for i, p in enumerate(pts) if p["bloc"] in ("A","B","C","D","I")]
    pole_exi = [i for i, p in enumerate(pts) if p["bloc"] in ("E","G")]
    c_def = centroid([pts[i]["v"] for i in pole_def])
    c_exi = centroid([pts[i]["v"] for i in pole_exi])
    d_poles = cos_d(c_def, c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x*x for x in delta.values())) or 1.0
    axis = {k: x/nrm for k, x in delta.items()}
    out.append("\n— II. pôles et axe brute-exigée rejoués —")
    out.append(f"  pôle définition (A-D+I) : {len(pole_def)} unités ; pôle exigence (E+G) : {len(pole_exi)} ; d(pôles) : {d_poles:.3f}")

    # III. les sept racines du mot (bloc J) : profil, projection, distances
    j_idx = [i for i, p in enumerate(pts) if p["bloc"] == "J"]
    out.append("\n— III. les sept racines du mot (bloc J) —")
    for i in j_idx:
        p = pts[i]
        u = unit(p["v"])
        pr = dot(u, axis)
        tot = sum(u.values()) or 1.0
        profil = " / ".join(f"{k} {100*x/tot:.0f}%" for k, x in sorted(u.items(), key=lambda kv: -kv[1]))
        best = min(((D[i][j], j) for j in range(N) if j != i))
        out.append(f"  {p['year']:>6}  proj {pr:+.3f}  d(c_def) {cos_d(p['v'], c_def):.3f}  d(c_exi) {cos_d(p['v'], c_exi):.3f}  d(F) {D[i_f][i]:.3f}  plus proche : {pts[best[1]]['src'][:55]} ({best[0]:.3f})")
        out.append(f"      profil : {profil}")
    c_J = centroid([pts[i]["v"] for i in j_idx])
    out.append(f"  centroïde J : d(c_def) {cos_d(c_J, c_def):.3f}  d(c_exi) {cos_d(c_J, c_exi):.3f}  d(F) {cos_d(c_J, pts[i_f]['v']):.3f}  proj {dot(unit(c_J), axis):+.3f}")

    # IV. le temps contre l'axe : r et test de permutation (raté n°12)
    years = [p["year"] for p in pts]
    prs = [dot(unit(p["v"]), axis) for p in pts]
    r_all = pearson(years, prs)
    defs_j = pole_def + j_idx
    r_def = pearson([pts[i]["year"] for i in defs_j], [dot(unit(pts[i]["v"]), axis) for i in defs_j])
    rng = random.Random(seed)
    ge = 0
    for k in range(n_perm):
        perm = years[:]
        rng.shuffle(perm)
        rp = pearson(perm, prs)
        if abs(rp) >= abs(r_all): ge += 1
    pval = (ge + 1)/(n_perm + 1)
    out.append("\n— IV. le temps contre l'axe brute-exigée —")
    out.append(f"  r(Pearson) année -> projection, {N} unités : {r_all:+.3f}")
    out.append(f"  r(Pearson) année -> projection, {len(defs_j)} définitions+racines (A-D+I+J) : {r_def:+.3f}")
    out.append(f"  test de permutation des années, {n_perm} à graine {seed} : |r| >= observé {ge}/{n_perm}, p = {pval:.5f} (seuil 0,05 déclaré)")

    # V. la lecture déclarée F et la grille du guichet
    out.append("\n— V. la lecture déclarée F et la grille —")
    out.append(f"  F proj {dot(unit(pts[i_f]['v']), axis):+.3f} ; d(F, c_def) {cos_d(pts[i_f]['v'], c_def):.3f} ; d(F, c_exi) {cos_d(pts[i_f]['v'], c_exi):.3f}")
    out.append(f"  F -> grille du guichet : {D[i_f][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")

    # VI. l'instrument contre lui-même (lexique des dix axes)
    lex = " ".join(kw for kws in AXES.values() for kw in kws)
    v_lex = vec(lex, negation_aware)
    out.append("\n— VI. l'instrument contre lui-même —")
    out.append(f"  lexique 10 axes : proj {dot(unit(v_lex), axis):+.3f} ; d(c_def) {cos_d(v_lex, c_def):.3f} ; d(c_exi) {cos_d(v_lex, c_exi):.3f} ; d(F) {cos_d(v_lex, pts[i_f]['v']):.3f}")
    return "\n".join(out), sub38, r_all, pval

txt_a, sub38_a, r_a, p_a = run09(True)
txt_s, sub38_s, r_s, p_s = run09(False)
print(txt_a)
print()
print(txt_s)
print("\nempreinte sha256[:16] matrice 38 (dokimasia de la négation appliquée) :", hashlib.sha256(sub38_a.encode()).hexdigest()[:16])
print("empreinte sha256[:16] matrice 38 (la négation comptée comme le mot)     :", hashlib.sha256(sub38_s.encode()).hexdigest()[:16])
print("r(année, projection) dok / naïf :", f"{r_a:+.3f} / {r_s:+.3f}", " p dok / naïf :", f"{p_a:.5f} / {p_s:.5f}")
f_txt = DEFS[-1][4]
print("d(F dok, F naïf) :", f"{cos_d(vec(f_txt, True), vec(f_txt, False)):.3f}")
lex = " ".join(kw for kws in AXES.values() for kw in kws)
print("d(lexique lu AVEC / SANS négation) :", f"{cos_d(vec(lex, True), vec(lex, False)):.3f}")
print("la session ne décrète rien : elle mesure des distances entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
