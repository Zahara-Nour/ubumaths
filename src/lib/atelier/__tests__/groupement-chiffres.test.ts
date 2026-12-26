/**
 * V341 : les réponses de la console groupent les chiffres par trois, règle du
 * BIPM (`mathAST/digit-grouping.ts`, espace dès 5 chiffres, chaque côté de la
 * virgule compté à part), comme les formules des énoncés.
 *
 * Seul l'AFFICHAGE est groupé : la valeur complète (`fullDecimal`, relue par
 * la calculatrice) et la réponse copiée restent sans espace, puisque la
 * console refuse `123 450 + 1` (David, 2026-12-22).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { CalcDesk, type Entry } from '../desk.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { answerToCopy } from '../copy-text';
import { simulateCommand } from '../simulate';
import { valueAnswerOf } from '../calcul';
import { displayLatex, displayText } from '#lib/mathAST/cli/core/decimal-comma.ts';

// =============================================================================
// Outils
// =============================================================================

/** L'espace fine insécable du texte : « 123 450 » ne se coupe pas en fin de ligne. */
const NNBSP = '\u202f';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
}

function answer(input: string, s: CalcSession = session()): CalcResult & { kind: 'calcul' } {
	const result = runInput(s, input);
	if (result.kind !== 'calcul') throw new Error(`${input} : ${result.kind}`);
	return result;
}

function lineOf(input: string): Entry {
	const desk = new CalcDesk(new Atelier(), new WebReplEngine());
	desk.submit(input);
	const entry = desk.entries.at(-1);
	if (entry === undefined) throw new Error(`aucune ligne pour ${input}`);
	return entry;
}

// =============================================================================
// Les fonctions d'affichage
// =============================================================================

describe('displayLatex : virgule à la française et chiffres groupés', () => {
	it.each([
		['123450', '123\\,450'],
		['1000.123456', '1000{,}123\\,456'],
		['1234', '1234'],
		['0.1234', '0{,}1234'],
		['-1048576', '-1\\,048\\,576'],
		['\\dfrac{100000}{3}', '\\dfrac{100\\,000}{3}'],
		// Déjà à la virgule (`fullPrecision`) : les décimales groupées depuis la virgule
		['0{,}123456', '0{,}123\\,456'],
		// Un code couleur n'est pas un nombre, ni des chiffres collés à une lettre
		['\\textcolor{#225588}{x}', '\\textcolor{#225588}{x}'],
		['u12345', 'u12345'],
		// Exposant, indice : pas des quantités (revue de V341)
		['x^{12345}', 'x^{12345}'],
		['u_{12345}', 'u_{12345}'],
		// La virgule du moteur SÉPARE : `(1.5,123456)` → `(1{,}5 ; 123\,456)`
		['(1.5,123456)', '(1{,}5 ; 123\\,456)']
	])('%s → %s', (latex, shown) => {
		expect(displayLatex(latex)).toBe(shown);
	});
});

describe('displayText : virgule à la française et chiffres groupés', () => {
	it.each([
		['123450', `123${NNBSP}450`],
		['1000.123456', `1000,123${NNBSP}456`],
		['1234', '1234'],
		['u12345 = 5', 'u12345 = 5'],
		// Revue de V341 : deux arguments, pas un décimal 2,123 45
		['root(2,12345)', `root(2,12${NNBSP}345)`],
		['gcd(12,123456)', `gcd(12,123${NNBSP}456)`],
		// Un texte déjà en français (une commande) : la virgule y est décimale
		['p ≈ 0,00055', `p ≈ 0,000${NNBSP}55`],
		['x^12345', 'x^12345'],
		['u_12345', 'u_12345']
	])('%s → %s', (text, shown) => {
		expect(displayText(text)).toBe(shown);
	});
});

// =============================================================================
// La console
// =============================================================================

describe('la réponse d’une ligne est groupée (V341)', () => {
	it('12345*10 → 123 450', () => {
		const result = answer('12345*10');
		expect(result.latex).toBe('123\\,450');
		expect(result.output).toBe(`123${NNBSP}450`);
	});

	it('0,123456+1000 → 1000,123 456', () => {
		expect(answer('0,123456+1000').latex).toBe('1000{,}123\\,456');
	});

	it('4 chiffres : pas d’espace (1234*1 → 1234)', () => {
		expect(answer('1234*1').latex).toBe('1234');
	});

	it('la valeur approchée est groupée, la valeur complète ne l’est pas', () => {
		const result = answer('100000/3');
		expect(result.alternative?.latex).toMatch(/33\\,333/);
		expect(result.fullDecimal ?? '').not.toMatch(/\\,/);
	});
});

describe('la réponse copiée reste sans espace', () => {
	it('12345*10 se copie 123450', () => {
		expect(answerToCopy(lineOf('12345*10'), false)).toEqual({ text: '123450', latex: '123450' });
	});

	it('une ligne sans formule se copie aux chiffres collés', () => {
		const copied = answerToCopy(lineOf('.stats 12345 ; 23456'), false);
		expect(copied?.text).toMatch(/17900,5|17 900,5|17900/);
		expect(copied?.text).not.toMatch(/\d\u202f\d/);
	});
});

// =============================================================================
// La carte d'une valeur
// =============================================================================

describe('la carte d’une valeur : texte sans LaTeX (revue de V341)', () => {
	it('la valeur approchée en clair, sans « \\, »', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'a', definition: '100000/3' });
		const answer = valueAnswerOf(atelier, 'a');
		expect(answer?.approximate).toBe(`≈ 33${NNBSP}333,3333`);
	});
});

// =============================================================================
// .simuler
// =============================================================================

describe('.simuler groupe ses effectifs (V341)', () => {
	it('« 2 : 50 xxx fois »', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'list', name: 'L', definition: '1;2' });
		atelier.create({ kind: 'list', name: 'M', definition: '1/2;1/2' });
		const result = simulateCommand(atelier, 'L M 100000', 4821);
		if (!result.ok) throw new Error(result.message);
		expect(result.text).toMatch(/^1 : \d{2} \d{3} fois/m);
		expect(result.text).toMatch(/^2 : \d{2} \d{3} fois/m);
	});
});
