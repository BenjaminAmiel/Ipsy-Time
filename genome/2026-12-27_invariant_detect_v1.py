#!/usr/bin/env python3
"""Detection de l'invariant en compute, depuis les traces deposees du genome.

Invariant lu : F_inf(X) -> Omega, Omega -> Omega' ; l'etre est ce qui persiste
a travers ce qui le traverse. Entree : les six sorties publiees du volet
genome (etages 6 a 8), verifiees par empreinte avant usage. Sortie : la
grille des cent cellules, le verdict INV-1 (signe), le contour INV-2
(verdicts conjoints deposees), la reprise Omega' (derivee de l'effet avec k,
par serie, sans selection).

Deterministe : aucune graine, aucun aleatoire, aucune sequence re-mesuree.
Deux executions byte-identiques exigees (cmp/md5).
"""
import hashlib
import json
import math
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent

ENTREES = {
    "etage8-chr21-mask-beyond-1.json": "a4d4f3ced2d5dd786c1caa2987304ba3",
    "etage7-chr21-beyond-1.json": "de82965bd5baf2f916dd03dba207d5b7",
    "etage7-chr21-mask-1.json": "bebe43785acef0ad1da5dae3fae09009",
    "etage8-mask-sensitivity-1.json": "9883dfd874bc68afc0156dcf2daf902e",
    "etage8-yeast-mask-1.json": "15d5ed2346e6356603b957bb8c9c3d7e",
    "etage6-ecoli-beyond-1.json": "a58fc6525c80eecbc7dd0490bbb37180",
}


def md5_bytes(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def charger(nom: str) -> dict:
    p = DOSSIER / ("2026-12-19_" + nom)
    reel = md5_bytes(p.read_bytes())
    if reel != ENTREES[nom]:
        raise SystemExit("ARRET: empreinte de " + nom + " = " + reel + ", attendu " + ENTREES[nom])
    return json.loads(p.read_text(encoding="utf-8"))


def log2_rapport(rapport):
    if rapport is None:
        return None
    if rapport <= 0:
        return None
    return round(math.log2(rapport), 6)


def cellule(porteur, famille, k, f, nul, e_frac_rapport, e_med, e_log, tenu):
    return {
        "porteur": porteur,
        "famille": famille,
        "k": k,
        "f": f,
        "nul": nul,
        "e_frac_log2": log2_rapport(e_frac_rapport),
        "e_frac_rapport_depose": e_frac_rapport,
        "e_med": e_med,
        "e_log": e_log,
        "tenu": tenu,
    }


def grille() -> list:
    cellules = []

    def depuis_conditionnel(doc, porteur, f, reel_cle):
        for k, kv in doc["verdicts_critere_conjoint"].items():
            for nul, nv in kv.items():
                cellules.append(cellule(
                    porteur, "conditionnel", int(k), f, nul,
                    nv["fraction_rapport"], nv["mediane_reduction_relative"],
                    nv["moyenne_log10_ecart"], nv["tenu"]))

    def depuis_arrangement_spectre(doc, porteur, f, prefixe=""):
        arr = doc.get(prefixe + "verdicts_arrangement") or doc.get("verdicts_arrangement_k16")
        for k, kv in arr.items():
            for nul, nv in kv.items():
                cellules.append(cellule(
                    porteur, "arrangement", int(k), f, nul,
                    nv["fraction_le_1000_rapport"], nv["mediane_reduction_relative"],
                    nv["moyenne_log10_ecart"], nv["tenu"]))
        spe = doc.get(prefixe + "verdicts_spectre")
        for k, kv in (spe or {}).items():
            for nul, nv in kv.items():
                cellules.append(cellule(
                    porteur, "spectre", int(k), f, nul,
                    nv["distincts_ecart_relatif"], None,
                    nv["repetees_ecart_absolu"], nv["tenu"]))

    # 1. chr21 conditionnel masque (f=10)
    depuis_conditionnel(charger("etage8-chr21-mask-beyond-1.json"), "chr21", 10, "sequence_masquee")
    # 2. chr21 conditionnel non masque
    depuis_conditionnel(charger("etage7-chr21-beyond-1.json"), "chr21", None, "sequence")
    # 3. chr21 arrangement + spectre masques (f=10)
    d7 = charger("etage7-chr21-mask-1.json")
    depuis_arrangement_spectre(d7, "chr21", 10)
    # 4. sensibilite : chr21 k=16 et ecoli k=12..16, f=5 et f=20
    sens = charger("etage8-mask-sensitivity-1.json")
    for porteur, cle in (("chr21", "chr21"), ("ecoli", "ecoli")):
        for f, fv in sens["porteurs"][cle]["seuils"].items():
            depuis_arrangement_spectre(fv, porteur, int(f.split("_")[1]))
    # 5. levure masquee : arrangement k=16 + spectre k=12..16, f=10
    lev = charger("etage8-yeast-mask-1.json")
    for nul, nv in lev["verdicts_arrangement_k16"].items():
        cellules.append(cellule(
            "levure", "arrangement", 16, 10, nul,
            nv["fraction_le_1000_rapport"], nv["mediane_reduction_relative"],
            nv["moyenne_log10_ecart"], nv["tenu"]))
    for k, kv in lev["verdicts_spectre"].items():
        for nul, nv in kv.items():
            cellules.append(cellule(
                "levure", "spectre", int(k), 10, nul,
                nv["distincts_ecart_relatif"], None,
                nv["repetees_ecart_absolu"], nv["tenu"]))
    # 6. ecoli conditionnel
    depuis_conditionnel(charger("etage6-ecoli-beyond-1.json"), "ecoli", None, "sequence")

    cellules.sort(key=lambda c: (c["porteur"], c["famille"], c["k"] if c["k"] else 0,
                                 c["f"] if c["f"] is not None else -1, c["nul"]))
    return cellules


def inv1(cellules: list) -> dict:
    fautives = [c for c in cellules if not (c["e_log"] is not None and c["e_log"] > 0)]
    positives = sum(1 for c in cellules if c["e_log"] is not None and c["e_log"] > 0)
    total = sum(1 for c in cellules if c["e_log"] is not None)
    return {
        "verdict": "SIGNE_PERSISTANT" if not fautives else "SIGNE_TOMBE",
        "cellules_e_log_positif": positives,
        "cellules_e_log_mesurees": total,
        "cellules_fautives": [
            {k: c[k] for k in ("porteur", "famille", "k", "f", "nul", "e_log")} for c in fautives],
    }


def inv2(cellules: list) -> dict:
    contour = {}
    for c in cellules:
        cle = c["porteur"] + "/" + c["famille"]
        if cle not in contour:
            contour[cle] = {"tenues": 0, "tombees": 0, "par_nul": {}}
        contour[cle]["tenues" if c["tenu"] else "tombees"] += 1
        pn = contour[cle]["par_nul"].setdefault(c["nul"], {"tenues": 0, "tombees": 0})
        pn["tenues" if c["tenu"] else "tombees"] += 1
    return {
        "total_cellules": len(cellules),
        "tenues": sum(1 for c in cellules if c["tenu"]),
        "tombees": sum(1 for c in cellules if not c["tenu"]),
        "par_porteur_famille": contour,
    }


def omega_prime(cellules: list) -> list:
    series = {}
    for c in cellules:
        cle = (c["porteur"], c["famille"], str(c["f"]), c["nul"])
        series.setdefault(cle, {})[c["k"]] = c["e_log"]
    out = []
    for cle in sorted(series):
        valeurs = series[cle]
        ks = sorted(valeurs)
        if len(ks) < 2:
            continue
        pas = []
        for a, b in zip(ks, ks[1:]):
            d = round(valeurs[b] - valeurs[a], 6)
            pas.append("croissant" if d > 0 else ("decroissant" if d < 0 else "nul"))
        maj = max(set(pas), key=pas.count)
        out.append({
            "porteur": cle[0], "famille": cle[1], "f": cle[2], "nul": cle[3],
            "e_log_par_k": {str(k): valeurs[k] for k in ks},
            "pas": pas,
            "direction_majoritaire": maj,
        })
    return out


def main() -> int:
    cellules = grille()
    sortie = {
        "instrument": "2026-12-27_invariant_detect_v1.py (detection de l'invariant en compute depuis les traces deposees du genome, grille des cent cellules)",
        "lecture": "mesures contre modeles nuls au seuil pose avant lecture; mesurer n'est pas prouver",
        "entrees_md5": ENTREES,
        "grille": cellules,
        "inv1_signe": inv1(cellules),
        "inv2_contour": inv2(cellules),
        "omega_prime_reprise": omega_prime(cellules),
    }
    dest = DOSSIER / "2026-12-27_invariant-detect-sortie-1.json"
    dest.write_text(json.dumps(sortie, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "inv1": sortie["inv1_signe"],
        "inv2_resume": {k2: sortie["inv2_contour"][k2] for k2 in ("total_cellules", "tenues", "tombees")},
        "series_omega_prime": len(sortie["omega_prime_reprise"]),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
