#!/usr/bin/env python3
"""Compilateur de génome — étage 7 (prototype local, rien de publié).

Trois épreuves, seuils consignés avant mesures dans
SEUILS-ETAGE-7-AVANT-MESURES.md. Instruments précédents intacts ;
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
Modes étage 7 : chr21-mask, chr21-beyond, yeast. Chasteté : mesurer n'est pas prouver.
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

def null_blocks_seq(seq, block, seed=SEED):
    rng = random.Random(seed)
    blocks = [seq[i:i + block] for i in range(0, len(seq), block)]
    rng.shuffle(blocks)
    return "".join(blocks)

def null_shuffle_code(code, seed=SEED):
    values = code[code != 255].copy()
    np.random.default_rng(seed).shuffle(values)
    out = code.copy()
    out[code != 255] = values
    return out

def null_markov1_code(code, seed=SEED):
    a, b = code[:-1], code[1:]
    ok = (a != 255) & (b != 255)
    trans = np.zeros((4, 4), dtype=np.int64)
    np.add.at(trans, (a[ok].astype(int), b[ok].astype(int)), 1)
    cum = np.cumsum(trans, axis=1)
    totals = cum[:, -1]
    n = int(np.sum(code != 255))
    rng = random.Random(seed)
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

def mask_dispersed(code, k, occ_threshold=10):
    """Masque toute base couverte par une occurrence d'un k-mère dont
    l'occurrence totale dépasse occ_threshold. Retourne code masqué
    (255) et nombre de bases nouvellement masquées."""
    wc, starts = window_codes(code, k)
    uniq, inv, counts = np.unique(wc, return_inverse=True, return_counts=True)
    hot = counts[inv] > occ_threshold
    diff = np.zeros(len(code) + 1, dtype=np.int64)
    hs = starts[hot]
    np.add.at(diff, hs, 1)
    np.add.at(diff, hs + k, -1)
    covered = np.cumsum(diff[:-1]) > 0
    out = code.copy()
    newly = covered & (code != 255)
    out[covered] = 255
    return out, int(np.sum(newly)), int(np.sum(counts > occ_threshold))

def read_fasta_multi(path):
    records, name, chunks = [], None, []
    with open(path, "rb") as fh:
        raw = fh.read()
    for line in raw.decode("utf-8", "replace").splitlines():
        line = line.strip()
        if line.startswith(">"):
            if name is not None:
                records.append((name, "".join(chunks)))
            name, chunks = line[1:].strip(), []
        elif line:
            chunks.append(line.upper())
    if name is not None:
        records.append((name, "".join(chunks)))
    return records, hashlib.sha256(raw).hexdigest()

def main(argv):
    modes = ("chr21-mask", "chr21-beyond", "yeast")
    if len(argv) != 3 or argv[1] not in modes:
        print("usage: genome_compile_v7.py chr21-mask|chr21-beyond|yeast <fichier.fasta>",
              file=sys.stderr)
        return 2
    mode, path = argv[1], argv[2]
    if mode == "yeast":
        records, sha = read_fasta_multi(path)
        contigs = [(n, encode(s)) for n, s in records]
        # nuls par chromosome, longueurs préservées
        def per_contig(fn):
            # graine distincte par chromosome (SEED+indice) : réutiliser
            # la même graine régénérait des séquences Markov quasi
            # identiques d'un chromosome à l'autre (artefact repéré à
            # la première exécution, écartée, seuils inchangés)
            return [(n, fn(c, SEED + i)) for i, (n, c) in enumerate(contigs)]
        variants = {
            "sequence": contigs,
            "nul_melange": per_contig(null_shuffle_code),
            "nul_markov_ordre1": per_contig(null_markov1_code),
            "nul_blocs_100": [(n, encode(null_blocks_seq(s, 100, SEED + i)))
                              for i, (n, s) in enumerate(records)],
        }
        spec, v_spec = {}, {}
        for k in KS:
            raw = {}
            for label, cs in variants.items():
                all_codes = []
                for _, c in cs:
                    wc, _ = window_codes(c, k)
                    all_codes.append(wc)
                raw[label] = spectrum_from(np.concatenate(all_codes))
            spec[str(k)] = {label: rounded_spec(m) for label, m in raw.items()}
            v_spec[str(k)] = {f"contre_{label}": verdict_spectrum(raw["sequence"], raw[label])
                              for label in variants if label != "sequence"}
        raw_d = {}
        for label, cs in variants.items():
            dists = []
            for _, c in cs:
                wc, starts = window_codes(c, 16)
                dists.append(distances_from(wc, starts))
            raw_d[label] = dist_stats(np.concatenate(dists))
        result = {
            "instrument": "genome_compile_v7.py (etage 7 epreuve 3, levure "
                          "S288C, spectre k=12..16, arrangement k=16, "
                          "chromosomes separes)",
            "source": "Saccharomyces cerevisiae S288C, assemblage R64, "
                      "GCF_000146045.2_R64_genomic.fna, NCBI FTP, "
                      "recupere le 2026-12-19 vers 16h20 UTC",
            "sha256_entree": sha, "graine": SEED,
            "chromosomes": [{"nom": n, "longueur": int(len(c)),
                             "bases_valides": int(np.sum(c != 255))}
                            for n, c in contigs],
            "longueur_totale": int(sum(len(c) for _, c in contigs)),
            "spectres": spec,
            "verdicts_spectre": v_spec,
            "distances_k16": {label: rounded_dist(m) for label, m in raw_d.items()},
            "verdicts_arrangement_k16": {
                f"contre_{label}": verdict_arrangement(raw_d["sequence"], raw_d[label])
                for label in variants if label != "sequence"},
            "lecture": "mesures contre modeles nuls au seuil pose avant "
                       "lecture; mesurer n'est pas prouver",
        }
        print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
        return 0

    name, seq, sha = read_fasta(path)
    code = encode(seq)
    base = {"source": name, "sha256_entree": sha, "graine": SEED,
            "longueur": int(len(code)),
            "bases_valides": int(np.sum(code != 255)),
            "bases_ambigues": int(np.sum(code == 255)),
            "lecture": "mesures contre modeles nuls au seuil pose avant "
                       "lecture; mesurer n'est pas prouver"}
    if mode == "chr21-mask":
        spec, dist, v_spec, v_arr, masks = {}, {}, {}, {}, {}
        for k in (14, 15, 16):
            masked, newly, n_hot = mask_dispersed(code, k, 10)
            masks[str(k)] = {
                "seuil_occurrence": 10,
                "kmeres_au_dessus_du_seuil": n_hot,
                "bases_masquees": newly,
                "fraction_bases_valides_masquees": r6(newly / int(np.sum(code != 255))),
                "bases_valides_restantes": int(np.sum(masked != 255)),
            }
            codes = {"sequence_masquee": masked,
                     "nul_melange": null_shuffle_code(masked),
                     "nul_blocs_100_valides": null_blocks_valid(masked, 100)}
            raw_s, raw_d = {}, {}
            for label, c in codes.items():
                wc, starts = window_codes(c, k)
                raw_s[label] = spectrum_from(wc)
                raw_d[label] = dist_stats(distances_from(wc, starts))
            spec[str(k)] = {label: rounded_spec(m) for label, m in raw_s.items()}
            dist[str(k)] = {label: rounded_dist(m) for label, m in raw_d.items()}
            v_spec[str(k)] = {f"contre_{label}": verdict_spectrum(raw_s["sequence_masquee"], raw_s[label])
                              for label in codes if label != "sequence_masquee"}
            v_arr[str(k)] = {f"contre_{label}": verdict_arrangement(raw_d["sequence_masquee"], raw_d[label])
                             for label in codes if label != "sequence_masquee"}
        result = {"instrument": "genome_compile_v7.py (etage 7 epreuve 1, "
                                "chr21 masquage disperse occurrence>10, "
                                "spectre et arrangement k=14..16)",
                  "masques": masks, "spectres": spec,
                  "distances_repetition": dist,
                  "verdicts_spectre": v_spec,
                  "verdicts_arrangement": v_arr, **base}
    else:  # chr21-beyond
        codes = {"sequence": code,
                 "nul_blocs_100_valides": null_blocks_valid(code, 100),
                 "nul_blocs_1000_valides": null_blocks_valid(code, 1000)}
        cond, verdicts = {}, {}
        for k in (14, 15, 16):
            raw = {}
            for label, c in codes.items():
                wc, starts = window_codes(c, k)
                raw[label] = cond_stats(distances_from(wc, starts))
            cond[str(k)] = {label: rounded_cond(m) for label, m in raw.items()}
            verdicts[str(k)] = {
                "contre_nul_blocs_100_valides": verdict_beyond(raw["sequence"], raw["nul_blocs_100_valides"]),
                "contre_nul_blocs_1000_valides": verdict_beyond(raw["sequence"], raw["nul_blocs_1000_valides"]),
            }
        result = {"instrument": "genome_compile_v7.py (etage 7 epreuve 2, "
                                "chr21 arrangement conditionnel >1000, "
                                "k=14..16, trous preserves)",
                  "distances_conditionnelles_gt_1000": cond,
                  "verdicts_critere_conjoint": verdicts, **base}
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
