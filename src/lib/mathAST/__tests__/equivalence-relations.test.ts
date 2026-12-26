/**
 * Deux équations (ou inéquations) écrites différemment : `y=x+1` contre `y=1+x`.
 *
 * Mesuré sur `main` à `112827ef4` : la relation était un nœud OPAQUE pour la
 * normalisation, comparé par son empreinte d'arbre. Toute écriture différente
 * d'un membre — l'ordre des termes compris — rendait faux, et une réponse
 * juste était comptée fausse (`y=1+x` pour l'attendu `y=x+1`).
 *
 * ## Ce que « équivalent » veut dire pour une relation (décision du 2026-10-02)
 *
 * Même relation, membres équivalents un à un, éventuellement ÉCHANGÉS
 * (`y=x+1 ≡ x+1=y`, `x<2 ≡ 2>x`). Rien de plus : une équation multipliée par
 * une constante (`2y=2x+2`) ou réarrangée (`y-x=1`) a les mêmes solutions mais
 * n'est pas la même ÉCRITURE de la droite ; l'accepter est un choix de
 * correction, pas une équivalence d'expressions.
 */

import { describe, it, expect } from 'vitest';
import { areEquivalent } from '../equivalence';
import { parseLatex } from '../parser';

const eq = (a: string, b: string) => areEquivalent(parseLatex(a), parseLatex(b));

describe('relations : membres équivalents un à un', () => {
	it.each([
		['y=x+1', 'y=1+x'],
		['y=2x-3', 'y=-3+2x'],
		['2x+1=5', '1+2x=5'],
		['y=x+1', 'x+1=y'],
		['y=2(x+1)', 'y=2x+2'],
		['x<2', '2>x'],
		['x\\leq 2', '2\\geq x'],
		['x+1\\neq 0', '0\\neq 1+x']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
		expect(eq(b, a)).toBe(true);
	});

	it.each([
		['y=x+1', 'y=x+2'],
		['y=x+1', 'x=y+1'],
		// Mêmes solutions, mais pas la même écriture (décision ci-dessus)
		['2y=2x+2', 'y=x+1'],
		['y-x=1', 'y=x+1'],
		['x<2', '2<x'],
		['x<2', 'x\\leq 2'],
		['x<2', 'x=2'],
		['y=x+1', 'x+1']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
		expect(eq(b, a)).toBe(false);
	});
});

/**
 * Encadrement écrit à l'envers (outils-manquants n° 81, phase 0 validée par David le
 * 2026-12-01) : `3 ⩾ x > −2` se lit de droite à gauche comme `−2 < x ⩽ 3`. La chaîne
 * entière est retournée, chaque signe miroir : membres et signes comparés un à un.
 */
describe('encadrements : la même chaîne lue de droite à gauche', () => {
	it.each([
		['-2<x\\leqslant 3', '3\\geqslant x>-2'],
		['-2<x<3', '3>x>-2'],
		['1\\leq x\\leq 4', '4\\geq x\\geq 1'],
		['0<x+1<2', '2>1+x>0'],
		['-2<x\\leqslant 3', '-2<x\\leqslant 3']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
		expect(eq(b, a)).toBe(true);
	});

	it.each([
		// Borne comprise devenue exclue
		['-2<x\\leqslant 3', '3>x>-2'],
		// Signes qui ne vont pas dans le bon sens : aucun x ne convient
		['-2<x\\leqslant 3', '3\\leqslant x<-2'],
		// Ordre des membres gardé, signes retournés : pas la même chaîne
		['-2<x\\leqslant 3', '-2>x\\geqslant 3'],
		// Un seul maillon retourné au milieu de la chaîne
		['-2<x\\leqslant 3', 'x>-2\\leqslant 3'],
		['-2<x<3', 'x<3']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
		expect(eq(b, a)).toBe(false);
	});
});

/**
 * Chaînes qui ne sont pas des encadrements (revue de l'outil 81) : comparées maillon par
 * maillon comme avant, chaque maillon pouvant être échangé ; jamais lues à plat.
 */
describe('chaînes d’égalités ou d’implications : chaque maillon peut être échangé', () => {
	it.each([
		['x=2\\implies y=3', '2=x\\implies y=3'],
		['x>2\\implies x^2>4', '2<x\\implies x^2>4'],
		['x=2\\iff y=3', '2=x\\iff y=3'],
		['a=b=c', 'b=a=c']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
		expect(eq(b, a)).toBe(true);
	});
});
