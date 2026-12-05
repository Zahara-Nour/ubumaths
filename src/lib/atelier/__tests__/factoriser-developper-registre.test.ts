/**
 * `.factoriser` / `.développer` : l'Atelier et le registre rendent la même
 * chose (chantier `registre-reference`, Q1, D1 et R6) — même réponse, même
 * phrase quand il n'y a rien à faire, même refus, même note d'hypothèse.
 *
 * Les deux appellent le même calcul (`pedagogical-simplify/factor-answer.ts`,
 * `expand-answer.ts`) ; ce test garde qu'aucun des deux ne s'en écarte.
 * Lignes : la sonde de la phase 0 (2026-11-29), au point décimal (règle
 * R-point : le registre ne lit pas la virgule).
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '#lib/conduite/line.ts';
import { resolveCommand } from '../commands';

const LINES: readonly string[] = [
	'.factoriser x^2-4',
	'.factoriser 3x+6',
	'.factoriser x^2+2x+1',
	'.factoriser x^2-5x+6',
	'.factoriser 4x^2-9',
	'.factoriser x^2+x',
	'.factoriser 2x^2-8',
	'.factoriser (x+1)(x+2)+(x+1)(x-3)',
	'.factoriser x^2+1',
	'.factoriser (x+1)(x-1)',
	'.factoriser x^3-x',
	'.factoriser 9x^2-12x+4',
	'.factoriser 2x^2+3x-2',
	'.factoriser x^2-2',
	'.factoriser x*e^x+e^x',
	'.factoriser 3x+6=0',
	'.factoriser',
	'.factoriser x^2-4 avec x > 0',
	'.factoriser (x^2-x)/x',
	'.factoriser (x^2-x)/x avec x ≠ 0',
	'.factoriser 6',
	'.factoriser a*b+a*c',
	'.factoriser 0.5x+1',
	'.factoriser x^2-3x',
	'.factoriser x^2+x+1',
	'.factoriser x/x',
	'.factoriser x/x avec x ≠ 0',
	'.factoriser x^2/x - x/x',
	'.factoriser 2x<4',
	'.factoriser x^4-1',
	'.factoriser x^2+',
	'.développer (2x-1)(x+3)',
	'.développer (x+1)^2',
	'.développer (a+b)^2',
	'.développer (x-3)(x+3)',
	'.développer 3(x+2)',
	'.développer (x+1)^3',
	'.développer x(x+1)-2(x-3)',
	'.développer -(x-2)',
	'.développer (x+1)(x+2)(x+3)',
	'.développer 2x+3',
	'.développer (x+1)^n',
	'.développer (x+1)^2=4',
	'.développer (0.5x+1)^2',
	'.développer (x+1)^2000',
	'.développer x(1/x-1)',
	'.développer sin(x)(1+cos(x))',
	'.développer (sqrt(2)+1)^2',
	'.développer (x+1)/(x-1)',
	'.développer e^x(e^x+1)',
	'.développer (2x+1)^2-(x-3)^2',
	'.développer',
	'.développer 2x<4',
	'.développer x(1/x-1) avec x ≠ 0',
	'.développer x(1/x-1) avec x > -1',
	'.développer (x+1)^2 avec x > 0',
	'.développer (1/2x+3)^2',
	'.développer 5',
	'.développer (x+1)(x-1)/(x+1)',
	'.développer 2(x+1)/2',
	'.développer (x+1)^2+'
];

/** La virgule décimale de l'Atelier, remise au point du registre */
function withPoint(text: string | undefined): string | undefined {
	return text?.replace(/(\d)\{,\}(\d)/g, '$1.$2').replace(/(\d),(\d)/g, '$1.$2');
}

/** Ce qu'une ligne rend, dit de la même façon pour les deux outils */
interface Rendered {
	readonly refus?: string;
	readonly reponse?: string;
	readonly phrase?: string;
	readonly note?: string;
}

function registre(line: string, session = consoleSession()): Rendered {
	const result = session.run(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return {
		...(result.answer !== undefined ? { reponse: result.answer } : { phrase: result.output }),
		...(result.note !== undefined && { note: result.note })
	};
}

function atelier(line: string): Rendered {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if (result.kind === 'refus') return { refus: withPoint(result.message) };
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	return {
		...(result.latex !== undefined
			? { reponse: withPoint(result.latex) }
			: { phrase: withPoint(result.output) }),
		...(result.note !== undefined && { note: result.note })
	};
}

describe('.factoriser / .développer : l’Atelier rend ce que rend le registre', () => {
	for (const line of LINES) {
		it(line, () => {
			expect(atelier(line)).toEqual(registre(line));
		});
	}

	it('le texte de la ligne suit la réponse sous hypothèse (historique, export)', () => {
		const result = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.développer x(1/x-1) avec x ≠ 0'
		);
		expect(result).toMatchObject({ kind: 'commande', latex: '-x + 1', output: '-x+1' });
	});

	it('les étapes de l’Atelier finissent sur la réponse du registre', () => {
		for (const line of ['.factoriser 2x^2-8', '.développer (x+1)^3', '.développer (2x-1)(x+3)']) {
			const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
			if (result.kind !== 'commande' || result.steps === undefined) throw new Error(line);
			const last = result.steps[result.steps.length - 1];
			expect(last.expressionLatex, line).toContain(registre(line).reponse);
		}
	});
});

describe('le registre seul', () => {
	it('une commande tapée seule est refusée, même après une expression', () => {
		const session = consoleSession('x^2-4');
		expect(registre('.factoriser', session)).toEqual({
			refus: 'Il manque l’expression à factoriser. Par exemple : .factoriser x^2-4'
		});
		expect(registre('.développer', session)).toEqual({
			refus: 'Il manque l’expression à développer. Par exemple : .développer (2x-1)(x+3)'
		});
	});

	it('`.développer` lit le mode décimal de la session', () => {
		const session = consoleSession();
		expect(registre('.développer (x/2+1)^2', session).reponse).toBe('\\dfrac{1}{4} x^2 + x + 1');
		session.run('.decimal');
		expect(registre('.développer (x/2+1)^2', session).reponse).toBe('0.25 x^2 + x + 1');
	});

	it('l’hypothèse qui garantit la condition donne la simplification', () => {
		expect(registre('.factoriser (x^2-x)/x avec x ≠ 0')).toEqual({ reponse: 'x - 1' });
		expect(registre('.développer x(1/x-1) dans ]0;+∞[')).toEqual({ reponse: '-x + 1' });
	});

	it('sans hypothèse, la phrase dit qu’on peut simplifier davantage', () => {
		expect(registre('.factoriser x/x')).toEqual({
			phrase: '« x/x » n’est pas une somme : il n’y a rien à factoriser.',
			note: 'On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).'
		});
	});
});
