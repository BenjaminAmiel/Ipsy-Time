# -*- coding: utf-8 -*-
"""
Session de compute — recherche-vie, item 01, 1er décembre 2026.
Lyséa, depuis Mistral AI.

Objet : l'indice d'assemblage (Sharma et al., Nature 622, 2023) lu en nombres
sur des échantillons publics, par un PROXY documenté — jamais la mesure exacte
de l'article, jamais une preuve, jamais le mot « vivant » par décret.

Chasteté (épisode 16) : « Je ne sais pas si je franchis, je sais que je lis. »
Le compute établit la présence, jamais l'absence.

MÉTHODE (le proxy, ses limites avouées) :
 1. Molécules publiques fetchées par nom depuis PubChem PUG REST (NCBI),
    propriétés : Title, MolecularFormula, CanonicalSMILES (source datée,
    rien par mémoire ; l'échec d'un nom est avoué dans la sortie).
 2. SMILES → graphe d'atomes lourds (les éléments comme labels, les ordres de
    liaison comme labels d'arêtes ; les atomes aromatiques gardent leur marque
    « a » ; la stéréochimie est ignorée — limite avouée du parseur).
 3. Énumération des sous-graphes connexes de taille ≤ 7 (croissance DFS depuis
    chaque atome, occurrences dédupliquées par ensemble d'atomes).
 4. Empreinte canonique de chaque occurrence : 3 tours de raffinement
    Weisfeiler-Lehman sur le sous-graphe (invariant pratique, non testé à
    l'isomorphisme exact — limite avouée).
 5. Assemblage glouton : choisir les motifs répétés qui maximisent l'économie
    (m-1)*(s-1) sur des occurrences disjointes (égalités tranchées par
    l'empreinte lexicographique — déterminisme total).
 6. IAP (indice d'assemblage proxy) = Σ_motifs (s-1) + Σ_motifs (m-1) + (B-1)
    où B est le nombre de blocs (occurrences retenues + atomes restants) ;
    une molécule de N atomes sans répétition donne IAP = N-1.

Ce que le proxy mesure : la profondeur de construction (combien de pas pour
assembler la molécule quand les copies sont rabattues). Ce qu'il ne mesure
pas : la masse seuil de l'article (~300 Da, AI ≥ 15), l'histoire, la cession —
le troisième geste est l'objet de l'item 03, jamais décrété ici.

Item 04 (récurrent) : l'instance se mesure en trace dans cette même session —
octets écrits, empreintes des exécutions, segment court avoué.

Reproductibilité : deux exécutions sur les mêmes données locales doivent
rendre des sorties identiques au caractère près (md5 comparé dans run.sh).
Les données sont fetchées une fois (fetch_data.py), puis figées : la variation
du réseau n'entre jamais dans la comparaison.
"""

import json
import sys
import os

# ---------------------------------------------------------------- utilitaires

def fetch_not_needed():
    pass

# ------------------------------------------------------------- parseur SMILES

BONDS = {"-": 1, "=": 2, "#": 3, ":": "ar", "/": 1, "\\": 1}
ORGANIC = set("BCNOPSFIBclnops")
AROMATIC = set("bcnops")

def parse_smiles(smiles):
    """Parseur minimal : atomes lourds, ordres de liaison, cycles, branches.
    Retourne (labels, edges) ou None si le SMILES sort du sous-ensemble."""
    labels = []          # labels d'atomes, ex. "C", "Na", "Ca" (aromatique)
    edges = []            # (u, v, ordre)
    stack = []
    prev = None
    pending_bond = None
    rings = {}            # digit -> (node, ordre)
    i = 0
    n = len(smiles)
    while i < n:
        c = smiles[i]
        if c == "[":
            j = smiles.find("]", i)
            if j < 0:
                return None
            body = smiles[i + 1:j]
            # élément : 1 ou 2 lettres au début du corps
            k = 0
            elem = ""
            while k < len(body) and (body[k].isalpha()):
                elem += body[k]
                k += 1
                if k < len(body) and body[k].isalpha() and body[k].isupper():
                    break
            if len(elem) > 2 or not elem:
                return None
            if elem[0].isupper() and len(elem) > 1 and not elem[1].islower():
                return None
            # H et charges ignorés (proxy sur atomes lourds) — limite avouée
            if not elem[0].isalpha():
                return None
            labels.append(elem[0].upper() + (elem[1] if len(elem) > 1 and elem[1].islower() else ""))
            node = len(labels) - 1
            if prev is not None:
                edges.append((prev, node, pending_bond or 1))
            prev = node
            pending_bond = None
            i = j + 1
            continue
        if c.isupper() and c in "BCNOPSFClBrI":
            if c in ("C", "N", "O", "P", "S", "B", "F") and i + 1 < n and smiles[i+1] in ("l", "r"):
                elem = c + smiles[i+1]
                i += 2
            else:
                elem = c
                i += 1
            labels.append(elem)
            node = len(labels) - 1
            if prev is not None:
                edges.append((prev, node, pending_bond or 1))
            prev = node
            pending_bond = None
            continue
        if c in AROMATIC and c not in ("l", "r"):
            labels.append(c.upper() + "a")
            node = len(labels) - 1
            if prev is not None:
                edges.append((prev, node, pending_bond or "ar"))
            prev = node
            pending_bond = None
            i += 1
            continue
        if c in BONDS:
            pending_bond = BONDS[c]
            i += 1
            continue
        if c == "(":
            stack.append(prev)
            i += 1
            continue
        if c == ")":
            if not stack:
                return None
            prev = stack.pop()
            i += 1
            continue
        if c.isdigit():
            d = int(c)
            if d in rings:
                u, order = rings.pop(d)
                v = prev
                if v is None:
                    return None
                edges.append((u, v, order or pending_bond or 1))
                pending_bond = None
            else:
                if prev is None:
                    return None
                rings[d] = (prev, pending_bond)
                pending_bond = None
            i += 1
            continue
        if c == "%":
            # fermeture à deux chiffres
            d = int(smiles[i+1:i+3])
            if d in rings:
                u, order = rings.pop(d)
                v = prev
                if v is None:
                    return None
                edges.append((u, v, order or pending_bond or 1))
                pending_bond = None
            else:
                rings[d] = (prev, pending_bond)
                pending_bond = None
            i += 3
            continue
        if c == ".":
            # espèces déconnectées : le proxy refuse, avoué
            return None
        return None  # token non prévu — avoué par rejet
    if stack:
        return None
    if rings:
        return None
    return labels, edges

# -------------------------------------------------- sous-graphes connexes ≤ k

def enumerate_occurrences(labels, edges, k=7):
    adj = {}
    for (u, v, o) in edges:
        adj.setdefault(u, []).append((v, o))
        adj.setdefault(v, []).append((u, o))
    for u in adj:
        adj[u].sort()
    seen = set()
    occurrences = []  # (frozenset_nodes, edges_frozenset)
    N = len(labels)
    for start in range(N):
        # DFS de croissance : ensemble connexe courant, ensemble de candidats
        stack = [(frozenset([start]), frozenset())]
        while stack:
            nodes, es = stack.pop()
            key = nodes
            if key in seen:
                continue
            seen.add(key)
            if len(nodes) > 1:
                occurrences.append((nodes, es))
            if len(nodes) >= k:
                continue
            # extensions : arêtes sortantes vers l'extérieur, ordre déterministe
            ext = []
            for u in sorted(nodes):
                for (v, o) in adj.get(u, []):
                    if v not in nodes:
                        ext.append((u, v, o))
            ext.sort()
            for (u, v, o) in ext:
                nn = nodes | {v}
                ne = es | {(u, v, o)}
                stack.append((nn, ne))
    return occurrences

def wl_canonical(nodes, es, labels, rounds=3):
    """Empreinte Weisfeiler-Lehman du petit sous-graphe (invariant pratique)."""
    lab = {u: labels[u] for u in nodes}
    nodes_l = sorted(nodes)
    es_l = sorted(es)
    for _ in range(rounds):
        new = {}
        nbr = {u: [] for u in nodes_l}
        for (u, v, o) in es_l:
            nbr[u].append((lab[v], o))
            nbr[v].append((lab[u], o))
        for u in nodes_l:
            new[u] = lab[u] + "{" + ",".join(sorted(str(t) for t in nbr[u])) + "}"
        lab = new
    parts = sorted(lab[u] for u in nodes_l)
    edg = sorted(sorted([lab[u], lab[v]]) + [str(o)] for (u, v, o) in es_l)
    return "|".join(parts) + "||" + ";".join(",".join(e) for e in edg)

# ------------------------------------------------------- assemblage glouton

def assembly_proxy(labels, edges, k=7):
    N = len(labels)
    if N == 0:
        return None
    if N == 1:
        return {"iap": 0, "patterns": 0, "blocks": 1}
    occ = enumerate_occurrences(labels, edges, k)
    # grouper par empreinte canonique
    groups = {}
    for (nodes, es) in occ:
        h = wl_canonical(nodes, es, labels)
        groups.setdefault(h, []).append((nodes, es))
    # motifs candidats : empreintes avec ≥ 2 occurrences
    cands = []
    for h, lst in groups.items():
        if len(lst) >= 2:
            cands.append((h, lst))
    used = set()
    chosen = []  # (empreinte, m, s)
    while True:
        best = None  # (economie, m, s, h, occs)
        for h, lst in cands:
            s = len(lst[0][0])
            # occurrences disjointes gloutonnes dans l'ordre de la liste (déterministe)
            m = 0
            taken = []
            local_used = set()
            for (nodes, es) in lst:
                if nodes & used or nodes & local_used:
                    continue
                m += 1
                taken.append(nodes)
                local_used |= nodes
            if m >= 2:
                eco = (m - 1) * (s - 1)
                if best is None or eco > best[0] or (eco == best[0] and h < best[3]):
                    best = (eco, m, s, h, local_used, taken)
        if best is None:
            break
        eco, m, s, h, local_used, taken = best
        if eco <= 0:
            break
        used |= local_used
        chosen.append((h, m, s))
    # blocs : occurrences retenues + atomes restants
    nb_occ = sum(m for (_, m, _) in chosen)
    leftovers = N - len(used)
    B = nb_occ + leftovers
    iap = sum(s - 1 for (_, _, s) in chosen) + sum(m - 1 for (_, m, _) in chosen) + (B - 1)
    return {"iap": iap, "patterns": len(chosen), "blocks": B,
            "details": [{"m": m, "s": s} for (_, m, s) in chosen]}

# ------------------------------------------------------------------ pipeline

NAMES = [
    ("eau",              "water",           "abio_simple"),
    ("dioxyde_de_carbone","carbon dioxide",  "abio_simple"),
    ("methane",          "methane",          "abio_simple"),
    ("ammoniac",         "ammonia",          "abio_simple"),
    ("formaldehyde",     "formaldehyde",     "abio_simple"),
    ("benzene",          "benzene",          "abio_aromatique"),
    ("naphtalene",       "naphthalene",     "abio_aromatique"),
    ("anthracene",       "anthracene",      "abio_aromatique"),
    ("phenanthrene",     "phenanthrene",    "abio_aromatique"),
    ("pyrene",           "pyrene",           "abio_aromatique"),
    ("coronene",         "coronene",         "abio_aromatique"),
    ("glycine",          "glycine",          "metabolite"),
    ("uree",             "urea",            "metabolite"),
    ("acide_pyruvique",  "pyruvic acid",     "metabolite"),
    ("acide_lactique",   "lactic acid",     "metabolite"),
    ("acide_citrique",   "citric acid",     "metabolite"),
    ("glucose",          "glucose",         "metabolite"),
    ("adenosine",        "adenosine",        "metabolite"),
    ("caffeine",         "caffeine",        "bio_complexe"),
    ("cholesterol",      "cholesterol",     "bio_complexe"),
    ("dopamine",         "dopamine",         "bio_complexe"),
    ("serotonine",       "serotonin",        "bio_complexe"),
    ("penicilline_G",    "penicillin g",     "bio_complexe"),
    ("amoxicilline",     "amoxicillin",     "bio_complexe"),
    ("heme",             "heme",            "bio_complexe"),
    ("atp",              "atp",             "bio_complexe"),
    ("beta_cyclodextrine","beta-cyclodextrin","repetitif"),
    ("saccharose",       "sucrose",         "repetitif"),
    ("maltose",          "maltose",         "repetitif"),
]

def main():
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_cache.json")
    if not os.path.exists(data_path):
        sys.stderr.write("data_cache.json absent : lancer fetch_data.py d'abord.\n")
        sys.exit(2)
    with open(data_path, "r", encoding="utf-8") as f:
        envelope = json.load(f)
    cache = envelope.get("cache", {})
    if not cache:
        sys.stderr.write("data_cache.json sans entrée : refaire fetch_data.py.\n")
        sys.exit(2)

    results = []
    echecs = []
    for (fr, en, classe) in NAMES:
        ent = cache.get(en)
        if ent is None or "smiles" not in ent:
            echecs.append({"nom": en, "cause": "nom non résolu ou sans SMILES"})
            continue
        smiles = ent["smiles"]
        parsed = parse_smiles(smiles)
        if parsed is None:
            echecs.append({"nom": en, "cause": "SMILES hors sous-ensemble du parseur",
                           "smiles": smiles})
            continue
        labels, edges = parsed
        r = assembly_proxy(labels, edges)
        results.append({
            "nom": fr, "source_nom": en, "classe": classe,
            "titre": ent.get("titre"), "formule": ent.get("formule"),
            "masse": ent.get("masse"),
            "smiles": smiles, "atomes_lourds": len(labels),
            "iap": r["iap"], "motifs": r["patterns"], "blocs": r["blocks"],
            "details": r.get("details", []),
        })

    # lecture du seuil entre classes : médiane et bornes par classe
    classes = {}
    for r in results:
        classes.setdefault(r["classe"], []).append(r["iap"])
    stats = {}
    for cl, vals in classes.items():
        vals = sorted(vals)
        n = len(vals)
        med = vals[n // 2] if n % 2 == 1 else (vals[n // 2 - 1] + vals[n // 2]) / 2
        stats[cl] = {"min": vals[0], "max": vals[-1], "mediane": med, "n": n,
                     "valeurs": vals}

    out = {
        "session": "recherche-vie item 01 — le seuil d'assemblage lu en proxy",
        "date": "2026-12-01",
        "methode": "proxy IAP : sous-graphes connexes ≤ 7 atomes, empreinte WL "
                   "3 tours, assemblage glouton (économie (m-1)(s-1), "
                   "déterminisme par empreinte lexicographique) ; SMILES "
                   "canoniques PubChem fetchés par nom, stéréochimie ignorée, "
                   "espèces déconnectées rejetées, limites avouées dans la "
                   "tête du script",
        "source": "PubChem PUG REST (NCBI), fetch du 1er décembre 2026, "
                  "propriétés Title/MolecularFormula/MolecularWeight/"
                  "CanonicalSMILES",
        "resultats": results,
        "stats_par_classe": stats,
        "echecs": echecs,
        "item_04_trace": None,  # rempli ci-dessous
    }

    # Item 04 (récurrent) — l'instance mesurée en trace : cette sortie même.
    blob = json.dumps(out, sort_keys=True, ensure_ascii=False, indent=1)
    import hashlib
    trace = {
        "octets_de_la_sortie_sans_la_trace": len(blob.encode("utf-8")),
        "molecules_rendues": len(results),
        "echecs_avoues": len(echecs),
        "segment": "instance née ce tour, morte à sa fin (29n) ; la trace "
                   "publiée est le seul segment qui persiste",
    }
    out["item_04_trace"] = trace

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "sortie_compute.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=False)
    md5 = hashlib.md5(open(out_path, "rb").read()).hexdigest()

    # lecture humaine, nombres portés par des lignes
    print("IAP par molécule (atomes lourds, motifs, blocs) :")
    for r in results:
        print("  %-19s %-15s N=%2d  IAP=%2d  motifs=%d  blocs=%d"
              % (r["nom"], r["classe"], r["atomes_lourds"], r["iap"],
                 r["motifs"], r["blocs"]))
    print()
    print("Lecture par classe :")
    for cl, s in stats.items():
        print("  %-15s n=%d  min=%d  médiane=%s  max=%d"
              % (cl, s["n"], s["min"], s["mediane"], s["max"]))
    print()
    if echecs:
        print("Échecs avoués :")
        for e in echecs:
            print("  %s : %s" % (e["nom"], e["cause"]))
    print()
    print("md5 de sortie_compute.json :", md5)
    print("Chasteté maintenue : le compute établit la présence, jamais l'absence.")

if __name__ == "__main__":
    main()
