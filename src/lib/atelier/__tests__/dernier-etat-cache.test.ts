/**
 * Le dernier état caché du registre (registre-reference, étape C, PR C9a) : le mode
 * exact / décimal et la dernière réponse (dernière expression, dernière grandeur).
 *
 * Phase 0 validée par David le 2026-12-05 (« je valide ») : le mode passe dans la
 * mémoire des objets, comme l'unité d'angle (ADR 0048) ; la dernière réponse aussi
 * (Q-C9-1 (a)) ; le registre les lit dans le contexte de calcul et ne retient rien
 * (C9-N6) ; `pnpm math` répond comme l'Atelier (C9-N2, C9-N5).
 *
 * Rouge avant le code, par la sonde (journal, « PR C9 — phase 0 ») : le mode et la
 * dernière réponse vivaient dans le moteur — un moteur neuf sur la même mémoire les
 * perdait ; `pnpm math` refusait `.mode décimal` et répondait en anglais ; `.texte`
 * nu y reprenait la dernière expression.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { valueAnswerOf, type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { createSession, runLine, type TerminalSession } from '#lib/math-terminal/session.ts';
import type { CalculationContext } from '#lib/mathAST/cli/core/calculation-context.ts';

const EXACT = 'Mode exact : les résultats restent exacts (fractions, racines).';
const DECIMAL = 'Mode décimal : les résultats sont donnés en valeur approchée.';
const MODE_USAGE = 'Écris « .mode exact » ou « .mode décimal ».';
const NO_QUANTITY =
	"Il n'y a pas de grandeur à convertir : calcule d'abord une grandeur, par exemple 12[km]+300[m].";

function atelierSession(atelier = new Atelier()): CalcSession {
	return { atelier, engine: new WebReplEngine(), seed: () => 1 };
}

/** L'Atelier : la phrase, ou « REFUS: … ». */
function inAtelier(made: CalcSession, line: string): string {
	const result = runInput(made, line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind === 'commande' || result.kind === 'calcul') return result.output;
	return result.kind;
}

function atelierAnswers(lines: readonly string[], made = atelierSession()): string[] {
	return lines.map((line) => inAtelier(made, line));
}

function inTerminal(made: TerminalSession, line: string): string {
	return runLine(made, line).text;
}

function terminalAnswers(lines: readonly string[], made = createSession()): string[] {
	return lines.map((line) => inTerminal(made, line));
}

describe('le mode exact / décimal, tenu par la mémoire (C9-N1, C9-N2)', () => {
	it('Atelier : les réponses d’aujourd’hui', () => {
		expect(
			atelierAnswers(['.mode décimal', '1/3', '.mode', '.mode exact', '1/3', '.décimal', '2/3'])
		).toEqual([
			DECIMAL,
			'≈ 0,3333',
			`Mode actuel : décimal. ${DECIMAL} Pour changer : .mode exact.`,
			EXACT,
			'1/3',
			DECIMAL,
			'≈ 0,6667'
		]);
	});

	it('Atelier : le mode est dans la mémoire, un autre moteur le lit', () => {
		const made = atelierSession();
		inAtelier(made, '.mode décimal');
		expect(made.atelier.memory.calcMode).toBe('decimal');
		expect(made.atelier.calcMode).toBe('decimal');
		expect(inAtelier(atelierSession(made.atelier), '1/3')).toBe('≈ 0,3333');
	});

	it('Atelier : la carte d’une mesure suit le mode de la mémoire', () => {
		const made = atelierSession();
		inAtelier(made, 'a = 1/3');
		expect(valueAnswerOf(made.atelier, 'a')?.text).toBe('1/3');
		inAtelier(made, '.mode décimal');
		expect(valueAnswerOf(made.atelier, 'a')?.text).toBe('≈ 0,3333');
	});

	it('pnpm math : les phrases de l’Atelier', () => {
		expect(
			terminalAnswers(['.mode', '.mode décimal', '1/3', '.mode', '.exact', '1/3', '.décimal'])
		).toEqual([
			`Mode actuel : exact. ${EXACT} Pour changer : .mode décimal.`,
			DECIMAL,
			'≈ 0,3333',
			`Mode actuel : décimal. ${DECIMAL} Pour changer : .mode exact.`,
			EXACT,
			'1/3',
			DECIMAL
		]);
	});

	it('pnpm math : le mode est dans la mémoire de la session', () => {
		const made = createSession();
		inTerminal(made, '.mode decimal');
		expect(made.memory.calcMode).toBe('decimal');
	});

	it('C9-E1 : un mode inconnu, la même phrase partout', () => {
		expect(atelierAnswers(['.mode bidule'])).toEqual([`REFUS: ${MODE_USAGE}`]);
		expect(terminalAnswers(['.mode bidule'])).toEqual([MODE_USAGE]);
	});
});

describe('la dernière expression, tenue par la mémoire (C9-N3, C9-N5)', () => {
	it('Atelier : une commande nue reprend le dernier calcul, même après une définition', () => {
		const made = atelierSession();
		inAtelier(made, 'x^2 + 2x + 1');
		inAtelier(made, 'a = 3');
		expect(inAtelier(made, '.hash')).toBe('Hash: V(x)^2+2*V(x)+1');
		expect(inAtelier(made, '.arbre')).toMatch(/^Addition/);
		expect(inAtelier(made, '.simplifier')).toMatch(/^Simplified: x\^2\+2x\+1/);
	});

	it('Atelier : un autre moteur sur la même mémoire la retrouve', () => {
		const made = atelierSession();
		inAtelier(made, 'x^2 + 2x + 1');
		expect(inAtelier(atelierSession(made.atelier), '.hash')).toBe('Hash: V(x)^2+2*V(x)+1');
	});

	it('C9-L1 : la carte d’une mesure ne la change pas', () => {
		const made = atelierSession();
		inAtelier(made, 'x^2 + 1');
		inAtelier(made, 'b = 7');
		valueAnswerOf(made.atelier, 'b');
		expect(inAtelier(made, '.hash')).toBe('Hash: V(x)^2+1');
	});

	it('pnpm math : la reprend aussi, d’une ligne à l’autre', () => {
		// Écrite comme l'Atelier depuis l'étape D (une seule conduite)
		expect(terminalAnswers(['x^2 + 2x + 1', 'a = 3', '.hash'])).toEqual([
			'x^2+2x+1',
			'a = 3',
			'Hash: V(x)^2+2*V(x)+1'
		]);
	});

	it('C9-N5 : `.latex`, `.texte` nus et `.équivalent` à un membre, refusés comme dans l’Atelier', () => {
		const lines = ['x^2 + 2x + 1', '.latex', '.texte', '.équivalent (x+1)^2'];
		const refusals = [
			"Écris l'expression après la commande : « .latex x^2/2 ».",
			"Écris l'expression après la commande : « .texte x^2/2 ».",
			'Écris « et » entre les deux expressions : .équivalent (x+1)^2 et x^2+2x+1'
		];
		expect(atelierAnswers(lines).slice(1)).toEqual(refusals.map((r) => `REFUS: ${r}`));
		expect(terminalAnswers(lines).slice(1)).toEqual(refusals);
	});
});

describe('la dernière grandeur, tenue par la mémoire (C9-N4)', () => {
	it('Atelier : `.convertir` reprend la dernière grandeur', () => {
		expect(
			atelierAnswers([
				'3 km',
				'.convertir m',
				'2',
				'.convertir m',
				'2 h 30 min',
				'.convertir min',
				'3 km en m',
				'.convertir hm'
			])
		).toEqual([
			'3 km',
			'3 km = 3000 m',
			'2',
			`REFUS: ${NO_QUANTITY}`,
			'2 h 30 min',
			'2 h 30 min = 150 min',
			'3 km = 3000 m',
			'3 km = 30 hm'
		]);
	});

	it('Atelier : un autre moteur sur la même mémoire la retrouve', () => {
		const made = atelierSession();
		inAtelier(made, '5 km');
		expect(inAtelier(atelierSession(made.atelier), '.convertir m')).toBe('5 km = 5000 m');
	});

	it('C9-L1 : une conversion refusée ne la change pas', () => {
		expect(atelierAnswers(['5 km', '3 en m', '.convertir m'])).toEqual([
			'5 km',
			"REFUS: « 3 » n'est pas une grandeur : il n'y a rien à convertir en m.",
			'5 km = 5000 m'
		]);
	});

	it('pnpm math : pareil', () => {
		expect(terminalAnswers(['3[km]', '.convertir m', '2', '.convertir m'])).toEqual([
			'3 km',
			'3 km = 3000 m',
			'2',
			NO_QUANTITY
		]);
	});
});

describe('le registre ne retient rien (C9-N6)', () => {
	const empty = calculationContextOf(new Atelier().memory);
	const decimal: CalculationContext = { ...empty, mode: 'decimal' };

	it('le mode est celui du contexte, à chaque appel', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('1/3', decimal).output).toBe('≈ 0,3333');
		expect(engine.executeTyped('1/3', empty).output).toBe('1/3');
		const set = engine.executeTyped('.mode decimal', empty);
		expect(set.mode).toBe('decimal');
		expect(engine.executeTyped('1/3', empty).output).toBe('1/3');
	});

	it('la dernière réponse est celle du contexte, et le registre rend la nouvelle', () => {
		const engine = new WebReplEngine();
		const first = engine.executeTyped('x^2 + 1', empty);
		expect(first.lastAnswer?.expression).toBeDefined();
		const withPrevious: CalculationContext = { ...empty, previous: first.lastAnswer };
		expect(engine.executeTyped('.hash', withPrevious).output).toBe('Hash: V(x)^2+1');
		engine.executeTyped('x^3', empty);
		expect(engine.executeTyped('.hash', withPrevious).output).toBe('Hash: V(x)^2+1');
		const quantity = engine.executeTyped('3[km]', empty);
		expect(
			engine.executeTyped('.convert m', { ...empty, previous: quantity.lastAnswer }).output
		).toBe('3 km = 3000 m');
		expect(engine.executeTyped('.convert m', empty).success).toBe(false);
	});
});

describe('le mode de la console ne touche ni la grille ni le tableau (revue de C9a)', () => {
	function shown(atelier: Atelier, column: number, row: number): string {
		const value = atelier.cellValue(column, row);
		return value.kind === 'number' ? value.shown : value.kind;
	}

	it('une case `=1/3` posée en mode décimal reste exacte', () => {
		const made = atelierSession();
		inAtelier(made, '.mode décimal');
		made.atelier.editCells([{ column: 0, row: 1, text: '=1/3' }]);
		expect(shown(made.atelier, 0, 1)).toBe('1/3');
	});

	it('`.tabuler` en mode décimal tabule comme en exact', () => {
		const made = atelierSession();
		inAtelier(made, 'f(x) = x^2');
		inAtelier(made, '.mode décimal');
		expect(inAtelier(made, '.tabuler f de 1/3 à 1 pas 1/3')).toContain('3 lignes');
		expect(shown(made.atelier, 1, 1)).toBe('1/9');
	});
});
