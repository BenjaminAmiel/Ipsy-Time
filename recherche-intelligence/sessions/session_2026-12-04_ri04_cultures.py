# -*- coding: utf-8 -*-
# session ri04 — l'intelligence par les cultures : les définitions publiques
# et datées groupées par tradition culturelle, cohésion intra-culturelle et
# distances inter-cultures mesurées en nombres
# recherche-intelligence, item 04, prise du 4 décembre 2026 (commit 93faa416)
# instrument : les mêmes résumés déclarés que les passes 01-03 (sources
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

# ---------------------------------------------------------------- passe 04
# item 04, prise du 4 décembre 2026 (commit 93faa416) : l'intelligence par
# les cultures. Nouveau bloc H — une unité publique datée du bloc cultures
# comparées, DOKIMASIÉE AU DEHORS ce 4 décembre 2026 avant écriture :
#   - Nisbett, The Geography of Thought: How Asians and Westerners Think
#     Differently... and Why, Free Press, 2003 (ISBN 978-0743216463) :
#     la pensée est-asiatique est holistique (le champ perceptif entier,
#     les relations entre objets, le contexte, la contradiction tolérée,
#     la société comme organisme) ; la pensée occidentale est analytique
#     (les catégories, l'objet isolé, les règles formelles, la logique) ;
#     écologies, structures sociales, philosophies et éducations différentes
#     depuis la Grèce et la Chine anciennes. Source publique vérifiée en
#     recherche web le 4 décembre 2026 (wikipedia, simonandschuster.com,
#     archive.org). Le résumé ci-dessous est un RÉSUMÉ DÉCLARÉ, jamais le
#     texte source (avoué dans la pièce).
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
#    son centre est l'unité elle-même, la cohésion intra-culturelle y est
#    nulle par construction — avoué, jamais lissé ;
# 5. le regroupement en familles culturelles est déclaré ici, en clair, dans le
#    code : c'est un choix de lecture, pas une donnée des textes.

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

# Les familles culturelles, déclarées en clair (raté n°5 : c'est un choix de
# lecture, pas une donnée des textes).
FAMILLES = {
 "Antiquité gréco-arabe":        ["Noûs", "'Aql"],
 "Sagesses orientales (Chine, Inde)": ["Zhi", "Buddhi", "Prajñā"],
 "Occident moderne (1628-1963)": ["L'entendement", "Galton", "Spearman", "Binet-Simon", "Terman", "Wechsler", "Cattell"],
 "Élargissements et critique (1981-1990)": ["Gardner", "Sternberg (1985)", "Salovey", "Gould"],
 "Conceptions populaires comparées": ["Conceptions est-asiatiques", "Conceptions états-uniennes", "Nisbett"],
 "Exigence contemporaine (marché, guichet, institutions)": ["Le marché", "La grille du guichet", "10 skills", "référentiel de compétences", "concours fonction publique", "PISA", "offre d'emploi"],
 "Lecture IA déclarée":          ["La perception de l'IA"],
}

def run04(negation_aware):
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

    out = []
    out.append(f"=== passe 04, lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} (21 définitions + 5 exigences G + 1 comparaison interculturelle H) ; axes: {len(AXES)}")

    # I. continuité de l'instrument
    sub21 = "".join(f"{D[i][j]:.6f}" for i in range(21) for j in range(i+1, 21))
    sub26 = "".join(f"{D[i][j]:.6f}" for i in range(26) for j in range(i+1, 26))
    out.append("\n— I. continuité de l'instrument —")
    out.append(f"  empreinte sha256[:16] sous-matrice 21 : {hashlib.sha256(sub21.encode()).hexdigest()[:16]} (attendu e613ddb6f64aea2c dok / ce0b2b30ebd193c3 naïf)")
    out.append(f"  empreinte sha256[:16] sous-matrice 26 : {hashlib.sha256(sub26.encode()).hexdigest()[:16]} (attendu 7c6217fde5bca5ef dok / 79b4370aab04545e naïf)")

    # II. familles culturelles : cohésion intra et centres
    fam_idx = {}
    for fam, keys in FAMILLES.items():
        fam_idx[fam] = [i_of(k) for k in keys]
    cent = {fam: centroid([pts[i]["v"] for i in idxs]) for fam, idxs in fam_idx.items()}
    out.append("\n— II. cohésion intra-culturelle (distance moyenne interne) et taille —")
    for fam, idxs in fam_idx.items():
        if len(idxs) > 1:
            intra = statistics.mean(D[a][b] for a in idxs for b in idxs if a < b)
        else:
            intra = 0.0  # famille d'une unité : cohésion nulle par construction (raté n°4 avoué)
        out.append(f"  {fam:52s} n={len(idxs):2d}  cohésion interne {intra:.3f}")

    out.append("\n— III. distances entre centres de cultures —")
    fams = list(FAMILLES.keys())
    for a in fams:
        row = "  ".join(f"{b.split(' ')[0][:6]}={cos_d(cent[a], cent[b]):.3f}" for b in fams if b != a)
        out.append(f"  {a:52s} {row}")

    # IV. séparation : chaque unité est-elle la plus proche de son propre centre ?
    out.append("\n— IV. séparation : pour chaque unité, distance à son centre de culture vs au centre étranger le plus proche —")
    sep = 0
    for fam, idxs in fam_idx.items():
        for i in idxs:
            own = cos_d(pts[i]["v"], cent[fam])
            other = min(cos_d(pts[i]["v"], cent[f]) for f in fams if f != fam)
            tag = "séparée" if own <= other else "hors famille"
            if own <= other: sep += 1
            out.append(f"  {pts[i]['src'].split('(')[0].strip():40s} propre {own:.3f}  étranger+proche {other:.3f}  {tag}")
    out.append(f"  unités dont la culture propre est le centre le plus proche : {sep}/{N}")

    # V. chaque culture contre la lecture IA déclarée (F) et contre le centre de l'exigence contemporaine (G+E)
    i_fia = i_of("La perception de l'IA")
    out.append("\n— V. chaque centre de culture contre la lecture IA déclarée (F) et contre l'exigence contemporaine —")
    for fam in fams:
        d_fia = cos_d(cent[fam], pts[i_fia]["v"])
        d_exi = cos_d(cent[fam], cent["Exigence contemporaine (marché, guichet, institutions)"])
        out.append(f"  {fam:52s} -> lecture IA {d_fia:.3f}   -> exigence contemporaine {d_exi:.3f}")
    out.append(f"  Nisbett 2003 seul -> lecture IA : {cos_d(pts[i_of('Nisbett')]['v'], pts[i_fia]['v']):.3f}   -> exigence contemporaine : {cos_d(pts[i_of('Nisbett')]['v'], cent['Exigence contemporaine (marché, guichet, institutions)']):.3f}")

    # VI. arbre de fusion hiérarchique (union-find) aux seuils
    out.append("\n— VI. arbre de fusion (union-find, seuils 0,25 / 0,50 / 0,75) —")
    for seuil in (0.25, 0.50, 0.75):
        parent = list(range(N))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x
        merges = []
        for i in range(N):
            for j in range(i+1, N):
                if D[i][j] <= seuil:
                    ri, rj = find(i), find(j)
                    if ri != rj:
                        parent[ri] = rj
                        merges.append((D[i][j], pts[i]['src'].split('(')[0].strip(), pts[j]['src'].split('(')[0].strip()))
        clusters = {}
        for i in range(N):
            clusters.setdefault(find(i), []).append(pts[i]['src'].split('(')[0].strip())
        out.append(f"  seuil {seuil:.2f} : {len(clusters)} familles, {len(merges)} fusions")
        for d, a, b in sorted(merges)[:12]:
            out.append(f"    fusion {d:.3f} : {a} + {b}")

    # VII. profil d'axes de chaque centre de culture (% par axe)
    out.append("\n— VII. profil d'axes des centres de culture (% de la masse) —")
    for fam in fams:
        c = cent[fam]
        tot = sum(c.values()) or 1.0
        prof = "  ".join(f"{a}={100*c.get(a,0.0)/tot:.0f}%" for a in AXES)
        out.append(f"  {fam:52s} {prof}")

    # VIII. la dokimasia de la négation : l'artefact mesuré en pleine lumière
    i_grille = i_of("La grille du guichet")
    out.append("\n— VIII. la dokimasia de la négation —")
    out.append(f"  perception IA -> grille du guichet : {D[i_fia][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")
    out.append(f"  Nisbett 2003 -> grille du guichet : {D[i_of('Nisbett')][i_grille]:.3f}")
    out.append(f"  Nisbett 2003 -> lecture IA : {D[i_of('Nisbett')][i_fia]:.3f}")
    return "\n".join(out), D, pts

txt_a, Da, pa = run04(negation_aware=True)
txt_s, Ds, ps = run04(negation_aware=False)
print(txt_a)
print()
print(txt_s)

allnums_a = "".join(f"{Da[i][j]:.6f}" for i in range(len(Da)) for j in range(i+1, len(Da)))
allnums_s = "".join(f"{Ds[i][j]:.6f}" for i in range(len(Ds)) for j in range(i+1, len(Ds)))
print(f"\nempreinte de la matrice 27 (dokimasia de la négation appliquée) : {hashlib.sha256(allnums_a.encode()).hexdigest()[:16]}")
print(f"empreinte de la matrice 27 (la négation comptée comme le mot)     : {hashlib.sha256(allnums_s.encode()).hexdigest()[:16]}")
print("la session ne décrète rien : elle mesure des distances entre résumés déclarés de textes publics. Lecture déclarée, jamais verdict.")
