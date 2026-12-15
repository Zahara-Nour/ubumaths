/**
 * L'état de la calculatrice dans le navigateur (décision 25, K1-N1, K1-L3, K1-L4) :
 * relu par Zod (données non fiables), historique borné, stockage refusé sans
 * message ni exception.
 */

import { describe, expect, it } from 'vitest';
import {
	addLine,
	clearLines,
	emptyState,
	loadState,
	MAX_LINES,
	saveState,
	setHasard,
	setNames,
	setProbabilites,
	setStatistiques,
	setDeuxVariables,
	setResoudre,
	CALCULATOR_STORAGE_KEY,
	type CalculsLine,
	type CalculatorState
} from '../storage';
import { DEFAULT_HASARD } from '../hasard';
import { MAX_ROWS } from '../statistiques';
import { MAX_PAIRS } from '../deux-variables';
import { MAX_SOLVE_LINES, type ResoudreSettings } from '../resoudre';

class MemoryStorage {
	readonly items = new Map<string, string>();
	getItem(key: string): string | null {
		return this.items.get(key) ?? null;
	}
	setItem(key: string, value: string): void {
		this.items.set(key, value);
	}
	removeItem(key: string): void {
		this.items.delete(key);
	}
}

const refusing = {
	getItem(): string | null {
		throw new Error('SecurityError');
	},
	setItem(): void {
		throw new Error('QuotaExceededError');
	},
	removeItem(): void {
		throw new Error('SecurityError');
	}
};

function line(n: number): CalculsLine {
	return { input: `${n}+1`, outcome: { kind: 'answer', exact: String(n + 1) } };
}

describe('K1-N1 — rouvrir la page rend le même état', () => {
	it('préréglage, application, historique et Ans reviennent', () => {
		const storage = new MemoryStorage();
		let state: CalculatorState = { ...emptyState(), preset: 'lycee' };
		state = addLine(state, 'lycee', line(1), '2');
		state = {
			...state,
			calculators: { ...state.calculators, lycee: { ...state.calculators.lycee, app: 'calculs' } }
		};
		saveState(state, storage);
		expect(loadState(storage)).toEqual(state);
	});

	it('première ouverture : aucun préréglage', () => {
		expect(loadState(new MemoryStorage()).preset).toBeNull();
	});

	it('Collège et Lycée gardent chacun leur historique', () => {
		let state = emptyState();
		state = addLine(state, 'college', line(1), '2');
		expect(state.calculators.lycee.lines).toEqual([]);
		expect(state.calculators.college.lines).toHaveLength(1);
	});
});

describe('K1-L3 — historique borné, « Tout effacer »', () => {
	it('100 lignes au plus, la plus ancienne s’en va', () => {
		let state = emptyState();
		for (let n = 0; n < MAX_LINES + 5; n++) state = addLine(state, 'college', line(n), null);
		const lines = state.calculators.college.lines;
		expect(lines).toHaveLength(MAX_LINES);
		expect(lines[0].input).toBe('5+1');
		expect(lines.at(-1)?.input).toBe(`${MAX_LINES + 4}+1`);
	});

	it('Tout effacer vide l’historique et Ans', () => {
		let state = addLine(emptyState(), 'college', line(1), '2');
		state = clearLines(state, 'college');
		expect(state.calculators.college.lines).toEqual([]);
		expect(state.calculators.college.ans).toBeNull();
	});
});

describe('K1-L4 — stockage refusé, plein ou abîmé', () => {
	it('stockage refusé : état neuf, sans exception', () => {
		expect(loadState(refusing)).toEqual(emptyState());
		expect(() => saveState(emptyState(), refusing)).not.toThrow();
	});

	it('pas de stockage du tout', () => {
		expect(loadState(null)).toEqual(emptyState());
		expect(() => saveState(emptyState(), null)).not.toThrow();
	});

	it('JSON illisible ou forme inattendue : état neuf', () => {
		const storage = new MemoryStorage();
		storage.setItem(CALCULATOR_STORAGE_KEY, '{pas du json');
		expect(loadState(storage)).toEqual(emptyState());
		storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify({ preset: 'université' }));
		expect(loadState(storage)).toEqual(emptyState());
	});

	it('une formule hors liste blanche est écartée, le reste revient', () => {
		const storage = new MemoryStorage();
		const state = addLine(emptyState(), 'college', line(1), '2');
		const stored = JSON.parse(JSON.stringify(state)) as {
			calculators: { college: { lines: { outcome: { exact: string } }[] } };
		};
		stored.calculators.college.lines.push({
			input: '1',
			outcome: { kind: 'answer', exact: '\\href{javascript:alert(1)}{x}' }
		} as never);
		storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(stored));
		const loaded = loadState(storage);
		expect(loaded.calculators.college.lines).toHaveLength(1);
		expect(loaded.calculators.college.lines[0]).toEqual(line(1));
	});

	it('trop de lignes rangées : les plus récentes seulement', () => {
		const storage = new MemoryStorage();
		const lines = Array.from({ length: MAX_LINES + 20 }, (_, n) => line(n));
		const state = emptyState();
		storage.setItem(
			CALCULATOR_STORAGE_KEY,
			JSON.stringify({
				...state,
				calculators: { ...state.calculators, college: { app: null, ans: null, lines } }
			})
		);
		expect(loadState(storage).calculators.college.lines).toHaveLength(MAX_LINES);
	});
});

describe('K4 — les réglages de Hasard rouvrent tels que tapés', () => {
	const typed = {
		low: '−5',
		high: '12',
		experiment: 'urn' as const,
		repetitions: '2,5',
		urn: [
			{ name: 'verte', count: '4' },
			{ name: '', count: '' }
		]
	};

	it('rangés puis relus à l’identique, même faux (le refus se dira à la simulation)', () => {
		const storage = new MemoryStorage();
		const state = setHasard({ ...emptyState(), preset: 'college' }, 'college', typed);
		saveState(state, storage);
		expect(loadState(storage).calculators.college.hasard).toEqual(typed);
	});

	it('un état sans réglages de Hasard (avant K4) se relit', () => {
		const storage = new MemoryStorage();
		const state = addLine({ ...emptyState(), preset: 'college' }, 'college', line(1), '2');
		saveState(state, storage);
		expect(loadState(storage)).toEqual(state);
	});

	it('réglages abîmés : écartés, le reste de l’état revient', () => {
		const storage = new MemoryStorage();
		const state = addLine({ ...emptyState(), preset: 'college' }, 'college', line(1), '2');
		const stored = JSON.parse(JSON.stringify(state));
		stored.calculators.college.hasard = {
			...DEFAULT_HASARD,
			repetitions: 'x'.repeat(500),
			experiment: 'roulette'
		};
		storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(stored));
		const loaded = loadState(storage);
		expect(loaded.calculators.college.hasard).toBeUndefined();
		expect(loaded.calculators.college.lines).toHaveLength(1);
	});

	it('trop de couleurs : écartés', () => {
		const storage = new MemoryStorage();
		const urn = Array.from({ length: 9 }, (_, k) => ({ name: `c${k}`, count: '1' }));
		const state = setHasard({ ...emptyState(), preset: 'college' }, 'college', {
			...DEFAULT_HASARD,
			urn
		});
		saveState(state, storage);
		expect(loadState(storage).calculators.college.hasard).toBeUndefined();
	});
});

describe('K7 (Q-K7-3) — les noms rouvrent avec la page', () => {
	it('gardés puis relus, par préréglage ; une ligne de définition aussi', () => {
		const storage = new MemoryStorage();
		let state = setNames(emptyState(), 'lycee', ['a = 5', 'f(t) = t^2 + a']);
		state = addLine(
			state,
			'lycee',
			{ input: 'a=5', outcome: { kind: 'stored', message: 'Gardé dans la mémoire.' } },
			null
		);
		saveState(state, storage);
		const read = loadState(storage);
		expect(read.calculators.lycee.names).toEqual(['a = 5', 'f(t) = t^2 + a']);
		expect(read.calculators.lycee.lines).toHaveLength(1);
		expect(read.calculators.college.names).toBeUndefined();
	});

	it('un état sans noms (avant K7) se relit', () => {
		const storage = new MemoryStorage();
		saveState(emptyState(), storage);
		expect(loadState(storage).calculators.lycee.names).toBeUndefined();
	});

	it('noms abîmés (trop, trop longs, pas des textes) : écartés, le reste revient', () => {
		for (const names of [Array(31).fill('a = 1'), ['a = ' + '1'.repeat(600)], [5], 'a = 5']) {
			const storage = new MemoryStorage();
			const state = addLine(
				emptyState(),
				'lycee',
				{ input: '2', outcome: { kind: 'answer', exact: '2' } },
				'2'
			);
			const raw = JSON.parse(JSON.stringify(state));
			raw.calculators.lycee.names = names;
			storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(raw));
			const read = loadState(storage);
			expect(read.calculators.lycee.names).toBeUndefined();
			expect(read.calculators.lycee.lines).toHaveLength(1);
		}
	});
});

describe('K11a-L1 — la grille de Statistiques rouvre avec la page', () => {
	const rows = [
		{ value: '12', count: '3' },
		{ value: '\\frac{1}{3}', count: '' },
		{ value: '', count: '' }
	];

	it('gardée puis relue telle que tapée, par préréglage', () => {
		const storage = new MemoryStorage();
		const state = setStatistiques({ ...emptyState(), preset: 'lycee' }, 'lycee', rows);
		saveState(state, storage);
		const loaded = loadState(storage);
		expect(loaded.calculators.lycee.statistiques).toEqual(rows);
		expect(loaded.calculators.college.statistiques).toBeUndefined();
	});

	it('une case forgée (hors liste blanche) : la grille tombe, le reste revient', () => {
		const storage = new MemoryStorage();
		const state = addLine({ ...emptyState(), preset: 'college' }, 'college', line(1), '2');
		const stored = JSON.parse(JSON.stringify(state));
		stored.calculators.college.statistiques = [{ value: '\\href{x}{y}', count: '' }];
		storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(stored));
		const loaded = loadState(storage);
		expect(loaded.calculators.college.statistiques).toBeUndefined();
		expect(loaded.calculators.college.lines).toHaveLength(1);
	});

	it('un trou de modèle laissé vide ne fait pas tomber la grille (revue)', () => {
		const storage = new MemoryStorage();
		const holed = [{ value: '\\frac{\\placeholder{}}{3}', count: '' }];
		saveState(setStatistiques({ ...emptyState(), preset: 'lycee' }, 'lycee', holed), storage);
		expect(loadState(storage).calculators.lycee.statistiques).toEqual(holed);
	});

	it('plus de 200 lignes : la grille tombe', () => {
		const storage = new MemoryStorage();
		const many = Array.from({ length: MAX_ROWS + 1 }, () => ({ value: '1', count: '' }));
		saveState(setStatistiques({ ...emptyState(), preset: 'college' }, 'college', many), storage);
		expect(loadState(storage).calculators.college.statistiques).toBeUndefined();
	});
});

describe('K11b-N2 — deux variables rouvrent avec la page, à part', () => {
	const paired = {
		open: true,
		rows: [
			{ value: '1', count: '12' },
			{ value: '2', count: '\\frac{31}{2}' }
		],
		axis: 'y' as const,
		given: '40'
	};

	it('gardées puis relues, sans toucher la grille à une variable', () => {
		const storage = new MemoryStorage();
		const one = [{ value: '7', count: '' }];
		let state = setStatistiques({ ...emptyState(), preset: 'lycee' }, 'lycee', one);
		state = setDeuxVariables(state, 'lycee', paired);
		saveState(state, storage);
		const loaded = loadState(storage).calculators.lycee;
		expect(loaded.deuxVariables).toEqual(paired);
		expect(loaded.statistiques).toEqual(one);
	});

	it('au collège : jamais relues (décision 11)', () => {
		const storage = new MemoryStorage();
		saveState(setDeuxVariables({ ...emptyState(), preset: 'college' }, 'college', paired), storage);
		expect(loadState(storage).calculators.college.deuxVariables).toBeUndefined();
	});

	it('abîmées (case forgée, plus de 100 lignes) : elles tombent, le reste revient', () => {
		const storage = new MemoryStorage();
		const forged = { ...paired, rows: [{ value: '\\href{x}{y}', count: '1' }] };
		saveState(setDeuxVariables({ ...emptyState(), preset: 'lycee' }, 'lycee', forged), storage);
		expect(loadState(storage).calculators.lycee.deuxVariables).toBeUndefined();

		const many = Array.from({ length: MAX_PAIRS + 1 }, () => ({ value: '1', count: '2' }));
		const tooMany = { ...paired, rows: many };
		saveState(setDeuxVariables({ ...emptyState(), preset: 'lycee' }, 'lycee', tooMany), storage);
		const loaded = loadState(storage);
		expect(loaded.calculators.lycee.deuxVariables).toBeUndefined();
		expect(loaded.preset).toBe('lycee');
	});
});

describe('K11b — une case « Prévoir » abîmée ne fait pas tomber la grille (revue)', () => {
	it('la case seule se vide', () => {
		const storage = new MemoryStorage();
		const rows = [{ value: '1', count: '2' }];
		const forged = { open: true, rows, axis: 'x' as const, given: '\\href{x}{y}' };
		saveState(setDeuxVariables({ ...emptyState(), preset: 'lycee' }, 'lycee', forged), storage);
		expect(loadState(storage).calculators.lycee.deuxVariables).toEqual({ ...forged, given: '' });
	});
});

describe('K12a — les cases de Probabilités rouvrent avec la page', () => {
	const settings = {
		law: 'binomiale' as const,
		n: '10',
		p: '\\frac{1}{3}',
		question: 'P(X\\le4)',
		threshold: ''
	};

	it('gardées puis relues telles que tapées', () => {
		const storage = new MemoryStorage();
		saveState(setProbabilites({ ...emptyState(), preset: 'lycee' }, 'lycee', settings), storage);
		expect(loadState(storage).calculators.lycee.probabilites).toEqual(settings);
	});

	it('une case forgée, une loi inconnue ou une case trop longue : les cases tombent, le reste revient', () => {
		for (const forged of [
			{ ...settings, question: '\\href{x}{y}' },
			{ ...settings, law: 'normale' },
			{ ...settings, n: '1'.repeat(201) }
		]) {
			const storage = new MemoryStorage();
			const state = addLine({ ...emptyState(), preset: 'lycee' }, 'lycee', line(1), '2');
			const stored = JSON.parse(JSON.stringify(state));
			stored.calculators.lycee.probabilites = forged;
			storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(stored));
			const loaded = loadState(storage);
			expect(loaded.calculators.lycee.probabilites).toBeUndefined();
			expect(loaded.calculators.lycee.lines).toHaveLength(1);
		}
	});
});

describe('K12b — la grille de la loi d’un tableau rouvre avec la page', () => {
	const settings = {
		law: 'tableau' as const,
		rows: [
			{ value: '1', count: '\\frac{1}{4}' },
			{ value: '2', count: '0{,}75' }
		],
		n: '',
		p: '',
		question: '',
		threshold: ''
	};

	it('gardée puis relue telle que tapée', () => {
		const storage = new MemoryStorage();
		saveState(setProbabilites({ ...emptyState(), preset: 'lycee' }, 'lycee', settings), storage);
		expect(loadState(storage).calculators.lycee.probabilites).toEqual(settings);
	});

	it('une grille forgée ou de plus de 12 lignes tombe ; la loi et les cases restent', () => {
		const many = Array.from({ length: 13 }, () => ({ value: '1', count: '1' }));
		for (const rows of [[{ value: '\\href{x}{y}', count: '1' }], many]) {
			const storage = new MemoryStorage();
			const stored = JSON.parse(
				JSON.stringify(setProbabilites({ ...emptyState(), preset: 'lycee' }, 'lycee', settings))
			);
			stored.calculators.lycee.probabilites.rows = rows;
			storage.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(stored));
			const { rows: _rows, ...rest } = settings;
			expect(loadState(storage).calculators.lycee.probabilites).toEqual(rest);
		}
	});
});

describe('K9a — Résoudre rouvre avec la page (lycée)', () => {
	const line: CalculsLine = {
		input: '\\text{résoudre }x^2=4\\text{ dans }[0;5]',
		outcome: { kind: 'answer', exact: 'S = \\left\\{ 2 \\right\\}' }
	};
	const settings: ResoudreSettings = { lines: [line], from: '0', to: '2\\pi' };

	it('gardé puis relu', () => {
		const storage = new MemoryStorage();
		saveState(setResoudre({ ...emptyState(), preset: 'lycee' }, 'lycee', settings), storage);
		expect(loadState(storage).calculators.lycee.resoudre).toEqual(settings);
	});

	it('au collège : jamais relu (décision 11)', () => {
		const storage = new MemoryStorage();
		saveState(setResoudre({ ...emptyState(), preset: 'college' }, 'college', settings), storage);
		expect(loadState(storage).calculators.college.resoudre).toBeUndefined();
	});

	it('une borne forgée se vide seule ; une ligne forgée tombe ; 50 lignes au plus', () => {
		const storage = new MemoryStorage();
		const forgedLine = { input: '\\href{x}{y}', outcome: { kind: 'refusal', message: 'x' } };
		const many = Array.from({ length: MAX_SOLVE_LINES + 5 }, () => line);
		const forged = { lines: [forgedLine, ...many], from: '\\href{x}{y}', to: '5' };
		saveState(
			setResoudre({ ...emptyState(), preset: 'lycee' }, 'lycee', forged as ResoudreSettings),
			storage
		);
		const loaded = loadState(storage).calculators.lycee.resoudre;
		expect(loaded?.from).toBe('');
		expect(loaded?.to).toBe('5');
		expect(loaded?.lines).toHaveLength(MAX_SOLVE_LINES);
	});
});
