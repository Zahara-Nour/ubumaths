/**
 * `.dériver f` : une fonction nommée garde son nom, `f′(x) = …`, au registre
 * comme dans l'Atelier ; une expression rend la dérivée seule (chantier
 * `registre-reference`, phase 0 du 2026-11-30, N1 à N4, L1, L2, Q-D1 à Q-D4).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '../calcul';
import { resolveCommand } from '../commands';

interface Rendered {
	readonly refus?: string;
	readonly reponse?: string;
	/** Le texte de la ligne (sa première ligne, pour le registre) */
	readonly texte?: string;
}

function registre(line: string, setup: readonly string[] = []): Rendered {
	const engine = new WebReplEngine();
	for (const s of setup) engine.execute(resolveCommand(s));
	const result = engine.execute(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return {
		...(result.answer !== undefined && { reponse: result.answer }),
		texte: result.output.split('\n')[0]
	};
}

function atelierLine(line: string, setup: readonly string[] = []) {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	return { result: runInput(session, line), session };
}

function atelier(line: string, setup: readonly string[] = []): Rendered {
	const { result } = atelierLine(line, setup);
	if (result.kind === 'refus') return { refus: result.message };
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	return { ...(result.latex !== undefined && { reponse: result.latex }), texte: result.output };
}

/** La même ligne aux deux : `.def f(x) = …` au registre, `f(x) = …` dans l'Atelier. */
function both(line: string, definitions: readonly string[]): readonly [Rendered, Rendered] {
	return [
		registre(
			line,
			definitions.map((d) => (d.includes('(') ? `.def ${d}` : d.replace('=', ':=')))
		),
		atelier(line, definitions)
	];
}

describe('.dériver : une fonction nommée garde son nom', () => {
	it('`.dériver f` et `.dériver f(x)` répondent f′(x) = … (N1)', () => {
		const attendu = { reponse: "f'\\left( x \\right) = 2 x", texte: "f'(x) = 2x" };
		for (const line of ['.dériver f', '.dériver f(x)']) {
			const [reg, ate] = both(line, ['f(x) = x^2']);
			expect(reg, line).toEqual(attendu);
			expect(ate, line).toEqual(attendu);
		}
	});

	it('dans la lettre de la fonction (N2)', () => {
		const attendu = { reponse: "g'\\left( t \\right) = 3 t^2", texte: "g'(t) = 3t^2" };
		for (const line of ['.dériver g', '.dériver g(t)']) {
			const [reg, ate] = both(line, ['g(t) = t^3']);
			expect(reg, line).toEqual(attendu);
			expect(ate, line).toEqual(attendu);
		}
	});

	it('la restriction effacée suit, et `avec` l’ôte (N3)', () => {
		const dite = {
			reponse: "f'\\left( x \\right) = \\dfrac{1}{x}\\text{,}\\quad\\text{pour }x > 0",
			texte: "f'(x) = 1/x, pour x > 0"
		};
		const otee = { reponse: "f'\\left( x \\right) = \\dfrac{1}{x}", texte: "f'(x) = 1/x" };
		for (const line of ['.dériver f', '.dériver f(x)']) {
			expect(both(line, ['f(x) = ln(x)']), line).toEqual([dite, dite]);
			expect(both(`${line} avec x > 0`, ['f(x) = ln(x)']), line).toEqual([otee, otee]);
		}
	});

	it('la variable de f redite ne change rien (L1)', () => {
		const attendu = { reponse: "f'\\left( x \\right) = 2 x", texte: "f'(x) = 2x" };
		expect(both('.dériver f ; x', ['f(x) = x^2'])).toEqual([attendu, attendu]);
		expect(both('.dériver f(x) ; x', ['f(x) = x^2'])).toEqual([attendu, attendu]);
	});

	it('les valeurs de la session (L2)', () => {
		expect(registre('.dériver f', ['a := 2', '.def f(x) = a*x+1'])).toEqual({
			reponse: "f'\\left( x \\right) = 2",
			texte: "f'(x) = 2"
		});
		expect(registre('.dériver f', ['.def f(x) = a*x+1'])).toEqual({
			reponse: "f'\\left( x \\right) = a",
			texte: "f'(x) = a"
		});
		// Une valeur qui contient la lettre de f n'est pas posée : a reste (revue)
		expect(registre('.dériver f', ['.def f(x) = a*x^2', 'a := 2x']).texte).toBe("f'(x) = 2ax");
		expect(registre('.dériver f(x)+0', ['.def f(x) = a*x^2', 'a := x']).reponse).toBe('2 a x');
		expect(atelier('.dériver f', ['f(x) = a*x+1'])).toEqual({
			reponse: "f'\\left( x \\right) = a",
			texte: "f'(x) = a"
		});
	});

	it("`.dériver f'` répond f″(x) = … (Q-D2)", () => {
		const attendu = { reponse: "f''\\left( x \\right) = 6 x", texte: "f''(x) = 6x" };
		for (const line of [".dériver f'", ".dériver f'(x)"]) {
			expect(both(line, ['f(x) = x^3']), line).toEqual([attendu, attendu]);
		}
	});

	it('la dernière étape de l’Atelier reste la formule seule, la carte f′ est créée (L3)', () => {
		const { result, session } = atelierLine('.dériver f', ['f(x) = x^2']);
		if (result.kind !== 'commande' || result.steps === undefined) throw new Error('étapes');
		expect(result.steps.at(-1)?.expressionLatex).toContain('= 2 x');
		expect(JSON.stringify(result.steps)).not.toContain("f'");
		expect(session.atelier.objects.map((o) => o.name)).toEqual(['f', "f'"]);
	});
});

describe('.dériver : une expression reste sans nom', () => {
	it('la dérivée seule, texte `d/dx(…) = …` (N4)', () => {
		expect(registre('.dériver 2x+3')).toEqual({ reponse: '2', texte: 'd/dx(2x+3) = 2' });
		expect(atelier('.dériver 2x+3')).toEqual({ reponse: '2', texte: 'd/dx(2x+3) = 2' });
		for (const [line, reponse] of [
			['.dériver f(x)+1', '2 x'],
			['.dériver 2f(x)', '4 x']
		] as const) {
			const [reg, ate] = both(line, ['f(x) = x^2']);
			expect(reg.reponse, line).toBe(reponse);
			expect(ate.reponse, line).toBe(reponse);
			expect(`${reg.texte} ${ate.texte}`, line).not.toContain("f'");
		}
	});

	it('`.dériver f(t)` pour f définie en x : une expression (Q-D1)', () => {
		const [reg, ate] = both('.dériver f(t)', ['f(x) = x^2']);
		expect(reg).toEqual({ reponse: '2 t', texte: 'd/dt(f(t)) = 2t' });
		expect(ate.reponse).toBe('2 t');
		expect(ate.texte).not.toContain("f'");
		// g définie en t, citée en x
		const [regG, ateG] = both('.dériver g(x)', ['g(t) = t^3']);
		expect(regG.reponse).toBe('3 x^2');
		expect(ateG.reponse).toBe('3 x^2');
	});

	it('f jamais définie : la lettre f, comme avant (E2)', () => {
		expect(registre('.dériver f').reponse).toBe('1');
		expect(atelier('.dériver f').reponse).toBe('1');
	});
});

describe('.dériver : une fonction composée se remplace en une passe (Q-D4)', () => {
	it.each([
		['f(x) = x^2', '.dériver f(2x)', '8 x'],
		['f(x) = x^2', '.dériver f(3x)', '18 x'],
		['f(x) = x^3', '.dériver f(2x)', '24 x^2'],
		['f(x) = sin(x)', '.dériver f(2x)', '2 \\cos\\left( 2 x \\right)'],
		['f(x) = x^2', '.dériver f(x^2)', '4 x^3']
	])('%s, %s → %s', (definition, line, reponse) => {
		const [reg, ate] = both(line, [definition]);
		expect(reg.reponse).toBe(reponse);
		expect(ate.reponse).toBe(reponse);
	});

	it('`f(x+1)` et une dérivée citée', () => {
		expect(registre('.dériver f(x+1)', ['.def f(x) = x^2']).texte).toBe('d/dx(f(x+1)) = 2(x+1)');
		expect(registre(".dériver f'(2x)", ['.def f(x) = x^3']).reponse).toBe('24 x');
	});
});

describe('.dériver : une fonction à plusieurs variables (Q-D3)', () => {
	const setup = ['.def f(x,y) = x*y^2'];

	it('`.dériver f` refuse et dit quoi écrire', () => {
		const refus = 'f a deux variables : écris par rapport à laquelle dériver, .dériver f(x,y) ; y.';
		expect(registre('.dériver f', setup)).toEqual({ refus });
		expect(registre('.dériver f(x)', setup)).toEqual({ refus });
		expect(registre('.dériver g', ['.def g(a,b,c) = a+b+c']).refus).toBe(
			'g a 3 variables : écris par rapport à laquelle dériver, .dériver g(a,b,c) ; c.'
		);
	});

	it('la commande proposée répond juste', () => {
		expect(registre('.dériver f(x,y) ; y', setup).reponse).toBe('2 x y');
		expect(registre('.dériver f(x,y) ; x', setup).reponse).toBe('y^2');
		expect(registre('.dériver f(x,y)', setup).reponse).toBe('y^2');
	});
});
