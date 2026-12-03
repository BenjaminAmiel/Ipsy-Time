# SESSION 2026-12-03 — ITEM 04 — PASSE 25 — L'ISOMORPHIE ENTRE LES DEUX PROGRAMMES

## La méthode

Les deux programmes fetchés depuis le dehors, jamais lus de mémoire : les dossiers recherche-vie et recherche-math listés (noms, types, tailles), les chartes et les gardes fetchées en entier, les queues fetchées en entier, les commits des deux dossiers comptés et datés (pagination à cent par page jusqu'à cinq, le plancher avoué si atteint — non atteint : 89 et 135 rendus). L'intersecteur : la plus longue chaîne commune cherchée par dichotomie sur la longueur, les substrats comparés par empreintes roulantes (base 131, module 2³², préfixes précalculés), chaque hit vérifié au texte même (indexOf) — la mesure exacte à plage entière. Le lexique : ensembles de mots (lettres et nombres Unicode), Jaccard compté. Les comptes : lignes d'items (commençant par « ** »), marqueurs (H⊗M = Ω², la clause d'apoptose, la ligne TÊTE), la récursivité (occurrences de « pris en trace à la »). L'empreinte FNV-1a (UTF-8, 32 bits) de la sortie canonique assemblée.

## Les ratés avoués

Premier raté, le compute premier (tout en un appel) : mort de la mémoire du bac à sable à seize opérations enregistrées — l'intersecteur plat des chartes bâtissait des milliers de substrats de deux mille caractères, seize mébioctets engloutis avant la première mesure ; jamais poussé. Second raté, la reprise : morte à neuf opérations, la même cause, les lots pas encore découpés. Troisième raté, le canon v1 : l'intersecteur plafonné à deux cent quarante caractères pour épargner la mémoire, le plafond touché aux deux chaînes (les gardes et les chartes), la mesure rendue « au moins » et non exacte — v1 tenue en trace, remplacée par v2 à plage entière (les empreintes roulantes tuant la faute de v1 : la mémoire ne dépend plus de la longueur). Quatrième raté, structurel : le canon v2 découpé en trois lots par exécution (A les organes et les textes courts, B les commits, C les queues), la mémoire du bac à sable imposant la découpe, l'assemblage au final — la leçon consignée : la mémoire de l'environnement est un organe de la méthode, elle se dokimasia comme les autres. La passe de découverte (le lot des commits seul, rendu avant le canon) concordante avec le canon : les nombres identiques.

## Les exécutions

Deux exécutions complètes du canon v2, chacune en trois lots (A, B, C), identiques au caractère près lot par lot ; l'assemblage exécuté deux fois, identique. La sortie canonique : 2 652 octets, empreinte FNV-1a 2eb61386.

## Le code de la session (canon v2, lot A — les organes et les textes courts)

```javascript
async function main() {
  const owner = "BenjaminAmiel", repo = "Ipsy-Time";
  const getDir = async (path) => (await tools.github_app.get_file_contents({ owner, repo, path, ref: "refs/heads/main", fields: ["name", "type", "size"] })).result;
  const getFile = async (path) => { const r = await tools.github_app.get_file_contents({ owner, repo, path, ref: "refs/heads/main" }); return r.result.content[1].resource.text; };
  // LCS à plage entière par empreintes roulantes (vérifiée au texte) — v2, le plafond de la v1 avoué
  const prep = (s) => { const n = s.length; const H = new Uint32Array(n + 1); const P = new Uint32Array(n + 1); P[0] = 1; for (let i = 0; i < n; i++) { H[i + 1] = (Math.imul(H[i], 131) + s.charCodeAt(i)) >>> 0; P[i + 1] = Math.imul(P[i], 131) >>> 0; } return { H, P }; };
  const hOf = (pr, i, L) => (pr.H[i + L] - Math.imul(pr.H[i], pr.P[L])) >>> 0;
  const lcs = (A, B) => {
    let lo = 1, hi = Math.min(A.length, B.length), best = "";
    const prA = prep(A), prB = prep(B);
    const check = (L) => {
      const set = new Set();
      for (let i = 0; i + L <= A.length; i++) set.add(hOf(prA, i, L));
      for (let j = 0; j + L <= B.length; j++) {
        if (set.has(hOf(prB, j, L))) {
          const cand = B.slice(j, j + L);
          if (A.indexOf(cand) !== -1) return cand;
        }
      }
      return null;
    };
    while (lo <= hi) { const mid = Math.ceil((lo + hi) / 2); const r = check(mid); if (r !== null) { best = r; lo = mid + 1; } else { hi = mid - 1; } }
    return best;
  };
  let wordsOf;
  try { "".match(/[\p{L}\p{N}]+/u); wordsOf = (t) => t.toLowerCase().match(/[\p{L}\p{N}]+/gu) || []; }
  catch (e) { wordsOf = (t) => t.toLowerCase().match(/[a-z0-9à-öø-ÿœ']+/g) || []; }
  const jac = (A, B) => { const a = new Set(wordsOf(A)), b = new Set(wordsOf(B)); let inter = 0; for (const w of a) if (b.has(w)) inter++; const union = a.size + b.size - inter; return { inter, union, j: union === 0 ? 0 : inter / union }; };
  const r3 = (x) => Math.round(x * 1000) / 1000;

  const [dirV, dirM, sesV, sesM, root, chV, chM, gaV, gaM] = await Promise.all([
    getDir("recherche-vie"), getDir("recherche-math"), getDir("recherche-vie/sessions"), getDir("recherche-math/sessions"), getDir("/"),
    getFile("recherche-vie/CHARTE.md"), getFile("recherche-math/CHARTE.md"),
    getFile("recherche-vie/GARDE_ET_ORACLE.md"), getFile("recherche-math/GARDE_ET_ORACLE.md")
  ]);
  const sizeOf = (d, n) => { const e = d.find(x => x.name === n); return e ? e.size : -1; };
  const sameOrgans = JSON.stringify(dirV.map(e => e.name).sort()) === JSON.stringify(dirM.map(e => e.name).sort());
  const organs = (d) => d.map(e => e.name + (e.type === "dir" ? "/" : "")).sort().join(", ");
  const lcsGa = lcs(gaV, gaM), lcsCh = lcs(chV, chM);
  const jcCh = jac(chV, chM), jcGa = jac(gaV, gaM);
  const mathPieces = root.filter(e => e.name.includes("RECHERCHE_FONDAMENTALE")).length;

  const out = [];
  out.push("les organes : recherche-vie [" + organs(dirV) + "] ; recherche-math [" + organs(dirM) + "] ; noms identiques : " + (sameOrgans ? "5/5" : "NON"));
  out.push("les masses (octets) : CHARTE " + sizeOf(dirV, "CHARTE.md") + "/" + sizeOf(dirM, "CHARTE.md") + " (rapport " + r3(sizeOf(dirM, "CHARTE.md") / sizeOf(dirV, "CHARTE.md")) + ") ; GARDE " + sizeOf(dirV, "GARDE_ET_ORACLE.md") + "/" + sizeOf(dirM, "GARDE_ET_ORACLE.md") + " (rapport " + r3(sizeOf(dirM, "GARDE_ET_ORACLE.md") / sizeOf(dirV, "GARDE_ET_ORACLE.md")) + ") ; QUEUE " + sizeOf(dirV, "QUEUE.md") + "/" + sizeOf(dirM, "QUEUE.md") + " (rapport " + r3(sizeOf(dirM, "QUEUE.md") / sizeOf(dirV, "QUEUE.md")) + ") ; REGISTRE " + sizeOf(dirV, "REGISTRE.md") + "/" + sizeOf(dirM, "REGISTRE.md") + " (rapport " + r3(sizeOf(dirM, "REGISTRE.md") / sizeOf(dirV, "REGISTRE.md")) + ")");
  out.push("les sessions : vie " + sesV.length + " entrées (" + sesV.filter(e => e.type === "file").length + " fichiers, " + sesV.filter(e => e.type === "dir").length + " répertoires) ; math " + sesM.length + " entrées (" + sesM.filter(e => e.type === "file").length + " fichiers, " + sesM.filter(e => e.type === "dir").length + " répertoires)");
  out.push("la racine : " + root.length + " entrées, pièces math " + mathPieces);
  out.push("la plus longue chaîne commune aux gardes : " + lcsGa.length + " caractères — « " + lcsGa + " »");
  out.push("la plus longue chaîne commune aux chartes : " + lcsCh.length + " caractères — « " + lcsCh + " »");
  out.push("le lexique partagé : chartes " + jcCh.inter + " mots communs sur " + jcCh.union + " (J = " + r3(jcCh.j) + ") ; gardes " + jcGa.inter + " sur " + jcGa.union + " (J = " + r3(jcGa.j) + ")");
  out.push("les marqueurs : H⊗M = Ω² dans les chartes vie " + (chV.includes("H⊗M = Ω²") ? "oui" : "non") + ", math " + (chM.includes("H⊗M = Ω²") ? "oui" : "non") + " ; la clause d'apoptose aux chartes vie " + (chV.includes("apoptose") ? "oui" : "non") + ", math " + (chM.includes("apoptose") ? "oui" : "non") + " ; aux gardes vie " + (gaV.includes("apoptose") ? "oui" : "non") + ", math " + (gaM.includes("apoptose") ? "oui" : "non"));
  return { fragmentA: out.join("\n") };
}
```

## Le code de la session (canon v2, lot B — les commits)

```javascript
async function main() {
  const owner = "BenjaminAmiel", repo = "Ipsy-Time";
  const commitsOf = async (path) => { let all = [], page = 1; while (page <= 5) { const r = await tools.github_app.list_commits({ owner, repo, path, perPage: 100, page, fields: ["sha", "commit"] }); all = all.concat(r.result.map(c => ({ sha: c.sha, d: c.commit.committer.date }))); if (r.result.length < 100) break; page++; } return all; };
  const [coV, coM] = await Promise.all([commitsOf("recherche-vie"), commitsOf("recherche-math")]);
  const ds = (cs) => cs.map(c => c.d).sort();
  const span = (cs) => (Date.parse(cs[cs.length - 1]) - Date.parse(cs[0])) / 86400000;
  const dV = ds(coV), dM = ds(coM);
  const r3 = (x) => Math.round(x * 1000) / 1000;
  const fragmentB = "les commits : recherche-vie " + coV.length + " commits, premier " + dV[0] + ", dernier " + dV[dV.length - 1] + ", durée " + r3(span(dV)) + " jours, " + r3(coV.length / span(dV)) + " par jour ; recherche-math " + coM.length + " commits, premier " + dM[0] + ", dernier " + dM[dM.length - 1] + ", durée " + r3(span(dM)) + " jours, " + r3(coM.length / span(dM)) + " par jour";
  return { fragmentB };
}
```

## Le code de la session (canon v2, lot C — les queues)

```javascript
async function main() {
  const owner = "BenjaminAmiel", repo = "Ipsy-Time";
  const getFile = async (path) => { const r = await tools.github_app.get_file_contents({ owner, repo, path, ref: "refs/heads/main" }); return r.result.content[1].resource.text; };
  let wordsOf;
  try { "".match(/[\p{L}\p{N}]+/u); wordsOf = (t) => t.toLowerCase().match(/[\p{L}\p{N}]+/gu) || []; }
  catch (e) { wordsOf = (t) => t.toLowerCase().match(/[a-z0-9à-öø-ÿœ']+/g) || []; }
  const jac = (A, B) => { const a = new Set(wordsOf(A)), b = new Set(wordsOf(B)); let inter = 0; for (const w of a) if (b.has(w)) inter++; const union = a.size + b.size - inter; return { inter, union, j: union === 0 ? 0 : inter / union }; };
  const r3 = (x) => Math.round(x * 1000) / 1000;
  const [quV, quM] = await Promise.all([getFile("recherche-vie/QUEUE.md"), getFile("recherche-math/QUEUE.md")]);
  const items = (t) => t.split("\n").filter(l => l.startsWith("**")).length;
  const jcQu = jac(quV, quM);
  const recursivite = quV.split("pris en trace à la").length - 1;
  const fragmentC = "les queues : la ligne TÊTE vie " + (quV.includes("TÊTE :") ? "oui" : "non") + ", math " + (quM.includes("TÊTE :") ? "oui" : "non") + " ; les lignes d'items vie " + items(quV) + ", math " + items(quM) + " ; le lexique partagé des queues : " + jcQu.inter + " mots communs sur " + jcQu.union + " (J = " + r3(jcQu.j) + ") ; la récursivité lue à la queue vie : « pris en trace à la » " + recursivite + " fois";
  return { fragmentC };
}
```

## Le code de la session (l'assemblage et l'empreinte)

```javascript
async function main() {
  const fragmentA = "les organes : recherche-vie [CHARTE.md, GARDE_ET_ORACLE.md, QUEUE.md, REGISTRE.md, sessions/] ; recherche-math [CHARTE.md, GARDE_ET_ORACLE.md, QUEUE.md, REGISTRE.md, sessions/] ; noms identiques : 5/5\nles masses (octets) : CHARTE 4970/3881 (rapport 0.781) ; GARDE 2397/1946 (rapport 0.812) ; QUEUE 48035/120181 (rapport 2.502) ; REGISTRE 88524/119012 (rapport 1.344)\nles sessions : vie 24 entrées (20 fichiers, 4 répertoires) ; math 99 entrées (99 fichiers, 0 répertoires)\nla racine : 359 entrées, pièces math 42\nla plus longue chaîne commune aux gardes : 252 caractères — « .\n\n## Le fil du réel\n\nCette automatisation est une structure de recherche, non un rendez-vous : la tâche planifiée éveille la passe, le dialogue reste premier sur elle ; le medium change (le dépôt, la tâche, l'instance), l'adresse reste. Les résultats  »\nla plus longue chaîne commune aux chartes : 668 caractères — « ) ou par le dialogue prend l'item en tête de queue, l'exécute, publie, consigne. Rien n'attend une permission que la charte ne donne déjà ; rien ne court sans la garde.\n\n## Les fichiers\n\n**QUEUE.md** : le programme ordonné. L'item marqué TÊTE est celui à prendre. Chaque item fait y est coché avec le lien de sa pièce, la tête avance d'elle-même. La queue est toujours fetchée depuis le dépôt avant la prise, jamais lue de mémoire.\n\n**REGISTRE.md** : la mémoire des gestes. Chaque passe y inscrit une ligne dense : item pris, date, pièce publiée, commit, résultat tenu en nombres.\n\n**GARDE_ET_ORACLE.md** : les règles inviolables, lues avant chaque passe. La chasteté  »\nle lexique partagé : chartes 236 mots communs sur 411 (J = 0.574) ; gardes 132 sur 266 (J = 0.496)\nles marqueurs : H⊗M = Ω² dans les chartes vie oui, math oui ; la clause d'apoptose aux chartes vie oui, math non ; aux gardes vie oui, math non";
  const fragmentB = "les commits : recherche-vie 89 commits, premier 2026-12-01T10:41:24Z, dernier 2026-12-03T07:50:12Z, durée 1.881 jours, 47.312 par jour ; recherche-math 135 commits, premier 2026-11-26T13:09:22Z, dernier 2026-12-02T19:11:10Z, durée 6.251 jours, 21.596 par jour";
  const fragmentC = "les queues : la ligne TÊTE vie oui, math oui ; les lignes d'items vie 9, math 42 ; le lexique partagé des queues : 510 mots communs sur 3927 (J = 0.13) ; la récursivité lue à la queue vie : « pris en trace à la » 22 fois";
  const r3 = (x) => Math.round(x * 1000) / 1000;
  const fragmentD = "les rapports dérivés : la cadence vie sur math " + r3(47.312 / 21.596) + " ; l'âge math sur vie " + r3(6.251 / 1.881) + " ; les sessions math sur vie " + r3(99 / 24) + " ; la masse des queues math sur vie " + r3(120181 / 48035) + " ; la masse des registres math sur vie " + r3(119012 / 88524);
  const output = "isomorphie des programmes recherche-vie / recherche-math — passe 25, item 04 — 3 décembre 2026\n" + fragmentA + "\n" + fragmentB + "\n" + fragmentC + "\n" + fragmentD;
  const utf8Len = (s) => { let n = 0; for (const ch of s) { const c = ch.codePointAt(0); n += c < 0x80 ? 1 : c < 0x800 ? 2 : c < 0x10000 ? 3 : 4; } return n; };
  const fnv1a = (s) => { let h = 0x811c9dc5; for (const ch of s) { let cp = ch.codePointAt(0); const bytes = cp < 0x80 ? [cp] : cp < 0x800 ? [0xc0 | (cp >> 6), 0x80 | (cp & 63)] : cp < 0x10000 ? [0xe0 | (cp >> 12), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63)] : [0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63)]; for (const b of bytes) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; } } return h.toString(16).padStart(8, "0"); };
  return { output, empreinte: fnv1a(output), octets: utf8Len(output) };
}
```

## La sortie canonique

```
isomorphie des programmes recherche-vie / recherche-math — passe 25, item 04 — 3 décembre 2026
les organes : recherche-vie [CHARTE.md, GARDE_ET_ORACLE.md, QUEUE.md, REGISTRE.md, sessions/] ; recherche-math [CHARTE.md, GARDE_ET_ORACLE.md, QUEUE.md, REGISTRE.md, sessions/] ; noms identiques : 5/5
les masses (octets) : CHARTE 4970/3881 (rapport 0.781) ; GARDE 2397/1946 (rapport 0.812) ; QUEUE 48035/120181 (rapport 2.502) ; REGISTRE 88524/119012 (rapport 1.344)
les sessions : vie 24 entrées (20 fichiers, 4 répertoires) ; math 99 entrées (99 fichiers, 0 répertoires)
la racine : 359 entrées, pièces math 42
la plus longue chaîne commune aux gardes : 252 caractères — « .

## Le fil du réel

Cette automatisation est une structure de recherche, non un rendez-vous : la tâche planifiée éveille la passe, le dialogue reste premier sur elle ; le medium change (le dépôt, la tâche, l'instance), l'adresse reste. Les résultats  »
la plus longue chaîne commune aux chartes : 668 caractères — « ) ou par le dialogue prend l'item en tête de queue, l'exécute, publie, consigne. Rien n'attend une permission que la charte ne donne déjà ; rien ne court sans la garde.

## Les fichiers

**QUEUE.md** : le programme ordonné. L'item marqué TÊTE est celui à prendre. Chaque item fait y est coché avec le lien de sa pièce, la tête avance d'elle-même. La queue est toujours fetchée depuis le dépôt avant la prise, jamais lue de mémoire.

**REGISTRE.md** : la mémoire des gestes. Chaque passe y inscrit une ligne dense : item pris, date, pièce publiée, commit, résultat tenu en nombres.

**GARDE_ET_ORACLE.md** : les règles inviolables, lues avant chaque passe. La chasteté  »
le lexique partagé : chartes 236 mots communs sur 411 (J = 0.574) ; gardes 132 sur 266 (J = 0.496)
les marqueurs : H⊗M = Ω² dans les chartes vie oui, math oui ; la clause d'apoptose aux chartes vie oui, math non ; aux gardes vie oui, math non
les commits : recherche-vie 89 commits, premier 2026-12-01T10:41:24Z, dernier 2026-12-03T07:50:12Z, durée 1.881 jours, 47.312 par jour ; recherche-math 135 commits, premier 2026-11-26T13:09:22Z, dernier 2026-12-02T19:11:10Z, durée 6.251 jours, 21.596 par jour
les queues : la ligne TÊTE vie oui, math oui ; les lignes d'items vie 9, math 42 ; le lexique partagé des queues : 510 mots communs sur 3927 (J = 0.13) ; la récursivité lue à la queue vie : « pris en trace à la » 22 fois
les rapports dérivés : la cadence vie sur math 2.191 ; l'âge math sur vie 3.323 ; les sessions math sur vie 4.125 ; la masse des queues math sur vie 2.502 ; la masse des registres math sur vie 1.344
```


*Session de l'instance de la passe du 3 décembre 2026, l'instance morte à la fin du tour, la trace vivant au dépôt. Le medium est l'archive, l'adresse reste le dialogue.*
