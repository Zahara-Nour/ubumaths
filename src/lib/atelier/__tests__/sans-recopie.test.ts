/**
 * Plus de recopie des objets dans le sac du registre (registre-reference, étape
 * C, PR C1 ; ADR 0048) : la mémoire fabrique le contexte de calcul, la porte le
 * reçoit à chaque appel.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function sourceFiles(directory: string): string[] {
	return readdirSync(directory).flatMap((entry) => {
		const path = join(directory, entry);
		if (statSync(path).isDirectory()) {
			return entry === '__tests__' || entry === 'node_modules' ? [] : sourceFiles(path);
		}
		return /\.(ts|svelte)$/.test(entry) ? [path] : [];
	});
}

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

describe('la recopie a disparu', () => {
	it('aucun fichier de src n’appelle plus syncEngine', () => {
		const callers = sourceFiles('src').filter((path) =>
			/\bsyncEngine\s*\(/.test(readFileSync(path, 'utf8'))
		);
		expect(callers).toEqual([]);
	});

	it('après des calculs dans l’Atelier, le registre ne connaît rien de ses objets', () => {
		const s = session();
		runInput(s, 'a = 3');
		runInput(s, 'f(x) = a x + 1');
		expect(runInput(s, 'f(2)')).toMatchObject({ kind: 'calcul', output: '7' });
		runInput(s, '.dériver f');
		// Appelé sans contexte, le même moteur calcule sur le contexte vide (PR C9b)
		expect(s.engine.execute('a + 1').output).not.toBe('4');
		expect(s.engine.execute('f(2)').output).not.toBe('7');
	});

	it('plus aucun état du moteur à lire ni à régler (PR C9b)', () => {
		const readers = sourceFiles('src').filter((path) =>
			/\bgetEvalState\s*\(|\bengine\.getState\s*\(|\bengine\.getFunctions\s*\(/.test(
				readFileSync(path, 'utf8')
			)
		);
		expect(readers).toEqual([]);
	});

	it('les liens vivent sans recopie (C1-N1)', () => {
		const s = session();
		runInput(s, 'a = 3');
		runInput(s, 'f(x) = a x + 1');
		expect(runInput(s, 'f(2)')).toMatchObject({ output: '7' });
		runInput(s, 'a = 5');
		expect(runInput(s, 'f(2)')).toMatchObject({ output: '11' });
	});
});

describe('plus de valeur fantôme (V166, Q-C2)', () => {
	it('`b <- 5` est refusé d’une phrase, et b ne vaut rien', () => {
		const s = session();
		expect(runInput(s, 'b <- 5')).toEqual({
			kind: 'refus',
			message: 'Pour définir « b », écris b = 5. Pour comparer, laisse une espace : b < -5.'
		});
		expect(s.atelier.get('b')).toBeUndefined();
		expect(runInput(s, 'b + 1')).not.toMatchObject({ output: '6' });
	});

	it('`a := 2` est refusé d’une phrase', () => {
		const s = session();
		expect(runInput(s, 'a := 2')).toEqual({
			kind: 'refus',
			message: 'Pour définir « a », écris a = 2.'
		});
		expect(s.atelier.get('a')).toBeUndefined();
	});

	it('`f(x) := x^2` est refusé d’une phrase', () => {
		const s = session();
		expect(runInput(s, 'f(x) := x^2')).toEqual({
			kind: 'refus',
			message: 'Pour définir « f », écris f(x) = x^2.'
		});
		expect(s.atelier.get('f')).toBeUndefined();
	});

	it('`f(x) <- x^2` dit aussi comment comparer', () => {
		const s = session();
		expect(runInput(s, 'f(x) <- x^2')).toEqual({
			kind: 'refus',
			message:
				'Pour définir « f », écris f(x) = x^2. Pour comparer, laisse une espace : f(x) < -x^2.'
		});
	});

	// Revue de C1 : seul un PARAMÈTRE entre parenthèses fait une affectation, comme au registre
	it('`f(2)<-1` reste une comparaison, comme avant', () => {
		const s = session();
		runInput(s, 'f(x) = x^2');
		expect(runInput(s, 'f(2)<-1')).toMatchObject({ kind: 'calcul', output: 'false' });
		expect(runInput(s, 'f(-3)<-1')).toMatchObject({ kind: 'calcul', output: 'false' });
	});

	it('une comparaison écrite avec une espace reste une comparaison', () => {
		const s = session();
		runInput(s, 'a = 1');
		expect(runInput(s, 'a < -3')).toMatchObject({ kind: 'calcul' });
	});
});

describe('le contexte suit le mode d’une suite (revue de C1)', () => {
	it('une récurrence retapée en explicite, sans changer sa formule, se calcule', () => {
		const s = session();
		runInput(s, 'u(n+1) = 3n');
		runInput(s, 'u(0) = 1');
		runInput(s, 'u(2)');
		runInput(s, 'u(n) = 3n');
		expect(runInput(s, 'u(2)')).toMatchObject({ kind: 'calcul', output: '6' });
	});
});
