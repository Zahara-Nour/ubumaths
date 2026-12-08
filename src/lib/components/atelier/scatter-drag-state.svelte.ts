/**
 * L'état du nuage aux points qu'on déplace (chantier lois-post-bac, L3e ; phase 0
 * du lot 3 § 6) : les valeurs du dessin, le point qui a le focus du clavier, et ce
 * qui s'en déduit (dessin, textes, ligne à écrire). Un état par dessin : replier
 * la ligne ou faire défiler l'historique ne remet pas les points. Rien n'est
 * gardé au rechargement.
 *
 * @module components/atelier/scatter-drag-state
 */

import {
	draggedScatter,
	hasMoved,
	movePoint,
	startValues,
	stepPoint,
	writtenLine,
	type DragKey,
	type DragValues
} from '#lib/atelier/scatter-drag.ts';
import type { ScatterDragData, ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

export class ScatterDragState {
	readonly base: ScatterScene;
	values = $state<DragValues>({ xs: [], ys: [] });
	focused = $state<number | null>(null);

	shown = $derived.by(() => draggedScatter(this.base, this.values));
	/** Un point a-t-il bougé depuis la ligne tapée ? */
	moved = $derived.by(() => hasMoved(this.base, this.values));
	/** `.ajustement` avec les valeurs du dessin, pour « Écrire » */
	line = $derived.by(() => writtenLine(this.base, this.values));

	constructor(base: ScatterScene) {
		this.base = base;
		this.values = startValues(base);
	}

	/** Le point `index` glissé en (x ; y), dans l'unité des axes */
	grab(index: number, x: number, y: number): void {
		this.values = movePoint(this.base, this.values, index, x, y);
	}

	/** Une flèche du clavier sur le point `index` */
	key(index: number, key: DragKey, big: boolean): void {
		this.values = stepPoint(this.base, this.values, index, key, big);
	}

	/** « Revenir » : les points de la ligne tapée */
	reset(): void {
		this.values = startValues(this.base);
	}
}

/** Un état par dessin (les données du glisser d'une ligne) */
const states = new WeakMap<ScatterDragData, ScatterDragState>();

/** L'état du dessin de cette ligne, créé à la première demande */
export function scatterDragStateFor(scene: ScatterScene): ScatterDragState {
	const drag = scene.drag!;
	let state = states.get(drag);
	if (state === undefined) {
		state = new ScatterDragState(scene);
		states.set(drag, state);
	}
	return state;
}
