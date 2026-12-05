/**
 * Une seule lecture d'une ligne qui définit (registre-reference, étape C, PR C2).
 *
 * La FORME du membre de gauche décide (David, 2026-12-02) : un nom seul ou
 * `f(lettre libre)` définit, tout le reste est une question ; « == » demande
 * toujours. L'Atelier et `pnpm math` lisent par la même fonction du registre
 * (`readDefinitionLine`) et rangent par le même geste (`object-memory/definition.ts`).
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of setup) runInput(s, line);
	return s;
}

function terminal(setup: readonly string[] = []) {
	const t = createSession();
	for (const line of setup) runLine(t, line);
	return t;
}

function refusalOf(result: CalcResult): string {
	if (result.kind !== 'refus') throw new Error(`attendu un refus, reçu ${result.kind}`);
	return result.message;
}

function answerOf(result: CalcResult): string {
	if (result.kind !== 'calcul') throw new Error(`attendu un calcul, reçu ${result.kind}`);
	return result.latex ?? result.output;
}

describe('Q-C2-1 — f(a) = 4 quand a et f existent : une question', () => {
	const setup = ['a = 2', 'f(x) = x^2'];

	it("l'Atelier répond vrai, et f reste x^2", () => {
		const s = atelier(setup);
		expect(answerOf(runInput(s, 'f(a) = 4'))).toContain('vrai');
		expect(s.atelier.get('f')?.definition).toBe('x^2');
	});

	it('pnpm math répond de même', () => {
		const t = terminal(setup);
		expect(runLine(t, 'f(a) = 4').text).toBe('true');
		expect(t.memory.get('f')?.definition).toBe('x^2');
	});

	// Revue : une valeur en attente n'est pas dans le contexte de calcul — le registre
	// lisait a comme une lettre libre et répondait « 4 »
	it('a en attente (a = b) : pas une question, le refus de la lettre reste', () => {
		const s = atelier(['a = b', 'f(x) = x^2']);
		expect(refusalOf(runInput(s, 'f(a) = 4'))).toContain('il ne peut pas être la variable de f');
		expect(s.atelier.get('f')?.definition).toBe('x^2');
	});

	it("f n'existe pas : le refus de la lettre reste", () => {
		expect(refusalOf(runInput(atelier(['a = 2']), 'f(a) = 4'))).toContain(
			'il ne peut pas être la variable de f'
		);
	});
});

describe('Q-C2-2 — « == » demande, ne définit jamais', () => {
	it("a == 2 répond vrai dans l'Atelier, a garde sa valeur", () => {
		const s = atelier(['a = 2']);
		expect(answerOf(runInput(s, 'a == 2'))).toContain('vrai');
		expect(s.atelier.get('a')).toMatchObject({ definition: '2', status: 'ok' });
	});

	it('a == 3 répond faux', () => {
		expect(answerOf(runInput(atelier(['a = 2']), 'a == 3'))).toContain('faux');
	});

	it('f(x) == 4 ne touche pas f', () => {
		const s = atelier(['f(x) = x^2']);
		runInput(s, 'f(x) == 4');
		expect(s.atelier.get('f')).toMatchObject({ definition: 'x^2', status: 'ok' });
	});

	it('a == 2 sans objet a ne crée rien', () => {
		const s = atelier();
		runInput(s, 'a == 2');
		expect(s.atelier.get('a')).toBeUndefined();
	});
});

describe('« => » ne définit pas non plus', () => {
	it('a => 2 ne crée pas de carte en erreur', () => {
		const s = atelier();
		expect(runInput(s, 'a => 2').kind).not.toBe('definition');
		expect(s.atelier.get('a')).toBeUndefined();
	});
});

describe('Q-C2-3 — une fonction de plusieurs variables est refusée', () => {
	const MESSAGE = 'Les fonctions de plusieurs variables ne sont pas encore lues ici.';

	it("dans l'Atelier", () => {
		expect(refusalOf(runInput(atelier(), 'f(x,y) = x+y'))).toBe(MESSAGE);
	});

	it('dans pnpm math', () => {
		expect(runLine(terminal(), 'f(x, y) = x+y').text).toBe(MESSAGE);
	});

	it('f(1,5) = 2,25 reste une question : la virgule est décimale', () => {
		// ⚠️ Elle répond « faux » (antérieur, vu le 2026-12-02) : seul le genre de la ligne compte ici
		expect(runInput(atelier(['f(x) = x^2']), 'f(1,5) = 2,25').kind).toBe('calcul');
	});
});

describe("les mêmes phrases dans l'Atelier et pnpm math", () => {
	const CASES: readonly (readonly [readonly string[], string])[] = [
		[['a = 2'], 'a(n) = 3'],
		[['a = 2'], 'a(x) = x^2'],
		[['f(x) = x^2'], 'f(n) = 2n'],
		[['u(n) = 2n'], 'u(x) = 2x'],
		[['g(t) = t^2'], 'g = x+1'],
		[[], 'x = 3'],
		[[], 'f(t) = t^2 + x'],
		[[], "f'(x) = 2x"]
	];

	it.each(CASES)('%j puis %s', (setup, line) => {
		const said = refusalOf(runInput(atelier(setup), line));
		expect(runLine(terminal(setup), line).text).toBe(said);
	});

	it('la note de remplacement se lit aussi dans pnpm math (C2-N3)', () => {
		expect(runLine(terminal(['f(x) = x^2']), 'f(x) = 0').text).toBe(
			'f(x) = 0\nf est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0'
		);
	});
});

describe('garde : une seule lecture, un seul rangement', () => {
	const calcul = readFileSync('src/lib/conduite/line.ts', 'utf8');
	const session = readFileSync('src/lib/math-terminal/session.ts', 'utf8');

	it("l'Atelier et pnpm math n'ont plus leur lecture propre", () => {
		expect(calcul).not.toMatch(/function defineObject\b/);
		expect(session).not.toMatch(/function define\b/);
		for (const source of [calcul, session]) expect(source).not.toMatch(/const DEFINITION\s*=/);
		expect(calcul).toContain('readDefinitionLine');
		expect(calcul).toContain('storeDefinition');
		// Étape D (PR D1) : `pnpm math` ne lit plus rien lui-même, il passe par la
		// conduite de l'Atelier
		expect(session).toContain('runInput(');
		expect(session).not.toContain('readDefinitionLine');
		expect(session).not.toContain('storeDefinition');
	});

	it('pnpm math ne parle plus au registre lui-même : ses commandes aussi passent par la conduite (PR D2)', () => {
		expect(session).not.toMatch(/\.execute(?:Typed)?\(/);
		expect(session).not.toContain('consoleContextOf');
		expect(session).not.toContain('pas encore');
	});
});
