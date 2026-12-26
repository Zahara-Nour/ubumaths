/**
 * Recto d'une carte sans saisie (« En classe », flash-cards, révisions) : la case
 * finale d'une formule ne sert qu'à taper la réponse ; sans saisie, elle n'est
 * qu'un « ? » qui répète la consigne. On la retire (validé par David le 2026-12-09) :
 *
 * - `3+4=?` devient `3+4` ;
 * - une ligne faite seulement de `lettre = ?` (`x = ?`, `S = ?`, `x = ? ou x = ?`)
 *   disparaît ;
 * - une case au milieu d'une formule (`3+?=7`, `\frac{3}{4}=\frac{?}{8}`, `? cm`)
 *   reste : elle fait la question ;
 * - une case préremplie reste : sa valeur est montrée.
 *
 * Les cases portent leur numéro (`\placeholder[N]{}`) : en retirer une ne
 * renumérote pas les autres.
 */
import type { BlockNode, DocumentNode, InlineNode } from '#lib/ubumark/index.ts';

// Espaces LaTeX autour du signe égal : blancs, `\,`, `\;`, `\:`, `\!`, `\ `, `~`
const SPACES = String.raw`(?:\s|\\[,;:! ]|\\q?quad|~)*`;
const FINAL_BLANK = new RegExp(String.raw`${SPACES}=${SPACES}\\placeholder\[(\d+)\]\{\}${SPACES}$`);
// Une lettre seule, éventuellement indicée ou calligraphiée : x, S, u_n, x_{1}, \mathcal{S}
const LONE_LETTER = /^\s*(?:[A-Za-z]|\\math(?:cal|scr|bb)\{[A-Za-z]\})(?:_\{?[A-Za-z0-9]+\}?)?\s*$/;
// Membre gauche qui finit par une relation (`x<=?`, `x:=?`, `x\ge=?`) : la case fait la question
const ENDS_WITH_RELATION = /(?:[<>:!]|\\(?:le|ge|leq|geq|ne|neq))\s*$/;
// Ce qui relie deux lignes `lettre = ?` : « ou », « et », ponctuation
const CONNECTOR = /^[\s,;.]*(?:(?:ou|et)[\s,;.]*)?$/i;

type Trimmed =
	{ kind: 'unchanged' } | { kind: 'calculation'; expression: string } | { kind: 'letter' };

function trimFinalBlank(expression: string, prefilled: ReadonlySet<number>): Trimmed {
	const match = FINAL_BLANK.exec(expression);
	if (!match || prefilled.has(Number(match[1]))) return { kind: 'unchanged' };
	const rest = expression.slice(0, match.index);
	if (LONE_LETTER.test(rest)) return { kind: 'letter' };
	// `= ?` seul, ou un membre gauche qui garde une case : rien à montrer de mieux
	if (rest.trim() === '' || rest.includes('\\placeholder') || ENDS_WITH_RELATION.test(rest)) {
		return { kind: 'unchanged' };
	}
	return { kind: 'calculation', expression: rest };
}

function isFormula(
	node: InlineNode | BlockNode
): node is Extract<InlineNode | BlockNode, { type: 'math-inline' | 'math-block' }> {
	return (node.type === 'math-inline' || node.type === 'math-block') && !node.expressionName;
}

/** Paragraphe fait seulement de `lettre = ?`, reliés par « ou », « et » ou une virgule. */
function isLetterAnswerLine(children: InlineNode[], prefilled: ReadonlySet<number>): boolean {
	let letters = 0;
	for (const node of children) {
		if (isFormula(node) && trimFinalBlank(node.expression, prefilled).kind === 'letter') {
			letters++;
		} else if (node.type === 'text' && CONNECTOR.test(node.content)) {
			continue;
		} else if (node.type !== 'line-break') {
			return false;
		}
	}
	return letters > 0;
}

function trimInline(node: InlineNode, prefilled: ReadonlySet<number>): InlineNode {
	if (!isFormula(node)) return node;
	const trimmed = trimFinalBlank(node.expression, prefilled);
	return trimmed.kind === 'calculation' ? { ...node, expression: trimmed.expression } : node;
}

/** Paragraphe fait seulement de « ou », « et », ponctuation (entre deux blocs `$$x=?$$`). */
function isConnectorOnly(block: BlockNode): boolean {
	return (
		block.type === 'paragraph' &&
		block.children.every((node) => node.type === 'text' && CONNECTOR.test(node.content))
	);
}

/**
 * Énoncé du recto sans saisie : cases finales retirées (cf. en-tête). Seuls les paragraphes
 * et les blocs `$$…$$` de premier niveau sont touchés : listes, tableaux et blocs gardent
 * leurs cases. Un énoncé qui ne serait plus que vide est rendu tel quel.
 */
export function withoutFinalBlanks(
	doc: DocumentNode,
	prefilled: ReadonlySet<number>
): DocumentNode {
	const removed = new Set<number>();
	const kept = doc.children.map((block, index): BlockNode | null => {
		if (isFormula(block)) {
			const trimmed = trimFinalBlank(block.expression, prefilled);
			if (trimmed.kind === 'letter') {
				removed.add(index);
				return null;
			}
			return trimmed.kind === 'calculation' ? { ...block, expression: trimmed.expression } : block;
		}
		if (block.type === 'paragraph') {
			if (isLetterAnswerLine(block.children, prefilled)) {
				removed.add(index);
				return null;
			}
			return { ...block, children: block.children.map((node) => trimInline(node, prefilled)) };
		}
		return block;
	});
	// « et » / « ou » laissé seul entre deux lignes retirées
	const children = kept.filter(
		(block, index): block is BlockNode =>
			block !== null &&
			!(isConnectorOnly(block) && (removed.has(index - 1) || removed.has(index + 1)))
	);
	return children.length > 0 ? { ...doc, children } : doc;
}
