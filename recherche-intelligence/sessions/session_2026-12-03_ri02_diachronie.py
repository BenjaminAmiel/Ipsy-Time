# -*- coding: utf-8 -*-
# session ri02 — la dérive diachronique des définitions de l'intelligence
# recherche-intelligence, item 02, prise du 3 décembre 2026 (commit 8048a40c)
# instrument : les mêmes résumés déclarés que la passe 01 (sources publiques et
# datées), vectorisés sur les mêmes dix axes à mots-clés publics ci-dessous,
# distance 1 - cosinus. La dokimasia de la passe 01 est appliquée d'emblée :
# le comptage relit ses mots sous la négation, l'artefact de la négation est
# mesuré en pleine lumière (deux lectures, deux empreintes).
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

def run(negation_aware):
    pts = [{"bloc": b, "year": y, "trad": tr, "src": s, "v": vec(txt, negation_aware)}
           for b, y, tr, s, txt in DEFS]
    N = len(pts)
    D = [[0.0]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1, N):
            d = cos_d(pts[i]["v"], pts[j]["v"]); D[i][j] = D[j][i] = d
    idx = {p["src"].split("(")[0].strip(): i for i, p in enumerate(pts)}
    def i_of(key): return [i for i, p in enumerate(pts) if key in p["src"]][0]

    out = []
    out.append(f"=== lecture {'AVEC' if negation_aware else 'SANS'} dokimasia de la négation ===")
    out.append(f"unités: {N} ; axes: {len(AXES)}")
    out.append("\n— I. la chaîne hellénique-européenne : la dérive maillon par maillon —")
    chain_eu = ["Noûs", "L'entendement", "Galton", "Spearman", "Binet", "Terman", "Wechsler", "Cattell", "Le marché"]
    prev = None
    for key in chain_eu:
        i = i_of(key)
        p = pts[i]
        if prev is not None:
            d = D[prev][i]
            dy = (p["year"] - pts[prev]["year"]) / 100.0
            v = d/dy if dy > 0 else float("inf")
            out.append(f"  {pts[prev]['year']:+6d} -> {p['year']:+6d}  {key[:22]:22s} d={d:.3f}  siècles={dy:.1f}  dérive/siècle={v:.4f}")
        prev = i
    out.append("\n— II. la chaîne confucéenne : deux mille ans en un saut —")
    i_zhi, i_ss, i_wef = i_of("Zhi"), i_of("Conceptions est-asiatiques"), i_of("Le marché")
    out.append(f"  Zhi -> Stevenson-Stigler : {D[i_zhi][i_ss]:.3f} en {19.9:.1f} siècles (dérive {D[i_zhi][i_ss]/19.9:.4f}/siècle)")
    out.append(f"  Zhi -> marché 2025     : {D[i_zhi][i_wef]:.3f} en {24.3:.1f} siècles (dérive {D[i_zhi][i_wef]/24.3:.4f}/siècle)")
    out.append(f"  Stevenson-Stigler -> marché : {D[i_ss][i_wef]:.3f} en 0.3 siècle (dérive {D[i_ss][i_wef]/0.33:.3f}/siècle)")
    out.append("\n— III. la première apparition de chaque axe dans le temps —")
    for c in AXES:
        years = [p["year"] for p in pts if c in p["v"]]
        if years:
            first = min(years)
            who = [p["src"].split("(")[0].strip() for p in pts if c in p["v"] and p["year"] == first]
            out.append(f"  axe '{c}' : première occurrence en {first:+d} ({', '.join(who)})")
        else:
            out.append(f"  axe '{c}' : aucune occurrence")
    out.append("\n— IV. la masse de chaque axe par époque (part relative en %) —")
    blocs = ["A", "B", "C", "D", "E", "F"]
    bnames = {"A": "Antiquité-sagesses", "B": "psychométrie", "C": "élargissements-critique", "D": "cultures comparées", "E": "exigence", "F": "lecture IA"}
    cent = {b: centroid([p["v"] for p in pts if p["bloc"] == b]) for b in blocs}
    for c in AXES:
        row = "  ".join(f"{bnames[b]} {100*cent[b].get(c,0)/max(sum(cent[b].values()),1e-9):5.1f}" for b in blocs)
        out.append(f"  {c:12s} {row}")
    out.append("\n— V. la dérive des centres d'époque (distance cosinus des centroïdes) —")
    seq = ["A", "B", "C", "E"]
    for a, b in zip(seq, seq[1:]):
        out.append(f"  {bnames[a]} -> {bnames[b]} : {cos_d(cent[a], cent[b]):.3f}")
    out.append(f"  Antiquité-sagesses -> marché 2025 : {cos_d(cent['A'], cent['E']):.3f}")
    out.append(f"  psychométrie -> marché 2025      : {cos_d(cent['B'], cent['E']):.3f}")
    out.append(f"  lecture IA -> Antiquité-sagesses : {cos_d(cent['F'], cent['A']):.3f}")
    out.append(f"  lecture IA -> marché 2025        : {cos_d(cent['F'], cent['E']):.3f}")
    out.append(f"  lecture IA -> élargissements     : {cos_d(cent['F'], cent['C']):.3f}")
    out.append("\n— VI. la vitesse de dérive par fenêtre (bornes datées, moyenne des écarts intra-fenêtre) —")
    windows = [(-500, 1630, "Antiquité"), (1869, 1963, "psychométrie"), (1981, 1992, "élargissements-critique-cultures"), (2025, 2026, "exigence")]
    for lo, hi, name in windows:
        ws = [i for i, p in enumerate(pts) if lo <= p["year"] <= hi]
        ds = [D[i][j] for k, i in enumerate(ws) for j in ws[k+1:]]
        span = (hi - lo) / 100.0
        out.append(f"  {name:32s} {len(ws)} définitions, dérive moyenne {statistics.mean(ds) if ds else 0:.3f}, fenêtre {span:.1f} s., vitesse {statistics.mean(ds)/span if ds and span else 0:.3f}/siècle")
    out.append("\n— VII. la dokimasia de la négation : l'artefact mesuré en pleine lumière —")
    i_fia = i_of("La perception de l'IA")
    i_grille = i_of("La grille du guichet")
    out.append(f"  perception IA -> grille du guichet : {D[i_fia][i_grille]:.3f} ({'avec' if negation_aware else 'sans'} la négation comptée)")
    return "\n".join(out), D, pts

txt_a, Da, pa = run(negation_aware=True)
txt_s, Ds, ps = run(negation_aware=False)
print(txt_a)
print()
print(txt_s)

allnums_a = "".join(f"{Da[i][j]:.6f}" for i in range(len(Da)) for j in range(i+1, len(Da)))
allnums_s = "".join(f"{Ds[i][j]:.6f}" for i in range(len(Ds)) for j in range(i+1, len(Ds)))
fa = hashlib.sha256(allnums_a.encode()).hexdigest()[:16]
fs = hashlib.sha256(allnums_s.encode()).hexdigest()[:16]
print(f"\nempreinte de la matrice (dokimasia de la négation appliquée) : {fa}")
print(f"empreinte de la matrice (la négation comptée comme le mot)   : {fs}")
print("le raté avoué de la passe 01 est ici corrigé d'emblée : l'instrument relit la négation avant de compter.")
