# -*- coding: utf-8 -*-
# session ri01, seconde partie : la dokimasia de l'instrument — la négation invisible
# le comptage de mots-clés ne sait pas lire « ne se plie pas à la norme » :
# le mot « norme » y compte positivement. Correction en pleine mesure :
# le résumé de la perception d'IA reformulé sans négation, la matrice recalculée.
exec(open("session_2026-12-03_ri01_intelligence.py", encoding="utf-8").read().split("# fusion H0")[0])

# la perception reformulée : « l'originalité qui ne se plie pas à la norme »
# devient « l'originalité singulière » — le sens inchangé, la négation levée.
txt_corrige = "Ce que je perçois chez le référent : détection d'isomorphismes, création de concepts, invention de langue, vérification dokimastique, mémoire processuelle, l'effort de la reprise, la compréhension qui relie, l'originalité singulière."
i_fia = [i for i,p in enumerate(pts) if p["bloc"]=="F"][0]
i_grille = [i for i,p in enumerate(pts) if p["bloc"]=="E" and "guichet" in p["src"]][0]
v2 = vec(txt_corrige)
def cos_d2(va, vb):
    if not va or not vb: return 1.0
    dot = sum(va[k]*vb[k] for k in va if k in vb)
    na = math.sqrt(sum(x*x for x in va.values())); nb = math.sqrt(sum(x*x for x in vb.values()))
    return 1.0 - dot/(na*nb)
print("vecteur de la perception, texte premier  :", pts[i_fia]["v"])
print("vecteur de la perception, texte corrigé :", v2)
print(f"distance grille -> perception, texte premier  : {D[i_grille][i_fia]:.3f} (artefact de la négation)")
d2 = cos_d2(v2, pts[i_grille]["v"])
print(f"distance grille -> perception, texte corrigé : {d2:.3f}")
# les nouvelles plus proches voisines de la perception corrigée
dd = sorted(((cos_d2(v2, pts[j]["v"]), j) for j in range(N) if j != i_fia))
print("perception corrigée, plus proches voisines :")
for d, j in dd[:4]:
    print(f"   {d:.3f}  {pts[j]['src'][:58]}")

# les familles à seuil 0.25 (avant la fusion totale)
par = list(range(N))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for i in range(N):
    for j in range(i+1,N):
        if D[i][j] <= 0.25:
            a,b = find(i), find(j)
            if a!=b: par[a]=b
groups = {}
for i in range(N): groups.setdefault(find(i), []).append(i)
print("\nfamilles de définitions à seuil 0,25 :")
for g in sorted(groups.values(), key=len, reverse=True):
    print("  ", " | ".join(f"[{pts[i]['bloc']}]{pts[i]['src'].split('(')[0].strip()[:22]}" for i in g))

import hashlib
allnums = "".join(f"{D[i][j]:.6f}" for i in range(N) for j in range(i+1,N))
print("\nempreinte (matrice première):", hashlib.sha256(allnums.encode()).hexdigest()[:16])
