/**
 * `.seuil` et `.somme` d'une suite au registre (K10b du chantier calculatrice).
 *
 * Phase 0 de K10 validée par David le 2026-12-06 : Q-K10-5 (a) — le premier n,
 * depuis le premier terme, termes calculés un par un, « Pas atteint avant
 * n = 1000. » au-delà ; Q-K10-6 (a) — `somme u de 0 à 10`, exacte si les termes
 * le sont, approchée sinon, mille termes au plus. Comportements K10b-N1 à E1
 * (journal, « K10b — seuil et somme »).
 *
 * Rouge avant le code (sonde de la phase 0) : le registre ne connaissait ni
 * `.seuil` ni `.somme` (« Commande inconnue »), et `.résoudre u(n) > 5,99` d'une
 * récurrente était refusé.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

const SETUP = [
	'a = 2',
	'f(x) = x^2',
	'p(n) = 2n+1',
	'h(n+1) = 0,5h(n)',
	'h(0) = 1',
	'q(n+1) = q(n)/3',
	'q(0) = 1',
	't(n+1) = t(n)/3 + 1',
	't(0) = 1',
	'v(n+1) = 2v(n)+1',
	'v(0) = 3',
	's(n+1) = s(n)+2',
	's(1) = 5',
	'w(n+1) = sqrt(w(n)+2)',
	'w(0) = 0',
	'g(n+1) = g(n)^2',
	'g(0) = 2',
	'r(n) = 1/n'
];

let made: CalcSession | null = null;

/** La session du décor, faite une fois : le registre ne garde rien entre deux lignes. */
function session(): CalcSession {
	if (made !== null) return made;
	made = { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
	for (const step of SETUP) {
		const result = runInput(made, step);
		if (result.kind === 'refus') throw new Error(`${step} : ${result.message}`);
	}
	return made;
}

/** Le registre seul, par sa porte, avec le contexte de l'Atelier : la sortie, ou « REFUS: … ». */
function inRegistry(line: string): string {
	const current = session();
	const result = current.engine.executeTyped(
		resolveCommand(line),
		calculationContextOf(current.atelier.memory)
	);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

describe('.seuil : le premier rang où la condition est vraie (K10b-N1)', () => {
	it('une récurrente : n, puis les deux termes qui l’encadrent', () => {
		expect(inRegistry('.seuil h(n) < 0,01').split('\n')).toEqual([
			'n = 7',
			'h(6) = 0,015625 et h(7) = 0,0078125.'
		]);
		expect(inRegistry('.seuil v(n) > 100').split('\n')).toEqual([
			'n = 5',
			'v(4) = 63 et v(5) = 127.'
		]);
	});

	it('une suite explicite, et les comparateurs ⩽ ⩾ ≤ ≥ <= >=', () => {
		expect(inRegistry('.seuil p(n) > 50')).toMatch(/^n = 25\n/);
		expect(inRegistry('.seuil p(n) ⩾ 51')).toMatch(/^n = 25\n/);
		expect(inRegistry('.seuil p(n) >= 51')).toMatch(/^n = 25\n/);
		expect(inRegistry('.seuil p(n) ≥ 51')).toMatch(/^n = 25\n/);
		expect(inRegistry('.seuil v(n) ≤ 3')).toMatch(/^n = 0\n/);
	});

	it('la comparaison est exacte quand les termes le sont (K10b-N2)', () => {
		expect(inRegistry('.seuil q(n) <= 1/27')).toMatch(/^n = 3\n/);
		expect(inRegistry('.seuil q(n) ⩽ 1/27')).toMatch(/^n = 3\n/);
		expect(inRegistry('.seuil q(n) < 1/27')).toMatch(/^n = 4\n/);
		expect(inRegistry('.seuil h(n) <= 0,125')).toMatch(/^n = 3\n/);
	});

	it('plusieurs suites, n, une valeur gardée dans la condition', () => {
		expect(inRegistry('.seuil v(n) > 50h(n)').split('\n')).toEqual([
			'n = 2',
			'v(1) = 7, h(1) = 0,5 et v(2) = 15, h(2) = 0,25.'
		]);
		expect(inRegistry('.seuil v(n) > 100a')).toMatch(/^n = 6\n/);
		expect(inRegistry('.seuil p(n) > n + 10')).toMatch(/^n = 10\n/);
		expect(inRegistry('.seuil v_n > 100')).toMatch(/^n = 5\n/);
	});

	it('vraie dès le premier terme : ce rang, une seule valeur dessous (K10b-L2)', () => {
		expect(inRegistry('.seuil v(n) > 20n').split('\n')).toEqual(['n = 0', 'v(0) = 3.']);
		expect(inRegistry('.seuil s(n) > 0').split('\n')).toEqual(['n = 1', 's(1) = 5.']);
	});

	it('un terme non exact : la comparaison approchée, le terme écrit « ≈ »', () => {
		const [answer, note] = inRegistry('.seuil w(n) > 1,99').split('\n');
		expect(answer).toBe('n = 4');
		expect(note).toMatch(/^w\(3\) ≈ 1,96\d* et w\(4\) ≈ 1,99\d*\.$/);
	});

	it('pas atteint en mille termes (K10b-L1)', () => {
		expect(inRegistry('.seuil h(n) < 0')).toBe('REFUS: Pas atteint avant n = 1000.');
		// La suite commence au rang 1 : mille termes vont jusqu'à s(1000)
		expect(inRegistry('.seuil s(n) > 100000')).toBe('REFUS: Pas atteint avant n = 1001.');
	});

	it('un terme trop grand en chemin : pas atteint, et pourquoi (K10b-L1)', () => {
		expect(inRegistry('.seuil g(n) < 0')).toMatch(
			/^REFUS: Pas atteint avant n = (\d+) : g\(\1\) est trop grand pour être calculé\.$/
		);
	});

	it('mille termes en une passe : rapide, même en fractions', () => {
		const start = performance.now();
		expect(inRegistry('.seuil t(n) > 2')).toBe('REFUS: Pas atteint avant n = 1000.');
		expect(performance.now() - start).toBeLessThan(3000);
	});

	it('une condition coûteuse en fractions : les flottants tranchent (revue de K10b)', () => {
		const start = performance.now();
		expect(inRegistry('.seuil t(n)^n > 10^300')).toBe('REFUS: Pas atteint avant n = 1000.');
		expect(performance.now() - start).toBeLessThan(3000);
	});

	it('une fraction dans la note reçoit son arrondi', () => {
		expect(inRegistry('.seuil t(n) > 1,4')).toMatch(/^n = \d+\nt\(\d+\) = \d+\/\d+ ≈ 1,\d+ et /);
	});

	it('un terme explicite sans valeur ne fait pas tout échouer (revue de K10b)', () => {
		expect(inRegistry('.seuil r(n) < 0,01')).toMatch(/^n = 101\n/);
		expect(inRegistry('.somme r de 1 à 2')).toBe('3/2');
	});

	it('les refus, en français (K10b-E1)', () => {
		expect(inRegistry('.seuil h(n) = 3')).toBe(
			'REFUS: Un seuil compare avec <, >, ⩽ ou ⩾ : écris par exemple .seuil u(n) < 0,01.'
		);
		expect(inRegistry('.seuil 1 < h(n) < 2')).toBe(
			'REFUS: Un seuil a un seul comparateur : .seuil u(n) < 0,01.'
		);
		expect(inRegistry('.seuil h(n+1) < 0,01')).toBe(
			'REFUS: Le seuil compare les termes de rang n : écris h(n), pas h(n+1).'
		);
		expect(inRegistry('.seuil 2 < 3')).toBe(
			'REFUS: La condition cite les termes d’une suite : .seuil u(n) < 0,01, par exemple.'
		);
		expect(inRegistry('.seuil h(n) < k')).toBe('REFUS: « k » n’a pas de valeur.');
		expect(inRegistry('.seuil')).toBe('REFUS: Écris par exemple .seuil u(n) < 0,01.');
	});
});

describe('.somme : u(A) + … + u(B) (K10b-N3)', () => {
	it('exacte si tous les termes le sont', () => {
		expect(inRegistry('.somme t de 0 à 4')).toBe('547/81');
		expect(inRegistry('.somme p de 0 à 10')).toBe('121');
		// Une suite écrite avec des décimaux : la somme aussi
		expect(inRegistry('.somme h de 0 à 3')).toBe('1,875');
		expect(inRegistry('.somme v de 0 à 4')).toBe(String(3 + 7 + 15 + 31 + 63));
	});

	it('u(n), u_n, et des bornes valuées', () => {
		expect(inRegistry('.somme p(n) de 1 à a')).toBe('8');
		expect(inRegistry('.somme p_n de 0 à 2')).toBe('9');
		expect(inRegistry('.somme s de 1 à 3')).toBe(String(5 + 7 + 9));
	});

	it('un terme non exact : la somme approchée', () => {
		expect(inRegistry('.somme w de 0 à 2')).toMatch(/^≈ 3,26\d*$/);
	});

	it('mille termes au plus ; mille, en une passe (K10b-L2)', () => {
		expect(inRegistry('.somme p de 0 à 999')).toBe(String(1000 * 1000));
		expect(inRegistry('.somme p de 0 à 1000')).toBe(
			'REFUS: Cette somme aurait 1001 termes, au plus 1000.'
		);
		const start = performance.now();
		expect(inRegistry('.somme t de 0 à 999')).toMatch(/^\d+\/\d+$|^≈/);
		expect(performance.now() - start).toBeLessThan(3000);
	});

	it('les refus, en français (K10b-E1)', () => {
		expect(inRegistry('.somme s de 0 à 3')).toBe(
			'REFUS: s commence au rang 1 : la somme part de 1 au plus tôt.'
		);
		expect(inRegistry('.somme p de 0,5 à 3')).toBe(
			'REFUS: Un rang est un nombre entier : écris par exemple .somme u de 0 à 10.'
		);
		expect(inRegistry('.somme p de 5 à 3')).toBe('REFUS: La fin doit être après le début.');
		expect(inRegistry('.somme f de 0 à 3')).toBe(
			'REFUS: On somme les termes d’une suite : « f » n’en est pas une.'
		);
		expect(inRegistry('.somme z de 0 à 3')).toBe(
			'REFUS: « z » n’existe pas : définis-la d’abord, par exemple z(n) = 2n + 1.'
		);
		expect(inRegistry('.somme 2n+1 de 0 à 10')).toBe(
			'REFUS: On somme les termes d’une suite nommée : définis-la d’abord, par exemple u(n) = 2n+1, puis .somme u de 0 à 10.'
		);
		expect(inRegistry('.somme p')).toBe('REFUS: Écris par exemple .somme u de 0 à 10.');
		expect(inRegistry('.somme p de 0 à k')).toBe('REFUS: « k » n’a pas de valeur.');
	});
});

describe('par l’Atelier et par pnpm math', () => {
	it('l’Atelier répond par le registre', () => {
		const result = runInput(session(), '.seuil v(n) > 100');
		expect(result.kind).toBe('commande');
		if (result.kind === 'commande') expect(result.output).toContain('n = 5');
		const sum = runInput(session(), '.somme p de 0 à 10');
		expect(sum.kind === 'commande' || sum.kind === 'calcul').toBe(true);
	});

	it('pnpm math aussi', () => {
		const terminal = createSession();
		for (const step of ['u(n+1) = 0,5u(n)', 'u(0) = 1']) runLine(terminal, step);
		expect(runLine(terminal, '.seuil u(n) < 0,01').text).toContain('n = 7');
		expect(runLine(terminal, '.somme u de 0 à 2').text).toContain('1,75');
	});
});
