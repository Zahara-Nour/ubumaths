/**
 * Comparaison de deux valeurs Python codées, en JS (L230).
 *
 * Les cas générés d'une « solution de référence » peuvent rendre n'importe
 * quelle valeur Python (tuple, ensemble, clés entières, grand entier) que le
 * JSON ordinaire déformerait. `CODER_PY` (`validation-core/runners.ts`) code
 * chaque valeur en liste `[étiquette, …]` ; ce module compare deux codes comme
 * l'ancienne `_chiphre_compare` Python :
 *   - liste ou tuple : même longueur, éléments un à un ;
 *   - dict : mêmes clés, valeurs comparées ;
 *   - nombre ↔ nombre (booléens exclus) : écart ≤ max(eps_abs, eps_rel × max(|a|, |b|)) ;
 *   - le reste : `==` de Python (`True == 1`, ensembles sans ordre).
 *
 * Le code du résultat de l'élève n'est pas sûr : mal formé, il ne correspond à rien.
 *
 * Aucune dépendance à Pyodide : testable seule.
 *
 * @module shared/python/validation/coded-value-compare
 */

import type { UnitTestTolerance } from './unit-test-compare.ts';

// =============================================================================
// Functions
// =============================================================================

/** Contenu d'un code `[étiquette, contenu]`, qui doit être une liste. */
function items(coded: unknown[]): unknown[] {
	if (!Array.isArray(coded[1])) throw new Error('Code mal formé');
	return coded[1];
}

function asCoded(value: unknown): unknown[] {
	if (!Array.isArray(value) || typeof value[0] !== 'string') throw new Error('Code mal formé');
	return value;
}

/** `repr` d'un flottant Python → nombre JS (`inf`, `-inf`, `nan` compris). */
function parseFloatRepr(repr: unknown): number {
	if (repr === 'inf') return Infinity;
	if (repr === '-inf') return -Infinity;
	return Number(repr);
}

/** Clé de nombre commune à `1`, `1.0` et `True`, égaux en Python. */
function floatKey(value: number): string {
	return Number.isInteger(value) ? `n:${BigInt(value)}` : `n:${value}`;
}

/** Deux valeurs égales au sens de Python ont la même clé (ensembles, clés de dict). */
function equalityKey(value: unknown): string {
	const coded = asCoded(value);
	switch (coded[0]) {
		case 'b':
			return coded[1] === true ? 'n:1' : 'n:0';
		case 'i':
			return `n:${BigInt(String(coded[1]))}`;
		case 'f':
			return floatKey(parseFloatRepr(coded[1]));
		case 'c': {
			const re = parseFloatRepr(coded[1]);
			const im = parseFloatRepr(coded[2]);
			return im === 0 ? floatKey(re) : `c:${re}:${im}`;
		}
		case 'l':
		case 'a':
			return JSON.stringify([coded[0], ...items(coded).map(equalityKey)]);
		case 'e':
			return JSON.stringify(['e', ...items(coded).map(equalityKey).sort()]);
		case 'd':
			return JSON.stringify([
				'd',
				...[...dictByKey(coded)].map(([key, v]) => JSON.stringify([key, equalityKey(v)])).sort()
			]);
		default:
			return JSON.stringify(coded);
	}
}

/** Valeurs d'un dict codé, rangées par clé. */
function dictByKey(coded: unknown[]): Map<string, unknown> {
	return new Map(
		items(coded).map((entry) => {
			if (!Array.isArray(entry)) throw new Error('Code mal formé');
			return [equalityKey(entry[0]), entry[1]];
		})
	);
}

function numbersMatch(a: unknown[], b: unknown[], epsAbs: number, epsRel: number): boolean {
	const toNumber = (c: unknown[]) => (c[0] === 'i' ? Number(c[1]) : parseFloatRepr(c[1]));
	const x = toNumber(a);
	const y = toNumber(b);
	// Deux entiers : écart exact, même au-delà de 2^53 (factorielles)
	let diff = Math.abs(x - y);
	if (a[0] === 'i' && b[0] === 'i') {
		const exact = BigInt(String(a[1])) - BigInt(String(b[1]));
		if (exact === 0n) return true;
		diff = Math.abs(Number(exact));
	}
	const threshold = Math.max(epsAbs, epsRel * Math.max(Math.abs(x), Math.abs(y)));
	// Entier trop grand pour un flottant : jamais « presque égal »
	if (!Number.isFinite(diff) || !Number.isFinite(threshold)) return false;
	return diff <= threshold;
}

function match(actual: unknown, expected: unknown, epsAbs: number, epsRel: number): boolean {
	const a = asCoded(actual);
	const b = asCoded(expected);
	const both = (tags: string) => tags.includes(String(a[0])) && tags.includes(String(b[0]));

	if (both('l') || both('a')) {
		const xs = items(a);
		const ys = items(b);
		return xs.length === ys.length && xs.every((x, i) => match(x, ys[i], epsAbs, epsRel));
	}
	if (both('d')) {
		const xs = dictByKey(a);
		const ys = dictByKey(b);
		return (
			xs.size === ys.size &&
			[...xs].every(([key, x]) => ys.has(key) && match(x, ys.get(key), epsAbs, epsRel))
		);
	}
	if (both('if')) return numbersMatch(a, b, epsAbs, epsRel);
	return equalityKey(a) === equalityKey(b);
}

/** `actual` (résultat de l'élève) correspond-il à `expected` (solution du prof) ? */
export function codedValuesMatch(
	actual: unknown,
	expected: unknown,
	tolerance: UnitTestTolerance = {}
): boolean {
	try {
		return match(actual, expected, tolerance.eps_abs ?? 0, tolerance.eps_rel ?? 0);
	} catch {
		return false;
	}
}
