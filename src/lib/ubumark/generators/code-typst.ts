/**
 * Bloc de code → Typst, lignes trop larges repliées par nous
 * ==========================================================
 *
 * Typst replie une ligne de code trop large au bord gauche du bloc : la suite se lit
 * comme une nouvelle instruction, hors de la fonction (V382). Décision de David
 * (2026-12-25) : la suite reste en retrait sous sa ligne (retrait de la ligne + 2
 * espaces), précédée d'une flèche grise « ↪ ». Une ligne qui tient n'est pas touchée.
 *
 * La largeur de la colonne n'est connue qu'à la mise en page : c'est donc une fonction
 * Typst qui coupe, `ubu-code`, posée dans l'en-tête de lisibilité de chaque document.
 *
 * @module ubumark/generators/code-typst
 */

/**
 * Définitions Typst (une par ligne, idempotentes).
 *  - `ubu-replie(ligne, cols)` : bornes (début, fin) des morceaux d'une ligne, d'au plus
 *    `cols` caractères flèche comprise, coupés à la dernière espace possible, sinon au
 *    bord ; et le retrait des suites, borné à la moitié de la colonne pour que chaque
 *    morceau avance même dans une colonne très étroite ;
 *  - `ubu-plages(corps)` : la ligne telle que Typst l'a colorée, à plat : (texte, fonction
 *    qui remet sa couleur). `ubu-tranche` en rend les caractères `a` à `b` : la suite d'un
 *    commentaire coupé garde la couleur du commentaire ;
 *  - `ubu-code(it)` : `it` est un bloc `raw`, qui reste tel quel : seules ses lignes trop
 *    larges sont réécrites, chacune dans une boîte. Envelopper le bloc entier dans `layout`
 *    laissait le titre ou « 1) On écrit : » seul en bas de page (mesuré au compilateur de
 *    prod). Trois cas gardent la ligne de Typst ou perdent les couleurs :
 *    largeur infinie (bloc seulement mesuré), rien à replier ; ligne démesurée (plus de
 *    30 morceaux ou de 4 000 octets), car une boîte ne se coupe pas entre deux pages et le
 *    bas serait perdu ; caractère composé coupé par une couleur (`"` + accent), repliée
 *    sans couleur, car les positions ne correspondent plus.
 */
export const CODE_TYPST_DEFINITIONS = [
	'#let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }',
	'#let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }',
	'#let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }',
	'#let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }'
];

/**
 * Bloc de code Typst. La clôture est plus longue que toute suite d'accents graves du
 * code, qui ne peut donc pas la fermer.
 */
export function codeBlockTypst(code: string, lang = ''): string {
	const longest = Math.max(0, ...[...code.matchAll(/`+/g)].map((m) => m[0].length));
	const fence = '`'.repeat(Math.max(3, longest + 1));
	return `#ubu-code(${fence}${lang}\n${code}\n${fence})`;
}
