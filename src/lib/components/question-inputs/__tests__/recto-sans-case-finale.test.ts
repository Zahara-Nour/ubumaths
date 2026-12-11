/**
 * Recto d'une carte sans saisie (« En classe », flash-cards) : la case finale
 * d'une formule ne sert qu'à taper la réponse, on la retire.
 *
 * - `3+4=?` → `3+4` ;
 * - une ligne faite seulement de `lettre = ?` (reliées par « ou », « et ») disparaît ;
 * - une case au milieu d'une formule (`3+?=7`) reste : elle fait la question.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import type { BlockNode, DocumentNode } from '#lib/ubumark/index.ts';
import { withoutFinalBlanks } from '../recto-sans-case-finale.ts';

const NONE = new Set<number>();

function recto(markdown: string, prefilled: ReadonlySet<number> = NONE): DocumentNode {
	return withoutFinalBlanks(parseMarkdown(markdown), prefilled);
}

/** Formules du document, dans l'ordre (blocs et en ligne). */
function formulas(doc: DocumentNode): string[] {
	return doc.children.flatMap((block: BlockNode) => {
		if (block.type === 'math-block') return [block.expression];
		if (block.type === 'paragraph') {
			return block.children.flatMap((node) =>
				node.type === 'math-inline' ? [node.expression] : []
			);
		}
		return [];
	});
}

describe('withoutFinalBlanks', () => {
	it('« Résous cette équation » : la ligne x = ? disparaît, l’équation reste', () => {
		const doc = recto('Résous cette équation.\n\n$$6x=9$$\n\n$x=\\placeholder[0]{}$');
		expect(doc.children.map((block) => block.type)).toEqual(['paragraph', 'math-block']);
		expect(formulas(doc)).toEqual(['6x=9']);
	});

	it.each([
		['S = ?', '$S=\\placeholder[0]{}$'],
		['P = ? avec espaces', '$P = \\placeholder[0]{}$'],
		['u_n = ?', '$u_n=\\placeholder[0]{}$'],
		['x = ? ou x = ?', '$x=\\placeholder[0]{}$ ou $x=\\placeholder[1]{}$'],
		['x = ? et y = ?', '$x=\\placeholder[0]{}$ et $y=\\placeholder[1]{}$'],
		['x = ? ; x = ?', '$x=\\placeholder[0]{}$ ; $x=\\placeholder[1]{}$'],
		['$$x=?$$ en bloc', '$$x=\\placeholder[0]{}$$'],
		['deux blocs reliés par « et »', '$$x=\\placeholder[0]{}$$\n\net\n\n$$y=\\placeholder[1]{}$$']
	])('ligne seule « %s » : disparaît', (_label, line) => {
		const doc = recto(`Consigne.\n\n${line}`);
		expect(doc.children).toHaveLength(1);
	});

	it.each([
		['3+4=?', '$3+4=\\placeholder[0]{}$', '3+4'],
		['espaces fines', '$12\\times 3\\,=\\,\\placeholder[0]{}$', '12\\times 3'],
		['développement', '$(x+1)^2=\\placeholder[0]{}$', '(x+1)^2'],
		['f(2) = ?', '$f(2)=\\placeholder[0]{}$', 'f(2)'],
		['\\quad', '$3+4\\quad=\\quad\\placeholder[0]{}$', '3+4']
	])('calcul « %s » : la case finale est retirée', (_label, line, kept) => {
		expect(formulas(recto(`Calcule.\n\n${line}`))).toEqual([kept]);
	});

	it('calcul dans une phrase : seule la fin « = ? » part', () => {
		const doc = recto('Combien vaut $3+4=\\placeholder[0]{}$ ?');
		expect(formulas(doc)).toEqual(['3+4']);
	});

	it.each([
		['case au milieu', '$3+\\placeholder[0]{}=7$'],
		['fraction à compléter', '$\\frac{3}{4}=\\frac{\\placeholder[0]{}}{8}$'],
		['case suivie d’une unité', '$3\\,\\text{m}=\\placeholder[0]{}\\,\\text{cm}$'],
		['inégalité', '$x<\\placeholder[0]{}$'],
		['inégalité large écrite <=', '$x<=\\placeholder[0]{}$'],
		['affectation :=', '$x:=\\placeholder[0]{}$'],
		['\\ge=', '$x\\ge=\\placeholder[0]{}$'],
		['case seule', '$\\placeholder[0]{}$']
	])('%s : la formule reste telle quelle', (_label, line) => {
		const markdown = `Complète.\n\n${line}`;
		expect(recto(markdown)).toEqual(parseMarkdown(markdown));
	});

	it('case préremplie : la valeur est montrée, rien n’est retiré', () => {
		const markdown = 'Calcule.\n\n$3+4=\\placeholder[0]{}$\n\n$x=\\placeholder[1]{}$';
		expect(recto(markdown, new Set([0, 1]))).toEqual(parseMarkdown(markdown));
	});

	it('lettre = ? au milieu d’une phrase : gardée (sinon la phrase serait coupée)', () => {
		const markdown = 'On trouve $x=\\placeholder[0]{}$ après calcul.';
		expect(recto(markdown)).toEqual(parseMarkdown(markdown));
	});

	it('les autres cases gardent leur numéro', () => {
		const doc = recto(
			'Calcule.\n\n$3+4=\\placeholder[0]{}$\n\n$5+\\placeholder[1]{}=9$\n\n$x=\\placeholder[2]{}$'
		);
		expect(formulas(doc)).toEqual(['3+4', '5+\\placeholder[1]{}=9']);
	});

	it('énoncé réduit à la ligne x = ? : gardé (le recto ne reste pas vide)', () => {
		const markdown = '$x=\\placeholder[0]{}$';
		expect(recto(markdown)).toEqual(parseMarkdown(markdown));
	});

	it('expression nommée : laissée à son propre rendu', () => {
		const markdown = 'Développe.\n\n$expression1$';
		expect(recto(markdown)).toEqual(parseMarkdown(markdown));
	});
});
