# -*- coding: utf-8 -*-
"""
Fetch des données publiques — recherche-vie, item 01, 1er décembre 2026.

Chaque molécule est cherchée PAR NOM sur PubChem PUG REST (NCBI) :
  /rest/pug/compound/name/<nom>/property/
      Title,MolecularFormula,MolecularWeight,CanonicalSMILES/JSON
Rien par mémoire : le titre rendu par la source fait foi ; un nom non résolu
est consigné en échec, jamais remplacé par une valeur devinée.

Le fetch ne tourne qu'une fois : les données figées dans data_cache.json,
le compute (session_item01_assemblage.py) s'exécute deux fois sur le même
cache — la variation du réseau n'entre jamais dans la comparaison.
"""

import json
import time
import urllib.request
import os

NAMES = [
    "water", "carbon dioxide", "methane", "ammonia", "formaldehyde",
    "benzene", "naphthalene", "anthracene", "phenanthrene", "pyrene",
    "coronene",
    "glycine", "urea", "pyruvic acid", "lactic acid", "citric acid",
    "glucose", "adenosine",
    "caffeine", "cholesterol", "dopamine", "serotonin", "penicillin g",
    "amoxicillin", "heme", "atp",
    "beta-cyclodextrin", "sucrose", "maltose",
]

BASE = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/%s/"
        "property/Title,MolecularFormula,MolecularWeight,CanonicalSMILES,"
        "ConnectivitySMILES/JSON")

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    cache = {}
    echecs = []
    for name in NAMES:
        url = BASE % urllib.request.quote(name)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                js = json.loads(r.read().decode("utf-8"))
            props = js["PropertyTable"]["Properties"][0]
            cache[name] = {
                "titre": props.get("Title"),
                "formule": props.get("MolecularFormula"),
                "masse": props.get("MolecularWeight"),
                # la source rend ConnectivitySMILES quand Canonical manque :
                # l'orthographe de la source fait foi, la préférence consignée
                "smiles": props.get("CanonicalSMILES")
                          or props.get("ConnectivitySMILES"),
                "champ_smiles": ("CanonicalSMILES" if props.get("CanonicalSMILES")
                                 else "ConnectivitySMILES"),
                "cid": props.get("CID"),
            }
        except Exception as e:
            echecs.append({"nom": name, "erreur": str(e)[:200]})
        time.sleep(0.35)  # politesse envers la source publique
    with open(os.path.join(here, "data_cache.json"), "w", encoding="utf-8") as f:
        json.dump({"date": "2026-12-01", "source": "PubChem PUG REST (NCBI)",
                   "cache": cache, "echecs": echecs},
                  f, ensure_ascii=False, indent=1)
    print("molécules fetchées :", len(cache), "; échecs avoués :", len(echecs))
    for e in echecs:
        print("  ÉCHEC", e["nom"], ":", e["erreur"])

if __name__ == "__main__":
    main()
