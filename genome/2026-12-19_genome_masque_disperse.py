#!/usr/bin/env python3
"""Compilateur de génome — masquage dispersé (seuils avant mesures).

Spécification posée à la Réponse 187 depuis Muse, facteur f = 10 posé
avec Lyséa depuis Vibe à la Réponse 188, plancher max(10*E, 1), plafond
de fraction masquée 0,25, mesures secondaires f = 5 et f = 20 hors
seuil : voir 2026-12-19_SEUILS-MASQUE-DISPERSE-AVANT-MESURES.md,
déposé avant toute exécution sur les porteurs.
Masque déterministe par échelle k = 12..16 : un k-mère est masqué si
ses occurrences observées dépassent max(f*E, 1), E compte attendu sous
Markov d'ordre 1 du même porteur ; bases couvertes masquées, fenêtres
touchées exclues. Nuls mélange et Markov d'ordre 1 (graine 29072025,
un tirage chacun, engendrés une fois par porteur sur les positions
valides) soumis à la même géographie de masque que le réel.
Spectres par encodage entier 2 bits/base, numpy. Même entrée + même
graine => sortie byte-identique. Mesurer n'est pas prouver.
"""
import hashlib, json, math, random, sys
import numpy as np

BASES = "ACGT"
SEED = 29072025
KS = (12, 13, 14, 15, 16)
F_MAIN = 10
F_SECONDARY = (5, 20)
PLAFOND = 0.25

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

def spectrum_from_codes(codes):
    total = len(codes)
    if total == 0:
        return {"positions_valides": 0, "distincts_observes": 0,
                "fraction_positions_repetees": None}
    uniq, counts = np.unique(codes, return_counts=True)
    repeated = int(np.sum(counts[counts > 1] - 1))
    return {"positions_valides": int(total),
            "distincts_observes": int(len(uniq)),
            "fraction_positions_repetees": round(repeated / total, 6)}

def spectrum(code, k):
    codes, _ = window_codes(code, k)
    return spectrum_from_codes(codes)

def markov_params(code):
    valid = code[code != 255]
    comp = np.array([np.sum(valid == i) for i in range(4)], dtype=np.float64)
    pi = comp / comp.sum()
    a, b = code[:-1], code[1:]
    ok = (a != 255) & (b != 255)
    trans = np.zeros((4, 4), dtype=np.float64)
    np.add.at(trans, (a[ok].astype(int), b[ok].astype(int)), 1)
    trans = trans / trans.sum(axis=1, keepdims=True)
    return pi, trans

def expected_counts(uniq, k, n_windows, pi, trans):
    """E par k-mère distinct, en log, par blocs pour borner la mémoire."""
    log_pi = np.log(pi)
    log_tr = np.log(trans)
    out = np.empty(len(uniq), dtype=np.float64)
    chunk = 2_000_000
    for s in range(0, len(uniq), chunk):
        u = uniq[s:s + chunk]
        digits = np.empty((len(u), k), dtype=np.int64)
        tmp = u.copy()
        for i in range(k - 1, -1, -1):
            digits[:, i] = (tmp & 3).astype(np.int64)
            tmp >>= 2
        lp = log_pi[digits[:, 0]].copy()
        for i in range(k - 1):
            lp += log_tr[digits[:, i], digits[:, i + 1]]
        out[s:s + chunk] = np.exp(math.log(n_windows) + lp)
    return out

def mask_for_factor(codes, starts, uniq, counts, expected, k, f, n_bases):
    seuil = np.maximum(f * expected, 1.0)
    masked_kmers = uniq[counts > seuil]
    if len(masked_kmers) == 0:
        return np.zeros(n_bases, dtype=bool), 0
    pos = np.searchsorted(uniq, codes)
    is_masked_occ = np.zeros(len(uniq), dtype=bool)
    is_masked_occ[counts > seuil] = True
    occ_starts = starts[is_masked_occ[pos]]
    diff = np.zeros(n_bases + 1, dtype=np.int64)
    np.add.at(diff, occ_starts, 1)
    np.add.at(diff, occ_starts + k, -1)
    mask = np.cumsum(diff[:-1]) > 0
    return mask, int(len(masked_kmers))

def apply_mask(code, mask):
    out = code.copy()
    out[mask] = 255
    return out

def null_shuffle(code):
    values = code[code != 255].copy()
    np.random.default_rng(SEED).shuffle(values)
    out = code.copy()
    out[code != 255] = values
    return out

def null_markov1(code, pi, trans):
    n = int(np.sum(code != 255))
    rng = random.Random(SEED)
    cum_pi = np.cumsum(pi)
    cum_tr = np.cumsum(trans, axis=1)
    r = rng.random()
    cur = int(np.searchsorted(cum_pi, r))
    out_vals = [cur]
    for _ in range(n - 1):
        r = rng.random()
        row = cum_tr[cur]
        nxt = 0
        while r >= row[nxt]:
            nxt += 1
        out_vals.append(nxt)
        cur = nxt
    out = code.copy()
    out[code != 255] = np.array(out_vals, dtype=np.uint8)
    return out

def verdict(real, null, fraction_masquee):
    if fraction_masquee > PLAFOND:
        return "non-operant-plafond"
    chute = (null["distincts_observes"] - real["distincts_observes"]) / null["distincts_observes"]
    hausse = real["fraction_positions_repetees"] - null["fraction_positions_repetees"]
    return "tenu" if (chute >= 0.01 and hausse >= 0.01) else "tombe"

def main(argv):
    if len(argv) != 2:
        print("usage: genome_masque_disperse.py <fichier.fasta>", file=sys.stderr)
        return 2
    name, seq, sha = read_fasta(argv[1])
    code = encode(seq)
    n_valid = int(np.sum(code != 255))
    pi, trans = markov_params(code)
    nulls = {"nul_melange": null_shuffle(code),
             "nul_markov_ordre1": null_markov1(code, pi, trans)}
    result = {
        "instrument": "genome_masque_disperse.py (f=10, plancher max(10E,1), plafond 0.25, k=12..16)",
        "source": name, "sha256_entree": sha, "graine": SEED,
        "longueur": int(len(code)), "bases_valides": n_valid,
        "echelles": {},
        "lecture": "mesures contre modeles nuls; verdicts au seuil pose avant mesures",
    }
    for k in KS:
        codes, starts = window_codes(code, k)
        uniq, counts = np.unique(codes, return_counts=True)
        expected = expected_counts(uniq, k, len(codes), pi, trans)
        entry = {"sans_masque": spectrum_from_codes(codes)}
        for f in (F_MAIN,) + F_SECONDARY:
            mask, n_masked_kmers = mask_for_factor(
                codes, starts, uniq, counts, expected, k, f, len(code))
            frac = round(int(np.sum(mask & (code != 255))) / n_valid, 6)
            real_masked = apply_mask(code, mask)
            block = {"facteur": f, "kmers_masques": n_masked_kmers,
                     "fraction_bases_valides_masquees": frac,
                     "reel_masque": spectrum(real_masked, k)}
            if f == F_MAIN:
                for nul_name, nul_code in nulls.items():
                    spec = spectrum(apply_mask(nul_code, mask), k)
                    block[nul_name + "_masque"] = spec
                    block["verdict_contre_" + nul_name] = verdict(
                        block["reel_masque"], spec, frac)
            entry["f_" + str(f)] = block
        result["echelles"][str(k)] = entry
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
