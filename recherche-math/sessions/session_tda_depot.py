# -*- coding: utf-8 -*-
# SESSION TDA DÉPÔT — La topologie du dépôt Ipsy-Time à main, demandée par le référent.
# Trois plans de coupe sur un seul corps : A le corps daté (tous les fichiers datés du dépôt,
# jour lu dans le nom, taille en logarithme), B le pouls (les commits par jour actif),
# C la fenêtre du pouls (Takens dimension 3 sur la série des jours calendaires, zéros compris).
# Instrument : Vietoris-Rips (lien complet pour la connexité du corps, épars aux 7 plus proches
# voisins pour les boucles du corps), réduction de frontière en Z/2, l'instrument des passes 18 et 30b.
# Témoins dokimasiés : le mélangé (mêmes marginales, couplage détruit, graine 29072025)
# et le désordre indépendant (rythme détruit aussi). Bibliothèque standard seule.
# Le compute établit la présence, jamais l'absence (épisode 16).
# Raté avoué de la première version : la réduction de frontière pivotait sur l'identifiant
# du simplexe (ordre lexicographique) au lieu de sa position dans la filtration ; les paires
# (naissance, mort) en étaient faussées et la boucle plantait sur un créateur introuvable.
# Corrigé : la clé de réduction est la position. Le commentaire demeure, le raté est dit.

import math, random, time, re
from collections import Counter
from datetime import date

t0 = time.time()
SEED = 29072025

# ---------- LES DONNÉES ----------
# depot_arbre.tsv : le listing récursif du dépôt fetché au HEAD (chemin, type, octets).
# depot_commits.tsv : la pagination complète des commits (sha, date ISO), du fondateur au HEAD.
NAISSANCE = date(2026, 11, 12)  # le dépôt fondateur, commit b24f5307, 2026-11-12T10:35:09Z

fichiers = []
for ligne in open("depot_arbre.tsv", encoding="utf-8"):
    ligne = ligne.rstrip("\n")
    if not ligne:
        continue
    chemin, typ, taille = ligne.split("\t")
    fichiers.append((chemin, typ, int(taille)))

commits = []
for ligne in open("depot_commits.tsv", encoding="utf-8"):
    ligne = ligne.rstrip("\n")
    if not ligne:
        continue
    sha, iso = ligne.split("\t")
    commits.append((sha, iso))

def jour_de(d):
    return (d - NAISSANCE).days

nfichiers = sum(1 for c, t, s in fichiers if t == "file")
rx = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
dates = []
sans_date = []
for chemin, typ, taille in fichiers:
    if typ != "file":
        continue
    base = chemin.rsplit("/", 1)[-1]
    m = rx.search(base)
    if m:
        dates.append((chemin, date(int(m.group(1)), int(m.group(2)), int(m.group(3))), taille))
    else:
        sans_date.append(base)

ndates = len(dates)
ncommits = len(commits)
print("DONNÉES : %d entrées au listing (%d fichiers, %d datés, %d sans date au nom), %d commits du %s au %s" % (
    len(fichiers), nfichiers, ndates, len(sans_date), ncommits, commits[-1][1][:10], commits[0][1][:10]))
print("SANS DATE (%d) : %s" % (len(sans_date), ", ".join(sorted(sans_date))))

# ---------- L'INSTRUMENT : Vietoris-Rips, réduction de frontière en Z/2 ----------

def dist2_mat(pts):
    n = len(pts)
    D = [[0.0] * n for _ in range(n)]
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            xj, yj = pts[j]
            d = math.hypot(xi - xj, yi - yj)
            D[i][j] = D[j][i] = d
    return D

def std(pts):
    n = len(pts)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    mx = sum(xs) / n; my = sum(ys) / n
    sx = (sum((x - mx) ** 2 for x in xs) / n) ** .5
    sy = (sum((y - my) ** 2 for y in ys) / n) ** .5
    return [((x - mx) / sx, (y - my) / sy) for x, y in pts]

class UF:
    def __init__(self, n):
        self.p = list(range(n)); self.c = [1] * n
    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]; a = self.p[a]
        return a
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb: return False
        if self.c[ra] < self.c[rb]: ra, rb = rb, ra
        self.p[rb] = ra; self.c[ra] += self.c[rb]
        return True

def lien_complet(D):
    # single-linkage sur le graphe complet : la connexité du corps (hypothèse avouée)
    n = len(D)
    pairs = sorted(((D[i][j], i, j) for i in range(n) for j in range(i + 1, n)))
    uf = UF(n)
    epsilon_total = None
    for d, i, j in pairs:
        if uf.union(i, j) and uf.c[uf.find(i)] == n:
            epsilon_total = d
            break
    return epsilon_total, pairs

def rips(D, k=None):
    # le complexe : arêtes (toutes si k est None, sinon les 7 plus proches voisins),
    # triangles à trois arêtes présentes. Retourne la filtration (poids, dim, id, frontière).
    n = len(D)
    if k is None:
        aretes = {(i, j): D[i][j] for i in range(n) for j in range(i + 1, n)}
    else:
        aretes = {}
        for i in range(n):
            voisins = sorted(range(n), key=lambda j: (D[i][j], j))
            for j in voisins[1:k + 1]:
                a, b = min(i, j), max(i, j)
                aretes[(a, b)] = D[a][b]
    lst = sorted(aretes)
    idx = {e: i for i, e in enumerate(lst)}
    adj = [set() for _ in range(n)]
    for (a, b) in lst:
        adj[a].add(b); adj[b].add(a)
    triangles = []
    for (a, b) in lst:
        for c in adj[a] & adj[b]:
            if c > b:
                w = max(D[a][b], D[a][c], D[b][c])
                triangles.append((w, (a, b), (a, c), (b, c)))
    triangles.sort(key=lambda t: (t[0], t[1], t[2], t[3]))
    simp = [(0.0, 0, v, []) for v in range(n)]
    simp += [(aretes[e], 1, n + i, [e[0], e[1]]) for i, e in enumerate(lst)]
    simp += [(t[0], 2, n + len(lst) + j, [n + idx[t[1]], n + idx[t[2]], n + idx[t[3]]])
             for j, t in enumerate(triangles)]
    simp.sort(key=lambda s: (s[0], s[1], s[2]))
    return simp, len(aretes)

def persistance(D, k=None):
    simp, nb_aretes = rips(D, k)
    simp.sort(key=lambda s: (s[0], s[1], s[2]))
    # la cle de la reduction est la POSITION dans la filtration (le simplexe le plus tardif),
    # jamais l'identifiant brut : les identifiants suivent l'ordre lexicographique, pas les poids
    id2pos = {s[2]: i for i, s in enumerate(simp)}
    R = {}
    createurs = {}
    paires = []
    for i, (w, dim, sid, bord) in enumerate(simp):
        if dim == 0:
            createurs[i] = (w, 0)
            continue
        col = set(id2pos[f] for f in bord)
        piv = None
        while col:
            piv = max(col)
            if piv in R:
                col ^= R[piv]
            else:
                break
        if not col:
            createurs[i] = (w, dim)   # colonne réduite à vide : le simplexe crée une classe
        else:
            R[piv] = col
            naissance = createurs.pop(piv)
            paires.append((naissance[0], w, naissance[1]))  # la classe née au pivot meurt ici
    essentiels = sorted(createurs.values(), key=lambda c: (-c[0], c[1]))
    return paires, essentiels, nb_aretes

def poisson_knuth(rng, lam):
    # tirage poissonnien à la bibliothèque standard (Knuth) : déterministe sous la graine
    L = math.exp(-lam); k = 0; p = 1.0
    while True:
        p *= rng.random()
        if p <= L:
            return k
        k += 1

def resume(nom, paires, essentiels, nb_aretes, n):
    h0 = sorted(p[1] for p in paires if p[2] == 0)
    h1 = sorted((p for p in paires if p[2] == 1), key=lambda p: -(p[1] - p[0]))
    h1e = [e for e in essentiels if e[1] == 1]
    h2e = [e for e in essentiels if e[1] == 2]
    med = h0[len(h0) // 2] if h0 else -1
    top = "; ".join("(naissance %.3f, mort %.3f, persistance %.3f)" % (p[0], p[1], p[1] - p[0]) for p in h1[:4])
    print("%s : n=%d | aretes %d | fusions H0 %d (mediane %.3f) | H1 finies %d — top : %s | H1 essentielles %d (naissance max %.3f) | H2 essentielles %d" % (
        nom, n, nb_aretes, len(h0), med, len(h1), top if top else "aucune", len(h1e), (h1e[0][0] if h1e else -1), len(h2e)))
    return h0, h1, h1e

# ---------- A. LE CORPS DATÉ : tous les fichiers datés, jour en abscisse, ln(taille) en ordonnée ----------
ptsA_brut = [(jour_de(d), math.log(t)) for c, d, t in dates]
ptsA = std(ptsA_brut)
nA = len(ptsA)
DA = dist2_mat(ptsA)
epsA, pairsA = lien_complet(DA)
print()
print("=== A. LE CORPS DATE (%d fichiers datés, axes standardisés : jour depuis le 12 novembre, ln(octets)) ===" % nA)
print("CONNEXITE TOTALE au lien complet : epsilon = %.3f (echelle standardisee)" % epsA)
uf = UF(nA)
geo = None
for d, i, j in pairsA:
    if uf.union(i, j) and uf.c[uf.find(i)] >= 0.55 * nA:
        geo = d
        break
iles = {}
for i in range(nA):
    iles.setdefault(uf.find(i), []).append(i)
petites = sorted([r for r in iles.values() if len(r) < 0.55 * nA], key=lambda r: min(ptsA_brut[i][0] for i in r))
print("COMPOSANTE GEANTE : atteinte a 55%% des points a epsilon = %.3f ; iles restantes a ce seuil : %d" % (geo, len(petites)))
for r in petites[:8]:
    ex = sorted(r, key=lambda i: ptsA_brut[i][0])
    print("   ile de %d point(s) : %s" % (len(r), " ; ".join("J+%d (%d octets, %s)" % (ptsA_brut[i][0], dates[i][2], dates[i][0].rsplit("/", 1)[-1][:44]) for i in ex[:3])))

paA, esA, arA = persistance(DA, k=7)
resume("A. RIPS EPARS (k=7)", paA, esA, arA, nA)

rng = random.Random(SEED)
tailles = [p[1] for p in ptsA_brut]; jours = [p[0] for p in ptsA_brut]
perm = list(range(nA)); rng.shuffle(perm)
paM, esM, arM = persistance(dist2_mat(std([(jours[i], tailles[perm[i]]) for i in range(nA)])), k=7)
resume("A. MELANGE (mêmes jours, tailles permutees, graine 29072025)", paM, esM, arM, nA)
jr = [rng.randint(0, max(jours)) for _ in range(nA)]
tl = list(tailles); rng.shuffle(tl)
paI, esI, arI = persistance(dist2_mat(std([(jr[i], tl[i]) for i in range(nA)])), k=7)
resume("A. DESORDRE INDEPENDANT (jours uniformes, tailles les memes)", paI, esI, arI, nA)

# ---------- B. LE POULS : les commits par jour actif ----------
par_jour = Counter(iso[:10] for sha, iso in commits)
jours_actifs = sorted(par_jour)
ptsB_brut = [((date(*map(int, s.split("-"))) - NAISSANCE).days, math.log(par_jour[s])) for s in jours_actifs]
ptsB = std(ptsB_brut)
nB = len(ptsB)
DB = dist2_mat(ptsB)
print()
print("=== B. LE POULS (%d jours actifs, %d commits, jour le plus charge : %s a %d commits) ===" % (
    nB, ncommits, max(par_jour, key=par_jour.get), max(par_jour.values())))
paB, esB, arB = persistance(DB)
resume("B. RIPS COMPLET", paB, esB, arB, nB)
permB = list(range(nB)); rng.shuffle(permB)
ptsBM = std([(ptsB_brut[i][0], ptsB_brut[permB[i]][1]) for i in range(nB)])
paBM, esBM, arBM = persistance(dist2_mat(ptsBM))
resume("B. MELANGE (intensites permutees)", paBM, esBM, arBM, nB)
lam = ncommits / nB
poiss = [poisson_knuth(rng, lam) for _ in range(nB)]
ptsBP = std([(ptsB_brut[i][0], math.log(max(1, poiss[i]))) for i in range(nB)])
paBP, esBP, arBP = persistance(dist2_mat(ptsBP))
resume("B. DESORDRE INDEPENDANT (Poisson de moyenne %.1f)" % lam, paBP, esBP, arBP, nB)

# ---------- C. LA FENÊTRE DU POULS : Takens dimension 3 sur les jours calendaires ----------
serie = []
cur = NAISSANCE
d1 = date(*map(int, jours_actifs[-1].split("-")))
while cur <= d1:
    serie.append(par_jour.get(cur.isoformat(), 0))
    cur = date.fromordinal(cur.toordinal() + 1)
ptsC_brut = [(math.log(1 + serie[t]), math.log(1 + serie[t + 1]), math.log(1 + serie[t + 2])) for t in range(len(serie) - 2)]

def std3(pts):
    n = len(pts)
    cols = [[p[i] for p in pts] for i in range(3)]
    mus = [sum(c) / n for c in cols]
    sds = [(sum((x - m) ** 2 for x in c) / n) ** .5 for c, m in zip(cols, mus)]
    return [tuple((p[i] - mus[i]) / sds[i] for i in range(3)) for p in pts]

ptsC = std3(ptsC_brut)
nC = len(ptsC)
DC = [[math.dist(ptsC[i], ptsC[j]) for j in range(nC)] for i in range(nC)]
print()
print("=== C. LA FENETRE DU POULS (Takens dimension 3, %d jours calendaires dont les repos, %d points) ===" % (len(serie), nC))
paC, esC, arC = persistance(DC)
resume("C. RIPS COMPLET", paC, esC, arC, nC)
sMel = list(serie); rng.shuffle(sMel)
ptsCM = std3([(math.log(1 + sMel[t]), math.log(1 + sMel[t + 1]), math.log(1 + sMel[t + 2])) for t in range(len(sMel) - 2)])
DCM = [[math.dist(ptsCM[i], ptsCM[j]) for j in range(nC)] for i in range(nC)]
paCM, esCM, arCM = persistance(DCM)
resume("C. MELANGE (serie permutee)", paCM, esCM, arCM, nC)
sP = [poisson_knuth(rng, lam) for _ in range(len(serie))]
ptsCP = std3([(math.log(1 + sP[t]), math.log(1 + sP[t + 1]), math.log(1 + sP[t + 2])) for t in range(len(sP) - 2)])
DCP = [[math.dist(ptsCP[i], ptsCP[j]) for j in range(nC)] for i in range(nC)]
paCP, esCP, arCP = persistance(DCP)
resume("C. DESORDRE INDEPENDANT (Poisson)", paCP, esCP, arCP, nC)

print()
print("SERIE CALENDAIRE (commits par jour, du 12 novembre au %s) : %s" % (jours_actifs[-1], serie))
print("TEMPS : %.1f s ; graine des temoins %d ; bibliotheque standard seule." % (time.time() - t0, SEED))
