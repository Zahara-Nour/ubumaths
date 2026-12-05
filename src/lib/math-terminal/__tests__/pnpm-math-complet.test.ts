/**
 * `pnpm math` complet (registre-reference, étape D, PR D1) : une ligne passe par
 * LA conduite de l'Atelier (`runInput`, `atelier/calcul.ts`), sans écran.
 * Chaque enchaînement est joué des deux côtés : la réponse de l'Atelier fait foi,
 * mot pour mot (D-N1 à D-N7 de la phase 0, journal du chantier).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '#lib/atelier/calcul.ts';
import { createSession, runLine, type TerminalSession } from '../session';

// =============================================================================
// Constantes
// =============================================================================

const SESSION_WORDS = /^\.(?:objets|supprimer|renommer)\b/;

// =============================================================================
// Functions
// =============================================================================

/** Ce que l'Atelier écrit d'une ligne de calcul ou d'un refus ; `null` pour le reste. */
function atelierText(session: CalcSession, line: string): string | null {
	const result = runInput(session, line);
	const note = result.kind !== 'vide' && result.note !== undefined ? `\n${result.note}` : '';
	if (result.kind === 'calcul' || result.kind === 'commande') return result.output + note;
	if (result.kind === 'refus') return result.message + note;
	return null;
}

/**
 * Jouer les lignes dans l'Atelier et dans `pnpm math` ; rend les textes de
 * `pnpm math`, après avoir vérifié que chaque calcul ou refus est celui de l'Atelier.
 */
function play(...lines: string[]): { texts: string[]; session: TerminalSession } {
	const atelier: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	const session = createSession();
	const texts = lines.map((line) => {
		// Les mots de la session (`.objets`, `.supprimer`) : l'Atelier a ses boutons
		const expected = SESSION_WORDS.test(line) ? null : atelierText(atelier, line);
		const text = runLine(session, line).text;
		if (expected !== null) expect(text, line).toBe(expected);
		return text;
	});
	return { texts, session };
}

/** Le texte de la dernière ligne jouée. */
function last(...lines: string[]): string {
	return play(...lines).texts.at(-1) ?? '';
}

// =============================================================================
// Tests
// =============================================================================

describe('D-N1 — suites récurrentes', () => {
	it('`u(n+1) = 2u(n)`, `u(0) = 3` : u(5) vaut 96', () => {
		const { texts, session } = play('u(n+1) = 2u(n)', 'u(0) = 3', 'u(5)');
		expect(texts).toEqual(['u(n+1) = 2u(n) avec u(0) = 0', 'u(n+1) = 2u(n) avec u(0) = 3', '96']);
		expect(session.memory.get('u')).toMatchObject({ kind: 'sequence', mode: 'recurrence' });
	});

	it('l’écriture du cours : `u_{n+1} = 0,5u_n + 3`, `u_0 = 4`, `u_3`', () => {
		const { texts, session } = play('u_{n+1} = 0,5u_n + 3', 'u_0 = 4', 'u_3');
		expect(texts[2]).toBe('5,75');
		expect(session.memory.get('u_0')).toBeUndefined();
	});

	it('le premier terme dans la ligne (`avec u(0) = 1`)', () => {
		expect(last('u(n+1) = u(n) + 2 avec u(0) = 1', 'u(3)')).toBe('7');
	});

	it('`.variations u` d’une récurrence : le refus de l’Atelier', () => {
		expect(last('u(n+1) = u(n) + 2 avec u(0) = 1', '.variations u')).toContain(
			'est une suite récurrente'
		);
	});
});

describe('D-N2 — « sur » et morceaux', () => {
	it('`f(x) = x^2 sur [0;5]` : f(2), puis f(7) refusé', () => {
		const { texts } = play('f(x) = x^2 sur [0;5]', 'f(2)', 'f(7)');
		expect(texts[0]).toBe('f(x) = x^2 sur [0 ; 5]');
		expect(texts.slice(1)).toEqual([
			'4',
			"7 n'est pas dans l'ensemble de définition de f, [0 ; 5]."
		]);
	});

	it('la réciproque d’une fonction restreinte', () => {
		expect(last('f(x) = x^2 sur [0;+∞[', '.réciproque f')).toBe(
			'f⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞['
		);
	});

	it('une fonction par morceaux', () => {
		const { texts } = play('f(x) = x pour x < 0 ; x^2 pour x >= 0', 'f(-2)', 'f(3)');
		expect(texts.slice(1)).toEqual(['-2', '9']);
	});
});

describe('D-N3 — la figure', () => {
	it('points, longueur, aire', () => {
		const { texts, session } = play('A = (0;0)', 'B = (4;0)', 'C = (4;3)', 'AC', 'aire(A, B, C)');
		expect(texts.slice(3)).toEqual(['5', '6']);
		expect(session.memory.get('A')).toMatchObject({ kind: 'point', status: 'ok' });
	});

	it('une construction nommée, puis le point tapé seul', () => {
		const { texts, session } = play('A = (0;0)', 'B = (4;3)', 'I = milieu(A, B)', 'I');
		expect(texts[3]).toBe('I(2 ; 3/2)');
		expect(session.memory.get('I')).toMatchObject({ kind: 'point', status: 'ok' });
	});

	it('une droite par deux points', () => {
		const { session } = play('A = (0;0)', 'B = (4;3)', 'd = (AB)');
		expect(session.memory.get('d')).toMatchObject({ kind: 'curve', status: 'ok' });
	});

	it('une courbe d’équation', () => {
		expect(last('d : y = 3x - 2', 'd')).toBe('d : y = 3x - 2');
	});

	it('une mesure nommée suit ses points', () => {
		expect(last('A = (0;0)', 'C = (4;3)', 's = AC', 'A = (1;3)', 's')).toBe('3');
	});
});

describe('D-N4 — listes', () => {
	it('`.stats L` et une liste prise dans un calcul', () => {
		const { texts, session } = play('L = 1 ; 2 ; 3 ; 4', '.stats L', '2L');
		expect(session.memory.get('L')).toMatchObject({ kind: 'list' });
		expect(texts[1]).toContain('Moyenne = 2,5');
		expect(texts[2]).toBe('L est une liste : utilise .stats L');
	});
});

describe('D-N5 — grandeurs', () => {
	it('`d = 5 km`, puis d', () => {
		expect(last('d = 5 km', 'd')).toBe('5 km');
	});

	it('`3 km` tapé seul', () => {
		expect(last('3 km')).toBe('3 km');
	});

	it('`3 km en m` et `3[km] en m`', () => {
		expect(last('3 km en m')).toBe('3 km = 3000 m');
		expect(last('3[km] en m')).toBe('3 km = 3000 m');
	});

	it('`2 h 30 min` puis `.convertir min`', () => {
		expect(last('2 h 30 min', '.convertir min')).toBe('2 h 30 min = 150 min');
	});
});

describe('D-N6 — garde-fous de lecture', () => {
	it('`ln x` et `(1 ; 2)` : la phrase exacte', () => {
		expect(last('ln x')).toBe('« ln x » : écris ln(x) avec des parenthèses.');
		expect(last('(1 ; 2)')).toBe('Pour définir un point, nomme-le : A = (1 ; 2).');
	});

	it.each(['ln x', 'mediane(L)', '(1 ; 2)', 'A(1 ; 2)', 'milieu(A, B)'])(
		'%s : la phrase de l’Atelier',
		(line) => {
			const text = last(line);
			expect(text).not.toMatch(/variables|Il manque « \) »|Fonction inconnue/);
		}
	);
});

describe('D-N7 — `.objets` et `.supprimer`', () => {
	it('les nouveaux genres, avec leur ligne', () => {
		const objects = last('A = (0;0)', 'L = 1 ; 2 ; 3 ; 4', 'd : y = 3x - 2', '.objets');
		// Un point donné par ses coordonnées s'écrit comme sa réponse (PR D2)
		expect(objects.split('\n')).toEqual(['A(0 ; 0)', 'L = 1 ; 2 ; 3 ; 4', 'd : y = 3x - 2']);
	});

	it('`.supprimer A` emporte ce qui en dépend', () => {
		expect(last('A = (0;0)', 'C = (4;3)', 's = AC', '.supprimer A')).toBe(
			'« A » supprimé, avec ce qui en dépendait : s.'
		);
	});
});

describe('plus aucun « pas encore »', () => {
	it.each([
		'u(n+1) = 2u(n)',
		'f(x) = x^2 sur [0;5]',
		'f(x) = x pour x < 0 ; x^2 pour x >= 0',
		'A = (0;0)',
		'd : y = 3x - 2',
		'L = 1 ; 2 ; 3 ; 4',
		'd = 5 km'
	])('%s', (line) => {
		expect(last(line)).not.toContain('pas encore');
	});
});
