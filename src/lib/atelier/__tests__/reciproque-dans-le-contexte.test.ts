/**
 * La réciproque (registre-reference, étape C, PR C6b).
 *
 * Le registre fait lui-même, d'après le contexte de calcul, ce que l'Atelier
 * faisait à la main : lire `p^{-1}(5)`, `p⁻¹(5)`, `p^(-1)(5)`, remplacer `f⁻¹` par
 * sa formule sur une ligne de calcul et dans une commande, refuser une fonction
 * sans réciproque ou une image hors de l'ensemble de départ, étudier sur cet
 * ensemble, et répondre à `.réciproque f` avec l'ensemble de f. L'Atelier garde
 * l'habillage : la carte `f⁻¹` posée, les étapes, la note.
 *
 * Phase 0 validée par David le 2026-12-02 (C6-N5, C6-N6, C6-E3) ; `p^{-1}'(2)`
 * devient un refus ; le bouton « Résoudre » d'une carte par morceaux écrit
 * `S = {2}` en texte.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runAction, runInput, runReciprocal } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const step of setup) runInput(s, step);
	return s;
}

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function inAtelier(setup: readonly string[], line: string): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

/** La réponse en LaTeX d'une commande de l'Atelier, ou « REFUS: … ». */
function atelierLatex(setup: readonly string[], line: string): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande') throw new Error(`reçu ${result.kind}`);
	return result.latex ?? '';
}

function registry(setup: readonly string[], line: string) {
	const s = atelier(setup);
	return s.engine.executeTyped(resolveCommand(line), calculationContextOf(s.atelier.memory));
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(setup: readonly string[], line: string): string {
	const result = registry(setup, line);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

/** La réponse brute du registre (`answer`, en LaTeX), avec le contexte de l'Atelier. */
function registryAnswer(setup: readonly string[], line: string): string {
	const result = registry(setup, line);
	return result.success
		? (result.answer ?? result.output)
		: `REFUS: ${result.error?.message ?? result.output}`;
}

function inTerminal(setup: readonly string[], line: string): string {
	const session = createSession();
	for (const step of setup) runLine(session, step);
	return runLine(session, line).text;
}

const BASE: readonly string[] = [
	'a = 2',
	'p(x) = 2x+3',
	'f(x) = x^2',
	'c(x) = x^2 sur [0;+∞[',
	'g(x) = x pour x < 2 ; x^2 sinon',
	'u(n) = 2n+1',
	'q(t) = 3t - 1',
	'm(x) = a x + 1',
	'f_1(x) = x + 1'
];
const CARDS: readonly string[] = [
	'p(x) = 2x+3',
	'f(x) = x^2',
	'c(x) = x^2 sur [0;+∞[',
	'.réciproque p',
	'.réciproque c',
	'.réciproque f sur [0;+∞['
];
const NOT_BIJECTIVE =
	"REFUS: f n'est pas bijective sur ℝ : f(-1) = f(1) = 1, donc 1 aurait deux antécédents et f⁻¹(1) ne saurait pas lequel choisir. Mais f est bijective sur chacun de ces intervalles, avec une réciproque différente : sur ]-∞ ; 0] : $f^{-1}\\left( x \\right) = -\\sqrt{x}$ ; sur [0 ; +∞[ : $f^{-1}\\left( x \\right) = \\sqrt{x}$. Choisis un intervalle, par exemple .réciproque f sur [0 ; +∞[.";
const OUTSIDE = (written: string) =>
	`REFUS: ${written} n'est pas dans l'ensemble de définition de c⁻¹, [0 ; +∞[.`;

describe('C6-N5 — f⁻¹ sur une ligne de calcul, Atelier et registre avec contexte', () => {
	it.each([
		['p^{-1}(5)', '1'],
		['p⁻¹(5)', '1'],
		['p^(-1)(5)', '1'],
		['p^-1(5)', '1'],
		['p^{-1}(x)', '{x-3}/2'],
		['p^{-1}', '{x-3}/2'],
		['p(p^{-1}(7))', '7'],
		['2p^{-1}(5) + 1', '3'],
		['p^{-1}(a)', '-1/2'],
		['p^{-1}(p(4))', '4'],
		['p^{-1}(5) = 1', 'true'],
		['p^{-1}(5) > 0', 'true'],
		['p^{-1}((5))', '1'],
		['p^{-1}(sqrt(25))', '1'],
		['p^{-1}(1,5)', '-3/4'],
		['p^{-1}(5)^2', '1'],
		['p^{-1}(2x)', '{2x-3}/2'],
		['c^{-1}(4)', '2'],
		['c^{-1}(0)', '0'],
		['c^{-1}(x)', 'sqrt(x)'],
		['p^{-1}(5) + c^{-1}(4)', '3'],
		['p^{-1}(c^{-1}(4))', '-1/2'],
		['q^{-1}(5)', '2'],
		['q^{-1}(t)', '{t+1}/3'],
		['m^{-1}(5)', '2'],
		// Une puissance, pas une réciproque : une valeur, une lettre libre, un appel
		['a^{-1}', '1/2'],
		['x^{-1}', '1/x'],
		['z^{-1}(2)', '2/z'],
		['p(x)^{-1}', '1/{2x+3}']
	])('%s → %s', (line, answer) => {
		expect(inAtelier(BASE, line)).toBe(answer);
		expect(inRegistry(BASE, line).replace(/ {2}\(variables: .*\)$/, '')).toBe(answer);
	});
	it('la carte f⁻¹ posée sur un intervalle : f⁻¹ citée est celle de la carte', () => {
		expect(inAtelier(CARDS, 'f^{-1}(4)')).toBe('2');
		expect(inRegistry(CARDS, 'f^{-1}(4)')).toBe('2');
		expect(inRegistry(CARDS, 'p^{-1}(5) + c^{-1}(4)')).toBe('3');
	});
	it('une fonction qui cite f⁻¹', () => {
		const cite = ['p(x) = 2x+3', 'k(x) = p^{-1}(x) + 1'];
		expect(inAtelier(cite, 'k(3)')).toBe('1');
		expect(inRegistry(cite, 'k(3)')).toBe('1');
	});
	it('depuis le champ mathématique', () => {
		const s = atelier(BASE);
		const result = runInput(s, 'p^{-1}\\left(5\\right)', 'mathfield');
		expect(result.kind === 'calcul' ? result.output : result.kind).toBe('1');
	});
	it('pnpm math lit f⁻¹ sans code propre', () => {
		const setup = ['p(x) = 2x+3'];
		expect(inTerminal(setup, 'p^{-1}(5)')).toBe('1');
		expect(inTerminal(setup, 'p⁻¹(5)')).toBe('1');
		expect(inTerminal(setup, 'p^(-1)(5)')).toBe('1');
	});
});

describe('C6-N5 — f⁻¹ dans une commande', () => {
	it.each([
		['.dériver p^{-1}', '\\dfrac{1}{2}'],
		['.dériver c^{-1}', '\\dfrac{1}{2 \\sqrt{x}}'],
		['.dériver q^{-1}', '\\dfrac{1}{3}'],
		['.résoudre p^{-1}(x) = 1', 'S = \\left\\{ 5 \\right\\}'],
		['.résoudre p^-1(x) = 1', 'S = \\left\\{ 5 \\right\\}'],
		['.résoudre c^{-1}(x) = 2', 'S = \\left\\{ 4 \\right\\}'],
		['.résoudre c^{-1}(2x) = 2', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre c^{-1}(x) > 1', 'S = ]1 ; +\\infty['],
		['.résoudre c^{-1}(x) = c(x)', 'S = \\left\\{ 0 \\,;\\, 1 \\right\\}'],
		['.résoudre c^{-1}(x) = 2 dans [0;1]', 'S = \\emptyset'],
		['.domaine c^{-1}', 'D = [0 ; +\\infty['],
		['.domaine p^{-1}', 'D = \\mathbb{R}'],
		['.domaine c^{-1}(x) + 1', 'D = [0 ; +\\infty['],
		['.intégrer c^{-1} de 0 à 4', '\\dfrac{16}{3}'],
		['.intégrer p^{-1} de 0 à 1', '-\\dfrac{5}{4}'],
		['.évaluer p^{-1} en x=5', '1'],
		['.évaluer c^{-1}(x) en x=4', '2'],
		['.simplifier p^{-1}(x) + 1', '1 + \\dfrac{x - 3}{2}'],
		['.développer p^{-1}(x)^2', '\\dfrac{1}{4} x^2 - \\dfrac{3}{2} x + \\dfrac{9}{4}']
	])('%s → %s', (line, answer) => {
		expect(atelierLatex(BASE, line)).toBe(answer);
		expect(registryAnswer(BASE, line)).toBe(answer);
	});
	it.each(['.variations c^{-1}', '.variations p⁻¹', '.variations m^{-1}'])(
		'%s : la même étude',
		(line) => {
			const expected = inAtelier(BASE, line);
			expect(expected).toContain('Dérivée');
			// Le registre seul écrit le quotient en ligne `:/` (langue interne) ; l'outil l'affiche `/`
			expect(inRegistry(BASE, line).replace(/:\//g, '/')).toBe(expected);
		}
	);
});

describe('revue de la PR C6b', () => {
	it('virgule décimale : une image dans l’ensemble de départ n’est pas refusée', () => {
		const s = ['s(x) = x^2 sur ]0;1]', 'k(x) = 1/x sur [1;+∞['];
		expect(inAtelier(s, 's^{-1}(0,25)')).toBe('0,5');
		expect(inAtelier(s, 'k^{-1}(0,5)')).toBe('2');
		expect(inAtelier(BASE, 'c^{-1}(-1,5)')).toBe(OUTSIDE('-1,5'));
	});
	it.each([
		['.réciproque p^{-1}(x) + 1', '2x+1, ℝ → ℝ'],
		['.réciproque 2 p⁻¹(x)', 'x+3, ℝ → ℝ'],
		['.réciproque 3 p^{-1}(x)', '(2x)/3+3, ℝ → ℝ']
	])('%s : une expression qui cite f⁻¹', (line, answer) => {
		expect(inAtelier(BASE, line)).toBe(answer);
		expect(inRegistry(BASE, line)).toBe(answer);
	});
	it('.réciproque f⁻¹(x) + 1 : sur l’intervalle de la carte, ou le refus de f', () => {
		expect(inAtelier(CARDS, '.réciproque f^{-1}(x) + 1')).toBe('x^2-2x+1, [1 ; +∞[ → [0 ; +∞[');
		expect(inAtelier(BASE, '.réciproque f^{-1}(x) + 1')).toBe(NOT_BIJECTIVE);
	});
});

describe('C6-E3 — les refus de f⁻¹', () => {
	it.each([
		['f^{-1}(4)', NOT_BIJECTIVE],
		['f^{-1}(x)', NOT_BIJECTIVE],
		['.variations f^{-1}', NOT_BIJECTIVE],
		['.résoudre f^{-1}(x) = 2', NOT_BIJECTIVE],
		['c^{-1}(-4)', OUTSIDE('-4')],
		['c^{-1}((-4))', OUTSIDE('(-4)')],
		['c^{-1}(p^{-1}(1))', OUTSIDE('p^{-1}(1)')],
		['.intégrer c^{-1} de -1 à 4', OUTSIDE('-1')],
		['.évaluer c^{-1} en x=-4', OUTSIDE('-4')],
		[
			'.résoudre c^{-1}(x^2) = 2',
			"REFUS: c⁻¹ est définie sur [0 ; +∞[ : dans c⁻¹(x^2), x^2 doit y être ; l'ensemble de l'inconnue ne s'en tire que pour une expression de la forme ax + b (2x, x − 3, 2x + 1). Écris l'expression de c⁻¹(x^2) en toutes lettres."
		],
		[
			'p^{-1}(x) = 2x',
			"REFUS: p⁻¹ est la réciproque de p : elle se calcule, elle ne se définit pas. Pour l'obtenir : .réciproque p"
		],
		[
			'f^{-1}(x) = 2x',
			"REFUS: f⁻¹ est la réciproque de f : elle se calcule, elle ne se définit pas. Pour l'obtenir : .réciproque f"
		],
		[
			'f_1^{-1}(2)',
			'REFUS: f_1⁻¹ ne se cite pas encore dans Calcul (nom à indice) : utilise .réciproque f_1 et sa carte.'
		],
		['g^{-1}(1)', 'REFUS: Je ne sais pas calculer la réciproque de g algébriquement.']
	])('%s', (line, refusal) => {
		expect(inAtelier(BASE, line)).toBe(refusal);
		expect(inRegistry(BASE, line)).toBe(refusal);
	});
	it("le refus « pas bijective » porte ses formules jusqu'à l'Atelier", () => {
		const result = runInput(atelier(BASE), 'f^{-1}(4)');
		expect(result.kind === 'refus' && result.formulas).toBe(true);
		const command = runInput(atelier(BASE), '.variations f^{-1}');
		expect(command.kind === 'refus' && command.formulas).toBe(true);
		expect(registry(BASE, 'f^{-1}(4)').error?.code).toBe('NOT_BIJECTIVE');
	});
	it("p^{-1}'(2) : un refus, plus un faux résultat", () => {
		const refusal = "REFUS: La dérivée de p⁻¹ ne s'écrit pas ainsi : tape .dériver p^{-1}.";
		expect(inAtelier(BASE, "p^{-1}'(2)")).toBe(refusal);
		expect(inRegistry(BASE, "p^{-1}'(2)")).toBe(refusal);
		expect(inAtelier(BASE, "p⁻¹'(2)")).toBe(refusal);
	});
});

describe('C6-N6 — .réciproque, avec le contexte', () => {
	it.each([
		['.réciproque p', 'p⁻¹(x) = (x-3)/2, ℝ → ℝ'],
		['.réciproque p(x)', 'p⁻¹(x) = (x-3)/2, ℝ → ℝ'],
		['.réciproque c', 'c⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞['],
		['.réciproque f sur [0;+∞[', 'f⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞['],
		['.réciproque f sur ]-∞;0]', 'f⁻¹(x) = -sqrt(x), [0 ; +∞[ → ]-∞ ; 0]'],
		['.réciproque c sur [1;2]', 'c⁻¹(x) = sqrt(x), [1 ; 4] → [1 ; 2]'],
		['.réciproque q', 'q⁻¹(t) = (t+1)/3, ℝ → ℝ'],
		['.réciproque m', 'm⁻¹(x) = (x-1)/a, ℝ → ℝ'],
		['.réciproque f_1', 'f_1⁻¹(x) = x-1, ℝ → ℝ'],
		['.réciproque 2x+3', '(x-3)/2, ℝ → ℝ'],
		['.réciproque x^2 sur [0;+∞[', 'sqrt(x), [0 ; +∞[ → [0 ; +∞['],
		['.réciproque p(x)+1', 'x/2-2, ℝ → ℝ'],
		['.réciproque a x + 1', '(x-1)/2, ℝ → ℝ'],
		['.réciproque 2t+1', '(t-1)/2, ℝ → ℝ'],
		['.réciproque e^x', 'ln(x), ]0 ; +∞[ → ℝ'],
		['.réciproque p(2x)', '(x-3)/4, ℝ → ℝ'],
		['.réciproque f', NOT_BIJECTIVE],
		['.réciproque c sur [-2;-1]', "REFUS: c n'est définie que sur [0 ; +∞[."],
		[
			'.réciproque c sur [-1;0]',
			"REFUS: c n'est définie que sur [0 ; +∞[ : sur [−1 ; 0], il ne reste que 0."
		],
		['.réciproque z', "REFUS: « z » n'existe pas."],
		['.réciproque a', 'REFUS: Seule une fonction a une réciproque : « a » est une valeur.'],
		['.réciproque u', 'REFUS: Seule une fonction a une réciproque : « u » est une suite.'],
		['.réciproque p^{-1}', "REFUS: La réciproque de p⁻¹, c'est p."],
		['.réciproque p⁻¹(x)', "REFUS: La réciproque de p⁻¹, c'est p."],
		["REFUS p'", ''],
		[
			'.réciproque',
			'REFUS: Écris la fonction après la commande : .réciproque f, ou .réciproque f sur [0;+∞[.'
		],
		[
			'.réciproque p sur',
			"REFUS: Il manque l'intervalle après « sur » : .réciproque p sur [0;+∞[, par exemple."
		]
	])('%s → %s', (line, answer) => {
		if (line === "REFUS p'") {
			const refusal = "REFUS: « p' » n'existe pas.";
			expect(inAtelier(BASE, ".réciproque p'")).toBe(refusal);
			expect(inRegistry(BASE, ".réciproque p'")).toBe(refusal);
			return;
		}
		expect(inAtelier(BASE, line)).toBe(answer);
		expect(inRegistry(BASE, line)).toBe(answer);
	});
	it('une fonction par morceaux : le refus des commandes d’étude', () => {
		// Le registre seul nomme la commande en anglais jusqu'à l'étape D (dit à la PR C6a)
		expect(inAtelier(BASE, '.réciproque g')).toBe(
			"REFUS: g est définie par morceaux : .réciproque ne l'étudie pas encore. Calcule ses images, par exemple g(3), ou son ensemble avec .domaine g."
		);
		expect(registry(BASE, '.réciproque g').success).toBe(false);
	});
	it('la réponse brute, en LaTeX', () => {
		const answer =
			'c^{-1}\\left( x \\right) = \\sqrt{x}\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty[';
		expect(atelierLatex(BASE, '.réciproque c')).toBe(answer);
		expect(registryAnswer(BASE, '.réciproque c')).toBe(answer);
	});
	it("le registre dit quelle carte poser, l'Atelier la pose", () => {
		expect(registry(BASE, '.réciproque c').reciprocal).toEqual({ base: 'c' });
		expect(registry(BASE, '.réciproque f sur [0;+∞[').reciprocal).toEqual({
			base: 'f',
			on: '[0;+∞['
		});
		expect(registry(BASE, '.réciproque 2x+3').reciprocal).toBeUndefined();
		const s = atelier(BASE);
		const result = runInput(s, '.réciproque f sur [0;+∞[');
		expect(result.kind === 'commande' && result.steps?.length).toBe(3);
		const card = s.atelier.objects.find((o) => o.name === 'f^-1');
		expect(card?.definition).toBe('sqrt(x)');
		expect(card !== undefined && 'interval' in card ? card.interval : null).toBe('[0 ; +∞[');
	});
	it('une expression : la ligne et ses trois étapes, aucune carte', () => {
		const s = atelier(BASE);
		const before = s.atelier.objects.length;
		const result = runInput(s, '.réciproque 2x+3');
		expect(result.kind === 'commande' && result.steps?.length).toBe(3);
		expect(s.atelier.objects.length).toBe(before);
	});
	it('la note : paramètres, carte déjà là, carte mise à jour', () => {
		const noted = (setup: readonly string[], line: string) => {
			const result = runInput(atelier(setup), line);
			return result.kind === 'commande' ? result.note : result.kind;
		};
		expect(noted(BASE, '.réciproque m')).toBe(
			'Étapes faites avec a = 2 ; la carte m⁻¹ suit les curseurs.'
		);
		expect(noted(CARDS, '.réciproque p')).toBe('p⁻¹ existe déjà.');
		expect(noted(CARDS, '.réciproque f sur ]-∞;0]')).toBe('f⁻¹ mise à jour.');
		// Sans « sur », la carte garde l'intervalle tapé avant
		expect(inAtelier(CARDS, '.réciproque f')).toBe('f⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞[');
		expect(inRegistry(CARDS, '.réciproque f')).toBe('f⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞[');
	});
	it('le bouton « Réciproque » dit la même ligne', () => {
		const result = runReciprocal(atelier(BASE), 'c');
		expect(result.kind === 'commande' && result.output).toBe(
			'c⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞['
		);
	});
	it('pnpm math : une valeur, un nom inconnu sont refusés comme dans l’Atelier', () => {
		expect(inTerminal(['a = 2'], '.réciproque a')).toBe(
			'Seule une fonction a une réciproque : « a » est une valeur.'
		);
		expect(inTerminal(['p(x) = 2x+3'], '.réciproque p')).toBe('p⁻¹(x) = (x-3)/2, ℝ → ℝ');
	});
});

describe('tranché après C6a — le bouton « Résoudre » d’une carte par morceaux', () => {
	it('écrit S = {2} en texte, comme la commande', () => {
		const s = atelier(['g(x) = x pour x < 2 ; x^2 sinon']);
		const result = runAction(s, 'solve', 'g');
		expect(result.ok ? result.output : result.message).toBe('S = {0}');
		expect(inAtelier(['g(x) = x pour x < 2 ; x^2 sinon'], '.résoudre g(x) = 4')).toBe('S = {2}');
	});
});

describe('garde — ce qui est sorti de calcul.ts', () => {
	const source = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');
	it.each([
		'expandReciprocals',
		'reciprocalRefusalIn',
		'reciprocalDefinitionRefusal',
		'withReciprocalNotation',
		'reciprocalCommand',
		'citedReciprocalInterval'
	])('%s', (name) => {
		expect(source).not.toContain(name);
	});
	it("withContextArgument n'a plus d'option « cited »", () => {
		const core = readFileSync(
			new URL('../../mathAST/cli/core/context-arguments.ts', import.meta.url),
			'utf8'
		);
		expect(core).not.toMatch(/readonly cited\?:/);
		expect(source).not.toMatch(/cited: \(typed, variable, others\)/);
	});
});
