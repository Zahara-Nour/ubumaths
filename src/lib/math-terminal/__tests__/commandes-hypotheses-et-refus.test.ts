/**
 * Écarts du lot `ecarts-mathast-commandes` (David, 2026-12-07) : `.développer`
 * dit qu'on peut simplifier sous condition (V152), `.limite` et `.réciproque`
 * lisent `avec` / `dans` (V153, V154), `.résoudre` d'une expression (V216) et
 * `.dériver` tapée seule (V217) disent ce qui ne va pas. Par la conduite de
 * l'Atelier (`pnpm math`), qui fait foi.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine } from '../session';

// =============================================================================
// Functions
// =============================================================================

/** Jouer les lignes dans `pnpm math` ; le texte de la dernière. */
function last(...lines: string[]): string {
	const session = createSession();
	return lines.map((line) => runLine(session, line).text).at(-1) ?? '';
}

// =============================================================================
// Tests
// =============================================================================

describe('V152 — `.développer` dit la simplification sous condition', () => {
	const phrase =
		'On peut simplifier davantage pour x ≠ −1 : ajoute « avec x ≠ −1 » (ou « dans ℝ \\ {-1} »).';

	it('`.développer (x+1)(x-1)/(x+1)` : la forme développée, et la même phrase que `.simplifier`', () => {
		const text = last('.développer (x+1)(x-1)/(x+1)');
		expect(text).toContain('{x^2-1}/{x+1}');
		expect(text).toContain(phrase);
		expect(last('.simplifier (x+1)(x-1)/(x+1)')).toContain(phrase);
	});

	it('coefficient ≠ 1 : `.développer (2x+2)(x-3)/(x+1)` propose x ≠ −1', () => {
		expect(last('.développer (2x+2)(x-3)/(x+1)')).toContain(phrase);
	});

	it('`avec x ≠ -1` fait la simplification', () => {
		expect(last('.développer (x+1)(x-1)/(x+1) avec x ≠ -1')).toBe('x-1');
	});
});

describe('V153 — `.limite` lit `avec` et `dans`', () => {
	it('`avec x > 0` : comme `en 0+`', () => {
		const text = last('.limite 1/x en 0 avec x > 0');
		expect(text).toBe(last('.limite 1/x en 0+'));
		expect(text).toContain('+∞');
	});

	it('`dans ]0;+∞[` : comme `en 0+`', () => {
		expect(last('.limite 1/x en 0 dans ]0;+∞[')).toBe(last('.limite 1/x en 0+'));
	});

	it('`avec x < 0` : comme `en 0-`', () => {
		const text = last('.limite 1/x en 0 avec x < 0');
		expect(text).toBe(last('.limite 1/x en 0-'));
		expect(text).toContain('-∞');
	});

	it('coefficient ≠ 1 : `.limite 3/x en 0 avec x > 0` → +∞', () => {
		expect(last('.limite 3/x en 0 avec x > 0')).toBe(last('.limite 3/x en 0+'));
	});

	it('une condition qui ne fixe pas de côté : la limite ordinaire', () => {
		expect(last('.limite 1/x en 0 avec x ≠ 0')).toBe(last('.limite 1/x en 0'));
		expect(last('.limite 2x+1 en 0 dans ]-1;1[')).toBe(last('.limite 2x+1 en 0'));
	});

	it('une condition qui exclut le point de tout voisinage : un refus clair', () => {
		expect(last('.limite 1/x en 0 dans ]1;2[')).toBe(
			'« dans ]1;2[ » ne laisse aucune valeur de x près de 0 : la limite ne se cherche pas là.'
		);
		expect(last('.limite 1/x en -∞ avec x > 0')).toBe(
			'« avec x > 0 » ne laisse aucune valeur de x près de -∞ : la limite ne se cherche pas là.'
		);
	});

	it('une condition sur une autre lettre que la variable : refus (revue)', () => {
		expect(last('.limite 1/x en 0 avec y > 0')).toBe(
			'« avec y > 0 » doit porter sur x, la variable de la limite.'
		);
		expect(last('.limite 1/x en 0 avec a > 0')).toBe(
			'« avec a > 0 » doit porter sur x, la variable de la limite.'
		);
	});

	it('une fonction de la session citée seule : la condition porte sur x', () => {
		expect(last('f(x) = 1/x', '.limite f en 0 avec x > 0')).toBe(
			last('f(x) = 1/x', '.limite f en 0+')
		);
	});

	it('un côté tapé que la condition contredit : refus', () => {
		expect(last('.limite 1/x en 0- avec x > 0')).toBe(
			'« avec x > 0 » ne laisse aucune valeur de x à gauche de 0.'
		);
	});
});

describe('V154 — `.réciproque` lit `avec` et `dans` comme `sur`', () => {
	it('`avec x > 0` : comme `sur ]0;+∞[`', () => {
		const text = last('.réciproque x^2 avec x > 0');
		expect(text).toBe(last('.réciproque x^2 sur ]0;+∞['));
		expect(text).toContain('sqrt(x)');
	});

	it('`dans [0;+∞[` : comme `sur [0;+∞[`', () => {
		expect(last('.réciproque x^2 dans [0;+∞[')).toBe(last('.réciproque x^2 sur [0;+∞['));
	});

	it('une condition sur une autre lettre que la variable : refus (revue)', () => {
		expect(last('.réciproque x^2 avec a < 0')).toBe(
			'« avec a < 0 » doit porter sur x, la variable de la fonction.'
		);
	});

	it('la variable t : `.réciproque 3t-1 avec t > 0` est lue', () => {
		expect(last('.réciproque 3t-1 avec t > 0')).toBe(last('.réciproque 3t-1 sur ]0;+∞['));
	});

	it('une fonction de la session citée seule : la condition porte sur x', () => {
		expect(last('f(x) = x^2', '.réciproque f avec x > 0')).toBe(
			last('f(x) = x^2', '.réciproque f sur ]0;+∞[')
		);
	});

	it('coefficient ≠ 1 : `.réciproque 3x^2 avec x > 0`', () => {
		expect(last('.réciproque 3x^2 avec x > 0')).toBe(last('.réciproque 3x^2 sur ]0;+∞['));
	});
});

describe('V216, V217 — les refus disent ce qui ne va pas', () => {
	it('`.résoudre 2+2` : l’entrée doit être une équation', () => {
		expect(last('.résoudre 2+2')).toBe('L’entrée doit être une équation, comme 2x + 3 = 0.');
	});

	it('`.dériver` tapée seule : rien à dériver', () => {
		expect(last('.dériver')).toBe(
			'Rien à dériver : écris une expression après « dériver », comme dériver x^3.'
		);
	});
});
