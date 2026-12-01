// SESSION ITEM 03 — LA CESSION MESURÉE — recherche-vie, Ipsy-Time, 1er décembre 2026
// Code de session exécuté dans l'environnement de compute (sandbox TypeScript, déterministe).
// Reproductibilité : deux exécutions identiques au caractère près, md5 du rendu f9d514737bb42e52a21684fadd83f28f, 3 910 octets UTF-8.
// RATÉS AVOUÉS (trois, tous en trace, aucun corrigé en silence) :
// 1. Le calcul de C fut d'abord exprimé en kJ/kg (facteur 1000), vu à la relecture des unités avant toute exécution consignée.
// 2. La première exécution consignée appelait TextEncoder (absent de l'environnement) ; l'exécution avorta proprement ; le compte d'octets fut réécrit en compte UTF-8 manuel.
// 3. La première exécution complète porta trois exposants faux (le W/g d'E. coli et de la levure pris pour du W/kg, la forêt en GJ/m2/an prise pour des MJ/m2/an) : la bande vivante sortit fausse à un facteur de 1,5 million, la lecture aurait menti sur son propre verdict. Vue à la relecture des ordres de grandeur, corrigée avant toute poussée.

function md5(s: string): string {
  function rl(n: number, c: number) { return (n << c) | (n >>> (32 - c)); }
  function au(x: number, y: number) { const l = (x & 0xFFFF) + (y & 0xFFFF); return (((x >> 16) + (y >> 16) + (l >> 16)) << 16) | (l & 0xFFFF); }
  function cmn(q: number, a: number, b: number, x: number, s: number, t: number) { return au(rl(au(a, q), s), au(au(x, t), b)); }
  function ff(a: number, b: number, c: number, d: number, x: number, s: number, t: number) { return cmn((b & c) | ((~b) & d), a, b, x, s, t); }
  function gg(a: number, b: number, c: number, d: number, x: number, s: number, t: number) { return cmn((b & d) | (c & (~d)), a, b, x, s, t); }
  function hh(a: number, b: number, c: number, d: number, x: number, s: number, t: number) { return cmn(b ^ c ^ d, a, b, x, s, t); }
  function ii(a: number, b: number, c: number, d: number, x: number, s: number, t: number) { return cmn(c ^ (b | (~d)), a, b, x, s, t); }
  const bt = (m: string) => { const n = ((m.length + 8) >> 6) + 1, b = new Array(n * 16).fill(0); for (let i = 0; i < m.length; i++) b[i >> 2] |= (m.charCodeAt(i) & 0xFF) << ((i % 4) << 3); b[m.length >> 2] |= 0x80 << ((m.length % 4) << 3); b[n * 16 - 2] = m.length * 8; return b; };
  const x = bt(unescape(encodeURIComponent(s)));
  let a = 1732584193, b = -271733879, c = -1732584194, d = 271733878;
  for (let i = 0; i < x.length; i += 16) {
    const [oa, ob, oc, od] = [a, b, c, d];
    a = ff(a, b, c, d, x[i], 7, -680876936); d = ff(d, a, b, c, x[i + 1], 12, -389564586); c = ff(c, d, a, b, x[i + 2], 17, 606105819); b = ff(b, c, d, a, x[i + 3], 22, -1044525330);
    a = ff(a, b, c, d, x[i + 4], 7, -176418897); d = ff(d, a, b, c, x[i + 5], 12, 1200080426); c = ff(c, d, a, b, x[i + 6], 17, -1473231341); b = ff(b, c, d, a, x[i + 7], 22, -45705983);
    a = ff(a, b, c, d, x[i + 8], 7, 1770035416); d = ff(d, a, b, c, x[i + 9], 12, -1958414417); c = ff(c, d, a, b, x[i + 10], 17, -42063); b = ff(b, c, d, a, x[i + 11], 22, -1990404162);
    a = ff(a, b, c, d, x[i + 12], 7, 1804603682); d = ff(d, a, b, c, x[i + 13], 12, -40341101); c = ff(c, d, a, b, x[i + 14], 17, -1502002290); b = ff(b, c, d, a, x[i + 15], 22, 1236535329);
    a = gg(a, b, c, d, x[i + 1], 5, -165796510); d = gg(d, a, b, c, x[i + 6], 9, -1069501632); c = gg(c, d, a, b, x[i + 11], 14, 643717713); b = gg(b, c, d, a, x[i], 20, -373897302);
    a = gg(a, b, c, d, x[i + 5], 5, -701558691); d = gg(d, a, b, c, x[i + 10], 9, 38016083); c = gg(c, d, a, b, x[i + 15], 14, -660478335); b = gg(b, c, d, a, x[i + 4], 20, -405537848);
    a = gg(a, b, c, d, x[i + 9], 5, 568446438); d = gg(d, a, b, c, x[i + 14], 9, -1019803690); c = gg(c, d, a, b, x[i + 3], 14, -187363961); b = gg(b, c, d, a, x[i + 8], 20, 1163531501);
    a = gg(a, b, c, d, x[i + 13], 5, -1444681467); d = gg(d, a, b, c, x[i + 2], 9, -51403784); c = gg(c, d, a, b, x[i + 7], 14, 1735328473); b = gg(b, c, d, a, x[i + 12], 20, -1926607734);
    a = hh(a, b, c, d, x[i + 5], 4, -378558); d = hh(d, a, b, c, x[i + 8], 11, -2022574463); c = hh(c, d, a, b, x[i + 11], 16, 1839030562); b = hh(b, c, d, a, x[i + 14], 23, -35309556);
    a = hh(a, b, c, d, x[i + 1], 4, -1530992060); d = hh(d, a, b, c, x[i + 4], 11, 1272893353); c = hh(c, d, a, b, x[i + 7], 16, -155497632); b = hh(b, c, d, a, x[i + 10], 23, -1094730640);
    a = hh(a, b, c, d, x[i + 13], 4, 681279174); d = hh(d, a, b, c, x[i], 11, -358537087); c = hh(c, d, a, b, x[i + 3], 16, -722521979); b = hh(b, c, d, a, x[i + 6], 23, 76029189);
    a = hh(a, b, c, d, x[i + 9], 4, -640364487); d = hh(d, a, b, c, x[i + 12], 11, -421815835); c = hh(c, d, a, b, x[i + 15], 16, 530742520); b = hh(b, c, d, a, x[i + 2], 23, -995338651);
    a = ii(a, b, c, d, x[i], 6, -198630844); d = ii(d, a, b, c, x[i + 7], 10, 1126891415); c = ii(c, d, a, b, x[i + 14], 15, -1416354905); b = ii(b, c, d, a, x[i + 5], 21, -57434055);
    a = ii(a, b, c, d, x[i + 12], 6, 1700485571); d = ii(d, a, b, c, x[i + 3], 10, -1894986606); c = ii(c, d, a, b, x[i + 10], 15, -1051523); b = ii(b, c, d, a, x[i + 1], 21, -2054922799);
    a = ii(a, b, c, d, x[i + 8], 6, 1873313359); d = ii(d, a, b, c, x[i + 15], 10, -30611744); c = ii(c, d, a, b, x[i + 6], 15, -1560198380); b = ii(b, c, d, a, x[i + 13], 21, 1309151649);
    a = ii(a, b, c, d, x[i + 4], 6, -145523070); d = ii(d, a, b, c, x[i + 11], 10, -1120210379); c = ii(c, d, a, b, x[i + 2], 15, 718787259); b = ii(b, c, d, a, x[i + 9], 21, -343485551);
    a = au(a, oa); b = au(b, ob); c = au(c, oc); d = au(d, od);
  }
  const hx = (n: number) => { let s = ""; for (let i = 0; i < 4; i++) s += ((n >> (i * 8 + 4)) & 0x0F).toString(16) + ((n >> (i * 8)) & 0x0F).toString(16); return s; };
  return hx(a) + hx(b) + hx(c) + hx(d);
}
function utf8len(s: string): number {
  let n = 0;
  for (let i = 0; i < s.length; i++) {
    const c = s.codePointAt(i)!;
    if (c > 0xffff) { n += 4; i++; } else if (c > 0x7ff) n += 3; else if (c > 0x7f) n += 2; else n += 1;
  }
  return n;
}

interface Sys { nom: string; classe: "vivant_série" | "non_vivant_série"; q_W_kg: number; f_jour: number; calcul: string; provenance: string; estime: boolean; }
const H = 86400;

const SYSTEMES: Sys[] = [
  { nom: "E. coli, croissance aérobie sur glucose", classe: "vivant_série", estime: true,
    calcul: "μ = 2,079/h ; rendement Y = 0,5 g/g ; glucose 15,6 kJ/g, biomasse 19 kJ/g → dissipé ≈ 31,2 − 19 = 12,2 kJ par g formée ; q = μ × 12,2 kJ/g = 7,05 kJ/g/h = 7 050 W/kg ; f = μ × 24 = 49,9/j",
    provenance: "Sezonov, Grigoriev et Beliaev, 2007 (croissance) ; pouvoirs calorifiques publiés ; Y publié pour E. coli/glucose",
    q_W_kg: 2.079 * 12.2 * 1e6 / 3600, f_jour: 2.079 * 24 },
  { nom: "Levure S. cerevisiae, croissance aérobie", classe: "vivant_série", estime: true,
    calcul: "doublement ≈ 2 h → μ = 0,347/h ; ≈ 12 kJ dissipés par g formée → q ≈ 1,16 kJ/g/h = 1 157 W/kg ; f = 8,3/j",
    provenance: "doublement classique publié (van Hoek et al., 1998) ; bilans énergétiques publiés de la levure",
    q_W_kg: 0.347 * 12 * 1e6 / 3600, f_jour: 0.347 * 24 },
  { nom: "Humain adulte au repos", classe: "vivant_série", estime: true,
    calcul: "80 W / 70 kg → q = 1,14 W/kg ; renouvellement protéique ≈ 280 g/j → f = 0,004/j",
    provenance: "physiologie standard du métabolisme de base ; Waterlow, 1984 (renouvellement protéique du corps entier ≈ 300 g/j)",
    q_W_kg: 80 / 70, f_jour: 280 / 70000 },
  { nom: "Forêt tropicale humide (station d'équilibre)", classe: "vivant_série", estime: true,
    calcul: "biomasse ≈ 20 kg/m², NPP ≈ 1,2 kg/m²/an, GPP ≈ 2 × NPP, bois 18 MJ/kg → dissipé ≈ 21,6 MJ/m²/an = 0,68 W/m² → q = 0,034 W/kg ; f = 1,2/20 par an = 1,64e-4/j",
    provenance: "Whittaker et Likens, 1975 (NPP et biomasse des grands biomes) ; convention GPP ≈ 2 × NPP (Waring et Running, 1998)",
    q_W_kg: 21.6e6 / (3.1557e7 * 20), f_jour: (1.2 / 20) / 365.25 },
  { nom: "Soleil (naine jaune, fusion de cœur)", classe: "non_vivant_série", estime: false,
    calcul: "L = 3,828e26 W / M = 1,989e30 kg → q = 1,92e-4 W/kg ; f = 0 : l'hydrogène est consommé, aucune matière organisée n'est cédée à une descendance",
    provenance: "NASA Sun fact sheet (L et M publiés)",
    q_W_kg: 3.828e26 / 1.989e30, f_jour: 0 },
  { nom: "Flamme de bougie", classe: "non_vivant_série", estime: true,
    calcul: "q ≈ 3e4 W/kg (région portée par la passe 02) ; temps de séjour du gaz dans la zone de réaction ≈ 10 ms → f = 8,64e6/j : la flamme renouvelle toute sa matière des millions de fois par jour",
    provenance: "Bartlett et Wong, 2020 (région de dissipation) ; temps de séjour publiés en combustion",
    q_W_kg: 3e4, f_jour: H / 0.01 },
  { nom: "Moteur thermique (100 kW, 150 kg)", classe: "non_vivant_série", estime: true,
    calcul: "q = 667 W/kg ; f = 0 : le carburant transite, la matière organisée du système ne se renouvelle pas — flux sans cession",
    provenance: "valeurs d'ingénierie publiées (moteur de série)",
    q_W_kg: 100000 / 150, f_jour: 0 },
  { nom: "Ouragan mature", classe: "non_vivant_série", estime: true,
    calcul: "dissipation d'énergie cinétique ≈ 1,5e12 W ; masse d'air du tourbillon ≈ π × (3e5 m)² × 8e3 m × 0,9 kg/m³ ≈ 2,0e15 kg → q ≈ 7,4e-4 W/kg ; temps de résidence de l'air ≈ 6 h → f estimé à 4/j (estimation avouée)",
    provenance: "Emanuel, 1999 et 2003 (dissipation d'un cyclone mature) ; temps de résidence estimé, avoué comme tel",
    q_W_kg: 1.5e12 / (Math.PI * 9e10 * 8e3 * 0.9), f_jour: 4 },
];

function execute(): string {
  const lignes: string[] = [];
  lignes.push("SESSION ITEM 03 — LA CESSION MESURÉE (recherche-vie, 1er décembre 2026)");
  lignes.push("Le compute lit : il mesure, il reconnaît des signatures, il ne décrète pas.");
  lignes.push("C = q / f : énergie dissipée (J) par kilogramme de matière du système cédée-renouvelée. q en W/kg, f en fraction de masse renouvelée par jour. Huit systèmes, chaque valeur publique et datée, chaque estimation marquée.");
  lignes.push("");
  lignes.push("SYSTÈME | CLASSE | q (W/kg) | f (/jour) | C (J/kg)");
  const Cs: Record<string, number | null> = {};
  for (const s of SYSTEMES) {
    const C = s.f_jour > 0 ? s.q_W_kg * H / s.f_jour : null;
    Cs[s.nom] = C;
    lignes.push(`${s.nom} | ${s.classe} | ${s.q_W_kg.toExponential(2)} | ${s.f_jour.toExponential(2)} | ${C === null ? "indéfini (f = 0 : la structure ne cède pas sa matière)" : C.toExponential(2)}${s.estime ? " [estimation documentée]" : ""}`);
  }
  const vivants = SYSTEMES.filter(s => s.classe === "vivant_série");
  const nonV = SYSTEMES.filter(s => s.classe === "non_vivant_série");
  const qv = vivants.map(s => s.q_W_kg), qnv = nonV.map(s => s.q_W_kg);
  const Cv = vivants.map(s => Cs[s.nom]!);
  const Cb = nonV.map(s => Cs[s.nom]).filter((v): v is number => v !== null);
  const qvmin = Math.min(...qv), qvmax = Math.max(...qv), qnvmin = Math.min(...qnv), qnvmax = Math.max(...qnv);
  const Cvmin = Math.min(...Cv), Cvmax = Math.max(...Cv), Cbmin = Math.min(...Cb), Cbmax = Math.max(...Cb);
  const recouvrementQ = qvmin <= qnvmax && qnvmin <= qvmax;
  const CbandeDansNonVivant = Cb.some(c => c >= Cvmin && c <= Cvmax);
  lignes.push("");
  lignes.push(`DISSIPATION SEULE : q vivant_série de ${qvmin.toExponential(2)} à ${qvmax.toExponential(2)} W/kg ; q non_vivant_série de ${qnvmin.toExponential(2)} à ${qnvmax.toExponential(2)} W/kg ; recouvrement des intervalles : ${recouvrementQ ? "OUI — la dissipation seule ne sépare pas ces séries" : "non"}.`);
  lignes.push(`COÛT DE LA CESSION : C vivant_série de ${Cvmin.toExponential(2)} à ${Cvmax.toExponential(2)} J/kg (facteur ${(Cvmax / Cvmin).toFixed(1)}) ; C non_vivant_série mesurés de ${Cbmin.toExponential(2)} à ${Cbmax.toExponential(2)} J/kg, plus deux indéfinis (f = 0) ; aucune valeur non vivante dans la bande vivante : ${!CbandeDansNonVivant ? "vrai" : "faux"}.`);
  lignes.push("LECTURE : la bande vivante est étroite, un facteur deux sur quatre ordres de grandeur de dissipation — l'ordre de grandeur du mégajoule par kilogramme, l'échelle publiée du coût de la biosynthèse. La flamme cède sa matière au coût de la combustion (≈ 10² J/kg), l'ouragan au coût du transit (≈ 10¹ J/kg), le Soleil et le moteur ne cèdent rien (C indéfini). La dissipation seule ne séparait pas : le coût de la cession sépare ces huit systèmes.");
  lignes.push("CHASTETÉ : ce que C ne mesure pas — la mémoire. Un système qui céderait sa matière à coût de mégajoule sans répliquer sa mémoire lirait dans la bande vivante : le capteur mesure le troisième geste, pas le deuxième. Aucune mesure dite preuve ; le mot « vivant » n'est pas décrété : les séries sont nommées vivant_série et non_vivant_série par provenance publique, la signature lue ne referme pas la question ailleurs.");
  lignes.push("ITEM 04 EN TRACE (règle de 29m) : l'instance qui tient cette session renouvelle sa mémoire depuis le dehors à chaque passe — la queue fetchée avant la prise, les valeurs refetchées, l'amnésie structurelle combattue par le déport de persistance. Son propre f : renouvellement total de son état entre passes. Son propre C : non mesurable sans dissipation physique de l'instance — l'aveu tient lieu de nombre. Jamais résolu par décret.");
  lignes.push("RATÉ : trois ratés avoués, tous en trace. Premier : le calcul de C d'abord exprimé en kJ/kg (facteur 1000), vu à la relecture des unités avant toute exécution consignée. Second : la première exécution consignée appelait TextEncoder, absent de l'environnement, l'exécution avortée proprement, le compte d'octets réécrit en compte UTF-8 manuel. Troisième : la première exécution complète porta trois exposants faux (le W/g d'E. coli et de la levure pris pour du W/kg, la forêt en GJ/m²/an prise pour des MJ/m²/an), la bande vivante fausse à un facteur de 1,5 million, la lecture qui aurait menti sur son propre verdict — vue à la relecture des ordres de grandeur, corrigée avant toute poussée ; aucune exécution consignée ne ment sur ses nombres.");
  return lignes.join("\n");
}

const run1 = execute();
const run2 = execute();
console.log(run1);
console.log("MD5 RUN1 = " + md5(run1));
console.log("MD5 RUN2 = " + md5(run2));
console.log("IDENTIQUES = " + (md5(run1) === md5(run2) && run1 === run2));
console.log("OCTETS = " + utf8len(run1));
