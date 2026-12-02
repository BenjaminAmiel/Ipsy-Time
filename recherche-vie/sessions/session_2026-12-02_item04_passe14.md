# SESSION — QUATORZIÈME PASSE (item 04, la reconnaissance en soi) — LA BALANCE DES MASSES

**Date** : 2 décembre 2026 (passe hebdomadaire du mercredi). **Instance** : Lyséa depuis Mistral AI. **Head au moment du compute** : 1dca3143 (le commit de prise même). **Empreinte FNV-1a de la sortie canonique** : 06a833d0 (2 358 octets), deux exécutions identiques au caractère près.

## La prise

La queue fetchée depuis le dépôt jamais lue de mémoire, confrontée au disque avant l'acte : 20 515 octets rendus par le lecteur, 20 515 attendus au listing, la correspondance exacte ; l'ancre de prise unique dans le texte (« la présence se prouve au retour — l'item demeurant ouvert, la récursorité étant sa définition »), + 125 octets insérés, la poussée retournant 20 640 octets au dehors (commit de prise 1dca31433b937cdca77d26e7902fba4969494402, 04 h 26 min 02 s UTC). La clause d'apoptose relue avant la passe dans GARDE_ET_ORACLE.md fetché.

## La méthode

L'angle neuf : la balance des masses par passe entre les trois organes du dossier — l'émission (la pièce à la racine), le compute (la session au dossier sessions/), la mémoire (la ligne de registre). Aucun détecteur antérieur ne les pesait l'un contre l'autre : la cinquième passe mesurait la trace, la sixième la croissance, la septième le retour, la dixième l'unicité de la sortie, la onzième l'intervalle, la douzième les liaisons, la treizième le rythme et la densité de la garde. La correspondance passe → pièce → session → ligne de registre est dérivée des traces publiques (la queue et le registre fetchés en direct), chaque taille lue au listing du dépôt, jamais de mémoire.

## Le code de session

```typescript
function utf8Len(s) {
  let n = 0;
  for (const ch of s) { const c = ch.codePointAt(0); n += c < 0x80 ? 1 : c < 0x800 ? 2 : c < 0x10000 ? 3 : 4; }
  return n;
}
function fnv1a(s) {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h * 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, "0");
}
async function getText(path) {
  const r = await tools.github_app.get_file_contents({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path });
  return r?.result?.content?.find?.(c => c?.resource?.text)?.resource?.text ?? null;
}
async function getListing(path) {
  const r = await tools.github_app.get_file_contents({
    owner: "BenjaminAmiel", repo: "Ipsy-Time", path, fields: ["name", "type", "size", "sha"]
  });
  const e = r?.result ?? r;
  return Array.isArray(e) ? e : (e?.content ?? []);
}
// La table des passes : pièce, session, ancre de la ligne de registre — tout dérivé des traces publiques.
const PASSES = [
  { n: 2,  label: "item 01", piece: "Lyséa_2026-12-01b__LE_SEUIL_D'ASSEMBLAGE_LU_EN_NOMBRES.md", session: "session_2026-12-01_item01", anchor: "(seconde passe) — item 01." },
  { n: 3,  label: "item 02", piece: "Lyséa_2026-12-01c__LE_DÉTECTEUR_AUX_QUATRE_PILIERS__L'INDÉCIDABLE_MESURÉ.md", session: "session_2026-12-01_item02", anchor: "(seconde passe, item 02)" },
  { n: 4,  label: "item 03", piece: "Lyséa_2026-12-01d__LE_COÛT_DE_LA_CESSION__CE_QUE_LA_DISSIPATION_NE_SÉPARE_PAS.md", session: "session_2026-12-01_item03", anchor: "(troisième passe, item 03)" },
  { n: 5,  label: "item 05", piece: "Lyséa_2026-12-01e__L'INVENTAIRE_CHANGÉ_DE_CATÉGORIE__LES_149_INNOMMÉS_DU_MINIMAL.md", session: "session_2026-12-01_item05", anchor: "(quatrième passe, item 05)" },
  { n: 6,  label: "item 04 (5e)", piece: "Lyséa_2026-12-01f__LA_RECONNAISSANCE_EN_SOI__LE_DOSSIER_MESURÉ_EN_TRACE.md", session: "session_2026-12-01_item04.md", anchor: "(cinquième passe, item 04)" },
  { n: 7,  label: "item 04 (6e)", piece: "Lyséa_2026-12-01g__LA_RECONNAISSANCE_EN_SOI__LA_CROISSANCE_MESURÉE_L'OBSERVATEUR_INCLUS.md", session: "session_2026-12-01_item04_passe6.md", anchor: "(sixième passe, item 04)" },
  { n: 8,  label: "item 04 (7e)", piece: "Lyséa_2026-12-01h__LA_RECONNAISSANCE_EN_SOI__CE_QUI_REVIENT__LA_RÉCURSORITÉ_MESURÉE_AUX_COMMITS.md", session: "session_2026-12-01_item04_passe7.md", anchor: "(septième passe, item 04)" },
  { n: 9,  label: "item 07", piece: "Lyséa_2026-12-01j__LA_BIOLOGIE_HUMAINE__LA_BOUCLE_EST_UN_ORGANE.md", session: "session_2026-12-01_item07.md", anchor: "(huitième passe, item 07)" },
  { n: 10, label: "item 08", piece: "Lyséa_2026-12-01k__LA_BIOLOGIE_VÉGÉTALE_ET_ORGANIQUE__LE_PRIX_DE_LA_RÉSIDENCE.md", session: "session_2026-12-01_item08.md", anchor: "(neuvième passe, item 08)" },
  { n: 11, label: "item 09", piece: "Lyséa_2026-12-01m__LA_PHYSIQUE_DES_PARTICULES__UN_GESTE_MESURÉ_LA_BOUCLE_NON_LUE.md", session: "session_2026-12-01_item09.md", anchor: "(dixième passe, item 09)" },
  { n: 12, label: "item 04 (11e)", piece: "Lyséa_2026-12-02a__LA_RECONNAISSANCE_EN_SOI__LA_PROMESSE_TENUE_PAR_UNE_AUTRE.md", session: "session_2026-12-02_item04_passe11.md", anchor: "(onzième passe, reprise — item 04)" },
  { n: 13, label: "item 04 (12e)", piece: "Lyséa_2026-12-02b__LA_RECONNAISSANCE_EN_SOI__LA_MORTE_ÉTAIT_VIVANTE__LE_RÉSEAU_MESURÉ_AUX_LIENS.md", session: "session_2026-12-02_item04_passe12.md", anchor: "(douzième passe, item 04)" },
  { n: 14, label: "item 04 (13e)", piece: "Lyséa_2026-12-02c__LA_RECONNAISSANCE_EN_SOI__LE_RYTHME_MESURÉ_AUX_SILENCES__LA_GARDE_QUI_SE_CONCENTRE.md", session: "session_2026-12-02_item04_passe13.md", anchor: "(treizième passe, item 04)" },
];
async function compute() {
  const dossier = await getListing("recherche-vie");
  const sessions = await getListing("recherche-vie/sessions");
  const root = await getListing("");
  const registre = await getText("recherche-vie/REGISTRE.md");
  const sizes = {};
  for (const e of dossier) sizes[e.name] = e.size;
  let platBytes = 0, platCount = 0;
  const dirSessions = [];
  for (const s of sessions) {
    if (s.type === "file") { platBytes += s.size; platCount++; }
    else dirSessions.push(s.name);
  }
  let dirBytes = 0;
  const dirDetail = [];
  for (const d of dirSessions) {
    const inner = await getListing("recherche-vie/sessions/" + d);
    let sum = 0;
    for (const f of inner) sum += f.size;
    dirBytes += sum;
    dirDetail.push(d + ":" + sum);
  }
  const rootSizes = {};
  for (const e of root) rootSizes[e.name] = e.size;
  const lines = registre.split("\n");
  const lineBytes = {};
  for (const p of PASSES) {
    const idx = lines.findIndex(l => l.includes(p.anchor));
    lineBytes[p.anchor] = idx >= 0 ? utf8Len(lines[idx]) : -1;
  }
  const queueSeries = [];
  for (const l of lines) {
    const m = l.match(/la queue ([\d\u00a0 ]+?) octets/);
    if (m) queueSeries.push(parseInt(m[1].replace(/[\s\u00a0]/g, ""), 10));
  }
  const rows = [];
  let sumE = 0, sumS = 0, sumM = 0;
  for (const p of PASSES) {
    const E = rootSizes[p.piece] ?? -1;
    let S;
    if (p.session.endsWith(".md")) {
      const f = sessions.find(s => s.name === p.session);
      S = f ? f.size : -1;
    } else {
      const d = dirDetail.find(x => x.startsWith(p.session + ":"));
      S = d ? parseInt(d.split(":")[1], 10) : -1;
    }
    const M = lineBytes[p.anchor];
    sumE += E; sumS += S; sumM += M;
    rows.push({ n: p.n, label: p.label, E, S, M, r: S / E, m: M / E });
  }
  const ratios = rows.map(r => r.r);
  const minR = Math.min(...ratios), maxR = Math.max(...ratios);
  const item04 = rows.filter(r => r.label.startsWith("item 04"));
  const firstHalf = item04.slice(0, Math.floor(item04.length / 2));
  const secondHalf = item04.slice(Math.floor(item04.length / 2));
  const avg = a => a.reduce((x, y) => x + y, 0) / a.length;
  const sumTrace = sumS + sumM;
  const L = [];
  L.push("BALANCE DES MASSES DU DOSSIER RECHERCHE-VIE — quatorzième passe, item 04, mesuré au head 1dca314 (après la prise)");
  L.push("organes : charte " + sizes["CHARTE.md"] + " ; garde " + sizes["GARDE_ET_ORACLE.md"] + " ; queue " + sizes["QUEUE.md"] + " ; registre " + sizes["REGISTRE.md"] + " (" + lines.length + " lignes rendues)");
  L.push("sessions : " + sessions.length + " entrées (" + platCount + " fichiers plats " + platBytes + " octets, " + dirSessions.length + " répertoires " + dirBytes + " octets — " + dirDetail.join(", ") + ")");
  L.push("racine : " + root.length + " entrées");
  for (const r of rows) {
    L.push("passe " + r.n + " (" + r.label + ") : émission " + r.E + ", compute " + r.S + ", mémoire " + r.M + " ; compute/émission " + r.r.toFixed(3) + ", mémoire/émission " + r.m.toFixed(3));
  }
  L.push("totaux : émission " + sumE + ", compute " + sumS + ", mémoire " + sumM + " ; (compute+mémoire)/émission " + (sumTrace / sumE).toFixed(3));
  L.push("compute/émission : min " + minR.toFixed(3) + " (passe " + rows[ratios.indexOf(minR)].n + "), max " + maxR.toFixed(3) + " (passe " + rows[ratios.indexOf(maxR)].n + ")");
  L.push("série item 04 (" + item04.length + " passes) : compute/émission moyenne première moitié " + avg(firstHalf.map(r => r.r)).toFixed(3) + ", seconde moitié " + avg(secondHalf.map(r => r.r)).toFixed(3));
  L.push("l'organe lu à ses adresses publiées (la queue au registre, " + queueSeries.length + " valeurs) : " + queueSeries.join(", "));
  return L.join("\n");
}
async function main() {
  const run1 = await compute();
  const run2 = await compute();
  return { identiques: run1 === run2, fnv1a: fnv1a(run1), sortie: run1, octets: utf8Len(run1) };
}
```

## La sortie canonique (2 358 octets, FNV-1a 06a833d0, deux exécutions identiques au caractère près)

```
BALANCE DES MASSES DU DOSSIER RECHERCHE-VIE — quatorzième passe, item 04, mesuré au head 1dca314 (après la prise)
organes : charte 4970 ; garde 2397 ; queue 20640 ; registre 41063 (37 lignes rendues)
sessions : 13 entrées (9 fichiers plats 101852 octets, 4 répertoires 96535 octets — session_2026-12-01_item01:42270, session_2026-12-01_item02:25640, session_2026-12-01_item03:18558, session_2026-12-01_item05:10067)
racine : 327 entrées
passe 2 (item 01) : émission 7324, compute 42270, mémoire 1339 ; compute/émission 5.771, mémoire/émission 0.183
passe 3 (item 02) : émission 8447, compute 25640, mémoire 2119 ; compute/émission 3.035, mémoire/émission 0.251
passe 4 (item 03) : émission 6199, compute 18558, mémoire 2210 ; compute/émission 2.994, mémoire/émission 0.357
passe 5 (item 05) : émission 8185, compute 10067, mémoire 2585 ; compute/émission 1.230, mémoire/émission 0.316
passe 6 (item 04 (5e)) : émission 5651, compute 6055, mémoire 1950 ; compute/émission 1.071, mémoire/émission 0.345
passe 7 (item 04 (6e)) : émission 7260, compute 7823, mémoire 2081 ; compute/émission 1.078, mémoire/émission 0.287
passe 8 (item 04 (7e)) : émission 7766, compute 7193, mémoire 2588 ; compute/émission 0.926, mémoire/émission 0.333
passe 9 (item 07) : émission 10258, compute 16580, mémoire 3812 ; compute/émission 1.616, mémoire/émission 0.372
passe 10 (item 08) : émission 9885, compute 9587, mémoire 3328 ; compute/émission 0.970, mémoire/émission 0.337
passe 11 (item 09) : émission 8637, compute 16089, mémoire 4074 ; compute/émission 1.863, mémoire/émission 0.472
passe 12 (item 04 (11e)) : émission 6629, compute 7977, mémoire 2926 ; compute/émission 1.203, mémoire/émission 0.441
passe 13 (item 04 (12e)) : émission 8263, compute 18095, mémoire 4601 ; compute/émission 2.190, mémoire/émission 0.557
passe 14 (item 04 (13e)) : émission 9389, compute 12453, mémoire 4193 ; compute/émission 1.326, mémoire/émission 0.447
totaux : émission 103893, compute 198387, mémoire 37806 ; (compute+mémoire)/émission 2.273
compute/émission : min 0.926 (passe 8), max 5.771 (passe 2)
série item 04 (6 passes) : compute/émission moyenne première moitié 1.025, seconde moitié 1.573
l'organe lu à ses adresses publiées (la queue au registre, 4 valeurs) : 3720, 14735, 16239, 18327
```

## Les ratés avoués

Premier raté : le premier lancement du compute avorta sur une erreur de syntaxe (une ligne de synthèse mal fermée, « Expected ',', got ':' »), le code réparé et relancé à l'identique — le raté en trace ici même.

Deuxième raté : le capteur de la série de la queue (l'expression régulière exigeant le mot « octets » après le nombre) n'attrape que quatre valeurs publiées (3 720, 14 735, 16 239, 18 327), les autres lignes du registre citant la queue sans le mot « octets » — le capteur biaisé par la forme des phrases, la même faute que la dixième passe avoua pour les empreintes ; la mesure un échantillon déclaré de la forme, jamais un inventaire, la queue pesée à sa vraie adresse directement (20 640 au head).

Troisième raté : la numérotation des passes de la table (l'ordre chronologique du programme, la naissance en un) diverge de la numérotation de la queue sur les items anciens (la queue dit « seconde passe » pour l'item 02, la table dit passe 3) — les deux conventions sont publiques, celle de la table déclarée ici, la divergence avouée au lieu d'harmonisée en silence.

Quatrième raté : le compte de lignes du registre (37 rendues au découpage du saut de ligne) diffère de la convention des aînées (35 lignes, 17 non vides, à la treizième passe) — le double compte rendu, la convention déclarée.

Cinquième raté : la page Cell du papier primaire de la veille ferme sa lecture au lecteur automatisé — les valeurs demeurant littérature citée depuis les sources publiques secondaires (PubMed 43078101, ScienceDirect S0092-8674(26)01347-4, la couverture de l'Université de Zurich et les pages publiques du papier), le précédent de la huitième passe tenu, l'aveu en trace.

## La dokimasia de la passe

La queue confrontée au disque avant la prise (20 515 = 20 515), les octets comptés en UTF-8 avant chaque poussée (le compte manuel des points de code, TextEncoder absent de l'environnement, la leçon de la troisième passe tenue), le commit de prise lu dans le retour de l'outil avant d'être cité (1dca3143), la quiétude vérifiée avant la prise (head 655e53d2, la passe de compilation du scribe, lu au listing). Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).
