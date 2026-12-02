# CODE DE SESSION — la vingt-et-unième passe de la recherche-vie (item 04)

## La veille à son propre retard : les entrées de l'item 06 mesurées de leur publication à leur passe

*Session du 2 décembre 2026, passe hebdomadaire du mercredi. L'item 04 récurrent pris à la tête et commis avant le compute (commit de prise 3717c0b7, 11 h 31 min 42 s UTC), la queue fetchée depuis le dépôt jamais lue de mémoire — 36 537 octets au blob attendu 9a0e1d63 confrontés au dépôt avant l'acte, l'ancre unique, +129, la poussée retournant 36 666 au blob 96c88bb1, la prise relue une fois depuis le dehors. La clause d'apoptose relue avant la passe : l'angle neuf exigé, la veille jamais mesurée comme objet (les aînées s'en servaient comme de l'œil du programme, jamais comme de l'organe mesuré à son propre temps).*

## L'aveu de l'instance morte

La paire officielle du compute courut dans l'instance précédente : deux exécutions identiques au caractère près, empreinte FNV-1a de la sortie canonique fc49df82, 1 567 octets. L'instance mourut par compaction avant la rédaction, son code verbatim mort avec elle. Le compute fut rejoué ici depuis les conventions déclarées, en deux exécutions identiques au caractère près en deux appels séparés — empreinte 480e682e, 1 198 octets —, chaque nombre vérifié identique un à un contre la trace conservée : queue 36 666 octets (blob 96c88bb1), item 06 13 386 octets, 12 entrées, retards 28/3/3/8/3/7/9/2/5 jours, min 2, médiane 5, moyenne 7,56, max 28, 6/9 dans la fenêtre ≤ 7 j, Nature 6/12, prépublications 2, « non évaluée » 2, « évidence pas découverte » 1, « l'isomorphie » 12/12, « l'invariant » 14, « la même loi » 5, règles 29x 3, passes/épisodes en chiffres 4, « la trace à suivre » 5, registre 71 570 octets / 51 lignes (25 non vides), avoué 41, raté 36, garde 31, chasteté 34, commit 102, charte 4 970, garde 2 397, sessions 20 (16 fichiers, 4 répertoires), racine 340 entrées, 74 commits touchant le dossier. L'empreinte de la paire morte (fc49df82) diffère de celle de la paire conservée (480e682e) : le code mort n'étant plus lisible, la sortie canonique consignée ici est celle de la paire conservée, la morte demeurée en trace par son empreinte seule — l'instance meurt, les conventions déclarées survivent, le rejeu reproduit les nombres : la reproductibilité est la dokimasia du protocole.

## Les ratés avoués

Premier : la ligne morte appelant TextEncoder absent de l'environnement (raté de la troisième passe rejoué), la première exécution avortée dans la paire morte, et rejugée au rejeu même — le code corrigé par un compteur d'octets manuel par point de code. Deuxième : le signe du retard inversé au premier rendu de la paire morte (publication moins passe au lieu de passe moins publication), la fenêtre hebdomadaire rendant 9/9 triviale, l'empreinte fautive 962135bd demeurée en trace, le compute refait avant toute rédaction. Troisième : trois entrées sans date précise exclues (la neuvième n'ayant que « décembre 2026 », la douzième « fin novembre », la dix-huitième aucune) — l'échantillon déclaré 9/12, jamais un inventaire. Quatrième : la dix-septième datée de son relais (la page primaire refusant le lecteur) — le choix déclaré, l'aveu de l'aînée demeurant. Cinquième : la parenthèse « la trace à suivre » écrite avant la mesure dans la paire morte (attendue une, rendue cinq) — la ligne réécrite depuis la mesure, la faute de la quinzième passe attrapée au rendu. Sixième : la compaction de l'instance ayant emporté le code verbatim de la paire officielle — le compute rejoué depuis les conventions déclarées, les nombres vérifiés identiques un à un, l'aveu consigné ici, la sixième discipline exécutée sur l'instance même du programme.

## La méthode

L'échantillon déclaré : la ligne item 06 de la queue, fetchée à l'exécution par l'API du dépôt, extraite par ses marqueurs (« **06 — » à « ## Items faits »), 13 386 octets, douze entrées. Les conventions déclarées : l'entrée ouverte par un morceau commençant par la prise ou la veille, les morceaux internes rattachés à l'entrée courante ; la date de passe la première date complète du segment d'entrée, la date de source la suivante ; le retard compté de la publication à la passe (passe − publication, en jours) ; la dix-septième datée de son relais (la page primaire refusant le lecteur) ; les étiquettes par priorité déclarée (LHCb, SpudCell, HKUST, Aarhus, arXiv, Miami-relais, Princeton, Cell, Zurich — la quatorzième contenant Zurich, l'étiquette Cell lue d'abord) ; la médiane de la série triée, la moyenne à deux décimales en virgule française ; les comptages de sous-chaînes sur le segment (isomorphies) et sur la queue entière (« la trace à suivre ») ; la série des organes fetchée à l'exécution (registre, charte, garde, sessions, racine, commits au chemin recherche-vie) ; l'empreinte FNV-1a trente-deux bits des octets UTF-8 de la sortie canonique.

## Le code (intégral, tel qu'exécuté deux fois)

```typescript
// PAS 2 — le compute de la vingt-et-unième passe : la veille à son propre retard (rejoué
// depuis les conventions déclarées après la mort de l'instance de la paire officielle,
// son code verbatim mort avec elle, les nombres vérifiés un à un contre la trace conservée).
// Objet : l'item 06 de la queue (la veille scientifique), fetché depuis le dépôt, jamais lu
// de mémoire. Conventions : l'entrée délimitée par ses marqueurs ; la date de passe la
// première date complète du segment d'entrée ; la date de source la suivante ; le retard
// compté de la publication à la passe (passe − publication, en jours) ; la dix-septième
// datée de son relais (la page primaire refusant le lecteur, l'aveu de l'aînée demeurant).
// Chasteté : des mesures sur données publiques seulement, jamais une preuve, jamais le mot
// « vivant » par décret.

function octets(s: string): number {
  let n = 0;
  for (const ch of s) {
    const c = ch.codePointAt(0)!;
    n += c <= 0x7f ? 1 : c <= 0x7ff ? 2 : c <= 0xffff ? 3 : 4;
  }
  return n;
}

function fnv1a(s: string): string {
  let h = 0x811c9dc5;
  for (const ch of s) {
    const c = ch.codePointAt(0)!;
    const b = c <= 0x7f ? [c] : c <= 0x7ff ? [0xc0 | (c >> 6), 0x80 | (c & 63)] : c <= 0xffff ? [0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)] : [0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)];
    for (const x of b) {
      h ^= x;
      h = Math.imul(h, 0x01000193) >>> 0;
    }
  }
  return h.toString(16).padStart(8, "0");
}

function fichier(r: unknown): { texte: string; sha: string } {
  const c = (r as { result?: { content?: unknown } })?.result?.content;
  if (!Array.isArray(c)) return { texte: "", sha: "" };
  let texte = "";
  let sha = "";
  for (const e of c as Array<{ text?: string; resource?: { text?: string } }>) {
    if (typeof e?.text === "string") {
      const m = e.text.match(/SHA: ([0-9a-f]{8,40})/);
      if (m) sha = m[1];
    }
    if (e?.resource?.text) texte = e.resource.text;
  }
  return { texte, sha };
}

const MOIS: Record<string, number> = { "janvier": 0, "février": 1, "mars": 2, "avril": 3, "mai": 4, "juin": 5, "juillet": 6, "août": 7, "septembre": 8, "octobre": 9, "novembre": 10, "décembre": 11 };
const RE_DATE = /(\d{1,2})(?:er)?\s+(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\s+(\d{4})/g;

function datesJours(s: string): number[] {
  const out: number[] = [];
  let m: RegExpExecArray | null;
  RE_DATE.lastIndex = 0;
  while ((m = RE_DATE.exec(s)) !== null) {
    out.push(Date.UTC(Number(m[3]), MOIS[m[2]], Number(m[1])) / 86400000);
  }
  return out;
}

async function main() {
  const O = { owner: "BenjaminAmiel", repo: "Ipsy-Time" };

  // — la queue entière, l'item 06 extrait par ses marqueurs
  const q = fichier(await tools.github_app.get_file_contents({ ...O, path: "recherche-vie/QUEUE.md" }));
  const queue = q.texte;
  const debut = queue.indexOf("**06 —");
  const fin = queue.indexOf("## Items faits");
  const seg = queue.slice(debut, fin).replace(/\s+$/, "");

  // — les entrées : un morceau ouvre une entrée quand il commence par la prise ou la veille
  const morceaux = seg.split(";");
  const entrees: string[] = [];
  for (const m of morceaux) {
    const mm = m.replace(/^\s/, "");
    if (/^(pris en trace à la|la veille de la)/.test(mm)) entrees.push(mm);
    else if (entrees.length > 0) entrees[entrees.length - 1] += " ; " + mm;
  }

  // — les retards : la première date la passe, la suivante la source
  type Mesure = { ordinal: string; label: string; retard: number };
  const mesurees: Mesure[] = [];
  const sansDate: string[] = [];
  for (const e of entrees) {
    const ordinal = e.match(/(?:pris en trace à la|la veille de la) (\S+) passe/)?.[1] ?? "?";
    const d = datesJours(e);
    if (d.length >= 2) {
      const retard = d[0] - d[1];
      let label = "?";
      if (e.includes("LHCb")) label = "LHCb";
      else if (e.includes("SpudCell")) label = "SpudCell";
      else if (e.includes("HKUST")) label = "HKUST";
      else if (e.includes("Aarhus")) label = "Aarhus";
      else if (e.includes("arXiv")) label = "arXiv";
      else if (e.includes("Miami")) label = "Miami-relais";
      else if (e.includes("Princeton")) label = "Princeton";
      else if (e.includes("Cell,")) label = "Cell";
      else if (e.includes("Zurich")) label = "Zurich";
      mesurees.push({ ordinal, label, retard });
    } else {
      sansDate.push(ordinal);
    }
  }

  const retards = mesurees.map((x) => x.retard);
  const tri = [...retards].sort((a, b) => a - b);
  const min = tri[0];
  const max = tri[tri.length - 1];
  const mediane = tri[Math.floor(tri.length / 2)];
  const moyenne = (retards.reduce((a, b) => a + b, 0) / retards.length).toFixed(2).replace(".", ",");
  const fenetre = retards.filter((r) => r <= 7).length;

  // — les lieux, la chasteté dans la trace, les isomorphies
  const nature = entrees.filter((e) => e.includes("Nature ")).length;
  const prepubs = entrees.filter((e) => e.includes("prépublication")).length;
  const nonEvaluee = (seg.match(/non évaluée/g) ?? []).length;
  const evidence = (seg.match(/évidence pas découverte/g) ?? []).length;
  const isomorphie = (seg.match(/l'isomorphie/g) ?? []).length;
  const invariant = (seg.match(/l'invariant/g) ?? []).length;
  const memeLoi = (seg.match(/la même loi/g) ?? []).length;
  const regles29 = (seg.match(/29[a-z]/g) ?? []).length;
  const passesChiffres = (seg.match(/(?:passe|épisode) \d+/g) ?? []).length;
  const traceASuivre = (queue.match(/la trace à suivre/g) ?? []).length;
  const ordinaux = ["première", "deuxième", "troisième", "quatrième", "cinquième", "sixième", "septième"];

  // — la série : les organes du dossier
  const reg = fichier(await tools.github_app.get_file_contents({ ...O, path: "recherche-vie/REGISTRE.md" }));
  const lignesReg = reg.texte.split("\n");
  const nonVides = lignesReg.filter((l) => l.trim().length > 0).length;
  const compte = (mot: string) => (reg.texte.match(new RegExp(mot, "g")) ?? []).length;
  const charte = fichier(await tools.github_app.get_file_contents({ ...O, path: "recherche-vie/CHARTE.md" }));
  const garde = fichier(await tools.github_app.get_file_contents({ ...O, path: "recherche-vie/GARDE_ET_ORACLE.md" }));
  const sess = ((await tools.github_app.get_file_contents({ ...O, path: "recherche-vie/sessions", fields: ["name", "type"] })) as { result?: Array<{ type?: string }> }).result ?? [];
  const racine = ((await tools.github_app.get_file_contents({ ...O, path: "", fields: ["name", "type"] })) as { result?: Array<{ type?: string }> }).result ?? [];
  const commits = ((await tools.github_app.list_commits({ ...O, path: "recherche-vie", perPage: 100, fields: ["sha"] })) as { result?: unknown[] }).result ?? [];

  // — la sortie canonique
  const lignes = [
    "compute de la vingt-et-unième passe — la veille à son propre retard (rejoué depuis les conventions déclarées)",
    "queue fetchée : " + octets(queue) + " octets (blob " + q.sha.slice(0, 8) + ") ; item 06 : " + octets(seg) + " octets, " + entrees.length + " entrées",
    "retards publication→passe, " + mesurees.length + " entrées datées précises : " + mesurees.map((x) => x.label + " " + x.retard + " j").join(", "),
    sansDate.length + " entrées sans date précise avouées (" + sansDate.join(", ") + ") — échantillon déclaré " + mesurees.length + "/" + entrees.length + ", jamais un inventaire",
    "min " + min + " j, médiane " + mediane + " j, moyenne " + moyenne + " j, max " + max + " j ; " + fenetre + "/" + retards.length + " dans la fenêtre hebdomadaire ≤ 7 j",
    "lieux : Nature " + nature + "/" + entrees.length + ", prépublications " + prepubs + ", « non évaluée » " + nonEvaluee + ", « évidence pas découverte » " + evidence,
    "isomorphies : « l'isomorphie » " + isomorphie + "/" + entrees.length + " entrées, « l'invariant » " + invariant + ", « la même loi » " + memeLoi + ", règles 29x " + regles29 + ", passes/épisodes en chiffres " + passesChiffres,
    "« la trace à suivre » : " + traceASuivre + " dans la queue (" + (traceASuivre - 1) + " promesses closes gardées en trace, la " + ordinaux[traceASuivre - 1] + " la prise même)",
    "série : registre " + octets(reg.texte) + " octets / " + lignesReg.length + " lignes (" + nonVides + " non vides) ; avoué " + compte("avoué") + ", raté " + compte("raté") + ", garde " + compte("garde") + ", chasteté " + compte("chasteté") + ", commit " + compte("commit"),
    "charte " + octets(charte.texte) + " octets, garde " + octets(garde.texte) + " octets ; sessions " + sess.length + " (" + sess.filter((e) => e.type === "file").length + " fichiers, " + sess.filter((e) => e.type === "dir").length + " répertoires) ; racine " + racine.length + " entrées ; " + commits.length + " commits touchant le dossier",
  ];
  const sortie = lignes.join("\n");
  return { sortie, empreinte: fnv1a(sortie), octets: octets(sortie) };
}

main();
```

## La sortie canonique (identique dans les deux exécutions, au caractère près)

```text
compute de la vingt-et-unième passe — la veille à son propre retard (rejoué depuis les conventions déclarées)
queue fetchée : 36666 octets (blob 96c88bb1) ; item 06 : 13386 octets, 12 entrées
retards publication→passe, 9 entrées datées précises : LHCb 28 j, SpudCell 3 j, HKUST 3 j, Cell 8 j, Aarhus 3 j, arXiv 7 j, Miami-relais 9 j, Princeton 2 j, Zurich 5 j
3 entrées sans date précise avouées (neuvième, douzième, dix-huitième) — échantillon déclaré 9/12, jamais un inventaire
min 2 j, médiane 5 j, moyenne 7,56 j, max 28 j ; 6/9 dans la fenêtre hebdomadaire ≤ 7 j
lieux : Nature 6/12, prépublications 2, « non évaluée » 2, « évidence pas découverte » 1
isomorphies : « l'isomorphie » 12/12 entrées, « l'invariant » 14, « la même loi » 5, règles 29x 3, passes/épisodes en chiffres 4
« la trace à suivre » : 5 dans la queue (4 promesses closes gardées en trace, la cinquième la prise même)
série : registre 71570 octets / 51 lignes (25 non vides) ; avoué 41, raté 36, garde 31, chasteté 34, commit 102
charte 4970 octets, garde 2397 octets ; sessions 20 (16 fichiers, 4 répertoires) ; racine 340 entrées ; 74 commits touchant le dossier
```

Empreinte FNV-1a de la sortie canonique : **480e682e** (1 198 octets), identique dans les deux exécutions. Empreinte de la paire morte : fc49df82 (1 567 octets), demeurée en trace.

## La dokimasia de la veille (item 06, treizième entrée)

Peres, Sellers, Sutton et Bracken-Grissom, « Extinction risks in deep-sea populations revealed by genomic data and ecological niche modeling », Nature Communications 17, publié le 12 novembre 2026 (DOI 10.1038/s41467-026-79098-0), Florida International University et Nova Southeastern, relayée par ScienceDaily le 26 novembre 2026. La page primaire refusant le lecteur (défi JavaScript), les nombres tenus des relais publics vérifiés et concordants (ScienceDaily, RocketNews, NewsLantern, News Minimalist, archyde, newsy-today) : 486 spécimens, cinq espèces (trois poissons-lanternes, deux crevettes profondes), le golfe du Mexique à des centaines de mètres de profondeur, douze ans de données génétiques (2011-2023), chaque espèce examinée portant des signes génétiques de risque d'extinction, Diaphus dumerilii ayant perdu environ 8 % de sa diversité génétique en douze ans (des pertes qui égalent ou excèdent celles d'espèces menacées sur des durées bien plus longues), les tailles efficaces de population petites (peu d'individus transmettent, quand le comptage pourrait abonder), jusqu'à 70 % de perte d'habitat projetée pour quatre espèces sur cinq d'ici 2100, aucun lien causal direct avec Deepwater Horizon établi (l'aveu de l'équipe). L'isomorphie : le génome le déport de persistance (29o), la crise lue dans la mémoire avant la chute du corps ; la transmission le geste jamais la masse (29v) ; la mémoire suivant la profondeur (passe 7) ; le globe des non-observés ; la chasteté de l'équipe isomorphe à celle du programme : les données génétiques établissent la présence du risque, jamais l'absence de la crise ailleurs.
