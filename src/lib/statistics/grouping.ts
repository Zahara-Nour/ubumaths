/**
 * Statistiques — regrouper une liste brute en classes
 *
 * Chantier lois-post-bac, PR L3b (phase 0 du lot 3 § 3, D6, D8) : des classes
 * de largeur fixe (`pas 5`, première classe au multiple du pas au-dessous du
 * minimum, ou à un début écrit `de 0`), ou des bornes écrites (classes
 * inégales). Une valeur sur une borne va dans la classe qui COMMENCE là
 * (`[a ; b[`, comme le bloc ```histogramme) ; la dernière classe est fermée
 * quand le maximum tombe sur sa borne droite.
 *
 * Le dessin et les indicateurs d'une série en classes restent ceux de
 * `classes.ts` : ce module ne fait que compter.
 *
 * ⚠️ Aucun import `#lib` : voir `statistics/describe`.
 *
 * @module statistics/grouping
 */

import { failure, formatForMessage, success, type Outcome } from './outcome';
import type { StatClass } from './classes';

// =============================================================================
// Types
// =============================================================================

/** Comment former les classes : un pas (et un début), ou des bornes écrites. */
export type ClassSpec =
	| { readonly kind: 'step'; readonly width: number; readonly start?: number }
	| { readonly kind: 'bounds'; readonly bounds: readonly number[] };

export interface GroupedClasses {
	/** Les classes dans l'ordre, effectifs comptés */
	readonly classes: readonly StatClass[];
	/** La dernière classe est fermée : le maximum tombe sur sa borne droite */
	readonly lastClosed: boolean;
	/** Toutes les classes ont la même largeur */
	readonly equalWidths: boolean;
	readonly total: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, l'histogramme n'est plus lisible (phase 0 du lot 3 § 3) */
export const MAX_GROUPED_CLASSES = 50;

/** Les largeurs « rondes » de départ : 1, 2 ou 5 × 10ᵏ */
const ROUND_MULTIPLIERS = [1, 2, 5] as const;

/** Le nombre de classes de départ qu'on vise, au plus (phase 0 : entre 5 et 12) */
const DEFAULT_MAX_CLASSES = 12;

/** Valeurs hors des classes citées dans le message, au plus */
const CITED_OUTSIDE = 10;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Un décimal sans le bruit du calcul en virgule flottante : 0,1 × 3 = 0,3 et
 * non 0,30000000000000004. Les bornes se comparent ensuite aux valeurs tapées.
 */
export function cleanDecimal(value: number): number {
	return Number(value.toPrecision(12));
}

/** Le multiple de `width` au-dessous de `value` (ou `value` lui-même) */
export function multipleBelow(value: number, width: number): number {
	// La marge rattrape 0,3 / 0,1 = 2,9999999999999996
	return cleanDecimal(Math.floor(value / width + 1e-9) * width);
}

/**
 * Les bornes de classes de largeur `width` à partir de `start` qui couvrent
 * jusqu'à `max`, ou `null` au-delà de `MAX_GROUPED_CLASSES` classes (le nombre
 * de classes qu'il aurait fallu est rendu pour le message).
 */
function stepBounds(
	start: number,
	width: number,
	max: number
): { bounds: number[] } | { tooMany: number } {
	const estimate = Math.ceil((max - start) / width - 1e-9);
	if (estimate > MAX_GROUPED_CLASSES) return { tooMany: estimate };
	const bounds = [start];
	// Au moins une classe ; la dernière borne atteint le maximum
	do {
		bounds.push(cleanDecimal(start + bounds.length * width));
	} while (bounds[bounds.length - 1] < max);
	if (bounds.length - 1 > MAX_GROUPED_CLASSES) return { tooMany: bounds.length - 1 };
	return { bounds };
}

/** « 2, 25, 31 », valeurs distinctes rangées, les dix premières au plus */
function citeValues(values: readonly number[]): string {
	const distinct = [...new Set(values)].sort((a, b) => a - b);
	const cited = distinct.slice(0, CITED_OUTSIDE).map(formatForMessage).join(', ');
	return distinct.length > CITED_OUTSIDE ? `${cited}…` : cited;
}

/** Compter les valeurs dans les classes de bornes `bounds` (au moins deux, croissantes) */
function countInto(values: readonly number[], bounds: readonly number[]): Outcome<GroupedClasses> {
	const first = bounds[0];
	const last = bounds[bounds.length - 1];
	const outside = values.filter((value) => value < first || value > last);
	if (outside.length > 0) {
		const subject = outside.length === 1 ? '1 valeur est' : `${outside.length} valeurs sont`;
		return failure(`${subject} hors des classes : ${citeValues(outside)}.`);
	}

	const counts = bounds.slice(1).map(() => 0);
	for (const value of values) {
		// La classe qui COMMENCE au plus près au-dessous de la valeur ; la valeur
		// égale à la dernière borne va dans la dernière classe (fermée)
		let index = counts.length - 1;
		for (let i = 0; i < counts.length; i++) {
			if (value < bounds[i + 1]) {
				index = i;
				break;
			}
		}
		counts[index] += 1;
	}

	const classes = counts.map((count, i) => ({ lower: bounds[i], upper: bounds[i + 1], count }));
	const firstWidth = bounds[1] - bounds[0];
	return success({
		classes,
		lastClosed: values.some((value) => value === last),
		equalWidths: classes.every(
			({ lower, upper }) => Math.abs(upper - lower - firstWidth) <= 1e-9 * Math.abs(firstWidth)
		),
		total: values.length
	});
}

/**
 * Regrouper `values` en classes.
 *
 * @returns les classes et leurs effectifs, ou pourquoi non : liste vide, pas
 *   nul ou négatif, bornes non croissantes, valeurs hors des classes, plus de
 *   `MAX_GROUPED_CLASSES` classes.
 */
export function groupIntoClasses(
	values: readonly number[],
	spec: ClassSpec
): Outcome<GroupedClasses> {
	if (values.length === 0) return failure('Aucune valeur à regrouper.');
	if (values.some((value) => !Number.isFinite(value))) {
		return failure('Une valeur n’est pas un nombre fini.');
	}
	const min = Math.min(...values);
	const max = Math.max(...values);

	if (spec.kind === 'bounds') {
		if (spec.bounds.length < 2) return failure('Il faut au moins deux bornes pour une classe.');
		for (let i = 1; i < spec.bounds.length; i++) {
			if (!(spec.bounds[i] > spec.bounds[i - 1])) {
				return failure(
					`Les bornes doivent aller en croissant : ${formatForMessage(spec.bounds[i - 1])} puis ${formatForMessage(spec.bounds[i])}.`
				);
			}
		}
		if (spec.bounds.length - 1 > MAX_GROUPED_CLASSES) {
			return failure(`Au plus ${MAX_GROUPED_CLASSES} classes : ${spec.bounds.length - 1} ici.`);
		}
		return countInto(values, spec.bounds);
	}

	const { width } = spec;
	if (!(Number.isFinite(width) && width > 0)) {
		return failure(
			`Le pas doit être un nombre strictement positif (reçu : ${formatForMessage(width)}).`
		);
	}
	const start = spec.start ?? multipleBelow(min, width);
	if (!Number.isFinite(start)) return failure('Le début des classes n’est pas un nombre fini.');
	const built = stepBounds(start, width, max);
	if ('tooMany' in built) {
		return failure(
			`Cela ferait ${built.tooMany} classes : prends un pas plus grand (${MAX_GROUPED_CLASSES} classes au plus).`
		);
	}
	return countInto(values, built.bounds);
}

/** Le nombre de classes de largeur `width` qu'il faut pour couvrir `values`, à partir du multiple de `width` */
function classCount(min: number, max: number, width: number): number {
	const start = multipleBelow(min, width);
	return Math.max(1, Math.ceil((max - start) / width - 1e-9));
}

/**
 * La largeur de départ de l'histogramme d'une liste : la plus petite largeur
 * ronde (1, 2 ou 5 × 10ᵏ) qui donne au plus 12 classes, donc le plus souvent
 * entre 5 et 12 (phase 0 du lot 3 § 3). Des valeurs toutes égales : 1.
 */
export function defaultClassWidth(values: readonly number[]): number {
	const min = Math.min(...values);
	const max = Math.max(...values);
	const range = max - min;
	// Étendue nulle, ou infinie (−1e308 et 1e308) : la boucle ne finirait pas (revue)
	if (!(range > 0) || !Number.isFinite(range)) return 1;
	const power = Math.floor(Math.log10(range / DEFAULT_MAX_CLASSES));
	for (let k = power - 1; ; k++) {
		for (const multiplier of ROUND_MULTIPLIERS) {
			const width = cleanDecimal(multiplier * 10 ** k);
			if (classCount(min, max, width) <= DEFAULT_MAX_CLASSES) return width;
		}
	}
}
