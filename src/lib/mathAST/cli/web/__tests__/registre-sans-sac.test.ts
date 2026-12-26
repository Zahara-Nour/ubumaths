/**
 * Le registre ne retient rien (registre-reference, étape C, PR C9b).
 *
 * Phase 0 validée par David le 2026-12-05 (« je valide ») : Q-C9-2 (a), les sept
 * commandes du sac (`.def`, `.let`, `.undef`, `.unset`, `.clear`, `.inv`,
 * `.def'`), `:=`, `<-`, `.vars` et `.fns` sont retirés du registre ; sans
 * contexte, il calcule sur un contexte vide (C9-N6). Ce qui enchaîne des lignes
 * passe par la mémoire des objets (`consoleSession`).
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { NO_CONTEXT } from '../../core/calculation-context';
import { parseCustom } from '#lib/mathAST/index.ts';
import { consoleSession } from './console-session';

describe('C9-N6 — sans contexte, le registre calcule sur un contexte vide', () => {
	it('une ligne qui définit est lue, rien n’est rangé : f(3) ne vaut pas 9 ensuite', () => {
		const engine = new WebReplEngine();
		const defined = engine.execute('f(x) = x^2');
		expect(defined.definition).toMatchObject({ name: 'f', parameter: 'x', body: 'x^2' });
		expect(engine.execute('f(3)').answer).not.toBe('9');
	});

	it('a = 3 n’est rangé nulle part : a + 1 reste écrit', () => {
		const engine = new WebReplEngine();
		engine.execute('a = 3');
		expect(engine.execute('a + 1').answer).not.toBe('4');
	});

	it('le mode réglé sans contexte ne survit pas à la ligne', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('.mode décimal').mode).toBe('decimal');
		expect(engine.execute('1/4').output).toBe('1/4');
	});

	it('la dernière grandeur ne survit pas à la ligne', () => {
		const engine = new WebReplEngine();
		expect(engine.execute('3[km]').success).toBe(true);
		const converted = engine.execute('.convert m');
		expect(converted.success).toBe(false);
	});

	it('après un appel avec contexte, un appel sans contexte ne voit rien de lui', () => {
		const engine = new WebReplEngine();
		const context = {
			...NO_CONTEXT,
			values: new Map([['a', parseCustom('3')]]),
			names: new Map([['a', 'value' as const]]),
			mode: 'decimal' as const,
			previous: { expression: parseCustom('x^2+1') }
		};
		expect(engine.execute('a/4', context).output).toBe('0.75');
		expect(engine.execute('a + 1').answer).not.toBe('4');
		expect(engine.execute('1/4').output).toBe('1/4');
		expect(engine.execute('.tree').success).toBe(false);
	});

	it('le moteur ne donne plus d’état à lire', () => {
		const engine = new WebReplEngine();
		for (const method of ['getState', 'getEvalState', 'getFunctions', 'setCalcMode']) {
			expect(method in engine, method).toBe(false);
		}
	});
});

describe('Q-C9-2 (a) — les écritures du sac sont retirées', () => {
	it.each([
		['a := 2', 'Pour définir « a », écris a = 2.'],
		['f(x) := x^2', 'Pour définir « f », écris f(x) = x^2.'],
		['b <- 5', 'Pour définir « b », écris b = 5. Pour comparer, laisse une espace : b < -5.']
	])('%s → la phrase de l’Atelier', (line, message) => {
		const result = new WebReplEngine().execute(line);
		expect(result.success).toBe(false);
		expect(result.output).toBe(message);
	});

	it.each([
		'.def f(x) = x^2',
		'.let a = 2',
		'.undef f',
		'.unset a',
		'.clear',
		'.inv f x/2',
		".def' f 2x",
		'.vars',
		'.fns'
	])('%s → commande inconnue', (line) => {
		const result = new WebReplEngine().execute(line);
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('UNKNOWN_COMMAND');
	});

	it('l’aide ne les cite plus', () => {
		const names = new WebReplEngine().getCommands().flatMap((c) => [c.name, ...c.aliases]);
		for (const removed of ['def', 'let', 'undef', 'unset', 'clear', 'inv', "def'", 'vars', 'fns']) {
			expect(names, removed).not.toContain(removed);
		}
	});
});

describe('les lignes s’enchaînent par la mémoire des objets', () => {
	it('k(x) = x+1 puis k(0) → 1', () => {
		const { run } = consoleSession('k(x) = x+1');
		expect(run('k(0)').answer).toBe('1');
	});

	it('.mode décimal puis 1/4 → 0.25', () => {
		const { run } = consoleSession('.mode décimal');
		expect(run('1/4').output).toBe('0.25');
	});

	it('3[km] puis .convert m → 3000 m', () => {
		const { run } = consoleSession('3[km]');
		expect(run('.convert m').output).toContain('3000');
	});
});
