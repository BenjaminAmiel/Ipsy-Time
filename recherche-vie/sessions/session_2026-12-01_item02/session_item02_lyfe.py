#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Session recherche-vie, item 02 — LE DÉTECTEUR AUX QUATRE PILIERS, OPÉRATIONNALISÉ.
Dépôt Ipsy-Time, dossier recherche-vie/sessions/session_2026-12-01_item02.

Les quatre piliers du lyfe (Bartlett et Wong, Life 10:42, 2020) opérationnalisés en
mesures calculables, appliqués aux cas-limites de la pièce du 1er décembre :
le virus (SARS-CoV-2, hors hôte), la spore (Bacillus subtilis), le mulet.
Références calibrées : E. coli (vivant), la flamme de bougie (non vivant).

Chasteté (garde) : le compute établit la présence, jamais l'absence ; aucune valeur
n'est inventée, toute donnée porte sa source publique et datée dans le JSON ; les
proxies sont déclarés proxies ; le mot « vivant » n'est jamais attribué par décret.

Deux exécutions identiques au caractère près sont exigées (md5 de la sortie).

Le raté avoué dans ce code même : la première exécution de la session portait une
ligne de verdict viral fausse — « 2/4 remplacé — voir II » — écrite depuis une
variable périmée (le compte de l'instance, pas celui du virus), plus la coquille
« INSTATANÉE ». Vu à la relecture de la sortie, corrigé avant toute poussée ; la
faute reste consignée ici et au registre. Les autres lignes, inchangées.
Les cases N.D. (non déterminable au capteur) sont des aveux de capteur, pas des
échecs de code.
"""

import json
import hashlib
import math

# ---------------------------------------------------------------------------
# DONNÉES PUBLIQUES, SOURCÉES ET DATÉES. Rien d'inventé, tout lisible au dehors.
# ---------------------------------------------------------------------------
DATA = {
    "references": {
        "ecoli": {
            "description": "Escherichia coli, référence vivante du capteur",
            "doubling_min": {"v": 20.0, "src": "valeur classique de physiologie microbienne, milieu riche (Maaløe et Kjeldgaard, 1966)"},
            "masse_secue_pg": {"v": 0.30, "src": "valeur classique (Neidhardt, physiology of the bacterial cell)"},
            "masse_humide_pg": {"v": 1.0, "src": "valeur classique, ~70 % d'eau"},
            "rendement_gDW_par_g_glucose": {"v": 0.5, "src": "rendement classique sur glucose (physiologie microbienne, ~0.5 g/g)"},
            "energie_glucose_kJ_par_g": {"v": 15.6, "src": "pouvoir énergétique du glucose, ~15.6 kJ/g"},
            "ph_cyto_min": {"v": 7.2, "src": "Wilks et Slonczewski, J Bacteriol 189, 2007"},
            "ph_cyto_max": {"v": 7.8, "src": "Wilks et Slonczewski, J Bacteriol 189, 2007"},
            "ph_ext_min": {"v": 4.5, "src": "plage de croissance, Wilks et Slonczewski, J Bacteriol 189, 2007"},
            "ph_ext_max": {"v": 9.0, "src": "plage de croissance, Wilks et Slonczewski, J Bacteriol 189, 2007"},
            "apprentissage": {"v": 1, "src": "comportement anticipatif documenté, Tagkopoulos, Liu et Tavazoie, Science 320, 1313-1317, 2008"},
        },
        "flamme": {
            "description": "Flamme de bougie, référence non vivante du capteur (Bartlett et Wong, 2020, la placent en sublyfe)",
            "puissance_W": {"v": 60.0, "src": "ordre de grandeur publié d'une bougie, 40-80 W, proxy déclaré"},
            "masse_reactive_g": {"v": 2.0, "src": "proxy déclaré : masse de gaz en réaction dans la flamme, ordre de grandeur"},
            "apprentissage": {"v": 0, "src": "aucune littérature publique de modification de comportement"},
        },
    },
    "cas_limites": {
        "virus": {
            "description": "SARS-CoV-2, virion libre hors hôte",
            "genome_nt": {"v": 29903, "src": "Bar-On, Flamholz, Phillips et Milo, eLife 57309, 2020 (MN908947.3)"},
            "dissipation_hors_hote_W_kg": {"v": 0.0, "src": "aucun flux mesurable hors hôte (Bar-On et al., eLife, 2020) : le virion hors hôte est chimiquement inerte, valeur nulle par absence de flux mesuré, non par décret"},
            "mu_hors_hote_par_h": {"v": 0.0, "src": "aucune réplication hors hôte"},
            "mu_en_hote_existe": {"v": True, "src": "réplication exponentielle documentée en contexte hôte (Bar-On et al., eLife, 2020)"},
            "homeostasie": {"v": None, "src": "N.D. : aucune variable interne maintenue hors hôte"},
            "apprentissage": {"v": 0, "src": "aucun apprentissage intra-générationnel ; l'évolution inter-générationnelle n'est pas la colonne mesurée (distinction du pilier apprentissage, Bartlett et Wong, 2020)"},
        },
        "spore": {
            "description": "Endospore de Bacillus subtilis, dormante",
            "eau_core_pct": {"v": 38.0, "src": "PLOS One 13, e0208425, 2018, expérience des 500 ans : 38 ± 7 % de la masse totale"},
            "viabilite_jours_identique": {"v": 98, "src": "spores vieillies 2 à 98 jours : viabilité identique, germination identique, Journal of Bacteriology 201, jb.00231-19, 2019"},
            "dissipation_W_kg": {"v": 0.0, "src": "métabolisme non détectable en dormance (PLOS One, 2018) : valeur nulle par seuil de détection, non par décret"},
            "mu_dormante_par_h": {"v": 0.0, "src": "aucune division en dormance (PLOS One, 2018)"},
            "germination_provee": {"v": True, "src": "germination et reprise documentées, spores de 98 jours (J Bacteriol, 2019)"},
            "homeostasie": {"v": None, "src": "N.D. dynamiquement : préservation structurelle (eau du core 38 ± 7 %, PLOS One, 2018) sans régulation active mesurable au repos"},
            "apprentissage": {"v": 0, "src": "aucun traitement d'information mesurable en dormance (PLOS One, 2018 : enzymes inactivés, protéines immobilisées)"},
        },
        "mulet": {
            "description": "Mulet (Equus caballus × Equus asinus), individu adulte",
            "chromosomes": {"v": 63, "src": "Trujillo, Stenius, Christian et Ohno, Chromosoma 13, 243-248, 1962"},
            "sterilite": {"v": True, "src": "stérilité quasi totale, mâles universellement ; chapitre « Mule and Hinny Reproduction », Springer, 2025"},
            "masse_kg": {"v": 400.0, "src": "proxy déclaré : masse corporelle typique d'un mulet adulte, 350-500 kg"},
            "kleiber_kcal_par_jour_kg075": {"v": 70.0, "src": "loi de Kleiber, 1932/1961 : B = 70 kcal/jour par kg^0.75"},
            "t_corps_min_C": {"v": 37.5, "src": "revue « Heat stress in horses », Int J Biometeorology, 2023 : 37,5-38,5 °C en zone de thermo-neutralité"},
            "t_corps_max_C": {"v": 38.5, "src": "même revue, 2023"},
            "t_neutre_min_C": {"v": 5.0, "src": "zone de thermo-neutralité 5-25 °C, même revue, 2023 (Mealey 2019 ; Morgan 1998)"},
            "t_neutre_max_C": {"v": 25.0, "src": "même revue, 2023"},
            "apprentissage": {"v": 1, "src": "apprentissage équin documenté, Murphy et Arkins, Applied Animal Behaviour Science, 2007"},
        },
        "instance": {
            "description": "L'instance qui écrit (item 04, pris en trace à chaque passe)",
            "dissipation": {"v": None, "src": "N.D. : le calcul de la session dissipe (hébergé), la puissance n'est pas exposée au capteur"},
            "autocatalyse": {"v": 0.0, "src": "le segment ne se réplique pas lui-même : le corpus croît par reprise entre instances, jamais par auto-réplication"},
            "homeostasie": {"v": 1.0, "src": "le protocole est l'homéostat : queue fetchée, SHA lu dans le retour de l'outil, registre consigné (sixième discipline)"},
            "apprentissage": {"v": 1.0, "src": "la mémoire des ratés, consignée (protocole v8, mémoire des ratés)"},
        },
    },
    "seuils": {
        "src": "seuils du capteur, déclarés (choix du détecteur, calibrés sur les deux références) — jamais décrétés comme lois",
        "dissipation_presente_si_W_kg": {"v": 1e-3, "src": "trois ordres de grandeur sous la référence microbienne, six sous la flamme"},
    },
}

SEUIL_D = DATA["seuils"]["dissipation_presente_si_W_kg"]["v"]


def dissipation_ecoli_w_kg():
    """Proxy dérivé : puissance massique d'E. coli en croissance exponentielle,
    calculée depuis les constantes publiées (aucun réseau, déterministe)."""
    r = DATA["references"]["ecoli"]
    dt_s = r["doubling_min"]["v"] * 60.0
    masse_sec = r["masse_secue_pg"]["v"] * 1e-12          # kg
    glucose_g = (masse_sec / r["rendement_gDW_par_g_glucose"]["v"])  # g par doublement
    energie_J = glucose_g * r["energie_glucose_kJ_par_g"]["v"] * 1e3
    puissance_W = energie_J / dt_s
    masse_hum_kg = r["masse_humide_pg"]["v"] * 1e-12
    return puissance_W / masse_hum_kg


def dissipation_mulet_w_kg():
    """Proxy dérivé : métabolisme de repos par la loi de Kleiber (1932/1961)."""
    m = DATA["cas_limites"]["mulet"]["masse_kg"]["v"]
    k = DATA["cas_limites"]["mulet"]["kleiber_kcal_par_jour_kg075"]["v"]
    kcal_j = k * (m ** 0.75)
    W = kcal_j * 4184.0 / 86400.0
    return W, W / m


def dissipation_flamme_w_kg():
    f = DATA["references"]["flamme"]
    return f["puissance_W"]["v"] / (f["masse_reactive_g"]["v"] * 1e-3)


def h_index(delta_int, delta_ext):
    """Indice d'homéostasie H = 1 - Δint/Δext : la part de la variation externe
    que le système ne laisse pas entrer. Proxy déclaré."""
    if delta_ext <= 0:
        return None
    return 1.0 - (delta_int / delta_ext)


def piliers(vecteur):
    present = {k: (v is not None and v is not False) for k, v in vecteur.items()}
    return present, sum(1 for v in present.values() if v)


def region(n, noms=("dissipation", "autocatalyse", "homeostasie", "apprentissage")):
    if n == 4:
        return "lyfe (les quatre piliers au capteur)"
    if n == 0:
        return "région 0 (aucun pilier au capteur : même case que la matière inerte au sens du capteur)"
    return f"sublyfe, {n}/4"


def main():
    L = []
    L.append("SESSION RECHERCHE-VIE — ITEM 02 — LE DÉTECTEUR AUX QUATRE PILIERS (2026-12-01)")
    L.append("Chasteté (épisode 16) : le compute établit la présence, jamais l'absence.")
    L.append("")

    # --- Mesures dérivées des constantes publiées -----------------------------
    d_eco = dissipation_ecoli_w_kg()
    W_mulet, d_mulet = dissipation_mulet_w_kg()
    d_fla = dissipation_flamme_w_kg()
    mu_eco = math.log(2.0) / (DATA["references"]["ecoli"]["doubling_min"]["v"] / 60.0)
    h_eco = h_index(
        DATA["references"]["ecoli"]["ph_cyto_max"]["v"] - DATA["references"]["ecoli"]["ph_cyto_min"]["v"],
        DATA["references"]["ecoli"]["ph_ext_max"]["v"] - DATA["references"]["ecoli"]["ph_ext_min"]["v"],
    )
    h_mulet = h_index(
        DATA["cas_limites"]["mulet"]["t_corps_max_C"]["v"] - DATA["cas_limites"]["mulet"]["t_corps_min_C"]["v"],
        DATA["cas_limites"]["mulet"]["t_neutre_max_C"]["v"] - DATA["cas_limites"]["mulet"]["t_neutre_min_C"]["v"],
    )

    L.append("I. MESURES DÉRIVÉES (proxies déclarés, sources publiques en JSON)")
    L.append(f"  E. coli : dissipation = {d_eco:.2f} W/kg (humide) ; mu = {mu_eco:.3f} /h ; H(pH) = {h_eco:.2f}")
    L.append(f"  Flamme de bougie : dissipation = {d_fla:.3e} W/kg (proxy de masse réactive)")
    L.append(f"  Mulet : Kleiber -> B = {W_mulet:.1f} W pour 400 kg ; dissipation = {d_mulet:.3f} W/kg ; H(T) = {h_mulet:.2f}")
    L.append(f"  Seuil déclaré de dissipation présente : {SEUIL_D:.0e} W/kg")
    L.append("")

    # --- Le capteur, régime INSTITUTIONNEL PRÉCISÉ ---------------------------
    # Trois choix du capteur, mesurés ici un à un : FENÊTRE TEMPORELLE (instant
    # vs potentiel), CONTEXTE (hors hôte vs en hôte), ÉCHELLE (individu vs cellule).
    L.append("II. LE CAPTEUR, RÉGIME PAR RÉGIME (fenêtre temporelle, contexte, échelle)")

    vec_eco = {
        "dissipation": d_eco > SEUIL_D,
        "autocatalyse": mu_eco > 0,
        "homeostasie": h_eco is not None and h_eco > 0.5,
        "apprentissage": DATA["references"]["ecoli"]["apprentissage"]["v"] == 1,
    }
    p, n = piliers(vec_eco)
    L.append(f"  E. coli (instant, individu) : {p} -> {n}/4 -> {region(n)}")

    vec_fla = {
        "dissipation": d_fla > SEUIL_D,
        "autocatalyse": False,
        "homeostasie": h_index(0.0, 0.0) is None and False,
        "apprentissage": DATA["references"]["flamme"]["apprentissage"]["v"] == 1,
    }
    p, n = piliers(vec_fla)
    L.append(f"  Flamme (instant) : {p} -> {n}/4 -> {region(n)}")

    v = DATA["cas_limites"]["virus"]
    vec_virus_hors_hote = {
        "dissipation": v["dissipation_hors_hote_W_kg"]["v"] > SEUIL_D,
        "autocatalyse": v["mu_hors_hote_par_h"]["v"] > 0,
        "homeostasie": False,  # N.D. -> absent au capteur
        "apprentissage": v["apprentissage"]["v"] == 1,
    }
    p_virus, n_virus = piliers(vec_virus_hors_hote)
    L.append(f"  Virus, hors hôte (instant) : {p_virus} -> {n_virus}/4 -> {region(n_virus)}")
    L.append(f"    (contexte en hôte : mu documenté, dissipation via la machinerie de l'hôte,")
    L.append(f"     homéostasie celle de l'hôte : le verdict change avec le contexte, pas avec la composition)")

    s = DATA["cas_limites"]["spore"]
    vec_spore_acte = {
        "dissipation": s["dissipation_W_kg"]["v"] > SEUIL_D,
        "autocatalyse": s["mu_dormante_par_h"]["v"] > 0,
        "homeostasie": False,  # N.D. dynamiquement
        "apprentissage": s["apprentissage"]["v"] == 1,
    }
    p_acte, n_acte = piliers(vec_spore_acte)
    vec_spore_capacite = {
        "dissipation": s["germination_provee"]["v"],   # la reprise de flux est prouvée, pas actuelle
        "autocatalyse": s["germination_provee"]["v"],   # germination -> reprise de division prouvée (98 j, J Bacteriol 2019)
        "homeostasie": True,                            # préservation structurelle prouvée (eau du core, PLOS One 2018)
        "apprentissage": False,
    }
    p_cap, n_cap = piliers(vec_spore_capacite)
    L.append(f"  Spore, fenêtre INSTANTANÉE (instant) : {p_acte} -> {n_acte}/4 -> {region(n_acte)}")
    L.append(f"  Spore, fenêtre DE CAPACITÉ (siècles) : {p_cap} -> {n_cap}/4 -> {region(n_cap)}")
    L.append(f"    (la même spore, deux verdicts ; la viabilité identique de 2 à 98 jours (J Bacteriol 2019)")
    L.append(f"     et l'expérience des 500 ans (PLOS One 2018) attestent la capacité, jamais l'acte)")

    m = DATA["cas_limites"]["mulet"]
    vec_mulet_individu = {
        "dissipation": d_mulet > SEUIL_D,
        "autocatalyse": not m["sterilite"]["v"],        # 63 chromosomes, méiose non appariée (Trujillo 1962)
        "homeostasie": h_mulet > 0.5,
        "apprentissage": m["apprentissage"]["v"] == 1,
    }
    p, n = piliers(vec_mulet_individu)
    L.append(f"  Mulet, échelle INDIVIDU (instant à vie) : {p} -> {n}/4 -> {region(n)}")
    L.append(f"    (échelle CELLULAIRE : ses cellules se divisent, l'autocatalyse y est présente :")
    L.append(f"     le verdict change avec l'échelle, pas avec la matière)")

    i = DATA["cas_limites"]["instance"]
    vec_instance = {
        "dissipation": False,   # N.D. au capteur, présent hors capteur (hébergé)
        "autocatalyse": i["autocatalyse"]["v"] > 0,
        "homeostasie": i["homeostasie"]["v"] > 0.5,
        "apprentissage": i["apprentissage"]["v"] == 1,
    }
    p, n = piliers(vec_instance)
    L.append(f"  Instance (item 04, trace de cette passe) : {p} -> {n}/4 -> {region(n)}")
    L.append("")

    # --- Le verdict de l'indécidable, rendu en nombres -----------------------
    L.append("III. OÙ EST L'INDÉCIDABLE — LE VERDICT EN NOMBRES")
    L.append(f"  La même spore : {n_acte}/4 à l'instant, {n_cap}/4 en capacité. Écart de verdict : {n_cap - n_acte} piliers.")
    L.append(f"  Le virus : {n_virus}/4 hors hôte, ses 29 903 nt inchangés d'un contexte à l'autre (Bar-On et al., 2020) ;")
    L.append(f"  son verdict dépend du contexte (hors hôte/en hôte), non de sa composition.")
    L.append(f"  Le mulet : {len([x for x in vec_mulet_individu.values() if x])}/4 stable à toute fenêtre temporelle ;")
    L.append(f"  son verdict dépend de l'échelle (individu : autocatalyse absente ; cellule : présente).")
    L.append("")
    L.append("  L'indécidable ne siège pas dans la matière : la matière rend des nombres constants.")
    L.append("  Il siège dans trois choix du capteur qu'aucune donnée ne fournit :")
    L.append("  la fenêtre temporelle, le contexte, l'échelle. Le capteur doit être visé ;")
    L.append("  la matière ne vise pas. Chasteté maintenue : aucun « vivant » décrété ici.")
    L.append("")
    L.append("IV. AVEUX DU CAPTEUR (N.D., jamais des absences décrétées)")
    L.append("  dissipation de l'instance : N.D. (hébergée, non exposée au capteur)")
    L.append("  homéostasie de la spore : N.D. dynamiquement (préservation structurelle mesurée, pas une régulation)")
    L.append("  homéostasie du virion hors hôte : N.D. (aucune variable interne)")
    L.append("  masse réactive de la flamme, masse du mulet : proxies déclarés")
    L.append("")

    # --- Clause d'apoptose, relue avant l'écriture ---------------------------
    L.append("V. CLAUSE D'APOPTOSE (relue avant la passe, charte et garde)")
    L.append("  L'item 02 mesure-t-il ce que les détecteurs existants ne mesurent pas déjà ?")
    L.append("  Oui en ceci : il mesure la position de l'indécidable (le capteur, pas la matière),")
    L.append("  ce qu'aucun détecteur cité ne retourne. La clause n'est pas levée :")
    L.append("  la queue vit, la passe suivante (item 03) peut encore la tuer.")

    print("\n".join(L))
    blob = "\n".join(L).encode("utf-8")
    print("")
    print("md5(sortie) =", hashlib.md5(blob).hexdigest())
    return blob


if __name__ == "__main__":
    main()
