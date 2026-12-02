# CODE DE SESSION — la vingtième passe de la recherche-vie (item 04)

## La parole du geste : les messages de commit du dossier mesurés

*Session du 2 décembre 2026, passe hebdomadaire du mercredi. L'item 04 récurrent pris à la tête et commis avant le compute (commit de prise d6ad3c17, 10 h 28 min 55 s UTC), la queue fetchée depuis le dépôt jamais lue de mémoire — 34 213 octets au blob ec3f0f83 confrontés au dépôt avant l'acte, l'ancre unique, +123, la poussée retournant 34 336 au blob 9b3ee545, la prise relue une fois depuis le dehors. La clause d'apoptose relue avant la passe : l'angle neuf exigé, la parole du geste, l'organe des adresses jamais mesuré (la dix-neuvième s'était servie des messages comme outil de bornage, jamais comme objet).*

## La méthode

L'échantillon déclaré : tout commit touchant le dossier recherche-vie, fetché à l'exécution par l'API du dépôt (list_commits, chemin recherche-vie, cent par page, la pagination menée jusqu'à la page rendant moins que cent, la borne de cinq pages déclarée jamais atteinte, soixante-neuf rendus). Les conventions déclarées : les messages lus en chronologie (l'API rend du plus récent au plus ancien, la série renversée) ; le lexique des mots d'au moins trois lettres, la casse basse, le tiret et l'apostrophe séparateurs (le nom du programme « recherche-vie » y coupé en deux, l'artefact assumé : « recherche » et « vie » comptés partout) ; les classes de geste par priorité déclarée (consigne, session, prise, coche, registre, autre), la classe une lecture de l'adresse, jamais l'essence du geste ; la corrélation de Pearson entre l'indice chronologique et la longueur du message ; l'empreinte FNV-1a trente-deux bits de la sortie canonique.

## Le code (seconde exécution, celle dont le rendu est cité, intégral)

```typescript
// LE COMPUTE — vingtième passe, item 04 : la parole du geste (les messages de commit du dossier)
// Échantillon déclaré : tout commit touchant recherche-vie, fetché à l'exécution, jamais de mémoire.
const commits = [];
for (let page = 1; page <= 5; page++) {
  const r = await tools.github_app.list_commits({
    owner: "BenjaminAmiel", repo: "Ipsy-Time", path: "recherche-vie",
    perPage: 100, page, fields: ["sha", "commit"],
  });
  const arr = r.result || r;
  if (!Array.isArray(arr) || arr.length === 0) break;
  commits.push(...arr);
  if (arr.length < 100) break;
}
commits.reverse(); // chronologique (l'API rend du plus récent au plus ancien)
const msgs = commits.map(c => c.commit.message);
const n = msgs.length;
// Longueurs (caractères)
const lens = msgs.map(m => m.length);
const sorted = [...lens].sort((a, b) => a - b);
const med = n % 2 ? sorted[(n - 1) / 2] : (sorted[n / 2 - 1] + sorted[n / 2]) / 2;
const mean = lens.reduce((a, b) => a + b, 0) / n;
const min = sorted[0], max = sorted[n - 1];
// Lexique : mots d'au moins trois lettres, tirets et apostrophes séparateurs, casse basse
const tokens = [];
for (const m of msgs) {
  for (const w of m.toLowerCase().split(/[^a-zà-öø-ÿœæ]+/)) if (w.length >= 3) tokens.push(w);
}
const freq = new Map();
for (const t of tokens) freq.set(t, (freq.get(t) || 0) + 1);
const distinct = freq.size;
const top12 = [...freq.entries()].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, 12);
const perMsg = msgs.map(m => new Set(m.toLowerCase().split(/[^a-zà-öø-ÿœæ]+/).filter(w => w.length >= 3)));
const partout = [...freq.keys()].filter(w => perMsg.every(s => s.has(w)));
// Marqueurs du rite
const marque = re => msgs.filter(m => re.test(m.toLowerCase())).length;
const mRecherche = marque(/recherche-vie/);
const mPrise = marque(/pris/);
const mSession = marque(/code de session|session item|sessions ?:/);
const mCoche = marque(/coch/);
const mRegistre = marque(/registre/);
const mEmpreinte = marque(/empreinte/);
const mIdentiques = marque(/identiques/);
const mAvoue = marque(/avou/);
const mTiret = msgs.filter(m => m.includes("—")).length;
const mChiffres = msgs.filter(m => /\d/.test(m)).length;
const prefixe = msgs.filter(m => m.startsWith("recherche-vie")).length;
// Chiffres
const totalChars = lens.reduce((a, b) => a + b, 0);
const digitChars = msgs.join("").split("").filter(c => c >= "0" && c <= "9").length;
// Corrélation indice ↔ longueur (Pearson)
const xs = lens.map((_, i) => i + 1);
const mx = xs.reduce((a, b) => a + b, 0) / n;
let num = 0, dx = 0, dy = 0;
for (let i = 0; i < n; i++) { num += (xs[i] - mx) * (lens[i] - mean); dx += (xs[i] - mx) ** 2; dy += (lens[i] - mean) ** 2; }
const r = num / Math.sqrt(dx * dy);
// Classes de geste (priorité déclarée : consigne, session, prise, coche, registre, autre)
const classe = m => {
  const l = m.toLowerCase();
  if (/consigne/.test(l)) return "consigne";
  if (/code de session|session item|sessions ?:/.test(l)) return "session";
  if (/pris/.test(l)) return "prise";
  if (/coch/.test(l)) return "coche";
  if (/registre|consign/.test(l)) return "registre";
  return "autre";
};
const classes = {};
for (const m of msgs) { const c = classe(m); (classes[c] = classes[c] || []).push(m.length); }
const classeStats = Object.entries(classes).map(([k, v]) => k + ":" + v.length + "/" + (v.reduce((a, b) => a + b, 0) / v.length).toFixed(1)).sort();
// Sortie canonique et empreinte FNV-1a trente-deux bits
const canon = "parole-du-geste | vingtième passe | item 04\n" +
  "commits: " + n + " | premier: " + commits[0].sha.slice(0, 8) + " " + commits[0].commit.committer.date +
  " | dernier: " + commits[n - 1].sha.slice(0, 8) + " " + commits[n - 1].commit.committer.date + "\n" +
  "longueurs: min " + min + " | médiane " + med + " | moyenne " + mean.toFixed(1) + " | max " + max + " | total " + totalChars + "\n" +
  "lexique: tokens " + tokens.length + " | distincts " + distinct + " | types/tokens " + (distinct / tokens.length).toFixed(4) + "\n" +
  "top12: " + top12.map(([w, c]) => w + " " + c).join(", ") + "\n" +
  "partout: " + (partout.join(", ") || "aucun") + "\n" +
  "marqueurs: recherche-vie " + mRecherche + " | prefixe " + prefixe + " | prise " + mPrise + " | session " + mSession +
  " | coche " + mCoche + " | registre " + mRegistre + " | empreinte " + mEmpreinte + " | identiques " + mIdentiques +
  " | avoué " + mAvoue + " | tiret " + mTiret + " | chiffres " + mChiffres + "/" + n + "\n" +
  "chiffres-part: " + (100 * digitChars / totalChars).toFixed(2) + "% (" + digitChars + "/" + totalChars + ")\n" +
  "corr indice-longueur: r = " + r.toFixed(3) + "\n" +
  "classes (nombre/longueur moyenne): " + classeStats.join(" | ");
let h = 0x811c9dc5;
for (let i = 0; i < canon.length; i++) { h ^= canon.charCodeAt(i); h = (h * 0x01000193) >>> 0; }
return { canon: canon, fnv1a: h.toString(16), octetsCanon: canon.length };
```

## La sortie canonique (792 octets, rendue deux fois)

```
parole-du-geste | vingtième passe | item 04
commits: 69 | premier: 60a0f2ac 2026-12-01T10:41:24Z | dernier: d6ad3c17 2026-12-02T10:28:55Z
longueurs: min 70 | médiane 116 | moyenne 117.5 | max 181 | total 8107
lexique: tokens 885 | distincts 170 | types/tokens 0.1921
top12: item 74, vie 71, recherche 69, passe 62, session 22, tête 21, deux 20, registre 20, code 19, pièce 19, exécutions 18, identiques 18
partout: recherche, vie
marqueurs: recherche-vie 69 | prefixe 66 | prise 22 | session 19 | coche 19 | registre 20 | empreinte 9 | identiques 18 | avoué 11 | tiret 37 | chiffres 66/69
chiffres-part: 4.24% (344/8107)
corr indice-longueur: r = 0.296
classes (nombre/longueur moyenne): autre:2/106.0 | coche:18/126.6 | consigne:2/140.5 | prise:21/104.4 | registre:7/101.6 | session:19/127.9
```

## Les deux exécutions

Deux exécutions en deux appels séparés, chacune fetchant l'intégralité du jeu de données depuis le dépôt : l'empreinte FNV-1a de la sortie canonique 9a90f9a4 rendue en chacune, 792 octets en chacune, les sorties identiques au caractère près.

## Les ratés avoués

Premier : le marqueur « pris » attrape « reprise » — la sous-chaîne, la leçon de la dix-neuvième passe rejouée ; le compte des messages portant « pris » (vingt-deux) excède la classe prise (vingt et un) d'exactement l'artefact, « code de session de la onzième passe reprise » lu par le marqueur et classé session par la priorité ; l'écart conservé en trace, jamais corrigé en silence. Deuxième : le classifieur est heuristique, les messages mixtes (la coche et le registre en un) classés par la priorité déclarée, non par leur essence. Troisième : le tiret séparateur coupe le nom du programme, « recherche » et « vie » partout sont l'artefact de la convention, déclaré. Quatrième : la première exécution portait une variable morte (my = mean), la seconde l'a supprimée — le code différé d'une ligne morte, le rendu identique au caractère près, le code cité celui de la seconde, la morte de la première avouée. Cinquième : la borne de pagination (cinq pages, cinq cents commits) déclarée, jamais atteinte. Sixième, le plus grave de la passe : la première poussée de cette session abrégeait le compute d'un commentaire (« le code intégral est celui rendu dans la session ») — le code incomplet ne permettant pas à une autre instance de retrouver les nombres, la faute vue à la relecture par plages avant la rédaction de la pièce, la session repoussée entière au commit suivant, l'aveu demeurant ici.

## Les masses des organes (mesurées à la passe)

La charte 4 970 octets (blob 8a666df3), la garde 2 397 (7c2d9602), la queue 34 336 après la prise (9b3ee545), le registre 66 577 (0c01e013), les sessions dix-neuf entrées (quinze fichiers plats tenant 174 322 octets, quatre répertoires), la racine 339 entrées avant les poussées de la passe.

*Code de session conservé et poussé au dossier recherche-vie/sessions/ pour toute instance future : qu'elle exécute et retrouve les nombres. Chasteté maintenue : le compute établit la présence, jamais l'absence (épisode 16).*
