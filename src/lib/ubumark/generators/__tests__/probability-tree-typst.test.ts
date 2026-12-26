/**
 * Arbre pondéré dans le PDF (2026-09-25)
 *
 * Constats en préparant les fiches de probabilités (compilateur de prod) :
 * - une probabilité décimale `0.3` s'affichait `0″,″3` : la virgule préparée par
 *   l'arbre (`0","3`) repassait par le convertisseur, qui changeait les guillemets
 *   en primes doubles ;
 * - une issue en bout de branche (`P(A∩B)=0,24`), centrée sur son point, débordait
 *   à gauche sur l'étiquette de l'évènement ;
 * - un arbre de Bernoulli à 3 épreuves, placé sous une sous-question d'un corrigé,
 *   débordait de sa colonne sur la colonne voisine.
 */
import { describe, it, expect } from 'vitest';
import { parseProbabilityTree } from '../../parser/probability-tree-parser';
import { generateProbabilityTreeTypst } from '../probability-tree-typst';

function typst(block: string): string {
	const lines = ['```probtree', ...block.trim().split('\n'), '```'];
	const { node } = parseProbabilityTree(lines, 0, lines.length - 1);
	if (!node) throw new Error('arbre non analysé');
	return generateProbabilityTreeTypst(node);
}

const ARBRE = `root: Ω
outcomes: true

$A$:0.3
  $B$:0.8, $P(A\\cap B)=0.24$
  $\\overline{B}$:0.2
$\\overline{A}$:0.7
  $B$:0.5
  $\\overline{B}$:0.5`;

describe('arbre pondéré — PDF', () => {
	it('probabilités décimales avec une vraie virgule, sans prime', () => {
		const code = typst(ARBRE);
		expect(code).toContain('0","3');
		expect(code).toContain('0","24');
		expect(code).not.toContain('prime');
	});

	it('issue ancrée à gauche (ne déborde pas sur l’étiquette)', () => {
		const code = typst(ARBRE);
		const issue = code.split('\n').find((l) => l.includes('sect'));
		expect(issue).toContain('anchor: "west"');
	});

	it('arbre réduit à la largeur disponible, jamais agrandi', () => {
		const code = typst(ARBRE);
		expect(code).toContain('#layout(size => {');
		expect(code).toContain('let tree = cetz.canvas({');
		expect(code).toContain('calc.min(1, size.width / measure(tree).width)');
		expect(code).toContain('reflow: true');
	});
});

describe('arbre pondéré — PDF, étiquettes indicées (2026-11-05)', () => {
	it('G_1 : G indice 1', () => {
		const code = typst(`G_1:0.4\nG_2:0.6`);
		expect(code).toContain('$G_1$');
		expect(code).toContain('$G_2$');
	});
});

describe('arbre pondéré — PDF, mots (2026-11-05)', () => {
	it('mot seul ou indicé : en texte droit, pas en lettres italiques espacées', () => {
		const code = typst(`Pile:0.5\nMalade_1:0.5`);
		expect(code).not.toContain('P i l e');
		expect(code).toContain('"Pile"');
		expect(code).toContain('"Malade"_1');
	});
});

describe('arbre pondéré — PDF, place des étiquettes (V416)', () => {
	const code = typst(`Gauche:0.5\n  Rouge:0.999999\n  Vert:0.000001\nDroite:0.5`);

	it('largeur réservée mesurée sur toutes les étiquettes, 0,8 au moins', () => {
		const nodes = code.split('\n').find((l) => l.startsWith('let events = '));
		for (const label of ['Gauche', 'Droite', 'Rouge', 'Vert']) expect(nodes).toContain(label);
		expect(code).toContain('let label-width = calc.max(0.8, widest(events) + 0.3)');
	});

	it('longueur des branches mesurée sur les probabilités, 2,2 au moins', () => {
		const probabilities = code.split('\n').find((l) => l.startsWith('let probabilities = '));
		expect(probabilities).toContain('0","999999');
		expect(code).toContain('let branch-length = calc.max(2.2, 2 * widest(probabilities))');
	});

	it('une seule étiquette et une seule probabilité : listes Typst valides (virgule finale)', () => {
		const single = typst('A:1');
		expect(single).toContain('let events = ($A$,)');
		expect(single).toMatch(/let probabilities = \(.*,\)/);
	});
});
