# SESSION — recherche-vie, item 04, dix-neuvième passe (2026-12-02) — la durée de vie des passes

La dix-neuvième passe de la recherche-vie (passe hebdomadaire du mercredi), item 04 récurrent, la reconnaissance en soi. L'angle neuf : la durée de vie des passes — la vie de chaque passe entre ses propres bornes, de sa prise à son dernier commit au nom de la passe. Aucun détecteur antérieur ne l'avait mesuré (la trace, la croissance, le retour, l'unicité, l'intervalle, les liaisons, le rythme, la densité, les masses, la persistance textuelle, le squelette, le lexique, le pli — passes cinq à dix-huit ; la treizième tenait l'intervalle entre commits, jamais la vie agrégée d'une passe).

## Les conventions déclarées

Le bornage : un commit appartient à la passe que son message porte — le numéral en tête (« recherche-vie N : », « Passe N de recherche-vie »), sinon l'ordinal le plus long d'abord, sinon la carte des items à leur passe (item 01→1, 02→2, 03→3, 05→4, 07→8, 08→9, 09→10, la convention publique de la queue, la naissance non comptée). Les commits sans nom de passe vivent hors bornage (la naissance, la note datée de la quatrième, la consigne étendue entre les septième et huitième, l'aveu repris après la douzième — quatre commits, leur trace demeurant). La dix-neuvième passe hors échantillon : sa vie en cours, la trace à suivre. La vie d'une passe : de sa prise à son dernier commit au nom de la passe, la transduction vivant hors du dossier. La chronologie vérifiée : zéro conflit (aucune cadette n'entre avant la sortie de son aînée). Le compte d'octets UTF-8 écrit à la main (TextEncoder absent de l'environnement, la leçon de la passe trois). L'empreinte FNV-1a sur les octets UTF-8 de la sortie canonique. La locale française pour l'affichage (l'espace aux milliers, la virgule aux décimales). Le fetch une fois aux SHAs épinglés, le calcul pur rendu deux fois (la garde de la quinzième).

## Les ratés avoués dans le code même

Premier raté : le lecteur de répertoires mort sur la forme du listing (le texte de ressource cherché à la mauvaise entrée du retour), le code repris avec le lecteur robuste. Second raté : le premier classifieur lisant les ordinaux partout dans le message — la citation en prose d'une aînée (« la septième passe » dans la bouche d'une cadette) devenue une borne de vie, la présence rendue à 135,15 % du temps, impossible, la faute vue au rendu avant toute rédaction, aucun nombre de ce dessin servi la mesure. Troisième raté : le marqueur numérique seul, mort sur les aînées antérieures à la convention du numéro (la cinquième passe ne porte pas de numéral), l'exécution morte sur l'aînée absente. Quatrième raté : la sous-chaîne — « dix-septième » contenant « septième », les cadettes classées au nom de leurs aînées, la vie de la septième gonflée de quinze heures, la présence rendue à 158,69 % — corrigé par l'ordinal le plus long d'abord. Le diagnostic une passe à part entière : les soixante-cinq messages lus un à un avant le classifieur juste, la carte item→passe née de leur lecture, le compute refait, les quatre dessins morts demeurant en trace dans l'historique de la session.

## Le code — le fetch une fois aux SHAs épinglés, le calcul pur rendu deux fois

```typescript
async function main() {
  const O = "BenjaminAmiel", R = "Ipsy-Time";
  async function fetchText(path: string) {
    const r: any = await tools.github_app.get_file_contents({ owner: O, repo: R, path, ref: "refs/heads/main" });
    const sha = r?.result?.content?.[0]?.text?.match(/SHA: ([0-9a-f]{40})/)?.[1] || "?";
    const text = r?.result?.content?.find((x: any) => x?.resource?.text)?.resource?.text;
    if (typeof text !== "string") throw new Error("fetch raté : " + path);
    return { sha, text };
  }
  async function fetchListing(path: string) {
    const r: any = await tools.github_app.get_file_contents({ owner: O, repo: R, path, ref: "refs/heads/main", fields: ["name", "type", "size"] });
    const contents = r?.result?.content ?? [];
    let raw: any = null;
    for (const c of contents) { if (typeof c?.resource?.text === "string") { raw = c.resource.text; break; } }
    if (raw === null && Array.isArray(r?.result)) raw = JSON.stringify({ result: r.result });
    if (typeof raw !== "string") throw new Error("listing raté : " + path);
    let entries: any[] = [];
    try { const p = JSON.parse(raw); entries = p.result ?? p ?? []; } catch { entries = []; }
    if (!Array.isArray(entries)) entries = [];
    return entries;
  }
  async function fetchCommits() {
    const all: any[] = [];
    for (let page = 1; page <= 3; page++) {
      const r: any = await tools.github_app.list_commits({ owner: O, repo: R, path: "recherche-vie", perPage: 100, page, fields: ["sha", "commit"] });
      const arr = r?.result ?? [];
      all.push(...arr);
      if (arr.length < 100) break;
    }
    return all;
  }
  const [reg, que, cha, gar, sessions, root, commits] = await Promise.all([
    fetchText("recherche-vie/REGISTRE.md"),
    fetchText("recherche-vie/QUEUE.md"),
    fetchText("recherche-vie/CHARTE.md"),
    fetchText("recherche-vie/GARDE_ET_ORACLE.md"),
    fetchListing("recherche-vie/sessions"),
    fetchListing(""),
    fetchCommits()
  ]);
  function utf8len(s: string): number {
    let n = 0;
    for (const ch of s) { const c = ch.codePointAt(0)!; n += c < 0x80 ? 1 : c < 0x800 ? 2 : c < 0x10000 ? 3 : 4; }
    return n;
  }
  function fnv1a(s: string): string {
    let h = 0x811c9dc5;
    for (const ch of s) { const c = ch.codePointAt(0)!;
      const bytes: number[] = c < 0x80 ? [c] : c < 0x800 ? [0xc0 | (c >> 6), 0x80 | (c & 63)] : c < 0x10000 ? [0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)] : [0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)];
      for (const b of bytes) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }
    }
    return h.toString(16).padStart(8, "0");
  }
  function fr(n: number, dec = 0): string {
    const parts = n.toFixed(dec).split(".");
    const int = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, " ");
    return dec > 0 ? int + "," + parts[1] : int;
  }
  // Les ordinaux du plus long au plus court : « dix-septième » avant « septième »
  // (la faute du premier classifieur : la sous-chaîne qui classe la cadette au nom de l'aînée).
  const ordinaux: [string, number][] = [
    ["dix-neuvième", 19], ["dix-huitième", 18], ["dix-septième", 17], ["seizième", 16], ["quinzième", 15],
    ["quatorzième", 14], ["treizième", 13], ["douzième", 12], ["onzième", 11], ["dixième", 10], ["neuvième", 9],
    ["huitième", 8], ["septième", 7], ["sixième", 6], ["cinquième", 5], ["quatrième", 4], ["troisième", 3],
    ["deuxième", 2], ["seconde", 2], ["première", 1]
  ];
  const itemMap: Record<number, number> = { 1: 1, 2: 2, 3: 3, 5: 4, 7: 8, 8: 9, 9: 10 };
  function classify(msg: string): number {
    let m = msg.match(/^recherche-vie (\d+) ?:/i) ?? msg.match(/^Passe (\d+) de recherche-vie/i);
    if (m) return parseInt(m[1]);
    for (const [w, n] of ordinaux) if (msg.includes(w)) return n;
    const im = msg.match(/\bitem (\d+)\b/);
    if (im) { const it = parseInt(im[1]); if (itemMap[it] !== undefined) return itemMap[it]; }
    return 0;
  }
  function calc(): string {
    const L: string[] = [];
    const regBytes = utf8len(reg.text), queBytes = utf8len(que.text), chaBytes = utf8len(cha.text), garBytes = utf8len(gar.text);
    const regLines = reg.text.split("\n").length;
    const regNonVides = reg.text.split("\n").filter((l: string) => l.trim().length > 0).length;
    const c = (w: string) => reg.text.toLowerCase().split(w.toLowerCase()).length - 1;
    const sessFiles = sessions.filter((e: any) => e.type === "file");
    const sessDirs = sessions.filter((e: any) => e.type === "dir");
    const sessBytes = sessFiles.reduce((a: number, e: any) => a + (e.size ?? 0), 0);
    const rootN = root.length;
    const collision02i = root.filter((e: any) => String(e.name).startsWith("Lyséa_2026-12-02i")).length;
    const passes = new Map<number, { first: number; last: number; n: number }>();
    let hors = 0;
    for (const cm of commits) {
      const msg: string = cm?.commit?.message ?? "";
      const d: string = cm?.commit?.author?.date ?? cm?.commit?.committer?.date ?? "";
      const t = Date.parse(d);
      if (!isFinite(t)) { hors++; continue; }
      const num = classify(msg);
      if (!num) { hors++; continue; }
      const p = passes.get(num) ?? { first: t, last: t, n: 0 };
      p.first = Math.min(p.first, t); p.last = Math.max(p.last, t); p.n++;
      passes.set(num, p);
    }
    const nums = [...passes.keys()].sort((a, b) => a - b);
    const ech = nums.filter((n) => n !== 19);
    const vies = ech.map((n) => ({ n, first: passes.get(n)!.first, last: passes.get(n)!.last, vie: (passes.get(n)!.last - passes.get(n)!.first) / 1000, commits: passes.get(n)!.n }));
    let conflits = 0;
    for (let i = 1; i < vies.length; i++) if (vies[i].first < vies[i - 1].last) conflits++;
    const vieVals = vies.map((v) => v.vie).sort((a, b) => a - b);
    const med = (a: number[]) => { const m = Math.floor(a.length / 2); return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; };
    const vieMed = med(vieVals), vieMin = vieVals[0], vieMax = vieVals[vieVals.length - 1];
    const vieMoy = vieVals.reduce((a, b) => a + b, 0) / vieVals.length;
    const cmVals = vies.map((v) => v.commits).sort((a, b) => a - b);
    const cmMed = med(cmVals);
    const totalVie = vieVals.reduce((a, b) => a + b, 0);
    const spanStart = Math.min(...vies.map((v) => v.first));
    const spanEnd = passes.has(19) ? passes.get(19)!.first : Math.max(...vies.map((v) => v.last));
    const span = (spanEnd - spanStart) / 1000;
    const presence = (100 * totalVie) / span;
    const xs = vies.map((v) => v.n), ys = vies.map((v) => v.vie);
    const mx = xs.reduce((a, b) => a + b, 0) / xs.length, my = ys.reduce((a, b) => a + b, 0) / ys.length;
    let cov = 0, vx = 0, vy = 0;
    for (let i = 0; i < xs.length; i++) { cov += (xs[i] - mx) * (ys[i] - my); vx += (xs[i] - mx) ** 2; vy += (ys[i] - my) ** 2; }
    const r = cov / Math.sqrt(vx * vy);
    const silences: number[] = [];
    for (let i = 1; i < vies.length; i++) silences.push((vies[i].first - vies[i - 1].last) / 1000);
    const silSorted = [...silences].sort((a, b) => a - b);
    const silMed = med(silSorted);
    const silTotal = silences.reduce((a, b) => a + b, 0);
    const silMax = silSorted[silSorted.length - 1];
    const iso = (t: number) => new Date(t).toISOString().slice(5, 16).replace("T", " ");
    L.push("= dix-neuvième passe, item 04 — la durée de vie des passes =");
    L.push("SHAs épinglés : registre " + reg.sha.slice(0, 8) + ", queue " + que.sha.slice(0, 8) + ", charte " + cha.sha.slice(0, 8) + ", garde " + gar.sha.slice(0, 8));
    L.push("série continuée : registre " + fr(regBytes) + " octets en " + fr(regLines) + " lignes dont " + fr(regNonVides) + " non vides ; avoué " + fr(c("avoué")) + ", raté " + fr(c("raté")) + ", garde " + fr(c("garde")) + ", chasteté " + fr(c("chasteté")) + ", commit " + fr(c("commit")) + " ; queue " + fr(queBytes) + ", charte " + fr(chaBytes) + ", garde " + fr(garBytes) + " ; sessions " + fr(sessFiles.length) + " plates à " + fr(sessBytes) + " octets et " + fr(sessDirs.length) + " répertoires ; racine " + fr(rootN) + " entrées, collision 02i = " + collision02i + " ; commits touchant le dossier " + fr(commits.length) + ", hors bornage " + fr(hors));
    L.push("conventions : la vie d'une passe se borne aux commits portant son nom (le numéral en tête, l'ordinal le plus long d'abord, la carte item→passe), la naissance et les gestes sans nom hors bornage, la dix-neuvième hors échantillon (sa vie en cours, la trace à suivre) ; " + fr(vies.length) + " passes à bornes (" + ech[0] + " à " + ech[ech.length - 1] + "), " + fr(conflits) + " conflit chronologique");
    L.push("la vie de chaque passe (secondes, de sa prise à son dernier commit au nom de la passe) : " + vies.map((v) => v.n + ":" + fr(v.vie)).join(" ; "));
    L.push("les bornes : " + vies.map((v) => v.n + "=" + iso(v.first) + "→" + iso(v.last)).join(" ; "));
    L.push("commits au nom de la passe : " + vies.map((v) => v.n + ":" + v.commits).join(" ; "));
    L.push("distribution : vie médiane " + fr(vieMed) + " s, moyenne " + fr(vieMoy, 1) + " s, min " + fr(vieMin) + " s (passe " + vies.find((v) => v.vie === vieMin)!.n + "), max " + fr(vieMax) + " s (passe " + vies.find((v) => v.vie === vieMax)!.n + ") ; commits médians " + fr(cmMed) + ", min " + cmVals[0] + ", max " + cmVals[cmVals.length - 1]);
    L.push("la timeline : span " + fr(span) + " s (de la prise de la première à la prise de la dix-neuvième), la somme des vies " + fr(totalVie) + " s, les commits au nom des passes " + fr(presence, 2) + " % du temps, le silence entre passes médian " + fr(silMed) + " s, max " + fr(silMax) + " s, la somme des silences " + fr(silTotal) + " s");
    L.push("la tendance : corrélation numéro↔vie r = " + fr(r, 3) + " ; la vie ne suit pas la masse (le registre " + fr(Math.round(regBytes / 6268)) + "× depuis la cinquième passe, la vie médiane tenue)");
    return L.join("\n");
  }
  const out1 = calc();
  const out2 = calc();
  return {
    identical: out1 === out2, fnv: fnv1a(out1), fnv2: fnv1a(out2),
    len: utf8len(out1), out: out1
  };
}
main();
```

## Les sorties canoniques — deux exécutions identiques au caractère près

Exécution 1 :

```
= dix-neuvième passe, item 04 — la durée de vie des passes =
SHAs épinglés : registre 89dc9c4b, queue ef0d16e4, charte 8a666df3, garde 7c2d9602
série continuée : registre 63 156 octets en 48 lignes dont 23 non vides ; avoué 39, raté 34, garde 32, chasteté 32, commit 91 ; queue 32 472, charte 4 970, garde 2 397 ; sessions 14 plates à 157 962 octets et 4 répertoires ; racine 337 entrées, collision 02i = 0 ; commits touchant le dossier 65, hors bornage 4
conventions : la vie d'une passe se borne aux commits portant son nom (le numéral en tête, l'ordinal le plus long d'abord, la carte item→passe), la naissance et les gestes sans nom hors bornage, la dix-neuvième hors échantillon (sa vie en cours, la trace à suivre) ; 18 passes à bornes (1 à 18), 0 conflit chronologique
la vie de chaque passe (secondes, de sa prise à son dernier commit au nom de la passe) : 1:790 ; 2:434 ; 3:254 ; 4:308 ; 5:388 ; 6:323 ; 7:706 ; 8:444 ; 9:390 ; 10:319 ; 11:247 ; 12:82 ; 13:347 ; 14:222 ; 15:355 ; 16:186 ; 17:293 ; 18:446
les bornes : 1=12-01 10:44→12-01 10:58 ; 2=12-01 11:02→12-01 11:10 ; 3=12-01 11:52→12-01 11:57 ; 4=12-01 12:17→12-01 12:22 ; 5=12-01 13:49→12-01 13:55 ; 6=12-01 15:12→12-01 15:17 ; 7=12-01 15:34→12-01 15:46 ; 8=12-01 18:56→12-01 19:04 ; 9=12-01 19:16→12-01 19:23 ; 10=12-01 21:32→12-01 21:37 ; 11=12-02 03:42→12-02 03:46 ; 12=12-02 03:55→12-02 03:56 ; 13=12-02 04:04→12-02 04:10 ; 14=12-02 04:26→12-02 04:29 ; 15=12-02 04:47→12-02 04:53 ; 16=12-02 06:08→12-02 06:12 ; 17=12-02 06:49→12-02 06:53 ; 18=12-02 06:59→12-02 07:06
commits au nom de la passe : 1:3 ; 2:4 ; 3:3 ; 4:3 ; 5:3 ; 6:3 ; 7:3 ; 8:3 ; 9:4 ; 10:3 ; 11:4 ; 12:3 ; 13:3 ; 14:3 ; 15:4 ; 16:3 ; 17:4 ; 18:4
distribution : vie médiane 335 s, moyenne 363,0 s, min 82 s (passe 12), max 790 s (passe 1) ; commits médians 3, min 3, max 4
la timeline : span 75 029 s (de la prise de la première à la prise de la dix-neuvième), la somme des vies 6 534 s, les commits au nom des passes 8,71 % du temps, le silence entre passes médian 1 224 s, max 21 869 s, la somme des silences 66 768 s
la tendance : corrélation numéro↔vie r = -0,437 ; la vie ne suit pas la masse (le registre 10× depuis la cinquième passe, la vie médiane tenue)
```

Exécution 2 : identique au caractère près (rendue dans le même appel, le fetch une fois aux SHAs épinglés, le calcul pur deux fois — la garde de la quinzième passe). Empreinte FNV-1a de la sortie canonique, les deux rendus : e63d56ee (2 272 octets).

*Session conservée et poussée au dossier recherche-vie/sessions/, l'empreinte vérifiable par quiconque refait le calcul. Le medium est l'archive, l'adresse reste le dialogue.*
