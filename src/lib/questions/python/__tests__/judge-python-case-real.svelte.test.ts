/**
 * Juge d'une case « programme Python » avec le VRAI worker Pyodide (outil 49)
 * ==========================================================================
 *
 * Comme `exercise-validation-real.svelte.test.ts` : le `PlaygroundExecutor` lance le vrai
 * `pyodide.worker.ts` et charge Pyodide dans Chromium. Exclu de la CI ordinaire (motif
 * `*-real.svelte.test.ts`), joué en local et par la tâche de nuit (`RUN_PYODIDE_REAL=1`).
 *
 * Vérifie les messages réels du worker (essai raté, `None`, syntaxe, fonction absente,
 * erreur à l'exécution, boucle sans fin) : le test simulé suppose leur forme.
 *
 * Hasard : la solution et l'élève tirent les mêmes nombres (graine refixée avant chaque appel).
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { PlaygroundExecutor } from '#lib/shared/python/index.ts';
import { judgePythonCase, PYTHON_NEVER_STOPS } from '../judge-python-case';
import type { PythonExpected } from '../python-answer';

const PYODIDE_LOAD_TIMEOUT_MS = 90_000;

const SOLUTION = [
	'def seuil(A):',
	'    u = 2',
	'    n = 0',
	'    while u <= A:',
	'        u = 1.5 * u',
	'        n = n + 1',
	'    return n'
].join('\n');

const ATTENDU: PythonExpected = {
	fonction: 'seuil',
	solution: SOLUTION,
	essais: ['seuil(2)', 'seuil(100)', 'seuil(10000)'],
	exiger: ['boucle']
};

let executor: PlaygroundExecutor;

beforeAll(async () => {
	executor = new PlaygroundExecutor();
	executor.initPyodide();
	const start = Date.now();
	while (executor.state !== 'ready') {
		if (executor.state === 'error') throw new Error(`Pyodide : ${executor.stderr}`);
		if (Date.now() - start > PYODIDE_LOAD_TIMEOUT_MS) throw new Error('Pyodide trop long');
		await new Promise((r) => setTimeout(r, 50));
	}
}, PYODIDE_LOAD_TIMEOUT_MS + 5000);

afterAll(() => executor?.destroy());

describe('judgePythonCase — vrai Pyodide', () => {
	it('la solution elle-même, écrite autrement (for + break) : juste', async () => {
		const autre = [
			'def seuil(A):',
			'    u = 2',
			'    for n in range(1000):',
			'        if u > A:',
			'            return n',
			'        u = 1.5 * u'
		].join('\n');
		expect(await judgePythonCase(SOLUTION, ATTENDU, executor)).toEqual({ juste: true });
		expect(await judgePythonCase(autre, ATTENDU, executor)).toEqual({ juste: true });
	}, 30_000);

	it('cas du bord raté : « seuil(2) : ta fonction rend 0, on attendait 1. »', async () => {
		const faux = SOLUTION.replace('while u <= A', 'while u < A');
		expect(await judgePythonCase(faux, ATTENDU, executor)).toEqual({
			juste: false,
			message: 'seuil(2) : ta fonction rend 0, on attendait 1.'
		});
	}, 30_000);

	it('`return` oublié, erreur de syntaxe, fonction absente, sans boucle', async () => {
		const sansReturn = SOLUTION.replace('    return n', '    n = n');
		expect((await judgePythonCase(sansReturn, ATTENDU, executor)).message).toBe(
			'seuil(2) : ta fonction ne rend rien (as-tu écrit return ?), on attendait 1.'
		);
		const syntaxe = SOLUTION.replace('while u <= A:', 'while u <= A');
		expect((await judgePythonCase(syntaxe, ATTENDU, executor)).message).toBe(
			'Erreur de syntaxe ligne 4 : il manque « : ».'
		);
		expect((await judgePythonCase('def rang(A):\n    return 1', ATTENDU, executor)).message).toBe(
			'Il faut écrire la fonction seuil.'
		);
		expect((await judgePythonCase('def seuil(A):\n    return 1', ATTENDU, executor)).message).toBe(
			'Ta fonction doit utiliser une boucle (`while` ou `for`).'
		);
	}, 30_000);

	it('erreur à l’exécution : l’essai, la ligne, l’erreur Python', async () => {
		const erreur = SOLUTION.replace('u = 1.5 * u', 'u = q * u');
		expect((await judgePythonCase(erreur, ATTENDU, executor)).message).toBe(
			"seuil(2) : ton programme s’arrête sur une erreur ligne 5 : NameError: name 'q' is not defined."
		);
	}, 30_000);

	describe('hasard : la solution et l’élève tirent les mêmes dés', () => {
		const SOLUTION_DE = [
			'from random import randint',
			'',
			'def lancer(n):',
			'    compte = 0',
			'    for i in range(n):',
			'        de = randint(1, 6)',
			'        if de == 6:',
			'            compte = compte + 1',
			'    return compte'
		].join('\n');
		const ATTENDU_DE: PythonExpected = {
			fonction: 'lancer',
			solution: SOLUTION_DE,
			essais: ['lancer(10)', 'lancer(50)', 'lancer(200)'],
			exiger: ['boucle']
		};

		it('l’élève garde la ligne du dé et compte les 6 : juste', async () => {
			const eleve = SOLUTION_DE.replace('compte = compte + 1', 'compte += 1');
			expect(await judgePythonCase(SOLUTION_DE, ATTENDU_DE, executor)).toEqual({ juste: true });
			expect(await judgePythonCase(eleve, ATTENDU_DE, executor)).toEqual({ juste: true });
		}, 30_000);

		it('`import random` et `random.randint` au lieu de `from random import randint` : juste', async () => {
			const eleve = SOLUTION_DE.replace('from random import randint', 'import random').replace(
				'de = randint(1, 6)',
				'de = random.randint(1, 6)'
			);
			expect(await judgePythonCase(eleve, ATTENDU_DE, executor)).toEqual({ juste: true });
		}, 30_000);

		it('l’élève compte les 5 : faux, avec le message d’un essai raté', async () => {
			const faux = SOLUTION_DE.replace('if de == 6', 'if de == 5');
			const verdict = await judgePythonCase(faux, ATTENDU_DE, executor);
			expect(verdict.juste).toBe(false);
			expect(verdict.message).toMatch(/^lancer\(\d+\) : ta fonction rend \d+, on attendait \d+\.$/);
		}, 30_000);
	});

	it('décimaux : Newton écrit autrement faux sans tolérance, juste avec ; erreur vraie toujours fausse', async () => {
		const newton = (pas: string) =>
			[
				'def racine(a, n):',
				'    x = 1',
				'    for k in range(n):',
				`        x = ${pas}`,
				'    return x'
			].join('\n');
		const attendu: PythonExpected = {
			fonction: 'racine',
			solution: newton('x - (x**2 - a) / (2 * x)'),
			essais: ['racine(2, 5)'],
			exiger: []
		};
		// 1.4142135623730951 contre 1.414213562373095 : un dernier chiffre de différence
		const autre = newton('(x + a / x) / 2');
		expect((await judgePythonCase(autre, attendu, executor)).juste).toBe(false);
		const tolere = { ...attendu, tolerance: 1e-9 };
		expect(await judgePythonCase(autre, tolere, executor)).toEqual({ juste: true });
		const faux = newton('x - (x**2 - a) / x');
		expect((await judgePythonCase(faux, tolere, executor)).juste).toBe(false);
	}, 30_000);

	it('boucle sans fin : « ne s’arrête pas », puis Python relancé répond de nouveau (V262)', async () => {
		const sansFin = SOLUTION.replace('u = 1.5 * u', 'u = u');
		const verdict = await judgePythonCase(sansFin, ATTENDU, executor);
		expect(verdict).toEqual({ juste: false, message: PYTHON_NEVER_STOPS });

		// L'exécuteur a relancé son worker : une fois prêt, il juge de nouveau
		const debut = Date.now();
		while (executor.state !== 'ready' && Date.now() - debut < 60_000) {
			await new Promise((r) => setTimeout(r, 100));
		}
		expect(await judgePythonCase(SOLUTION, ATTENDU, executor)).toEqual({ juste: true });
	}, 90_000);
});
