# -*- coding: utf-8 -*-
# session ri12 — item 12, pris le 6 décembre 2026 (commit de prise dédié
# 76a1203c5ebdd8cb9ecdd00ef57c4ce27d0458f8, la queue était ouverte à la TÊTE,
# l'item né des objets de la charte même : l'élargissement manquant des
# définitions publiques et datées — Piaget 1936, l'intelligence comme
# adaptation — dokimasié au dehors ce jour en recherche web et ajouté comme
# unité K aux trente-huit unités INCHANGEES des passes 01-11 ; la clause
# d'apoptose de la charte relue avant la passe).
# Compute : les trente-neuf unités vectorisées sur les mêmes dix axes à
# mots-clés publics, distance 1 - cosinus, lecture dokimasiée de la négation
# et lecture naïve rendues côte à côte ; d(pôles), d(pôles avec J), d(pôles
# avec K dans le pôle définition), leave-one-out sur 39, permutation des
# étiquettes de pôles (union A-D+I+J+K contre E+G) et permutation des années,
# projections sur l'axe brute-exigée, distances de K aux centres, à F, à la
# grille, au marché et au centre du bloc C, et le verdict d'apoptose aux
# critères déclarés avant exécution.
# La session ne décrète rien : elle mesure des distances entre des résumés
# déclarés de textes publics. Lecture déclarée, jamais verdict.
#
# Piaget 1936 dokimasié au dehors ce jour (6 décembre 2026, recherche web) :
# Jean Piaget, « La naissance de l'intelligence chez l'enfant », 1936
# (Delachaux & Niestlé) — Archives Piaget, Université de Genève
# (unige.ch/piaget/piaget1936NIE_02, _06, _11) et Fondation Jean Piaget
# (fondationjeanpiaget.ch, JP36_NdI_avpropos_intro.pdf) : « l'adaptation
# intellectuelle, comme toute autre, est une mise en équilibre progressive
# entre un mécanisme assimilateur et une accommodation complémentaire » ;
# « l'adaptation aux circonstances nouvelles » (définition courante de
# l'intelligence, stade des adaptations intentionnelles) ; les conduites
# d'exploration, d'expérimentation, l'invention de moyens nouveaux.
# L'ouvrage de synthèse de 1947 (La psychologie de l'intelligence, Armand
# Colin) est dokimasié au dehors mais non retenu comme unité séparée (raté 30).
#
# Ratés / limites d'instrument avoués dans le code même (s'ajoutant aux
# vingt-six ratés hérités de la passe 11, conservés dans l'historique) :
# 27. K est une unité seule, hors pôles sinon axe circulaire (même règle que
#     H et J, héritée du raté 4) ; d(pôles avec K dans le pôle définition) est
#     calculée à part, déclarée, jamais fondue dans l'axe ;
# 28. le résumé de Piaget 1936 est un résumé déclaré, non le texte source ;
# 29. le choix de K parmi les élargissements manquants (Piaget 1936 retenu,
#     Vygotski 1934 non retenu ce jour) est un choix de l'instance, avoué ;
# 30. l'année retenue est 1936 (La naissance de l'intelligence) ; l'ouvrage
#     de 1947 dokimasié n'entre pas comme unité ;
# 31. la fenêtre de négation ne couvre que la première occurrence de « sans » :
#     « sans mesure ni score ni sélection scolaire » est une seule clause niée
#     en lecture dokimasiée, comptée telle en lecture naïve — l'artefact est
#     rendu dans les deux lectures, jamais lissé ;
# 32. deux exécutions du script entier doivent rendre des sorties identiques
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
# Les résumés déclarés sont ceux des passes 01-11, inchangés (non-retouchage).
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

# bloc K — Piaget 1936, dokimasié au dehors ce jour 6 décembre 2026 en recherche
# web (unige.ch/piaget/piaget1936NIE_*, fondationjeanpiaget.ch) : l'intelligence
# comme adaptation, équilibre entre assimilation et accommodation des schèmes.
K_DEFS = [
 ("K", 1936, "génétique", "Piaget, La naissance de l'intelligence chez l'enfant (1936)",
  "L'intelligence est une adaptation : un équilibre progressif entre l'assimilation, qui incorpore le réel aux schèmes de l'action, et l'accommodation, qui modifie les schèmes sous la pression du milieu. L'intelligence sensori-motrice naît de l'action pratique sur le monde : conduites d'exploration et d'expérimentation, invention de moyens nouveaux pour résoudre des problèmes réels, l'effort d'adaptation à des circonstances nouvelles. Le développement se fait par stades, le progrès par équilibration, l'apprentissage par l'expérience ; la pensée réflexive construit ensuite les opérations et le jugement. Sans mesure ni score ni sélection scolaire : la plasticité du schème, la compréhension qui grandit, la création de conduites neuves."),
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

ALL = DEFS + G_DEFS + H_DEFS + I_DEFS + J_DEFS + K_DEFS  # 39 unités, ordre inchangé, K en fin
SEED = 20261206
N_PERM = 10000

POLE_DEF = ("A", "B", "C", "D", "I")
POLE_EXI = ("E", "G")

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
    d_polesJ = cos_d(centroid([pts[i]["v"] for i in pd + idxJ]), c_exi)
    d_polesK = cos_d(centroid([pts[i]["v"] for i in pd + idxK]), c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x * x for x in delta.values())) or 1.0
    axis = {k: x / nrm for k, x in delta.items()}
    loo = []
    loo_K = None
    for k in range(N):
        pdd = [i for i in pd if i != k]
        pee = [i for i in pe if i != k]
        if not pdd or not pee:
            continue
        val = cos_d(centroid([pts[i]["v"] for i in pdd]), centroid([pts[i]["v"] for i in pee]))
        loo.append(val)
        if k in idxK: loo_K = val
    loo_min = min(loo)
    prs = [dot(unit(p["v"]), axis) for p in pts]
    years = [p["year"] for p in pts]
    r_all = pearson(years, prs)
    defs_idx = pd + idxJ + idxK
    r_defs = pearson([pts[i]["year"] for i in defs_idx], [prs[i] for i in defs_idx])
    # permutation des étiquettes de pôles : union A-D+I+J+K contre E+G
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
            "loo_min": loo_min, "loo_K": loo_K, "p_lab": p_lab, "p_year": p_year,
            "r_all": r_all, "r_defs": r_defs, "axis": axis, "c_def": c_def, "c_exi": c_exi,
            "pd": pd, "pe": pe, "prs": prs, "idxJ": idxJ, "idxK": idxK}

def fingerprints(negation_aware):
    pts = [{"v": vec(t[4], negation_aware)} for t in ALL]
    N = len(pts)
    D = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"])
            D[i][j] = D[j][i] = d
    out = {}
    for n in (21, 26, 27, 31, 38, 39):
        sub = "".join(f"{D[i][j]:.6f}" for i in range(n) for j in range(i + 1, n))
        out[n] = hashlib.sha256(sub.encode()).hexdigest()[:16]
    return out, D

ATTENDU = {21: ("e613ddb6f64aea2c", "ce0b2b30ebd193c3"),
           26: ("7c6217fde5bca5ef", "79b4370aab04545e"),
           27: ("3833f482fccf5e8b", "d8a9b900beee6268"),
           31: ("ea20c20c54a15ee8", "2c0443a428168082"),
           38: ("267c21841473c225", "8c38f54ffdc284fb")}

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

def run12(negation_aware):
    out = []
    out.append(f"=== passe 12, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {len(ALL)} (38 inchangées + K Piaget 1936) ; axes complets: {len(AXES)} ; OBJET : l'élargissement manquant ajouté comme unité K")
    fp, D = fingerprints(negation_aware)
    out.append("\n— I. continuité de l'instrument (rejeu au caractère près des passes 01-11) —")
    for n in (21, 26, 27, 31, 38):
        e = ATTENDU[n][0] if negation_aware else ATTENDU[n][1]
        ok = "OK" if fp[n] == e else "ÉCART"
        out.append(f"  empreinte sha256[:16] sous-matrice {n} : {fp[n]} (attendu {e}) {ok}")
    out.append(f"  nouvelle empreinte matrice 39 (avec K) : {fp[39]}")
    pts = build_pts(negation_aware)
    m = metrics(pts)
    iK = m["idxK"][0]
    iF = i_of(pts, "La perception de l'IA")
    iG = i_of(pts, "La grille du guichet")
    iM = i_of(pts, "Le marché (World")
    iC = [i for i, p in enumerate(pts) if p["bloc"] == "C"]
    cC = centroid([pts[i]["v"] for i in iC])
    out.append(f"\n— II. baseline 39 unités (n_perm={N_PERM}, graine {SEED}) —")
    out.append(f"  d(pôles A-D+I vs E+G) {m['d_poles']:.3f} ; d(pôles +J) {m['d_polesJ']:.3f} ; d(pôles +K) {m['d_polesK']:.3f} ; LOO min {m['loo_min']:.3f} (retrait de K : {m['loo_K']:.3f})")
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; r année-projection {m['r_all']:+.3f} sur 39 ; r sur les 30 définitions+racines+K {m['r_defs']:+.3f} ; p années {m['p_year']:.5f}")
    out.append(f"\n— III. l'unité K (Piaget 1936) —")
    out.append(f"  comptages bruts dokimasiés : {raw_counts(pts[iK]['txt'], True)} ; naïfs : {raw_counts(pts[iK]['txt'], False)}")
    out.append(f"  d(K, centre définitions) {cos_d(pts[iK]['v'], m['c_def']):.3f} ; d(K, centre exigences) {cos_d(pts[iK]['v'], m['c_exi']):.3f}")
    out.append(f"  d(K, lecture déclarée F) {D[iK][iF]:.3f} ; d(K, grille du guichet) {D[iK][iG]:.3f} ; d(K, marché 2025) {D[iK][iM]:.3f} ; d(K, centre bloc C élargissements) {cos_d(pts[iK]['v'], cC):.3f}")
    out.append(f"  projection de K sur l'axe brute-exigée : {m['prs'][iK]:+.3f} (année 1936)")
    out.append(f"\n— IV. la lecture déclarée F et la grille —")
    out.append(f"  proj F {m['prs'][iF]:+.3f} ; d(F, grille) {D[iF][iG]:.3f} ; d(F, c_def) {cos_d(pts[iF]['v'], m['c_def']):.3f} ; d(F, c_exi) {cos_d(pts[iF]['v'], m['c_exi']):.3f} ; d(F, K) {D[iF][iK]:.3f}")
    out.append(f"\n— V. projections extrêmes sur l'axe (39 unités) —")
    order = sorted(range(len(pts)), key=lambda i: m["prs"][i])
    for i in order[:3] + order[-3:]:
        out.append(f"  {pts[i]['src'][:60]} ({pts[i]['year']}) : {m['prs'][i]:+.3f}")
    out.append(f"\n— VI. verdict d'apoptose (critères déclarés avant exécution : p étiquettes < 0,05 ET p années < 0,05 ET d(pôles) > 0,300 ET LOO min > 0,300 ET d(pôles+K) > 0,300) —")
    ok = (m["p_lab"] < 0.05) and (m["p_year"] < 0.05) and (m["d_poles"] > 0.300) and (m["loo_min"] > 0.300) and (m["d_polesK"] > 0.300)
    out.append(f"  p étiquettes {m['p_lab']:.5f} ; p années {m['p_year']:.5f} ; d(pôles) {m['d_poles']:.3f} ; LOO min {m['loo_min']:.3f} ; d(pôles+K) {m['d_polesK']:.3f}")
    out.append(f"  -> {'SÉPARE : la clause d’apoptose n’est pas déclenchée, le programme vit' if ok else 'NE SÉPARE PLUS : avoué en pleine lumière, la part de construction de l’instrument est rendue'}")
    return "\n".join(out), fp

txt_a, fp_a = run12(True)
txt_s, fp_s = run12(False)
print(txt_a)
print()
print(txt_s)
print()
print("empreintes dok :", fp_a)
print("empreintes naïf :", fp_s)
print("la session ne décrète rien : elle mesure des distances entre résumés déclarés de textes publics, avec une unité de plus. Lecture déclarée, jamais verdict.")
