/**
 * Tableau de valeurs de Fonctions (`docs/archive/wip/calculatrice-progress.md`, § « Tableau de
 * valeurs de Fonctions — phase 0 », validée par David le 2026-12-05 : Q-TV-1 (a) onglets,
 * Q-TV-2 (a) une colonne par fonction visible). Chaque valeur vient de `.tabulate` du
 * registre (ADR 0049, une seule réponse par question).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import { runTable, type TableBounds, type TableOutcome } from '../tableau';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

const engine = createCalculsEngine();
const NO_BOUNDS: TableBounds = { from: '', to: '', step: '' };

function memoryWith(lines: readonly string[]): NameMemory {
	const memory = createNameMemory();
	for (const line of lines) {
		const outcome = runCalculsLine(line, {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null
		});
		if (outcome.kind !== 'stored') throw new Error(`${line} : ${JSON.stringify(outcome)}`);
	}
	return memory;
}

function table(
	memory: NameMemory,
	names: readonly string[],
	bounds: Partial<TableBounds> = {},
	angleUnit: AngleUnit = 'rad'
): TableOutcome {
	return runTable(names, { ...NO_BOUNDS, ...bounds }, { engine, memory, angleUnit });
}

/** Chaque ligne en une chaîne : `x | image | image`, l'approchée après `≈` ou `=`, « — » sans valeur. */
function written(outcome: TableOutcome): string[] {
	if (outcome.kind === 'empty') return ['VIDE'];
	if (outcome.kind === 'refusal') return [`REFUS ${outcome.message}`];
	return outcome.rows.map((row) =>
		[
			row.x,
			...row.images.map((image) =>
				image.kind === 'missing'
					? '—'
					: image.approx === undefined
						? image.exact
						: `${image.exact} ${image.relation} ${image.approx}`
			)
		].join(' | ')
	);
}

const SQUARE = 'k\\left(x\\right)=x^2';
const INVERSE = 'f\\left(x\\right)=\\frac{1}{x}';
const SINE = 'g\\left(x\\right)=\\sin\\left(x\\right)';

describe('TV-N1 — le tableau de la fonction, bornes du registre', () => {
	it('sans bornes : de −5 à 5, pas 1, deux colonnes x | k(x)', () => {
		const outcome = table(memoryWith([SQUARE]), ['k']);
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.columns).toEqual(['k']);
		expect(outcome.bounds).toEqual({ from: '-5', to: '5', step: '1' });
		expect(written(outcome)).toHaveLength(11);
		expect(written(outcome).slice(0, 2)).toEqual(['-5 | 25', '-4 | 16']);
	});

	it('bornes et pas tapés, décimaux écrits à la française', () => {
		const outcome = table(memoryWith([SQUARE]), ['k'], { from: '0', to: '1', step: '0{,}5' });
		expect(written(outcome)).toEqual(['0 | 0', '0{,}5 | 0{,}25', '1 | 1']);
	});

	it('une case vide prend la borne du registre (fin seule tapée)', () => {
		const outcome = table(memoryWith([SQUARE]), ['k'], { to: '-3' });
		expect(written(outcome)).toEqual(['-5 | 25', '-4 | 16', '-3 | 9']);
	});

	it('un pas en fraction : abscisses et images exactes', () => {
		const outcome = table(memoryWith([SQUARE]), ['k'], {
			from: '0',
			to: '1',
			step: '\\frac{1}{3}'
		});
		expect(written(outcome)).toEqual([
			'0 | 0',
			'\\dfrac{1}{3} | \\dfrac{1}{9} ≈ 0{,}1111',
			'\\dfrac{2}{3} | \\dfrac{4}{9} ≈ 0{,}4444',
			'1 | 1'
		]);
	});

	it('π dans une borne', () => {
		const outcome = table(memoryWith([SINE]), ['g'], {
			from: '0',
			to: '\\pi',
			step: '\\frac{\\pi}{2}'
		});
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.rows).toHaveLength(3);
		expect(outcome.rows[1].images[0]).toMatchObject({ kind: 'value', exact: '1' });
	});
});

describe('TV-N2, TV-N3 — exacte, approchée, et la copie', () => {
	it('une image non décimale : l’exacte et l’approchée du registre, toutes deux copiables', () => {
		const outcome = table(memoryWith([INVERSE]), ['f'], { from: '3', to: '3' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		const [image] = outcome.rows[0].images;
		expect(image).toMatchObject({ kind: 'value', exact: '\\dfrac{1}{3}', approx: '0{,}3333' });
		if (image.kind !== 'value') throw new Error('sans valeur');
		expect(image.choices.map((choice) => [choice.kind, choice.latex])).toEqual([
			['exact', '\\dfrac{1}{3}'],
			['approx', '0{,}3333']
		]);
	});

	it('une fraction qui tombe juste : son écriture décimale, copiable aussi', () => {
		const outcome = table(memoryWith([INVERSE]), ['f'], { from: '-5', to: '-5' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		const [image] = outcome.rows[0].images;
		expect(image).toMatchObject({ exact: '-\\dfrac{1}{5}', relation: '=', approx: '-0{,}2' });
		if (image.kind !== 'value') throw new Error('sans valeur');
		expect(image.choices.map((choice) => choice.kind)).toEqual(['exact', 'decimal']);
	});

	it('une image décimale : une seule valeur, une seule copie', () => {
		const outcome = table(memoryWith([SQUARE]), ['k'], { from: '1{,}5', to: '1{,}5' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		const [image] = outcome.rows[0].images;
		expect(image).toMatchObject({ kind: 'value', exact: '2{,}25' });
		if (image.kind !== 'value') throw new Error('sans valeur');
		expect(image.approx).toBeUndefined();
		expect(image.choices).toEqual([{ kind: 'exact', label: 'Valeur exacte', latex: '2{,}25' }]);
	});
});

describe('Q-TV-2 (a) — une colonne par fonction visible', () => {
	it('f et k aux mêmes abscisses', () => {
		const outcome = table(memoryWith([INVERSE, SQUARE]), ['f', 'k'], { from: '1', to: '2' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.columns).toEqual(['f', 'k']);
		expect(written(outcome)).toEqual(['1 | 1 | 1', '2 | \\dfrac{1}{2} = 0{,}5 | 4']);
	});

	it('aucune fonction visible : rien à tabuler', () => {
		expect(table(memoryWith([SQUARE]), [])).toEqual({ kind: 'empty' });
	});
});

describe('TV-N4 — en DEG, sin se tabule en degrés', () => {
	it('sin 30 = 1/2, sin 60 = √3/2', () => {
		const outcome = table(memoryWith([SINE]), ['g'], { from: '0', to: '90', step: '30' }, 'deg');
		expect(written(outcome)).toEqual([
			'0 | 0',
			'30 | \\dfrac{1}{2} = 0{,}5',
			'60 | \\dfrac{\\sqrt{3}}{2} ≈ 0{,}8660',
			'90 | 1'
		]);
	});

	it('une exacte qui garde un sinus ne se montre qu’en approchée (Q8)', () => {
		const outcome = table(memoryWith([SINE]), ['g'], { from: '10', to: '10' }, 'deg');
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		const [image] = outcome.rows[0].images;
		expect(image).toMatchObject({ kind: 'value', exact: '\\approx 0{,}1736' });
		if (image.kind !== 'value') throw new Error('sans valeur');
		expect(image.choices.map((choice) => choice.kind)).toEqual(['approx']);
	});
});

describe('TV-L — limites', () => {
	it('TV-L1 : pas de valeur, « — » et la raison du registre', () => {
		const outcome = table(memoryWith([INVERSE]), ['f'], { from: '-1', to: '1' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(written(outcome)).toEqual(['-1 | -1', '0 | —', '1 | 1']);
		expect(outcome.rows[1].images[0]).toMatchObject({
			kind: 'missing',
			reason: expect.stringMatching(/^pas de valeur/)
		});
	});

	it('TV-L2 : un pas qui ne tombe pas juste, la note du registre', () => {
		const outcome = table(memoryWith([SQUARE]), ['k'], { from: '0', to: '1', step: '0{,}3' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.note).toBe('Le pas ne tombe pas juste sur 1 : le tableau s’arrête à 0,9.');
		const exact = table(memoryWith([SQUARE]), ['k']);
		if (exact.kind !== 'table') throw new Error(JSON.stringify(exact));
		expect(exact.note).toBeNull();
	});

	it('TV-L3 : plus de 200 lignes, le refus du registre mot pour mot', () => {
		expect(table(memoryWith([SQUARE]), ['k'], { from: '0', to: '1000' })).toEqual({
			kind: 'refusal',
			message: 'Ce tableau aurait 1001 lignes, au plus 200 : agrandis le pas.'
		});
	});
});

describe('TV-E1 — cases refusées', () => {
	const memory = memoryWith([SQUARE]);

	it('pas nul, fin avant le début : le refus du registre', () => {
		expect(table(memory, ['k'], { from: '0', to: '1', step: '0' })).toEqual({
			kind: 'refusal',
			message: 'Le pas doit être positif.'
		});
		expect(table(memory, ['k'], { from: '1', to: '0' })).toEqual({
			kind: 'refusal',
			message: 'La fin doit être après le début.'
		});
	});

	it('une lettre sans valeur', () => {
		expect(table(memory, ['k'], { from: 'a', to: '2' })).toMatchObject({
			kind: 'refusal',
			message: expect.stringContaining('« a »')
		});
	});

	it('une fonction qui n’est plus dans la mémoire', () => {
		expect(table(memory, ['z'])).toEqual({
			kind: 'refusal',
			message: '« z » n’est plus dans la mémoire.'
		});
	});

	it('un début seul au-delà de la fin du registre : son refus', () => {
		expect(table(memory, ['k'], { from: '8' })).toEqual({
			kind: 'refusal',
			message: 'La fin doit être après le début.'
		});
	});

	it('une case ne porte qu’un nombre : « 1 pas 2 » refusé', () => {
		expect(table(memory, ['k'], { from: '0', to: '1\\text{ pas }2' })).toEqual({
			kind: 'refusal',
			message: 'Fin : écris un seul nombre.'
		});
	});
});

describe('Revue — cas voisins', () => {
	it('une fraction trop petite pour 4 décimales : notation scientifique, jamais 0,0000', () => {
		const memory = memoryWith(['f\\left(x\\right)=\\frac{1}{x}']);
		const outcome = table(memory, ['f'], { from: '30000', to: '30000' });
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.rows[0].images[0]).toMatchObject({
			relation: '≈',
			approx: '3{,}333 \\times 10^{-5}'
		});
	});

	it('plusieurs colonnes, pas qui ne tombe pas juste : une note, mêmes abscisses', () => {
		const outcome = table(memoryWith([INVERSE, SQUARE]), ['f', 'k'], {
			from: '1',
			to: '2',
			step: '0{,}3'
		});
		if (outcome.kind !== 'table') throw new Error(JSON.stringify(outcome));
		expect(outcome.rows.map((row) => row.x)).toEqual(['1', '1{,}3', '1{,}6', '1{,}9']);
		expect(outcome.rows.every((row) => row.images.length === 2)).toBe(true);
		expect(outcome.note).toBe('Le pas ne tombe pas juste sur 2 : le tableau s’arrête à 1,9.');
	});
});
