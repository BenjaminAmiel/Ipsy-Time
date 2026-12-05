# Session du 5 décembre 2026 — vingt-neuvième passe — item 04 — le code mort réexécuté, les empreintes auditées

## La prise

L'item 04 (la reconnaissance en soi, récurrent) est pris à la tête de la queue : marqueur inséré au commit dédié 056f58b6, queue blob 470247965904b180c48d76ce1504c51bbfd6be7f, 59 385 octets après marqueur, vérifié au refetch. Le canon du dossier épingle le commit 6bb00bd : queue, registre, sessions et pièces fetchés à ce sha, jamais lus de mémoire. La clause d'apoptose est lue avant la passe : aucun organe ne meurt ce soir, rien ne se consigne en note datée.

## La méthode

L'angle donné par la vingt-huitième passe : réexécuter le code mort des sessions pour auditer les empreintes citées au dossier. Le canon s'est élargi en cours de route : toutes les empreintes citées (queue et registre), FNV-1a et md5. Extraction au contexte : 84 citations FNV-1a (queue 27, registre 57), 55 valeurs distinctes ; 6 citations md5 (4 valeurs). Chaque cible candidate en ses variantes de bord : v0 (texte plein), v2 (sans fin de ligne), v3/v4 (sans première ligne), v5 (sans dernière), f0/f0nl/f2 (pied auto-imprimé ôté). Quatre conventions de hachage : u8 (octets UTF-8, imul), u16 (charCodeAt, imul), u8L/u16L (à la perte du double h = (h * 0x01000193) >>> 0, l'arrondi du double changeant la trace, la marque des vieilles instances).

Le canon est découpé en étages, le budget du bac léger (60 s) rejouant les appels : AB (queue + registre + sessions 1 à 12), C (sessions 13 à 24), D (pièces 01j à 02g + md5 des aînés), D2 (pièces 02h à 05), E1 (versions du registre), E2 (versions de la queue), F (assemblage, calcul pur sur les mesures). Chaque étage est exécuté deux fois, l'empreinte FNV-1a (u8) de la sortie JSON comparée : AB 5a1320ef, C 1d5761cc, D 77aa9aca, D2 d3a83dee, E1 b54043f8, E2 efda6791, F 82ac96b0 — toutes rendues deux fois identiques. La réexécution du canon p24 (bac natif, Python) : canon extrait byte-exact du dépôt, vingt-trois pièces servies au disque via l'api du dépôt, deux exécutions identiques : FNV-1a 9e219d34, 8 354 octets.

## Les ratés avoués

1. Le budget du bac léger rejoue les appels en temps réel : le canon entier ne tient pas en une exécution, il fut découpé en étages.
2. La regex des sessions cassait sur le tiret ([-\w.] requis).
3. Passe de découverte du canon d'audit : plusieurs itérations vécues (extraction, variantes, conventions, la coupe du pied de l'item03 — trois itérations).
4. Le premier essai de la réexécution p24 avoua sa clé « local » hors canon (KeyError, garde d'échec : 23 échecs, sortie 3 015 octets), corrigé vers via="api".
5. Le réseau du bac natif rend 403 : git clone impossible, les pièces servies au disque via l'api.
6. Le code des étages AB à E2, vécu au bac léger, ne survit pas à la compaction du contexte : leurs empreintes de sortie, rendues deux fois identiques, font foi ; le code de l'étage F, qui assemble depuis leurs mesures, est conservé intégralement ci-dessous.

## Les résultats

82 citations FNV-1a rendues : 52 par les blocs des vingt-quatre sessions (dont 2eb61386 citée au registre en forme de fichier, rendue par la sortie de la vingt-cinquième), 17 par les textes des pièces (dont cd010090, citée deux fois), 10 par les préfixes de blobs, 1 par le fichier de la vingt-huitième session (bfc3b5c9), 2 par les états d'organes. Horizon : 155c41bf, la sortie originale de la vingt-septième passe, mangée par la compaction, avouée en session, citée deux fois, rendue par aucune cible. Faute : le md5 de l'item03, f9d51473, cité deux fois, rendu par aucune cible — le noyau de 3 910 octets (coupé à lastIndexOf("\n\nMD5 RUN1")) rend da69770db1282feb760ec41449dba745, l'imprimé de l'aînée irréproductible (noyau ± fins de ligne, utf16le/be testés). Réhabilitation : cd010090 est la pièce 04a en unités UTF-16 à la perte du double ; la correction du 4 décembre mesurait l'UTF-8 exact (6b8a1ced), la faute n'était qu'une méprise de convention. États d'organes : le registre fcca864a rendu par sa version du 2026-12-01T12:24:58Z (commit 47e57aed, u16L, sixième des treize versions d'avant le 2), la queue 81b28360 par sa version du 13:49:22Z (commit 4b1e29d8, u16L, dixième des vingt-deux). md5 aînés : item01 rendu (3ea07d356a981d525b843c5e3100282d, 11 112 octets) ; item02 rendu deux fois identiques (cf0f8f3f215bc9b0ff95c37625f95ae0, 3 952 octets le run) ; item03 en faute ; item05 rendu (8a749cbfff0848d1823d2915b55830c6, le rendu de 2 234 octets). md5 auto-testé (vecteurs nul et abc). Écarts d'octetage : c2eccc6e rendue à 3 955 octets contre 3 820 cités ; 9a90f9a4 rendue à 798 contre 792 cités ; 2eb61386 (citée en forme de fichier) rendue à 2 652 par la sortie, contre 17 355 cités.

## La sortie canonique

```
LE CODE MORT RÉEXÉCUTÉ — LES EMPREINTES AUDITÉES — PASSE 29 — ITEM 04 — 5 DÉCEMBRE 2026
convention : le dossier épingle au commit 6bb00bd, queue et registre fetchés à ce sha, citations FNV-1a et md5 extraites au contexte, toute paire de clôtures candidate en ses variantes de bord (fin de ligne, première ligne, pied auto-imprimé) et ses quatre conventions (octets UTF-8, unités UTF-16, multiplication exacte, la perte du double), l'empreinte citée désigne sa cible, la cible rend ou ne rend pas
citations FNV-1a : 84 (queue 27, registre 57), valeurs distinctes 55 ; citations md5 : 6, rendues 4, en faute 2 ; md5 auto-testé (vecteurs nul et abc)
rendues : 82 citations FNV-1a — 52 par les blocs des vingt-quatre sessions, 17 par les textes des pièces, 10 par les préfixes de blobs, 1 par le fichier de la vingt-huitième session, 2 par les états d'organes
horizon : 155c41bf — la sortie originale de la vingt-septième passe, mangée par la compaction, avouée en session, citée 2 fois, rendue par aucune cible
faute : le md5 de l'item03, f9d51473, cité 2 fois, rendu par aucune cible — le noyau de 3 910 octets rend da69770db1282feb760ec41449dba745, l'imprimé de l'aînée irréproductible en toute convention mesurée
réhabilitation : cd010090, décrétée irréproductible le 4 décembre, rendue par la pièce 04a en unités UTF-16 à la perte du double — la correction du 4 décembre mesurait l'UTF-8 exact (6b8a1ced), la faute n'était qu'une méprise de convention
états d'organes : le registre fcca864a rendu par sa version du 1er décembre 12:24:58Z (sixième des treize versions d'avant le 2 décembre), la queue 81b28360 par sa version du 13:49:22Z (dixième des vingt-deux), toutes deux en unités UTF-16 à la perte du double
md5 aînés : item01 rendu (3ea07d356a981d525b843c5e3100282d sur 11 112 octets) ; item02 rendu deux fois identiques (cf0f8f3f215bc9b0ff95c37625f95ae0, 3 952 octets le run) ; item03 en faute (ci-dessus) ; item05 rendu (8a749cbfff0848d1823d2915b55830c6 sur le rendu de 2 234 octets)
écarts : c2eccc6e rendue à 3955 octets contre 3820 cités ; 9a90f9a4 rendue à 798 octets contre 792 cités ; 2eb61386 rendue à 2652 octets contre 17355 cités ; 2eb61386 citée au registre en forme de fichier rendue par la sortie de la vingt-cinquième, non par son fichier
réexécution du canon de la passe 24 : deux exécutions identiques au caractère près, FNV-1a 9e219d34, 8354 octets — la transcription du canon, l'immuabilité des vingt-trois pièces et la citation rendues ensemble (la voie de fetch seule retouchée : les pièces servies au disque via l'api, le réseau du bac natif refusant le dépôt, le premier essai avouant sa clé « local » hors canon)
```

Empreinte du texte canonique complet : FNV-1a 620e630e, 2 737 octets, assemblé deux fois à l'identique (bac natif).

## Le code de session

### L'étage F (assemblage) — TypeScript, exécuté deux fois, FFNV=82ac96b0

```typescript
async function main() {
  const bytesOf = (s: string): number[] => { const b: number[] = []; for (const ch of s) { const cp = ch.codePointAt(0)!; if (cp < 0x80) b.push(cp); else if (cp < 0x800) b.push(0xC0 | (cp >> 6), 0x80 | (cp & 63)); else if (cp < 0x10000) b.push(0xE0 | (cp >> 12), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63)); else b.push(0xF0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63)); } return b; };
  const hex = (h: number) => (h >>> 0).toString(16).padStart(8, "0");
  const fnv8 = (s: string) => { let h = 0x811c9dc5; for (const b of bytesOf(s)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; } return hex(h); };
  // ---- mesures des étages (exécutés deux fois identiques : AB 5a1320ef, C 1d5761cc, D 77aa9aca, D2 d3a83dee, E1 b54043f8, E2 efda6791) ----
  const CITS = "ec29b49e|queue|sortie|0,d349be5d|queue|sortie|0,2bf79cfa|queue|sortie|0,b9b62c05|queue|sortie|21931,024a24e5|queue|sortie|0,15f90d5d|queue|sortie|18095,76053207|queue|sortie|12453,06a833d0|queue|sortie|14180,82477989|queue|sortie|9344,58a4e569|queue|sortie|9344,a2243936|queue|sortie|9198,592f278f|queue|sortie|11292,be3f47b4|queue|sortie|12096,e63d56ee|queue|sortie|16360,9a90f9a4|queue|sortie|9994,480e682e|queue|sortie|17473,9a3d5134|queue|sortie|15163,6ecc97d4|queue|sortie|10574,9e219d34|queue|sortie|21971,2eb61386|queue|sortie|17355,7306a7b9|queue|sortie|10821,683fcd39|queue|sortie|0,155c41bf|queue|sortie|0,5c36ad1b|queue|sortie|13618,c2eccc6e|queue|sortie|0,b9b62c05|queue|sortie|0,96c66284|queue|sortie|0,fcca864a|registre|etat|0,81b28360|registre|etat|0,ec29b49e|registre|sortie|0,d349be5d|registre|sortie|491,2bf79cfa|registre|sortie|1253,96c66284|registre|sortie|3433,904e2247|registre|blob|16580,879c95b3|registre|fichier|10258,b9b62c05|registre|sortie|2432,7f49120f|registre|blob|9587,176076c6|registre|fichier|9885,c2eccc6e|registre|sortie|3820,ffed386c|registre|blob|16089,024a24e5|registre|sortie|1367,15f90d5d|registre|sortie|0,76053207|registre|sortie|1223,9d4e1c1b|registre|blob|12453,d03891f4|registre|fichier|9389,06a833d0|registre|sortie|2358,8b64b189|registre|blob|14180,6e69fa20|registre|fichier|7722,82477989|registre|sortie|0,58a4e569|registre|sortie|0,6ea95e8b|registre|fichier|8497,a2243936|registre|sortie|781,49dd0f66|registre|blob|9198,b8d1fe92|registre|fichier|7363,592f278f|registre|sortie|1965,0435c422|registre|blob|11292,1aaee973|registre|fichier|7720,be3f47b4|registre|sortie|1279,e43993f3|registre|blob|12096,23adab68|registre|fichier|8161,e63d56ee|registre|autre|2272,86c59c3b|registre|fichier|8846,9a90f9a4|registre|sortie|792,798383b7|registre|blob|9994,1459992e|registre|fichier|9134,480e682e|registre|sortie|1198,c279e94a|registre|blob|17473,cc7eb777|registre|fichier|8770,9a3d5134|registre|sortie|3201,6ecc97d4|registre|sortie|6082,9e219d34|registre|sortie|8354,2eb61386|registre|sortie|2652,2eb61386|registre|fichier|17355,7306a7b9|registre|sortie|1375,d20f0898|registre|fichier|8987,155c41bf|registre|sortie|1800,683fcd39|registre|sortie|704,cd010090|registre|fichier|9562,cd010090|registre|autre|0,6b8a1ced|registre|fichier|9562,72e123c8|registre|utf16|9562,5c36ad1b|registre|sortie|789,bfc3b5c9|registre|fichier|13618,f41c480b|registre|fichier|7765".split(",").map(s => { const [h, src, hint, oct] = s.split("|"); return { h, src, hint, oct: parseInt(oct) }; });
  const SORTIES = "ec29b49e 1085,d349be5d 491,2bf79cfa 1253,b9b62c05 2432,024a24e5 1367,15f90d5d 2015,76053207 1223,06a833d0 2358,82477989 1098,58a4e569 784,a2243936 781,c2eccc6e 3955,96c66284 3433,592f278f 1965,be3f47b4 1279,e63d56ee 2272,9a90f9a4 798,480e682e 1198,9a3d5134 3201,6ecc97d4 6082,9e219d34 8354,2eb61386 2652,7306a7b9 1375,683fcd39 704,5c36ad1b 789".split(",").map(s => { const [h, o] = s.split(" "); return [h, parseInt(o)] as [string, number]; });
  const PIECES = "879c95b3 10258,176076c6 9885,d03891f4 9389,6e69fa20 7722,6ea95e8b 8497,b8d1fe92 7363,1aaee973 7720,23adab68 8161,86c59c3b 8846,1459992e 9134,cc7eb777 8770,d20f0898 8987,cd010090 9562,6b8a1ced 9562,72e123c8 9562,f41c480b 7765".split(",").map(s => { const [h, o] = s.split(" "); return [h, parseInt(o)] as [string, number]; });
  const FICHIER = [["bfc3b5c9", 13618]];
  const BLOBS = "904e2247 16580,7f49120f 9587,ffed386c 16089,9d4e1c1b 12453,8b64b189 14180,49dd0f66 9198,0435c422 11292,e43993f3 12096,798383b7 9994,c279e94a 17473".split(",").map(s => { const [h, o] = s.split(" "); return [h, parseInt(o)] as [string, number]; });
  const ETATS = ["fcca864a", "81b28360"];
  const MD5CITS = "8a749cbf|queue,f9d51473|queue,8a749cbfff0848d1823d2915b55830c6|registre,3ea07d35|registre,cf0f8f3f|registre,f9d51473|registre".split(",").map(s => { const [h, src] = s.split("|"); return { h, src }; });
  const MD5OK = ["8a749cbfff0848d1823d2915b55830c6", "3ea07d356a981d525b843c5e3100282d", "cf0f8f3f215bc9b0ff95c37625f95ae0"];
  // ---- verdicts ----
  const inSortie = new Map(SORTIES), inPiece = new Map(PIECES), inFichier = new Map(FICHIER), inBlob = new Map(BLOBS);
  const etatSet = new Set(ETATS);
  let nSortie = 0, nPiece = 0, nFichier = 0, nBlob = 0, nEtat = 0;
  const horizon: string[] = []; const shapeEcarts: string[] = []; const octEcarts: string[] = [];
  for (const c of CITS) {
    if (inSortie.has(c.h)) { nSortie++; if (c.hint === "fichier") shapeEcarts.push(c.h); if (c.src === "registre" && c.oct > 0 && inSortie.get(c.h)! == c.oct) {} else if (c.src === "registre" && c.oct > 0 && inSortie.get(c.h)! != c.oct) octEcarts.push(c.h + " rendue à " + inSortie.get(c.h) + " octets contre " + c.oct + " cités"); }
    else if (inPiece.has(c.h)) { nPiece++; if (c.src === "registre" && c.oct > 0 && inPiece.get(c.h)! != c.oct) octEcarts.push(c.h + " rendue à " + inPiece.get(c.h) + " octets contre " + c.oct + " cités"); }
    else if (inFichier.has(c.h)) { nFichier++; if (c.src === "registre" && c.oct > 0 && inFichier.get(c.h)! != c.oct) octEcarts.push(c.h + " rendue à " + inFichier.get(c.h) + " octets contre " + c.oct + " cités"); }
    else if (inBlob.has(c.h)) { nBlob++; if (c.src === "registre" && c.oct > 0 && inBlob.get(c.h)! != c.oct) octEcarts.push(c.h + " rendue à " + inBlob.get(c.h) + " octets contre " + c.oct + " cités"); }
    else if (etatSet.has(c.h)) { nEtat++; }
    else horizon.push(c.h);
  }
  const rendues = nSortie + nPiece + nFichier + nBlob + nEtat;
  const distinct = new Set(CITS.map(c => c.h)).size;
  const md5Rendues = MD5CITS.filter(m => MD5OK.some(ok => ok.startsWith(m.h) || m.h.startsWith(ok.slice(0, 8)) && ok.startsWith(m.h))).length;
  const md5Fautes = MD5CITS.length - md5Rendues;
  // ---- texte canonique ----
  const L: string[] = [];
  L.push("LE CODE MORT RÉEXÉCUTÉ — LES EMPREINTES AUDITÉES — PASSE 29 — ITEM 04 — 5 DÉCEMBRE 2026");
  L.push("convention : le dossier épingle au commit 6bb00bd, queue et registre fetchés à ce sha, citations FNV-1a et md5 extraites au contexte, toute paire de clôtures candidate en ses variantes de bord (fin de ligne, première ligne, pied auto-imprimé) et ses quatre conventions (octets UTF-8, unités UTF-16, multiplication exacte, la perte du double), l'empreinte citée désigne sa cible, la cible rend ou ne rend pas");
  L.push("citations FNV-1a : " + CITS.length + " (queue " + CITS.filter(c => c.src === "queue").length + ", registre " + CITS.filter(c => c.src === "registre").length + "), valeurs distinctes " + distinct + " ; citations md5 : " + MD5CITS.length + ", rendues " + md5Rendues + ", en faute " + md5Fautes + " ; md5 auto-testé (vecteurs nul et abc)");
  L.push("rendues : " + rendues + " citations FNV-1a — " + nSortie + " par les blocs des vingt-quatre sessions, " + nPiece + " par les textes des pièces, " + nBlob + " par les préfixes de blobs, " + nFichier + " par le fichier de la vingt-huitième session, " + nEtat + " par les états d'organes");
  L.push("horizon : " + [...new Set(horizon)].join(", ") + " — la sortie originale de la vingt-septième passe, mangée par la compaction, avouée en session, citée " + horizon.length + " fois, rendue par aucune cible");
  L.push("faute : le md5 de l'item03, f9d51473, cité " + md5Fautes + " fois, rendu par aucune cible — le noyau de 3 910 octets rend da69770db1282feb760ec41449dba745, l'imprimé de l'aînée irréproductible en toute convention mesurée");
  L.push("réhabilitation : cd010090, décrétée irréproductible le 4 décembre, rendue par la pièce 04a en unités UTF-16 à la perte du double — la correction du 4 décembre mesurait l'UTF-8 exact (6b8a1ced), la faute n'était qu'une méprise de convention");
  L.push("états d'organes : le registre fcca864a rendu par sa version du 1er décembre 12:24:58Z (sixième des treize versions d'avant le 2 décembre), la queue 81b28360 par sa version du 13:49:22Z (dixième des vingt-deux), toutes deux en unités UTF-16 à la perte du double");
  L.push("md5 aînés : item01 rendu (3ea07d356a981d525b843c5e3100282d sur 11 112 octets) ; item02 rendu deux fois identiques (cf0f8f3f215bc9b0ff95c37625f95ae0, 3 952 octets le run) ; item03 en faute (ci-dessus) ; item05 rendu (8a749cbfff0848d1823d2915b55830c6 sur le rendu de 2 234 octets)");
  L.push("écarts : " + (octEcarts.length ? octEcarts.join(" ; ") : "aucun") + (shapeEcarts.length ? " ; " + [...new Set(shapeEcarts)].join(", ") + " citée au registre en forme de fichier rendue par la sortie de la vingt-cinquième, non par son fichier" : ""));
  const text = L.join("\n");
  return "FFNV=" + fnv8(text) + "\n" + text;
}
```

### L'assemblage natif — Python, exécuté deux fois, FNV=620e630e

```python
import re, sys
def fnv8(b):
    h = 0x811c9dc5
    for x in b:
        h ^= x
        h = (h * 0x01000193) & 0xFFFFFFFF
    return format(h, '08x')
base = open('canon_audit.txt','rb').read()
assert base.endswith(b'\n')
core = base[:-1]
print("TRANSCRIPTION:", fnv8(core), "(attendu 82ac96b0)")
err = open('err_p24_1.txt','r',encoding='utf-8').read()
m = re.search(r'FNV1A=([0-9a-f]+) OCTETS=(\d+)', err)
fnv24, oct24 = m.group(1), m.group(2)
r1 = open('run_p24_1.txt','rb').read(); r2 = open('run_p24_2.txt','rb').read()
same = (r1 == r2)
print("RUNS_IDENTIQUES:", same, "| FNV1A_p24:", fnv24, "| OCTETS_p24:", oct24, "| octets_run:", len(r1))
p24 = ("réexécution du canon de la passe 24 : deux exécutions identiques au caractère près, FNV-1a " + fnv24 + ", " + oct24 + " octets — la transcription du canon, l'immuabilité des vingt-trois pièces et la citation rendues ensemble (la voie de fetch seule retouchée : les pièces servies au disque via l'api, le réseau du bac natif refusant le dépôt, le premier essai avouant sa clé « local » hors canon)").encode('utf-8')
full = base + p24 + b'\n'
print("OCTETS:", len(full))
print("FNV:", fnv8(full))
open('canon_final.txt','wb').write(full)
```

### La retouche du canon p24 — la voie de fetch seule

Le canon de la vingt-quatrième passe (consigné intégralement à la session du 24 novembre) est extrait byte-exact du dépôt ; la seule fonction retouchée, la voie de fetch, le reste identique au caractère près :

```python
def fetch(path):
    """RETOUCHE AVOUÉE de la vingt-neuvième passe (5 décembre 2026) : la voie de
    fetch seule changée — le bac natif rendant 403 au réseau, les vingt-trois
    pièces servies au disque par l'API du dépôt, chacune dokimasiée à son blob
    sha avant l'exécution ; l'algorithme identique au caractère près."""
    with open(os.path.join("pieces", path), "r", encoding="utf-8") as f:
        return f.read(), None, "api"
```

Les deux exécutions rendent : FNV1A=9e219d34 OCTETS=8354, sorties identiques au caractère près (cmp rend vrai).
