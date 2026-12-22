/**
 * Lot d'écarts `atelier-saisie` : V136, V179, V180, V181, V183, V184, V185, V186,
 * V211 (phase 0 validée par David le 2026-12-04, journal
 * `docs/wip/ecarts-atelier-saisie-progress.md`). V182 : `listes-dans-le-contexte.test.ts`.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of setup) runInput(s, line);
	return s;
}

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function answer(s: CalcSession, line: string): string {
	const result = runInput(s, line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

describe('V136 — une équation en degrés se résout en degrés', () => {
	it('sin(x) = 2sin(10°) dans [0;360] : deux valeurs approchées en degrés', () => {
		// Le texte écrit l'unité entre crochets, comme `S = {20[°] ; 340[°]}` (V129)
		const text = answer(atelier(), '.résoudre sin(x) = 2sin(10°) dans [0;360]');
		expect(text).toBe('S ≈ {20,3[°] ; 159,7[°]}');
	});
});

describe('V179 — une image hors de l’ensemble choisi est refusée, quelle que soit l’écriture', () => {
	const REFUS = "REFUS: -1 n'est pas dans l'ensemble de définition de f, [0 ; +∞[.";
	it.each(['f(-1)', 'f\\left(-1\\right)', 'f((-1))'])('%s', (line) => {
		expect(answer(atelier(['f(x) = x^2 sur [0;+∞[']), line)).toBe(REFUS);
	});
	it('f(sqrt(9)) sur [0;2] : 3 est refusé', () => {
		expect(answer(atelier(['f(x) = x^2 sur [0;2]']), 'f(sqrt(9))')).toMatch(
			/^REFUS: .*n'est pas dans l'ensemble de définition de f/
		);
	});
	it('une image dans l’ensemble reste calculée', () => {
		expect(answer(atelier(['f(x) = x^2 sur [0;+∞[']), 'f\\left(2\\right)')).toBe('4');
	});
});

describe('V180 — .domaine d’une fonction qui cite une fonction par morceaux', () => {
	it('refus clair', () => {
		const s = atelier(['g(x) = x+1 pour x≠1 ; 5 pour x=1', 'k(x) = g(x) + 1']);
		expect(answer(s, '.domaine k')).toBe(
			'REFUS: .domaine ne sait pas encore lire une fonction qui cite une fonction par morceaux.'
		);
	});
});

describe('V181 — une liste de très petits ou très grands nombres', () => {
	it('L = 1e-7 ; 2 ; 3 : le minimum est 1e-7', () => {
		const text = answer(atelier(['L = 1e-7 ; 2 ; 3']), '.stats L');
		expect(text).toContain('Effectif : 3');
		expect(text).not.toContain('−4,28');
		// Affiché au centième, comme toute réponse de .stats ; la moyenne dit la valeur juste
		expect(text).toContain('Minimum ≈ 0\n');
		expect(text).toContain('Moyenne ≈ 1,67\n');
	});
	// Revue : un nombre qui ne s'écrit pas en 15 chiffres est refusé, jamais changé en 0
	it.each([
		['L = 1e21 ; 2 ; 3', '.stats L', '.stats'],
		['L = 1e-20 ; 2 ; 3', '.stats L', '.stats'],
		['L = -1e-20 ; 1e-20 ; 3', '.stats L', '.stats']
	])('%s : %s refusée', (definition, line, command) => {
		expect(answer(atelier([definition]), line)).toBe(
			`REFUS: L contient un nombre trop grand ou trop petit pour ${command} (15 chiffres au plus).`
		);
	});
	it('M = 1e21 ; 2 ; 4 : .ajustement L : M refusée en nommant M', () => {
		const s = atelier(['L = 1 ; 2 ; 3', 'M = 1e21 ; 2 ; 4']);
		expect(answer(s, '.ajustement L : M')).toBe(
			'REFUS: M contient un nombre trop grand ou trop petit pour .ajustement (15 chiffres au plus).'
		);
	});
	it('.ajustement L : M avec 1/3', () => {
		const s = atelier(['L = 1/3 ; 2 ; 3', 'M = 1 ; 2 ; 4']);
		expect(answer(s, '.ajustement L : M')).toContain('Ajustement affine (n = 3)');
	});
});

describe('V183 — A(1;2) dans le champ de maths : la phrase du point', () => {
	it('A\\left(1;2\\right)', () => {
		expect(answer(atelier(), 'A\\left(1;2\\right)')).toBe(
			'REFUS: Pour définir un point, écris A = (1 ; 2).'
		);
	});
});

describe('V184 — une commande de calcul refuse un angle ajouté à un nombre', () => {
	it('.simplifier 90° + 1', () => {
		expect(answer(atelier(), '.simplifier 90° + 1')).toBe(
			'REFUS: On ne peut pas ajouter un angle et un nombre sans unité.'
		);
	});
	it('.latex 90° + 1 : une commande d’écriture montre ce qui est tapé', () => {
		expect(answer(atelier(), '.latex 90° + 1')).not.toMatch(/^REFUS/);
	});
	it('.simplifier 90° + 10° reste calculé', () => {
		expect(answer(atelier(), '.simplifier 90° + 10°')).not.toMatch(/^REFUS/);
	});
});

describe('V185 — k parmi n', () => {
	it('3 parmi 10 = 120', () => {
		expect(answer(atelier(), '3 parmi 10')).toBe('120');
	});
	it('3 parmi 1 000 : les milliers se lisent (V353)', () => {
		expect(answer(atelier(), '3 parmi 1 000')).toBe(answer(atelier(), '3 parmi 1000'));
		expect(answer(atelier(), '3 parmi 1 000')).toBe('166\u202f167\u202f000');
	});
	// Revue : seulement deux entiers seuls, sinon un refus qui dit quoi écrire
	it.each(['3 parmi 10^2', '2 parmi 2n', '3 parmi 1 00', '2^3 parmi 10', 'x_3 parmi 10'])(
		'%s : refusé',
		(line) => {
			expect(answer(atelier(), line)).toBe(
				'REFUS: Écris « k parmi n » avec deux entiers, par exemple 3 parmi 10.'
			);
		}
	);
	it('3 parmi 10 + 1 = 121', () => {
		expect(answer(atelier(), '3 parmi 10 + 1')).toBe('121');
	});
	it('C(3 ; 10) : pas de combinaison proposée (10 parmi 3 vaudrait 0)', () => {
		expect(answer(atelier(), 'C(3 ; 10)')).toBe(
			'REFUS: Pour définir un point, écris C = (3 ; 10).'
		);
	});
	it('C(10 ; 3) : la phrase du point dit aussi comment écrire une combinaison', () => {
		const text = answer(atelier(), 'C(10 ; 3)');
		expect(text).toContain('Pour définir un point, écris C = (10 ; 3)');
		expect(text).toContain('pour une combinaison, écris 3 parmi 10');
	});
});

describe('V186 — un effectif est un nombre entier', () => {
	it('.stats 1 ; 2 : 1,5 ; 3 est refusée', () => {
		expect(answer(atelier(), '.stats 1 ; 2 : 1,5 ; 3')).toBe(
			"REFUS: Un effectif est un nombre entier : 1,5 n'en est pas un."
		);
	});
	it('un effectif calculé (1/3) est cité par son rang', () => {
		expect(answer(atelier(), '.stats 1 ; 2 : 1/3 ; 1')).toBe(
			"REFUS: Un effectif est un nombre entier : l'effectif n° 1 n'en est pas un."
		);
	});
	it('des effectifs entiers passent', () => {
		expect(answer(atelier(), '.stats 1 ; 2 : 1 ; 3')).toContain('Effectif : 4');
	});
});

describe('V211 — produit sans signe entre deux puissances d’exposant n', () => {
	it('u(n) = (-1)^n 2^n se lit comme avec « * »', () => {
		expect(answer(atelier(['u(n) = (-1)^n * 2^n']), 'u(3)')).toBe('-8');
		expect(answer(atelier(['u(n) = (-1)^n 2^n']), 'u(3)')).toBe('-8');
	});
});
