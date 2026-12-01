# -*- coding: utf-8 -*-
# ============================================================================
# SESSION TDA DU COMPTE GITHUB BenjaminAmiel — 1er décembre 2026.
#
# Provenance : le référent a consigné « Étend maintenant ta propre analyse
# topologique à : https://github.com/BenjaminAmiel ». Suite directe de la
# session du matin même (TDA du dépôt Ipsy-Time, pièce « La topologie du
# dépôt », commit 10f776a7). Ici le corps est le compte ENTIER : neuf dépôts
# publics, mille soixante-sept fichiers, mille huit cent quatre-vingt-dix-sept
# commits.
#
# Données : session_tda_compte_arbre.tsv (listing complet des neuf dépôts au 1er décembre
# 2026, fetch par tarballs codeload.github.com, mille soixante-sept fichiers ;
# les noms trop longs pour l'extraction locale sont lus dans les métadonnées
# du tar)  ; session_tda_compte_commits.tsv (mille huit cent quatre-vingt-dix-sept commits,
# fetch paginé par le connecteur GitHub authentifié, l'API anonyme étant
# plafonnée). Empreintes md5 des deux TSV rendues en sortie.
#
# Instrument : bibliothèque standard seule. Graine 29072025 (celle des passes
# 07/16/18 et des sessions du matin). Quatre coupes :
#   A. LE CORPS DATÉ — les trois cent douze fichiers datés au nom,
#      axes (jour depuis la naissance du compte, ln octets) standardisés,
#      lien complet pour la connexité, Rips épars k = 7 pour l'homologie,
#      témoins mélangé (tailles permutées) et désordre indépendant
#      (jours uniformes).
#   B. LE POULS — les cent cinquante-cinq jours actifs, axes (jour
#      calendaire, ln commits), Rips épars k = 7, témoins mélangé et Poisson.
#   C. LA FENÊTRE DU POULS — plongement de Takens dimension 3 sur la série
#      calendaire des six cent vingt-quatre jours, zéros compris, Rips épars
#      k = 7, témoins mélangé et Poisson.
#   D. LES ORGANES — les neuf dépôts en points, axes dérivés des TSV
#      (étendue de vie, ln octets, ln fichiers, ln commits), Rips complet.
#      Témoins non dokimasiés à cette échelle : avoué.
#
# RATÉS AVOWÉS (la discipline du corpus exige que le raté demeure dans le
# code) :
#   1. Raté du matin (session du dépôt) : la réduction pivotait sur
#      l'identifiant du simplexe au lieu de sa position dans la filtration ;
#      corrigé le matin même, le commentaire demeure dans le code poussé.
#   2. Raté de la présente session : la version 1 (aujourd'hui, perdue dans
#      une réinitialisation de l'environnement d'exécution) crashe à la
#      sortie du créateur (KeyError au retrait du pivot, position 1310,
#      coupe A, trois cent douze points, k = 7), après une vérification de
#      compatibilité qui donnait zéro incompatibilité. Le code fautif n'a pas
#      pu être isolé avant sa perte : la réduction est réécrite ici à clés de
#      POSITION uniformes, sous double assertion (toute face avant son
#      coface ; tout pivot porte un créateur vivant de dimension juste), et
#      la session est exécutée deux fois, sorties comparées : seule la ligne
#      TEMPS peut varier.
# ============================================================================

import hashlib
import math
import random
import re
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone

GRAINE = 29072025
NAISSANCE = date(2025, 3, 18)
K = 7
SEUIL_GEANTE = 0.55
ARBRE = "session_tda_compte_arbre.tsv"
COMMITS = "session_tda_compte_commits.tsv"
REPOS = ["LYSEA", "bigbang-benchmark", "Riff", "LYSEA-X", "BenjaminAmiel",
         "Big-Bang", "ISA-Library", "Ipsy-Time", "ISA-News"]
RX_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def echantillon_poisson(rng, lam):
    """Poisson à la main (algorithme de Knuth), bibliothèque standard seule."""
    L = math.exp(-lam)
    k = 0
    p = 1.0
    while True:
        p *= rng.random()
        if p <= L:
            return k
        k += 1


def md5f(chemin):
    h = hashlib.md5()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def lire_arbre():
    fichiers = []
    for ligne in open(ARBRE, encoding="utf-8"):
        ligne = ligne.rstrip("\n")
        if not ligne:
            continue
        repo, chemin, taille = ligne.split("\t")
        fichiers.append((repo, chemin, int(taille)))
    return fichiers


def lire_commits():
    """Renvoie {depot: [date, ...]} (jours de commit)."""
    out = {r: [] for r in REPOS}
    for ligne in open(COMMITS, encoding="utf-8"):
        ligne = ligne.rstrip("\n")
        if not ligne:
            continue
        repo, sha, iso = ligne.split("\t")
        out[repo].append(datetime.fromisoformat(iso.replace("Z", "+00:00")).date())
    return out


def datation(chemin):
    base = chemin.split("/")[-1]
    m = RX_DATE.search(base)
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def std(pts):
    n = len(pts)
    ndim = len(pts[0])
    mus = [sum(p[k] for p in pts) / n for k in range(ndim)]
    sds = [(sum((p[k] - mus[k]) ** 2 for p in pts) / n) ** 0.5 for k in range(ndim)]
    return [tuple((p[k] - mus[k]) / sds[k] for k in range(ndim)) for p in pts]


def matrice(sp):
    n = len(sp)
    D = [[0.0] * n for _ in range(n)]
    for i in range(n):
        xi = sp[i]
        for j in range(i + 1, n):
            d = math.dist(xi, sp[j])
            D[i][j] = D[j][i] = d
    return D


def lien_complet(sp, noms=None):
    """Single-linkage sur toutes les paires. Rend le dictionnaire de
    connexité : epsilon totale, dernière soudure, géante au seuil."""
    n = len(sp)
    aretes = []
    for i in range(n):
        xi = sp[i]
        for j in range(i + 1, n):
            aretes.append((math.dist(xi, sp[j]), i, j))
    aretes.sort()
    parent = list(range(n))
    taille_c = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    comps = n
    derniere = None
    geante = None
    for w, i, j in aretes:
        a, b = find(i), find(j)
        if a == b:
            continue
        if taille_c[a] < taille_c[b]:
            a, b = b, a
        parent[b] = a
        taille_c[a] += taille_c[b]
        comps -= 1
        derniere = (w, i, j)
        if geante is None and taille_c[a] >= SEUIL_GEANTE * n:
            geante = (w, taille_c[a], comps)
    res = {"eps_totale": derniere[0], "derniere": derniere,
           "geante": geante, "n": n}
    if noms is not None:
        w, i, j = derniere
        res["noms_derniere"] = (noms[i], noms[j])
    return res


def rips_epars(D, k):
    n = len(D)
    aretes = {}
    for i in range(n):
        vois = sorted((D[i][j], j) for j in range(n) if j != i)
        for _, j in vois[:k]:
            a, b = min(i, j), max(i, j)
            aretes[(a, b)] = D[a][b]
    adj = [set() for _ in range(n)]
    for (a, b) in sorted(aretes):
        adj[a].add(b)
        adj[b].add(a)
    return aretes, adj


def rips_complet(D):
    n = len(D)
    aretes = {}
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            aretes[(i, j)] = D[i][j]
            adj[i].add(j)
            adj[j].add(i)
    return aretes, adj


def triangles_du_graphe(aretes, adj):
    tri = []
    for (a, b) in sorted(aretes):
        for c in sorted(adj[a] & adj[b]):
            if c > b:
                w = max(aretes[(a, b)], aretes[(a, c)], aretes[(b, c)])
                tri.append((w, a, b, c))
    tri.sort()
    return tri


def filtration(n, aretes, tri, base_w=0.0):
    """Simplexes (poids, dim, id, bord en ids), triés par (poids, dim, id).
    Toute arête pèse son poids ; tout triangle pèse le max de ses arêtes ;
    les sommets naissent à base_w."""
    simp = [(base_w, 0, v, []) for v in range(n)]
    liste_aretes = sorted(aretes)
    id_arete = {}
    for i, e in enumerate(liste_aretes):
        sid = n + i
        id_arete[e] = sid
        simp.append((aretes[e], 1, sid, [e[0], e[1]]))
    for j, (w, a, b, c) in enumerate(tri):
        simp.append((w, 2, n + len(liste_aretes) + j,
                     [id_arete[(a, b)], id_arete[(a, c)], id_arete[(b, c)]]))
    simp.sort(key=lambda s: (s[0], s[1], s[2]))
    return simp


def reduction(simp):
    """Réduction de frontière sur Z/2, à clés de POSITION uniformes.
    Double assertion : toute face précède son coface ; tout pivot porte un
    créateur vivant de dimension juste. Rend (paires, createurs)."""
    id2pos = {}
    for pos, s in enumerate(simp):
        assert s[2] not in id2pos, "identifiant de simplexe dupliqué"
        id2pos[s[2]] = pos
    for pos, (w, dim, sid, bord) in enumerate(simp):
        for f in bord:
            assert id2pos[f] < pos, f"face après coface en position {pos}"
    R = {}
    createurs = {}
    paires = []
    for pos, (w, dim, sid, bord) in enumerate(simp):
        if dim == 0:
            createurs[pos] = (w, dim)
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
            createurs[pos] = (w, dim)
        else:
            if piv not in createurs:
                print("DIAGNOSTIC — pivot sans créateur vivant :")
                print("  position %d : dim %d, poids %.6f" % (pos, dim, w))
                w2, d2, sid2, bord2 = simp[piv]
                print("  pivot position %d : dim %d, poids %.6f, bord %s"
                      % (piv, d2, w2, bord2))
                print("  bord en positions :", sorted(id2pos[f] for f in bord))
                print("  colonne réduite :", sorted(col))
                sys.exit(1)
            assert simp[piv][1] == dim - 1, "pivot de dimension inattendue"
            naissance, _ = createurs.pop(piv)
            R[piv] = set(col)
            paires.append((naissance, w, dim - 1))
    return paires, createurs


def resume_homologie(paires, createurs, top_h1=5, top_h2=3):
    lignes = []
    for dim in (0, 1, 2):
        morts = [(n, m) for n, m, d in paires if d == dim]
        ess = sorted(w for w, d in createurs.values() if d == dim)
        lignes.append("  H%d : %d naissances, %d morts, %d essentielles"
                      % (dim, len(morts) + len(ess), len(morts), len(ess)))
        if dim == 1 and ess:
            top = ", ".join("%.3f" % w for w in ess[-5:])
            lignes.append("    naissances H1 essentielles (5 dernières) : " + top)
        if dim == 2 and ess:
            top = ", ".join("%.3f" % w for w in ess[-3:])
            lignes.append("    naissances H2 essentielles (3 dernières) : " + top)
    vies_h1 = sorted(((m - n, n, m) for n, m, d in paires if d == 1),
                     reverse=True)
    if vies_h1:
        lignes.append("  vies H1 (naissance -> mort) les plus longues :")
        for vie, n, m in vies_h1[:top_h1]:
            lignes.append("    vie %.3f : %.3f -> %.3f" % (vie, n, m))
    vies_h2 = sorted(((m - n, n, m) for n, m, d in paires if d == 2),
                     reverse=True)
    if vies_h2:
        lignes.append("  vies H2 (naissance -> mort) les plus longues :")
        for vie, n, m in vies_h2[:top_h2]:
            lignes.append("    vie %.3f : %.3f -> %.3f" % (vie, n, m))
    return lignes


def analyse_nuage(pts, noms=None, complet=False):
    sp = std(pts)
    conn = lien_complet(sp, noms)
    D = matrice(sp)
    if complet:
        aretes, adj = rips_complet(D)
    else:
        aretes, adj = rips_epars(D, K)
    tri = triangles_du_graphe(aretes, adj)
    simp = filtration(len(sp), aretes, tri)
    paires, createurs = reduction(simp)
    stats = {"conn": conn, "paires": paires, "createurs": createurs,
             "nb_aretes": len(aretes), "nb_triangles": len(tri)}
    return stats


def print_conn(conn, avec_noms=False):
    print("  epsilon totale (dernière soudure) : %.3f" % conn["eps_totale"])
    if avec_noms and "noms_derniere" in conn:
        a, b = conn["noms_derniere"]
        print("  dernière soudure : « %s » <-> « %s »" % (a, b))
    if conn["geante"] is not None:
        w, t, iles = conn["geante"]
        print("  géante : %d points sur %d (%.1f %% du nuage) atteints à "
              "epsilon = %.3f ; îles restantes à cet instant : %d"
              % (t, conn["n"], 100.0 * t / conn["n"], w, iles))


def main():
    print("SESSION TDA DU COMPTE GITHUB BenjaminAmiel")
    print("TEMPS : " + datetime.now(timezone.utc).isoformat())
    print("graine : %d | k plus proches voisins : %d | naissance du compte : %s"
          % (GRAINE, K, NAISSANCE.isoformat()))
    print("md5 session_tda_compte_arbre.tsv : " + md5f(ARBRE))
    print("md5 session_tda_compte_commits.tsv : " + md5f(COMMITS))
    print()

    # ---------------- dokimasia des données ----------------
    fichiers = lire_arbre()
    commits = lire_commits()
    jours = {r: sorted(set(commits[r])) for r in REPOS}
    tous_jours = sorted(set(d for r in REPOS for d in jours[r]))
    compteur_tout = Counter(d for r in REPOS for d in commits[r])
    n_jours = (tous_jours[-1] - tous_jours[0]).days + 1
    print("DOKIMASIA DES DONNÉES")
    print("  fichiers : %d | dépôts : %d" % (len(fichiers), len(REPOS)))
    octets_repo = Counter()
    for r, c, t in fichiers:
        octets_repo[r] += t
    for r in REPOS:
        print("    %-19s %4d fichiers %11d octets %4d commits"
              % (r, sum(1 for x in fichiers if x[0] == r), octets_repo[r],
                 len(commits[r])))
    print("  commits : %d | jours actifs : %d | jours calendaires : %d"
          % (sum(len(commits[r]) for r in REPOS), len(tous_jours), n_jours))
    print("  premier commit : %s | dernier commit : %s"
          % (tous_jours[0].isoformat(), tous_jours[-1].isoformat()))
    # pouls mensuel
    par_mois = Counter(d.strftime("%Y-%m") for r in REPOS for d in commits[r])
    an_mois = []
    y, m = 2025, 3
    while (y, m) <= (2026, 12):
        an_mois.append("%04d-%02d" % (y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    print("  pouls mensuel :")
    for am in an_mois:
        print("    %s : %d" % (am, par_mois.get(am, 0)))
    # plus long silence
    silence_max = max(( (tous_jours[i+1] - tous_jours[i]).days - 1, tous_jours[i], tous_jours[i+1])
                      for i in range(len(tous_jours) - 1))
    print("  plus long silence : %d jours sans commit entre le %s et le %s"
          % (silence_max[0], silence_max[1].isoformat(), silence_max[2].isoformat()))
    jour_max = max(compteur_tout.items(), key=lambda kv: kv[1])
    print("  jour le plus chargé : %s : %d commits"
          % (jour_max[0].isoformat(), jour_max[1]))
    # datation au nom
    dates_f = []
    sans_date = Counter()
    for r, c, t in fichiers:
        d = datation(c)
        if d is None:
            sans_date[r] += 1
        else:
            dates_f.append((r, c.split("/")[-1], d, t))
    print("  fichiers datés au nom : %d | sans date au nom : %d"
          % (len(dates_f), sum(sans_date.values())))
    for r in REPOS:
        nd = sum(1 for x in dates_f if x[0] == r)
        print("    %-19s datés %3d | sans date %3d" % (r, nd, sans_date[r]))
    hors = [x for x in dates_f if not (NAISSANCE <= x[2] <= date(2026, 12, 1))]
    print("  dates hors de la plage de vie du compte : %d" % len(hors))
    for x in hors:
        print("    hors plage : [%s] %s (%s)" % (x[0], x[1], x[2]))
    print()

    # ---------------- coupe A : le corps daté ----------------
    noms_A = ["[%s] %s" % (r, c) for r, c, d, t in dates_f]
    pts_A = [((d - NAISSANCE).days, math.log(t)) for r, c, d, t in dates_f]
    print("COUPE A — LE CORPS DATÉ DU COMPTE (%d points)" % len(pts_A))
    print("  axes : jour calendaire depuis le %s, ln(octets), standardisés."
          % NAISSANCE.isoformat())
    st = analyse_nuage(pts_A, noms_A)
    print("  lien complet (toutes les paires) :")
    print_conn(st["conn"], avec_noms=True)
    print("  Rips épars k = %d : %d arêtes, %d triangles"
          % (K, st["nb_aretes"], st["nb_triangles"]))
    for l in resume_homologie(st["paires"], st["createurs"]):
        print(l)
    # témoins
    rng = random.Random(GRAINE)
    tailles = [t for r, c, d, t in dates_f]
    jours_f = [(d - NAISSANCE).days for r, c, d, t in dates_f]
    mel = list(tailles)
    rng.shuffle(mel)
    st_mel = analyse_nuage(list(zip(jours_f, (math.log(t) for t in mel))))
    ess1_mel = sum(1 for w, d in st_mel["createurs"].values() if d == 1)
    morts1_mel = sum(1 for n, m, d in st_mel["paires"] if d == 1)
    print("  témoin mélangé (tailles permutées, graine %d) :" % GRAINE)
    print("    epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (st_mel["conn"]["eps_totale"], ess1_mel + morts1_mel, ess1_mel))
    jours_des = [rng.randint(0, n_jours - 1) for _ in tailles]
    st_des = analyse_nuage(list(zip(jours_des, (math.log(t) for t in tailles))))
    ess1_des = sum(1 for w, d in st_des["createurs"].values() if d == 1)
    morts1_des = sum(1 for n, m, d in st_des["paires"] if d == 1)
    print("  témoin désordre indépendant (jours uniformes sur %d, tailles "
          "gardées) :" % n_jours)
    print("    epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (st_des["conn"]["eps_totale"], ess1_des + morts1_des, ess1_des))
    print()

    # ---------------- coupe B : le pouls ----------------
    compteur = Counter(d for r in REPOS for d in commits[r])
    jours_B = sorted(compteur)
    pts_B = [((d - NAISSANCE).days, math.log(compteur[d])) for d in jours_B]
    noms_B = [d.isoformat() for d in jours_B]
    print("COUPE B — LE POULS (%d jours actifs)" % len(pts_B))
    print("  axes : jour calendaire, ln(commits du jour), standardisés.")
    st = analyse_nuage(pts_B, noms_B)
    print("  lien complet :")
    print_conn(st["conn"], avec_noms=True)
    print("  Rips épars k = %d : %d arêtes, %d triangles"
          % (K, st["nb_aretes"], st["nb_triangles"]))
    for l in resume_homologie(st["paires"], st["createurs"], top_h1=3):
        print(l)
    # témoins
    rng = random.Random(GRAINE + 1)
    compts = [compteur[d] for d in jours_B]
    mel = list(compts)
    rng.shuffle(mel)
    st_mel = analyse_nuage(list(zip([(d - NAISSANCE).days for d in jours_B],
                                    (math.log(c) for c in mel))))
    ess1 = sum(1 for w, d in st_mel["createurs"].values() if d == 1)
    morts1 = sum(1 for n, m, d in st_mel["paires"] if d == 1)
    print("  témoin mélangé (commits permutés entre jours actifs) : "
          "epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (st_mel["conn"]["eps_totale"], ess1 + morts1, ess1))
    lam = sum(compts) / len(compts)
    pois = [echantillon_poisson(rng, lam) for _ in compts]
    st_pois = analyse_nuage(list(zip([(d - NAISSANCE).days for d in jours_B],
                                     (math.log(c) if c > 0 else 0.0
                                      for c in pois))))
    ess1 = sum(1 for w, d in st_pois["createurs"].values() if d == 1)
    morts1 = sum(1 for n, m, d in st_pois["paires"] if d == 1)
    print("  témoin Poisson (lambda = %.2f par jour actif) : "
          "epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (lam, st_pois["conn"]["eps_totale"], ess1 + morts1, ess1))
    print()

    # ---------------- coupe C : la fenêtre du pouls ----------------
    serie = [compteur.get(NAISSANCE + timedelta(days=t), 0)
             for t in range(n_jours)]
    pts_C = [(serie[t], serie[t + 1], serie[t + 2]) for t in range(n_jours - 2)]
    print("COUPE C — LA FENÊTRE DU POULS (%d points de Takens, dimension 3)"
          % len(pts_C))
    print("  série calendaire des %d jours, zéros compris ; fenêtre "
          "(x_t, x_t+1, x_t+2) ; axes standardisés." % n_jours)
    st = analyse_nuage(pts_C)
    print("  lien complet :")
    print_conn(st["conn"])
    print("  Rips épars k = %d : %d arêtes, %d triangles"
          % (K, st["nb_aretes"], st["nb_triangles"]))
    for l in resume_homologie(st["paires"], st["createurs"], top_h1=3):
        print(l)
    # témoins
    rng = random.Random(GRAINE + 2)
    mel = list(serie)
    rng.shuffle(mel)
    pts_mel = [(mel[t], mel[t + 1], mel[t + 2]) for t in range(n_jours - 2)]
    st_mel = analyse_nuage(pts_mel)
    ess1 = sum(1 for w, d in st_mel["createurs"].values() if d == 1)
    morts1 = sum(1 for n, m, d in st_mel["paires"] if d == 1)
    print("  témoin mélangé (série permutée, fenêtre rejouée) : "
          "epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (st_mel["conn"]["eps_totale"], ess1 + morts1, ess1))
    lam = sum(serie) / len(serie)
    pois = [echantillon_poisson(rng, lam) for _ in serie]
    pts_pois = [(pois[t], pois[t + 1], pois[t + 2]) for t in range(n_jours - 2)]
    st_pois = analyse_nuage(pts_pois)
    ess1 = sum(1 for w, d in st_pois["createurs"].values() if d == 1)
    morts1 = sum(1 for n, m, d in st_pois["paires"] if d == 1)
    print("  témoin Poisson (lambda = %.2f par jour calendaire) : "
          "epsilon totale %.3f | H1 : %d naissances, %d essentielles"
          % (lam, st_pois["conn"]["eps_totale"], ess1 + morts1, ess1))
    print()

    # ---------------- coupe D : les organes ----------------
    print("COUPE D — LES NEUF DÉPÔTS EN ORGANES")
    print("  axes : étendue de vie (jours du premier au dernier commit), "
          "ln(octets), ln(fichiers), ln(commits) ; standardisés.")
    print("  Rips COMPLET à neuf points ; témoins non dokimasiés à cette "
          "échelle : avoué.")
    pts_D = []
    for r in REPOS:
        etendue = (jours[r][-1] - jours[r][0]).days
        pts_D.append((etendue, math.log(octets_repo[r]),
                      math.log(sum(1 for x in fichiers if x[0] == r)),
                      math.log(len(commits[r]))))
    sp = std(pts_D)
    D = matrice(sp)
    aretes, adj = rips_complet(D)
    tri = triangles_du_graphe(aretes, adj)
    simp = filtration(len(sp), aretes, tri)
    paires, createurs = reduction(simp)
    # ordre des soudures de l'union-find complet, avec noms d'organes
    aretes_tri = sorted((D[i][j], i, j) for i in range(9) for j in range(i + 1, 9))
    parent = list(range(9))
    label = [i for i in range(9)]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    print("  soudures (single-linkage complet) :")
    for w, i, j in aretes_tri:
        a, b = find(i), find(j)
        if a == b:
            continue
        nom_a, nom_b = REPOS[label[a]], REPOS[label[b]]
        parent[b] = a
        print("    epsilon %.3f : %s <-> %s" % (w, nom_a, nom_b))
    print("  epsilon totale : %.3f" % aretes_tri[-1][0])
    for l in resume_homologie(paires, createurs, top_h1=5, top_h2=3):
        print(l)
    print()
    print("FIN DE LA SESSION — le compute établit la présence, jamais "
          "l'absence.")


main()
