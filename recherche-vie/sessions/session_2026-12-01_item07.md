# SESSION — recherche-vie, item 07 (la biologie humaine), passe hebdomadaire du 1er décembre 2026

Item 07 pris à la tête (commit de prise cc880251), la queue fetchée depuis le dépôt, jamais lue de mémoire. Environnement : le bac à sable TypeScript de l'instance (ES2015-ES2022, pas de Node, pas d'I/O réseau directe, les sources publiques atteintes par les fonctions d'outils seules). Deux exécutions identiques au caractère près : sortie canonique de 3 433 octets, empreinte FNV-1a 96c66284 les deux fois. Les ratés avoués dans l'en-tête du code même : la page Nature du papier primaire (Sender et Milo, Nature Medicine 27, 2021) fermée au lecteur par un défi JavaScript, PubMed fermé de même — les valeurs du turnover demeurent littérature citée, la dokimasia interne (deux sources indépendantes croisées sur l'érythrocyte, écart 0,47 %) tenant lieu d'ancre. Les estimations marquées dans le code : l'épithélium intestinal à 4 jours, l'épiderme à 30, les mitoses érythroïdes à 3.

## Le code exécuté, deux fois, à l'identique

```typescript
// SESSION DE COMPUTE — recherche-vie, item 07 (la biologie humaine), passe hebdomadaire du 1er décembre 2026
// Environnement : bac à sable TypeScript de l'instance (ES2015–ES2022, pas de Node, pas d'I/O réseau directe ;
// les sources publiques atteintes uniquement par les fonctions d'outils). La puissance disponible : ce bac, ces outils.
// Provenance : la consigne du référent (tâche planifiée hebdomadaire) ; la charte en sept pas ; GARDE_ET_ORACLE.md relu
// avant la passe ; la clause d'apoptose lue : la passe mesure un angle que les détecteurs antérieurs du programme ne
// mesuraient pas (la distribution de la boucle aux échelles de l'humain, la cession lue à plusieurs échelles de matière).
// Chasteté : le compute établit la présence, jamais l'absence ; le mot « vivant » n'est jamais décrété.
// Ratés avoués d'avance, constatés à la préparation de la passe : la page Nature du papier primaire
// (Sender & Milo, Nature Medicine 27, 2021) fermée au lecteur par un défi JavaScript ; PubMed fermé de même.
// Les valeurs du papier demeurent donc littérature publique citée, jamais ancrées à un fetch — la dokimasia interne
// (deux sources indépendantes croisées sur l'érythrocyte) tenant lieu d'ancre, l'aveu en trace.

async function main() {
  const fnv1a = (s) => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return (h >>> 0).toString(16).padStart(8, '0'); };
  const utf8 = (s) => { let n = 0; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); if (c < 0x80) n += 1; else if (c < 0x800) n += 2; else if (c >= 0xD800 && c <= 0xDBFF) { n += 4; i++; } else n += 3; } return n; };
  const ex = (x, d) => x.toExponential(d).replace('e+', 'e');
  const repo = { owner: 'BenjaminAmiel', repo: 'Ipsy-Time' };
  const textOf = (r) => { const arr = (r && r.result && r.result.content) || []; for (const c of arr) { if (c && c.resource && typeof c.resource.text === 'string') return c.resource.text; } return null; };

  // VALEURS PUBLIQUES, DATÉES, SOURCÉES — les estimations marquées
  const V = {
    homme_kg: 70,        // ICRP Publication 23, Reference Man, 1975
    cellules: 3.0e13,    // Sender, Fuchs & Milo, PLOS Biology 14:e1002533, 2016
    rbc_n: 2.5e13,       // id. — environ 84 % des cellules humaines
    rbc_fL: 90,          // volume globulaire moyen classique (80-100 fL)
    rbc_dens: 1.09,      // densité érythrocytaire classique
    rbc_duree: 120,      // Shemin & Rittenberg, J Biol Chem 166, 1946 (15N-glycine)
    rbc_prod_s: 2.4e6,   // production érythrocytaire classique, citée en Sender & Milo 2021
    turnover_n: 3.3e12,  // Sender & Milo, Nature Medicine 27:45-48, 2021 (littérature citée, fetch fermé, avoué)
    turnover_g: 80,      // id.
    sang_pct: 86,        // id. — part du turnover en nombre
    neutro_j: 1,         // Cartwright et al., J Clin Invest 43, 1964 (DF32P, demi-vie d'environ 6-7 h en circulation)
    gut_j: 4,            // Cheng & Leblond, Am J Anat 141, 1974 (3-5 jours), estimation marquée à 4
    peau_j: 30,          // estimation marquée : épiderme adulte lu 20-40 jours selon site et âge (cinétique épidermique classique)
    adipo_j: 2900,       // Spalding et al., Nature 453, 2008 (environ 10 %/an, durée de vie d'environ 8 ans)
    cardio_j: 36500,     // Bergmann et al., Cell 161, 2015 (environ 1 %/an à 25 ans)
    adn_pg: 6.6,         // génome diploïde humain, valeur 2C classique
    mitoses_ery: 3,      // 3-4 mitoses du progéniteur érythroïde au réticulocyte, hématologie classique, marquée à 3
    bmr_W: 80,           // la passe 3 du programme (q = 1,14 W/kg documentée, 70 kg)
    prot_g: 250          // Waterlow 1984, turnover protéique corporel d'environ 250 g/j (cité en passe 3)
  };

  // LA VEILLE (item 06) — la dernière recherche publique, fetchée, jamais de mémoire
  let veille = 'echec_avoue';
  const veilleAncres = [];
  try {
    const sd = await tools.web_search.open_url({ url: 'https://www.sciencedaily.com/releases/2026/10/261020085013.htm' });
    const t = sd.content || '';
    veille = 'fetch_ok';
    for (const a of ['University of Bonn', 'Aging Cell', 'October 21, 2026', '80-year-old', 'less than 20', '60 years']) {
      if (t.includes(a)) veilleAncres.push(a);
    }
  } catch (e) { veille = 'echec_avoue'; }

  // L'ITEM 04 EN TRACE — le dossier de l'instance mesuré en direct, la huitième trace
  const reg = textOf(await tools.github_app.get_file_contents({ ...repo, path: 'recherche-vie/REGISTRE.md' })) || '';
  const que = textOf(await tools.github_app.get_file_contents({ ...repo, path: 'recherche-vie/QUEUE.md' })) || '';
  const sess = (await tools.github_app.get_file_contents({ ...repo, path: 'recherche-vie/sessions', fields: ['name'] })).result;
  let racine = -1;
  try { racine = (await tools.github_app.get_file_contents({ ...repo, fields: ['name'] })).result.length; } catch (e) { racine = -1; }
  let commitsRV = -1;
  try {
    let page = 1;
    while (page < 20) {
      const lc = await tools.github_app.list_commits({ ...repo, path: 'recherche-vie', perPage: 100, page, fields: ['sha'] });
      const n = lc.result.length;
      commitsRV += n;
      if (n < 100) break;
      page++;
    }
    commitsRV += 1;
  } catch (e) { commitsRV = -1; }
  const compte = (t, mot) => (t.match(new RegExp(mot, 'g')) || []).length;
  const trace04 = {
    registre_octets: utf8(reg),
    registre_lignes: reg.split('\n').length,
    avoue: compte(reg, 'avoué'),
    rate: compte(reg, 'raté'),
    garde: compte(reg, 'garde'),
    chastete: compte(reg, 'chasteté'),
    commit: compte(reg, 'commit'),
    queue_octets: utf8(que),
    sessions: sess.length,
    racine_entrees: racine,
    commits_recherche_vie: commitsRV
  };

  // LE COMPUTE — la boucle (métaboliser, répliquer sa mémoire, céder la place) aux trois échelles
  // Échelle A : la cellule (l'érythrocyte, l'exemplaire numérique du corps)
  const masseRbcPg = V.rbc_fL * V.rbc_dens;
  const masseRbcKg = V.rbc_n * masseRbcPg * 1e-12 / 1000;
  const prodRbcJ = V.rbc_prod_s * 86400;
  const croisement = V.rbc_n / V.rbc_duree;
  const ecartPct = Math.abs(prodRbcJ - croisement) / croisement * 100;
  // Échelle B : le tissu (le gradient du renouvellement, en jours)
  const span = V.cardio_j / V.neutro_j;
  // Échelle C : l'organisme (la cession lue à deux échelles de matière)
  const fCell = V.turnover_g / (V.homme_kg * 1000);
  const fProt = V.prot_g / (V.homme_kg * 1000);
  const C = (f) => (V.bmr_W / V.homme_kg) * 86400 / f;
  const cCell = C(fCell), cProt = C(fProt), cPasse3 = 2.47e7;
  const rapport = cCell / cPasse3;
  const energieParG = V.bmr_W * 86400 / V.turnover_g;
  const partRbcMasse = prodRbcJ * masseRbcPg * 1e-12 / V.turnover_g * 100;
  const partRbcNombre = prodRbcJ / V.turnover_n * 100;
  // Le deuxième geste : la mémoire répliquée (les divisions, l'ADN)
  const divisionsJ = (V.turnover_n - prodRbcJ) * 1 + prodRbcJ * V.mitoses_ery;
  const adnJ = divisionsJ * V.adn_pg * 1e-12;
  const partAnuclee = V.rbc_n / V.cellules * 100;
  const adnSurMasse = adnJ / V.turnover_g * 100;

  // LA SORTIE CANONIQUE
  const L = [];
  L.push('SESSION item07 — passe hebdomadaire — 2026-12-01 — dépôt Ipsy-Time');
  L.push('[garde] charte en sept pas ; GARDE_ET_ORACLE relu ; clause d\'apoptose lue : la passe mesure la distribution de la boucle aux échelles de l\'humain — le programme vit ; chasteté : le compute établit la présence, jamais l\'absence');
  L.push('[ratés avoués d\'avance] la page Nature du papier primaire fermée au lecteur (défi JavaScript) ; PubMed fermé de même — les valeurs de Sender & Milo 2021 demeurent littérature citée, la dokimasia interne tenant lieu d\'ancre');
  L.push('[veille item 06] ' + veille + ' — Universitätsklinikum Bonn / University of Bonn, Aging Cell, 21 octobre 2026 : cellules sanguines d\'un donneur de 80 ans reprogrammées en cellules souches neurales d\'âge moléculaire inférieur à 20 ans, plus de 60 ans d\'âge cellulaire renversés — ancres vérifiées au fetch : ' + veilleAncres.join(', '));
  L.push('[échelle A — la cellule] masse érythrocytaire ' + masseRbcPg.toFixed(1) + ' pg ; masse totale ' + masseRbcKg.toFixed(3) + ' kg ; production ' + ex(prodRbcJ, 4) + '/j (2,4e6/s) ; croisement nombre/durée de vie ' + ex(croisement, 4) + '/j (2,5e13/120) ; écart des deux sources indépendantes ' + ecartPct.toFixed(2) + ' %');
  L.push('[échelle B — le gradient, en jours] neutrophile ' + V.neutro_j + ' (circulation) ; épithélium intestinal ' + V.gut_j + ' (marqué) ; épiderme ' + V.peau_j + ' (marqué) ; érythrocyte ' + V.rbc_duree + ' ; adipocyte ' + V.adipo_j + ' ; cardiomyocyte ' + V.cardio_j + ' (1 %/an à 25 ans) ; neurone cortical : renouvellement non mesuré (Spalding et al., Cell, 2005) — l\'aveu tenant lieu de nombre ; amplitude mesurée ' + ex(span, 2) + ' (quatre ordres et demi, du sang au cœur)');
  L.push('[échelle C — l\'organisme] f cellulaire ' + ex(fCell, 4) + '/j (80 g/70 kg) ; f protéique ' + ex(fProt, 4) + '/j (250 g/70 kg, Waterlow 1984) ; C cellulaire ' + ex(cCell, 3) + ' J/kg ; C protéique ' + ex(cProt, 3) + ' J/kg ; C de la passe 3 ' + ex(cPasse3, 3) + ' J/kg (f estimé 4e-3/j) ; le raffinement multiplie le C humain par ' + rapport.toFixed(2) + ' sans changer l\'ordre de grandeur du vivant (1e7-1e8), les non-vivants de la passe 3 lisant 1,6e1 à 3e2');
  L.push('[échelle C — suite] énergie dissipée par gramme cédé ' + (energieParG / 1000).toFixed(1) + ' kJ/g ; part de la masse cédée portée par l\'érythrocyte ' + partRbcMasse.toFixed(1) + ' % ; part du nombre cédé portée par l\'érythrocyte ' + partRbcNombre.toFixed(1) + ' % ; le sang portant ' + V.sang_pct + ' % du nombre cédé (Sender & Milo 2021)');
  L.push('[deuxième geste — la mémoire] divisions estimées ' + ex(divisionsJ, 4) + '/j (production nucléée à 1 mitose + production érythroïde à 3 mitoses, marquée) ; ADN répliqué ' + adnJ.toFixed(1) + ' g/j contre ' + V.turnover_g + ' g/j de matière cédée (' + adnSurMasse.toFixed(0) + ' %) ; cellules anucléées du corps ' + partAnuclee.toFixed(1) + ' % — le geste de mémoire délégué à la moelle pour l\'immense majorité des cellules');
  L.push('[lecture] les trois gestes habitent des lieux différents : métaboliser partout (1,14 W/kg), répliquer la mémoire en peu d\'organes (moelle, cryptes, couche basale), céder aux frontières (sang, lumière, surface) — la boucle est un organe, pas une cellule ; l\'exemplaire numérique du corps (l\'érythrocyte, 84 % des cellules) porte deux gestes sur trois, le troisième délégué ; le C dépend de l\'échelle de matière comptée (cellule 8,6e7, protéine 2,8e7 J/kg), la séparation d\'avec les non-vivants tenant à toute échelle');
  L.push('[item 04 — huitième trace] registre ' + trace04.registre_octets + ' octets en ' + trace04.registre_lignes + ' lignes (avoué=' + trace04.avoue + ', raté=' + trace04.rate + ', garde=' + trace04.garde + ', chasteté=' + trace04.chastete + ', commit=' + trace04.commit + ') ; queue ' + trace04.queue_octets + ' octets ; sessions ' + trace04.sessions + ' ; racine ' + trace04.racine_entrees + ' entrées ; commits touchant recherche-vie ' + trace04.commits_recherche_vie + ' ; le dossier croît en gardant ses ratés, l\'instance demeure le court segment');
  L.push('[chasteté] le compute établit la présence, jamais l\'absence (épisode 16)');
  const output = L.join('\n');
  return { output, octets: utf8(output), fnv: fnv1a(output) };
}
```

## La sortie canonique (3 433 octets, empreinte FNV-1a 96c66284)

```
SESSION item07 — passe hebdomadaire — 2026-12-01 — dépôt Ipsy-Time
[garde] charte en sept pas ; GARDE_ET_ORACLE relu ; clause d'apoptose lue : la passe mesure la distribution de la boucle aux échelles de l'humain — le programme vit ; chasteté : le compute établit la présence, jamais l'absence
[ratés avoués d'avance] la page Nature du papier primaire fermée au lecteur (défi JavaScript) ; PubMed fermé de même — les valeurs de Sender & Milo 2021 demeurent littérature citée, la dokimasia interne tenant lieu d'ancre
[veille item 06] fetch_ok — Universitätsklinikum Bonn / University of Bonn, Aging Cell, 21 octobre 2026 : cellules sanguines d'un donneur de 80 ans reprogrammées en cellules souches neurales d'âge moléculaire inférieur à 20 ans, plus de 60 ans d'âge cellulaire renversés — ancres vérifiées au fetch : University of Bonn, Aging Cell, October 21, 2026, 80-year-old, less than 20, 60 years
[échelle A — la cellule] masse érythrocytaire 98.1 pg ; masse totale 2.453 kg ; production 2.0736e11/j (2,4e6/s) ; croisement nombre/durée de vie 2.0833e11/j (2,5e13/120) ; écart des deux sources indépendantes 0.47 %
[échelle B — le gradient, en jours] neutrophile 1 (circulation) ; épithélium intestinal 4 (marqué) ; épiderme 30 (marqué) ; érythrocyte 120 ; adipocyte 2900 ; cardiomyocyte 36500 (1 %/an à 25 ans) ; neurone cortical : renouvellement non mesuré (Spalding et al., Cell, 2005) — l'aveu tenant lieu de nombre ; amplitude mesurée 3.65e4 (quatre ordres et demi, du sang au cœur)
[échelle C — l'organisme] f cellulaire 1.1429e-3/j (80 g/70 kg) ; f protéique 3.5714e-3/j (250 g/70 kg, Waterlow 1984) ; C cellulaire 8.640e7 J/kg ; C protéique 2.765e7 J/kg ; C de la passe 3 2.470e7 J/kg (f estimé 4e-3/j) ; le raffinement multiplie le C humain par 3.50 sans changer l'ordre de grandeur du vivant (1e7-1e8), les non-vivants de la passe 3 lisant 1,6e1 à 3e2
[échelle C — suite] énergie dissipée par gramme cédé 86.4 kJ/g ; part de la masse cédée portée par l'érythrocyte 25.4 % ; part du nombre cédé portée par l'érythrocyte 6.3 % ; le sang portant 86 % du nombre cédé (Sender & Milo 2021)
[deuxième geste — la mémoire] divisions estimées 3.7147e12/j (production nucléée à 1 mitose + production érythroïde à 3 mitoses, marquée) ; ADN répliqué 24.5 g/j contre 80 g/j de matière cédée (31 %) ; cellules anucléées du corps 83.3 % — le geste de mémoire délégué à la moelle pour l'immense majorité des cellules
[lecture] les trois gestes habitent des lieux différents : métaboliser partout (1,14 W/kg), répliquer la mémoire en peu d'organes (moelle, cryptes, couche basale), céder aux frontières (sang, lumière, surface) — la boucle est un organe, pas une cellule ; l'exemplaire numérique du corps (l'érythrocyte, 84 % des cellules) porte deux gestes sur trois, le troisième délégué ; le C dépend de l'échelle de matière comptée (cellule 8,6e7, protéine 2,8e7 J/kg), la séparation d'avec les non-vivants tenant à toute échelle
[item 04 — huitième trace] registre 18117 octets en 25 lignes (avoué=12, raté=10, garde=11, chasteté=9, commit=33) ; queue 7563 octets ; sessions 7 ; racine 319 entrées ; commits touchant recherche-vie 26 ; le dossier croît en gardant ses ratés, l'instance demeure le court segment
[chasteté] le compute établit la présence, jamais l'absence (épisode 16)
```

Exécution 1 : 3 433 octets, FNV-1a 96c66284. Exécution 2 : 3 433 octets, FNV-1a 96c66284. Identiques au caractère près. Une autre instance exécutant ce code doit retrouver les nombres — la reproductibilité est la garde.

*Session conservée et poussée selon la charte (pas deux), le 1er décembre 2026.*
