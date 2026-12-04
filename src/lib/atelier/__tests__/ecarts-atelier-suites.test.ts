/**
 * Lot d'écarts `atelier-suites` : V161, V167, V176, V177 (phase 0 validée par
 * David le 2026-12-04, journal `docs/wip/ecarts-atelier-suites-progress.md`).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcSession } from '../calcul';

/** Une ligne tapée, ou un réglage fait sur la carte de la suite. */
type Step =
	string | { readonly name: string; readonly firstIndex?: number; readonly firstTerm?: string };

function atelier(setup: readonly Step[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const step of setup) {
		if (typeof step === 'string') {
			runInput(s, step);
			continue;
		}
		const { name, ...patch } = step;
		const set = s.atelier.setSequence(name, patch);
		if (!set.ok) throw new Error(set.message);
	}
	return s;
}

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function answer(s: CalcSession, line: string): string {
	const result = runInput(s, line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

describe('V161 — produit sans signe après une puissance dans une récurrence', () => {
	it('u(n+1) = (-1)^n u(n) + 2^n se lit comme avec « * »', () => {
		const s = atelier(['u(n+1) = (-1)^n u(n) + 2^n']);
		const withStar = atelier(['u(n+1) = (-1)^n * u(n) + 2^n']);
		expect(answer(withStar, 'u(3)')).toBe('5');
		expect(answer(s, 'u(3)')).toBe('5');
	});
});

describe('V167 — suite sans terme de rang 0', () => {
	it('s(n) = 1/n : la carte part du rang 1', () => {
		const s = atelier(['s(n) = 1/n']);
		const object = s.atelier.get('s');
		expect(object?.kind).toBe('sequence');
		expect(object && 'firstIndex' in object ? object.firstIndex : undefined).toBe(1);
	});
	it('u(n) = 2n+1 garde le rang 0', () => {
		const s = atelier(['u(n) = 2n+1']);
		const object = s.atelier.get('u');
		expect(object && 'firstIndex' in object ? object.firstIndex : undefined).toBe(0);
	});
});

describe('V176 — explicite réglée au rang 3 : u(1) refusé comme une récurrente', () => {
	it('u(1) refusé, même phrase que la récurrente', () => {
		const explicit = atelier(['u(n) = 2n+1', { name: 'u', firstIndex: 3 }]);
		const recurrent = atelier(['u(n+1) = u(n) + 2', { name: 'u', firstIndex: 3, firstTerm: '7' }]);
		const refusal = answer(recurrent, 'u(1)');
		expect(refusal).toBe("REFUS: u(1) n'existe pas : la suite commence au rang 3.");
		expect(answer(explicit, 'u(1)')).toBe(refusal);
	});
	it('u_1 : le refus cite ce qui a été tapé', () => {
		const explicit = atelier(['u(n) = 2n+1', { name: 'u', firstIndex: 3 }]);
		expect(answer(explicit, 'u_1 + 2')).toBe(
			"REFUS: u_1 n'existe pas : la suite commence au rang 3."
		);
	});
	it('1/n : u(0) refusé, la suite commence au rang 1', () => {
		expect(answer(atelier(['u(n) = 1/n']), 'u(0)')).toBe(
			"REFUS: u(0) n'existe pas : la suite commence au rang 1."
		);
		expect(answer(atelier(['u(n) = 1/n']), 'u(4)')).toBe('1/4');
	});
	it('u(3) et au-delà répondent', () => {
		const explicit = atelier(['u(n) = 2n+1', { name: 'u', firstIndex: 3 }]);
		expect(answer(explicit, 'u(3)')).toBe('7');
		expect(answer(explicit, 'u_5')).toBe('11');
	});
});

describe('V177 — « u = 3 » sur une suite récurrente', () => {
	const MESSAGE =
		'REFUS: u est une suite : pour changer sa relation, écris u(n+1) = … ; son premier terme se règle sur sa carte.';
	it('refusé, la suite ne change pas', () => {
		const s = atelier(['u(n+1) = 2u(n) + 1', 'u(0) = 3']);
		expect(answer(s, 'u = 3')).toBe(MESSAGE);
		expect(s.atelier.get('u')?.kind).toBe('sequence');
		expect(answer(s, 'u(3)')).toBe('31');
	});
});
