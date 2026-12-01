/**
 * Case « résolution » étendue (outil 89) : inéquation résolue ligne par ligne
 * (dernière ligne `x ⩽ k`) et produit nul (dernière ligne `x = a ou x = b`).
 * Comportements validés par David le 2026-12-01 (journal
 * `docs/wip/outil-resolution-lignes-progress.md`, phase 0, les 4 recommandations).
 */
import { describe, expect, it } from 'vitest';
import {
	formatResolutionAnswer,
	judgeResolutionAnswer,
	readExpectedResolution
} from '../resolution-answer.ts';

const INEQUATION = { equation: '-2x+1\\ge 7' };
const PRODUIT = { equation: '(x-1)(x+2)=0' };

function judge(lines: string[], fields: Parameters<typeof judgeResolutionAnswer>[1]) {
	return judgeResolutionAnswer(formatResolutionAnswer(lines), fields);
}

describe('inéquation : −2x + 1 ⩾ 7', () => {
	it('−2x ⩾ 6, puis x ⩽ −3 : juste, valeur finale −3', () => {
		const verdict = judge(['-2x\\ge 6', 'x\\le -3'], INEQUATION);
		expect(verdict.status).toBe('correct');
		expect(verdict.lines).toEqual(['ok', 'ok']);
		expect(verdict.finalValues).toEqual(['-3']);
	});

	it('x ⩽ −3 seul : juste (minLines par défaut 1)', () => {
		expect(judge(['x\\le -3'], INEQUATION).status).toBe('correct');
	});

	it('écritures ⩽ de MathLive (\\leqslant) et ⩾ acceptées', () => {
		expect(judge(['-2x\\geqslant 6', 'x\\leqslant -3'], INEQUATION).status).toBe('correct');
	});

	it('minLines 2 : x ⩽ −3 seul est faux', () => {
		expect(judge(['x\\le -3'], { ...INEQUATION, minLines: 2 }).status).toBe('incorrect');
	});

	it('sens oublié en divisant par −2 : faux, message précis sur la ligne', () => {
		const verdict = judge(['-2x\\ge 6', 'x\\ge -3'], INEQUATION);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.lines).toEqual(['ok', 'not-equivalent']);
		expect(verdict.feedback).toBe(
			'Ligne 2 : en multipliant ou en divisant par un nombre négatif, on change le sens.'
		);
	});

	it('inégalité stricte au lieu de large : pas les mêmes solutions, message général', () => {
		const verdict = judge(['-2x\\ge 6', 'x<-3'], INEQUATION);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBe("La ligne 2 n'a pas les mêmes solutions que la précédente.");
	});

	it('une égalité au milieu d’une inéquation : pas les mêmes solutions', () => {
		expect(judge(['-2x=6', 'x\\le -3'], INEQUATION).status).toBe('incorrect');
	});

	it('conclusion à l’envers, −3 ⩾ x : faux, « écris x à gauche »', () => {
		const verdict = judge(['-2x\\ge 6', '-3\\ge x'], INEQUATION);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.lines).toEqual(['ok', 'ok']);
		expect(verdict.feedback).toBe('Écris x à gauche : x ⩽ …');
	});

	it('pas de conclusion (−2x ⩾ 6 seul) : « termine par x ⩽ … »', () => {
		const verdict = judge(['-2x\\ge 6'], INEQUATION);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBe('Termine ta résolution par « x ⩽ … » ou « x ⩾ … ».');
	});

	it('strictes : 3x − 1 < 5 → 3x < 6 → x < 2', () => {
		expect(judge(['3x<6', 'x<2'], { equation: '3x-1<5' }).status).toBe('correct');
	});

	it('parenthèses (2-280) : 2(x + 1) > 3x − 4 → −x > −6 → x < 6', () => {
		expect(judge(['2x+2>3x-4', '-x>-6', 'x<6'], { equation: '2(x+1)>3x-4' }).status).toBe(
			'correct'
		);
	});

	it('valeur finale fractionnaire : 3x ⩽ 2 → x ⩽ 2/3', () => {
		const verdict = judge(['x\\le\\frac{2}{3}'], { equation: '3x\\le 2' });
		expect(verdict.status).toBe('correct');
		expect(verdict.finalValues).toEqual(['\\frac{2}{3}']);
	});
});

describe('produit nul : (x − 1)(x + 2) = 0', () => {
	it('x − 1 = 0 ou x + 2 = 0, puis x = 1 ou x = −2 : juste', () => {
		const verdict = judge(['x-1=0\\text{ ou }x+2=0', 'x=1\\text{ ou }x=-2'], PRODUIT);
		expect(verdict.status).toBe('correct');
		expect(verdict.lines).toEqual(['ok', 'ok']);
		expect(verdict.finalValues).toEqual(['1', '-2']);
	});

	it('solutions dans l’autre ordre : juste', () => {
		expect(judge(['x=-2\\text{ ou }x=1'], PRODUIT).status).toBe('correct');
	});

	it('« ou » tapé au clavier (lettres o u, sans espace) : juste', () => {
		expect(judge(['x-1=0oux+2=0', 'x=1oux=-2'], PRODUIT).status).toBe('correct');
	});

	it('« ou » écrit \\text{ou}, \\mathrm{ou} : juste', () => {
		expect(judge(['x=1\\text{ou}x=-2'], PRODUIT).status).toBe('correct');
		expect(judge(['x=1\\mathrm{ou}x=-2'], PRODUIT).status).toBe('correct');
	});

	it('une seule solution, x = 1 : faux, pas les mêmes solutions', () => {
		const verdict = judge(['x-1=0\\text{ ou }x+2=0', 'x=1'], PRODUIT);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.lines).toEqual(['ok', 'not-equivalent']);
	});

	it('« et » au lieu de « ou » : faux, message « écris ou »', () => {
		const verdict = judge(['x=1\\text{ et }x=-2'], PRODUIT);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.lines).toEqual(['unreadable']);
		expect(verdict.feedback).toBe('Ligne 1 : écris « ou » entre les solutions.');
	});

	it('conclusion avec une étape restée, x = 1 ou x + 2 = 0 : « termine par x = … »', () => {
		const verdict = judge(['x=1\\text{ ou }x+2=0'], PRODUIT);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBe('Termine ta résolution par « x = … ».');
	});

	it('« ou » vide d’un côté : illisible', () => {
		expect(judge(['x=1\\text{ ou }'], PRODUIT).lines).toEqual(['unreadable']);
	});

	it('se ramener au produit nul (2-267) : x² = 3x → x(x − 3) = 0 → x = 0 ou x = 3', () => {
		expect(
			judge(['x^2-3x=0', 'x(x-3)=0', 'x=0\\text{ ou }x=3'], { equation: 'x^2=3x' }).status
		).toBe('correct');
	});
});

describe('racine double : (x − 3)² = 0', () => {
	it('x = 3 seul : juste', () => {
		expect(judge(['x=3'], { equation: '(x-3)^2=0' }).status).toBe('correct');
	});

	it('x = 3 ou x = 3 : juste', () => {
		expect(judge(['x=3\\text{ ou }x=3'], { equation: '(x-3)^2=0' }).status).toBe('correct');
	});
});

describe('équations du premier degré : rien ne change', () => {
	it('3x − 5 = 7 → 3x = 12 → x = 4, valeur finale 4', () => {
		const verdict = judge(['3x=12', 'x=4'], { equation: '3x-5=7' });
		expect(verdict.status).toBe('correct');
		expect(verdict.finalValues).toEqual(['4']);
	});

	it('conclusion à l’envers 4 = x : toujours refusée par « termine par x = … »', () => {
		expect(judge(['4=x'], { equation: '3x-5=7' }).feedback).toBe(
			'Termine ta résolution par « x = … ».'
		);
	});
});

describe('attendue vérifiée par le lanceur de specs', () => {
	it.each([
		['x\\le -3', INEQUATION],
		['x=1\\text{ ou }x=-2', PRODUIT]
	] as const)('%s : lue', (expected, fields) => {
		expect(readExpectedResolution(expected, fields)).toEqual({ ok: true });
	});

	it('x ⩾ −3 pour −2x + 1 ⩾ 7 : refusée', () => {
		expect(readExpectedResolution('x\\ge -3', INEQUATION).ok).toBe(false);
	});
});

describe('revue : messages et gardes', () => {
	it('sens changé à tort en divisant par 2 : message général, pas « nombre négatif »', () => {
		const verdict = judge(['2x>6', 'x<3'], { equation: '2x+1>7' });
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toBe("La ligne 2 n'a pas les mêmes solutions que la précédente.");
	});

	it('ligne illisible dans une inéquation : « écris une inéquation »', () => {
		expect(judge(['x\\ne 5'], INEQUATION).feedback).toBe(
			'Je ne peux pas lire la ligne 1 : écris une inéquation en x.'
		);
	});

	it('plus de 4 morceaux « ou » : illisible', () => {
		const line = ['x=1', 'x=-2', 'x=1', 'x=-2', 'x=1'].join('\\text{ ou }');
		expect(judge([line], PRODUIT).lines).toEqual(['unreadable']);
	});
});
