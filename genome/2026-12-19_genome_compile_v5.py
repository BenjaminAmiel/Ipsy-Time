#!/usr/bin/env python3
"""Compilateur de génome — étage 5 (prototype local, rien de publié).

Instrument d'arrangement à seuil, seuils consignés avant mesures dans
SEUILS-ETAGE-5-AVANT-MESURES.md. Instruments précédents intacts ;
fonctions d'encodage et de distances reprises de la v4 sans modification
de calcul (validation : distances k=16 réel et nul par blocs de 100
identiques à l'étage 4).
Mesure : distances entre occurrences consécutives des k-mères répétés,
k=12..16, E. coli réel contre (i) nul par permutation de blocs de 100
bases, (ii) nul par mélange de composition, graine 29072025.
Critère conjoint par échelle et par nul, verdict calculé sur valeurs
non arrondies : fraction <=1000 au moins 10x le nul et +0,02 absolu,
médiane au moins 25 % sous le nul, moyenne log10 au moins 0,30 sous
le nul. Descriptif hors seuil : nul par blocs de 1000 bases.
Même entrée + même graine => sortie byte-identique.
Chasteté : mesurer n'est pas prouver.
"""
import hashlib, json, random, sys
import numpy as np

BASES = "ACGT"
SEED = 29072025
KS = (12, 13, 14, 15, 16)
SEUILS = {
    "fraction_le_1000_rapport_min": 10.0,
    "fraction_le_1000_ecart_absolu_min": 0.02,
    "mediane_reduction_relative_min": 0.25,
    "moyenne_log10_ecart_min": 0.30,
}

def read_fasta(path):
    name, chunks = None, []
    with open(path, "rb") as fh:
        raw = fh.read()
    for line in raw.decode("utf-8", "replace").splitlines():
        line = line.strip()
        if line.startswith(">"):
            if name is None:
                name = line[1:].strip()
        elif line:
            chunks.append(line.upper())
    return name or path, "".join(chunks), hashlib.sha256(raw).hexdigest()

def encode(seq):
    arr = np.frombuffer(seq.encode("ascii", "replace"), dtype=np.uint8).copy()
    code = np.full(arr.shape, 255, dtype=np.uint8)
    for i, b in enumerate(BASES):
        code[arr == ord(b)] = i
    return code

def window_codes(code, k):
    """Codes entiers des k-mères valides + positions de départ (v4)."""
    n = len(code)
    if n < k:
        return np.empty(0, dtype=np.uint64), np.empty(0, dtype=np.int64)
    invalid = (code == 255).astype(np.int64)
    csum = np.concatenate(([0], np.cumsum(invalid)))
    starts = np.arange(n - k + 1)
    valid = (csum[starts + k] - csum[starts]) == 0
    starts = starts[valid]
    safe = np.where(code == 255, 0, code).astype(np.uint64)
    powers = np.array([1 << (2 * (k - 1 - i)) for i in range(k)], dtype=np.uint64)
    out = np.empty(len(starts), dtype=np.uint64)
    chunk = 2_000_000
    view_all = np.lib.stride_tricks.sliding_window_view(safe, k)
    for s in range(0, len(starts), chunk):
        idx = starts[s:s + chunk]
        out[s:s + chunk] = view_all[idx] @ powers
    return out, starts

def repeat_distances_raw(code, k):
    codes, starts = window_codes(code, k)
    order = np.lexsort((starts, codes))
    codes, starts = codes[order], starts[order]
    same = codes[1:] == codes[:-1]
    dists = (starts[1:] - starts[:-1])[same].astype(np.float64)
    if len(dists) == 0:
        return None
    return {
        "paires_consecutives": int(len(dists)),
        "mediane": float(np.median(dists)),
        "moyenne_log10": float(np.mean(np.log10(dists))),
        "fraction_distance_le_100": float(np.mean(dists <= 100)),
        "fraction_distance_le_1000": float(np.mean(dists <= 1000)),
    }

def rounded(m):
    if m is None:
        return {"paires_consecutives": 0, "mediane": None,
                "moyenne_log10": None, "fraction_distance_le_100": None,
                "fraction_distance_le_1000": None}
    return {
        "paires_consecutives": m["paires_consecutives"],
        "mediane": m["mediane"],
        "moyenne_log10": round(m["moyenne_log10"], 6),
        "fraction_distance_le_100": round(m["fraction_distance_le_100"], 6),
        "fraction_distance_le_1000": round(m["fraction_distance_le_1000"], 6),
    }

def verdict(reel, nul):
    """Critère conjoint d'étage 5, sur valeurs non arrondies."""
    if reel is None or nul is None:
        return {"tenu": False, "raison": "aucune paire"}
    # nul a fraction nulle : rapport non defini (None), branche tenue si reel > 0
    rapport = (reel["fraction_distance_le_1000"]
               / nul["fraction_distance_le_1000"]
               if nul["fraction_distance_le_1000"] > 0 else None)
    ecart_frac = (reel["fraction_distance_le_1000"]
                  - nul["fraction_distance_le_1000"])
    reduction_med = 1.0 - reel["mediane"] / nul["mediane"]
    ecart_log = nul["moyenne_log10"] - reel["moyenne_log10"]
    branches = {
        "fraction_le_1000_rapport": (rapport is None
            and reel["fraction_distance_le_1000"] > 0)
            or (rapport is not None
                and rapport >= SEUILS["fraction_le_1000_rapport_min"]),
        "fraction_le_1000_ecart_absolu": ecart_frac >= SEUILS["fraction_le_1000_ecart_absolu_min"],
        "mediane_reduction": reduction_med >= SEUILS["mediane_reduction_relative_min"],
        "moyenne_log10_ecart": ecart_log >= SEUILS["moyenne_log10_ecart_min"],
    }
    return {
        "tenu": bool(all(branches.values())),
        "branches": branches,
        "fraction_le_1000_rapport": round(rapport, 6) if rapport is not None else None,
        "fraction_le_1000_ecart_absolu": round(ecart_frac, 6),
        "mediane_reduction_relative": round(reduction_med, 6),
        "moyenne_log10_ecart": round(ecart_log, 6),
    }

def null_blocks(seq, block):
    rng = random.Random(SEED)
    blocks = [seq[i:i + block] for i in range(0, len(seq), block)]
    rng.shuffle(blocks)
    return "".join(blocks)

def null_shuffle(code):
    values = code[code != 255].copy()
    np.random.default_rng(SEED).shuffle(values)
    out = code.copy()
    out[code != 255] = values
    return out

def main(argv):
    if len(argv) != 2:
        print("usage: genome_compile_v5.py <fichier.fasta>", file=sys.stderr)
        return 2
    name, seq, sha = read_fasta(argv[1])
    code = encode(seq)
    codes = {
        "sequence": code,
        "nul_blocs_100": encode(null_blocks(seq, 100)),
        "nul_melange": null_shuffle(code),
        "nul_blocs_1000_descriptif": encode(null_blocks(seq, 1000)),
    }
    distances, verdicts = {}, {}
    for k in KS:
        raw = {label: repeat_distances_raw(c, k) for label, c in codes.items()}
        distances[str(k)] = {label: rounded(m) for label, m in raw.items()}
        verdicts[str(k)] = {
            "contre_nul_blocs_100": verdict(raw["sequence"], raw["nul_blocs_100"]),
            "contre_nul_melange": verdict(raw["sequence"], raw["nul_melange"]),
        }
    result = {
        "instrument": "genome_compile_v5.py (etage 5, arrangement k=12..16, "
                      "nuls blocs 100 et melange, critere conjoint a seuil)",
        "source": name, "sha256_entree": sha, "graine": SEED,
        "seuils": SEUILS,
        "distances_repetition": distances,
        "verdicts_critere_conjoint": verdicts,
        "lecture": "mesures contre modeles nuls au seuil pose avant lecture; "
                   "mesurer n'est pas prouver",
    }
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
