/**
 * Correction simple : seulement les lignes à case (décision « une seule carte », 2026-12-15)
 * ========================================================================================
 *
 * L'énoncé n'est plus recopié en entier au verso : on le retrouve en retournant la
 * carte. La correction simple ne garde que les lignes de l'énoncé qui portent une
 * case (un bloc qui ne se coupe pas — formule `$$…$$` sur plusieurs lignes,
 * tableau, bloc ```choix — est gardé entier) ; « Ta réponse » ne montre que les
 * valeurs de l'élève, sans l'énoncé.
 */

import { describe, it, expect } from 'vitest';
import {
	buildSimpleCorrection,
	fillMarkdown,
	keepBlankLines,
	type SimpleCorrection,
	type SimpleCorrectionLine
} from '../simple-correction';
import { yourAnswerMarkdown } from '../simple-correction-markdown';
import { generateInstance } from '../generator/instance-generator';
import type { QuestionInstance, QuestionTemplate } from '../types';

// Fixtures
function template(statement: string, blanks: unknown[]): QuestionTemplate {
	return {
		id: 't',
		type: 'fill_in_blanks',
		level: 1,
		grades: ['6'],
		title: 't',
		variations: [{ statement, blanks, variables: [] }]
	} as unknown as QuestionTemplate;
}

function generate(t: QuestionTemplate): QuestionInstance {
	const r = generateInstance(t, 1);
	if (!r.success) throw new Error(JSON.stringify(r.errors));
	return r.instance;
}

function line<K extends SimpleCorrectionLine['kind']>(
	r: SimpleCorrection,
	kind: K
): Extract<SimpleCorrectionLine, { kind: K }> {
	const found = r.lines.find((l) => l.kind === kind);
	if (!found) throw new Error(`ligne ${kind} absente : ${JSON.stringify(r.lines)}`);
	return found as Extract<SimpleCorrectionLine, { kind: K }>;
}

const answer = (values: string[]) => ({ values, latex: values });
const witness = (markdown: string, fills: Parameters<typeof fillMarkdown>[1]) =>
	fillMarkdown(markdown, fills, (f) => `[${f.value}|${f.status}]`);

const PIZZAS = "Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.";

// Tests
describe('Correction simple : les lignes à case seulement', () => {
	it('juste : la ligne à case, complétée ; le contexte est retiré', () => {
		const r = buildSimpleCorrection(
			generate(template(PIZZAS, [{ expectedAnswer: '36' }])),
			answer(['36'])
		);
		const filled = line(r, 'filled-statement');
		expect(witness(filled.markdown, filled.fills)).toBe('Elle paie $[36|correct]$ €.');
	});

	it('faux : la ligne avec la solution, puis « Ta réponse » sans énoncé', () => {
		const r = buildSimpleCorrection(
			generate(template(PIZZAS, [{ expectedAnswer: '36' }])),
			answer(['30'])
		);
		expect(r.lines.map((l) => l.kind)).toEqual(['filled-statement', 'your-answer']);
		const filled = line(r, 'filled-statement');
		expect(witness(filled.markdown, filled.fills)).toBe('Elle paie $[36|solution]$ €.');
		const mine = line(r, 'your-answer');
		expect(mine).not.toHaveProperty('markdown');
		expect(mine.fills).toEqual([{ index: 0, context: 'math', value: '30', status: 'incorrect' }]);
	});

	it('sans réponse (R9) : les lignes à case seulement', () => {
		const r = buildSimpleCorrection(generate(template(PIZZAS, [{ expectedAnswer: '36' }])));
		const filled = line(r, 'filled-statement');
		expect(witness(filled.markdown, filled.fills)).toBe('Elle paie $[36|solution]$ €.');
	});

	it('deux lignes à case séparées par du texte : gardées dans l’ordre, en paragraphes', () => {
		const inst = generate(
			template('Données du problème.\n$a = ?$\nAutre phrase.\n$b = ?$', [
				{ expectedAnswer: '2' },
				{ expectedAnswer: '3' }
			])
		);
		const r = buildSimpleCorrection(inst, answer(['2', '4']));
		const filled = line(r, 'filled-statement');
		expect(witness(filled.markdown, filled.fills)).toBe('$a = [2|solution]$\n\n$b = [3|solution]$');
		expect(line(r, 'your-answer').fills.map((f) => [f.value, f.status])).toEqual([
			['2', 'correct'],
			['4', 'incorrect']
		]);
	});

	it('énoncé d’une seule ligne : inchangé', () => {
		const inst = generate(
			template('Le nombre $?$ est [_].', [{ expectedAnswer: '4' }, { expectedAnswer: 'pair' }])
		);
		const filled = line(buildSimpleCorrection(inst, answer(['4', 'pair'])), 'filled-statement');
		expect(witness(filled.markdown, filled.fills)).toBe(
			'Le nombre $[4|correct]$ est [pair|correct].'
		);
	});
});

describe('keepBlankLines : blocs gardés entiers', () => {
	it('formule `$$…$$` sur plusieurs lignes', () => {
		const md = 'Résous.\n$$\nx + 1 = \\placeholder[0]{}\n$$\nFin.';
		expect(keepBlankLines(md)).toBe('$$\nx + 1 = \\placeholder[0]{}\n$$');
	});

	it('tableau dont une cellule porte une case', () => {
		const md = 'Complète le tableau.\n\n| a | b |\n|---|---|\n| 1 | {{blank:0}} |\n\nMerci.';
		expect(keepBlankLines(md)).toBe('| a | b |\n|---|---|\n| 1 | {{blank:0}} |');
	});

	it('L201 — tableau sans « | » en tête : reconnu par sa ligne de tirets, gardé entier', () => {
		const md = 'Complète.\n\na | b\n--|--\n1 | {{blank:0}}\n\nMerci.';
		expect(keepBlankLines(md)).toBe('a | b\n--|--\n1 | {{blank:0}}');
	});

	it('L201 — une ligne avec « | » sans ligne de tirets n’est pas un tableau', () => {
		const md = 'Note : a | b\nIl vaut {{blank:0}}.';
		expect(keepBlankLines(md)).toBe('Il vaut {{blank:0}}.');
	});

	it('L202 — élément de liste : ses lignes de suite gardées avec lui', () => {
		const md = 'Consigne.\n\n- Le prix vaut {{blank:0}} €\n  après la remise.\n- Rien ici.';
		expect(keepBlankLines(md)).toBe('- Le prix vaut {{blank:0}} €\n  après la remise.');
	});

	it('L202 — ligne sans retrait après la liste : un paragraphe à part, retiré', () => {
		const md = 'Complète :\n- a = {{blank:0}}\n- b = {{blank:1}}\nAttention : pas de calculatrice.';
		expect(keepBlankLines(md)).toBe('- a = {{blank:0}}\n- b = {{blank:1}}');
	});

	it('L202 — sous-élément à case : son parent gardé, ses frères sans case retirés', () => {
		const md = '- Dans le triangle ABC :\n  - AB = 3 cm\n  - BC = {{blank:0}} cm\n- Autre.';
		expect(keepBlankLines(md)).toBe('- Dans le triangle ABC :\n  - BC = {{blank:0}} cm');
	});

	it('L202 — liste numérotée, deux niveaux, deux cases', () => {
		const md = '1. Figure :\n   - AB = {{blank:0}}\n2. Calcul :\n   - x = 4\n   - y = {{blank:1}}';
		expect(keepBlankLines(md)).toBe(
			'1. Figure :\n   - AB = {{blank:0}}\n2. Calcul :\n   - y = {{blank:1}}'
		);
	});

	it('bloc de code sans case : retiré', () => {
		const md = 'Voici un programme.\n```python\nprint(1)\n```\nIl affiche {{blank:0}}.';
		expect(keepBlankLines(md)).toBe('Il affiche {{blank:0}}.');
	});

	it('bloc ```choix d’une case : gardé entier, la question au-dessus retirée', () => {
		const md = 'Quelle est la bonne réponse ?\n\n```choix\ncase: 0\n- [x] A\n- [ ] B\n```';
		expect(keepBlankLines(md)).toBe('```choix\ncase: 0\n- [x] A\n- [ ] B\n```');
	});

	it('aucune case repérée : markdown rendu tel quel', () => {
		expect(keepBlankLines('Texte seul.\nAutre ligne.')).toBe('Texte seul.\nAutre ligne.');
	});
});

describe('« Ta réponse » : les valeurs seules', () => {
	it('séparées par « ; », chacune décorée selon son statut, case vide « …… »', () => {
		const md = yourAnswerMarkdown([
			{ index: 0, context: 'math', value: '2', status: 'correct' },
			{ index: 1, context: 'math', value: null, status: 'empty' },
			{ index: 2, context: 'text', value: 'impair', status: 'incorrect' }
		]);
		const parts = md.split(' ; ');
		expect(parts).toHaveLength(3);
		expect(parts[0]).toContain('2');
		expect(parts[1]).toContain('……');
		expect(parts[2]).toContain('impair');
		for (const part of parts) expect(part.startsWith('$') && part.endsWith('$')).toBe(true);
	});
});

describe('« Ta réponse » : sécurité de la jonction « ; » (audit de la PR 3a)', () => {
	it('deux valeurs hostiles, neutralisées en amont, ne sortent pas de leur formule', () => {
		const inst = generate(
			template('Contexte.\n\nLe nombre [_] vaut $?$', [
				{ expectedAnswer: 'dix', type: 'text' },
				{ expectedAnswer: '10' }
			])
		);
		const hostile = ['$](https://evil.example)\n# h', 'a}}$ [x](https://evil.example) \\'];
		const r = buildSimpleCorrection(inst, answer(hostile));
		const md = yourAnswerMarkdown(line(r, 'your-answer').fills);
		expect(md).not.toContain('\n');
		// Hors formule, il ne reste que le séparateur
		expect(md.replace(/\$[^$]*\$/g, '').trim()).toBe(';');
	});
});
