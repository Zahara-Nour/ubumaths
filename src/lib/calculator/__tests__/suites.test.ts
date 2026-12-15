/**
 * K10a du chantier calculatrice (§ « K10 — phase 0 », validée par David le
 * 2026-12-06) : l'application Suites — définir u, v, w (Q-K10-7 (a)), le
 * tableau des termes (K10-N3) et le nuage (K10-N4).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import {
	cloudsOf,
	cloudViewport,
	defineSequence,
	definitionLatex,
	draftOf,
	emptyDraft,
	nextSequenceName,
	runSequenceTable,
	runSum,
	runThreshold,
	sequencesOf,
	withFirstTerm,
	type SequenceDraft
} from '../suites';
import type { TableOutcome } from '../tableau';

const engine = createCalculsEngine();

function settings(memory: NameMemory, replace = false) {
	return { engine, memory, angleUnit: 'rad' as const, preset: 'lycee' as const, replace };
}

function draft(patch: Partial<SequenceDraft>): SequenceDraft {
	return { ...emptyDraft('u'), ...patch };
}

/** Le tableau en lignes lisibles : `n | u(n) | v(n)`. */
function rowsOf(table: TableOutcome): string[] {
	if (table.kind !== 'table') return [table.kind === 'refusal' ? table.message : 'vide'];
	return table.rows.map((row) =>
		[
			row.x,
			...row.images.map((image) =>
				image.kind === 'missing'
					? `— ${image.reason}`
					: [image.exact, image.approx === undefined ? '' : `${image.relation} ${image.approx}`]
							.join(' ')
							.trim()
			)
		].join(' | ')
	);
}

describe('K10-N1 — définir une suite', () => {
	it('la ligne de Calculs d’une récurrence et d’une formule', () => {
		expect(definitionLatex(draft({ formula: '0{,}5u\\left(n\\right)+3', firstTerm: '3' }))).toBe(
			'u\\left(n+1\\right)=0{,}5u\\left(n\\right)+3\\text{ avec }u\\left(0\\right)=3'
		);
		expect(
			definitionLatex(draft({ name: 'v', mode: 'explicit', formula: '2n+1', firstTerm: '9' }))
		).toBe('v\\left(n\\right)=2n+1');
		expect(definitionLatex(draft({ firstIndex: 1, formula: 'u(n)+2', firstTerm: '5' }))).toBe(
			'u\\left(n+1\\right)=u(n)+2\\text{ avec }u\\left(1\\right)=5'
		);
	});

	it('rangée par Calculs : elle sert à u(5) dans Calculs, et la liste la montre', () => {
		const memory = createNameMemory();
		const defined = defineSequence(
			draft({ formula: '0{,}5u\\left(n\\right)+3', firstTerm: '3' }),
			settings(memory)
		);
		expect(defined).toEqual({ kind: 'stored' });
		expect(sequencesOf(memory)).toEqual([
			{
				name: 'u',
				latex: 'u\\left(n+1\\right) = 0{,}5 u\\left( n \\right) + 3\\ ;\\ u\\left(0\\right) = 3',
				mode: 'recurrence',
				firstIndex: 0
			}
		]);
		const line = runCalculsLine('u(5)', {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null
		});
		expect(line).toMatchObject({ kind: 'answer', approx: '5{,}90625' });
	});

	it('une suite de Calculs est dans la liste, et se modifie avec ses cases', () => {
		const memory = createNameMemory();
		runCalculsLine('v(n)=2n+1', { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
		runCalculsLine('w(n+1)=\\frac{w(n)}{2}\\text{ avec }w(1)=8', {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null
		});
		expect(draftOf(memory, 'v')).toEqual({
			name: 'v',
			mode: 'explicit',
			firstIndex: 0,
			formula: '2 n + 1',
			firstTerm: ''
		});
		expect(draftOf(memory, 'w')).toEqual({
			name: 'w',
			mode: 'recurrence',
			firstIndex: 1,
			formula: '\\dfrac{w\\left( n \\right)}{2}',
			firstTerm: '8'
		});
		// Les cases relues, la ligne remise : la même suite, rien à demander
		const again = draftOf(memory, 'w');
		expect(again === null ? null : defineSequence(again, settings(memory))).toEqual({
			kind: 'stored'
		});
		expect(draftOf(memory, 'f')).toBeNull();
	});

	it('décision 32 : modifier u demande, puis « Remplacer u »', () => {
		const memory = createNameMemory();
		defineSequence(draft({ formula: '2u\\left(n\\right)', firstTerm: '1' }), settings(memory));
		const changed = draft({ formula: '3u\\left(n\\right)', firstTerm: '1' });
		expect(defineSequence(changed, settings(memory))).toMatchObject({
			kind: 'confirm',
			name: 'u'
		});
		expect(defineSequence(changed, settings(memory, true))).toEqual({ kind: 'stored' });
	});

	it('cases vides et refus de Calculs', () => {
		const memory = createNameMemory();
		expect(defineSequence(draft({ formula: '' }), settings(memory))).toEqual({
			kind: 'refusal',
			message: 'Tape la relation de u(n+1).'
		});
		expect(defineSequence(draft({ mode: 'explicit', formula: ' ' }), settings(memory))).toEqual({
			kind: 'refusal',
			message: 'Tape la formule de u(n).'
		});
		expect(
			defineSequence(draft({ formula: '2u\\left(n\\right)', firstTerm: '' }), settings(memory))
		).toEqual({ kind: 'refusal', message: 'Tape le premier terme u(0).' });
		expect(
			defineSequence(draft({ formula: 'u\\left(n-1\\right)', firstTerm: '1' }), settings(memory))
		).toMatchObject({ kind: 'refusal' });
		expect(sequencesOf(memory)).toEqual([]);
	});

	it('« + Suite » : u, v, w libres, trois suites au plus', () => {
		const memory = createNameMemory();
		expect(nextSequenceName(memory)).toBe('u');
		runCalculsLine('u=4', { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
		expect(nextSequenceName(memory)).toBe('v');
		for (const name of ['v', 'w', 't']) {
			defineSequence(draft({ name, mode: 'explicit', formula: 'n' }), settings(memory));
		}
		expect(sequencesOf(memory).map((entry) => entry.name)).toEqual(['v', 'w', 't']);
		expect(nextSequenceName(memory)).toBeNull();
	});
});

describe('K10-N3 — le tableau des termes', () => {
	function memoryWith(...lines: string[]): NameMemory {
		const memory = createNameMemory();
		for (const line of lines) {
			runCalculsLine(line, { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
		}
		return memory;
	}

	it('par défaut : du premier rang à dix rangs plus loin, une colonne par suite', () => {
		const memory = memoryWith('u(n+1)=\\frac{u(n)}{3}+1\\text{ avec }u(0)=1', 'v(n)=2n+1');
		const table = runSequenceTable(['u', 'v'], { from: '', to: '' }, settings(memory));
		expect(table.kind === 'table' && table.columns).toEqual(['u', 'v']);
		expect(rowsOf(table).slice(0, 3)).toEqual([
			'0 | 1 | 1',
			'1 | \\dfrac{4}{3} ≈ 1{,}3333 | 3',
			'2 | \\dfrac{13}{9} ≈ 1{,}4444 | 5'
		]);
		expect(rowsOf(table)).toHaveLength(11);
	});

	it('Début et Fin tapés ; le départ u₁ compte quand Début est vide', () => {
		const memory = memoryWith('u(n+1)=u(n)+2\\text{ avec }u(1)=5', 'v(n)=n^2');
		expect(rowsOf(runSequenceTable(['u', 'v'], { from: '', to: '3' }, settings(memory)))).toEqual([
			'1 | 5 | 1',
			'2 | 7 | 4',
			'3 | 9 | 9'
		]);
		expect(rowsOf(runSequenceTable(['v'], { from: '4', to: '5' }, settings(memory)))).toEqual([
			'4 | 16',
			'5 | 25'
		]);
	});

	it('K10-L2 : un terme non exact, l’approchée seule ; K10-L1 : trop grand, sa raison', () => {
		const memory = memoryWith(
			's(n+1)=\\sqrt{s(n)+2}\\text{ avec }s(0)=0',
			't(n+1)=t(n)^2+1\\text{ avec }t(0)=1'
		);
		expect(rowsOf(runSequenceTable(['s'], { from: '0', to: '1' }, settings(memory)))).toEqual([
			'0 | 0',
			'1 | \\approx 1{,}4142'
		]);
		const big = rowsOf(runSequenceTable(['t'], { from: '28', to: '29' }, settings(memory)));
		expect(big[0]).toMatch(/^28 \| — /);
	});

	it('les refus : rang non entier, Fin avant Début, avant le premier rang, aucune suite', () => {
		const memory = memoryWith('u(n+1)=u(n)+2\\text{ avec }u(1)=5');
		expect(rowsOf(runSequenceTable(['u'], { from: '1{,}5', to: '' }, settings(memory)))).toEqual([
			'Début : un rang entier, comme 0 ou 10.'
		]);
		expect(rowsOf(runSequenceTable(['u'], { from: '5', to: '2' }, settings(memory)))).toEqual([
			'La fin doit être après le début.'
		]);
		expect(rowsOf(runSequenceTable(['u'], { from: '0', to: '2' }, settings(memory)))[0]).toMatch(
			/u/
		);
		expect(runSequenceTable([], { from: '', to: '' }, settings(memory))).toEqual({
			kind: 'empty'
		});
	});
});

describe('K10-N4 — le nuage', () => {
	it('les points (n ; u(n)) des cases qui ont une valeur', () => {
		const memory = createNameMemory();
		runCalculsLine('v(n)=\\frac{1}{n}', {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null
		});
		// v(0) n'existe pas : le registre part de 1
		const table = runSequenceTable(['v'], { from: '', to: '2' }, settings(memory));
		expect(cloudsOf(table)).toEqual([
			{
				name: 'v',
				points: [
					{ n: 1, value: 1 },
					{ n: 2, value: 0.5 }
				]
			}
		]);
		expect(cloudsOf(null)).toEqual([]);
	});
});

describe('la fenêtre du nuage', () => {
	it('tous les points, un rang de marge, un dixième de la hauteur', () => {
		expect(
			cloudViewport([
				{
					name: 'u',
					points: [
						{ n: 0, value: 3 },
						{ n: 10, value: 6 }
					]
				},
				{ name: 'v', points: [{ n: 5, value: 13 }] }
			])
		).toEqual({ xMin: -1, xMax: 11, yMin: 2, yMax: 14 });
	});

	it('une suite constante : une marge quand même ; aucun point : pas de fenêtre', () => {
		expect(
			cloudViewport([
				{
					name: 'u',
					points: [
						{ n: 0, value: 2 },
						{ n: 1, value: 2 }
					]
				}
			])
		).toEqual({ xMin: -1, xMax: 2, yMin: 1, yMax: 3 });
		expect(cloudViewport([{ name: 'u', points: [] }])).toBeNull();
	});
});

describe('K10b — les cases Seuil et Somme sous le tableau', () => {
	/** La réponse d'une case comme l'écran la montre : exacte, relation, approchée. */
	function shownTool(outcome: ReturnType<typeof runSum>): string {
		if (outcome.kind !== 'answer') return outcome.kind;
		return [outcome.exact, outcome.relation, outcome.approx].filter(Boolean).join(' ');
	}

	function withHalf(): NameMemory {
		const memory = createNameMemory();
		defineSequence(draft({ formula: '0{,}5u\\left(n\\right)', firstTerm: '1' }), settings(memory));
		return memory;
	}

	it('Seuil : vide, rien ; sinon n et les termes qui l’encadrent', () => {
		const memory = withHalf();
		expect(runThreshold('', settings(memory))).toEqual({ kind: 'none' });
		const outcome = runThreshold('u\\left(n\\right)<0{,}01', settings(memory));
		expect(outcome.kind === 'answer' && outcome.exact).toBe('n = 7');
		expect(outcome.kind === 'answer' && outcome.note).toBe('u(6) = 0,015625 et u(7) = 0,0078125.');
		expect(runThreshold('u(n)<0', settings(memory))).toEqual({
			kind: 'refusal',
			message: 'Pas atteint avant n = 1000.'
		});
	});

	it('Somme : De et À par défaut comme le tableau (premier rang, dix de plus)', () => {
		const memory = withHalf();
		expect(runSum(null, settings(memory))).toEqual({ kind: 'none' });
		const all = runSum({ name: 'u', bounds: { from: '', to: '' } }, settings(memory));
		// 1 + 0,5 + … + 0,5^10 = 2 − 0,5^10
		expect(shownTool(all)).toBe('1{,}9990234375');
		const three = runSum({ name: 'u', bounds: { from: '0', to: '3' } }, settings(memory));
		expect(shownTool(three)).toBe('= 1{,}875');
	});

	it('Somme : un rang qui n’est pas entier, un refus du registre', () => {
		const memory = withHalf();
		expect(runSum({ name: 'u', bounds: { from: '0{,}5', to: '' } }, settings(memory))).toEqual({
			kind: 'refusal',
			message: 'De : un rang entier, comme 0 ou 10.'
		});
		expect(runSum({ name: 'u', bounds: { from: '5', to: '3' } }, settings(memory))).toEqual({
			kind: 'refusal',
			message: 'La fin doit être après le début.'
		});
	});
});

describe('V230 : la relation tapée avec son premier terme (Q-S-1 (a))', () => {
	const v = { ...emptyDraft('v') };

	it.each([
		['2v(n)\\text{ avec }v(0)=2', '2v(n)', 0, '2'],
		['2v\\left(n\\right)\\text{ avec }v\\left(1\\right)=5', '2v\\left(n\\right)', 1, '5'],
		['2v(n)avecv(0)=2', '2v(n)', 0, '2'],
		// Tapé au clavier : MathLive met des espaces fines autour du mot (vu à l'écran)
		['2v\\left(n\\right)\\,avec\\,v\\left(0\\right)=2', '2v\\left(n\\right)', 0, '2'],
		['v(n+1)=2v(n)\\text{ avec }v(0)=2', '2v(n)', 0, '2']
	])('%s : relation, rang et premier terme', (typed, formula, firstIndex, firstTerm) => {
		expect(withFirstTerm(v, typed)).toEqual({ ...v, formula, firstIndex, firstTerm });
	});

	it('rangée sans redemander le premier terme', () => {
		const memory = createNameMemory();
		const complete = withFirstTerm(v, '2v(n)\\text{ avec }v(0)=2');
		expect(complete).not.toBeNull();
		expect(defineSequence(complete as SequenceDraft, settings(memory))).toEqual({ kind: 'stored' });
		expect(
			runCalculsLine('v(3)', { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null })
		).toMatchObject({ kind: 'answer', approx: '16' });
	});

	it.each([
		['2v(n)', 'relation seule'],
		['2v(n)\\text{ avec }u(0)=2', 'le premier terme d’une autre suite'],
		['u(n+1)=2v(n)\\text{ avec }v(0)=2', 'la relation d’une autre suite']
	])('%s : rien (%s)', (typed) => {
		expect(withFirstTerm(v, typed)).toBeNull();
	});

	it('par formule : rien', () => {
		expect(withFirstTerm({ ...v, mode: 'explicit' }, '2n\\text{ avec }v(0)=2')).toBeNull();
	});
});
