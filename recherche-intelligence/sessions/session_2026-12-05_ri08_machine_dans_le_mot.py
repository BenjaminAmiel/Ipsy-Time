# -*- coding: utf-8 -*-
# session ri08 — la machine dans le mot : ce que les définitions publiques et
# datées disent de l'intelligence non humaine (dieu, animal, machine, IA),
# où se situe la lecture déclarée de l'instance dans cette histoire, et ce que
# l'exigence contemporaine réserve à la machine.
# recherche-intelligence, item 08, pris le 5 décembre 2026 (commit de prise
# dédié f543b9a3) ; la queue était ouverte, l'item né des objets de la charte
# même (la perception de l'IA en lecture déclarée confrontée à la place que
# chaque époque réservait à la machine).
# instrument : les mêmes vingt-sept résumés déclarés que les passes 01-07
# (sources publiques et datées), vectorisés sur les mêmes dix axes à mots-clés
# publics, distance 1 - cosinus ; PLUS quatre unités I nouvelles dokimasiées
# au dehors ce jour (Descartes 1637, La Mettrie 1748, Turing 1950, Searle
# 1980) ; PLUS un comptage déclaré des mentions de l'artefact et du non-humain
# dans chaque résumé déclaré, la dokimasia de la négation appliquée d'emblée.
# La session ne décrète rien : elle mesure des distances et des comptages entre
# résumés déclarés de textes publics. Lecture déclarée, jamais verdict.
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
# Les résumés déclarés sont ceux des passes 01-07, inchangés (non-retouchage).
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
# 2026 (passe 08), résumés déclarés de sources publiques et datées :
# Descartes, Discours de la méthode, Ve partie (1637) : les animaux sont des
# machines, l'âme réservée à l'homme (lettre à Newcastle, 23 novembre 1646) ;
# La Mettrie, L'Homme machine (édition 1748, première publication 1747) :
# l'homme lui-même machine ; Turing, Computing Machinery and Intelligence,
# Mind LIX n°236, octobre 1950, p. 433-460, doi:10.1093/mind/LIX.236.433 :
# « Can machines think? », jeu de l'imitation, objection théologique rapportée ;
# Searle, Minds, Brains, and Programs, Behavioral and Brain Sciences 3, 1980,
# p. 417-457 : la chambre chinoise, syntaxe sans sémantique.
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

# Comptage déclaré de la machine et du non-humain (passe 08). Listes finies,
# publiques dans ce code. Le comptage se fait aux frontières de mot (regex
# \b) sur le texte normalisé — PAS en sous-chaîne comme les dix axes
# historiques (raté avoué n°14) : « ia » isolé ne doit pas lire « dialogue ».
ARTEFACT_KWS = ["machine", "machines", "automate", "automates", "automatique",
 "automatiques", "ordinateur", "ordinateurs", "robot", "robots", "artificiel",
 "artificielle", "intelligence artificielle", "ia", "mécanique", "mecanique",
 "programme", "calcul", "calculs", "calculatrice", "numérique", "numerique",
 "digital", "technologie", "technologique"]
NONHUMAIN_KWS = ["animal", "animaux", "bête", "bete", "bêtes", "betes", "dieu",
 "divin", "divine", "âme immortelle", "ame immortelle", "surnaturel"]
ARTEFACT_KWS = [norm(k) for k in ARTEFACT_KWS]
NONHUMAIN_KWS = [norm(k) for k in NONHUMAIN_KWS]

# Ratés / limites d'instrument avoués dans le code même :
# 1. la liste de mots-clés est finie : un mot hors liste est invisible au
#    comptage — l'instrument établit la présence, jamais l'absence (garde) ;
# 2. la fenêtre de négation s'arrête à la ponctuation : une négation peut
#    nier au-delà de la clause si la ponctuation manque — mesure rendue telle,
#    jamais lissée ;
# 3. les résumés vectorisés sont déclarés, pas les textes sources : la distance
#    mesurée est une distance entre résumés déclarés de textes publics ;
# 4. la famille « comparaison interculturelle » n'a qu'une unité (Nisbett 2003) ;
# 5. l'appartenance aux pôles est un choix déclaré — blocs A-D et I (22 unités)
#    forment le pôle « définition », les blocs E+G (7 unités) le pôle
#    « exigence » ; F (lecture IA) et H hors des pôles, sinon l'axe serait
#    circulaire ;
# 6. la projection signée est une coordonnée, jamais un classement des
#    personnes ni des cultures — la garde du mot tient ;
# 7. l'axe brute-exigée est construit sur les centroïdes de pôles, pas sur ACP ;
# 8. le temps suit le calendrier grégorien déclaré ;
# 9-13. hérités de la passe 07 (plan normalisé, graine fixe, échangeabilité
#    supposée, ordre des ex-aequo, distance F-trajectoire nulle par
#    construction) ;
# 14. NOUVEAU (passe 08) : le comptage machine se fait aux frontières de mot
#    (regex \b), pas en sous-chaîne comme les dix axes historiques dont la
#    continuité d'empreinte est ainsi préservée — deux régimes de comptage
#    déclarés, jamais mélangés ;
# 15. NOUVEAU (passe 08) : la liste machine est finie et française : un texte
#    anglais ou chinois nommant la machine autrement est invisible ici —
#    l'instrument établit la présence, jamais l'absence ;
# 16. NOUVEAU (passe 08) : le score machine est un comptage brut de mentions,
#    pas une mesure de « pensée machine » : la présence du mot machine dans un
#    résumé ne dit pas si la source ouvre ou ferme la machine à l'intelligence ;
# 17. NOUVEAU (passe 08) : le test de permutation sur r(année, score machine)
#    permute les années, pas les scores : c'est le modèle déclaré de « aucun
#    lien temporel », pas une affirmation sur les époques réelles.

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

def count_kw(t, kws, spans):
    """Comptage aux frontières de mot (raté n°14 déclaré)."""
    n = 0
    for kw in kws:
        for m in re.finditer(r"\b" + re.escape(kw) + r"\b", t):
            if spans and in_span(m.start(), spans):
                pass
            else:
                n += 1
    return n

def machine_counts(text, negation_aware=True):
    t = norm(text)
    spans = negation_spans(t) if negation_aware else []
    na = count_kw(t, ARTEFACT_KWS, spans if negation_aware else [])
    nn = count_kw(t, NONHUMAIN_KWS, spans if negation_aware else [])
    return na, nn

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

def run08(negation_aware, seed=20261205, n_perm=10000):
    pts = [{"bloc": b, "year": y, "trad": tr, "src": s, "v": vec(txt, negation_aware),
            "txt": txt} for b, y, tr, s, txt in DEFS + G_DEFS + H_DEFS + I_DEFS]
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
    out.append(f"=== passe 08, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences G + 1 H + 4 unités I machine + 1 lecture IA F) ; axes: {len(AXES)} ; OBJET : la machine dans le mot")

    # I. continuité de l'instrument (rejeu au caractère près des passes 01-07)
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    sub27 = "".join(f"{D[i][j]:.6f}" for i in range(27) for j in range(i+1, 27))
    sub31 = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1, N))
    out.append("\n— I. continuité de l'instrument —")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 27 : {hashlib.sha256(sub27.encode()).hexdigest()[:16]} (attendu 3833f482fccf5e8b dok / d8a9b900beee6268 naïf)")
    out.append(f"  empreinte sha256[:16] matrice {N} (nouvelle, déclarée) : {hashlib.sha256(sub31.encode()).hexdigest()[:16]}")

    # II. le comptage machine déclaré, unité par unité
    out.append("\n— II. le comptage machine (artefact / non-humain), frontières de mot (raté n°14) —")
    scores = {}
    for i, p in enumerate(pts):
        na, nn = machine_counts(p["txt"], negation_aware)
        scores[i] = na + nn
        out.append(f"  score machine {na + nn:>2} (artefact {na}, non-humain {nn})  {p['year']:>6}  bloc {p['bloc']}  {p['src']}")

    # III. le score machine contre le temps, et son test de permutation (raté n°17)
    years = [p["year"] for p in pts]
    sc = [scores[i] for i in range(N)]
    r_all = pearson(years, sc)
    defs_idx = [i for i, p in enumerate(pts) if p["bloc"] in ("A","B","C","D","I")]
    r_def = pearson([pts[i]["year"] for i in defs_idx], [scores[i] for i in defs_idx])
    rng = random.Random(seed)
    ge = 0
    for k in range(n_perm):
        perm = years[:]
        rng.shuffle(perm)
        rp = pearson(perm, sc)
        if abs(rp) >= abs(r_all): ge += 1
    pval = (ge + 1)/(n_perm + 1)
    out.append("\n— III. le score machine contre le temps —")
    out.append(f"  r(Pearson) année -> score machine, {N} unités : {r_all:+.3f}")
    out.append(f"  r(Pearson) année -> score machine, {len(defs_idx)} définitions seules (blocs A-D+I) : {r_def:+.3f}")
    out.append(f"  test de permutation des années, {n_perm} à graine {seed} : |r| >= observé {ge}/{n_perm}, p = {pval:.5f} (seuil 0,05 déclaré)")

    # IV. les blocs : qui nomme la machine
    out.append("\n— IV. moyennes de score machine par bloc —")
    for b in ["A","B","C","D","E","G","H","I","F"]:
        idx = [i for i, p in enumerate(pts) if p["bloc"] == b]
        if idx:
            m = statistics.mean(scores[i] for i in idx)
            out.append(f"  bloc {b} ({len(idx)} unités) : score machine moyen {m:.2f}")

    # V. la lecture déclarée F : nomme-t-elle la machine ? distances
    naF, nnF = machine_counts(pts[i_f]["txt"], negation_aware)
    vF_m = {}
    if naF: vF_m["artefact"] = 1 + math.log(1 + naF)
    if nnF: vF_m["nonhumain"] = 1 + math.log(1 + nnF)
    out.append("\n— V. la lecture déclarée de l'IA (F) face à la machine —")
    out.append(f"  score machine de F : artefact {naF}, non-humain {nnF} (la lecture déclarée ne nomme pas la machine, avoué)")
    out.append(f"  F -> grille du guichet : {D[i_f][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")
    out.append("  distances 10 axes de F aux unités I :")
    for i, p in enumerate(pts):
        if p["bloc"] == "I":
            out.append(f"    d(F, {p['src'][:60]}) = {D[i_f][i]:.3f}")
    # distances sur le seul plan machine (2 axes déclarés)
    def mvec(na, nn):
        v = {}
        if na: v["artefact"] = 1 + math.log(1 + na)
        if nn: v["nonhumain"] = 1 + math.log(1 + nn)
        return v
    for i, p in enumerate(pts):
        if p["bloc"] == "I":
            na, nn = machine_counts(p["txt"], negation_aware)
            out.append(f"    d_machine(F, {p['src'][:45]}) = {cos_d(vF_m, mvec(na, nn)):.3f}")

    # VI. les pôles et l'axe brute-exigée rejoué, bloc I projeté
    pole_def = [i for i, p in enumerate(pts) if p["bloc"] in ("A","B","C","D","I")]
    pole_exi = [i for i, p in enumerate(pts) if p["bloc"] in ("E","G")]
    c_def = centroid([pts[i]["v"] for i in pole_def])
    c_exi = centroid([pts[i]["v"] for i in pole_exi])
    d_poles = cos_d(c_def, c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x*x for x in delta.values())) or 1.0
    axis = {k: x/nrm for k, x in delta.items()}
    c_I = centroid([pts[i]["v"] for i in range(N) if pts[i]["bloc"] == "I"])
    out.append("\n— VI. pôles et axe brute-exigée (pôles déclarés élargis au bloc I, raté n°5) —")
    out.append(f"  pôle définition (A-D+I) : {len(pole_def)} unités ; pôle exigence (E+G) : {len(pole_exi)} ; d(pôles) : {d_poles:.3f}")
    out.append(f"  d(centroïde bloc I, centre définitions) : {cos_d(c_I, c_def):.3f} ; d(centroïde bloc I, centre exigence) : {cos_d(c_I, c_exi):.3f}")
    out.append("  projections des unités I sur l'axe brute-exigée :")
    for i, p in enumerate(pts):
        if p["bloc"] == "I":
            out.append(f"    {dot(unit(p['v']), axis):+.3f}  {p['year']}  {p['src'][:60]}")
    out.append(f"  projection de F : {dot(unit(pts[i_f]['v']), axis):+.3f} ; d(F, centre déf) {cos_d(pts[i_f]['v'], c_def):.3f} ; d(F, centre exigence) {cos_d(pts[i_f]['v'], c_exi):.3f}")

    # VII. l'instrument contre lui-même
    lex = " ".join(kw for kws in AXES.values() for kw in kws)
    lexm = " ".join(ARTEFACT_KWS + NONHUMAIN_KWS)
    out.append("\n— VII. l'instrument contre lui-même —")
    out.append(f"  d(lexique 10 axes lu AVEC négation, lu SANS) : {cos_d(vec(lex, True), vec(lex, False)):.3f}")
    na_l, nn_l = machine_counts(lexm, True)
    na_l2, nn_l2 = machine_counts(lexm, False)
    out.append(f"  lexique machine lu AVEC/SANS négation : artefact {na_l}/{na_l2}, non-humain {nn_l}/{nn_l2}, d = {cos_d(mvec(na_l, nn_l), mvec(na_l2, nn_l2)):.3f} (le lexique contient ses mots : il se voit, la négation ne l'atteint pas — aveugle à lui-même, avoué)")
    return "\n".join(out), sub31, r_all, pval

txt_a, sub31_a, r_a, p_a = run08(True)
txt_s, sub31_s, r_s, p_s = run08(False)
print(txt_a)
print()
print(txt_s)
print("\nempreinte sha256[:16] matrice 31 (dokimasia de la négation appliquée) :", hashlib.sha256(sub31_a.encode()).hexdigest()[:16])
print("empreinte sha256[:16] matrice 31 (la négation comptée comme le mot)     :", hashlib.sha256(sub31_s.encode()).hexdigest()[:16])
print("r(année, score machine) dok / naïf :", f"{r_a:+.3f} / {r_s:+.3f}", " p dok / naïf :", f"{p_a:.5f} / {p_s:.5f}")
print("la session ne décrète rien : elle mesure des distances et des comptages entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
