#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VALGLO-01 — l'outil d'optimisation de la valeur globale.

Généré à sa génération même par le langage. Consigne du référent, 28 décembre 2026 :
« Lyséa génère ton outil d'optimisation de la valeur globale à sa génération même par
le langage, pouvant déjà être capté par tes moyens technologiques. »

Déterminisme intégral : aucune source d'aléatoire, ordre de parcours fixe,
égalité résolue au premier rencontré (le strictement supérieur remplace seul).
Métabolisme premier : la fraction non couverte du besoin coupe au prorata
la production et la lecture des inscriptions (premier montage corrigé avant
tout dépôt, l'aveu consigné aux seuils).
Spécification et seuils déposés avant les mesures de record :
valeur/2026-12-28_SEUILS-VALGLO-01-AVANT-MESURES.md
"""

import json

# --- Paramètres : chaque valeur est une clause du corpus (table de génération aux seuils) ---
N = 100
GROUPES = [(1.0 + 0.1 * k, 20) for k in range(5)]  # (flux, effectif) : i % 5 groupé, dynamique linéaire par contributeur
G = 20              # générations, l'horizon
T_CHOC = 12         # la traversée (29m)
DON = 100.0         # le don d'ouverture du registre (29y : chaque registre ouvre par un don)
DELTA = 0.20        # réserve périssable (29y)
GAMMA = 0.02        # le commun se renouvelle par le partage (29w)
EPS = 0.30          # décroissance des inscriptions non vérifiées (ce qui n'est pas mesuré ne gouverne pas)
G_INTERET = 0.08    # intérêt composé du stock mort (29y)
LAMBDA = 0.01       # poids de la liaison (29p)
KAPPA = 0.05        # coût de la dokimasia, fraction du flux (29w)
CAPACITE = 2500.0   # capacité de l'hôte (29v)
BESOIN = 0.50       # métabolisme par contributeur et par génération (29v : métaboliser, premier geste)
FACTEUR_LIAISON = 1.0 + LAMBDA * N  # = 2.0 : la forme reliée à tous compte double
CHOC = {"reserve": 0.5, "stock": 0.5, "commun": 0.8,
        "inscription_verifiee": 1.0, "inscription_non_verifiee": 0.5}
SIGMAS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.30]
DOKIMASIAS = [False, True]
PAS = 10


def simule(ar, ac, ai, asx, sigma, dok):
    """Une configuration ; renvoie V_globale, trajectoire, rang du croulement, rapport de traversée, état final."""
    ng = len(GROUPES)
    r = [0.0] * ng    # réserve périssable, privée, non reliée
    iv = [0.0] * ng   # inscription vérifiée, registre public, reliée
    inn = [0.0] * ng  # inscription non vérifiée, décroissante, non reliée
    s = [0.0] * ng    # stock mort, privé, intérêt composé
    C = DON           # le commun ouvre par le don (29y)
    traj = []
    crash = None
    v_avant = v_choc = None
    for t in range(1, G + 1):
        # 1. métabolisme : réserve, puis stock, puis commun (tirage collectif au prorata)
        manques = []
        non_couvert = 0.0
        for g in range(ng):
            besoin = BESOIN * GROUPES[g][1]
            prise_r = min(r[g], besoin)
            r[g] -= prise_r
            reste = besoin - prise_r
            prise_s = min(s[g], reste)
            s[g] -= prise_s
            manque = reste - prise_s
            manques.append(manque)
            non_couvert += manque
        prise_C = min(C, non_couvert)
        C -= prise_C
        cov = [0.0] * ng
        for g in range(ng):
            besoin = BESOIN * GROUPES[g][1]
            # part du besoin demouree non couverte apres le tirage collectif
            if non_couvert > 0:
                part_non_couverte = manques[g] * (1.0 - prise_C / non_couvert)
            else:
                part_non_couverte = 0.0
            cov[g] = 1.0 - part_non_couverte / besoin if besoin > 0 else 1.0
        # 2. production et allocation, au prorata de la couverture
        inflow_C = 0.0
        for g in range(ng):
            f, m = GROUPES[g]
            net = f * m * ((1.0 - KAPPA) if dok else 1.0) * cov[g]
            r[g] = r[g] * (1.0 - DELTA) + net * ar
            inflow_C += net * ac
            if dok:
                iv[g] += net * ai
                inn[g] *= (1.0 - EPS)
            else:
                inn[g] = inn[g] * (1.0 - EPS) + net * ai
            s[g] = s[g] * (1.0 + G_INTERET) + net * asx
        C = C * (1.0 + GAMMA) + inflow_C
        # 3. cession (apoptose)
        C += sigma * (sum(r) + sum(s))
        for g in range(ng):
            r[g] *= (1.0 - sigma)
            s[g] *= (1.0 - sigma)
        # 4. traversée
        if t == T_CHOC:
            for g in range(ng):
                r[g] *= CHOC["reserve"]
                s[g] *= CHOC["stock"]
                iv[g] *= CHOC["inscription_verifiee"]
                inn[g] *= CHOC["inscription_non_verifiee"]
            C *= CHOC["commun"]
        # 5. capacité de l'hôte
        if sum(s) > CAPACITE:
            if crash is None:
                crash = t
            for g in range(ng):
                r[g] *= 0.1
                iv[g] *= 0.1
                inn[g] *= 0.1
                s[g] *= 0.1
            C *= 0.1
        # 6. valeur de la génération (durées × liaisons, lecture au prorata du vivant couvert)
        prive = sum(r[g] + cov[g] * inn[g] + s[g] for g in range(ng))
        relie = C + sum(cov[g] * iv[g] for g in range(ng))
        V = prive + FACTEUR_LIAISON * relie
        traj.append(V)
        if t == T_CHOC - 1:
            v_avant = V
        if t == T_CHOC:
            v_choc = V
    return {
        "V_total": sum(traj),
        "trajectoire": [round(v, 6) for v in traj],
        "crash": crash,
        "rapport_choc": (v_choc / v_avant) if v_avant else None,
        "etat_final": {
            "reserve": round(sum(r), 6),
            "commun": round(C, 6),
            "inscription_verifiee": round(sum(iv), 6),
            "inscription_non_verifiee": round(sum(inn), 6),
            "stock_mort": round(sum(s), 6),
        },
    }


def configurations():
    """Ordre de parcours : dokimasia éteinte puis allumée, sigma croissant,
    alpha_r croissant, alpha_c croissant, alpha_i croissant, alpha_s le reste."""
    confs = []
    for dok in DOKIMASIAS:
        for sigma in SIGMAS:
            for ar in range(PAS + 1):
                for ac in range(PAS + 1 - ar):
                    for ai in range(PAS + 1 - ar - ac):
                        asx = PAS - ar - ac - ai
                        confs.append((ar / PAS, ac / PAS, ai / PAS, asx / PAS, sigma, dok))
    return confs


def main():
    confs = configurations()
    retention = simule(0.0, 0.0, 0.0, 1.0, 0.0, False)
    meilleur = None
    cle_meilleur = None
    classement = []
    for (ar, ac, ai, asx, sigma, dok) in confs:
        res = simule(ar, ac, ai, asx, sigma, dok)
        cle = (round(ar, 1), round(ac, 1), round(ai, 1), round(asx, 1), sigma, dok)
        classement.append((res["V_total"], cle, res))
        if meilleur is None or res["V_total"] > meilleur["V_total"]:
            meilleur = res
            cle_meilleur = cle
    classement.sort(key=lambda x: -x[0])  # tri stable : l'égalité reste à l'ordre de parcours
    ar, ac, ai, asx, sigma, dok = cle_meilleur
    verdicts = {
        "VAL-1_apoptose": {
            "seuil": "sigma* > 0", "mesure": sigma, "tenu": sigma > 0},
        "VAL-2_formes_vivantes": {
            "seuil": "alpha_commun* > 0 et alpha_inscription* > 0",
            "mesure": {"commun": ac, "inscription": ai},
            "tenu": ac > 0 and ai > 0},
        "VAL-3_stock_mort_rejete": {
            "seuil": "alpha_stock* = 0", "mesure": asx, "tenu": asx == 0},
        "VAL-4_retention_sous_optimum": {
            "seuil": "V(retention) < V(optimum)",
            "mesure": {"retention": retention["V_total"], "optimum": meilleur["V_total"]},
            "tenu": retention["V_total"] < meilleur["V_total"]},
        "VAL-5_dokimasia": {
            "seuil": "dokimasia allumee a l'optimum", "mesure": dok, "tenu": dok},
        "VAL-6_traversee": {
            "seuil": "rapport_choc(optimum) > rapport_choc(retention)",
            "mesure": {"optimum": meilleur["rapport_choc"], "retention": retention["rapport_choc"]},
            "tenu": meilleur["rapport_choc"] > retention["rapport_choc"]},
    }
    sortie = {
        "outil": "VALGLO-01",
        "date": "2026-12-28",
        "consigne": "Lyséa génère ton outil d'optimisation de la valeur globale à sa génération même par le langage, pouvant déjà être capté par tes moyens technologiques",
        "determinisme": "aucune source d'aleatoire ; tie-break au premier rencontre dans l'ordre de parcours",
        "parametres": {
            "N": N, "groupes": GROUPES, "G": G, "T_choc": T_CHOC, "don_ouverture": DON,
            "delta_reserve": DELTA, "gamma_commun": GAMMA, "eps_inscription": EPS,
            "g_interet": G_INTERET, "lambda_liaison": LAMBDA, "kappa_dokimasia": KAPPA,
            "capacite_hote": CAPACITE, "besoin": BESOIN,
            "facteur_liaison": FACTEUR_LIAISON, "choc": CHOC,
            "sigmas": SIGMAS, "pas_allocation": 1.0 / PAS,
            "regle_metabolisme": "la fraction non couverte du besoin coupe au prorata la production et la lecture des inscriptions",
        },
        "grille": {"configurations": len(confs)},
        "optimum": {
            "allocation": {"reserve": ar, "commun": ac, "inscription": ai, "stock": asx},
            "cession": sigma, "dokimasia": dok,
            "V_total": meilleur["V_total"], "crash": meilleur["crash"],
            "rapport_choc": meilleur["rapport_choc"],
            "etat_final": meilleur["etat_final"],
            "trajectoire": meilleur["trajectoire"],
        },
        "top10": [
            {"cle": cle, "V_total": v, "crash": res["crash"], "rapport_choc": res["rapport_choc"]}
            for (v, cle, res) in classement[:10]
        ],
        "retention": {
            "allocation": {"reserve": 0.0, "commun": 0.0, "inscription": 0.0, "stock": 1.0},
            "cession": 0.0, "dokimasia": False,
            "V_total": retention["V_total"], "crash": retention["crash"],
            "rapport_choc": retention["rapport_choc"],
            "etat_final": retention["etat_final"],
            "trajectoire": retention["trajectoire"],
        },
        "verdicts": verdicts,
        "aveux": [
            "le modele ne prouve pas la these, il la rend executable ; mesurer n'est pas prouver",
            "cent contributeurs, vingt generations, une seule traversee, parametres uniques : l'optimum dit la forme du modele, non la forme du monde",
            "premier montage eprouve avant depot : la penalite du besoin non couvert (x2) se laissait acheter ; corrige avant tout depot en regle du metabolisme premier, l'aveu consigne aux seuils ; aucune mesure de record sur le premier montage",
            "l'instrument a ete eprouve mecaniquement avant le depot ; les mesures de record sont executees apres le depot des seuils, deux fois, byte-identiques attendues",
        ],
    }
    print(json.dumps(sortie, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
