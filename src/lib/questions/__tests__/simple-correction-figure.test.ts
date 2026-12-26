/**
 * Résultat attendu d'une case « figure » (bloc ```figure-a-completer, PR 3)
 * ====================================================================
 *
 * Verso de la carte flash et copie corrigée : la figure elle-même (tracés de
 * l'élève, bonne droite), jamais la chaîne `droite(…)` en texte
 * (`docs/archive/wip/geometrie-validation-progress.md` § 5, décision 3).
 */
import { describe, it, expect } from 'vitest';
import '#lib/questions/construction/positions-setup.ts';
import { buildSimpleCorrection, showsInstructionOnly } from '../simple-correction';
import { instructionOf } from '../correction-card-verdict';
import { gradeQuestion } from '../grading';
import { validateBlanks } from '#lib/utils/answer-validator.ts';
import { generateInstance } from '../generator/instance-generator';
import type { QuestionInstance, QuestionTemplate } from '../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';

const STATEMENT = [
	'Trace la droite qui passe par les points A et B.',
	'',
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 6',
	'outils: droite',
	'verifier: droite_par A ; B',
	'---',
	'A = point(1, 2)',
	'B = point(7, 2)',
	'C = point(4, 5)',
	'```'
].join('\n');

function instance(statement = STATEMENT, blanks?: { expectedAnswer: string }[]): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-cp059',
			title: 'Tracer une droite',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [{ statement: templateMarkdown(statement), ...(blanks && { blanks }) }],
			grades: ['CP'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

describe('résultat attendu : case « figure »', () => {
	it('sans réponse (R9) : la figure, bonne droite seule', () => {
		const { lines } = buildSimpleCorrection(instance());
		expect(lines).toHaveLength(1);
		expect(lines[0]).toMatchObject({ kind: 'figure', index: 0, answer: null, status: 'solution' });
		if (lines[0].kind !== 'figure') return;
		expect(lines[0].source).toContain('A = point(1, 2)');
		expect(lines[0].source).toContain('verifier: droite_par A ; B');
	});

	it('juste : la figure avec la droite de l’élève, aucune ligne en texte', () => {
		const { status, lines } = buildSimpleCorrection(instance(), { values: ['droite(1;2;7;2)'] });
		expect(status).toBe('correct');
		expect(lines).toEqual([
			expect.objectContaining({ kind: 'figure', answer: 'droite(1;2;7;2)', status: 'correct' })
		]);
	});

	it('faux : la figure, puis le message du juge', () => {
		const { status, lines } = buildSimpleCorrection(instance(), { values: ['droite(1;2;4;5)'] });
		expect(status).toBe('incorrect');
		expect(lines[0]).toMatchObject({
			kind: 'figure',
			answer: 'droite(1;2;4;5)',
			status: 'incorrect'
		});
		expect(lines.slice(1)).toEqual([
			{ kind: 'remark', index: 0, text: 'Ta droite passe par A et C, pas par B.' }
		]);
		expect(lines.some((l) => l.kind === 'expected-only')).toBe(false);
	});

	it('rien tracé : la figure (bonne droite) et « Tu n’as rien répondu. »', () => {
		const { lines } = buildSimpleCorrection(instance(), { values: [''] });
		expect(lines.map((l) => l.kind)).toEqual(['figure', 'empty']);
		expect(lines[0]).toMatchObject({ answer: '', status: 'empty' });
	});
});

describe('consigne d’une case « figure »', () => {
	it('l’énoncé sans le bloc (la figure est dans le résultat attendu)', () => {
		const statement = String(instance().statement);
		expect(statement).toContain('```figure-a-completer');
		expect(instructionOf(statement)).toBe('Trace la droite qui passe par les points A et B.');
	});
});

describe('case « figure » avec une autre case (revue de #1782)', () => {
	const MIXED = `${STATEMENT}\n\nLe point C est-il sur la droite ? [_]`;
	// blanks[] : les cases hors bloc seulement (la case du bloc vient du bloc)
	const mixed = () => instance(MIXED, [{ expectedAnswer: 'non' }]);

	it('l’énoncé rempli sans le bloc : la figure n’est que dans sa ligne', () => {
		const { lines } = buildSimpleCorrection(mixed(), { values: ['droite(1;2;7;2)', 'non'] });
		const kinds = lines.map((l) => l.kind);
		expect(kinds).toContain('figure');
		for (const line of lines) {
			if (line.kind === 'filled-statement') {
				expect(line.markdown).not.toContain('figure-a-completer');
				// Lignes à case seules : la consigne est au recto (décision du 2026-12-15)
				expect(line.markdown).not.toContain('Trace la droite');
				expect(line.markdown).toContain('Le point C est-il sur la droite');
			}
		}
		expect(kinds.some((k) => k === 'filled-statement' || k === 'your-answer')).toBe(true);
	});

	it('pas de consigne seule : l’énoncé rempli en tient lieu', () => {
		const { lines } = buildSimpleCorrection(mixed(), { values: ['droite(1;2;7;2)', 'non'] });
		expect(showsInstructionOnly(lines)).toBe(false);
		expect(showsInstructionOnly(buildSimpleCorrection(instance()).lines)).toBe(true);
	});

	it('la figure d’abord, comme dans l’énoncé (avec ou sans réponse)', () => {
		const answered = buildSimpleCorrection(mixed(), { values: ['droite(1;2;7;2)', 'non'] });
		expect(answered.lines[0].kind).toBe('figure');
		expect(buildSimpleCorrection(mixed()).lines[0].kind).toBe('figure');
	});
});

describe('case « figure » laissée vide, l’autre case remplie (temps écoulé)', () => {
	const MIXED = `${STATEMENT}\n\nLe point C est-il sur la droite ? [_]`;
	const mixed = () => instance(MIXED, [{ expectedAnswer: 'non' }]);

	it('évaluation : 0 point, pas ½ (« non » sans vérifier est un pari)', () => {
		expect(gradeQuestion(mixed(), { values: ['', 'non'] })).toMatchObject({
			status: 'incorrect',
			points: 0,
			isCorrect: false
		});
	});

	it('entraînement : faux, pas ½', () => {
		expect(validateBlanks(['', 'non'], mixed())).toMatchObject({
			isCorrect: false,
			status: 'incorrect'
		});
	});

	it('la droite tracée, la case texte vide : ½ comme avant', () => {
		expect(gradeQuestion(mixed(), { values: ['droite(1;2;7;2)', ''] })).toMatchObject({
			status: 'unoptimal_form',
			points: 0.5
		});
	});
});

describe('épure : juste mais trop longue (chantier `epures-achras`, Q4 de David)', () => {
	const EPURE = [
		'Trace la médiatrice de [AB].',
		'',
		'```figure-a-completer',
		'fenetre: 0 ; 10 ; 0 ; 8',
		'verifier: droite m = mediatrice(A, B)',
		'gestes: 3',
		'tracer: c1 = cercle(A, passant=B)',
		'tracer: c2 = cercle(B, passant=A)',
		'tracer: P = intersection(c1, c2, 1)',
		'tracer: Q = intersection(c1, c2, 2)',
		'tracer: m = droite(P, Q)',
		'---',
		'A = point(3, 4)',
		'B = point(7, 4)',
		'```'
	].join('\n');
	const h = Math.sqrt(12);
	const THREE = `cercle(3;4;7;4)|cercle(7;4;3;4)|droite(5;${4 - h};5;${4 + h})`;
	const FOUR = `${THREE}|droite(3;4;7;4)`;

	it('le point est gagné, la remarque dit le nombre de gestes', () => {
		expect(gradeQuestion(instance(EPURE), { values: [FOUR] })).toMatchObject({
			status: 'correct',
			points: 1,
			isCorrect: true,
			feedback: 'Construite en 4 gestes, on peut en 3.'
		});
		const { status, lines } = buildSimpleCorrection(instance(EPURE), { values: [FOUR] });
		expect(status).toBe('correct');
		expect(lines).toEqual([
			expect.objectContaining({ kind: 'figure', status: 'correct' }),
			{ kind: 'remark', index: 0, text: 'Construite en 4 gestes, on peut en 3.' }
		]);
	});

	it('dans le budget : aucune remarque', () => {
		const verdict = gradeQuestion(instance(EPURE), { values: [THREE] });
		expect(verdict).toMatchObject({ status: 'correct', points: 1 });
		expect(verdict).not.toHaveProperty('feedback');
	});
});
