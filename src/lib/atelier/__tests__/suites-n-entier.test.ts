/**
 * « n est un rang » (chantier `registre-reference`, PR « n entier », phase 0
 * validée par David le 2026-12-01) : `.variations` d'une suite explicite étudie
 * u(n+1) − u(n) sur les rangs entiers (plus de dérivée, plus de réels),
 * `.résoudre` d'une ligne qui appelle une suite ramène les solutions aux rangs
 * entiers, un terme de récurrence trop grand pour un flottant garde une valeur
 * approchée (V160), et `f(x) = 0` avec f définie porte dans l'Atelier la note
 * du registre. Au registre ET dans l'Atelier, la même réponse.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput, type CalcResult } from '../calcul';
import { resolveCommand } from '../commands';

// =============================================================================
// Décor
// =============================================================================

interface Read {
	readonly refus?: string;
	readonly reponse?: string;
	readonly note?: string;
	readonly output?: string;
}

/** La réponse du registre à la ligne, après les lignes de mise en place. */
function registre(line: string, setup: readonly string[] = []): Read {
	const engine = new WebReplEngine();
	for (const s of setup) {
		const defined = engine.executeTyped(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s} — ${defined.output}`);
	}
	const result = engine.executeTyped(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return {
		...(result.answer !== undefined && { reponse: result.answer }),
		...(result.note !== undefined && { note: result.note }),
		output: result.output
	};
}

interface AtelierRead {
	readonly atelier: Atelier;
	readonly result: CalcResult;
}

/** La ligne dans l'Atelier, après les lignes de mise en place. */
function atelier(line: string, setup: readonly string[] = []): AtelierRead {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	return { atelier: session.atelier, result: runInput(session, line) };
}

/** Ce que l'Atelier montre : la réponse (LaTeX), sa note, ou le refus. */
function shown(read: AtelierRead): Read {
	const { result } = read;
	if (result.kind === 'refus') return { refus: result.message };
	if (result.kind !== 'calcul' && result.kind !== 'commande') {
		throw new Error(`ligne ${result.kind} : ${JSON.stringify(result).slice(0, 200)}`);
	}
	return {
		...(result.latex !== undefined && { reponse: result.latex }),
		...(result.note !== undefined && { note: result.note }),
		output: result.output
	};
}

/** Au registre et dans l'Atelier : la même réponse, la même note. */
function both(line: string, setup: readonly string[]): { registre: Read; atelier: Read } {
	return { registre: registre(line, setup), atelier: shown(atelier(line, setup)) };
}

function expectBoth(
	line: string,
	setup: readonly string[],
	expected: { readonly reponse?: string; readonly note?: string; readonly refus?: string }
): void {
	const read = both(line, setup);
	for (const side of [read.registre, read.atelier]) {
		if (expected.refus !== undefined) {
			expect(side.refus).toBe(expected.refus);
			continue;
		}
		expect(side.refus).toBeUndefined();
		if (expected.reponse !== undefined) expect(side.reponse).toBe(expected.reponse);
		expect(side.note).toBe(expected.note);
	}
}

const DIFFERENCE = 'u\\left( n + 1 \\right) - u\\left( n \\right) = ';
const LINEAR = ['u(n) = 2n+1'];
const QUADRATIC = ['u(n) = n^2-4n'];

// =============================================================================
// `.variations` d'une suite explicite
// =============================================================================

describe('V-N1 : `.variations u`, u(n) = 2n+1', () => {
	it.each([['.variations u'], ['.variations u(n)'], ['.variations u_n']])('%s', (line) => {
		expectBoth(line, LINEAR, {
			reponse: `${DIFFERENCE}2`,
			note: 'u(n+1) − u(n) > 0 pour tout n : u est croissante. Limite en +∞ : +∞.'
		});
	});

	it('plus de dérivée ni d’étude sur ℝ', () => {
		const read = both('.variations u', LINEAR);
		for (const side of [read.registre, read.atelier]) {
			expect(side.output).not.toContain("f'(n)");
			expect(side.output).not.toContain('-∞');
		}
	});
});

describe('V-N2 : u(n) = n^2-4n, décroissante puis croissante', () => {
	it('la différence 2n − 3, le changement au rang 2, le plus petit terme', () => {
		expectBoth('.variations u', QUADRATIC, {
			reponse: `${DIFFERENCE}2 n - 3`,
			note: "u(n+1) − u(n) < 0 pour n ≤ 1, > 0 pour n ≥ 2 : u est décroissante jusqu'au rang 2, croissante à partir du rang 2 ; plus petit terme u(2) = -4. Limite en +∞ : +∞."
		});
	});
});

describe('V-N3 : suites géométriques et constante', () => {
	it('3·2^n est croissante', () => {
		expectBoth('.variations u', ['u(n) = 3*2^n'], {
			note: 'u(n+1) − u(n) > 0 pour tout n : u est croissante. Limite en +∞ : +∞.'
		});
	});

	it('0,5^n est décroissante, de limite 0', () => {
		expectBoth('.variations u', ['u(n) = 0,5^n'], {
			note: 'u(n+1) − u(n) < 0 pour tout n : u est décroissante. Limite en +∞ : 0.'
		});
	});

	it('5 est constante', () => {
		expectBoth('.variations u', ['u(n) = 5'], {
			reponse: `${DIFFERENCE}0`,
			note: 'u(n+1) − u(n) = 0 pour tout n : u est constante. Limite en +∞ : 5.'
		});
	});
});

describe('V-L1 : la différence s’annule en un rang entier', () => {
	it('n^2-5n : u(2) = u(3) = −6', () => {
		expectBoth('.variations u', ['u(n) = n^2-5n'], {
			reponse: `${DIFFERENCE}2 n - 4`,
			note: "u(n+1) − u(n) < 0 pour n ≤ 1, = 0 pour n = 2, > 0 pour n ≥ 3 : u est décroissante jusqu'au rang 2, u(2) = u(3) = -6, croissante à partir du rang 3. Limite en +∞ : +∞."
		});
	});
});

describe('V-L2 : 1/n, étudiée à partir du rang 1', () => {
	it('décroissante, de limite 0', () => {
		expectBoth('.variations u', ['u(n) = 1/n'], {
			note: 'u(n+1) − u(n) < 0 pour tout n ≥ 1 : u est décroissante. Limite en +∞ : 0.'
		});
	});
});

describe('V-L3 : ni croissante ni décroissante', () => {
	it.each([['(-1)^n'], ['(-2)^n']])('%s', (body) => {
		expectBoth('.variations u', [`u(n) = ${body}`], {
			note: "u n'est ni croissante ni décroissante : u(1) < u(0) et u(2) > u(1)."
		});
	});

	it('sin(n) : deux écarts de signes contraires', () => {
		expectBoth('.variations u', ['u(n) = sin(n)'], {
			note: "u n'est ni croissante ni décroissante : u(1) > u(0) et u(3) < u(2)."
		});
	});
});

describe('V-E1 : signe non établi, refus honnête', () => {
	it('√n : jamais l’étude sur ℝ', () => {
		const read = both('.variations u', ['u(n) = sqrt(n)']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.reponse).toBeUndefined();
			expect(side.refus).toBe(
				'Je ne sais pas trouver le signe de u(n+1) − u(n) sur les rangs : je ne conclus pas sur les variations de u.'
			);
		}
	});
});

describe('V-E2 : inchangés', () => {
	it('une récurrence reste refusée', () => {
		const read = both('.variations u', ['u(n+1) = 2u(n)', 'u(0) = 3']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.refus).toBe(
				"« u » est une suite récurrente : les commandes ne s'en servent pas. Ses termes se calculent un par un, comme u(5)."
			);
		}
	});

	it.each([['.variations n^2-4n'], ['.variations x^2-4x']])('%s : l’étude de fonction', (line) => {
		const read = both(line, []);
		expect(read.registre.output).toContain('Dérivée');
		expect(read.atelier.output).toContain('Dérivée');
	});

	it('une fonction de x : l’étude de fonction', () => {
		expect(registre('.variations f', ['f(x) = x^2']).output).toContain('Dérivée');
		expect(shown(atelier('.variations f', ['f(x) = x^2'])).output).toContain('Dérivée');
	});
});

// =============================================================================
// `.résoudre` quand la ligne appelle une suite
// =============================================================================

describe('R-N1 : équations, n entier', () => {
	it('u(n) = 11 → S = {5}', () => {
		expectBoth('.résoudre u(n) = 11', LINEAR, { reponse: 'S = \\left\\{ 5 \\right\\}' });
	});

	it('u(n) = 4 → aucun rang, et pourquoi', () => {
		expectBoth('.résoudre u(n) = 4', LINEAR, {
			reponse: '\\text{aucun rang}',
			note: "n = 3/2 n'est pas un entier."
		});
	});

	it('`u_n = 11` aussi', () => {
		expectBoth('.résoudre u_n = 11', LINEAR, { reponse: 'S = \\left\\{ 5 \\right\\}' });
	});
});

describe('R-N2 : inéquations, écrites n ≥ 50, 1 ≤ n ≤ 3', () => {
	it.each([
		['.résoudre u(n) > 100', LINEAR, 'n \\geq 50'],
		['.résoudre u_n > 100', LINEAR, 'n \\geq 50'],
		['.résoudre u(n) < 10', LINEAR, 'n \\leq 4'],
		['.résoudre u(n) < 0', QUADRATIC, '1 \\leq n \\leq 3'],
		['.résoudre u(n) > 10', QUADRATIC, 'n \\geq 6']
	])('%s', (line, setup, expected) => {
		expectBoth(line, setup, { reponse: expected });
	});
});

describe('R-L1 : solutions écartées', () => {
	it('n^2-4n = 5 : −1 écarté', () => {
		expectBoth('.résoudre u(n) = 5', QUADRATIC, {
			reponse: 'S = \\left\\{ 5 \\right\\}',
			note: 'n = -1 est écarté : un rang est positif.'
		});
	});

	it('n^2-4n = 4 : aucun rang', () => {
		const read = both('.résoudre u(n) = 4', QUADRATIC);
		for (const side of [read.registre, read.atelier]) {
			expect(side.reponse).toBe('\\text{aucun rang}');
			expect(side.note).toMatch(/^n = .+ et n = .+ ne sont pas des entiers\.$/);
		}
	});

	it('2^n = 100 : aucun rang', () => {
		const read = both('.résoudre u(n) = 100', ['u(n) = 2^n']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.reponse).toBe('\\text{aucun rang}');
			expect(side.note).toMatch(/n'est pas un entier\.$/);
		}
	});

	it('2^n = 8 : S = {3}', () => {
		expectBoth('.résoudre u(n) = 8', ['u(n) = 2^n'], { reponse: 'S = \\left\\{ 3 \\right\\}' });
	});
});

describe('R-L2 : aucun rang, tous les rangs', () => {
	it('2n+1 < 0 : aucun rang', () => {
		expectBoth('.résoudre u(n) < 0', LINEAR, { reponse: '\\text{aucun rang}' });
	});

	it('2n+1 > −5 : tous les rangs', () => {
		expectBoth('.résoudre u(n) > -5', LINEAR, { reponse: '\\text{tous les rangs}' });
	});

	it('1/n > 0 : tous les rangs (à partir du rang 1)', () => {
		expectBoth('.résoudre u(n) > 0', ['u(n) = 1/n'], { reponse: '\\text{tous les rangs}' });
	});
});

describe('R-L3 : dans un intervalle, deux suites', () => {
	it('`dans [0;200]` → 50 ≤ n ≤ 200', () => {
		expectBoth('.résoudre u(n) > 100 dans [0;200]', LINEAR, { reponse: '50 \\leq n \\leq 200' });
	});

	it('u(n) = v(n) : un rang entier', () => {
		const setup = ['u(n) = 2n+1', 'v(n) = n+5'];
		expectBoth('.résoudre u(n) = v(n)', setup, { reponse: 'S = \\left\\{ 4 \\right\\}' });
		expectBoth('.résoudre u(n) > v(n)', setup, { reponse: 'n \\geq 5' });
	});
});

describe('R-L4 : le seuil en ln reste tel quel (tranché)', () => {
	const THRESHOLD = 'n > \\dfrac{\\ln\\left( 100 \\right)}{\\ln\\left( 2 \\right)} \\approx 6{,}64';

	it('`.résoudre 2^n > 100`', () => {
		expectBoth('.résoudre 2^n > 100', [], { reponse: THRESHOLD });
	});

	it('`.résoudre u(n) > 100`, u(n) = 2^n', () => {
		expectBoth('.résoudre u(n) > 100', ['u(n) = 2^n'], { reponse: THRESHOLD });
	});
});

describe('R-E1 : sans suite, rien ne change', () => {
	it('`.résoudre 2n+1 = 4` reste sur ℝ', () => {
		expectBoth('.résoudre 2n+1 = 4', [], { reponse: 'S = \\left\\{ \\dfrac{3}{2} \\right\\}' });
	});

	it('`u(x) = 4` reste sur ℝ', () => {
		expectBoth('.résoudre u(x) = 4', LINEAR, {
			reponse: 'S = \\left\\{ \\dfrac{3}{2} \\right\\}'
		});
	});

	it('ce que le moteur ne sait pas résoudre reste refusé', () => {
		const read = both('.résoudre u(n) = 3', ['u(n) = n+sin(n)']);
		expect(read.registre.refus).toBeDefined();
		expect(read.atelier.refus).toBeDefined();
	});
});

// =============================================================================
// V160 — un terme trop grand pour un flottant
// =============================================================================

describe('V160 : u(n+1) = u(n)^2, u(0) = 2', () => {
	const SQUARING = ['u(n+1) = u(n)^2', 'u(0) = 2'];

	it('T-N1 : u(12) ≈ 1,04438888141315 × 10^1233', () => {
		expectBoth('u(12)', SQUARING, {
			reponse: '\\approx 1{,}04438888141315 \\times 10^{1233}'
		});
	});

	it('un calcul sur ce terme : la valeur approchée, comme les autres', () => {
		expectBoth('u(12)+1', SQUARING, { reponse: '\\approx 1{,}0444 \\times 10^{1233}' });
	});

	it('T-E1 : u(500) est trop grand pour être calculé, vite', () => {
		const start = Date.now();
		expectBoth('u(500)', SQUARING, { refus: 'u(500) est trop grand pour être calculé.' });
		expect(Date.now() - start).toBeLessThan(3000);
	});

	it('plus jamais « la suite diverge »', () => {
		const read = both('u(30)', SQUARING);
		expect(read.registre.refus).not.toContain('diverge');
		expect(read.atelier.refus).not.toContain('diverge');
	});
});

// =============================================================================
// A-N1 — la note de redéfinition dans l'Atelier
// =============================================================================

describe('A-N1 : `f(x) = 0` quand f existe, dans l’Atelier', () => {
	function note(line: string, setup: readonly string[]): string | undefined {
		const read = atelier(line, setup);
		expect(read.result.kind).toBe('definition');
		return read.result.kind === 'definition' ? read.result.note : undefined;
	}

	it('la carte change et la ligne le dit, comme au registre', () => {
		const read = atelier('f(x) = 0', ['f(x) = x^2']);
		expect(read.atelier.get('f')?.definition).toBe('0');
		expect(note('f(x) = 0', ['f(x) = x^2'])).toBe(
			'f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0'
		);
	});

	it('même formule, ou même fonction dans une autre lettre : pas de note', () => {
		expect(note('f(x) = x^2', ['f(x) = x^2'])).toBeUndefined();
		expect(note('f(t) = t^2', ['f(x) = x^2'])).toBeUndefined();
	});

	it('une suite : remplacée, sans « Pour résoudre »', () => {
		expect(note('u(n) = 0', ['u(n) = 2n'])).toBe('u est remplacée (elle valait 2n).');
	});

	it('pas de note à la première définition', () => {
		expect(note('f(x) = x^2', [])).toBeUndefined();
	});
});
