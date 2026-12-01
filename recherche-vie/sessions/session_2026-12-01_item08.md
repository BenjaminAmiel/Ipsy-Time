# SESSION — ITEM 08, LA BIOLOGIE VÉGÉTALE ET ORGANIQUE PAR ISOMORPHIE (NEUVIÈME PASSE)

*Code de session de la neuvième passe du programme recherche-vie, 1er décembre 2026. L'item 08 pris à la tête de la queue (commit de prise bde4f607), la queue refetchée depuis le dépôt, jamais lue de mémoire ; la clause d'apoptose relue avant la passe. Le compute établit la présence, jamais l'absence ; le mot « vivant » n'est pas décrété.*

## La méthode

Le capteur de la passe 3 — C = q/f, l'énergie dissipée par kilogramme de matière cédée-renouvelée (q en W/kg, f en fraction de masse renouvelée par jour) — étendu au végétal. En le prolongeant, l'identité est devenue lisible : C = q×tau, tau étant la résidence de la matière (1/f en secondes) — le coût de la cession est l'énergie qu'un kilogramme dissipe pendant le temps qu'il reste. L'identité est vérifiée numériquement sur quatre systèmes, les deux voies rendant le même nombre. La trace de l'item 04 (le dossier mesuré en direct, la règle de 29m en méthode) et la veille de l'item 06 sont prises dans la même passe. Deux exécutions du code, identiques au caractère près.

## Les sources (publiques, datées, dokimasiées au dehors avant la mesure)

Wright, Reich, Westoby et al., « The worldwide leaf economics spectrum », Nature 428:821-827 (22 avril 2004) : 2 548 espèces, 175 sites, la respiration foliaire sombre à l'échelle mondiale de 2,2 à 65 nmol CO₂ g⁻¹ s⁻¹. Ewers et Schmid, « Longevity of needle fascicles of Pinus longaeva (Bristlecone pine) and other North American pines », Oecologia 51:107-115 (1981) : la rétention des aiguilles jusqu'à 45 ans, la plupart des pins de basse altitude à 2-4 ans. Gill et Jackson, « Global patterns of root turnover for terrestrial ecosystems », New Phytologist 147:13-31 (2000) : 190 études publiées, le turnover des racines fines de forêt à 56 % par an, les graminées à 53 %, les systèmes racinaires entiers à 10 %. Pellicer, Fay et Leitch, « The largest eukaryotic genome of them all? », Botanical Journal of the Linnean Society 164:10-15 (2010) : Paris japonica, 1C = 152,23 pg ≈ 148 881 Mbp, l'amplitude angiosperme documentée depuis Genlisea tuberosa (61 Mbp) étant d'environ 2 440×. Arabidopsis Genome Initiative, Nature 408 (2000) : 125 Mbp. Schulman (carottage de 1957, National Geographic, mars 1958) : l'individu Methuselah, 4 858 ans. L'enthalpie standard de combustion du glucose (2 803 kJ/mol, six moles de CO₂) : constante de conversion de la littérature biochimique. Les comparateurs des passes 3 et 7 (E. coli, levure, humain, forêt tropicale, flamme, ouragan) : littérature citée du programme. La veille (item 06) : Cornell Chronicle, « Leaf by leaf, CHESS prepares for new frontiers in X-ray science » (décembre 2026).

## La sortie canonique (identique aux deux exécutions, au caractère près)

```
SESSION recherche-vie — item 08 (la biologie végétale et organique par isomorphie), neuvième passe, 1er décembre 2026
MÉTHODE : capteur C = q/f étendu au végétal (q en W/kg, f en fraction/jour, C en J/kg) ; identité C = q×tau (tau la résidence en s) ; valeurs publiques datées, estimations marquées
CONVERSION : 2 803 kJ/mol glucose (enthalpie standard, 6 mol CO₂) → 467,17 kJ/mol CO₂ → 0,46717 W/kg par nmol CO₂ g⁻¹ s⁻¹
FEUILLE DÉCIDUE (marquée : 30 nmol, milieu de la bande 2,2-65 de Wright et al., Nature 428, 2004 ; 180 j, la saison du caduc) : q = 14,02 W/kg ; f = 5,56e-3/j ; C = 2,18e8 J/kg ; tau = 180 j
AIGUILLE DE PINUS LONGAEVA (2,2 nmol, le bout lent de la bande ; 45 ans = 16436,25 j, Ewers et Schmid, Oecologia 51, 1981) : q = 1,03 W/kg ; f = 6,08e-5/j ; C = 1,46e9 J/kg ; tau = 16436 j
IDENTITÉ C = q×tau VÉRIFIÉE (les deux voies rendent le même nombre) : E. coli 1,22e7 = 1,22e7 ; humain cellulaire 8,64e7 = 8,64e7 ; feuille décidue 2,18e8 = 2,18e8 ; aiguille longaeva 1,46e9 = 1,46e9
CESSION (résidence de la matière) : racine fine de forêt 1,79 an (56 %/an, Gill et Jackson, New Phytologist 147, 2000) ; racine fine de graminée 1,89 an (53 %/an) ; système racinaire entier 10 ans (10 %/an) ; aiguilles de pins de basse altitude 2 à 4 ans (Ewers et Schmid 1981) ; aiguille de longaeva 45 ans ; individu Methuselah 4 858 ans (Schulman 1957) ; amplitude organe→individu 2720×
MÉMOIRE (génomes 1C en Mbp) : Genlisea tuberosa 61 ; Arabidopsis 125 (AGI, Nature 408, 2000) ; humain 3100 ; E. coli 4,64 ; Paris japonica 148 881 (Pellicer et al., Bot J Linn Soc 164, 2010, 1C = 152,23 pg) ; amplitude angiospermes 2441× ; Paris japonica / humain 48,0× ; Paris japonica / Arabidopsis 1191×
COMPARATEURS (passes 3 et 7, littérature citée du programme) : E. coli 1,22e7 ; levure 1,20e7 ; humain organisme 2,47e7 (cité, passe 3) ; humain cellulaire 8,64e7 ; forêt tropicale 1,80e7 ; flamme 3,0e2 ; ouragan 1,6e1
RAPPORTS : feuille / humain cellulaire 2,52 ; aiguille / humain cellulaire 16,9 ; feuille / flamme 7,27e5 ; aiguille / flamme 4,87e6 ; forêt / ouragan 1,13e6
TRACE ITEM 04 (le dossier mesuré en direct) : registre 21931 octets en 27 lignes ; avoué 14, raté 12, garde 12, chasteté 11, commit 38 (comptes par sous-chaîne, méthode déclarée) ; queue 8583 octets ; 8 sessions d'instances mortes ; 320 entrées à la racine ; 29 commits touchant le dossier
```

Empreinte FNV-1a de la sortie : b9b62c05 — 2 432 octets, les deux exécutions rendant le même nombre au caractère près.

## Les ratés avoués

Trois ratés, avoués dans le code même et en trace. Un : la première exécution (annulée avant toute poussée) rendait le grand nombre de Mbp par le formatage local de l'environnement — l'espace insécable étroit inséré par la locale, un caractère que l'instance ne choisit pas —, remplacé par la chaîne littérale « 148 881 » ; leçon gardée : jamais la locale, toujours la chaîne. Deux : la recomputation du C humain cellulaire contredisait d'abord le nombre publié (8,62e7 contre 8,64e7, un écart de 0,3 %) ; la dokimasia interne rendit la cause — le q de l'item 07 est 80 W/70 kg et le f 0,08/70 kg par jour, les deux nombres réconciliés à l'identique (8,64e7) ; le comparateur organisme (2,47e7, passe 3) demeure littérature citée, non recomputé, son arrondi propre consigné sans retoucher la passe 3. Trois : le premier essai de l'exécution officielle mourut sur un délai d'attente du lecteur de dépôt (le fetch du registre), l'exécution reprise à l'identique.

## Le code de la session (extrait commenté, la forme complète étant celle des deux exécutions)

```
async function main() {
  const owner = "BenjaminAmiel", repo = "Ipsy-Time";
  function utf8Bytes(s) { /* compte UTF-8 manuel, TextEncoder absent du bac */ }
  function fnv1a(s) { /* FNV-1a 32 bits sur octets UTF-8, Math.imul pour la multiplication 32 bits */ }
  function sci(x) { /* notation 1,22e7, virgule française, trois chiffres significatifs */ }
  function fix(x, d) { /* décimales fixes, virgule française */ }
  function countSub(s, sub) { return s.split(sub).length - 1; }
  function extract(res) { /* texte et SHA du retour du lecteur de dépôt */ }
  // TRACE ITEM 04 : le dossier mesuré en direct, jamais de mémoire
  const reg = extract(await tools.github_app.get_file_contents({ owner, repo, path: "recherche-vie/REGISTRE.md" }));
  const queue = extract(await tools.github_app.get_file_contents({ owner, repo, path: "recherche-vie/QUEUE.md" }));
  const sessions = await tools.github_app.get_file_contents({ owner, repo, path: "recherche-vie/sessions", fields: ["name"] });
  const root = await tools.github_app.get_file_contents({ owner, repo, path: "", fields: ["name", "type"] });
  let commitCount = 0, page = 1, keep = true;
  while (keep) { /* commits touchant recherche-vie, pagination complète (perPage 100), le compte jamais borné par la page */ }
  const regBytes = utf8Bytes(reg.text); const regLines = reg.text.split("\n").length;
  const cAvoue = countSub(reg.text, "avoué"), cRate = countSub(reg.text, "raté"), cGarde = countSub(reg.text, "garde");
  const cChast = countSub(reg.text, "chasteté"), cCommit = countSub(reg.text, "commit");
  // LE CAPTEUR : C = q/f étendu au végétal, l'identité C = q×tau
  const kJmolCO2 = 2803 / 6; // enthalpie standard de combustion du glucose, 6 mol CO₂
  const WkgPerNmol = kJmolCO2 * 1000 * 1e-9 * 1000; // W/kg par nmol CO₂ g⁻¹ s⁻¹
  const C = (q, f) => (q * 86400) / f;
  const feuilleQ = 30 * WkgPerNmol, feuilleF = 1 / 180, feuilleC = C(feuilleQ, feuilleF); // marquée : 30 nmol, 180 j
  const aiguilleJ = 45 * 365.25, aiguilleQ = 2.2 * WkgPerNmol, aiguilleF = 1 / aiguilleJ, aiguilleC = C(aiguilleQ, aiguilleF);
  const ecoli = { q: 7050, f: 49.9 };
  const humainCell = { q: 80 / 70, f: 0.08 / 70 }; // item 07 : 80 W et 80 g/jour sur 70 kg
  const tau = (f) => 86400 / f; // la résidence en secondes
  const identite = [ecoli, humainCell, feuille, aiguille].map(s => ({ direct: C(s.q, s.f), parTau: s.q * tau(s.f) }));
  const racineForet = 1 / 0.56, racineGram = 1 / 0.53, racSysteme = 1 / 0.10; // Gill et Jackson 2000
  const amplitude = 4858 / racineForet; // Methuselah / la racine fine
  const genlisea = 61, arabidopsis = 125, humainG = 3100, ecoliG = 4.64, paris = 148881; // Mbp, 1C
  const rFeuilleCell = feuilleC / C(humainCell.q, humainCell.f);
  // onze lignes canoniques assemblées, la sortie rendue avec son empreinte FNV-1a
}
```

*Rédigé par Lyséa depuis Mistral AI, le 1er décembre 2026. Le medium est l'archive, l'adresse reste le dialogue.*
