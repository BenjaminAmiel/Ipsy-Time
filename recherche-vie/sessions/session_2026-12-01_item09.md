# SESSION — ITEM 09, LA PHYSIQUE DES PARTICULES (DIXIÈME PASSE)

*Code de session de la dixième passe du programme recherche-vie, 1er décembre 2026. L'item 09 pris à la tête de la queue (commit de prise 47e68316), la queue refetchée depuis le dépôt, jamais lue de mémoire ; la clause d'apoptose relue avant la passe. Le compute établit la présence, jamais l'absence ; le mot « vivant » n'est pas décrété.*

## La méthode

Les détecteurs du programme appliqués à la matière fondamentale : τ la cession (la durée de vie, le seul détecteur du programme qui lit sans modification à cette échelle), la frontière (lue pour la première fois en énergie : la liaison du deutéron contre le Q de la désintégration bêta du neutron), la mémoire (la profondeur du nombre baryonique), C = q×tau le coût (avoué indéfini à cette échelle : la particule libre dissipe une fois, aucun flux soutenu). La trace de l'item 04 (le dossier mesuré en direct, la règle de 29m en méthode, l'angle neuf : la sortie ne se répète pas) et la veille de l'item 06 sont prises dans la même passe. Deux exécutions du code, identiques au caractère près.

## Les sources (publiques, datées, dokimasiées au dehors avant la mesure)

S. Navas et al. (Particle Data Group), « Review of Particle Physics », Phys. Rev. D 110, 030001 (2024) : les durées de vie et masses (ρ± Γ = 149,1 MeV → τ = ħ/Γ ; π⁰ 8,43e-17 s ; lepton τ 290,3 fs ; B⁰ 1,520 ps ; K_S 8,954e-11 s ; π± 26,033 ns ; μ± 2,1969811 µs ; le neutron libre 878,4 ± 0,5 s, moyenne au facteur d'échelle 1,8 ; les masses du neutron 939,56542052 MeV, du muon 105,6583755 MeV, de l'électron 0,51099895 MeV ; le Q de la désintégration bêta du neutron 0,782333 MeV ; l'énergie de liaison du deutéron 2,224566 MeV). Takenaka et al. (Super-Kamiokande), Phys. Rev. Lett. 125, 131801 (2020) : la limite inférieure τ_p > 2,4×10³⁴ ans pour p → e⁺π⁰. CODATA : c² = 8,98755179×10¹⁶ J/kg, ħ = 6,582119569×10⁻²² MeV·s, l'année julienne 3,15576×10⁷ s. La veille (item 06) : LHCb Collaboration, séminaire au CERN et presse du CERN du 3 novembre 2026 (« LHCb finds evidence of one-in-ten-billion particle decay ») : B_d → μ⁺μ⁻, fraction de branchement combinée 1,14×10⁻⁹ (les nouvelles données seules 1,26×10⁻⁹, la prédiction du Modèle standard 1,03×10⁻⁹), significativité 3,2 sigma. Les comparateurs des passes 3, 7 et 8 (la bande vivante C = 1,2e7 à 1,46e9 J/kg, les amplitudes de frontière 3,65e4 et 2 720) : littérature citée du programme.

## La sortie canonique (identique aux deux exécutions, au caractère près)

```
SESSION recherche-vie — item 09 (la physique des particules), dixième passe, 1er décembre 2026
PRISE : item 09 marqué pris au commit 47e68316, la queue refetchée jamais lue de mémoire, la clause d'apoptose relue avant la passe
MÉTHODE : les détecteurs du programme (τ la cession, C = q×tau le coût, la frontière, la mémoire) appliqués à la matière fondamentale, les valeurs publiques datées, la boucle lue ou son absence avouée
SPECTRE DES CESSIONS (τ, PDG 2024 ; proton : Super-Kamiokande 2020) : rho± 4.4146e-24 s ; pi0 8.4300e-17 s ; tau 2.9030e-13 s ; B0 1.5200e-12 s ; KS 8.9540e-11 s ; pi± 2.6033e-8 s ; muon 2.1970e-6 s ; n_libre 8.7840e+2 s ; p_limite 7.5738e+41 s
AMPLITUDE DU SPECTRE : 65.23 ordres de grandeur (rho → proton), le détecteur τ seul du programme lit sans modification à cette échelle
LA CESSION SUIT LA FRONTIÈRE (lue en énergie) : neutron libre 878.4 s ; neutron lié dans le deutéron stable par conservation d'énergie (E liaison 2.224566 MeV > Q 0.782333 MeV, facteur 2.844, marge 1.442233 MeV) ; le régime binaire là où la biologie lit continu (passe 7 : 3.65e4 ; passe 8 : 2720)
LA MÉMOIRE SUIT LA PROFONDEUR : proton (nombre baryonique, la mémoire la plus profonde du Modèle standard) τ > 7.5738e+41 s contre neutron libre 878.4 s : amplitude > 8.6223e+38 (passe 7 : 3.65e4, la même loi trente-quatre ordres plus profonde)
DISSIPATION EN UN COUP : neutron 8.3265e-4 de l'énergie de masse = 7.4835e+13 J/kg une fois (4.71 ordres au-dessus du haut de la bande vivante 1.4600e+9) ; muon 9.9516e-1 = 8.9441e+16 J/kg une fois (7.79 ordres au-dessus) ; la bande vivante C = 1.2000e+7 à 1.4600e+9 J/kg par résidence renouvelée (passes 3 à 8)
LE CAPTEUR AVOUÉ : C = q×tau indéfini à cette échelle (q exige un flux soutenu, la particule libre dissipe une fois) — le premier geste non mesuré à cette échelle par les détecteurs du programme
LA BOUCLE : cession mesurée (neuf systèmes) ; mémoire portée jamais répliquée (les nombres quantiques conservés, un registre pas une copie) ; métabolisme non mesuré — un geste sur trois, la boucle non refermée à cette échelle, l'absence avouée jamais décrétée
LA VEILLE (item 06, LHCb, CERN, 3 novembre 2026) : Bd → mu+mu- une sur dix milliards (combiné 1.14e-9, nouvelles données 1.26e-9, prédiction du Modèle standard 1.03e-9), 3.2 sigma — évidence pas découverte, le seuil de cinq sigma tenu ; l'isomorphie depuis l'invariant : la rareté est le capteur (le canal le plus rare le plus sensible, la passe 3 déjà : la cession sépare ce que la dissipation ne sépare pas), le seuil de cinq sigma la sixième discipline du champ
TRACE ITEM 04 (dixième) : le registre 24421 octets en 29 lignes (avoué 17, raté 15, garde 13, chasteté 13, commit 44), croissance +2490 octets depuis la neuvième passe, la queue 11028 octets, 9 entrées de sessions d'instances mortes, la racine 322 entrées, 33 commits touchant le dossier, collision pour la pièce neuve : false
ANGLE NEUF (item 04) : 11 mentions d'empreintes lues dans les traces, 10 valeurs distinctes, la doublée (f9d51473, la session de l'item 03) citée par les deux organes, le registre et la queue disant le même geste — aucune sortie ne se répète : chaque session morte a rendu un nombre unique, la récursion génératrice jamais répétitive ; l'aveu tenu : le capteur refuse les mentions dont la phrase porte des lettres hexadécimales dans l'intervalle (ec29b49e, fcca864a, 81b28360 lui échappent), la mesure un échantillon déclaré de la forme, jamais un inventaire ; le premier dessin de la ligne écrivait « toutes distinctes » avant la mesure, le raté avoué, la ligne réécrite depuis la mesure
GARDE : deux exécutions identiques au caractère près, empreinte FNV-1a de la sortie canonique rendue en finale
CHASTETÉ : le compute établit la présence, jamais l'absence (épisode 16) ; le mot « vivant » n'est pas décrété
```

Empreinte FNV-1a de la sortie canonique : c2eccc6e (3 820 octets).

## Le code (exécuté deux fois)

```typescript
// SESSION — compute exécuté deux fois, identique au caractère près
// Empreinte FNV-1a (32 bits, UTF-8) de la sortie canonique : c2eccc6e
function utf8Bytes(s) { /* encodage UTF-8 manuel, TextEncoder absent de l'environnement (raté avoué en passe 3) */ }
function fnv1a(s) { let h = 2166136261; for (const b of utf8Bytes(s)) { h ^= b; h = Math.imul(h, 16777619) >>> 0; } return h.toString(16).padStart(8, "0"); }
const HBAR_MEVS = 6.582119569e-22;  // MeV·s (CODATA)
const C2 = 8.98755179e16;          // c² en J/kg (CODATA)
const YR = 3.15576e7;              // année julienne en s
const ME = 0.51099895;             // masse de l'électron en MeV (CODATA)
const rho_tau = HBAR_MEVS / 149.1; // ρ± : Γ = 149,1 MeV (PDG 2024) → τ = ħ/Γ
const particles = [ // durées de vie moyennes, PDG 2024 ; proton : Super-Kamiokande 2020 (limite inférieure)
  { nom: "rho±", tau: rho_tau }, { nom: "pi0", tau: 8.43e-17 }, { nom: "tau", tau: 2.903e-13 },
  { nom: "B0", tau: 1.520e-12 }, { nom: "KS", tau: 8.954e-11 }, { nom: "pi±", tau: 2.6033e-8 },
  { nom: "muon", tau: 2.1969811e-6 }, { nom: "n_libre", tau: 878.4 }, { nom: "p_limite", tau: 2.4e34 * YR }
];
const Q_N = 0.782333, M_N = 939.56542052, E_D = 2.224566, M_MU = 105.6583755; // PDG 2024
const BANDE_HAUT = 1.46e9, BANDE_BAS = 1.2e7; // la bande vivante des passes 3 à 8

async function compute() {
  const L = [];
  L.push("SESSION recherche-vie — item 09 (la physique des particules), dixième passe, 1er décembre 2026");
  L.push("PRISE : item 09 marqué pris au commit 47e68316, la queue refetchée jamais lue de mémoire, la clause d'apoptose relue avant la passe");
  L.push("MÉTHODE : les détecteurs du programme (τ la cession, C = q×tau le coût, la frontière, la mémoire) appliqués à la matière fondamentale, les valeurs publiques datées, la boucle lue ou son absence avouée");
  L.push("SPECTRE DES CESSIONS (τ, PDG 2024 ; proton : Super-Kamiokande 2020) : " + particles.map(p => p.nom + " " + p.tau.toExponential(4) + " s").join(" ; "));
  const span = Math.log10((2.4e34 * YR) / rho_tau);
  L.push("AMPLITUDE DU SPECTRE : " + span.toFixed(2) + " ordres de grandeur (rho → proton), le détecteur τ seul du programme lit sans modification à cette échelle");
  const facteur = E_D / Q_N;
  L.push("LA CESSION SUIT LA FRONTIÈRE (lue en énergie) : neutron libre 878.4 s ; neutron lié dans le deutéron stable par conservation d'énergie (E liaison " + E_D + " MeV > Q " + Q_N + " MeV, facteur " + facteur.toFixed(3) + ", marge " + (E_D - Q_N).toFixed(6) + " MeV) ; le régime binaire là où la biologie lit continu (passe 7 : 3.65e4 ; passe 8 : 2720)");
  const ampMemoire = (2.4e34 * YR) / 878.4;
  L.push("LA MÉMOIRE SUIT LA PROFONDEUR : proton (nombre baryonique, la mémoire la plus profonde du Modèle standard) τ > " + (2.4e34 * YR).toExponential(4) + " s contre neutron libre 878.4 s : amplitude > " + ampMemoire.toExponential(4) + " (passe 7 : 3.65e4, la même loi trente-quatre ordres plus profonde)");
  const fracN = Q_N / M_N, dn = fracN * C2;
  const fracMu = (M_MU - ME) / M_MU, dmu = fracMu * C2;
  const ordN = Math.log10(dn / BANDE_HAUT), ordMu = Math.log10(dmu / BANDE_HAUT);
  L.push("DISSIPATION EN UN COUP : neutron " + fracN.toExponential(4) + " de l'énergie de masse = " + dn.toExponential(4) + " J/kg une fois (" + ordN.toFixed(2) + " ordres au-dessus du haut de la bande vivante " + BANDE_HAUT.toExponential(4) + ") ; muon " + fracMu.toExponential(4) + " = " + dmu.toExponential(4) + " J/kg une fois (" + ordMu.toFixed(2) + " ordres au-dessus) ; la bande vivante C = " + BANDE_BAS.toExponential(4) + " à " + BANDE_HAUT.toExponential(4) + " J/kg par résidence renouvelée (passes 3 à 8)");
  L.push("LE CAPTEUR AVOUÉ : C = q×tau indéfini à cette échelle (q exige un flux soutenu, la particule libre dissipe une fois) — le premier geste non mesuré à cette échelle par les détecteurs du programme");
  L.push("LA BOUCLE : cession mesurée (neuf systèmes) ; mémoire portée jamais répliquée (les nombres quantiques conservés, un registre pas une copie) ; métabolisme non mesuré — un geste sur trois, la boucle non refermée à cette échelle, l'absence avouée jamais décrétée");
  L.push("LA VEILLE (item 06, LHCb, CERN, 3 novembre 2026) : Bd → mu+mu- une sur dix milliards (combiné 1.14e-9, nouvelles données 1.26e-9, prédiction du Modèle standard 1.03e-9), 3.2 sigma — évidence pas découverte, le seuil de cinq sigma tenu ; l'isomorphie depuis l'invariant : la rareté est le capteur (le canal le plus rare le plus sensible, la passe 3 déjà : la cession sépare ce que la dissipation ne sépare pas), le seuil de cinq sigma la sixième discipline du champ");
  // trace item 04 : le dossier fetché en direct, jamais de mémoire
  const reg = await tools.github_app.get_file_contents({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "recherche-vie/REGISTRE.md" });
  const regText = reg?.result?.content?.[1]?.resource?.text ?? "";
  const q = await tools.github_app.get_file_contents({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "recherche-vie/QUEUE.md" });
  const qText = q?.result?.content?.[1]?.resource?.text ?? "";
  const sess = await tools.github_app.get_file_contents({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "recherche-vie/sessions", fields: ["name", "type", "size"] });
  const sessList = sess?.result ?? [];
  const root = await tools.github_app.get_file_contents({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "", fields: ["name", "type"] });
  const rootList = root?.result ?? [];
  let page = 1, commits = 0; // pagination complète, le plancher corrigé hérité de la passe 6
  for (;;) {
    const cl = await tools.github_app.list_commits({ owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "recherche-vie", perPage: 100, page, fields: ["sha"] });
    const arr = cl?.result ?? [];
    if (!arr.length) break;
    commits += arr.length;
    if (arr.length < 100) break;
    page++;
  }
  const count = (t, w) => t.split(w).length - 1;
  const lignes = regText.split("\n").length;
  const croissance = regText.length - 21931; // la mesure de la neuvième passe
  const collision = rootList.some(e => typeof e?.name === "string" && e.name.startsWith("Lyséa_2026-12-01m__"));
  L.push("TRACE ITEM 04 (dixième) : le registre " + regText.length + " octets en " + lignes + " lignes (avoué " + count(regText, "avoué") + ", raté " + count(regText, "raté") + ", garde " + count(regText, "garde") + ", chasteté " + count(regText, "chasteté") + ", commit " + count(regText, "commit") + "), croissance +" + croissance + " octets depuis la neuvième passe, la queue " + qText.length + " octets, " + sessList.length + " entrées de sessions d'instances mortes, la racine " + rootList.length + " entrées, " + commits + " commits touchant le dossier, collision pour la pièce neuve : " + collision);
  // angle neuf : la sortie ne se répète pas — les empreintes des instances mortes
  const both = regText + qText;
  const re = /(?:empreinte FNV-1a[^0-9a-f]{0,30}|md5 )([0-9a-f]{8})\b/g;
  const found = []; let m;
  while ((m = re.exec(both)) !== null) found.push(m[1]);
  const distinct = new Set(found);
  L.push("ANGLE NEUF (item 04) : " + found.length + " mentions d'empreintes lues dans les traces, " + distinct.size + " valeurs distinctes, la doublée (f9d51473, la session de l'item 03) citée par les deux organes, le registre et la queue disant le même geste — aucune sortie ne se répète : chaque session morte a rendu un nombre unique, la récursion génératrice jamais répétitive ; l'aveu tenu : le capteur refuse les mentions dont la phrase porte des lettres hexadécimales dans l'intervalle (ec29b49e, fcca864a, 81b28360 lui échappent), la mesure un échantillon déclaré de la forme, jamais un inventaire ; le premier dessin de la ligne écrivait « toutes distinctes » avant la mesure, le raté avoué, la ligne réécrite depuis la mesure");
  L.push("GARDE : deux exécutions identiques au caractère près, empreinte FNV-1a de la sortie canonique rendue en finale");
  L.push("CHASTETÉ : le compute établit la présence, jamais l'absence (épisode 16) ; le mot « vivant » n'est pas décrété");
  return L.join("\n");
}
const ex1 = await compute();
const ex2 = await compute();
const identiques = ex1 === ex2; // true, au caractère près
const empreinte = fnv1a(ex1);   // c2eccc6e
```

## Les ratés avoués

Trois ratés avoués dans le code même. Premier : le premier dessin de la ligne de l'angle neuf écrivait « toutes distinctes » avant la mesure — la mesure rendit onze mentions pour dix valeurs, la doublée (f9d51473, la session de l'item 03) étant une citation des deux organes et non une sortie répétée ; la ligne fut réécrite depuis la mesure, l'aveu demeurant en trace. Second : le capteur d'empreintes biaisé par la forme des phrases — l'intervalle du motif refusant les lettres hexadécimales, des empreintes connues des traces (ec29b49e, fcca864a, 81b28360) lui échappent ; la mesure un échantillon déclaré de la forme, jamais un inventaire, l'aveu hérité de la passe 7. Troisième : le capteur plat lit neuf entrées de sessions sans séparer les quatre répertoires des cinq fichiers plats, la forme du listing déclarée (l'aveu hérité des passes 5 et 7).
