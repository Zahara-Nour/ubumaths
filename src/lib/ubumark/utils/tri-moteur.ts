/**
 * Tri animé — déroulé du tri
 * ==========================
 *
 * Le tri à bulles, pas par pas. Une barre est désignée par son rang de départ :
 * deux barres de même valeur restent distinctes.
 *
 * Chaque passage s'arrête avant les barres déjà rangées ; un passage sans
 * échange termine le tri.
 *
 * @module ubumark/utils/tri-moteur
 */

export interface SortStep {
	/** Barres comparées, de gauche à droite (avant l'échange éventuel) */
	pair: [number, number];
	swapped: boolean;
	/** Ordre des barres après ce pas */
	order: number[];
	/** Barres à leur place définitive après ce pas, comptées depuis la droite */
	sortedCount: number;
}

export interface SortState {
	order: number[];
	sortedCount: number;
}

/** Tous les pas du tri à bulles de `values` */
export function sortSteps(values: readonly number[]): SortStep[] {
	const order = values.map((_, id) => id);
	const steps: SortStep[] = [];
	for (let last = values.length - 1; last > 0; last--) {
		let anySwap = false;
		for (let i = 0; i < last; i++) {
			const left = order[i];
			const right = order[i + 1];
			const swapped = values[left] > values[right];
			if (swapped) {
				order[i] = right;
				order[i + 1] = left;
				anySwap = true;
			}
			const endOfPass = i === last - 1;
			const finished = endOfPass && (!anySwap || last === 1);
			steps.push({
				pair: [left, right],
				swapped,
				order: [...order],
				sortedCount: finished ? values.length : values.length - 1 - last + (endOfPass ? 1 : 0)
			});
		}
		if (!anySwap) break;
	}
	return steps;
}

/** Les barres après `done` pas (0 = départ) */
export function sortStateAt(
	values: readonly number[],
	steps: readonly SortStep[],
	done: number
): SortState {
	if (done === 0) return { order: values.map((_, id) => id), sortedCount: 0 };
	const { order, sortedCount } = steps[done - 1];
	return { order, sortedCount };
}
