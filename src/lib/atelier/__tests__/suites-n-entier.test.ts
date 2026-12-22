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
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { resolveCommand } from '../commands';
import { parse } from '#lib/mathAST/cli/core/pipeline.ts';
import { firstRankOf } from '#lib/mathAST/cli/core/integer-ranks.ts';
import { sequenceVariations } from '#lib/mathAST/cli/core/sequence-variations.ts';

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
	const session = consoleSession();
	for (const s of setup) {
		const defined = session.runTyped(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s} — ${defined.output}`);
	}
	const result = session.runTyped(resolveCommand(line));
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

// V341 : l'Atelier groupe les chiffres, le registre non
const ungrouped = (s: string): string => s.replace(/(?<=\d)(?:\\,|\u202f)(?=\d)/g, '');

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
		if (expected.reponse !== undefined) {
			const shown =
				side === read.atelier && side.reponse !== undefined
					? ungrouped(side.reponse)
					: side.reponse;
			expect(shown).toBe(expected.reponse);
		}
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
			note: "u(n+1) − u(n) < 0 pour n ≤ 1, = 0 pour n = 2, > 0 pour n ≥ 3 : u est décroissante jusqu'au rang 2, croissante à partir du rang 3 ; plus petit terme u(2) = u(3) = -6. Limite en +∞ : +∞."
		});
	});
});

describe('V-L2 : 1/n, étudiée à partir du rang 1', () => {
	it('décroissante, de limite 0', () => {
		expectBoth('.variations u', ['u(n) = 1/n'], {
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas. u(n+1) − u(n) < 0 pour tout n ≥ 1 : u est décroissante. Limite en +∞ : 0."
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

const SIGN_NOT_FOUND =
	'Je ne sais pas trouver le signe de u(n+1) − u(n) sur les rangs : je ne conclus pas sur les variations de u.';

describe('V-F : signe de la différence non trouvé, la fonction est monotone', () => {
	it('√n : croissante, par la fonction', () => {
		expectBoth('.variations u', ['u(n) = sqrt(n)'], {
			reponse: 'x \\mapsto \\sqrt{x}',
			note: 'x ↦ √x est croissante sur [0 ; +∞[, donc u est croissante. Limite en +∞ : +∞.'
		});
	});

	it('ln(n) : à partir du rang 1', () => {
		expectBoth('.variations u', ['u(n) = ln(n)'], {
			reponse: 'x \\mapsto \\ln\\left( x \\right)',
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas. x ↦ ln(x) est croissante sur [1 ; +∞[, donc u est croissante. Limite en +∞ : +∞."
		});
	});

	it('3^n/n : croissante sur [1 ; +∞[', () => {
		expectBoth('.variations u', ['u(n) = 3^n/n'], {
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas. x ↦ 3^x/x est croissante sur [1 ; +∞[, donc u est croissante."
		});
	});

	it('ln(n) − n : dérivée nulle au premier rang seulement, décroissante', () => {
		expectBoth('.variations u', ['u(n) = ln(n) - n'], {
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas. x ↦ ln(x)-x est décroissante sur [1 ; +∞[, donc u est décroissante. Limite en +∞ : −∞."
		});
	});

	it('le signe de la différence trouvé : toujours la différence, jamais la fonction', () => {
		const read = both('.variations u', LINEAR);
		for (const side of [read.registre, read.atelier]) expect(side.note).not.toContain('↦');
	});

	it('rang de départ de la carte : ln(n)/n décroît sur [3 ; +∞[', () => {
		const body = parse('ln(n)/n').ast;
		if (body === undefined) throw new Error('lecture');
		const from1 = sequenceVariations('u', body, 1);
		expect(from1.ok && from1.note).not.toContain('↦');
		const from3 = sequenceVariations('u', body, 3);
		// u(2) existe : la phrase ne dit pas le contraire
		expect(from3.ok && from3.note).toBe(
			'u est étudiée à partir du rang 3. x ↦ ln(x)/x est décroissante sur [3 ; +∞[, donc u est décroissante. Limite en +∞ : 0.'
		);
	});
});

describe('V-E1 : fonction non monotone sur tout l’intervalle, refus honnête', () => {
	it.each([
		['sqrt(n) - n', 'croît puis décroît (sommet en 1/4)'],
		['n + sin(n)', 'dérivée nulle à l’intérieur']
	])('%s : %s', (body) => {
		const read = both('.variations u', [`u(n) = ${body}`]);
		for (const side of [read.registre, read.atelier]) {
			expect(side.reponse).toBeUndefined();
			expect(side.refus).toBe(SIGN_NOT_FOUND);
		}
	});
});

describe('V-L3 avant la fonction : deux écarts contraires concluent d’abord', () => {
	it('ln(n)/n depuis le rang 1 : ni croissante ni décroissante', () => {
		expectBoth('.variations u', ['u(n) = ln(n)/n'], {
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas. u n'est ni croissante ni décroissante : u(2) > u(1) et u(4) < u(3). Limite en +∞ : 0."
		});
	});
});

describe('V163 : une grande puissance au dénominateur rend la main', () => {
	const REFUSAL =
		'Je ne sais pas trouver le signe de u(n+1) − u(n) sur les rangs : je ne conclus pas sur les variations de u.';

	it.each([['1,5^n/n^100'], ['2^n/n^100']])('u(n) = %s : refus, sans geler', (body) => {
		const start = performance.now();
		expectBoth('.variations u', [`u(n) = ${body}`], { refus: REFUSAL });
		expect(performance.now() - start).toBeLessThan(10_000);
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

describe('V162 : un seuil au-delà de 100', () => {
	it.each([
		['.résoudre u(n) < 0,01', '1/n', 'n \\geq 101'],
		['.résoudre u(n) <= 0,01', '1/n', 'n \\geq 100'],
		['.résoudre u(n) > 0,01', '1/n', '1 \\leq n \\leq 99'],
		['.résoudre u(n) < 1/1000', '1/n', 'n \\geq 1001'],
		['.résoudre u(n) < 1/100', '1/n', 'n \\geq 101'],
		['.résoudre u(n) < 0,01', '3/n', 'n \\geq 301']
	])('%s, u(n) = %s', (line, body, expected) => {
		expectBoth(line, [`u(n) = ${body}`], {
			reponse: expected,
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas."
		});
	});

	it.each([
		['.résoudre u(n) > 1000', 'n \\geq 500'],
		['.résoudre u(n) > 201', 'n \\geq 101']
	])('%s, u(n) = 2n+1', (line, expected) => {
		expectBoth(line, LINEAR, { reponse: expected });
	});

	it('sans suite : x > 100', () => {
		expectBoth('.résoudre x > 100', [], { reponse: 'S = ]100 ; +\\infty[' });
	});
});

describe('revue de V162 : une valeur minuscule au-delà de 100, refus et pas une réponse fausse', () => {
	it('.résoudre e^(-x) < e^(-150)', () => {
		const read = both('.résoudre e^(-x) < e^(-150)', []);
		for (const side of [read.registre, read.atelier]) {
			expect(side.refus).toBe('Je ne sais pas encore résoudre cette inéquation.');
		}
	});

	it('.résoudre (x-100)*e^(-x) > 0 : la réponse, lue facteur par facteur (V164)', () => {
		const read = both('.résoudre (x-100)*e^(-x) > 0', []);
		for (const side of [read.registre, read.atelier]) {
			expect(side.refus).toBeUndefined();
			expect(side.reponse).toBe('S = ]100 ; +\\infty[');
		}
	});

	it('.variations de (x-101)e^(-x) : jamais « constante » sur ]102 ; +∞[', () => {
		// f′ y est « inconnue », pas « nulle » : la forme factorisée n'est reprise
		// que sur un signe nul (V164), le refus honnête reste au-delà de 100
		const read = both('.variations f', ['f(x) = (x-101)*e^(-x)']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.output ?? '').toContain(']102 ; +∞[ : ?  (sens indéterminé)');
		}
	});

	it('.variations de (x-60)e^(-x) : décroissante sur ]61 ; +∞[, f′ lue factorisée (V164)', () => {
		const read = both('.variations f', ['f(x) = (x-60)*e^(-x)']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.output ?? '').toContain(']61 ; +∞[ : -  (f décroissante)');
		}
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
			expect(side.note).toBe('n = 2-2√2 et n = 2+2√2 ne sont pas des entiers.');
		}
	});

	it("n^2-5n = 5 : la note s'écrit sans accolades ni sqrt (vu à l'écran)", () => {
		const read = both('.résoudre u(n) = 5', ['u(n) = n^2-5n']);
		for (const side of [read.registre, read.atelier]) {
			expect(side.note).toBe('n = (5-3√5)/2 et n = (5+3√5)/2 ne sont pas des entiers.');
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
		expectBoth('.résoudre u(n) > 0', ['u(n) = 1/n'], {
			reponse: '\\text{tous les rangs}',
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas."
		});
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

// =============================================================================
// Revue de la PR « n entier »
// =============================================================================

describe('revue 1 : une valeur de la session dans la formule', () => {
	it('`a = 2`, `u(n) = a n`', () => {
		const reg = ['a = 2', 'u(n) = a n'];
		const at = reg;
		const note = 'u(n+1) − u(n) > 0 pour tout n : u est croissante. Limite en +∞ : +∞.';
		for (const side of [registre('.variations u', reg), shown(atelier('.variations u', at))]) {
			expect(side).toMatchObject({ reponse: `${DIFFERENCE}2`, note });
		}
		expect(registre('.résoudre u(n) > 7', reg).reponse).toBe('n \\geq 4');
		expect(shown(atelier('.résoudre u(n) > 7', at)).reponse).toBe('n \\geq 4');
	});
});

describe('revue 2 : une suite constante', () => {
	it.each([
		['.résoudre u(n) = 5', '\\text{tous les rangs}'],
		['.résoudre u(n) > 4', '\\text{tous les rangs}'],
		['.résoudre u(n) = 4', '\\text{aucun rang}']
	])('%s', (line, expected) => {
		expectBoth(line, ['u(n) = 5'], { reponse: expected });
	});
});

describe('revue 3 : un premier rang qui n’est pas 0 se voit', () => {
	it('√(n−2) < 3 → 2 ≤ n ≤ 10', () => {
		expectBoth('.résoudre u(n) < 3', ['u(n) = sqrt(n-2)'], {
			reponse: '2 \\leq n \\leq 10',
			note: "u est étudiée à partir du rang 2 : u(1) n'existe pas."
		});
	});

	it('ln(n) < 1 → 1 ≤ n ≤ 2', () => {
		expectBoth('.résoudre u(n) < 1', ['u(n) = ln(n)'], {
			reponse: '1 \\leq n \\leq 2',
			note: "u est étudiée à partir du rang 1 : u(0) n'existe pas."
		});
	});

	it('`.variations` de 1/(n−3) le dit aussi', () => {
		expectBoth('.variations u', ['u(n) = 1/(n-3)'], {
			note: "u est étudiée à partir du rang 4 : u(3) n'existe pas. u(n+1) − u(n) < 0 pour tout n ≥ 4 : u est décroissante. Limite en +∞ : 0."
		});
	});

	it('1/(n²−5n+6) : le premier rang lu sur l’ensemble, après le dernier terme inexistant', () => {
		expectBoth('.résoudre u(n) > 0', ['u(n) = 1/(n^2-5n+6)'], {
			reponse: '\\text{tous les rangs}',
			note: "u est étudiée à partir du rang 4 : u(3) n'existe pas."
		});
	});
});

describe('revue 4 : le premier rang au-delà des termes calculés', () => {
	it('1/(n−250) commence au rang 251', () => {
		const body = parse('1/(n-250)').ast;
		expect(body && firstRankOf(body)).toBe(251);
	});
});

describe('revue 4, puis V162 : un seuil ou un premier rang au-delà de 100', () => {
	// Refusées jusqu'à V162 : le signe n'était pas lu au-delà de 100
	it.each([
		['.résoudre u(n) > 1000000', 'n^2', 'n \\geq 1001', undefined],
		[
			'.résoudre u(n) < 0',
			'1/(n-250)',
			'\\text{aucun rang}',
			"u est étudiée à partir du rang 251 : u(250) n'existe pas."
		]
	])('%s, u(n) = %s', (line, body, reponse, note) => {
		expectBoth(line, [`u(n) = ${body}`], { reponse, note });
	});

	it('`.variations` de 1/(n−250) : décroissante à partir du rang 251', () => {
		expectBoth('.variations u', ['u(n) = 1/(n-250)'], {
			note: "u est étudiée à partir du rang 251 : u(250) n'existe pas. u(n+1) − u(n) < 0 pour tout n ≥ 251 : u est décroissante. Limite en +∞ : 0."
		});
	});

	it('`.variations` : pas de premier rang garanti, refus des deux côtés', () => {
		expectBoth('.variations u', ['u(n) = tan(n)'], {
			refus: 'Je ne sais pas calculer les termes de u : je ne trouve pas son premier rang.'
		});
	});
});

describe('revue 6 : l’opposé d’un terme trop grand', () => {
	it('-u(12) : 15 chiffres des deux côtés', () => {
		expectBoth('-u(12)', ['u(n+1) = u(n)^2', 'u(0) = 2'], {
			reponse: '\\approx -1{,}04438888141315 \\times 10^{1233}'
		});
	});
});

describe('revue 8 : un palier au sommet', () => {
	it('-n^2+7n : plus grand terme u(3) = u(4) = 12', () => {
		expectBoth('.variations u', ['u(n) = -n^2+7n'], {
			reponse: `${DIFFERENCE}-2 n + 6`,
			note: "u(n+1) − u(n) > 0 pour n ≤ 2, = 0 pour n = 3, < 0 pour n ≥ 4 : u est croissante jusqu'au rang 3, décroissante à partir du rang 4 ; plus grand terme u(3) = u(4) = 12. Limite en +∞ : −∞."
		});
	});
});

describe('revue 10 : un terme hors de portée se refuse vite', () => {
	it('u(n+1) = u(n)^2/3 + 1/7, u(0) = 5 : u(15)', () => {
		const start = Date.now();
		expectBoth('u(15)', ['u(n+1) = u(n)^2/3 + 1/7', 'u(0) = 5'], {
			refus: 'u(15) est trop grand pour être calculé.'
		});
		expect(Date.now() - start).toBeLessThan(3000);
	});
});

describe('revue 11 : 10^(-n), 2^(-n) sont géométriques', () => {
	it.each([['10^(-n)'], ['2^(-n)']])('%s est décroissante, de limite 0', (body) => {
		expectBoth('.variations u', [`u(n) = ${body}`], {
			note: 'u(n+1) − u(n) < 0 pour tout n : u est décroissante. Limite en +∞ : 0.'
		});
	});
});

describe('Atelier : le rang de départ de la carte (« à partir du rang »)', () => {
	function withCardFrom(first: number, line: string): CalcResult {
		const session = { atelier: new Atelier(), engine: new WebReplEngine() };
		runInput(session, 'u(n) = 2n+1');
		session.atelier.setSequence('u', { firstIndex: first });
		return runInput(session, line);
	}

	it('.résoudre u(n) < 10 avec une suite qui commence au rang 3 : 3 ≤ n ≤ 4', () => {
		const result = withCardFrom(3, '.résoudre u(n) < 10');
		if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
		expect(result.latex).toBe('3 \\leq n \\leq 4');
		// u(2) existe : la carte commence plus loin, rien de plus
		expect(result.note).toBe('u est étudiée à partir du rang 3.');
	});

	it('.résoudre u(n) = 3 : le rang 1 est écarté', () => {
		const result = withCardFrom(3, '.résoudre u(n) = 3');
		if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
		expect(result.latex).toBe('\\text{aucun rang}');
	});

	it('.résoudre : le rang de départ sous le premier terme qui existe ne change rien', () => {
		const session = { atelier: new Atelier(), engine: new WebReplEngine() };
		runInput(session, 'u(n) = 1/(n-3)');
		session.atelier.setSequence('u', { firstIndex: 2 });
		const result = runInput(session, '.résoudre u(n) > 0');
		if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
		expect(result.note).toBe("u est étudiée à partir du rang 4 : u(3) n'existe pas.");
	});

	it('.variations u le dit', () => {
		const result = withCardFrom(3, '.variations u');
		if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
		expect(result.note).toContain('pour tout n ≥ 3');
	});
});
