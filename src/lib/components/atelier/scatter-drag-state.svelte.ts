/**
 * L'état du nuage aux points qu'on déplace (chantier lois-post-bac, L3e ; phase 0
 * du lot 3 § 6) : les valeurs du dessin, les deux boutons de L3f (carrés des
 * écarts, droite à la main), l'arrêt du clavier (le point ou la poignée tenu, la
 * main prise ou rendue par Échap) et ce qui s'en déduit (dessin, textes, ligne à
 * écrire, annonce différée). Un état par dessin : replier la ligne ou faire
 * défiler l'historique ne remet pas les points. Rien n'est gardé au rechargement.
 *
 * @module components/atelier/scatter-drag-state
 */

import {
	draggedScatter,
	hasMoved,
	moveHandle,
	movePoint,
	nextTarget,
	startHandLine,
	startValues,
	stepHandle,
	stepPoint,
	targetSpoken,
	writtenLine,
	type DragKey,
	type DragValues,
	type HandLine,
	type ScatterTarget
} from '#lib/atelier/scatter-drag.ts';
import type { ScatterDragData, ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

/** La droite, G et r relus une demi-seconde après le dernier cran (décidé le 2026-12-08) */
export const SPOKEN_DELAY_MS = 500;

const FIRST: ScatterTarget = { kind: 'point', index: 0 };

export class ScatterDragState {
	readonly base: ScatterScene;
	values = $state<DragValues>({ xs: [], ys: [] });
	/** « Carrés des écarts » (L3f) */
	squares = $state(false);
	/** « Droite à la main » (L3f), ou null */
	hand = $state<HandLine | null>(null);
	/** Le point ou la poignée que tient l'arrêt du clavier */
	target = $state<ScatterTarget>(FIRST);
	/** L'arrêt du clavier a-t-il le focus ? */
	focused = $state(false);
	/** Le clavier a-t-il la main (flèches, Tab d'un point à l'autre) ? Échap la rend */
	captured = $state(false);
	/** Ce que lit la zone `aria-live`, une demi-seconde après le dernier cran */
	spoken = $state('');

	shown = $derived.by(() =>
		draggedScatter(this.base, this.values, { squares: this.squares, hand: this.hand })
	);
	/** Un point a-t-il bougé depuis la ligne tapée ? */
	moved = $derived.by(() => hasMoved(this.base, this.values));
	/** `.ajustement` avec les valeurs du dessin, pour « Écrire » */
	line = $derived.by(() => writtenLine(this.base, this.values));
	/** « Point 3 : (3 ; 5) » ou « Poignée 1 de ta droite : (2 ; 8) » */
	targetText = $derived.by(() => targetSpoken(this.base, this.values, this.hand, this.target));

	#timer: ReturnType<typeof setTimeout> | null = null;

	constructor(base: ScatterScene) {
		this.base = base;
		this.values = startValues(base);
	}

	/** Le point ou la poignée pris au doigt ou à la souris, en (x ; y) dans l'unité des axes */
	grab(target: ScatterTarget, x: number, y: number): void {
		if (target.kind === 'hand') {
			if (this.hand !== null) this.hand = moveHandle(this.base, this.hand, target.index, y);
		} else {
			this.values = movePoint(this.base, this.values, target.index, x, y);
		}
		// Le point ou la poignée pris, pas l'arrêt du clavier (revue)
		this.#announceLater(target);
	}

	/** Une flèche du clavier sur ce que tient l'arrêt ; elle reprend la main après Échap */
	key(key: DragKey, big: boolean): void {
		this.captured = true;
		const { kind, index } = this.target;
		if (kind === 'hand') {
			if (this.hand !== null) this.hand = stepHandle(this.base, this.hand, index, key, big);
		} else {
			this.values = stepPoint(this.base, this.values, index, key, big);
		}
		this.#announceLater();
	}

	/** Tab (1) ou Maj + Tab (−1) : le point ou la poignée d'à côté */
	tab(step: 1 | -1): void {
		this.target = nextTarget(this.values.xs.length, this.hand !== null, this.target, step);
	}

	/** « Carrés des écarts » */
	toggleSquares(): void {
		this.squares = !this.squares;
		// Les lignes ne sont plus une zone lue : la somme s'annonce ici (revue)
		this.#announceLater();
	}

	/** « Droite à la main » : posée horizontale à la hauteur de G, ou retirée */
	toggleHand(): void {
		this.hand = this.hand === null ? startHandLine(this.base, this.values) : null;
		if (this.hand === null && this.target.kind === 'hand') this.target = FIRST;
		this.#announceLater();
	}

	/** « Revenir » : les points de la ligne tapée */
	reset(): void {
		this.values = startValues(this.base);
	}

	/**
	 * Relire ce qui a bougé une demi-seconde après le dernier cran, pas à chaque
	 * cran : `moved` = le point ou la poignée pris au pointeur, l'arrêt du clavier sinon
	 */
	#announceLater(moved: ScatterTarget = this.target): void {
		if (this.#timer !== null) clearTimeout(this.#timer);
		this.#timer = setTimeout(() => {
			this.#timer = null;
			const what = targetSpoken(this.base, this.values, this.hand, moved);
			this.spoken = `${what}. ${this.shown.lines.join(' ')}`;
		}, SPOKEN_DELAY_MS);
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
