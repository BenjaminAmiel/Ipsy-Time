#!/usr/bin/env python3
"""Compilateur de génome — étage 3 (prototype local, rien de publié).

Extension versionnée de genome_compile_v2.py (étage 2, original intact) :
spectres k=12..16 par encodage entier 2 bits/base (glissant), nul plus fort
à graine fixe (Markov ordre 3, transitions de trinucléotides préservées), mêmes
mesures de spectre (distincts, fraction répétée, occurrence max, k-mère le
plus fréquent). L'attendu sous indépendance par récursion 4^k de l'étage 1
est abandonné à ces k (infaisable et hors seuil) ; remplacé par l'approximation
uniforme M*(1-exp(-N/M)), M=4^k, étiquetée comme approximation, hors seuil.
Les k-mères contenant une base ambiguë sont exclus (fenêtre réinitialisée).
Mêmes entrées + même graine => sortie byte-identique. Bibliothèque standard.
Chasteté : mesurer n'est pas prouver.
"""
import hashlib, json, math, random, sys
from collections import Counter

BASES = "ACGT"
CODE = {b: i for i, b in enumerate(BASES)}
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

def spectrum(seq, k):
    mask = (1 << (2 * k)) - 1
    counts = Counter()
    code, run = 0, 0
    for b in seq:
        c = CODE.get(b)
        if c is None:
            code, run = 0, 0
            continue
        code = ((code << 2) | c) & mask
        run += 1
        if run >= k:
            counts[code] += 1
    total = sum(counts.values())
    repeated = sum(v - 1 for v in counts.values() if v > 1)
    if counts:
        top_code = min(counts, key=lambda x: (-counts[x], x))
        top = "".join(BASES[(top_code >> (2 * (k - 1 - i))) & 3] for i in range(k))
        occ_max = counts[top_code]
    else:
        top, occ_max = None, 0
    m = 4 ** k
    return {
        "positions_valides": total,
        "distincts_observes": len(counts),
        "distincts_attendus_uniforme_approx": round(m * (1 - math.exp(-total / m)), 2) if total else 0.0,
        "fraction_positions_repetees": round(repeated / total, 6) if total else None,
        "kmer_le_plus_frequent": top,
        "occurrences_max": occ_max,
    }

def measures(seq):
    comp = Counter(b for b in seq if b in BASES)
    valid = sum(comp.values())
    return {
        "longueur": len(seq),
        "bases_valides": valid,
        "bases_ambigues": len(seq) - valid,
        "composition": {b: comp.get(b, 0) for b in BASES},
        "gc": round((comp.get("G", 0) + comp.get("C", 0)) / valid, 6) if valid else None,
        "spectres_k": {str(k): spectrum(seq, k) for k in KS},
    }

def null_shuffle(seq, rng):
    letters = [b for b in seq if b in BASES]
    rng.shuffle(letters)
    return "".join(letters)

def null_markov3(seq, rng):
    clean = [b for b in seq if b in BASES]
    trans = {}
    for i in range(len(clean) - 3):
        ctx = (clean[i], clean[i+1], clean[i+2])
        row = trans.get(ctx)
        if row is None:
            row = trans[ctx] = Counter()
        row[clean[i+3]] += 1
    if len(clean) < 4:
        return "".join(clean)
    out = clean[:3]
    for _ in range(len(clean) - 3):
        row = trans.get((out[-3], out[-2], out[-1]))
        if not row:
            out.append(rng.choice(BASES)); continue
        total = sum(row.values())
        r, acc = rng.random() * total, 0
        for b in BASES:
            acc += row.get(b, 0)
            if r < acc:
                out.append(b); break
    return "".join(out)

def main(argv):
    if len(argv) != 2:
        print("usage: genome_compile_v3.py <fichier.fasta>", file=sys.stderr)
        return 2
    name, seq, sha = read_fasta(argv[1])
    rng = random.Random(SEED)
    result = {
        "instrument": "genome_compile_v3.py (etage 3, k=12..16, nul Markov ordre 3)",
        "source": name,
        "sha256_entree": sha,
        "graine": SEED,
        "sequence": measures(seq),
        "nul_markov_ordre3": measures(null_markov3(seq, rng)),
        "lecture": "mesures contre modeles nuls; aucune conclusion sans seuil pose avant lecture",
    }
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
