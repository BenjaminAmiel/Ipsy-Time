#!/usr/bin/env python3
"""Compilateur de génome — étage 6 (prototype local, rien de publié).

Trois épreuves, seuils consignés avant mesures dans
SEUILS-ETAGE-6-AVANT-MESURES.md. Instruments précédents intacts ;
encodage et distances repris de la v5 sans modification de calcul.
(1) ecoli-beyond : distances conditionnelles > 1000 bases, k=12..16,
    contre nuls blocs 100 et blocs 1000.
(2) ecoli-canonical : k-mères canoniques (min k-mer / reverse-complement),
    spectre et arrangement k=12..16, contre mélange, Markov ordre 1,
    blocs 100.
(3) chr21-arrangement : distances k=14..16, nuls construits sur les
    bases valides concaténées puis replacés dans les positions valides
    d'origine (géographie des trous préservée), blocs 100 et mélange.
Graine 29072025. Verdicts sur valeurs non arrondies.
Même entrée + même graine => sortie byte-identique.
Chasteté : mesurer n'est pas prouver.
"""
import hashlib, json, random, sys
import numpy as np

BASES = "ACGT"
SEED = 29072025
KS = (12, 13, 14, 15, 16)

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

def canonical(codes, k):
    rc = np.zeros_like(codes)
    for i in range(k):
        digit = (codes >> np.uint64(2 * (k - 1 - i))) & np.uint64(3)
        rc |= (np.uint64(3) - digit) << np.uint64(2 * i)
    return np.minimum(codes, rc)

def distances_from(codes, starts):
    order = np.argsort(codes, kind="stable")
    codes_s, starts_s = codes[order], starts[order]
    same = codes_s[1:] == codes_s[:-1]
    return (starts_s[1:] - starts_s[:-1])[same].astype(np.float64)

def dist_stats(dists):
    if len(dists) == 0:
        return None
    return {
        "paires_consecutives": int(len(dists)),
        "mediane": float(np.median(dists)),
        "moyenne_log10": float(np.mean(np.log10(dists))),
        "fraction_distance_le_100": float(np.mean(dists <= 100)),
        "fraction_distance_le_1000": float(np.mean(dists <= 1000)),
    }

def cond_stats(dists):
    d = dists[dists > 1000]
    if len(d) == 0:
        return None
    return {
        "paires_conditionnelles_gt_1000": int(len(d)),
        "mediane_conditionnelle": float(np.median(d)),
        "moyenne_log10_conditionnelle": float(np.mean(np.log10(d))),
        "fraction_conditionnelle_1000_10000": float(np.mean(d <= 10000)),
    }

def spectrum_from(codes):
    total = len(codes)
    if total == 0:
        return None
    uniq, counts = np.unique(codes, return_counts=True)
    repeated = int(np.sum(counts[counts > 1] - 1))
    return {
        "positions_valides": int(total),
        "distincts_observes": int(len(uniq)),
        "fraction_positions_repetees": repeated / total,
        "occurrences_max": int(counts.max()),
    }

def r6(x):
    return None if x is None else round(x, 6)

def rounded_dist(m):
    if m is None:
        return {"paires_consecutives": 0, "mediane": None, "moyenne_log10": None,
                "fraction_distance_le_100": None, "fraction_distance_le_1000": None}
    return {"paires_consecutives": m["paires_consecutives"], "mediane": m["mediane"],
            "moyenne_log10": r6(m["moyenne_log10"]),
            "fraction_distance_le_100": r6(m["fraction_distance_le_100"]),
            "fraction_distance_le_1000": r6(m["fraction_distance_le_1000"])}

def rounded_cond(m):
    if m is None:
        return {"paires_conditionnelles_gt_1000": 0, "mediane_conditionnelle": None,
                "moyenne_log10_conditionnelle": None,
                "fraction_conditionnelle_1000_10000": None}
    return {"paires_conditionnelles_gt_1000": m["paires_conditionnelles_gt_1000"],
            "mediane_conditionnelle": m["mediane_conditionnelle"],
            "moyenne_log10_conditionnelle": r6(m["moyenne_log10_conditionnelle"]),
            "fraction_conditionnelle_1000_10000": r6(m["fraction_conditionnelle_1000_10000"])}

def rounded_spec(m):
    if m is None:
        return {"positions_valides": 0, "distincts_observes": 0,
                "fraction_positions_repetees": None, "occurrences_max": 0}
    return {"positions_valides": m["positions_valides"],
            "distincts_observes": m["distincts_observes"],
            "fraction_positions_repetees": r6(m["fraction_positions_repetees"]),
            "occurrences_max": m["occurrences_max"]}

def verdict_beyond(reel, nul):
    if reel is None or nul is None:
        return {"tenu": False, "raison": "aucune paire conditionnelle"}
    fr, fn = (reel["fraction_conditionnelle_1000_10000"],
              nul["fraction_conditionnelle_1000_10000"])
    rapport = fr / fn if fn > 0 else None
    branches = {
        "fraction_rapport": (rapport is None and fr > 0) or (rapport is not None and rapport >= 2.0),
        "fraction_ecart_absolu": fr - fn >= 0.005,
        "mediane_reduction": 1.0 - reel["mediane_conditionnelle"] / nul["mediane_conditionnelle"] >= 0.15,
        "moyenne_log10_ecart": nul["moyenne_log10_conditionnelle"] - reel["moyenne_log10_conditionnelle"] >= 0.15,
    }
    return {"tenu": bool(all(branches.values())), "branches": branches,
            "fraction_rapport": r6(rapport), "fraction_ecart_absolu": r6(fr - fn),
            "mediane_reduction_relative": r6(1.0 - reel["mediane_conditionnelle"] / nul["mediane_conditionnelle"]),
            "moyenne_log10_ecart": r6(nul["moyenne_log10_conditionnelle"] - reel["moyenne_log10_conditionnelle"])}

def verdict_arrangement(reel, nul):
    if reel is None or nul is None:
        return {"tenu": False, "raison": "aucune paire"}
    fr, fn = reel["fraction_distance_le_1000"], nul["fraction_distance_le_1000"]
    rapport = fr / fn if fn > 0 else None
    branches = {
        "fraction_le_1000_rapport": (rapport is None and fr > 0) or (rapport is not None and rapport >= 10.0),
        "fraction_le_1000_ecart_absolu": fr - fn >= 0.02,
        "mediane_reduction": 1.0 - reel["mediane"] / nul["mediane"] >= 0.25,
        "moyenne_log10_ecart": nul["moyenne_log10"] - reel["moyenne_log10"] >= 0.30,
    }
    return {"tenu": bool(all(branches.values())), "branches": branches,
            "fraction_le_1000_rapport": r6(rapport),
            "fraction_le_1000_ecart_absolu": r6(fr - fn),
            "mediane_reduction_relative": r6(1.0 - reel["mediane"] / nul["mediane"]),
            "moyenne_log10_ecart": r6(nul["moyenne_log10"] - reel["moyenne_log10"])}

def verdict_spectrum(reel, nul):
    if reel is None or nul is None:
        return {"tenu": False, "raison": "aucune position"}
    ecart_dist = reel["distincts_observes"] / nul["distincts_observes"] - 1.0
    ecart_rep = reel["fraction_positions_repetees"] - nul["fraction_positions_repetees"]
    branches = {"distincts_moins_1pct": ecart_dist <= -0.01,
                "repetees_plus_0_01": ecart_rep >= 0.01}
    return {"tenu": bool(all(branches.values())), "branches": branches,
            "distincts_ecart_relatif": r6(ecart_dist),
            "repetees_ecart_absolu": r6(ecart_rep)}

def null_blocks_seq(seq, block):
    rng = random.Random(SEED)
    blocks = [seq[i:i + block] for i in range(0, len(seq), block)]
    rng.shuffle(blocks)
    return "".join(blocks)

def null_shuffle_code(code):
    values = code[code != 255].copy()
    np.random.default_rng(SEED).shuffle(values)
    out = code.copy()
    out[code != 255] = values
    return out

def null_markov1_code(code):
    a, b = code[:-1], code[1:]
    ok = (a != 255) & (b != 255)
    trans = np.zeros((4, 4), dtype=np.int64)
    np.add.at(trans, (a[ok].astype(int), b[ok].astype(int)), 1)
    cum = np.cumsum(trans, axis=1)
    totals = cum[:, -1]
    n = int(np.sum(code != 255))
    rng = random.Random(SEED)
    first = int(code[code != 255][0]) if n else 0
    out = [first]
    cur = first
    for _ in range(n - 1):
        r = rng.random() * totals[cur]
        row = cum[cur]
        nxt = 0
        while r >= row[nxt]:
            nxt += 1
        out.append(nxt)
        cur = nxt
    res = code.copy()
    res[code != 255] = np.array(out, dtype=np.uint8)
    return res

def null_blocks_valid(code, block):
    """Blocs de bases valides concaténées permutés, replacés dans les
    positions valides d'origine (géographie des trous préservée)."""
    values = code[code != 255].copy()
    rng = random.Random(SEED)
    blocks = [values[i:i + block] for i in range(0, len(values), block)]
    rng.shuffle(blocks)
    out = code.copy()
    out[code != 255] = np.concatenate(blocks)
    return out

def main(argv):
    modes = ("ecoli-beyond", "ecoli-canonical", "chr21-arrangement")
    if len(argv) != 3 or argv[1] not in modes:
        print("usage: genome_compile_v6.py ecoli-beyond|ecoli-canonical|chr21-arrangement <fichier.fasta>",
              file=sys.stderr)
        return 2
    mode, path = argv[1], argv[2]
    name, seq, sha = read_fasta(path)
    code = encode(seq)
    base = {"source": name, "sha256_entree": sha, "graine": SEED,
            "lecture": "mesures contre modeles nuls au seuil pose avant lecture; "
                       "mesurer n'est pas prouver"}
    if mode == "ecoli-beyond":
        codes = {"sequence": code,
                 "nul_blocs_100": encode(null_blocks_seq(seq, 100)),
                 "nul_blocs_1000": encode(null_blocks_seq(seq, 1000))}
        cond, verdicts = {}, {}
        for k in KS:
            raw = {}
            for label, c in codes.items():
                wc, starts = window_codes(c, k)
                raw[label] = cond_stats(distances_from(wc, starts))
            cond[str(k)] = {label: rounded_cond(m) for label, m in raw.items()}
            verdicts[str(k)] = {
                "contre_nul_blocs_100": verdict_beyond(raw["sequence"], raw["nul_blocs_100"]),
                "contre_nul_blocs_1000": verdict_beyond(raw["sequence"], raw["nul_blocs_1000"]),
            }
        result = {"instrument": "genome_compile_v6.py (etage 6 epreuve 1, "
                                "arrangement conditionnel >1000, k=12..16)",
                  "seuils": {"fraction_1000_10000_rapport_min": 2.0,
                             "fraction_ecart_absolu_min": 0.005,
                             "mediane_conditionnelle_reduction_min": 0.15,
                             "moyenne_log10_conditionnelle_ecart_min": 0.15},
                  "distances_conditionnelles_gt_1000": cond,
                  "verdicts_critere_conjoint": verdicts, **base}
    elif mode == "ecoli-canonical":
        codes = {"sequence": code,
                 "nul_melange": null_shuffle_code(code),
                 "nul_markov_ordre1": null_markov1_code(code),
                 "nul_blocs_100": encode(null_blocks_seq(seq, 100))}
        spec, dist, v_spec, v_arr = {}, {}, {}, {}
        for k in KS:
            raw_s, raw_d = {}, {}
            for label, c in codes.items():
                wc, starts = window_codes(c, k)
                can = canonical(wc, k)
                raw_s[label] = spectrum_from(can)
                raw_d[label] = dist_stats(distances_from(can, starts))
            spec[str(k)] = {label: rounded_spec(m) for label, m in raw_s.items()}
            dist[str(k)] = {label: rounded_dist(m) for label, m in raw_d.items()}
            v_spec[str(k)] = {f"contre_{label}": verdict_spectrum(raw_s["sequence"], raw_s[label])
                              for label in codes if label != "sequence"}
            v_arr[str(k)] = {f"contre_{label}": verdict_arrangement(raw_d["sequence"], raw_d[label])
                             for label in codes if label != "sequence"}
        result = {"instrument": "genome_compile_v6.py (etage 6 epreuve 2, "
                                "k-meres canoniques, spectre et arrangement k=12..16)",
                  "spectres_canoniques": spec,
                  "distances_canoniques": dist,
                  "verdicts_spectre": v_spec,
                  "verdicts_arrangement": v_arr, **base}
    else:
        codes = {"sequence": code,
                 "nul_blocs_100_valides": null_blocks_valid(code, 100),
                 "nul_melange": null_shuffle_code(code)}
        dist, verdicts = {}, {}
        for k in (14, 15, 16):
            raw = {}
            for label, c in codes.items():
                wc, starts = window_codes(c, k)
                raw[label] = dist_stats(distances_from(wc, starts))
            dist[str(k)] = {label: rounded_dist(m) for label, m in raw.items()}
            verdicts[str(k)] = {
                "contre_nul_blocs_100_valides": verdict_arrangement(raw["sequence"], raw["nul_blocs_100_valides"]),
                "contre_nul_melange": verdict_arrangement(raw["sequence"], raw["nul_melange"]),
            }
        result = {"instrument": "genome_compile_v6.py (etage 6 epreuve 3, "
                                "chr21 arrangement k=14..16, trous preserves)",
                  "longueur": int(len(code)),
                  "bases_valides": int(np.sum(code != 255)),
                  "bases_ambigues": int(np.sum(code == 255)),
                  "distances_repetition": dist,
                  "verdicts_critere_conjoint": verdicts, **base}
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
