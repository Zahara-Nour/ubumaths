/**
 * V192 (PR C10c du chantier `registre-reference`, Q-C10c-2 (a)) : un calcul hors
 * de l'ensemble de définition est refusé d'une phrase, celle que disait la
 * grille de l'Atelier — au lieu de recopier l'expression (`ln(0)` → `ln(0)`).
 * Une seule réponse : Calcul et la grille disent la même chose.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/conduite/line.ts';

const LOG = 'Le logarithme n’est défini que pour un nombre strictement positif.';
const NOT_REAL = 'Le résultat n’est pas un nombre réel.';

function refusal(line: string): string {
	const result = new WebReplEngine().executeTyped(line);
	expect(result.success).toBe(false);
	return result.output;
}

describe('V192 : le registre refuse un calcul hors du domaine', () => {
	it.each([
		['ln(0)', LOG],
		['ln(-1)', LOG],
		['log(0)', LOG],
		['ln(1-1)', LOG],
		['sqrt(-1)', NOT_REAL],
		['sqrt(-4)+1', NOT_REAL],
		['(-8)^(1/2)', NOT_REAL],
		['arcsin(2)', 'arcsin n’est défini que pour un nombre entre -1 et 1.'],
		['arccos(-3)', 'arccos n’est défini que pour un nombre entre -1 et 1.'],
		['tan(\\pi/2)', 'tan n’est pas définie en cette valeur (division par zéro).']
	])('%s', (line, phrase) => {
		expect(refusal(line)).toBe(phrase);
	});

	it('Calcul de l’Atelier refuse aussi ln(0)', () => {
		const outcome = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, 'ln(0)');
		expect(outcome.kind).toBe('refus');
		if (outcome.kind === 'refus') expect(outcome.message).toBe(LOG);
	});

	it.each(['ln(2)', 'sqrt(2)', 'arcsin(1)', '100!', '(-1)^(1/3)', 'cos(1)'])(
		'%s reste un calcul',
		(line) => {
			expect(new WebReplEngine().executeTyped(line).success).toBe(true);
		}
	);

	// Les nombres complexes restent des calculs (revue de `defauts-calcul-grille`)
	// … même avec une racine d'un négatif : le `i` du résultat en fait un calcul de
	// complexes, quel que soit l'ordre (revue de C10c)
	it.each(['2i', '(1+i)^2', '(2+3i)(1-i)', 'sqrt(-1)*i', 'sqrt(-1)+i', '2i+sqrt(-1)'])(
		'%s : un nombre complexe, pas un refus',
		(line) => {
			expect(new WebReplEngine().executeTyped(line).success).toBe(true);
		}
	);

	it('une expression à lettres n’est pas refusée : ln(x)', () => {
		expect(new WebReplEngine().executeTyped('ln(x)').success).toBe(true);
	});
});

/** Plusieurs saisies de l'Atelier dans une même session ; la réponse de la dernière. */
function runAll(...inputs: string[]) {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	let result = runInput(session, inputs[0]);
	for (const input of inputs.slice(1)) result = runInput(session, input);
	return result;
}

// Lot `mathast-refus-valeurs`, phase 0 de David du 2026-12-06
describe('V214 : un morceau hors du domaine refuse tout le calcul', () => {
	// Avant : 0, 0, 1 — le calcul exact simplifiait d'abord
	it.each([
		['0*ln(0)', LOG],
		['ln(-1)*0', LOG],
		['ln(0)-ln(0)', LOG],
		['ln(0)^0', LOG],
		['arcsin(2)*0', 'arcsin n’est défini que pour un nombre entre -1 et 1.']
	])('%s', (line, phrase) => {
		expect(refusal(line)).toBe(phrase);
	});

	it.each(['0*ln(2)', 'ln(3)-ln(3)', 'sqrt(2)^0'])('%s reste un calcul', (line) => {
		expect(new WebReplEngine().executeTyped(line).success).toBe(true);
	});

	// Revue : le décimal arrondit 2cos(π/3) en 1,0000000000000002 ; l'exact vaut 0
	it.each([
		['arccos(2cos(π/3))', '0'],
		['sqrt(1-2cos(π/3))', '0'],
		['sqrt(1-sin(π/4)^2-cos(π/4)^2)', '0']
	])('%s = %s, pas un refus sur un arrondi', (line, expected) => {
		const result = new WebReplEngine().executeTyped(line);
		expect(result.success).toBe(true);
		expect(result.output).toBe(expected);
	});

	// Revue : le chemin des égalités ne refusait pas (`0·ln(0) = 0` répondait true)
	it.each(['0*ln(0)=0', 'ln(0)=0', '0=ln(0)-ln(0)'])('l’égalité %s est refusée', (line) => {
		expect(refusal(line)).toBe(LOG);
	});

	it('2cos(π/3)=1 reste une égalité vraie', () => {
		expect(new WebReplEngine().executeTyped('2cos(π/3)=1').output).toBe('true');
	});
});

describe('V213 : une fonction d’un nombre complexe garde sa partie imaginaire', () => {
	// Avant : exp(i) → e, ln(2i) → ln(2), ln(i) → 0, log(i) → 0
	it('exp(i) répond e^i, comme e^(i)', () => {
		expect(new WebReplEngine().executeTyped('exp(i)').output).toBe('e^i');
		expect(new WebReplEngine().executeTyped('e^(i)').output).toBe('e^i');
	});

	it.each(['ln(2i)', 'ln(i)', 'log(i)'])('%s est refusé comme ln(-2)', (line) => {
		expect(refusal(line)).toBe(LOG);
	});

	// Revue : `|…|` d'un complexe est un réel positif, son logarithme existe
	it.each([
		['ln(abs(i))', '0'],
		['ln(abs(3+4i))', 'ln(|3+4i|)'] // comme main : le module n'est pas calculé sous ln
	])('%s = %s', (line, expected) => {
		expect(new WebReplEngine().executeTyped(line).output).toBe(expected);
	});

	it('exp(ln(2)+i) répond 2e^i', () => {
		expect(new WebReplEngine().executeTyped('exp(ln(2)+i)').output).toBe('2e^i');
	});

	// Revue : une exponentielle complexe se compare toujours (main : true)
	it.each([
		'e^(it)=e^(ti)',
		'e^(it)*e^(it)=e^(2it)',
		'(e^(it))^2=e^(2it)',
		'exp(i*t)=e^(i*t)',
		'exp(i*a)*exp(i*b)=exp(i*(a+b))'
	])('%s est vraie', (line) => {
		expect(new WebReplEngine().executeTyped(line).output).toBe('true');
	});

	it('exp(2) reste un calcul réel', () => {
		expect(new WebReplEngine().executeTyped('exp(2)').success).toBe(true);
	});
});

describe('V174 : une égalité avec une fonction appliquée à un non-entier', () => {
	// Avant : `false` dès que les membres n'étaient pas des entiers
	it.each([
		['f(1,5)=2,25', 'true'],
		['f(3/2)=9/4', 'true'],
		['f(1/2)=1/3', 'false'],
		['f(2)=4', 'true']
	])('f(x) = x^2 puis %s', (line, expected) => {
		const result = runAll('f(x)=x^2', line);
		expect('output' in result ? result.output : '').toBe(expected);
	});
});

describe('V193 : a mod b se lit mod(a ; b)', () => {
	// Avant : « Nombre « 3 » écrit après un facteur », « 7dmo-3 »
	it.each([
		['10 mod 3', '1'],
		['7 mod -3', '1'],
		['2+7 mod 3', '3'],
		['10 mod 3 * 2', '2'],
		['mod(10;3)', '1']
	])('%s = %s', (line, expected) => {
		expect(new WebReplEngine().executeTyped(line).output).toBe(expected);
	});
});

describe('V224 : un calcul avec i garde le contrôle de ses logarithmes', () => {
	const atelier = (line: string) =>
		runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);

	it.each(['i + ln(-1)', '2i*ln(-3)'])('%s : refusé comme ln(-1)', (line) => {
		const outcome = atelier(line);
		expect(outcome.kind).toBe('refus');
		expect('message' in outcome ? outcome.message : '').toBe(LOG);
	});

	it.each(['i + ln(2)', 'sqrt(-4)·i'])('%s : calcul de complexes, pas refusé', (line) => {
		expect(atelier(line).kind).not.toBe('refus');
	});
});

describe('V246 : dans un calcul avec i, ln(√(-4)) est refusé pour son logarithme', () => {
	const atelier = (line: string) =>
		runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	const messageOf = (line: string) => {
		const outcome = atelier(line);
		expect(outcome.kind).toBe('refus');
		return 'message' in outcome ? outcome.message : '';
	};

	it('i*ln(sqrt(-4)) : √(-4) vaut 2i, c’est le logarithme qui bloque', () => {
		expect(messageOf('i*ln(sqrt(-4))')).toBe(LOG);
	});

	it('ln(sqrt(-4)) sans i : la racine n’existe pas dans les réels', () => {
		expect(messageOf('ln(sqrt(-4))')).toBe(NOT_REAL);
	});

	it('i*ln(1/0) : la division par zéro garde sa phrase', () => {
		expect(messageOf('i*ln(1/0)')).toBe('Division par zéro.');
	});
});

// V275 (David, 2026-12-26) : `.simplifier \ln(-1/2)` écrivait `ln(-1)-ln(2)`
describe('V275 : `.simplifier` refuse aussi un calcul sans valeur', () => {
	const ZERO = 'Division par zéro.';

	/** La phrase d'une commande refusée : son `output` reste vide, l'erreur la porte. */
	function commandRefusal(line: string): string | undefined {
		const result = new WebReplEngine().executeTyped(line);
		expect(result.success).toBe(false);
		return result.error?.message;
	}

	it.each([
		['\\ln(-1/2)', LOG],
		['e^{\\ln(-1/2)}', LOG],
		['\\ln(0)', LOG],
		['x+\\ln(-2)', LOG],
		['\\sqrt{-4}', NOT_REAL],
		['2/0', ZERO],
		['x+2/0', ZERO],
		['2/(3-3)', ZERO],
		['x/(\\sqrt{4}-2)', ZERO],
		['0^{-1}', ZERO],
		// Revue : ces écritures passaient encore
		['1/(x-x)', ZERO],
		['\\arcsin(2)+1/0', ZERO],
		['(-9)^{1/2}', NOT_REAL],
		['x+(-4)^{1,5}', NOT_REAL],
		['\\arcsin(2)+x', 'arcsin n’est défini que pour un nombre entre -1 et 1.']
	])('.simplify %s', (expression, phrase) => {
		expect(commandRefusal(`.simplify ${expression}`)).toBe(phrase);
	});

	it.each(['\\ln(-1/2)', '2/0'])('l’Atelier dit la même phrase pour %s', (expression) => {
		const outcome = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			`.simplifier ${expression}`
		);
		expect(outcome.kind).toBe('refus');
		if (outcome.kind === 'refus')
			expect(outcome.message).toBe(commandRefusal(`.simplify ${expression}`));
	});

	it.each([
		'\\ln(1/2)',
		'\\ln(-x/2)',
		'\\sqrt{-x}',
		'1/x-1/x',
		'0/2',
		'\\sqrt{-4}i',
		'\\ln(x)/\\ln(x)',
		// Revue : l'argument est positif, mais vaut 0 en décimal
		'\\ln(10^{-400})',
		'\\ln(\\sqrt{10^{20}+1}-10^{10})',
		'(-8)^{1/3}',
		'(-4)^{1/2}i',
		// Ces deux-là restent écrits, une note de l'Atelier dit pourquoi (outil 122)
		'\\arcsin(2)',
		'(1,5)!'
	])('.simplify %s répond toujours', (expression) => {
		expect(new WebReplEngine().executeTyped(`.simplify ${expression}`).success).toBe(true);
	});
});
