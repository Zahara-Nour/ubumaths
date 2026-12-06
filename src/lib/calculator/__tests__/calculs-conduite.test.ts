/**
 * B1 du chantier calculatrice (`docs/wip/calculatrice-progress.md`, § « Brancher la
 * calc — phase 0 », validée par David le 2026-12-05) : Calculs passe par la
 * conduite de l'Atelier (`#lib/conduite/line.ts`). La même ligne y reçoit la même
 * réponse que dans l'Atelier, sauf ce que la calculatrice refuse avant (préréglage,
 * genres qu'elle ne garde pas) ; elle habille après (7 chiffres significatifs).
 *
 * Non-régression : les lignes de la sonde (`tests/fixtures/calculatrice/`, LaTeX
 * du vrai champ), la réponse de la calculatrice face à celle de `runInput` sur un
 * `new Atelier()`.
 */

import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import type { Preset } from '../presets';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { calcTextOf } from '#lib/atelier/natural-input.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';

// Types

/** [ligne telle qu'on la dit, LaTeX du champ] */
type Case = readonly [string, string];

// Constantes

const engine = createCalculsEngine();

const POINTS = 'Les points ne sont pas dans cette calculatrice.';
const SEQUENCES = 'Les suites ne sont pas encore dans cette calculatrice.';
const MEDIAN = 'La médiane se calcule dans l’application Statistiques.';
const SOLVE_REFUSED =
	'« résoudre » n’est pas dans cette calculatrice. Commandes : factoriser, développer, simplifier, dériver, limite, domaine, réciproque, tabuler, évaluer, intégrer, stats, ajustement, binomiale, géométrique, loi.';

/**
 * Les lignes où la calculatrice ne répond pas comme l'Atelier, voulu : ce qu'elle
 * refuse avant la conduite (préréglage lycée, genres qu'elle ne garde pas, Q-B4),
 * et ce qui suit un refus (l'Atelier a gardé l'objet, la calculatrice non).
 */
const DIFFERENCES: Readonly<Record<string, string>> = {
	// Q-K7-4 : rien n'est gardé ; c n'existe pas, `c(2)` est le produit (l'Atelier : c en attente)
	'c(x)=kx': '« k » n’a pas de valeur : définis d’abord k.',
	'c(2)': '2 c', // pas un refus
	'f(x)=x^2\\text{ sur }[0;5]': 'Un ensemble après « sur » n’est pas dans cette calculatrice.',
	'f(7)': 'Fonction inconnue : f — définis-la d’abord, par exemple f(x) = x^2',
	'h(x)=x\\text{ pour }x<0;x^2\\text{ pour }x\\ge0':
		'Les fonctions par morceaux ne sont pas dans cette calculatrice.',
	'h(-2)': 'Fonction inconnue : h — définis-la d’abord, par exemple h(x) = x^2',
	'u(n)=2n+1': SEQUENCES,
	'u(3)': 'Fonction inconnue : u — définis-la d’abord, par exemple u(x) = x^2',
	'v(n+1)=2v(n)': SEQUENCES,
	u_3: SEQUENCES,
	'A=(0;0)': POINTS,
	'B=(4;2)': POINTS,
	'(1;2)': POINTS,
	'A(1;2)': POINTS,
	'\\text{milieu}(A,B)': POINTS,
	'milieu\\left(A,\\,B\\right)': POINTS,
	'L=1;2;3': 'Les listes ne sont pas dans cette calculatrice.',
	'\\text{mediane}(L)': MEDIAN,
	'\\operatorname{\\mathrm{median}}e\\left(L\\right)': MEDIAN,
	'd=5\\text{ km}': 'Les grandeurs ne se gardent pas dans cette calculatrice.',
	'd\\,=\\,5\\,km': 'Les grandeurs ne se gardent pas dans cette calculatrice.',
	'\\text{résoudre }x^2=4': SOLVE_REFUSED,
	'\\text{résoudre }2+2': SOLVE_REFUSED
};

// Fonctions

/** Une calculatrice neuve du lycée (ou du collège), qui suit `Ans` comme l'écran. */
function calculator(preset: Preset = 'lycee', angleUnit: AngleUnit = 'rad') {
	const memory: NameMemory = createNameMemory();
	let ans: string | null = null;
	return (latex: string, replace = false): CalculsOutcome => {
		const outcome = runCalculsLine(latex, {
			engine,
			preset,
			memory,
			angleUnit,
			ans,
			...(replace && { replace: true })
		});
		if (outcome.kind === 'answer') ans = outcome.ans;
		return outcome;
	};
}

/** Ce que l'écran de la calculatrice montre : la réponse exacte d'abord, ou la phrase. */
function calcShown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'answer') return outcome.exact ?? outcome.approx ?? outcome.text ?? '';
	if (outcome.kind === 'refusal') return outcome.message;
	return outcome.kind;
}

/** Pour la sonde : une réponse se distingue d'un refus (revue de B1 : `2+` montré en réponse). */
function calcCompared(outcome: CalculsOutcome): string {
	return outcome.kind === 'refusal' ? `REFUS ${outcome.message}` : calcShown(outcome);
}

/** Ce que l'Atelier montre de la même ligne, dans les mêmes termes (refus marqués). */
function atelierShown(result: CalcResult): string {
	switch (result.kind) {
		case 'calcul':
		case 'commande':
			if (result.latex !== undefined) return result.latex;
			// Un calcul sans résultat : l'erreur que la conduite recopie (`2+`, `1/0`)
			return result.kind === 'calcul' && result.ast === undefined
				? `REFUS ${result.output.replace(/^Erreur de calcul : /, '')}`
				: result.output;
		case 'refus':
			return `REFUS ${result.note === undefined ? result.message : `${result.message} ${result.note}`}`;
		case 'definition':
			return result.object.status === 'ok' ? 'stored' : 'pending';
		case 'vide':
			return 'vide';
	}
}

function groupsOf(file: string): Case[][] {
	return JSON.parse(readFileSync(`tests/fixtures/calculatrice/${file}`, 'utf8')) as Case[][];
}

// Tests

describe('B1 — nominal : la réponse de l’Atelier, habillée par la calculatrice', () => {
	it('2/3 + 1/4 → 11/12 ≈ 0,9166667 (7 chiffres significatifs, inchangé)', () => {
		const outcome = calculator()('\\frac{2}{3}+\\frac{1}{4}');
		expect(outcome).toMatchObject({
			kind: 'answer',
			exact: '\\dfrac{11}{12}',
			relation: '≈',
			approx: '0{,}9166667'
		});
	});

	it('3 km en m → 3 km = 3000 m (Q-B1 : les unités dans un calcul)', () => {
		const run = calculator();
		expect(calcShown(run('3\\,\\mathrm{km}\\,en\\,m'))).toBe('3~\\mathrm{km} = 3000~\\mathrm{m}');
		expect(calcShown(run('3\\,km'))).toBe('3~\\mathrm{km}');
	});

	it('au collège aussi, une grandeur se calcule (Q-B1)', () => {
		expect(calcShown(calculator('college', 'deg')('2\\,\\mathrm{h}\\,30\\,\\min'))).toBe(
			'2~\\mathrm{h}~30~\\mathrm{min}'
		);
	});

	it('f(x) = x² − 3x, puis f(2) → −2 ; dériver x³ → 3x²', () => {
		const run = calculator();
		expect(run('f(x)=x^2-3x')).toEqual({ kind: 'stored', message: 'Gardé dans la mémoire.' });
		expect(calcShown(run('f(2)'))).toBe('-2');
		expect(calcShown(run('\\text{dériver }x^3'))).toBe('3 x^2');
	});

	it('1/0 : la phrase de l’erreur, en refus', () => {
		expect(calculator()('\\frac{1}{0}')).toEqual({ kind: 'refusal', message: 'Division par zéro' });
	});

	it('2+ : une erreur de lecture reste un refus (revue de B1)', () => {
		expect(calculator()('2+')).toEqual({
			kind: 'refusal',
			message: 'Expression incomplète : il manque quelque chose à la fin'
		});
	});

	it('3 km : la grandeur seule, pas « 3 km = 3 km » (revue de B1)', () => {
		expect(calculator()('3\\,km')).toEqual({
			kind: 'answer',
			exact: '3~\\mathrm{km}',
			ans: '3~\\mathrm{km}'
		});
	});

	it('DEG : cos(60) → 1/2, et le corps d’une fonction lu en degrés (Q-K7-1)', () => {
		const run = calculator('lycee', 'deg');
		expect(calcShown(run('\\cos(60)'))).toBe('\\dfrac{1}{2}');
		run('h(x)=\\cos(x)');
		expect(calcShown(run('h(60)'))).toBe('\\dfrac{1}{2}');
	});
});

describe('B1 — DEG : une commande qui cite un nom le lit en degrés (revue de B1)', () => {
	it('f(x) = cos(x) : intégrer, simplifier, évaluer, dériver, tabuler', () => {
		const run = calculator('lycee', 'deg');
		run('f(x)=\\cos(x)');
		expect(calcShown(run('\\text{intégrer }f\\text{ de }0\\text{ à }90'))).toBe(
			'\\dfrac{180}{\\pi}'
		);
		expect(calcShown(run('\\text{simplifier }f(60)'))).toBe('\\dfrac{1}{2}');
		expect(calcShown(run('\\text{évaluer }f(x)\\text{ en }x=60'))).toBe('f(60) = \\dfrac{1}{2}');
		expect(calcShown(run('\\text{dériver }f'))).toContain(
			'\\sin\\left( \\dfrac{\\pi x}{180} \\right)'
		);
		expect(calcShown(run('\\text{tabuler }f'))).toContain('f(1) = cos(π/180) ≈ 0,9998');
	});

	it('limite de sin(x)/x en 0 → π/180 ; une valeur nommée aussi (a = sin(30))', () => {
		const run = calculator('lycee', 'deg');
		run('g(x)=\\sin(x)');
		expect(calcShown(run('\\text{limite }\\frac{g(x)}{x}\\text{ en }0'))).toMatch(
			/= \\dfrac\{\\pi\}\{180\}$/
		);
		run('a=\\sin(30)');
		run('k(x)=ax');
		expect(calcShown(run('\\text{dériver }k'))).toBe("k'\\left( x \\right) = \\dfrac{1}{2}");
	});
});

describe('B1 — limite', () => {
	it('f′(x) = 3x : la phrase de l’Atelier, plus « faux »', () => {
		const run = calculator();
		run('f(x)=x^2-3x');
		expect(calcShown(run("f'(x)=3x"))).toMatch(/^f′ est la dérivée de f : elle se calcule/);
	});

	it('c(x) = kx refusé (Q-K7-4) : rien n’est gardé', () => {
		const memory = createNameMemory();
		const outcome = runCalculsLine('c(x)=kx', {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null
		});
		expect(outcome).toEqual({
			kind: 'refusal',
			message: '« k » n’a pas de valeur : définis d’abord k.'
		});
		expect(memory.objects).toEqual([]);
	});

	it('remplacer f : la calculatrice demande, puis la conduite range', () => {
		const run = calculator();
		run('f(x)=x^2');
		expect(run('f(x)=2x')).toMatchObject({ kind: 'confirm', name: 'f' });
		expect(calcShown(run('f(3)'))).toBe('9');
		expect(run('f(x)=2x', true)).toEqual({ kind: 'stored', message: 'Remplacé dans la mémoire.' });
		expect(calcShown(run('f(3)'))).toBe('6');
	});

	it('limite : toute l’égalité, comme l’Atelier (Q-B2)', () => {
		expect(calcShown(calculator()('\\text{limite }\\frac{1}{x}\\text{ en }0^+'))).toBe(
			'\\lim\\limits_{x\\to 0^+} \\dfrac{1}{x} = +\\infty'
		);
	});
});

describe('B1 — erreur : ce que la calculatrice n’a pas, dit par elle', () => {
	it.each<[string, string]>([
		['A=(0;0)', POINTS],
		['milieu\\left(A,\\,B\\right)', POINTS],
		['(1;2)', POINTS],
		['\\operatorname{\\mathrm{median}}e\\left(L\\right)', MEDIAN],
		[
			'\\text{moyenne}(L)',
			'Les statistiques d’une liste se calculent dans l’application Statistiques.'
		],
		['u_3', SEQUENCES]
	])('%s → %s', (latex, message) => {
		expect(calculator()(latex)).toEqual({ kind: 'refusal', message });
	});

	it('au collège, u_3 : les suites ne sont pas dans sa calculatrice', () => {
		expect(calculator('college', 'deg')('u_3')).toEqual({
			kind: 'refusal',
			message: 'Les suites ne sont pas dans la calculatrice du collège.'
		});
	});

	it('v_{max} n’est pas un terme de suite ; u_{n+1} si (revue de B1)', () => {
		expect(calcShown(calculator()('2v_{max}'))).toBe('2 v_{m a x}');
		expect(calculator()('u_{n+1}')).toEqual({ kind: 'refusal', message: SEQUENCES });
	});

	it('une valeur gardée sous le nom u_1 n’est pas une suite', () => {
		const run = calculator();
		expect(run('u_1=4')).toMatchObject({ kind: 'refusal' });
		const named = calculator();
		named('a_1=4');
		expect(calcShown(named('a_1+1'))).toBe('5');
	});
});

describe.each(['sonde-cas.json', 'sonde-vrai-champ.json'])(
	'B1 — non-régression (%s) : la réponse de l’Atelier, sauf les refus de la calculatrice',
	(file) => {
		it.each(groupsOf(file).map((group, index) => [index, group] as const))(
			'groupe %i',
			(_, group) => {
				const run = calculator();
				const atelier = { atelier: new Atelier(), engine: new WebReplEngine() };
				for (const [, latex] of group) {
					const calc = calcCompared(run(latex));
					const expected = DIFFERENCES[latex];
					const typed = calcTextOf(latex, engine.allWords);
					if (!typed.ok) throw new Error(`${latex} ne se lit pas`);
					const answer = atelierShown(runInput(atelier, typed.text));
					if (expected !== undefined) {
						expect(calc, latex).toBe(latex === 'c(2)' ? expected : `REFUS ${expected}`);
					} else {
						expect(calc, latex).toBe(answer);
					}
				}
			}
		);
	}
);
