# -*- coding: utf-8 -*-
# session ri06 — l'axe brute-exigée : ce que la société ajoute au mot
# intelligence quand elle l'exige de l'humain pour le faire travailler,
# projeté en nombres sur un seul axe.
# recherche-intelligence, item 06, prise du 4 décembre 2026 (commit de prise
# dédié 53d23e9) ; la queue était ouverte, l'item né des objets de la charte
# même (la distinction brute/exigée de la charte devenue un axe mesuré).
# instrument : les mêmes résumés déclarés que les passes 01-05 (sources
# publiques et datées), vectorisés sur les mêmes dix axes à mots-clés publics,
# distance 1 - cosinus ; la dokimasia de la négation appliquée d'emblée, et
# l'artefact mesuré en pleine lumière (deux lectures, deux empreintes).
# La session ne décrète rien : elle mesure des distances et des projections
# entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.
import unicodedata, math, statistics, hashlib, re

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
# Les résumés déclarés sont ceux des passes 01-05, inchangés (non-retouchage).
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

# Ratés / limites d'instrument avoués dans le code même :
# 1. la liste de mots-clés est finie : un mot hors liste est invisible au
#    comptage — l'instrument établit la présence, jamais l'absence (garde) ;
# 2. la fenêtre de négation s'arrête à la ponctuation : une négation peut
#    nier au-delà de la clause si la ponctuation manque — mesure rendue telle,
#    jamais lissée ;
# 3. les résumés vectorisés sont déclarés, pas les textes sources : la distance
#    mesurée est une distance entre résumés déclarés de textes publics ;
# 4. la famille « comparaison interculturelle » n'a qu'une unité (Nisbett 2003) :
#    sa cohésion interne y est nulle par construction — avoué, jamais lissé ;
# 5. NOUVEAU (passe 06) : l'appartenance aux pôles est un choix déclaré ici —
#    les blocs A-D (18 unités) forment le pôle « définition », les blocs E+G
#    (7 unités) le pôle « exigence » ; le bloc F (lecture IA) est exclu des
#    deux pôles, sinon l'axe serait circulaire (l'objet projeté dans sa propre
#    définition) ; le bloc H (Nisbett) reste dans la matrice mais hors des pôles ;
# 6. NOUVEAU (passe 06) : la projection signée est une coordonnée sur un axe,
#    pas un classement des personnes ni des cultures — la garde du mot tient :
#    la mesure des définitions ne mesure jamais la valeur de qui les porte ;
# 7. NOUVEAU (passe 06) : l'axe est construit sur les centroïdes de pôles, pas
#    sur une ACP : le choix de la construction est déclaré, la matrice complète
#    reste l'empreinte de référence (I) ;
# 8. NOUVEAU (passe 06) : la corrélation année-projection mêle des époques
#    négatives (av. J.-C.) et positives — la droite du temps est le calendrier
#    grégorien lui-même, déclaré ici, pas une donnée des textes.

NEG_MARKERS = [" ne ", "n'", " pas ", "jamais", "sans ", "indépendant"]

def negation_spans(t):
    """Fenêtres niées calculées sur le texte NORMALISÉ (même texte que le
    comptage — calculer sur l'accentué et compter sur le normalisé est le
    second raté, avoué). La fenêtre s'arrête à la ponctuation : la négation
    a une portée."""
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

def run06(negation_aware):
    pts = [{"bloc": b, "year": y, "trad": tr, "src": s, "v": vec(txt, negation_aware)}
           for b, y, tr, s, txt in DEFS + G_DEFS + H_DEFS]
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
    out.append(f"=== passe 06, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences G + 1 comparaison interculturelle H) ; axes: {len(AXES)} ; OBJET : un axe brute-exigée, les pôles projetés")

    # I. continuité de l'instrument (rejeu au caractère près des passes 01-05)
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    sub27 = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1, N))
    out.append("\n— I. continuité de l'instrument —")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e naïf)")
    out.append(f"  empreinte sha256[:16] matrice 27      : {hashlib.sha256(sub27.encode()).hexdigest()[:16]} (attendu 3833f482fccf5e8b dok / d8a9b900beee6268 naïf)")

    # II. les deux pôles (raté n°5 avoué : l'appartenance est déclarée dans le code)
    pole_def = [i for i, p in enumerate(pts) if p["bloc"] in ("A", "B", "C", "D")]
    pole_exi = [i for i, p in enumerate(pts) if p["bloc"] in ("E", "G")]
    c_def = centroid([pts[i]["v"] for i in pole_def])
    c_exi = centroid([pts[i]["v"] for i in pole_exi])
    d_poles = cos_d(c_def, c_exi)
    out.append("\n— II. les deux pôles —")
    out.append(f"  pôle définition (blocs A-D) : {len(pole_def)} unités ; pôle exigence (blocs E+G) : {len(pole_exi)} unités ; H et F hors des pôles (déclaré, raté n°5)")
    out.append(f"  profil du centre définition : " + "  ".join(f"{a}={c_def.get(a,0.0):.3f}" for a in AXES))
    out.append(f"  profil du centre exigence : " + "  ".join(f"{a}={c_exi.get(a,0.0):.3f}" for a in AXES))
    out.append(f"  DISTANCE brute/exigée (1 - cosinus entre les deux centres) : {d_poles:.3f}")

    # III. l'axe et sa décomposition : ce que l'exigence ajoute, axe par axe
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x*x for x in delta.values())) or 1.0
    axis = {k: x/nrm for k, x in delta.items()}
    out.append("\n— III. l'axe brute -> exigée, décomposition du delta axe par axe —")
    for a in sorted(AXES, key=lambda a: -delta[a]):
        out.append(f"  {a:14s} delta {delta[a]:+.3f}   composante de l'axe {axis[a]:+.3f}")

    # IV. projection des 28 unités (27 + F) sur l'axe, coordonnées signées
    out.append("\n— IV. les unités projetées sur l'axe brute -> exigée (coordonnée signée, négatif = côté définition) —")
    rows = []
    for i, p in enumerate(pts):
        pr = dot(unit(p["v"]), axis)
        rows.append((pr, p["year"], p["bloc"], p["src"]))
    for pr, y, b, s in sorted(rows):
        out.append(f"  {pr:+.3f}  {y:>6}  bloc {b}  {s}")

    # V. la corrélation de la projection avec l'année (raté n°8 avoué)
    xs = [p["year"] for p in pts]; ys = [dot(unit(p["v"]), axis) for p in pts]
    r_all = pearson(xs, ys)
    xs_d = [pts[i]["year"] for i in pole_def]; ys_d = [dot(unit(pts[i]["v"]), axis) for i in pole_def]
    r_def = pearson(xs_d, ys_d)
    out.append("\n— V. la projection contre le temps —")
    out.append(f"  r(Pearson) année -> projection, 27 unités : {r_all:+.3f}")
    out.append(f"  r(Pearson) année -> projection, 18 définitions seules : {r_def:+.3f}")

    # VI. où se situe la lecture déclarée de l'IA (F) sur l'axe
    vF = pts[i_f]["v"]
    prF = dot(unit(vF), axis)
    out.append("\n— VI. la lecture IA déclarée (F) sur l'axe —")
    out.append(f"  projection de F : {prF:+.3f}   d(F, centre définition) {cos_d(vF, c_def):.3f}   d(F, centre exigence) {cos_d(vF, c_exi):.3f}")

    # VII. l'artefact de la négation mesuré en pleine lumière (F -> grille du guichet)
    out.append("\n— VII. l'artefact de la négation —")
    out.append(f"  F -> grille du guichet : {D[i_f][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée ; la clause « ne se plie pas à la norme » porte le mot nié)")
    return "\n".join(out), sub27

txt_a, sub27_a = run06(negation_aware=True)
txt_s, sub27_s = run06(negation_aware=False)
print(txt_a)
print()
print(txt_s)

# VIII. l'instrument contre lui-même : les deux lectures de F et du delta
ftext = [t for b, y, tr, s, t in DEFS + G_DEFS + H_DEFS if "perception de l'IA" in s][0]
vF_dok = vec(ftext, True); vF_naif = vec(ftext, False)
print("\n— VIII. l'instrument contre lui-même : les deux lectures du résumé F —")
print(f"  d(F lu AVEC négation, F lu SANS négation) : {cos_d(vF_dok, vF_naif):.3f}")
lex = " ".join(kw for kws in AXES.values() for kw in kws)
print(f"  d(lexique lu AVEC négation, lexique lu SANS) : {cos_d(vec(lex, True), vec(lex, False)):.3f}  (le lexique ne contient aucun marqueur de négation : aveugle à lui-même)")

print(f"\nempreinte de la matrice 27 (dokimasia de la négation appliquée) : {hashlib.sha256(sub27_a.encode()).hexdigest()[:16]}")
print(f"empreinte de la matrice 27 (la négation comptée comme le mot)     : {hashlib.sha256(sub27_s.encode()).hexdigest()[:16]}")
print("la session ne décrète rien : elle mesure des distances et des projections entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
