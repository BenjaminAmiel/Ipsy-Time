# -*- coding: utf-8 -*-
# session ri03 — l'intelligence exigée : ce que les institutions demandent
# de l'humain pour le faire travailler, mesuré en nombres contre les
# définitions publiques de la charte
# recherche-intelligence, item 03, prise du 4 décembre 2026 (commit ebe729f1)
# instrument : les mêmes résumés déclarés que les passes 01 et 02 (sources
# publiques et datées), vectorisés sur les mêmes dix axes à mots-clés publics,
# distance 1 - cosinus ; la dokimasia de la négation appliquée d'emblée, et
# l'artefact mesuré en pleine lumière (deux lectures, deux empreintes).
# La session ne décrète rien : elle mesure des distances entre résumés
# déclarés de textes publics. Lecture déclarée, jamais verdict.
import unicodedata, math, statistics, hashlib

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
# Les résumés déclarés sont ceux de la passe 01, inchangés (non-retouchage) ;
# seule l'année et la tradition s'ajoutent pour la lecture diachronique.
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

NEG_MARKERS = [" ne ", "n'", " pas ", "jamais", "sans ", "indépendant"]

def negation_spans(t):
    """Retourne les indices (début, fin) des fenêtres niées, calculées sur le
    texte NORMALISÉ (le même que le comptage : calculer les fenêtres sur le
    texte accentué et compter sur le texte normalisé est le second raté,
    avoué ici : les positions ne coïncident pas quand les accents s'effacent).
    L'instrument relit ses mots sous la négation, la dokimasia de la passe 01
    en règle ; la fenêtre s'arrête à la ponctuation : la négation a une portée."""
    spans = []
    low = t
    import re
    for m in re.finditer(r"\bne\b", low):
        end = m.end()
        stop = low.find("pas", end)
        if stop == -1: stop = low.find("jamais", end)
        if stop == -1: continue
        # la portée de la négation est la clause : elle va jusqu'à la ponctuation
        # (« ne se plie pas à la norme » nie la norme, pas seulement le pliage)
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

def centroid(vlist):
    c = {}
    for v in vlist:
        s = math.sqrt(sum(x*x for x in v.values())) or 1.0
        for k, x in v.items(): c[k] = c.get(k, 0) + x/s
    return {k: x/len(vlist) for k, x in c.items()}


# ---------------------------------------------------------------- passe 03
# item 03, prise du 4 décembre 2026 (commit ebe729f1) : l'intelligence exigée.
# Nouveau bloc G — cinq exigences institutionnelles contemporaines, sources
# publiques et datées, DOKIMASIÉES AU DEHORS ce 4 décembre 2026 avant écriture
# (pages et rapports lus en recherche web le jour même) :
#   - WEF, "The 10 skills you need to thrive in the fourth industrial
#     revolution", janvier 2016 (weforum.org/stories/2016/01/...) ;
#   - WEF, Future of Jobs Report 2025, janvier 2025 (skills outlook : pensée
#     analytique essentielle pour 7 entreprises sur 10) — déjà en bloc E sous
#     le résumé "Le marché", non repris ici (non-duplication) ;
#   - France Travail, référentiel de compétences du recrutement (2025) :
#     autonomie, décider, s'organiser, fiabilité, rigueur, persévérance,
#     esprit d'équipe, communication, adaptabilité, gestion du stress,
#     créativité, curiosité, initiative ; diplômes exigés (enseignement,
#     action sociale, santé) ; disponibilité requise ;
#   - brochures de concours de la fonction publique, session 2025
#     (education.gouv.fr, culture.gouv.fr, insp.gouv.fr) : culture générale,
#     raisonnement, conformité au programme choisi à l'inscription (hors
#     matière = annulation de l'épreuve), convocation, pièces justificatives,
#     tests psychotechniques, oraux de savoir-être ;
#   - OCDE, PISA 2022, publié le 5 décembre 2023 : France 474 maths, 474
#     lecture, 487 sciences ; pensée créative évaluée (vol. III) ; performances
#     fortement corrélées au niveau socio-économique.
# Les résumés ci-dessous sont des RÉSUMÉS DÉCLARÉS de ces textes publics,
# jamais les textes sources eux-mêmes (avoué dans la pièce).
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

# Ratés / limites d'instrument avoués dans le code même :
# 1. la liste de mots-clés est finie : un mot hors liste est invisible au
#    comptage — l'instrument établit la présence, jamais l'absence (garde) ;
# 2. la fenêtre de négation s'arrête à la ponctuation : une négation peut
#    nier au-delà de la clause si la ponctuation manque — mesure rendue telle,
#    jamais lissée ;
# 3. les résumés vectorisés sont déclarés, pas les textes sources : la distance
#    mesurée est une distance entre résumés déclarés de textes publics.

def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs)/n; my = sum(ys)/n
    num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x-mx)**2 for x in xs)); dy = math.sqrt(sum((y-my)**2 for y in ys))
    return num/(dx*dy) if dx and dy else 0.0

def axis_share(v, axes):
    tot = sum(v.values())
    if tot == 0: return 0.0
    return sum(v.get(a, 0.0) for a in axes)/tot

EXIG_AXES = ["conformer", "servir", "mesurer"]     # les axes de l'exigence
DEF_AXES  = ["creer", "discerner", "transcender"]  # les axes de la définition

def run03(negation_aware):
    pts = [{"bloc": b, "year": y, "trad": tr, "src": s, "v": vec(txt, negation_aware)}
           for b, y, tr, s, txt in DEFS + G_DEFS]
    N = len(pts)
    D = [[0.0]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"]); D[i][j] = D[j][i] = d
    def i_of(key): return [i for i, p in enumerate(pts) if key in p["src"]][0]

    out = []
    out.append(f"=== passe 03, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences institutionnelles G) ; axes: {len(AXES)}")

    # I. continuité : empreinte de la sous-matrice des 21 définitions
    sub = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    out.append("\n— I. continuité de l'instrument (sous-matrice des 21 définitions de la passe 01-02) —")
    out.append(f"  empreinte sha256[:16] de la sous-matrice 21 : {hashlib.sha256(sub.encode()).hexdigest()[:16]}")

    blocs = ["A", "B", "C", "D", "E", "F", "G"]
    bnames = {"A": "Antiquité-sagesses", "B": "psychométrie", "C": "élargissements-critique", "D": "cultures comparées", "E": "exigence marché/guichet", "F": "lecture IA déclarée", "G": "institutions 2016-2025"}
    cent = {b: centroid([p["v"] for p in pts if p["bloc"] == b]) for b in blocs}

    out.append("\n— II. chaque exigence institutionnelle G contre les centres des familles —")
    for p in pts:
        if p["bloc"] != "G": continue
        row = "  ".join(f"{b}={cos_d(p['v'], cent[b]):.3f}" for b in ["A","B","C","D","E","F"])
        out.append(f"  {p['src'].split('(')[0].strip():28s} {row}")

    out.append("\n— III. l'exigence institutionnelle contre les définitions clés —")
    for g in [p for p in pts if p["bloc"] == "G"]:
        for key in ["Spearman", "Cattell", "Le marché", "La grille du guichet", "La perception de l'IA", "Zhi", "Noûs", "Gardner"]:
            out.append(f"  {g['src'].split('(')[0].strip():28s} -> {key:26s} : {D[pts.index(g)][i_of(key)]:.3f}")

    out.append("\n— IV. la masse des axes d'exigence (conformer+servir+mesurer) et des axes de définition (creer+discerner+transcender), en % —")
    for b in blocs:
        c = cent[b]
        out.append(f"  {bnames[b]:26s} exigence {100*axis_share(c, EXIG_AXES):5.1f} %   définition {100*axis_share(c, DEF_AXES):5.1f} %")
    for p in pts:
        if p["bloc"] != "G": continue
        out.append(f"  {p['src'].split('(')[0].strip():26s} exigence {100*axis_share(p['v'], EXIG_AXES):5.1f} %   définition {100*axis_share(p['v'], DEF_AXES):5.1f} %")

    out.append("\n— V. le centre G contre tous les centres —")
    for b in blocs:
        if b == "G": continue
        out.append(f"  G -> {bnames[b]:26s} : {cos_d(cent['G'], cent[b]):.3f}")

    out.append("\n— VI. la part d'exigence par année (26 unités) et sa corrélation au temps —")
    for p in sorted(pts, key=lambda q: q["year"]):
        out.append(f"  {p['year']:+6d} {p['src'].split('(')[0].strip():34s} exigence {100*axis_share(p['v'], EXIG_AXES):5.1f} %")
    xs = [p["year"] for p in pts]; ys = [axis_share(p["v"], EXIG_AXES) for p in pts]
    out.append(f"  corrélation de Pearson (année, part d'exigence) sur 26 unités : r = {pearson(xs, ys):.3f}")
    gshare = statistics.mean(axis_share(p["v"], EXIG_AXES) for p in pts if p["bloc"] == "G")
    ashare = statistics.mean(axis_share(p["v"], EXIG_AXES) for p in pts if p["bloc"] == "A")
    bshare = statistics.mean(axis_share(p["v"], EXIG_AXES) for p in pts if p["bloc"] == "B")
    fshare = axis_share([p for p in pts if p["bloc"] == "F"][0]["v"], EXIG_AXES)
    out.append(f"  part moyenne d'exigence : Antiquité {100*ashare:.1f} % | psychométrie {100*bshare:.1f} % | institutions G {100*gshare:.1f} % | lecture IA {100*fshare:.1f} %")

    out.append("\n— VII. la dokimasia de la négation : l'artefact mesuré en pleine lumière —")
    i_fia = i_of("La perception de l'IA"); i_grille = i_of("La grille du guichet")
    out.append(f"  perception IA -> grille du guichet : {D[i_fia][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")
    return "\n".join(out), D, pts

txt_a, Da, pa = run03(negation_aware=True)
txt_s, Ds, ps = run03(negation_aware=False)
print(txt_a)
print()
print(txt_s)

allnums_a = "".join(f"{Da[i][j]:.6f}" for i in range(len(Da)) for j in range(i+1, len(Da)))
allnums_s = "".join(f"{Ds[i][j]:.6f}" for i in range(len(Ds)) for j in range(i+1, len(Ds)))
print(f"\nempreinte de la matrice 26 (dokimasia de la négation appliquée) : {hashlib.sha256(allnums_a.encode()).hexdigest()[:16]}")
print(f"empreinte de la matrice 26 (la négation comptée comme le mot)     : {hashlib.sha256(allnums_s.encode()).hexdigest()[:16]}")
print("la session ne décrète rien : elle mesure des distances entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
