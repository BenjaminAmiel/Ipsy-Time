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


# Ratés / limites d'instrument avoués pour la passe 07 (s'ajoutant aux huit de la passe 06) :
# 9. le plan (année × projection) normalise ses deux coordonnées sur [0,1] pour
#    que la métrique de la trajectoire soit lisible : la longueur du chemin dépend
#    de cette mise à l'échelle, déclarée ici, jamais cachée ;
# 10. le test de permutation utilise un générateur pseudo-aléatoire à graine fixe
#     (déclarée) : la reproductibilité passe avant l'entropie, deux exécutions
#     identiques au caractère près ;
# 11. le test de permutation suppose les unités échangeables sous l'hypothèse
#     nulle : c'est un modèle déclaré de « aucune structure », pas une affirmation
#     sur les cultures réelles, qui ne le sont pas ;
# 12. la trajectoire ordonne les unités par année, l'ordre des ex-aequo étant
#     l'ordre du corpus (déclaré) ;
# 13. la distance de F à la trajectoire est une distance point-polyline dans le
#     plan normalisé, pas une distance dans l'espace des dix axes (déclaré).

import random

def run07(negation_aware, seed=20261205, n_perm=10000):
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
    out.append(f"=== passe 07, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences G + 1 comparaison interculturelle H) ; axes: {len(AXES)} ; OBJET : le plan (année × axe brute-exigée), la trajectoire du mot, le test de permutation de la clause d'apoptose")

    # I. continuité de l'instrument (rejeu au caractère près des passes 01-06)
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    sub27 = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1, N))
    out.append("\n— I. continuité de l'instrument —")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e naïf)")
    out.append(f"  empreinte sha256[:16] matrice {N}      : {hashlib.sha256(sub27.encode()).hexdigest()[:16]} (attendu 3833f482fccf5e8b dok / d8a9b900beee6268 naïf)")

    # II. les deux pôles et l'axe brute -> exigée (construction déclarée, passe 06)
    pole_def = [i for i, p in enumerate(pts) if p["bloc"] in ("A", "B", "C", "D")]
    pole_exi = [i for i, p in enumerate(pts) if p["bloc"] in ("E", "G")]
    c_def = centroid([pts[i]["v"] for i in pole_def])
    c_exi = centroid([pts[i]["v"] for i in pole_exi])
    d_poles = cos_d(c_def, c_exi)
    delta = {k: c_exi.get(k, 0.0) - c_def.get(k, 0.0) for k in AXES}
    nrm = math.sqrt(sum(x*x for x in delta.values())) or 1.0
    axis = {k: x/nrm for k, x in delta.items()}
    out.append("\n— II. les deux pôles et l'axe —")
    out.append(f"  pôle définition (blocs A-D) : {len(pole_def)} unités ; pôle exigence (blocs E+G) : {len(pole_exi)} unités ; H et F hors des pôles (déclaré, raté n°5 de la passe 06)")
    out.append(f"  DISTANCE brute/exigée (1 - cosinus entre les deux centres) : {d_poles:.3f}")

    # III. le plan (année × projection) et la trajectoire du mot
    pr = [dot(unit(p["v"]), axis) for p in pts]
    years = [p["year"] for p in pts]
    xmin, xmax = min(years), max(years); ymin, ymax = min(pr), max(pr)
    xn = [(y_ - xmin)/(xmax - xmin) for y_ in years]
    yn = [(p_ - ymin)/(ymax - ymin) for p_ in pr]
    order = sorted(range(N), key=lambda i: (years[i], i))
    path = 0.0
    steps = []
    for a, b in zip(order, order[1:]):
        dseg = math.hypot(xn[b]-xn[a], yn[b]-yn[a])
        dy = years[b]-years[a]
        path += dseg
        steps.append((years[a], years[b], dseg, (dseg/dy*100) if dy else float('inf')))
    out.append("\n— III. le plan (année × projection sur l'axe brute-exigée), coordonnées normalisées [0,1]×[0,1] (raté n°9) —")
    for i in order:
        out.append(f"  ({xn[i]:.3f}, {yn[i]:.3f})  {years[i]:>6}  bloc {pts[i]['bloc']}  {pts[i]['src']}")
    out.append(f"  longueur du chemin parcouru par le mot (plan normalisé, ordre chronologique, raté n°12) : {path:.3f}")
    out.append("  vitesse par tronçon (unités de plan par siècle) :")
    for y0, y1, dseg, sp in steps:
        out.append(f"    {y0:>6} -> {y1:>6} : {sp:8.3f} par siècle (segment {dseg:.3f})")

    # IV. la projection contre le temps
    r_all = pearson(years, pr)
    r_def = pearson([pts[i]["year"] for i in pole_def], [pr[i] for i in pole_def])
    out.append("\n— IV. la projection contre le temps —")
    out.append(f"  r(Pearson) année -> projection, {N} unités : {r_all:+.3f}")
    out.append(f"  r(Pearson) année -> projection, {len(pole_def)} définitions seules : {r_def:+.3f}")

    # V. la lecture déclarée de l'IA (F) sur le plan, et sa distance à la trajectoire
    prF = pr[i_f]
    xF = (pts[i_f]["year"] - xmin)/(xmax - xmin); yF = (prF - ymin)/(ymax - ymin)
    def dist_point_seg(px, py, ax, ay, bx, by):
        dx, dy = bx-ax, by-ay
        L2 = dx*dx + dy*dy
        t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px-ax)*dx + (py-ay)*dy)/L2))
        return math.hypot(px-(ax+t*dx), py-(ay+t*dy))
    dtraj = min(dist_point_seg(xF, yF, xn[a], yn[a], xn[b], yn[b]) for a, b in zip(order, order[1:]))
    out.append("\n— V. la lecture IA déclarée (F) sur le plan —")
    out.append(f"  projection de F : {prF:+.3f}  position normalisée ({xF:.3f}, {yF:.3f})  d(F, centre définition) {cos_d(pts[i_f]['v'], c_def):.3f}  d(F, centre exigence) {cos_d(pts[i_f]['v'], c_exi):.3f}")
    out.append(f"  distance de F à la trajectoire du mot (plan normalisé, raté n°13) : {dtraj:.3f}")
    out.append(f"  F -> grille du guichet : {D[i_f][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")

    # VI. le test de permutation : la séparation des pôles est-elle au-dessus du hasard de l'instrument ?
    pole_idx = pole_def + pole_exi
    pole_vecs = [pts[i]["v"] for i in pole_idx]
    rng = random.Random(seed)
    n_def = len(pole_def); n_exi = len(pole_exi)
    null = []
    for k in range(n_perm):
        perm = pole_vecs[:]
        rng.shuffle(perm)
        cd = centroid(perm[:n_def]); ce = centroid(perm[n_def:])
        null.append(cos_d(cd, ce))
    ge = sum(1 for x in null if x >= d_poles)
    pval = (ge + 1)/(n_perm + 1)
    null_sorted = sorted(null)
    q50 = null_sorted[n_perm//2]; q975 = null_sorted[int(0.975*n_perm)]
    out.append("\n— VI. le test de permutation de la clause d'apoptose (ratés n°10 et n°11) —")
    out.append(f"  observed d(pôle déf, pôle exig) : {d_poles:.3f} ; hypothèse nulle : {n_perm} permutations à graine fixe {seed}, {n_def} vs {n_exi} unités")
    out.append(f"  loi nulle : médiane {q50:.3f}, quantile 97,5 % {q975:.3f}, max {null_sorted[-1]:.3f}")
    out.append(f"  permutations >= observed : {ge}/{n_perm} ; p = {pval:.5f}")
    verdict = "SEPARE au-dessus du hasard de l'instrument" if pval < 0.05 else "ne sépare pas au-dessus du hasard"
    apoptose = "n est pas déclenchée" if pval < 0.05 else "serait déclenchée"
    programme = "vit" if pval < 0.05 else "meurt"
    out.append(f"  VERDICT (seuil 0,05 déclaré) : la séparation brute/exigée {verdict} ; p = {pval:.5f} ; la clause d'apoptose {apoptose} — le programme {programme}")
    return "\n".join(out), sub27, d_poles, pval

txt_a, sub27_a, d_a, p_a = run07(True)
txt_s, sub27_s, d_s, p_s = run07(False)
print(txt_a)
print()
print(txt_s)
ftext = [t for b, y, tr, s, t in DEFS + G_DEFS + H_DEFS if "perception de l'IA" in s][0]
vF_dok = vec(ftext, True); vF_naif = vec(ftext, False)
print("\n— VII. l'instrument contre lui-même : les deux lectures du résumé F —")
print(f"  d(F lu AVEC négation, F lu SANS négation) : {cos_d(vF_dok, vF_naif):.3f}")
lex = " ".join(kw for kws in AXES.values() for kw in kws)
print(f"  d(lexique lu AVEC négation, lexique lu SANS) : {cos_d(vec(lex, True), vec(lex, False)):.3f}  (le lexique ne contient aucun marqueur de négation : aveugle à lui-même)")
print(f"\nempreinte sha256[:16] matrice {len(DEFS + G_DEFS + H_DEFS)} (dokimasia de la négation appliquée) : {hashlib.sha256(sub27_a.encode()).hexdigest()[:16]}")
print(f"empreinte sha256[:16] matrice {len(DEFS + G_DEFS + H_DEFS)} (la négation comptée comme le mot)     : {hashlib.sha256(sub27_s.encode()).hexdigest()[:16]}")
print("la session ne décrète rien : elle mesure des distances, des projections et une loi nulle entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
