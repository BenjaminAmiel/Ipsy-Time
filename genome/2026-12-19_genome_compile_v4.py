#!/usr/bin/env python3
"""Compilateur de génome — étage 4 (prototype local, rien de publié).

Deux épreuves, seuils consignés avant mesures dans
SEUILS-ETAGE-4-AVANT-MESURES.md. Instruments précédents intacts.
A (ecoli-blocs) : nul par permutation de blocs de 100 bases (graine fixe),
  spectres k=12..16, distances entre occurrences consécutives des
  16-mères répétés (descriptif).
B (chr21-masque) : masquage des répétitions en tandem de période 1..6
  (plage >= max(20, 3p)), nuls mélange et Markov ordre 1 replacés dans
  les positions non masquées (géographie des masques préservée).
Spectres par encodage entier 2 bits/base, numpy, fenêtres contenant une
base ambiguë/masquée exclues. Même entrée + même graine => sortie
byte-identique. Chasteté : mesurer n'est pas prouver.
"""
import hashlib, json, math, random, sys
import numpy as np

BASES = "ACGT"
SEED = 29072025
KS = (12, 13, 14, 15, 16)
BLOCK = 100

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
    """Codes entiers des k-mères valides + positions de départ."""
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

def spectrum(code, k):
    codes, _ = window_codes(code, k)
    total = len(codes)
    if total == 0:
        return {"positions_valides": 0, "distincts_observes": 0,
                "fraction_positions_repetees": None,
                "kmer_le_plus_frequent": None, "occurrences_max": 0}
    uniq, counts = np.unique(codes, return_counts=True)
    repeated = int(np.sum(counts[counts > 1] - 1))
    top_i = int(np.argmax(counts))  # uniq trié : plus petit code à égalité
    top_code = int(uniq[top_i])
    top = "".join(BASES[(top_code >> (2 * (k - 1 - i))) & 3] for i in range(k))
    return {
        "positions_valides": int(total),
        "distincts_observes": int(len(uniq)),
        "fraction_positions_repetees": round(repeated / total, 6),
        "kmer_le_plus_frequent": top,
        "occurrences_max": int(counts[top_i]),
    }

def measures(code):
    valid = code[code != 255]
    comp = {b: int(np.sum(valid == i)) for i, b in enumerate(BASES)}
    nvalid = int(len(valid))
    return {
        "longueur": int(len(code)),
        "bases_valides": nvalid,
        "bases_ambigues_ou_masquees": int(len(code) - nvalid),
        "composition": comp,
        "gc": round((comp["G"] + comp["C"]) / nvalid, 6) if nvalid else None,
        "spectres_k": {str(k): spectrum(code, k) for k in KS},
    }

def repeat_distances(code, k=16):
    codes, starts = window_codes(code, k)
    order = np.lexsort((starts, codes))
    codes, starts = codes[order], starts[order]
    same = codes[1:] == codes[:-1]
    dists = (starts[1:] - starts[:-1])[same].astype(np.float64)
    if len(dists) == 0:
        return {"paires_consecutives": 0, "mediane": None, "moyenne_log10": None}
    return {
        "paires_consecutives": int(len(dists)),
        "mediane": float(np.median(dists)),
        "moyenne_log10": round(float(np.mean(np.log10(dists))), 6),
        "fraction_distance_le_100": round(float(np.mean(dists <= 100)), 6),
        "fraction_distance_le_1000": round(float(np.mean(dists <= 1000)), 6),
    }

def null_blocks(seq, rng):
    blocks = [seq[i:i + BLOCK] for i in range(0, len(seq), BLOCK)]
    rng.shuffle(blocks)
    return "".join(blocks)

def mask_tandem(code):
    """Masque les répétitions en tandem de période 1..6, plage >= max(20,3p)."""
    mask = np.zeros(len(code), dtype=bool)
    valid = code != 255
    for p in range(1, 7):
        eq = np.zeros(len(code), dtype=bool)
        eq[p:] = (code[p:] == code[:-p]) & valid[p:] & valid[:-p]
        # plages de True dans eq : plage totale = longueur_run + p
        d = np.diff(np.concatenate(([0], eq.view(np.int8), [0])))
        starts = np.flatnonzero(d == 1)
        ends = np.flatnonzero(d == -1)  # exclusif, dans eq
        need = max(20, 3 * p) - p  # longueur de run minimale
        for s, e in zip(starts, ends):
            if e - s >= need:
                mask[s - p:e] = True
    out = code.copy()
    out[mask] = 255
    return out, int(np.sum(mask & valid))

def place_in_mask(masked, values):
    out = masked.copy()
    out[masked != 255] = values
    return out

def null_shuffle_masked(masked):
    values = masked[masked != 255].copy()
    np.random.default_rng(SEED).shuffle(values)
    return place_in_mask(masked, values)

def null_markov1_masked(masked):
    # transitions entre positions adjacentes toutes deux valides
    a, b = masked[:-1], masked[1:]
    ok = (a != 255) & (b != 255)
    trans = np.zeros((4, 4), dtype=np.int64)
    np.add.at(trans, (a[ok].astype(int), b[ok].astype(int)), 1)
    cum = np.cumsum(trans, axis=1)
    totals = cum[:, -1]
    n = int(np.sum(masked != 255))
    rng = random.Random(SEED)
    first = int(masked[masked != 255][0]) if n else 0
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
    return place_in_mask(masked, np.array(out, dtype=np.uint8))

def main(argv):
    if len(argv) != 3 or argv[1] not in ("ecoli-blocs", "chr21-masque"):
        print("usage: genome_compile_v4.py ecoli-blocs|chr21-masque <fichier.fasta>",
              file=sys.stderr)
        return 2
    mode, path = argv[1], argv[2]
    name, seq, sha = read_fasta(path)
    code = encode(seq)
    if mode == "ecoli-blocs":
        rng = random.Random(SEED)
        null_code = encode(null_blocks(seq, rng))
        result = {
            "instrument": "genome_compile_v4.py (etage 4A, k=12..16, nul permutation blocs 100)",
            "source": name, "sha256_entree": sha, "graine": SEED,
            "sequence": measures(code),
            "nul_blocs_100": measures(null_code),
            "distances_repetition_k16": {
                "sequence": repeat_distances(code),
                "nul_blocs_100": repeat_distances(null_code),
            },
            "lecture": "mesures contre modele nul; aucune conclusion sans seuil pose avant lecture",
        }
    else:
        masked, n_masked = mask_tandem(code)
        result = {
            "instrument": "genome_compile_v4.py (etage 4B, k=12..16, masque tandem p=1..6)",
            "source": name, "sha256_entree": sha, "graine": SEED,
            "bases_masquees_repetitions_simples": n_masked,
            "sequence_masquee": measures(masked),
            "nul_melange_masque": measures(null_shuffle_masked(masked)),
            "nul_markov_ordre1_masque": measures(null_markov1_masked(masked)),
            "lecture": "mesures contre modeles nuls; aucune conclusion sans seuil pose avant lecture",
        }
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
