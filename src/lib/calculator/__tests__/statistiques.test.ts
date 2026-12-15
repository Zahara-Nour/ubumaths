/**
 * L'application Statistiques à une variable (K11a du chantier calculatrice,
 * décision 16, phase 0 K11a-N1 à E1, Q-K11-1 (a), Q-K11-2 (a)).
 *
 * La calculatrice ne calcule rien : la grille fabrique la ligne `.stats …`,
 * le registre répond, la calculatrice habille (7 chiffres significatifs, `=`
 * si la valeur tombe juste, `≈` sinon).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine } from '../calculs';
import { createNameMemory } from '../names';
import {
	MAX_ROWS,
	clearRow,
	emptyRows,
	nextCell,
	nextRow,
	runStatistics,
	statsLineOf,
	type StatRow
} from '../statistiques';

const engine = createCalculsEngine();

function list(...values: string[]): StatRow[] {
	return values.map((value) => ({ value, count: '' }));
}

function table(...pairs: [string, string][]): StatRow[] {
	return pairs.map(([value, count]) => ({ value, count }));
}

function summary(rows: StatRow[], preset: 'college' | 'lycee' = 'lycee') {
	const outcome = runStatistics(rows, { engine, preset });
	if (outcome.kind !== 'summary') throw new Error(`refus inattendu : ${outcome.message}`);
	return outcome;
}

function line(rows: StatRow[], preset: 'college' | 'lycee', id: string) {
	return summary(rows, preset).lines.find((entry) => entry.id === id);
}

describe('K11a-N1 — la grille fabrique la ligne .stats', () => {
	it('liste simple : la colonne Effectif vide', () => {
		expect(statsLineOf(list('12', '15', '9'), engine.allWords)).toEqual({
			ok: true,
			line: '.stats 12 ; 15 ; 9'
		});
	});

	it('tableau valeurs / effectifs', () => {
		expect(statsLineOf(table(['1', '4'], ['2', '5'], ['3', '1']), engine.allWords)).toEqual({
			ok: true,
			line: '.stats 1 ; 2 ; 3 : 4 ; 5 ; 1'
		});
	});

	it('décimaux et fractions, tels que le champ les écrit', () => {
		const built = statsLineOf(list('8{,}5', '\\frac{1}{3}'), engine.allWords);
		expect(built).toEqual({ ok: true, line: '.stats 8,5 ; (1/3)' });
	});

	it('fraction à numérateur négatif, √, π, fractions imbriquées (revue)', () => {
		const built = statsLineOf(
			list('\\frac{-1}{3}', '\\frac{\\sqrt{2}}{2}', '\\pi', '\\frac{\\frac{1}{2}}{3}'),
			engine.allWords
		);
		expect(built).toEqual({
			ok: true,
			line: '.stats ((-1)/(3)) ; ((sqrt(2))/(2)) ; \\pi ; (((1/2))/(3))'
		});
		const outcome = runStatistics(list('\\frac{-1}{3}', '\\frac{\\sqrt{2}}{2}', '\\pi'), {
			engine,
			preset: 'lycee'
		});
		expect(outcome.kind).toBe('summary');
	});

	it('l’espace des milliers : « 12 500 » vaut 12500 (revue)', () => {
		expect(statsLineOf(list('12\\,500'), engine.allWords)).toEqual({
			ok: true,
			line: '.stats 12500'
		});
	});

	it('les lignes vides sont sautées', () => {
		const rows = [...list('12'), { value: '', count: '' }, ...list('9')];
		expect(statsLineOf(rows, engine.allWords)).toEqual({ ok: true, line: '.stats 12 ; 9' });
	});
});

describe('K11a-E1 — une case qui ne va pas est marquée', () => {
	it('aucune donnée', () => {
		expect(statsLineOf(emptyRows(), engine.allWords)).toEqual({
			ok: false,
			message: 'Entre au moins une valeur.'
		});
	});

	it('une lettre dans une valeur : « Écris un nombre »', () => {
		expect(statsLineOf(list('12', 'x'), engine.allWords)).toEqual({
			ok: false,
			row: 1,
			column: 'value',
			message: 'Écris un nombre.'
		});
	});

	it('un point-virgule ne passe pas (il couperait la ligne)', () => {
		expect(statsLineOf(list('12;3'), engine.allWords)).toMatchObject({
			ok: false,
			row: 0,
			column: 'value'
		});
	});

	it('une case à trous encore vide', () => {
		expect(statsLineOf(list('\\frac{\\placeholder{}}{3}'), engine.allWords)).toMatchObject({
			ok: false,
			row: 0,
			column: 'value'
		});
	});

	it('un effectif sans valeur', () => {
		expect(statsLineOf(table(['12', '2'], ['', '3']), engine.allWords)).toEqual({
			ok: false,
			row: 1,
			column: 'value',
			message: 'Écris un nombre.'
		});
	});

	it('des effectifs, sauf sur une ligne : la case vide est marquée', () => {
		expect(statsLineOf(table(['12', '2'], ['15', '']), engine.allWords)).toEqual({
			ok: false,
			row: 1,
			column: 'count',
			message: 'Écris un nombre.'
		});
	});

	it('effectif négatif : le refus du registre, mot pour mot', () => {
		const outcome = runStatistics(table(['1', '-1'], ['2', '3']), { engine, preset: 'lycee' });
		expect(outcome).toEqual({
			kind: 'refusal',
			message: "L'effectif n° 1 doit être un nombre positif ou nul (reçu : -1)."
		});
	});

	it('effectif total nul : le refus du registre', () => {
		const outcome = runStatistics(table(['1', '0'], ['2', '0']), { engine, preset: 'lycee' });
		expect(outcome).toEqual({
			kind: 'refusal',
			message: 'Effectif total nul : aucune donnée à décrire.'
		});
	});

	it('une case que le registre ne lit pas seule (3−) : marquée, pas la syntaxe .stats (revue)', () => {
		expect(runStatistics(list('12', '3-'), { engine, preset: 'lycee' })).toMatchObject({
			kind: 'refusal',
			row: 1,
			column: 'value',
			message: 'Écris un nombre.'
		});
	});

	it('une case trop imbriquée (profondeur > 100) : marquée, sans SecurityError (L150)', () => {
		// 151 caractères : sous la limite d'une case (200), profondeur 151
		const deep = '-'.repeat(150) + '1';
		expect(runStatistics(list('12', deep), { engine, preset: 'lycee' })).toEqual({
			kind: 'refusal',
			row: 1,
			column: 'value',
			message: 'Écris un nombre.'
		});
		expect(runStatistics(table(['12', '1'], ['3', deep]), { engine, preset: 'lycee' })).toEqual({
			kind: 'refusal',
			row: 1,
			column: 'count',
			message: 'Écris un nombre.'
		});
	});

	it('une case non numérique passe par le refus marqué', () => {
		expect(runStatistics(list('12', 'x'), { engine, preset: 'lycee' })).toEqual({
			kind: 'refusal',
			row: 1,
			column: 'value',
			message: 'Écris un nombre.'
		});
	});
});

describe('K11a-N2 — le Résumé, selon le préréglage (décisions 10 et 16)', () => {
	const series = list('12', '15', '9', '10', '13', '12', '12');

	it('collège : effectif total, moyenne, médiane, minimum, maximum, étendue', () => {
		expect(summary(series, 'college').lines.map((entry) => entry.id)).toEqual([
			'count',
			'mean',
			'median',
			'min',
			'max',
			'range'
		]);
	});

	it('lycée : en plus Q1, Q3, écart interquartile, écart type ; ni variance ni déciles', () => {
		expect(summary(series, 'lycee').lines.map((entry) => entry.id)).toEqual([
			'count',
			'mean',
			'median',
			'q1',
			'q3',
			'iqr',
			'min',
			'max',
			'range',
			'deviation'
		]);
	});

	it('les noms des lignes', () => {
		expect(summary(series, 'lycee').lines.map((entry) => entry.label)).toEqual([
			'Effectif total',
			'Moyenne',
			'Médiane',
			'Q1',
			'Q3',
			'Écart interquartile',
			'Minimum',
			'Maximum',
			'Étendue',
			'Écart type'
		]);
	});
});

describe('Q-K11-1 (a) — décimale seule, 7 chiffres, = si exacte, ≈ sinon', () => {
	const series = list('12', '15', '9', '10', '13', '12', '12');

	it('moyenne 83/7 : ≈ 11,85714 (jamais la fraction)', () => {
		expect(line(series, 'lycee', 'mean')).toMatchObject({ relation: '≈', latex: '11{,}85714' });
	});

	it('moyenne qui tombe juste : = 1,7', () => {
		const rows = table(['1', '4'], ['2', '5'], ['3', '1']);
		expect(line(rows, 'lycee', 'mean')).toMatchObject({ relation: '=', latex: '1{,}7' });
	});

	it('un entier : = 12', () => {
		expect(line(series, 'lycee', 'median')).toMatchObject({ relation: '=', latex: '12' });
	});

	it('écart type sans valeur exacte : ≈ à 7 chiffres', () => {
		expect(line(series, 'lycee', 'deviation')).toMatchObject({
			relation: '≈',
			latex: '1{,}807016'
		});
	});

	it('écart type exact (√(1/16) = 0,25) : =', () => {
		expect(line(list('1{,}5', '2'), 'lycee', 'deviation')).toMatchObject({
			relation: '=',
			latex: '0{,}25'
		});
	});

	it('une valeur en fraction : Q1 = 1/3 s’écrit ≈ 0,3333333', () => {
		expect(line(list('8{,}5', '\\frac{1}{3}'), 'lycee', 'q1')).toMatchObject({
			relation: '≈',
			latex: '0{,}3333333'
		});
	});
});

describe('K11a-N4 — chaque ligne du Résumé se copie', () => {
	const series = list('12', '15', '9', '10', '13', '12', '12');

	it('une valeur approchée : « Valeur approchée »', () => {
		expect(line(series, 'lycee', 'mean')?.choices).toEqual([
			{ kind: 'approx', label: 'Valeur approchée', latex: '11{,}85714' }
		]);
	});

	it('une valeur exacte : « Valeur exacte »', () => {
		expect(line(series, 'lycee', 'count')?.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '7' }
		]);
	});
});

describe('Q-K11-2 (a) — le tableau valeur / effectif / fréquence / effectif cumulé', () => {
	it('rangé par valeur, valeurs égales réunies, fréquences en %', () => {
		const rows = summary(list('12', '15', '9', '10', '13', '12', '12')).table;
		expect(
			rows.map((row) => [
				row.value.latex,
				row.count.latex,
				`${row.frequency.relation} ${row.frequency.latex}`,
				row.cumulative.latex
			])
		).toEqual([
			['9', '1', '≈ 14{,}28571', '1'],
			['10', '1', '≈ 14{,}28571', '2'],
			['12', '3', '≈ 42{,}85714', '5'],
			['13', '1', '≈ 14{,}28571', '6'],
			['15', '1', '≈ 14{,}28571', '7']
		]);
	});

	it('une fréquence qui tombe juste : = 40', () => {
		const rows = summary(table(['1', '4'], ['2', '5'], ['3', '1'])).table;
		expect(rows.map((row) => `${row.frequency.relation} ${row.frequency.latex}`)).toEqual([
			'= 40',
			'= 50',
			'= 10'
		]);
	});

	it('au collège aussi (décision 16 : fréquences, effectifs cumulés)', () => {
		expect(summary(list('1', '2'), 'college').table).toHaveLength(2);
	});
});

describe('K11a-N3 — les graphiques', () => {
	it('diagramme en bâtons : une barre par valeur, hauteur = effectif', () => {
		const { bars } = summary(table(['1', '4'], ['2', '5'], ['8{,}5', '1']), 'college');
		expect(bars?.errors).toEqual([]);
		expect(bars?.spec?.data.map((datum) => [datum.label, datum.value])).toEqual([
			['1', 4],
			['2', 5],
			['8,5', 1]
		]);
	});

	it('boîte à moustaches au lycée, avec les cinq nombres du registre', () => {
		const { box } = summary(list('12', '15', '9', '10', '13', '12', '12'), 'lycee');
		expect(box?.errors).toEqual([]);
		expect(box?.spec?.boxPlot?.boxes[0].values).toEqual([9, 10, 12, 13, 15]);
	});

	it('pas de boîte au collège', () => {
		expect(summary(list('1', '2'), 'college').box).toBeNull();
	});

	it('trop de valeurs différentes : pas de barres', () => {
		const many = list(...Array.from({ length: 41 }, (_, i) => String(i)));
		expect(summary(many, 'college').bars).toBeNull();
	});
});

describe('K11a-N1 — les touches de la grille', () => {
	const rows = table(['1', '4'], ['2', '']);

	it('Case → : de la valeur à l’effectif, puis à la ligne suivante', () => {
		expect(nextCell(rows, { row: 0, column: 'value' })).toEqual({
			rows,
			at: { row: 0, column: 'count' }
		});
		expect(nextCell(rows, { row: 0, column: 'count' })).toEqual({
			rows,
			at: { row: 1, column: 'value' }
		});
	});

	it('Case → au bout : une ligne de plus', () => {
		const moved = nextCell(rows, { row: 1, column: 'count' });
		expect(moved.rows).toHaveLength(3);
		expect(moved.at).toEqual({ row: 2, column: 'value' });
	});

	it('Ligne suivante : la valeur de la ligne d’après', () => {
		expect(nextRow(rows, { row: 0, column: 'count' }).at).toEqual({ row: 1, column: 'value' });
		expect(nextRow(rows, { row: 1, column: 'value' }).rows).toHaveLength(3);
	});

	it('200 lignes au plus (K11a-L1)', () => {
		const full = list(...Array.from({ length: MAX_ROWS }, () => '1'));
		const moved = nextRow(full, { row: MAX_ROWS - 1, column: 'value' });
		expect(moved.rows).toHaveLength(MAX_ROWS);
		expect(moved.at).toEqual({ row: MAX_ROWS - 1, column: 'value' });
		expect(moved.full).toBe(true);
	});

	it('Effacer la ligne : retirée, le curseur reste à sa place', () => {
		expect(clearRow(rows, { row: 0, column: 'count' })).toEqual({
			rows: table(['2', '']),
			at: { row: 0, column: 'value' }
		});
	});

	it('Effacer la dernière ligne qui reste : une ligne vide', () => {
		expect(clearRow(list('5'), { row: 0, column: 'value' }).rows).toEqual(emptyRows());
	});

	it('Effacer la ligne du bas : le curseur remonte', () => {
		expect(clearRow(rows, { row: 1, column: 'value' }).at).toEqual({ row: 0, column: 'value' });
	});
});

describe('K11a-N5 — stats tapé dans Calculs (décision 22)', () => {
	it('répond au collège comme au lycée, mot pour mot', () => {
		for (const preset of ['college', 'lycee'] as const) {
			const outcome = runCalculsLine('stats\\ 12;15;9', {
				engine,
				preset,
				memory: createNameMemory(),
				angleUnit: preset === 'college' ? 'deg' : 'rad',
				ans: null
			});
			expect(outcome.kind).toBe('answer');
			expect(outcome.kind === 'answer' && outcome.text).toContain('Moyenne = 12');
		}
	});

	it('ajustement (deux variables) : lycée seulement (décision 16)', () => {
		const outcome = runCalculsLine('ajustement\\ 1;2;3\\ et\\ 2;4;6', {
			engine,
			preset: 'college',
			memory: createNameMemory(),
			angleUnit: 'deg',
			ans: null
		});
		expect(outcome).toMatchObject({ kind: 'refusal' });
		expect(outcome.kind === 'refusal' && outcome.message).toContain(
			'« ajustement » n’est pas dans cette calculatrice'
		);
	});
});
