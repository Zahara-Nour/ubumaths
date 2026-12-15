/**
 * `f(x) = …` au registre (chantier `registre-reference`, phase 0 du
 * 2026-11-30, validée par David) : la ligne tapée définit f ; une fonction
 * définie se lit dans toutes les commandes, par son nom ou par son appel,
 * comme dans l'Atelier. Depuis C9b, le registre LIT la définition et la
 * mémoire des objets la range (`consoleSession`) : plus de `.def`, plus de sac.
 */

import { describe, expect, it } from 'vitest';
import {
	consoleSession,
	type ConsoleSession
} from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '#lib/conduite/line.ts';
import { resolveCommand } from '../commands';

interface Read {
	readonly refus?: string;
	readonly reponse?: string;
	readonly texte: string;
}

function registreSur(session: ConsoleSession, line: string): Read {
	const result = session.run(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output, texte: '' };
	return {
		...(result.answer !== undefined && { reponse: result.answer }),
		texte: result.output
	};
}

function registre(line: string, setup: readonly string[] = []): Read {
	const session = consoleSession();
	for (const s of setup) {
		const defined = session.run(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s}`);
	}
	return registreSur(session, line);
}

/** La réponse de l'Atelier à la même ligne, après les mêmes définitions. */
function atelier(line: string, setup: readonly string[] = []): string | undefined {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	const result = runInput(session, line);
	if (result.kind !== 'commande' && result.kind !== 'calcul') {
		throw new Error(`ligne ${result.kind}`);
	}
	return result.latex;
}

const F = ['f(x) = x^2'];

describe('la ligne `f(x) = …` définit la fonction au registre (N1)', () => {
	it('répond la formule, sans la dérivée : « ceci définit f »', () => {
		const read = registre('f(x) = 2x+3');
		expect(read.refus).toBeUndefined();
		expect(read.texte).toBe('f(x) = 2x+3');
	});

	it.each([
		['f(2)', F, '4'],
		["f'(3)", F, '6'],
		['g(2)', ['g(t) = t^3'], '8'],
		['f(3)', ['f(x)=2x+1'], '7'],
		['u(3)', ['u(n) = 2n+1'], '7'],
		['f(2)', ['f(x) = x^2', 'f(x) = x^3'], '8'],
		// Les parenthèses de MathLive
		['f(3)', ['f\\left(x\\right)=2x+1'], '7']
	])('%s après %j', (line, setup, attendu) => {
		expect(registre(line, setup).reponse).toBe(attendu);
	});

	it('la virgule décimale, par la porte', () => {
		const { runTyped } = consoleSession();
		expect(runTyped('f(x) = 0,5x').success).toBe(true);
		expect(runTyped('f(4)').answer).toBe('2');
	});
});

describe('ce qui reste un test d’égalité (L1)', () => {
	it.each([
		['f(2) = 4', F, '\\text{vrai}'],
		['f(2) = 5', F, '\\text{faux}'],
		['sin(x) = 2', [], '\\text{faux}'],
		['2x+3 = f(x)', F, '\\text{faux}']
	])('%s', (line, setup, attendu) => {
		expect(registre(line, setup).reponse).toBe(attendu);
	});

	it('`f(a) = 4` avec a posée est un test, f n’est pas redéfinie', () => {
		const setup = [...F, 'a = 2'];
		expect(registre('f(a) = 4', setup).reponse).toBe('\\text{vrai}');
		expect(registre('f(3)', [...setup, 'f(a) = 4']).reponse).toBe('9');
	});
});

describe('une fonction définie se lit dans les commandes (N2)', () => {
	it.each([
		['.intégrer f', F, '\\dfrac{1}{3} x^3 + C'],
		['.intégrer f(x)', F, '\\dfrac{1}{3} x^3 + C'],
		['.intégrer f de 0 à 1', F, '\\dfrac{1}{3}'],
		['.intégrer f(x) de 0 à 1', F, '\\dfrac{1}{3}'],
		['.simplifier f(x)+x', F, 'x^2 + x'],
		['.simplifier f', F, 'x^2'],
		['.développer f(x+1)', F, 'x^2 + 2 x + 1'],
		['.développer f', ['f(x) = (x+1)^2'], 'x^2 + 2 x + 1'],
		['.factoriser f(x)-1', F, '\\left( x - 1 \\right) \\left( x + 1 \\right)'],
		['.factoriser f', ['f(x) = x^2-1'], '\\left( x - 1 \\right) \\left( x + 1 \\right)'],
		['.résoudre f(x) = 4', F, 'S = \\left\\{ -2 \\,;\\, 2 \\right\\}'],
		['.résoudre f = 4', F, 'S = \\left\\{ -2 \\,;\\, 2 \\right\\}'],
		['.domaine f', ['f(x) = ln(x)'], 'D = ]0 ; +\\infty['],
		['.domaine f(x)', ['f(x) = ln(x)'], 'D = ]0 ; +\\infty['],
		['.taylor f en 0 ordre 2', ['f(x) = e^x'], '1 + x + \\dfrac{1}{2} x^2'],
		['.taylor f(x) en 0 ordre 2', ['f(x) = e^x'], '1 + x + \\dfrac{1}{2} x^2']
	])('%s après %j', (line, setup, attendu) => {
		expect(registre(line, setup).reponse, 'registre').toBe(attendu);
		expect(atelier(line, setup), 'atelier').toBe(attendu);
	});

	it.each([
		['.limite f en +∞', F, '+\\infty'],
		['.limite f(x) en +∞', F, '+\\infty'],
		['.limite f en +∞', ['f(x) = 1/x'], '0'],
		['.limite g en 2', ['g(t) = t^3'], '8'],
		['.intégrer g', ['g(t) = t^3'], '\\dfrac{1}{4} t^4 + C'],
		['.réciproque f', ['f(x) = 2x+3'], undefined]
	])('%s après %j', (line, setup, attendu) => {
		const read = registre(line, setup);
		expect(read.refus).toBeUndefined();
		if (attendu !== undefined) expect(read.reponse).toBe(attendu);
		else expect(read.reponse).toContain('f^{-1}\\left( x \\right) = \\dfrac{x - 3}{2}');
	});

	it.each(['.variations f', '.variations f(x)'])('%s étudie x²', (line) => {
		const read = registre(line, F);
		expect(read.refus).toBeUndefined();
		expect(read.texte).toContain("f'(x) = 2x");
		expect(read.texte).toContain('x = 0');
	});

	it('les valeurs de la session se lisent dans la formule (L2)', () => {
		const setup = ['a = 2', 'f(x) = a*x+1'];
		expect(registre('.intégrer f', setup).reponse).toBe('x^2 + x + C');
		expect(registre('.résoudre f(x) = 5', setup).reponse).toBe('S = \\left\\{ 2 \\right\\}');
		expect(registre('.dériver f', setup).reponse).toBe("f'\\left( x \\right) = 2");
	});

	it('une fonction jamais définie reste une lettre', () => {
		expect(registre('.intégrer f').reponse).toBe('\\dfrac{1}{2} f^2 + C');
	});
});

describe('une fonction définie à partir d’une autre se déplie (N3, écart V155)', () => {
	it.each([
		['.dériver g', [...F, 'g(x) = f(2x)+f(x)'], "g'\\left( x \\right) = 10 x"],
		['.dériver g', ['g(x) = f(2x)+f(x)', ...F], "g'\\left( x \\right) = 10 x"],
		['.dériver g', [...F, 'g(x) = f(x^2)'], "g'\\left( x \\right) = 4 x^3"],
		['.dériver g(x)', [...F, 'g(x) = f(2x)+f(x)'], "g'\\left( x \\right) = 10 x"],
		['.intégrer g', [...F, 'g(x) = f(2x)+f(x)'], '\\dfrac{5}{3} x^3 + C'],
		['g(1)', [...F, 'g(x) = f(2x)+f(x)'], '5'],
		["g'(1)", [...F, 'g(x) = f(2x)+f(x)'], '10']
	])('%s après %j', (line, setup, attendu) => {
		expect(registre(line, setup).reponse).toBe(attendu);
	});

	it('la dérivée suit une redéfinition de f', () => {
		const setup = [...F, 'g(x) = f(x)+1', 'f(x) = x^3'];
		expect(registre('.dériver g', setup).reponse).toBe("g'\\left( x \\right) = 3 x^2");
	});
});

describe('`f′(x)` tapée seule (N4)', () => {
	it.each([
		["f'(x)", F, '2 x'],
		["f'(x)+1", F, '2 x + 1'],
		["g'(x)", [...F, 'g(x) = f(2x)+f(x)'], '10 x'],
		["f''(x)", ['f(x) = x^3'], '6 x'],
		["f''(2)", ['f(x) = x^3'], '12'],
		["f'''(x)", ['f(x) = x^3'], '6'],
		["g''(x)", ['f(x) = x^3', 'g(x) = f(2x)'], '48 x']
	])('%s', (line, setup, attendu) => {
		expect(registre(line, setup).reponse).toBe(attendu);
		expect(atelier(line, setup)).toBe(attendu);
	});

	it('la dérivée seconde se lit dans une commande', () => {
		const setup = ['f(x) = x^3-3x^2'];
		expect(registre(".résoudre f''(x) = 0", setup).reponse).toBe('S = \\left\\{ 1 \\right\\}');
		expect(registre('.évaluer f(x) en x=2', setup).reponse).toBe('-4');
	});

	// Q-C3-1 (David, 2026-12-02) : avec un contexte de calcul, `f(x)` répond sa formule
	it('`f(x)` tapée seule : la formule, au registre comme dans l’Atelier', () => {
		expect(registre('f(x)', F).reponse).toBe('x^2');
		expect(atelier('f(x)', F)).toBe('x^2');
	});
});

describe('les refus', () => {
	it.each(['e(x) = 2x', 'x(t) = 2t', 'i(x) = x+1'])('%s : nom réservé (E2)', (line) => {
		expect(registre(line).refus).toMatch(/est réservé/);
	});

	// Avant C9b, le sac refusait ces lignes et gardait l'ancienne f ; la mémoire des objets
	// range f EN ERREUR, comme la carte de l'Atelier, et f(3) le dit (la réponse de l'Atelier fait foi)
	it.each(['f(x) = 2x+', 'f(x) = f(x)+1'])(
		'%s : f est rangée en erreur, comme dans l’Atelier (E1, E3)',
		(line) => {
			const session = consoleSession('f(x) = x^2');
			session.run(line);
			expect(session.memory.get('f')?.status).toBe('error');
			expect(session.run('f(3)').output).toMatch(/mal définie/);
		}
	);

	it('deux fonctions qui se citent l’une l’autre : la seconde est en erreur', () => {
		const session = consoleSession('f(x) = g(x)+1', 'g(x) = f(x)+1');
		expect(session.memory.get('g')?.status).toBe('error');
	});

	it('une lettre s, u ou r dans la formule ne fait pas un « sur »', () => {
		expect(registre('h(x) = s*u*r+x').refus).toBeUndefined();
		expect(registre('h(x) = 2x', ['s = 1']).refus).toBeUndefined();
	});
});
