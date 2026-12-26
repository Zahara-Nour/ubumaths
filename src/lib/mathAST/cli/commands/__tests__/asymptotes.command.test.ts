/**
 * `.asymptotes` (PR C10b-4 du chantier `registre-reference`) : les asymptotes
 * d'une courbe, exactes quand les limites le sont, approchées sinon (dites
 * comme telles), rangées pour la vue Graphe.
 *
 * Comportements validés par David le 2026-12-04 (phase 0 de C10b-4,
 * Q-C10b4-1 (a) et Q-C10b4-2 (a)).
 */

import { describe, it, expect } from 'vitest';
import { AsymptotesCommand } from '../asymptotes.command';
import type { CommandContext, CommandResult } from '../../types';
import { createDefaultRegistry } from '../index';
import { WebReplEngine } from '../../web/web-repl-engine';

// =============================================================================
// Outils
// =============================================================================

const command = new AsymptotesCommand();

/** La ligne `.asymptotes <input>`, exécutée par la commande. */
function run(input: string): CommandResult {
	const ctx: CommandContext = { input, format: 'custom', options: {}, isRepl: false };
	return command.execute(ctx);
}

/** Le texte de la réponse. */
function said(input: string): string {
	const result = run(input);
	expect(result.success, result.error?.message).toBe(true);
	return result.output;
}

// =============================================================================
// La commande
// =============================================================================

describe('.asymptotes : la commande', () => {
	it('est enregistrée, avec l’alias asymptote', () => {
		const registry = createDefaultRegistry();
		expect(registry.get('asymptotes')?.name).toBe('asymptotes');
		expect(registry.get('asymptote')?.name).toBe('asymptotes');
	});
});

// =============================================================================
// Fractions rationnelles : division euclidienne
// =============================================================================

describe('.asymptotes d’une fraction rationnelle', () => {
	it('(2x+1)/(x-1) : verticale x = 1, horizontale y = 2', () => {
		const result = run('(2x+1)/(x-1)');
		expect(result.output).toBe(
			'Asymptote verticale : x = 1. Asymptote horizontale : y = 2 en -∞ et en +∞.'
		);
		expect(result.answer).toBe(
			'\\text{Asymptote verticale : } x = 1 \\text{ ; } ' +
				'\\text{Asymptote horizontale : } y = 2\\text{ en }-\\infty\\text{ et en }+\\infty'
		);
		expect(result.asymptotes).toEqual([
			{ kind: 'vertical', side: 'both', approached: false, coefficients: [1], latex: 'x = 1' },
			{ kind: 'horizontal', side: 'both', approached: false, coefficients: [2], latex: 'y = 2' }
		]);
	});

	it('(x^2+3x)/(x-2) : verticale x = 2, oblique y = x + 5', () => {
		const result = run('(x^2+3x)/(x-2)');
		expect(result.output).toBe(
			'Asymptote verticale : x = 2. Asymptote oblique : y = x + 5 en -∞ et en +∞.'
		);
		expect(result.asymptotes?.[1]).toEqual({
			kind: 'oblique',
			side: 'both',
			approached: false,
			coefficients: [5, 1],
			latex: 'y = x + 5'
		});
	});

	it('x^3/(x-1) : courbe asymptote y = x² + x + 1', () => {
		const result = run('x^3/(x-1)');
		expect(result.output).toBe(
			'Asymptote verticale : x = 1. Courbe asymptote : y = x^2 + x + 1 en -∞ et en +∞.'
		);
		expect(result.asymptotes?.[1]).toMatchObject({
			kind: 'curve',
			side: 'both',
			approached: false,
			coefficients: [1, 1, 1]
		});
	});

	it('1/(x^2-4) : x = -2, x = 2, y = 0', () => {
		expect(said('1/(x^2-4)')).toBe(
			'Asymptote verticale : x = -2. Asymptote verticale : x = 2. ' +
				'Asymptote horizontale : y = 0 en -∞ et en +∞.'
		);
	});

	it('1/x : x = 0, y = 0', () => {
		expect(said('1/x')).toBe(
			'Asymptote verticale : x = 0. Asymptote horizontale : y = 0 en -∞ et en +∞.'
		);
	});

	it('1/(x^2+1) : y = 0 seule', () => {
		expect(said('1/(x^2+1)')).toBe('Asymptote horizontale : y = 0 en -∞ et en +∞.');
	});

	it('(x^2+1)/x : x = 0, y = x', () => {
		expect(said('(x^2+1)/x')).toBe(
			'Asymptote verticale : x = 0. Asymptote oblique : y = x en -∞ et en +∞.'
		);
	});

	it('x+1+1/x : x = 0, y = x + 1 des deux côtés', () => {
		expect(said('x+1+1/x')).toBe(
			'Asymptote verticale : x = 0. Asymptote oblique : y = x + 1 en -∞ et en +∞.'
		);
	});
});

// =============================================================================
// Limites exactes
// =============================================================================

describe('.asymptotes par les limites exactes', () => {
	it('ln(x) : x = 0 à droite, rien en +∞', () => {
		const result = run('ln(x)');
		expect(result.output).toBe('Asymptote verticale : x = 0 (à droite).');
		expect(result.answer).toBe('\\text{Asymptote verticale : } x = 0\\text{ (à droite)}');
		expect(result.asymptotes).toEqual([
			{ kind: 'vertical', side: 'right', approached: false, coefficients: [0], latex: 'x = 0' }
		]);
	});

	it('e^x : y = 0 en -∞', () => {
		expect(said('e^x')).toBe('Asymptote horizontale : y = 0 en -∞.');
	});

	it('e^(1/x) : x = 0 à droite, y = 1 des deux côtés', () => {
		expect(said('e^(1/x)')).toBe(
			'Asymptote verticale : x = 0 (à droite). Asymptote horizontale : y = 1 en -∞ et en +∞.'
		);
	});

	it('ln(x)/x : x = 0 à droite, y = 0 en +∞', () => {
		expect(said('ln(x)/x')).toBe(
			'Asymptote verticale : x = 0 (à droite). Asymptote horizontale : y = 0 en +∞.'
		);
	});

	it('1/ln(x) : x = 1 des deux côtés, y = 0 en +∞', () => {
		expect(said('1/ln(x)')).toBe(
			'Asymptote verticale : x = 1. Asymptote horizontale : y = 0 en +∞.'
		);
	});

	it('sqrt(x^2+1) : y = -x en -∞, y = x en +∞, exactes', () => {
		const result = run('sqrt(x^2+1)');
		expect(result.output).toBe(
			'Asymptote oblique : y = -x en -∞. Asymptote oblique : y = x en +∞.'
		);
		expect(result.asymptotes).toEqual([
			{ kind: 'oblique', side: 'left', approached: false, coefficients: [0, -1], latex: 'y = -x' },
			{ kind: 'oblique', side: 'right', approached: false, coefficients: [0, 1], latex: 'y = x' }
		]);
	});

	it('x+e^(-x) : y = x en +∞', () => {
		expect(said('x+e^(-x)')).toBe('Asymptote oblique : y = x en +∞.');
	});

	it('x e^(-x) : y = 0 en +∞', () => {
		expect(said('x e^(-x)')).toBe('Asymptote horizontale : y = 0 en +∞.');
	});

	it('e^x/x : x = 0, y = 0 en -∞', () => {
		expect(said('e^x/x')).toBe('Asymptote verticale : x = 0. Asymptote horizontale : y = 0 en -∞.');
	});

	it('x/sqrt(x^2+1) : y = -1 en -∞, y = 1 en +∞', () => {
		expect(said('x/sqrt(x^2+1)')).toBe(
			'Asymptote horizontale : y = -1 en -∞. Asymptote horizontale : y = 1 en +∞.'
		);
	});

	it('sin(x)/x : y = 0 des deux côtés, pas de verticale en 0', () => {
		expect(said('sin(x)/x')).toBe('Asymptote horizontale : y = 0 en -∞ et en +∞.');
	});
});

// =============================================================================
// Aucune asymptote
// =============================================================================

describe('.asymptotes : aucune', () => {
	for (const expression of ['x^2', 'sin(x)', 'sqrt(x)', 'x ln(x)', '(x^2-1)/(x-1)', '5', '3x-7']) {
		it(`${expression} : aucune asymptote`, () => {
			const result = run(expression);
			expect(result.output).toBe('Aucune asymptote.');
			expect(result.answer).toBe('\\text{Aucune asymptote.}');
			expect(result.asymptotes).toEqual([]);
		});
	}

	// V195 : la courbe SE CONFOND avec y = x − 2 sur [2 ; +∞[ : pas une asymptote
	it('abs(x-2) : aucune asymptote (V195)', () => {
		expect(said('abs(x-2)')).toBe('Aucune asymptote.');
	});

	it('abs(x-5) : aucune asymptote non plus', () => {
		expect(said('abs(x-5)')).toBe('Aucune asymptote.');
	});
});

// =============================================================================
// Approchées (Q-C10b4-1 (a))
// =============================================================================

describe('.asymptotes approchées, dites comme telles', () => {
	// arctan(x), 1/(1+e^(-x)), 2x-1+ln(x)/x et x e^(1/x) - x servaient
	// d'exemples : leurs limites sont exactes depuis V212 (bloc suivant).
	it('x arctan(x) sin(1/x) : y ≈ ±1.5708', () => {
		const result = run('arctan(x)*x*sin(1/x)');
		expect(result.output).toBe(
			'Asymptote horizontale (approchée) : y ≈ -1.5708 en -∞. ' +
				'Asymptote horizontale (approchée) : y ≈ 1.5708 en +∞.'
		);
		expect(result.asymptotes?.[1]).toMatchObject({
			kind: 'horizontal',
			side: 'right',
			approached: true,
			latex: 'y \\approx 1.5708'
		});
		expect(result.asymptotes?.[1].coefficients[0]).toBeCloseTo(Math.PI / 2, 3);
	});

	it('2x+x*arctan(1/x) : y ≈ 2x + 1 des deux côtés', () => {
		const result = run('2x+x*arctan(1/x)');
		expect(result.output).toBe('Asymptote oblique (approchée) : y ≈ 2x + 1 en -∞ et en +∞.');
		expect(result.asymptotes?.[0]).toMatchObject({
			kind: 'oblique',
			side: 'both',
			approached: true
		});
	});

	it('par la porte : virgule décimale (1,5708)', () => {
		const result = new WebReplEngine().executeTyped('.asymptotes arctan(x)*x*sin(1/x)');
		expect(result.success).toBe(true);
		expect(result.output).toContain('y ≈ 1,5708 en +∞');
		expect(result.answer).toContain('y \\approx 1{,}5708');
		expect(result.asymptotes?.[1].latex).toBe('y \\approx 1{,}5708');
	});
});

describe('.asymptotes exactes, autrefois approchées (V212)', () => {
	it.each([
		['arctan(x)', 'Asymptote horizontale : y = -π/2 en -∞. Asymptote horizontale : y = π/2 en +∞.'],
		['1/(1+e^(-x))', 'Asymptote horizontale : y = 0 en -∞. Asymptote horizontale : y = 1 en +∞.'],
		[
			'2x-1+ln(x)/x',
			'Asymptote verticale : x = 0 (à droite). Asymptote oblique : y = 2x - 1 en +∞.'
		],
		[
			'x e^(1/x) - x',
			'Asymptote verticale : x = 0 (à droite). Asymptote horizontale : y = 1 en -∞ et en +∞.'
		],
		[
			'x e^(1/x)',
			'Asymptote verticale : x = 0 (à droite). Asymptote oblique : y = x + 1 en -∞ et en +∞.'
		]
	])('%s', (input, expected) => {
		const result = run(input);
		expect(result.output).toBe(expected);
		expect(result.asymptotes?.every((a) => !a.approached)).toBe(true);
	});
});

// =============================================================================
// Infinité de verticales (Q-C10b4-2 (a))
// =============================================================================

describe('.asymptotes : une famille de verticales', () => {
	it('tan(x) sans intervalle : la famille', () => {
		const result = run('tan(x)');
		expect(result.output).toBe('Asymptotes verticales : x = π/2 + kπ, k ∈ ℤ.');
		expect(result.asymptotes).toHaveLength(1);
		const [family] = result.asymptotes ?? [];
		expect(family).toMatchObject({ kind: 'vertical', side: 'both', approached: false });
		expect(family.family?.base).toBeCloseTo(Math.PI / 2, 10);
		expect(family.family?.period).toBeCloseTo(Math.PI, 10);
		expect(family.family?.latex).toContain('\\pi');
	});

	it('tan(x) dans ]-5 ; 5[ : les quatre, exactes', () => {
		const result = run('tan(x) dans ]-5 ; 5[');
		expect(result.output).toBe(
			'Asymptote verticale : x = -3π/2. Asymptote verticale : x = -π/2. ' +
				'Asymptote verticale : x = π/2. Asymptote verticale : x = 3π/2.'
		);
		expect(result.asymptotes?.map((a) => a.coefficients[0])).toEqual(
			[-3, -1, 1, 3].map((k) => (k * Math.PI) / 2).map((x) => expect.closeTo(x, 10))
		);
		expect(result.asymptotes?.every((a) => !a.approached && a.family === undefined)).toBe(true);
	});

	it('tan(x) dans [-1000 ; 1000] : trop nombreuses, la famille seule', () => {
		expect(said('tan(x) dans [-1000 ; 1000]')).toBe('Asymptotes verticales : x = π/2 + kπ, k ∈ ℤ.');
	});

	it('dans ne restreint que les verticales : 1/x dans [1 ; 2]', () => {
		expect(said('1/x dans [1 ; 2]')).toBe('Asymptote horizontale : y = 0 en -∞ et en +∞.');
	});
});

// =============================================================================
// Refus
// =============================================================================

// =============================================================================
// Revue de la PR C10b-4
// =============================================================================

describe('.asymptotes : abscisse sans écriture exacte (revue)', () => {
	it('1/(x^3+x+1) : verticale approchée, dite comme telle', () => {
		const result = run('1/(x^3+x+1)');
		expect(result.output).toBe(
			'Asymptote verticale (approchée) : x ≈ -0.6823. Asymptote horizontale : y = 0 en -∞ et en +∞.'
		);
		expect(result.asymptotes?.[0]).toMatchObject({
			kind: 'vertical',
			approached: true,
			latex: 'x \\approx -0.6823'
		});
		expect(result.asymptotes?.[0].coefficients[0]).toBeCloseTo(-0.6823278, 6);
	});

	it('1/(x-e-7) : x = e + 7, exacte', () => {
		const result = run('1/(x-e-7)');
		expect(result.output).toMatch(/^Asymptote verticale : x = (e \+ 7|7 \+ e)\./);
		expect(result.asymptotes?.[0].approached).toBe(false);
	});

	it('1/(x^3-2) : la racine cubique de 2, exacte', () => {
		const result = run('1/(x^3-2)');
		expect(result.asymptotes?.[0].approached).toBe(false);
		expect(result.output).not.toMatch(/\d\.\d{5}/);
		expect(result.asymptotes?.[0].coefficients[0]).toBeCloseTo(Math.cbrt(2), 10);
	});
});

describe('.asymptotes : dans, borne ouverte comprise (revue)', () => {
	it('ln(x) dans ]0;+inf[ : x = 0 à droite', () => {
		expect(said('ln(x) dans ]0;+inf[')).toBe('Asymptote verticale : x = 0 (à droite).');
	});

	it('ln(x) dans ]0 ; +∞[ : x = 0 à droite', () => {
		expect(said('ln(x) dans ]0 ; +∞[')).toBe('Asymptote verticale : x = 0 (à droite).');
	});

	it('1/x dans ]0;5] : x = 0', () => {
		expect(said('1/x dans ]0;5]')).toBe(
			'Asymptote verticale : x = 0. Asymptote horizontale : y = 0 en -∞ et en +∞.'
		);
	});

	it('1/(x-1) dans ]1;3[ : x = 1', () => {
		expect(said('1/(x-1) dans ]1;3[')).toContain('Asymptote verticale : x = 1.');
	});
});

describe('.asymptotes : f qui déborde des flottants (revue)', () => {
	it('ln(1+e^x) : y = 0 en -∞, y = x en +∞ (approchée)', () => {
		const result = run('ln(1+e^x)');
		expect(result.output).toContain('y = 0 en -∞');
		expect(result.output).toMatch(/Asymptote oblique( \(approchée\))? : y (=|≈) x en \+∞\./);
	});

	it('ln(e^x+1)-x : y = 0 en +∞', () => {
		expect(said('ln(e^x+1)-x')).toMatch(
			/Asymptote horizontale( \(approchée\))? : y (=|≈) 0 en \+∞/
		);
	});
});

describe('.asymptotes : coefficient fractionnaire lisible (revue)', () => {
	it('-0.5x+1-1/x : y = -x/2 + 1', () => {
		expect(said('-0.5x+1-1/x')).toContain('Asymptote oblique : y = -x/2 + 1 en -∞ et en +∞.');
	});

	it('x/3+1/x : y = x/3', () => {
		expect(said('x/3+1/x')).toContain('Asymptote oblique : y = x/3 en -∞ et en +∞.');
	});

	it('2x/3+1/x : y = (2/3)x', () => {
		expect(said('2x/3+1/x')).toContain('Asymptote oblique : y = (2/3)x en -∞ et en +∞.');
	});

	it('-2x/3+1/x : y = -(2/3)x', () => {
		expect(said('-2x/3+1/x')).toContain('Asymptote oblique : y = -(2/3)x en -∞ et en +∞.');
	});
});

describe('.asymptotes : refus', () => {
	it('une lettre libre : PARAMETER_DEPENDS', () => {
		const result = run('a/x');
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('PARAMETER_DEPENDS');
		expect(result.error?.message).toContain('a');
	});

	it('une ligne vide : INPUT_REFUSED', () => {
		const result = run('');
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('INPUT_REFUSED');
	});

	it('sin x sans parenthèses : BARE_FUNCTION', () => {
		const result = run('sin x');
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('BARE_FUNCTION');
	});

	it('illisible : PARSE_ERROR', () => {
		const result = run('(x+');
		expect(result.success).toBe(false);
		expect(result.error?.code).toBe('PARSE_ERROR');
	});
});

// =============================================================================
// Temps
// =============================================================================

describe('.asymptotes : le temps', () => {
	it('moins de 50 ms par ligne sur les cas courants (mesure, seuil large)', () => {
		const lines = [
			'(2x+1)/(x-1)',
			'ln(x)',
			'e^(1/x)',
			'sqrt(x^2+1)',
			'arctan(x)',
			'tan(x) dans ]-5 ; 5[',
			'abs(x-2)',
			'2x-1+ln(x)/x'
		];
		run('1/x');
		const times = lines.map((line) => {
			const start = performance.now();
			run(line);
			return performance.now() - start;
		});
		// Mesuré : voir le rapport de la PR ; le seuil ne fait que garder l'ordre de grandeur
		for (const time of times) expect(time).toBeLessThan(500);
	});
});
