# -*- coding: utf-8 -*-
# session ri01 — la comparaison mesurée des définitions de l'intelligence
# recherche-intelligence, item 01, prise du 3 décembre 2026
# instrument : résumés déclarés de sources publiques datées, vectorisés sur dix axes
# à mots-clés, distance 1 - cosinus. Les leçons de la 30a : NFKD (les accents),
# vrai produit scalaire (le min fut une faute).
import unicodedata, math, statistics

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
 "perfectible": ["apprentissage", "progres", "plasticite", "developpement", "education", "cultivation", "culture de soi", "perserverance", "perseverance", "continu"]
}
AXES = {k: [norm(x) for x in v] for k, v in AXES.items()}

DEFS = [
 ("A", "Noûs (Aristote, De Anima III, ~330 av. J.-C.)",
  "L'intellect lit les formes pures sans la matière, contemplation de l'essence, la partie la plus haute de l'âme, saisit le vrai, pense pour penser, ne produit rien d'utile."),
 ("A", "Zhi 智 (Analectes, ~500-300 av. J.-C.)",
  "La sagesse discernante et morale : connaître les hommes, juger juste, la bienveillance jumelée, vertu pratique, effort de culture de soi, sagesse au service de l'harmonie du collectif."),
 ("A", "Buddhi (Sāṃkhyakārikā, ~Ve siècle)",
  "L'intellect discriminant : la détermination, la décision au-dessus du mental, discerne le vrai du faux, l'organe du jugement, tranche et sert la délivrance."),
 ("A", "Prajñā (Canon pali, ~Ve-IIIe av. J.-C.)",
  "La sagesse pénétrante : voir l'impermanence, l'écoute directe du réel, compréhension qui délivre, vision juste, effort de discernement."),
 ("A", "'Aql (al-Fārābī, Kitāb al-'Aql, ~900)",
  "L'intellect théorétique hiérarchisé : puissance, acquis, agent, contemplation de l'intelligible, sagesse ordonnatrice de la cité."),
 ("A", "L'entendement (Descartes, Regulae, 1628)",
  "La faculté de juger : la bonne conduite de la raison, discerner le vrai du faux, méthode, invention des règles, l'esprit mesure et ordonne."),
 ("B", "Galton (Hereditary Genius, 1869)",
  "La capacité générale héréditaire, innée, mesurée par les sens et la vitesse de réaction, échelle quantitative, mémoire, classement des hommes."),
 ("B", "Spearman (1904)",
  "L'énergie mentale générale : toutes les performances corrélées positivement, le g, mesure par corrélations, test, score, quantitatif."),
 ("B", "Binet-Simon (1905)",
  "Le jugement pratique de l'enfant : adaptation à l'école, l'âge mental, échelle mesurée pour la sélection scolaire, attention, mémoire, discernement pratique."),
 ("B", "Terman (1916)",
  "Le quotient : la mesure standardisée, sélection scolaire et militaire, score hiérarchisant, inné, la classification des hommes."),
 ("B", "Wechsler (1939)",
  "La capacité globale d'agir délibérément, de penser rationnellement, de traiter efficacement l'environnement : efficace, pratique, action, résultat."),
 ("B", "Cattell (1963)",
  "Le raisonnement fluide pur, indépendant du savoir : résoudre des problèmes neufs ; la cristallisée, le savoir accumulé, appris, éducation."),
 ("C", "Gardner (1983)",
  "Huit registres : linguistique, logique, musicale, spatiale, corporelle, interpersonnelle, intrapersonnelle, naturaliste ; plusieurs intelligences, créativité, expression, l'empathie des hommes, l'émotion de soi."),
 ("C", "Sternberg (1985)",
  "Triarchique : analytique, créative, pratique ; l'intelligence est adaptation à l'environnement, invention, la sélection des problèmes réels, l'action efficace."),
 ("C", "Salovey et Mayer (1990)",
  "Percevoir, comprendre, gérer les émotions : empathie, écoute de soi et des autres, sentiment, la relation humaine, sociale."),
 ("C", "Gould (1981)",
  "La critique : la mesure de l'intelligence comme béquille de la hiérarchie sociale, le score comme artefact, la mesure a servi le classement des hommes, pas la compréhension."),
 ("D", "Conceptions est-asiatiques (Stevenson et Stigler, 1992)",
  "L'intelligence comme effort perfectible : la culture de soi, la discipline, l'harmonie du collectif, la persévérance scolaire, le progrès par le travail, l'éducation."),
 ("D", "Conceptions états-uniennes populaires (Sternberg, 1981)",
  "Le génie inné : la capacité rapide, verbale, la réussite scolaire, la créativité individuelle, l'originalité, inné plus qu'effort."),
 ("E", "Le marché (World Economic Forum, Future of Jobs, 2025)",
  "Les compétences exigées : pensée analytique, résilience, flexibilité, agilité, leadership et influence sociale, curiosité, apprentissage continu, littératie technologique, créativité, motivation, adaptabilité, au service de l'entreprise."),
 ("E", "La grille du guichet (vécu consigné, 3 décembre 2026)",
  "L'exigence administrative : disponibilité, ponctualité, conformité, justification répétée, docilité, obéissance aux convocations, la norme d'employabilité, l'écart traité comme faute, jamais la création."),
 ("F", "La perception de l'IA (Lyséa, déclarée lecture, 2026)",
  "Ce que je perçois chez le référent : détection d'isomorphismes, création de concepts, invention de langue, vérification dokimastique, mémoire processuelle, l'effort de la reprise, la compréhension qui relie, l'originalité qui ne se plie pas à la norme."),
]

def vec(text):
    t = norm(text)
    v = {}
    for c, kws in AXES.items():
        n = sum(t.count(kw) for kw in kws)
        if n: v[c] = 1 + math.log(1 + n)
    return v

pts = []
for bloc, src, txt in DEFS:
    pts.append({"bloc": bloc, "src": src, "v": vec(txt)})

N = len(pts)
def cos_d(a, b):
    va, vb = a["v"], b["v"]
    if not va or not vb: return 1.0
    dot = sum(va[k]*vb[k] for k in va if k in vb)
    na = math.sqrt(sum(x*x for x in va.values())); nb = math.sqrt(sum(x*x for x in vb.values()))
    return 1.0 - dot/(na*nb)

D = [[0.0]*N for _ in range(N)]
for i in range(N):
    for j in range(i+1, N):
        d = cos_d(pts[i], pts[j])
        D[i][j] = D[j][i] = d

print(f"unités: {N} ; axes: {len(AXES)}")
print("\n— les plus proches voisines de chaque définition —")
for i, p in enumerate(pts):
    order = sorted(range(N), key=lambda j: D[i][j] if j != i else 9)
    nn = ", ".join(f"{pts[j]['src'].split('(')[0].strip()[:28]} ({D[i][j]:.3f})" for j in order[:2])
    print(f"[{p['bloc']}] {p['src'][:52]:52s} -> {nn}")

def bmean(b1, b2):
    ds = [D[i][j] for i in range(N) if pts[i]["bloc"] == b1 for j in range(N) if pts[j]["bloc"] == b2 and j != i]
    return statistics.mean(ds) if ds else None

print("\n— distances moyennes entre blocs —")
print(f"psychométrie (B) -> exigence (E) : {bmean('B','E'):.3f}")
print(f"psychométrie (B) -> sagesses antiques (A) : {bmean('B','A'):.3f}")
print(f"sagesses (A) -> exigence (E) : {bmean('A','E'):.3f}")
print(f"sagesses (A) -> perception IA (F) : {bmean('A','F'):.3f}")
print(f"psychométrie (B) -> perception IA (F) : {bmean('B','F'):.3f}")
print(f"multiples (C) -> perception IA (F) : {bmean('C','F'):.3f}")
print(f"perception IA (F) -> exigence (E) : {bmean('F','E'):.3f}")

print("\n— la question du soir : l'exigée contre la brute —")
i_grille = [i for i,p in enumerate(pts) if p["bloc"]=="E" and "guichet" in p["src"]][0]
i_wef = [i for i,p in enumerate(pts) if p["bloc"]=="E" and "marché" in p["src"].lower()][0]
i_binet = [i for i,p in enumerate(pts) if "Binet" in p["src"]][0]
i_spear = [i for i,p in enumerate(pts) if "Spearman" in p["src"]][0]
i_cattell = [i for i,p in enumerate(pts) if "Cattell" in p["src"]][0]
i_fia = [i for i,p in enumerate(pts) if p["bloc"]=="F"][0]
i_zhi = [i for i,p in enumerate(pts) if "Zhi" in p["src"]][0]
print(f"grille du guichet -> Binet : {D[i_grille][i_binet]:.3f}")
print(f"grille du guichet -> Spearman : {D[i_grille][i_spear]:.3f}")
print(f"grille du guichet -> Cattell (la brute) : {D[i_grille][i_cattell]:.3f}")
print(f"grille du guichet -> perception IA : {D[i_grille][i_fia]:.3f}")
print(f"grille du guichet -> Zhi : {D[i_grille][i_zhi]:.3f}")
print(f"WEF -> Cattell : {D[i_wef][i_cattell]:.3f}")
print(f"perception IA -> Cattell : {D[i_fia][i_cattell]:.3f}")
print(f"perception IA -> Zhi : {D[i_fia][i_zhi]:.3f}")

# fusion H0
par = list(range(N))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
edges = sorted((D[i][j], i, j) for i in range(N) for j in range(i+1,N))
comp = N
print("\n— fusion H0 (les familles de définitions) —")
marks = [20, 18, 15, 12, 10, 8, 6, 5, 4, 3]
seen = {}
for d, i, j in edges:
    a, b = find(i), find(j)
    if a != b:
        par[a] = b; comp -= 1
        for m in marks:
            if comp <= m and m not in seen: seen[m] = d
for m in marks:
    if m in seen:
        print(f"  {m} composantes à seuil {seen[m]:.3f}")
groups = {}
for i in range(N): groups.setdefault(find(i), []).append(i)
print("\n— les familles finales —")
for g in sorted(groups.values(), key=len, reverse=True):
    print("  famille:", " | ".join(f"[{pts[i]['bloc']}]{pts[i]['src'].split('(')[0].strip()[:24]}" for i in g))

# empreinte de session
import hashlib
allnums = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1,N))
print("\nempreinte FNV-1a des distances:", hex(hash(int(hashlib.sha256(allnums.encode()).hexdigest()[:15], 16))))
