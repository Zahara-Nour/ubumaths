/**
 * Comparaison des tests unitaires d'exercice Python (`unit_test`), en JS.
 *
 * Portage fidèle de l'ancienne `_chiphre_compare` Python. Elle vit en JS pour
 * que la valeur attendue d'un test caché n'entre JAMAIS dans l'interpréteur
 * de l'élève (L209) : en Python, l'élève pouvait remplacer d'avance `json`,
 * `isinstance`, `abs`… et recevoir la valeur attendue pendant la comparaison.
 *
 * Règles (celles de Python) :
 *   - liste ↔ liste (les tuples arrivent en listes, par JSON) : même longueur,
 *     éléments comparés un à un ;
 *   - dict ↔ dict : mêmes clés, valeurs comparées ;
 *   - nombre ↔ nombre (booléens exclus) : écart ≤ max(eps_abs, eps_rel × max(|a|, |b|)) ;
 *     sans tolérance, égalité exacte ;
 *   - le reste : `==` de Python, où `True == 1` et `False == 0`.
 *
 * Aucune dépendance à Pyodide : testable seule.
 *
 * @module shared/python/validation/unit-test-compare
 */

// =============================================================================
// Types
// =============================================================================

export type UnitTestTolerance = { eps_abs?: number; eps_rel?: number };

// =============================================================================
// Functions
// =============================================================================

function isPlainObject(v: unknown): v is Record<string, unknown> {
	return typeof v === 'object' && v !== null && !Array.isArray(v);
}

/** `==` de Python sur des valeurs JSON scalaires (bool et nombre mêlés compris). */
function pythonScalarEquals(a: unknown, b: unknown): boolean {
	if (typeof a === 'boolean' && typeof b === 'number') return Number(a) === b;
	if (typeof a === 'number' && typeof b === 'boolean') return a === Number(b);
	return a === b;
}

/** `actual` (résultat de l'élève) correspond-il à `expected` (valeur du prof) ? */
export function unitTestValuesMatch(
	actual: unknown,
	expected: unknown,
	tolerance: UnitTestTolerance = {}
): boolean {
	const epsAbs = tolerance.eps_abs ?? 0;
	const epsRel = tolerance.eps_rel ?? 0;

	if (Array.isArray(actual) && Array.isArray(expected)) {
		if (actual.length !== expected.length) return false;
		return actual.every((x, i) => unitTestValuesMatch(x, expected[i], tolerance));
	}
	if (isPlainObject(actual) && isPlainObject(expected)) {
		const keysA = Object.keys(actual);
		const keysE = new Set(Object.keys(expected));
		if (keysA.length !== keysE.size || !keysA.every((k) => keysE.has(k))) return false;
		return keysA.every((k) => unitTestValuesMatch(actual[k], expected[k], tolerance));
	}
	if (typeof actual === 'number' && typeof expected === 'number') {
		const diff = Math.abs(actual - expected);
		const threshold = Math.max(epsAbs, epsRel * Math.max(Math.abs(actual), Math.abs(expected)));
		return diff <= threshold;
	}
	return pythonScalarEquals(actual, expected);
}
