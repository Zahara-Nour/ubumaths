/**
 * K8 du chantier calculatrice (`docs/wip/calculatrice-progress.md`, § « K8 — phase 0 »
 * et « Q-K8-1, 3, 4, 5 tranchées », validées par David le 2026-12-03) : l'application
 * Fonctions, sa liste de fonctions (la mémoire de K7) et les outils « Sur la courbe »,
 * dont chaque valeur vient du registre (ADR 0049, une seule réponse par question).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import {
	curveFunctionsOf,
	defineFunction,
	nextFunctionName,
	runCurveTool,
	type CurveRequest,
	type CurveOutcome,
	type ToolLine
} from '../fonctions';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { Preset } from '../presets';

const engine = createCalculsEngine();
const WINDOW = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };

/** Une mémoire où chaque ligne (LaTeX du champ) a été tapée dans Calculs. */
function memoryWith(lines: readonly string[], preset: Preset = 'lycee'): NameMemory {
	const memory = createNameMemory();
	for (const line of lines) {
		const outcome = runCalculsLine(line, {
			engine,
			preset,
			memory,
			angleUnit: 'rad',
			ans: null
		});
		if (outcome.kind !== 'stored') throw new Error(`${line} : ${JSON.stringify(outcome)}`);
	}
	return memory;
}

function run(
	memory: NameMemory,
	request: CurveRequest,
	options: { angleUnit?: AngleUnit; viewport?: typeof WINDOW } = {}
): CurveOutcome {
	return runCurveTool(request, {
		engine,
		memory,
		angleUnit: options.angleUnit ?? 'rad',
		viewport: options.viewport ?? WINDOW
	});
}

/** Les lignes écrites, en une chaîne chacune ; un refus : sa phrase. */
function written(outcome: CurveOutcome): string[] {
	if (outcome.kind === 'refusal') return [`REFUS ${outcome.message}`];
	return [outcome.title, ...outcome.lines.map((line: ToolLine) => line.latex)];
}

const F = 'f\\left(x\\right)=x^2-4x+1';

describe('K8-N1 — la liste des fonctions, celle de la mémoire (Q-K8-1)', () => {
	it('les fonctions de Calculs sont celles de Fonctions, valeurs et suites écartées', () => {
		const memory = memoryWith(['a=5', F, 'g\\left(x\\right)=2x+a']);
		const curves = curveFunctionsOf(memory, 'rad');
		expect(curves.map((curve) => curve.name)).toEqual(['f', 'g']);
		expect(curves[0].latex).toBe('f\\left(x\\right) = x^2 - 4 x + 1');
	});

	it('la courbe de g se trace avec a remplacé par sa valeur', () => {
		const memory = memoryWith(['a=5', 'g\\left(x\\right)=2x+a']);
		expect(curves(memory)[0].plotLatex).not.toMatch(/a/);
	});

	it('K8-N4 : en DEG, la courbe de sin a pour période 360', () => {
		const memory = memoryWith(['f\\left(x\\right)=\\sin\\left(x\\right)']);
		const [rad] = curveFunctionsOf(memory, 'rad');
		const [deg] = curveFunctionsOf(memory, 'deg');
		expect(rad.plotLatex).not.toMatch(/180/);
		expect(deg.plotLatex).toMatch(/180/);
	});

	it('« + Fonction » propose la lettre suivante libre', () => {
		expect(nextFunctionName(createNameMemory())).toBe('f');
		expect(nextFunctionName(memoryWith([F]))).toBe('g');
		expect(nextFunctionName(memoryWith([F, 'g\\left(x\\right)=x', 'h\\left(x\\right)=1']))).toBe(
			'k'
		);
	});

	it('la case g(x) = ▢ range g comme Calculs le ferait, f existante demande (décision 32)', () => {
		const memory = memoryWith([F]);
		const settings = { engine, preset: 'lycee' as const, memory, angleUnit: 'rad' as const };
		expect(defineFunction('g', '3x', settings).kind).toBe('stored');
		expect(curveFunctionsOf(memory, 'rad').map((curve) => curve.name)).toEqual(['f', 'g']);
		expect(defineFunction('f', 'x^3', settings).kind).toBe('confirm');
		expect(defineFunction('f', 'x^3', { ...settings, replace: true }).kind).toBe('stored');
		expect(defineFunction('h', '', settings)).toEqual({
			kind: 'refusal',
			message: 'Tape l’expression de h(x).'
		});
	});

	function curves(memory: NameMemory) {
		return curveFunctionsOf(memory, 'rad');
	}
});

describe('K8-N3 — les outils « Sur la courbe », valeurs du registre', () => {
	const memory = memoryWith([F, 'g\\left(x\\right)=2x+1']);

	it('zéros : exacts, avec l’approchée (décision 14)', () => {
		const outcome = run(memory, { tool: 'zeros', name: 'f' });
		expect(written(outcome)).toEqual([
			'\\text{Zéros de } f',
			'x = 2 - \\sqrt{3} \\approx 0{,}2679492',
			'x = 2 + \\sqrt{3} \\approx 3{,}732051'
		]);
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.marks.map((mark) => mark.x)).toEqual([
			expect.closeTo(0.2679, 3),
			expect.closeTo(3.732, 3)
		]);
	});

	it('zéros approchés seuls quand l’exacte manque, sans message', () => {
		const cubic = memoryWith(['f\\left(x\\right)=x^3-3x+1']);
		expect(written(run(cubic, { tool: 'zeros', name: 'f' })).slice(1)).toEqual([
			'x \\approx -1{,}879385',
			'x \\approx 0{,}3472964',
			'x \\approx 1{,}532089'
		]);
	});

	it('minimum / maximum', () => {
		expect(written(run(memory, { tool: 'extrema', name: 'f' }))).toEqual([
			'\\text{Extremums de } f',
			'\\text{minimum } -3 \\text{ en } x = 2'
		]);
		const cubic = memoryWith(['f\\left(x\\right)=x^3-3x+1']);
		expect(written(run(cubic, { tool: 'extrema', name: 'f' })).slice(1)).toEqual([
			'\\text{maximum local } 3 \\text{ en } x = -1',
			'\\text{minimum local } -1 \\text{ en } x = 1'
		]);
	});

	it('antécédents de k : la droite y = k tracée', () => {
		const outcome = run(memory, { tool: 'antecedents', name: 'f', k: '3' });
		expect(written(outcome)).toEqual([
			'f\\left(x\\right) = 3',
			'x = 2 - \\sqrt{6} \\approx -0{,}4494897',
			'x = 2 + \\sqrt{6} \\approx 4{,}449490'
		]);
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.level).toBe(3);
	});

	it('intersection de f et g', () => {
		expect(written(run(memory, { tool: 'intersection', name: 'f', other: 'g' }))).toEqual([
			'f \\text{ et } g \\text{ se coupent en}',
			'\\left(0 \\,;\\, 1\\right)',
			'\\left(6 \\,;\\, 13\\right)'
		]);
	});

	it('nombre dérivé et tangente', () => {
		const outcome = run(memory, { tool: 'tangent', name: 'f', at: '1' });
		expect(written(outcome)).toEqual(["f'\\left(1\\right) = -2", 'y = -2 x']);
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.tangentAt).toBe(1);
	});

	it('tangente en π/4, abscisse exacte tapée au clavier', () => {
		const sine = memoryWith(['f\\left(x\\right)=\\sin\\left(x\\right)']);
		const outcome = run(sine, { tool: 'tangent', name: 'f', at: '\\frac{\\pi}{4}' });
		expect(written(outcome)[0]).toBe(
			"f'\\left(\\dfrac{\\pi}{4}\\right) = \\dfrac{\\sqrt{2}}{2} \\approx 0{,}7071068"
		);
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.tangentAt).toBeCloseTo(Math.PI / 4, 10);
	});

	it('intégrale : aire coloriée, exacte et approchée', () => {
		const outcome = run(memory, { tool: 'integral', name: 'f', from: '0', to: '1' });
		expect(written(outcome)).toEqual([
			'\\int_{0}^{1} f\\left(x\\right) \\,\\mathrm{d}x',
			'-\\dfrac{2}{3} \\approx -0{,}6666667'
		]);
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.integral).toEqual({ from: 0, to: 1 });
	});

	it('une valeur gardée sert de paramètre : k = a', () => {
		const withA = memoryWith(['a=3', F]);
		expect(written(run(withA, { tool: 'antecedents', name: 'f', k: 'a' }))[0]).toBe(
			'f\\left(x\\right) = 3'
		);
	});

	it('Q-K8-5 : chaque ligne se copie, exacte ou approchée', () => {
		const outcome = run(memory, { tool: 'zeros', name: 'f' });
		if (outcome.kind !== 'result') throw new Error('refus');
		expect(outcome.lines[0].choices.map((choice) => [choice.kind, choice.latex])).toEqual([
			['exact', '2 - \\sqrt{3}'],
			['approx', '0{,}2679492']
		]);
	});
});

describe('K8-L — plafonds et fenêtre', () => {
	it('K8-L1 : plus de 12 points dans la fenêtre → resserrer', () => {
		const sine = memoryWith(['f\\left(x\\right)=\\sin\\left(x\\right)']);
		const wide = { xMin: -100, xMax: 100, yMin: -2, yMax: 2 };
		expect(written(run(sine, { tool: 'zeros', name: 'f' }, { viewport: wide }))).toEqual([
			'REFUS Trop de points : resserre la fenêtre.'
		]);
	});

	it('K8-L2 : aucun point dans la fenêtre', () => {
		const exp = memoryWith(['f\\left(x\\right)=e^{x}']);
		expect(written(run(exp, { tool: 'zeros', name: 'f' }))).toEqual([
			'REFUS Aucun zéro dans la fenêtre.'
		]);
		const line = memoryWith(['f\\left(x\\right)=x']);
		expect(written(run(line, { tool: 'extrema', name: 'f' }))).toEqual([
			'REFUS Aucun extremum dans la fenêtre.'
		]);
		const parabola = memoryWith(['f\\left(x\\right)=x^2']);
		expect(written(run(parabola, { tool: 'antecedents', name: 'f', k: '-1' }))).toEqual([
			'REFUS Aucun antécédent de -1 dans la fenêtre.'
		]);
	});

	it('seuls les points de la fenêtre sont listés', () => {
		const memory = memoryWith([F]);
		const right = { xMin: 1, xMax: 10, yMin: -10, yMax: 10 };
		expect(
			written(run(memory, { tool: 'zeros', name: 'f' }, { viewport: right })).slice(1)
		).toEqual(['x = 2 + \\sqrt{3} \\approx 3{,}732051']);
	});
});

describe('K8-E — refus du registre, mot pour mot', () => {
	it('K8-E1 : intégrale sur un pôle', () => {
		const inverse = memoryWith(['f\\left(x\\right)=\\frac{1}{x}']);
		const [line] = written(run(inverse, { tool: 'integral', name: 'f', from: '-1', to: '1' }));
		expect(line).toMatch(/^REFUS L'intégrale diverge ou n'est pas définie sur \[-1 ; 1\]/);
	});

	it('K8-E1 : a hors de l’ensemble de définition', () => {
		const root = memoryWith(['f\\left(x\\right)=\\sqrt{x}']);
		expect(written(run(root, { tool: 'tangent', name: 'f', at: '-1' }))).toEqual([
			'REFUS Pas de tangente en -1 : la fonction n’est pas définie en -1.'
		]);
	});

	it('une case vide ou illisible', () => {
		const memory = memoryWith([F]);
		expect(written(run(memory, { tool: 'antecedents', name: 'f', k: '' }))).toEqual([
			'REFUS Tape la valeur de k.'
		]);
		expect(written(run(memory, { tool: 'tangent', name: 'f', at: 'z' }))[0]).toMatch(/^REFUS /);
	});

	it('une fonction effacée entre-temps', () => {
		expect(written(run(createNameMemory(), { tool: 'zeros', name: 'f' }))).toEqual([
			'REFUS « f » n’est plus dans la mémoire.'
		]);
	});
});
