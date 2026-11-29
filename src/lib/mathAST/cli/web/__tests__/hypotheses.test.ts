/**
 * Le registre lit `avec CONDITION` / `dans ENSEMBLE` (chantier
 * `registre-reference`, étape H). Les 12 lignes validées par David sont tenues
 * par le corpus (`registre-corpus/`, groupe « hypothèses ») ; ici, les limites,
 * et la garde « le registre répond comme l'Atelier ».
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/atelier/calcul.ts';
import { resolveCommand } from '#lib/atelier/commands.ts';

// =============================================================================
// Fonctions
// =============================================================================

function run(line: string) {
	return new WebReplEngine().execute(line);
}

/** Ce que l'Atelier affiche pour la ligne : réponse (ou refus) et note. */
function atelier(line: string): { answer: string | undefined; note: string | undefined } {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if (result.kind === 'refus') return { answer: undefined, note: result.message };
	if (result.kind !== 'calcul' && result.kind !== 'commande') {
		return { answer: undefined, note: undefined };
	}
	return { answer: result.latex, note: result.note };
}

/** Ce que le registre rend pour la même ligne, noms de commande traduits. */
function registre(line: string): { answer: string | undefined; note: string | undefined } {
	const result = run(resolveCommand(line));
	if (!result.success) return { answer: undefined, note: result.error?.message };
	return { answer: result.answer, note: result.note };
}

// =============================================================================
// Tests
// =============================================================================

describe('le registre lit avec / dans', () => {
	it('la simplification a lieu : plus de simplification sous condition à côté', () => {
		const result = run('.simplify x/x avec x ≠ 0');
		expect(result.answer).toBe('1');
		expect(result.underCondition).toBeUndefined();
		expect(result.note).toBeUndefined();
	});

	it('sans hypothèse : la réponse garde le domaine, la simplification est à côté', () => {
		const result = run('x/x');
		expect(result.answer).toBe('\\dfrac{x}{x}');
		expect(result.underCondition?.answer).toBe('1');
		expect(result.note).toBe(
			'On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).'
		);
	});

	it('le domaine rétrécit : la note dit l’écriture qu’on aurait', () => {
		expect(run('.simplify ln(x^2)').note).toBe(
			'Pour x > 0, on peut écrire 2ln(x) : ajoute « avec x > 0 » (ou « dans ]0 ; +∞[ »).'
		);
	});

	it('rien à simplifier sous condition : ni note, ni champ', () => {
		const result = run('.simplify 2x+3x');
		expect(result.answer).toBe('5 x');
		expect(result.note).toBeUndefined();
		expect(result.underCondition).toBeUndefined();
	});

	it('un alias de la commande lit l’hypothèse', () => {
		expect(run('.simp x/x avec x ≠ 0').answer).toBe('1');
		expect(run('.simp x/x dans ℝ \\ {0}').answer).toBe('1');
	});

	it('l’expression jamais définie sous l’hypothèse garde l’écriture', () => {
		const result = run('.simplify x/x + sqrt(-x) avec x > 0');
		expect(result.note).toBe(
			'x > 0 : l’expression n’est jamais définie pour ces valeurs, la ligne garde l’écriture.'
		);
		expect(result.underCondition).toBeDefined();
	});

	it('une hypothèse sur une autre lettre ne suffit pas', () => {
		const result = run('.simplify x/x avec y ≠ 0');
		expect(result.answer).toBe('\\dfrac{x}{x}');
		expect(result.note).toBe('y ≠ 0 ne garantit pas x ≠ 0 : la ligne garde l’écriture.');
	});

	it('le point décimal du registre se lit dans l’hypothèse (R-point)', () => {
		expect(run('.simplify x/x avec x > 0.5').answer).toBe('1');
		expect(run('.simplify x/x dans ]0.5;2[').answer).toBe('1');
	});

	it('la porte traduit la virgule de l’hypothèse, à l’entrée et dans la note', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('.simplify x/x avec x > 0,5').answer).toBe('1');
		// Revue : la note citait l'hypothèse au point (`x ≠ 0.5`)
		expect(engine.executeTyped('.simplify x/x avec x ≠ 0,5').note).toBe(
			atelier('.simplifier x/x avec x ≠ 0,5').note
		);
	});

	it('une affectation à la flèche ne lit pas d’hypothèse', () => {
		// Revue : `y <- x/x avec x ≠ 0` rangeait `x/x` avec une note
		expect(run('y <- x/x avec x ≠ 0').note).toBeUndefined();
	});

	it('une hypothèse illisible est refusée, avec la forme à écrire', () => {
		const result = run('.simplify x/x avec bla');
		expect(result.success).toBe(false);
		expect(result.error?.message).toBe(
			'« bla » ne se lit pas : écris par exemple avec x > 0, avec x ≠ 0 et x ≠ 1, avec 0 < x ≤ 5.'
		);
	});

	it('`.solve` garde son propre `dans`', () => {
		expect(run('.solve x^2 = 4 dans [0;5]').answer).toBe('S = \\left\\{ 2 \\right\\}');
	});

	it('une équation tapée seule ne lit pas d’hypothèse', () => {
		// Pas un refus d'hypothèse : la ligne suit son chemin d'avant
		expect(run('x/x = 1 avec x ≠ 0').error?.message ?? '').not.toContain('ne se lit pas');
	});
});

describe('le registre répond comme l’Atelier (garde de l’étape H)', () => {
	it.each([
		'x/x avec x ≠ 0',
		'x/x avec x > 0',
		'x/x avec x != 0',
		'x/x',
		'1/(1/x)',
		'x/x + ln(x)',
		'x/x+y/y avec x > 0 et y ≠ 0',
		'x/x+y/y',
		'.simplifier x/x',
		'.simplifier ln(x^2)',
		'.simplifier (x^2-1)/(x+1)',
		'.simplifier (x^2-1)/(x+1) avec x ≠ -1',
		'.simplifier ln(x)-ln(x)',
		'.simplifier ln(x)-ln(x) avec x > 0',
		'.simplifier ln(x)-ln(x) avec 0 < x <= 5',
		'.simplifier ln(x)-ln(x) dans ]0;+∞[ ∩ ]-∞;5]',
		'.simplifier x/x avec x < 0 ou x > 2',
		'.simplifier x/x avec x > -1',
		'.simplifier x/x avec y ≠ 0',
		'.simplifier e^(ln(x)) avec x > 0',
		'.simplifier e^(ln(x))',
		'.simplifier sqrt(x)^2',
		'.simplifier sqrt(x)^2 avec x ≥ 0',
		'.simplifier x/x + sqrt(-x) avec x > 0',
		'.simplifier tan(x)/tan(x) dans ]0;π/2[',
		'.simplifier 2x+3x avec x > 0',
		'.simplifier x/x avec',
		'.simplifier x/x dans',
		'.simplifier x/x avec x > 0 et x < 5 ou x > 9',
		'.simplifier x/x+y/y dans ]0;+∞[',
		'.simplifier x/x avec bla'
	])('%s', (line) => {
		expect(registre(line)).toEqual(atelier(line));
	});
});
