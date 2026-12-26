/**
 * Résultat attendu d'un tableau de signes à compléter (```variation à `?`)
 * ========================================================================
 *
 * Chantier `docs/archive/wip/tableau-signes-progress.md`, PR 4 : le corrigé montre le
 * TABLEAU lui-même, chaque cellule cachée avec la réponse de l'élève et son
 * statut, la bonne valeur dans la cellule fausse (phase 0, point 5) — jamais une
 * ligne « Réponse attendue » par case.
 */
import { describe, it, expect } from 'vitest';
import {
	buildSimpleCorrection,
	showsInstructionOnly,
	type SimpleCorrectionLine
} from '../simple-correction';
import { instructionOf } from '../correction-card-verdict';
import { generateInstance } from '../generator/instance-generator';
import type { QuestionInstance, QuestionTemplate } from '../types';
import { templateMarkdown, type ResolvedMarkdown } from '#lib/ubumark/index.ts';

const TABLEAU = [
	'```variation',
	'variable: x',
	'domain: -inf, ?-3, 2, +inf',
	'',
	'sign: (x+3)(x-2)',
	'  -inf,-3: ?+',
	'  -3: ?z',
	'  -3,2: -',
	'  2: z',
	'  2,+inf: ?+',
	'```'
];
const SEUL = ['Complète le tableau de signes de $(x+3)(x-2)$.', '', ...TABLEAU].join('\n');
const JUSTE = ['-3', '+', 'z', '+'];

function instance(statement: string, blanks?: { expectedAnswer: string }[]): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-tableau-signes',
			title: 'Tableau de signes',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [{ statement: templateMarkdown(statement), ...(blanks && { blanks }) }],
			grades: ['2'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

type SignTableLine = Extract<SimpleCorrectionLine, { kind: 'sign-table' }>;

function signTable(lines: readonly SimpleCorrectionLine[]): SignTableLine {
	const found = lines.filter((l): l is SignTableLine => l.kind === 'sign-table');
	expect(found).toHaveLength(1);
	return found[0];
}

describe('résultat attendu : tableau de signes à compléter', () => {
	it('sans réponse (R9) : le tableau, cellules remplies des solutions, aucune ligne par case', () => {
		const { lines } = buildSimpleCorrection(instance(SEUL));
		expect(lines.map((l) => l.kind)).toEqual(['sign-table']);
		const line = signTable(lines);
		expect(line).toMatchObject({ index: 0, status: 'solution' });
		// Texte du bloc sans `case:` : la cellule cachée reste cachée (`?`), remplie au rendu
		expect(line.source).not.toContain('case:');
		expect(line.source).toContain('domain: -inf, ?-3, 2, +inf');
		expect(line.cells).toEqual([
			{ index: 0, cellule: 'valeur', expected: '-3', student: null, status: 'solution' },
			{ index: 1, cellule: 'signe', expected: '+', student: null, status: 'solution' },
			{ index: 2, cellule: 'marque', expected: 'z', student: null, status: 'solution' },
			{ index: 3, cellule: 'signe', expected: '+', student: null, status: 'solution' }
		]);
	});

	it('consigne seule au-dessus : la phrase, sans le tableau (il est dans la ligne)', () => {
		const inst = instance(SEUL);
		expect(showsInstructionOnly(buildSimpleCorrection(inst).lines)).toBe(true);
		const instruction = instructionOf(String(inst.statement));
		expect(instruction).toMatch(/^Complète le tableau de signes de \$.+\$\.$/);
		expect(instruction).not.toContain('variation');
	});

	it('tout juste : chaque cellule juste, le tableau juste', () => {
		const { status, lines } = buildSimpleCorrection(instance(SEUL), { values: JUSTE });
		expect(status).toBe('correct');
		expect(lines.map((l) => l.kind)).toEqual(['sign-table']);
		const line = signTable(lines);
		expect(line.status).toBe('correct');
		expect(line.cells.map((c) => [c.student, c.status])).toEqual([
			['-3', 'correct'],
			['+', 'correct'],
			['z', 'correct'],
			['+', 'correct']
		]);
	});

	it('un signe faux : la cellule fausse, sa bonne valeur gardée, le tableau faux', () => {
		const { status, lines } = buildSimpleCorrection(instance(SEUL), {
			values: ['-3', '-', 'z', '+']
		});
		expect(status).toBe('incorrect');
		const line = signTable(lines);
		expect(line.status).toBe('incorrect');
		expect(line.cells[1]).toEqual({
			index: 1,
			cellule: 'signe',
			expected: '+',
			student: '-',
			status: 'incorrect'
		});
		expect(line.cells.filter((c) => c.status === 'correct')).toHaveLength(3);
	});

	it('« 0 » pour la marque zéro et « − » pour moins : ramenés au jeton', () => {
		const { lines } = buildSimpleCorrection(instance(SEUL), { values: ['-3', '+', '0', '+'] });
		expect(signTable(lines).cells[2]).toMatchObject({ student: 'z', status: 'correct' });
		const minus = buildSimpleCorrection(instance(SEUL), { values: ['-3', '−', 'z', '+'] });
		expect(signTable(minus.lines).cells[1]).toMatchObject({ student: '-', status: 'incorrect' });
	});

	it('une cellule vide : statut vide, sans réponse ; tout vide : « rien rempli »', () => {
		const partial = buildSimpleCorrection(instance(SEUL), { values: ['-3', '', 'z', '+'] });
		expect(signTable(partial.lines).cells[1]).toMatchObject({ student: null, status: 'empty' });
		expect(partial.lines.some((l) => l.kind === 'empty')).toBe(false);

		const none = buildSimpleCorrection(instance(SEUL), { values: ['', '', '', ''] });
		expect(none.lines.map((l) => l.kind)).toEqual(['sign-table', 'empty']);
		// Comme une case à construire vide : le tableau juste, sans verdict « faux »
		expect(signTable(none.lines).status).toBe('solution');
		expect(none.lines[1]).toEqual({ kind: 'empty', text: "Tu n'as rien rempli dans le tableau." });
	});

	it('réponse d’élève inattendue dans une case signe : texte échappé, jamais du markdown', () => {
		const { lines } = buildSimpleCorrection(instance(SEUL), {
			values: ['-3', '<b>x</b>', 'z', '+']
		});
		const cell = signTable(lines).cells[1];
		expect(cell.status).toBe('incorrect');
		expect(cell.student).not.toContain('<b>');
	});

	it('valeur de x juste en valeur, forme à améliorer : le tableau aussi', () => {
		const { lines } = buildSimpleCorrection(instance(SEUL), {
			values: ['-\\frac{6}{2}', '+', 'z', '+']
		});
		const line = signTable(lines);
		expect(line.cells[0]).toMatchObject({ student: '-\\frac{6}{2}', status: 'unoptimal' });
		expect(line.status).toBe('unoptimal');
		// La remarque de forme de la case suit le tableau
		const remarks = lines.filter((l) => l.kind === 'remark');
		expect(remarks.length).toBeGreaterThan(0);
		expect(remarks.every((r) => r.kind === 'remark' && r.index === 0)).toBe(true);
		expect(lines[0].kind).toBe('sign-table');
	});

	it('avec une autre case dans l’énoncé : énoncé rempli SANS le tableau, puis le tableau', () => {
		const statement = ['Résous $(x+3)(x-2) = 0$ : $x_1 = ?$.', '', ...TABLEAU].join('\n');
		const inst = instance(statement, [{ expectedAnswer: '-3' }]);
		const { lines } = buildSimpleCorrection(inst, { values: ['-3', '-3', '+', 'z', '+'] });
		expect(lines.map((l) => l.kind)).toEqual(['filled-statement', 'sign-table']);
		const filled = lines[0];
		if (filled.kind !== 'filled-statement') return;
		expect(filled.markdown).not.toContain('```variation');
		expect(signTable(lines).index).toBe(1);
		expect(signTable(lines).cells.map((c) => c.index)).toEqual([1, 2, 3, 4]);
	});

	it('énoncé masqué (évaluation notée) : les solutions viennent des cases, pas du bloc', () => {
		const inst = instance(SEUL);
		const masked = {
			...inst,
			statement: String(inst.statement)
				.replace('?-3', '??1')
				.replaceAll('-inf,-3', '-inf,??1')
				.replace('  -3: ?z', '  ??1: ?')
				.replace('-3,2', '??1,2')
				.replaceAll(': ?+', ': ?') as ResolvedMarkdown
		};
		const line = signTable(buildSimpleCorrection(masked).lines);
		expect(line.cells.map((c) => c.expected)).toEqual(JUSTE);
	});

	it('case APRÈS le tableau : le tableau, puis « En déduire » ; la phrase sans case retirée', () => {
		const statement = [
			'Complète le tableau de signes de $(x+3)(x-2)$.',
			'',
			...TABLEAU,
			'',
			'En déduire le nombre de solutions de $(x+3)(x-2) = 0$ : $?$'
		].join('\n');
		const inst = instance(statement, [{ expectedAnswer: '2' }]);
		const result = buildSimpleCorrection(inst, { values: ['-3', '+', 'z', '+', '3'] });
		// La phrase sans case (« Complète le tableau… ») est retirée : l'énoncé est au
		// recto de la carte (décision « une seule carte », 2026-12-15)
		expect(result.lines.map((l) => l.kind)).toEqual([
			'sign-table',
			'filled-statement',
			'your-answer'
		]);
		const after = result.lines[1];
		if (after.kind !== 'filled-statement') return;
		expect(after.markdown).toMatch(/^En déduire/);
		expect(after.contextRemoved).toBe(true);
		expect(after.fills.map((f) => f.index)).toEqual([4]);
		expect(signTable(result.lines).cells.map((c) => c.index)).toEqual([0, 1, 2, 3]);
		// Sans réponse (R9) : le même ordre
		expect(buildSimpleCorrection(inst).lines.map((l) => l.kind)).toEqual([
			'sign-table',
			'filled-statement'
		]);
	});

	it('deux tableaux et une case entre eux : chacun à sa place, ses cases à lui', () => {
		const statement = [...TABLEAU, '', 'Combien de racines ? $?$', '', ...TABLEAU].join('\n');
		const inst = instance(statement, [{ expectedAnswer: '2' }]);
		const { lines } = buildSimpleCorrection(inst, {
			values: ['-3', '+', 'z', '+', '2', '-3', '+', 'z', '-']
		});
		// La case du milieu est juste : son morceau seul, sans « Ta réponse »
		expect(lines.map((l) => l.kind)).toEqual(['sign-table', 'filled-statement', 'sign-table']);
		const tables = lines.filter((l): l is SignTableLine => l.kind === 'sign-table');
		expect(tables.map((t) => [t.index, t.status])).toEqual([
			[0, 'correct'],
			[5, 'incorrect']
		]);
		expect(tables[1].cells.map((c) => c.index)).toEqual([5, 6, 7, 8]);
	});
});
