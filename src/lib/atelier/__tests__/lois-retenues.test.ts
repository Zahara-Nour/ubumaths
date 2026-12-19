/**
 * L'atelier RETIENT la loi d'une variable aléatoire (décision de David,
 * 2026-10-09) : après `.binomiale X 10 0,3`, `P(X ⩽ 3)` tapé seul dans Calcul
 * se calcule — même texte, mêmes valeurs que la ligne de la loi. Aucune liste
 * créée (Q142) ; rien de rangé d'une visite à l'autre.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { ATELIER_STATE_VERSION } from '../persistence';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** Taper les lignes dans l'ordre ; rend le résultat de la dernière */
function typed(s: CalcSession, ...inputs: string[]) {
	let result = runInput(s, inputs[0]);
	for (const input of inputs.slice(1)) result = runInput(s, input);
	return result;
}

/** La sortie d'une ligne qui doit se calculer */
function output(s: CalcSession, input: string): string {
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('commande');
	return result.kind === 'commande' ? result.output : '';
}

function refusal(s: CalcSession, input: string): string {
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

/** La ligne de probabilité que donne la commande de loi, option comprise */
function lawLine(command: string): string {
	const result = runInput(session(), command);
	if (result.kind !== 'commande') throw new Error(JSON.stringify(result));
	const scene = result.chart as LawScene;
	return scene.indicators[scene.indicators.length - 1];
}

describe('P(X ⩽ 3) après .binomiale X 10 0,3', () => {
	it('se calcule : 0,6496 ≈ 0,650, la ligne même de la loi', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		const line = output(s, 'P(X ⩽ 3)');
		expect(line).toContain('≈ 0,650');
		expect(line).toBe(lawLine('.binomiale X 10 0,3 P(X ⩽ 3)'));
	});

	it.each([
		'P(X ⩽ 3)',
		'P(X ≤ 3)',
		'P(X <= 3)',
		'P(X\\leqslant 3)',
		'P(X\\leq 3)',
		'P(X\\le 3)',
		'P\\left(X\\leqslant3\\right)',
		'P(X<4)'
	])('%s : le même événement, la même valeur', (input) => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(output(s, input)).toContain('≈ 0,650');
	});

	it.each(['P(X ⩾ 3)', 'P(X ≥ 3)', 'P(X >= 3)', 'P(X\\geqslant 3)', 'P(X\\geq 3)', 'P(X>2)'])(
		'%s : le complémentaire',
		(input) => {
			const s = session();
			runInput(s, '.binomiale X 10 0,3');
			expect(output(s, input)).toContain(
				lawLine('.binomiale X 10 0,3 P(X ⩾ 3)').replace(/^.* (≈|=) /, '')
			);
		}
	);

	it('P(2 ⩽ X ⩽ 5) et P(X = 2)', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(output(s, 'P(2 ⩽ X ⩽ 5)')).toBe(lawLine('.binomiale X 10 0,3 P(2 ⩽ X ⩽ 5)'));
		expect(output(s, 'P(X = 2)')).toBe(lawLine('.binomiale X 10 0,3 P(X = 2)'));
	});
});

describe('les autres lois retenues', () => {
	it('.geometrique : la conditionnelle P(X > 5 | X > 2)', () => {
		const s = session();
		runInput(s, '.geometrique X 0,2');
		expect(output(s, 'P(X > 5 | X > 2)')).toBe(lawLine('.geometrique X 0,2 P(X > 5 | X > 2)'));
	});

	it('.exponentielle, saisie LaTeX et virgule décimale', () => {
		const s = session();
		runInput(s, '.exponentielle T 0,5');
		expect(output(s, 'P\\left(T\\leqslant2\\right)')).toBe(
			lawLine('.exponentielle T 0,5 P(T ⩽ 2)')
		);
		expect(output(s, 'P(T ⩽ 1{,}5)')).toBe(lawLine('.exponentielle T 0,5 P(T ⩽ 1,5)'));
	});

	it('.uniforme discrète et à densité', () => {
		const s = session();
		runInput(s, '.uniforme X 1 6');
		expect(output(s, 'P(X ⩽ 2)')).toBe(lawLine('.uniforme X 1 6 P(X ⩽ 2)'));
		runInput(s, '.uniforme Y [0 ; 10]');
		expect(output(s, 'P(2 ⩽ Y ⩽ 5)')).toBe('P(2 ⩽ Y ⩽ 5) = 3/10 = 0,3');
	});

	it('deux variables gardées chacune avec sa loi', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		runInput(s, '.exponentielle T 0,5');
		expect(output(s, 'P(X ⩽ 3)')).toContain('≈ 0,650');
		expect(output(s, 'P(T ⩽ 2)')).toBe(lawLine('.exponentielle T 0,5 P(T ⩽ 2)'));
	});
});

describe('redéfinir, oublier, refuser', () => {
	it('une nouvelle loi de X remplace l’ancienne', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		runInput(s, '.geometrique X 0,2');
		expect(output(s, 'P(X ⩽ 3)')).toBe(lawLine('.geometrique X 0,2 P(X ⩽ 3)'));
	});

	it('une commande refusée ne remplace rien', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(typed(s, '.geometrique X 2').kind).toBe('refus');
		expect(output(s, 'P(X ⩽ 3)')).toContain('≈ 0,650');
	});

	it('une variable sans loi : refus qui dit comment la définir', () => {
		expect(refusal(session(), 'P(X ⩽ 3)')).toBe(
			'X n’a pas de loi : définis-la avec une commande de loi (.binomiale, .geometrique, .uniforme, .exponentielle, .normale, .poisson, .student, .khideux, .fisher, .gamma, .bêta, .hypergéométrique, .loi), par exemple .normale X 0 1'
		);
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(refusal(s, 'P(Y ⩽ 3)')).toContain('Y n’a pas de loi : définis-la');
	});

	it('vider l’atelier oublie les lois', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		s.atelier.restore({ version: ATELIER_STATE_VERSION, objects: [] });
		expect(refusal(s, 'P(X ⩽ 3)')).toContain('X n’a pas de loi');
	});

	it('un événement mal écrit : le message du bloc, sans « Ligne N »', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		const message = refusal(s, 'P(5 ⩽ X ⩽ 2)');
		expect(message).not.toMatch(/Ligne \d/);
		expect(message).toContain('bornes dans l’ordre');
	});

	// V187 (David, 2026-12-04) : un nom, un objet — avant, la loi se posait à côté de X
	it('X déjà objet de l’atelier : la loi est refusée, X reste tel quel', () => {
		const s = session();
		runInput(s, 'X = 5');
		expect(refusal(s, '.binomiale X 10 0,3')).toBe(
			'X est déjà une valeur : choisis une autre lettre pour la variable aléatoire'
		);
		expect(s.atelier.lawOf('X')).toBeUndefined();
		expect(s.atelier.get('X')?.definition).toBe('5');
	});

	// V202 (David, 2026-12-04, choix A) : le miroir de V187 — X ne devient pas
	// une valeur à côté de sa loi, qui servait encore à P(X ⩽ 3)
	it.each(['X = 5', 'X = 1;2;3', 'X(t) = 2t'])(
		'%s après la loi : refusé, la loi reste',
		(input) => {
			const s = session();
			runInput(s, '.binomiale X 10 0,3');
			expect(refusal(s, input)).toBe(
				'X est déjà une variable aléatoire (X suit B(10 ; 0,3)) : choisis une autre lettre'
			);
			expect(s.atelier.get('X')).toBeUndefined();
			expect(output(s, 'P(X ⩽ 3)')).toContain('≈ 0,650');
		}
	);

	it('retaper une loi sur X la remplace', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(output(s, '.binomiale X 20 0,5')).toBe('X suit B(20 ; 0,5)');
		expect(output(s, 'E(X)')).toBe('E(X) = 10');
	});

	it('aucune liste créée (Q142)', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		runInput(s, 'P(X ⩽ 3)');
		expect(s.atelier.objects).toEqual([]);
	});
});

describe('grandeurs et questions tapées seules (V187, V191)', () => {
	it('E(X), V(X), σ(X) lisent la loi retenue', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(output(s, 'E(X)')).toBe('E(X) = 3');
		expect(output(s, 'V(X)')).toBe('V(X) = 2,1');
		expect(output(s, 'σ(X)')).toBe('σ(X) ≈ 1,45');
		expect(output(s, '\\sigma(X)')).toBe('σ(X) ≈ 1,45');
	});

	it('E(X) sans loi : le refus de P(X ⩽ 3)', () => {
		expect(refusal(session(), 'E(X)')).toContain('X n’a pas de loi');
	});

	it('la fonction E de l’élève gagne', () => {
		const result = typed(session(), 'E(x) = 2x', '.binomiale X 10 0,3', 'E(X)');
		expect(result.kind).toBe('calcul');
		expect('output' in result && result.output).toBe('2X');
	});

	it('plusieurs questions séparées par « ; » : une ligne chacune', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(output(s, 'P(X ⩽ 3) ; P(X ⩽ 4) ; E(X)')).toBe(
			'P(X ⩽ 3) ≈ 0,650\nP(X ⩽ 4) ≈ 0,850\nE(X) = 3'
		);
	});

	it('une question refusée : le refus de la première', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(refusal(s, 'P(X ⩽ 3) ; P(Y ⩽ 4)')).toContain('Y n’a pas de loi');
	});

	it('un « ; » dans P(…) : toujours une seule probabilité, refusée', () => {
		const s = session();
		runInput(s, '.binomiale X 10 0,3');
		expect(refusal(s, 'P(X ⩽ 3 ; X ⩽ 4)')).toBe(
			'Écris une seule probabilité, par exemple P(X ⩽ 3)'
		);
	});

	it('la fonction E de l’élève mêlée à une probabilité : refus clair', () => {
		const result = typed(session(), 'E(x) = 2x', '.binomiale X 10 0,3', 'E(X) ; P(X ⩽ 1,5)');
		expect(result.kind).toBe('refus');
		expect('message' in result && result.message).toBe(
			'E est une de tes fonctions : écris E(…) sur sa propre ligne'
		);
	});

	it('une loi sur un nom de liste : refus', () => {
		const s = session();
		runInput(s, 'L = 1;2;3');
		expect(refusal(s, '.binomiale L 10 0,3')).toBe(
			'L est déjà une liste : choisis une autre lettre pour la variable aléatoire'
		);
	});
});
