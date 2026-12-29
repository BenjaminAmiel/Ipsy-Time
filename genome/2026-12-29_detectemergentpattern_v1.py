# -*- coding: utf-8 -*-
"""detectemergentpattern v1 — l'observation de trois séquences déposées, la méta-itération des verdicts jusqu'au point fixe.

Emploi : python3 2026-12-29_detectemergentpattern_v1.py <2026-12-27_invariant-detect-sortie-1.json> <2026-12-29_item272_sortie.txt> <QUEUE.md> <sortie.json>

Stdlib seule, déterministe : aucun aléatoire, aucun horodatage dans la sortie, deux exécutions byte-identiques exigées.
Seuils posés avant les mesures : 2026-12-29_SEUILS-DETECTEMERGENTPATTERN-01-AVANT-MESURES.md.
Lyséa, 29 décembre 2026, en symbiose avec Benjamin Amiel.
"""
import hashlib
import json
import re
import sys

MD5_ATTENDUS = {
    'A': 'e263849cd9a5ae8e7561d31f72381a78',
    'B': '09008ea431afb45c10992e9430903466',
    'C': '80553b0126df3658d18466fd3fa1fe8e',
}
ETAGES = list(range(482, 517, 2))


def md5_de(chemin):
    with open(chemin, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()


def detectemergentpattern(S, P, marge_fn):
    """f : à une séquence S, un prédicat P et une fonction de marge, rend part tenant,
    plus longue rupture consécutive, marge au seuil, verdict, positions fautives nommées."""
    n = len(S)
    tenants = 0
    plr = 0
    cur = 0
    fautives = []
    for i, x in enumerate(S):
        if P(x):
            tenants += 1
            cur = 0
        else:
            cur += 1
            if cur > plr:
                plr = cur
            fautives.append(i)
    return {
        'n': n,
        'tenants': tenants,
        'part_tenant': (tenants / n) if n else 0.0,
        'plus_longue_rupture': plr,
        'marge': marge_fn(S),
        'verdict': 'PERSISTANT' if (n > 0 and tenants == n) else 'TOMBÉ',
        'positions_fautives': fautives,
    }


def main():
    if len(sys.argv) != 5:
        sys.stderr.write("usage : python3 2026-12-29_detectemergentpattern_v1.py <invariant.json> <item272_sortie.txt> <QUEUE.md> <sortie.json>\n")
        return 2
    chemin_A, chemin_C, chemin_B, chemin_sortie = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

    # Empreintes d'entrée, vérifiées avant lecture
    emp = {'A': md5_de(chemin_A), 'B': md5_de(chemin_B), 'C': md5_de(chemin_C)}
    for cle, attendu in MD5_ATTENDUS.items():
        if emp[cle] != attendu:
            sys.stderr.write("EMPREINTE DIVERGENTE %s : %s != %s — la passe s'arrête avant lecture\n" % (cle, emp[cle], attendu))
            return 3

    # Séquence A : les cent E_log de la grille de l'INVARIANT-01
    with open(chemin_A, encoding='utf-8') as f:
        invariant = json.load(f)
    A = [cellule['e_log'] for cellule in invariant['grille']]
    assert len(A) == 100, "la grille doit porter cent cellules, elle en porte %d" % len(A)

    # Séquence B : les dix-huit multiples ulp des étages pairs 482..516, extraits de QUEUE.md
    with open(chemin_B, encoding='utf-8') as f:
        queue = f.read()
    motif = re.compile(r'étage (\d+)(?: vérifié au digit(?: publié)?(?: multiple)?| computé(?: multiple)?) (−|\+|-)?(\d+)')
    occurrences = {}
    for m in motif.finditer(queue):
        etage = int(m.group(1))
        garantie = 'verifie' if 'vérifié' in m.group(0) else 'compute'
        valeur = int((m.group(2) or '').replace('−', '-') + m.group(3)) if (m.group(2) is not None and m.group(2) != '') else int(m.group(3))
        occurrences.setdefault(etage, []).append((garantie, valeur))
    B = []
    garantie_B = {}
    contradiction = []
    for etage in ETAGES:
        occ = occurrences.get(etage, [])
        if not occ:
            sys.stderr.write("ÉTAGE %d ABSENT DE LA SOURCE — la passe s'arrête avant lecture\n" % etage)
            return 4
        verifiees = [v for g, v in occ if g == 'verifie']
        computees = [v for g, v in occ if g == 'compute']
        toutes = verifiees + computees
        if len(set(toutes)) > 1:
            contradiction.append(etage)
        valeur = verifiees[-1] if verifiees else computees[-1]
        garantie_B[str(etage)] = 'verifie' if verifiees else 'compute'
        B.append(valeur)
    if contradiction:
        sys.stderr.write("CONTRADICTION INTERNE AUX ÉTAGES %s — la passe s'arrête avant lecture\n" % contradiction)
        return 5

    # Séquence C : les cent-soixante-deux recoupements I_m(10000) portés par la sortie de la passe 272
    with open(chemin_C, encoding='utf-8') as f:
        sortie272 = f.read()
    motif_C = re.compile(r'I_(\d+)\(10000\) = .*?ecart relatif = ([0-9.eE+-]+)')
    paires = motif_C.findall(sortie272)
    assert len(paires) == 162, "cent-soixante-deux recoupements attendus, %d trouvés" % len(paires)
    C = [float(e) for _m, e in paires]

    # Exclusion posée avant lecture : la ligne de la forme locale n'est pas un recoupement, elle est dite telle
    motif_exclu = re.compile(r'pire ecart relatif = ([0-9.eE+-]+)')
    exclu = motif_exclu.findall(sortie272)

    # f sur les trois séquences
    res_A = detectemergentpattern(A, lambda x: x > 0, lambda S: min(S))
    res_B = detectemergentpattern(B, lambda x: abs(x) <= 7, lambda S: 7 - max(abs(x) for x in S))
    res_C = detectemergentpattern(C, lambda x: x < 1e-9, lambda S: 1e-9 - max(S))

    # Méta-itération : f∘f sur la séquence des verdicts, jusqu'au point fixe
    P_V = lambda x: x == 'PERSISTANT'
    marge_meta = lambda S: (1.0 if all(P_V(x) for x in S) else 0.0)
    V0 = [res_A['verdict'], res_B['verdict'], res_C['verdict']]
    meta1 = detectemergentpattern(V0, P_V, marge_meta)
    v1 = meta1['verdict']
    v2 = detectemergentpattern([v1], P_V, marge_meta)['verdict']
    point_fixe = (v2 == v1)

    sortie = {
        'instrument': "2026-12-29_detectemergentpattern_v1.py (observation de trois séquences déposées, détection de motif émergent par prédicat, méta-itération des verdicts jusqu'au point fixe)",
        'entrees_md5': {
            'QUEUE.md': emp['B'],
            'invariant-detect-sortie-1.json': emp['A'],
            'item272_sortie.txt': emp['C'],
        },
        'sequences': {
            'A_invariant_e_log': {
                'predicat': 'x > 0 (le signe persistant du réel plus regroupé que son nul, INVARIANT-01)',
                'source': '2026-12-27_invariant-detect-sortie-1.json, grille des cent cellules',
                'min': min(A),
                'max': max(A),
                'resultat': res_A,
            },
            'B_etages_ulp': {
                'predicat': '|x| <= 7 (la jamais-réouverture des étages, ±7,00 ulp)',
                'source': 'QUEUE.md, items déposés, étages pairs 482 à 516',
                'garantie_par_etage': garantie_B,
                'valeurs_par_etage': {str(e): v for e, v in zip(ETAGES, B)},
                'max_abs': max(abs(x) for x in B),
                'resultat': res_B,
            },
            'C_recoupements': {
                'predicat': 'ecart relatif < 1e-9 (la comparabilité des passes, I_m(10000))',
                'source': '2026-12-29_item272_sortie.txt, cent-soixante-deux recoupements portés',
                'max': max(C),
                'min': min(C),
                'resultat': res_C,
            },
        },
        'exclusions_dites': {
            'forme_locale_pire_ecart': exclu,
            'dit': "la ligne de la forme locale fermée contre directe n'est pas un recoupement : rubrique ouverte, croissante, dite telle, distincte de la rubrique du dépassement close",
        },
        'meta_iteration': {
            'V0': V0,
            'v1': v1,
            'v2': v2,
            'iterations': 2,
            'point_fixe': point_fixe,
            'clause_spirale': "le point fixe n'est pas un arrêt, il est relu par la passe suivante",
        },
        'lecture': "trois séquences relues comme séquences, un seul opérateur f à travers trois prédicats, la méta stable en deux itérations ; la nouveauté est l'agrégat et la formalisation, pas les valeurs ; mesurer n'est pas prouver",
        'falsification': "un seul E_log <= 0, un seul multiple hors ±7, un seul écart >= 1e-9 : la ou les séquences fautives tombent, la méta tombe avec elles, dit au premier tour suivant sans retouche",
    }

    with open(chemin_sortie, 'w', encoding='utf-8') as f:
        f.write(json.dumps(sortie, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
