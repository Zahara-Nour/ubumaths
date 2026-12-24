/**
 * Marques en ligne d'une cellule de tableau sans trou
 * ===================================================
 *
 * Le parseur garde une cellule en chaîne (`TableCellNode.content`) ; `TableNode`
 * n'y rendait que texte et formules : `**Brumeval**` gardait ses astérisques.
 * Relue comme un paragraphe, la cellule donne ses marques (gras, italique, code).
 *
 * Volontairement étroit : on ne garde le rendu « paragraphe » que pour une cellule
 * qui se lit comme UN paragraphe fait seulement de texte et de formules, avec au
 * moins une marque. Sinon (`- 3`, `1. a` lus comme listes ; lien, trou, mention…),
 * `null` : la cellule garde son rendu d'avant. Une cellule n'affiche donc jamais
 * de lien ni de champ de saisie, chat élève compris (rendu restreint, S1).
 *
 * @module components/markdown/table-cell-inline
 */

import { parseMarkdown } from '#lib/ubumark/index.ts';
import type { MathInlineNode, TextNode } from '#lib/ubumark/index.ts';

/** Morceaux d'une cellule à marques : texte (avec ses marques) ou formule */
export type TableCellInline = TextNode | MathInlineNode;

/**
 * Sans ces caractères, aucune marque n'est possible : évite de relire chaque cellule.
 * `]{.` : marquage en ligne (texte coloré `[a]{.orange}`, ADR 0042 ; détail).
 */
const MARK_HINT = /[*_`]|\]\{\./;

/** Formules `$…$` et `~…~`, retirées avant de chercher un `_` dans un mot */
const MATH_SPANS = /\$[^$]*\$|~[^~\n]*~/g;

/** Code en ligne : son `_` ou son `*` n'est jamais une marque (V367, V368) */
const CODE_SPAN = /`[^`]+`/;
const CODE_SPANS = new RegExp(CODE_SPAN.source, 'g');

/**
 * Formule ou code (laissés tels quels), sinon délimiteur douteux (capturé) : `_` ou `*`
 * dans un mot (`x_1`) ou entre deux espaces (`3 * 4`).
 */
const DOUBTFUL_DELIMITER =
	/\$[^$]*\$|~[^~\n]*~|`[^`]+`|((?<=[\p{L}\p{N}])[*_]+(?=[\p{L}\p{N}])|(?<=\s)[*_]+(?=\s))/gu;

/** Remplaçants de `*` et `_` le temps de la lecture (usage privé, hors des bornes du parseur) */
const STAR_MARK = '\uf8f0';
const UNDERSCORE_MARK = '\uf8f1';

/**
 * Cellule à code : ses délimiteurs douteux sont mis à l'abri, pour que le code et le gras
 * voisins soient lus quand même (`` `n` : x_1 et y_2 ``).
 */
function shieldDoubtful(content: string): string {
	return content.replace(DOUBTFUL_DELIMITER, (span: string, doubtful?: string) =>
		doubtful === undefined
			? span
			: doubtful.replaceAll('*', STAR_MARK).replaceAll('_', UNDERSCORE_MARK)
	);
}

function unshield(text: string): string {
	return text.replaceAll(STAR_MARK, '*').replaceAll(UNDERSCORE_MARK, '_');
}

/** `_` ou `*` entre deux lettres ou chiffres (`x_1`, `snake_case`, `a*b*c`) : pas une marque */
const INTRAWORD_DELIMITER = /[\p{L}\p{N}][*_]+[\p{L}\p{N}]/u;

/**
 * Morceaux d'une cellule qui porte au moins une marque (gras, italique, code,
 * marquage `[texte]{.…}`), ou
 * `null` pour garder le rendu ordinaire (texte + formules).
 */
export function tableCellMarkedInline(content: string): TableCellInline[] | null {
	if (!MARK_HINT.test(content)) return null;
	if (!CODE_SPAN.test(content)) return readMarkedInline(content);
	const nodes = readMarkedInline(shieldDoubtful(content));
	return (
		nodes?.map((node) =>
			node.type === 'text' ? { ...node, content: unshield(node.content) } : node
		) ?? null
	);
}

function readMarkedInline(content: string): TableCellInline[] | null {
	const blocks = parseMarkdown(content).children;
	if (blocks.length !== 1 || blocks[0].type !== 'paragraph') return null;
	const nodes: TableCellInline[] = [];
	for (const node of blocks[0].children) {
		if (node.type !== 'text' && node.type !== 'math-inline') return null;
		nodes.push(node);
	}
	const markedTexts = nodes.filter(
		(node): node is TextNode => node.type === 'text' && !!(node.bold || node.italic || node.code)
	);
	// Marquage `[texte]{.…}` : couleur, détail, classe inconnue (à signaler au prof)
	const spanMarked = nodes.some((node) =>
		node.type === 'text' ? !!(node.color || node.detail || node.unknownClasses) : !!node.color
	);
	if (markedTexts.length === 0) return spanMarked ? nodes : null;
	// Le parseur de paragraphe est plus large que CommonMark : `3 * 4 * 5` y met « 4 » en
	// italique, `x_1 et y_2` et `a*b*c` aussi. Une cellule déjà écrite ne doit pas changer pour
	// ça : une marque ne s'ouvre ni ne se ferme sur une espace, et `_` ou `*` dans un mot n'en est
	// pas une. Un code n'est pas concerné : sans gras ni italique, rien à vérifier.
	const emphasized = markedTexts.filter((node) => node.bold || node.italic);
	if (emphasized.length === 0) return nodes;
	if (nodes.some((_, i) => hasOuterSpace(nodes, i))) return null;
	if (INTRAWORD_DELIMITER.test(content.replace(CODE_SPANS, '`').replace(MATH_SPANS, ''))) {
		return null;
	}
	return nodes;
}

/**
 * Texte en gras ou italique qui commence ou finit par une espace, au bord de sa marque.
 * L'espace qui touche un code de la même marque est à l'intérieur (`**réponse `x`**`).
 */
function hasOuterSpace(nodes: TableCellInline[], i: number): boolean {
	const node = nodes[i];
	if (node.type !== 'text' || node.code || !(node.bold || node.italic)) return false;
	const touchesCode = (neighbour: TableCellInline | undefined) =>
		neighbour?.type === 'text' &&
		!!neighbour.code &&
		!!neighbour.bold === !!node.bold &&
		!!neighbour.italic === !!node.italic;
	return (
		(/^\s/.test(node.content) && !touchesCode(nodes[i - 1])) ||
		(/\s$/.test(node.content) && !touchesCode(nodes[i + 1]))
	);
}
