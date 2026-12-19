/**
 * Tirage relancé quand un calcul ne se fait pas pour CE tirage (écart L182)
 * =========================================================================
 *
 * Une variable `{{eval:…}}` qui ne se calcule pas (division par zéro) relançait déjà le
 * tirage. Deux trous :
 * - un `{{eval:…}}` écrit dans l'énoncé ou une réponse (pas dans une variable) n'était
 *   calculé qu'après la boucle des tirages : `factorial(n)` avec n tiré négatif faisait
 *   échouer la génération ;
 * - une variable non-eval (`b: 1/a`) tirée avec a = 0 s'affichait `\dfrac{1}{0}`.
 * Décision de David du 2026-12-18 : relancer le tirage dans les deux cas.
 */
import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../../types';

// Fixtures

function template(
	statement: string,
	variables: { name: string; expression: string }[],
	blanks: TemplateBlank[] = [{ expectedAnswer: '1' }]
): QuestionTemplate {
	return {
		id: 't',
		type: 'fill_in_blanks',
		level: 1,
		grades: ['2'],
		title: 't',
		variations: [{ statement, blanks, variables }]
	} as unknown as QuestionTemplate;
}

const SEEDS = Array.from({ length: 60 }, (_, i) => i + 1);

function generateAll(t: QuestionTemplate): QuestionInstance[] {
	return SEEDS.map((seed) => {
		const result = generateInstance(t, seed);
		if (!result.success) throw new Error(`graine ${seed} : ${result.errors.join(' ; ')}`);
		return result.instance;
	});
}

const FACTORIELLES = new Set(['1', '2', '6']);

describe('{{eval:…}} de l’énoncé ou d’une réponse impossible à calculer : tirage relancé', () => {
	it('factorial(n), n tiré dans -2..3, dans l’énoncé', () => {
		const t = template('$x={{eval:factorial(n)}}$ [_]', [{ name: 'n', expression: '-2..3' }]);
		for (const instance of generateAll(t)) {
			const shown = /x = (\S+)\$/.exec(String(instance.statement))?.[1] ?? '';
			expect(FACTORIELLES).toContain(shown);
		}
	});

	it('factorial(n), n tiré dans -2..3, dans la réponse attendue', () => {
		const t = template(
			'Calcule $n!$ pour $n={{n}}$. [_]',
			[{ name: 'n', expression: '-2..3' }],
			[{ expectedAnswer: '{{eval:factorial(n)}}' }]
		);
		for (const instance of generateAll(t)) {
			expect(FACTORIELLES).toContain(instance.blanks?.[0]?.expectedAnswer);
		}
	});

	it('dans une branche {{if:…}} non prise : le tirage n’est pas rejeté', () => {
		// n = -1 doit pouvoir sortir : la factorielle n'est calculée que pour n ⩾ 0
		const t = template('{{if:n>=0|$m={{eval:factorial(n)}}$|rien}} [_]', [
			{ name: 'n', expression: '-1..0' }
		]);
		const shown = generateAll(t).map((i) => String(i.statement));
		expect(shown.some((s) => s.startsWith('rien'))).toBe(true);
		expect(shown.some((s) => s.startsWith('$m = 1$'))).toBe(true);
	});
});

describe('variable non-eval à dénominateur nul : tirage relancé', () => {
	it('b: 1/a, a tiré dans 0..1 : jamais \\dfrac{1}{0}', () => {
		const t = template('$x={{b}}$ [_]', [
			{ name: 'a', expression: '0..1' },
			{ name: 'b', expression: '1/a' }
		]);
		for (const instance of generateAll(t)) {
			expect(String(instance.statement)).not.toContain('{0}');
		}
	});

	it('b: 1/(a-2), a tiré dans 1..3 : jamais un dénominateur qui vaut 0', () => {
		const t = template('$x={{b}}$ [_]', [
			{ name: 'a', expression: '1..3' },
			{ name: 'b', expression: '1/({{a}}-2)' }
		]);
		for (const instance of generateAll(t)) {
			expect(String(instance.statement)).not.toMatch(/2 ?- ?2/);
		}
	});

	it('1/0 écrit par l’auteur, sans variable : affiché tel quel, pas d’échec', () => {
		const t = template('$x={{b}}$ [_]', [{ name: 'b', expression: '1/0' }]);
		expect(String(generateAll(t)[0].statement)).toContain('\\dfrac{1}{0}');
	});
});
