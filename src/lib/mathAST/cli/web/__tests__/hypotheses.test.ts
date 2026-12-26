/**
 * Le registre lit `avec CONDITION` / `dans ENSEMBLE` (chantier
 * `registre-reference`, étape H). Les 12 lignes validées par David sont tenues
 * par le corpus (`registre-corpus/`, groupe « hypothèses ») ; ici, les limites,
 * et la garde « le registre répond comme l'Atelier ».
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { consoleSession } from './console-session';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/conduite/line.ts';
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

describe('`.dériver` dit la restriction effacée, et lit avec / dans (PR H-b)', () => {
	const POUR = '\\text{,}\\quad\\text{pour }';

	it('la restriction de f que f′ n’écrit plus est dite avec la réponse', () => {
		const result = run('.diff x/x');
		expect(result.answer).toBe(`0${POUR}x \\neq 0`);
		expect(result.restriction?.answer).toBe('0');
		expect(result.note).toBeUndefined();
	});

	it('la sortie texte la dit aussi, et plus sous l’hypothèse qui la garantit', () => {
		expect(run('.diff x/x').output).toContain('pour x ≠ 0');
		expect(run('.diff x/x avec x > 0').output).not.toContain('pour');
	});

	it('toute la restriction effacée est dite, pas seulement ce que f ne dit pas ailleurs', () => {
		// `ln(x)/ln(x)` : f exige x > 0 ET x ≠ 1, et `0` n'en dit rien
		expect(run('.diff ln(x)/ln(x)').answer).toBe(`0${POUR}x > 0\\text{ et }x \\neq 1`);
		expect(run('.diff ln(-x)').answer).toBe(`\\dfrac{1}{x}${POUR}x < 0`);
	});

	it.each(['x^2', 'sqrt(x)', '1/x', 'x*ln(x)', 'ln(x)/x', 'sqrt(x^2-1)', 'ln(x^2+1)'])(
		'f′ montre encore la restriction, ou il n’y en a pas : .diff %s ne dit rien',
		(f) => {
			const result = run(`.diff ${f}`);
			expect(result.answer).not.toContain('pour');
			expect(result.restriction).toBeUndefined();
		}
	);

	it('l’hypothèse qui garantit la restriction l’ôte, sans phrase à côté', () => {
		for (const line of ['.diff x/x avec x ≠ 0', '.diff x/x avec x > 0', '.diff x/x dans ]0;+∞[']) {
			const result = run(line);
			expect(result.answer).toBe('0');
			expect(result.restriction).toBeUndefined();
			expect(result.note).toBeUndefined();
		}
	});

	it('l’hypothèse qui n’en garantit qu’une partie laisse dire le reste', () => {
		const result = run('.diff (x^2-4)/(x-2)+ln(x) avec x > 0');
		expect(result.answer).toMatch(/pour \}x \\neq 2$/);
		expect(run('.diff (x^2-4)/(x-2)+ln(x) avec x > 2').answer).not.toContain('pour');
	});

	it('une hypothèse sans effet ne dit rien : la dérivée seule', () => {
		const result = run('.diff x^2 avec x > 0');
		expect(result.answer).toBe('2 x');
		expect(result.note).toBeUndefined();
	});

	it('plusieurs lettres : chaque restriction effacée est dite', () => {
		expect(run('.diff x/x+y/y').answer).toBe(`0${POUR}x \\neq 0\\text{ et }y \\neq 0`);
		expect(run('.diff x/x+y/y avec x ≠ 0 et y > 0').answer).toBe('0');
	});

	it('la variable tapée se lit avant l’hypothèse', () => {
		expect(run('.diff y*ln(x) ; x avec x > 0').answer).toBe('\\dfrac{y}{x}');
		expect(run('.diff ln(y) ; y dans ]0;+∞[').answer).toBe('\\dfrac{1}{y}');
	});

	it('une fonction définie : la restriction de sa formule est dite', () => {
		// Revue : `.diff f(x)` ne voyait que l'appel, et ne disait rien
		const engine = { execute: consoleSession('f(x) = ln(x)', 'g(x) = f(x)/f(x)').run };
		// Citée par son nom seul, la fonction garde son nom (David, 2026-11-30)
		const named = (name: string) => `${name}'\\left( x \\right) = `;
		expect(engine.execute('.diff f(x)').answer).toBe(`${named('f')}\\dfrac{1}{x}${POUR}x > 0`);
		expect(engine.execute('.diff f(x) avec x > 0').answer).toBe(`${named('f')}\\dfrac{1}{x}`);
		expect(engine.execute('.diff g(x)').answer).toBe(
			`${named('g')}0${POUR}x > 0\\text{ et }x \\neq 1`
		);
		expect(engine.execute('.diff f(x)+0').answer).toBe(`\\dfrac{1}{x}${POUR}x > 0`);
	});

	it('les refus de lecture sont ceux de `.simplify`', () => {
		expect(run('.diff x/x avec').error?.message).toBe('Il manque ce qui suit « avec ».');
		expect(run('.diff x/x avec bla').error?.message).toBe(
			run('.simplify x/x avec bla').error?.message
		);
	});

	it('un alias de la commande lit l’hypothèse', () => {
		expect(run('.d ln(x) avec x > 0').answer).toBe('\\dfrac{1}{x}');
	});

	it('la porte lit la virgule de l’hypothèse, et écrit la réponse comme la dérivée seule', () => {
		const engine = new WebReplEngine();
		const said = engine.executeTyped('.diff 0,3x + ln(x)');
		expect(said.restriction?.answer).toContain('0{,}3');
		expect(said.answer).toBe(`${said.restriction?.answer}${POUR}x > 0`);
		expect(engine.executeTyped('.diff (x-0,5)/(x-0,5) avec x > 0,5').answer).toBe('0');
		expect(engine.executeTyped('.diff (x-0,5)/(x-0,5) avec x > 0,4').answer).toContain('pour');
	});
});

describe('`.dériver` : l’Atelier montre la réponse du registre (PR H-b)', () => {
	it.each([
		'.dériver (x^2-1)/(x+1)',
		'.dériver (x^2-1)/(x+1) avec x ≠ -1',
		'.dériver ln(x)',
		'.dériver ln(x) avec x > 0',
		'.dériver ln(x) dans ]0;+∞[',
		'.dériver ln(2x+1)',
		'.dériver x/x avec x > -1',
		'.dériver x/x avec x ≠ 0',
		'.dériver x^2 avec x > 0',
		'.dériver x/x+y/y avec x ≠ 0 et y > 0',
		'.dériver (x^2-4)/(x-2)+ln(x) avec x > 0',
		'.dériver y*ln(x) ; x avec x > 0',
		'.dériver ln(t) pour t avec t > 0',
		'.dériver x/x avec',
		'.dériver x/x avec bla',
		'.dériver x/x+y/y dans ]0;+∞['
	])('%s', (line) => {
		expect(atelier(line)).toEqual(registre(line));
	});

	it('la saisie reste écrite avec son hypothèse, les étapes restent', () => {
		const result = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.dériver ln(x) avec x > 0'
		);
		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.input).toBe('.dériver ln(x) avec x > 0');
		expect(result.output).not.toContain('pour');
		expect(result.steps?.length ?? 0).toBeGreaterThan(0);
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

// V276 (David, 2026-12-26)
describe('V276 : les conditions d’un nombre', () => {
	const typed = (line: string) => new WebReplEngine().executeTyped(line);

	it.each([
		['(x^2 e^x)/(x e^x)', 'x'],
		['(x e^x)/(x e^x)', '1'],
		['(x e^{2x})/(x e^x)', 'e^x'],
		['(x\\sqrt{2})/(x\\sqrt{2})', '1']
	])('%s : x ≠ 0 suffit, sans condition sur une constante', (expression, answer) => {
		expect(typed(`.simplify ${expression}`).note).toBe(
			'On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).'
		);
		expect(typed(`.simplify ${expression} avec x ≠ 0`).output).toBe(answer);
	});

	it.each([
		['x^3-2', 'avec x ≠ ∛2', 'dans ℝ \\ {∛2}'],
		['2x^3-5', 'avec x ≠ ∛(5/2)', 'dans ℝ \\ {∛(5/2)}'],
		['x^3+2', 'avec x ≠ −∛2', 'dans ℝ \\ {-∛2}']
	])('(%s)/(%s) : la racine exacte, qui se recopie', (u, avec, dans) => {
		const note = typed(`.simplify (${u})/(${u})`).note;
		expect(note).toContain(`« ${avec} »`);
		expect(note).toContain(`« ${dans} »`);
		expect(typed(`.simplify (${u})/(${u}) ${avec}`).output).toBe('1');
		expect(typed(`.simplify (${u})/(${u}) ${dans}`).output).toBe('1');
	});

	// Revue : `evaluate` laisse `∛(1/8)` écrit
	it.each([
		['8x^3-1', 'avec x ≠ 1/2'],
		['27x^3+8', 'avec x ≠ −2/3'],
		['x^3-0,001', 'avec x ≠ 1/10'],
		['x^3-8', 'avec x ≠ 2']
	])('(%s)/(%s) : une racine rationnelle s’écrit sans ∛', (u, avec) => {
		expect(typed(`.simplify (${u})/(${u})`).note).toContain(`« ${avec} »`);
	});

	it.each(['dans ℝ \\ {\\sqrt[3]{2}}', 'dans ℝ \\ {cbrt(2)}', 'avec x > 2'])(
		'(x³−2)/(x³−2) %s → 1',
		(hypothesis) => {
			expect(typed(`.simplify (x^3-2)/(x^3-2) ${hypothesis}`).output).toBe('1');
		}
	);

	it.each(['dans ℝ \\ {∛3}', 'dans ℝ \\ {1,26}', 'avec x > 1'])(
		'(x³−2)/(x³−2) %s : ne garantit rien',
		(hypothesis) => {
			expect(typed(`.simplify (x^3-2)/(x^3-2) ${hypothesis}`).note).toContain('ne garantit pas');
		}
	);
});
