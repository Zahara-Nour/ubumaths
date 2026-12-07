/**
 * L'état des poignées de l'aire d'une loi (chantier lois-post-bac, L1g ;
 * phase 0 § 6g) : les nombres de l'événement, la poignée qui a le focus du
 * clavier, et ce qui s'en déduit (poignées à dessiner, événement réécrit, sa
 * probabilité, le dessin). Partagé par `LawHandlesView` (la loi seule) et
 * `LawCdfPair` (la loi et F). Rien n'est gardé au rechargement.
 *
 * @module components/markdown/law-handle-state
 */

import {
	handleBars,
	handleDensity,
	handleEventText,
	handleMarks,
	handleProbability,
	keptHandleValues,
	moveHandle,
	stepHandle,
	type HandleKey,
	type HandleMark,
	type LawHandles
} from '#lib/ubumark/utils/law-handles.ts';
import type { BarScene, DensityScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

export class LawHandleState {
	readonly handles: LawHandles;
	values = $state<number[]>([]);
	focused = $state<HandleMark['role'] | null>(null);

	marks = $derived.by(() => handleMarks(this.handles, this.values));
	/** Une poignée a-t-elle bougé depuis l'événement écrit ? */
	moved = $derived.by(() => this.values.some((x, i) => x !== this.handles.start[i]));
	event = $derived.by(() => handleEventText(this.handles, this.values));
	/** « P(1,25 ⩽ Y ⩽ 2) ≈ 0,083 », comme tapée */
	probability = $derived.by(() => handleProbability(this.handles, this.values));

	/** `kept` : les nombres d'une scène d'avant de la même ligne (L1h) */
	constructor(handles: LawHandles, kept?: readonly number[]) {
		this.handles = handles;
		this.values = kept === undefined ? [...handles.start] : keptHandleValues(handles, kept);
	}

	/** La poignée `role` glissée en x */
	grab(role: HandleMark['role'], x: number): void {
		const mark = this.marks.find((m) => m.role === role);
		if (mark !== undefined) this.values = moveHandle(this.handles, this.values, mark, x);
	}

	/** Une touche sur la poignée `role` */
	key(role: HandleMark['role'], key: HandleKey): void {
		const mark = this.marks.find((m) => m.role === role);
		if (mark !== undefined) this.values = stepHandle(this.handles, this.values, mark, key);
	}

	/** « Revenir » : l'événement écrit */
	reset(): void {
		this.values = [...this.handles.start];
	}

	/** Le dessin de la loi avec l'aire (ou les bâtons comptés) de l'événement */
	shown(chart: DensityScene | BarScene): DensityScene | BarScene {
		return chart.kind === 'densite'
			? handleDensity(chart, this.handles, this.values)
			: handleBars(chart, this.handles, this.values);
	}
}

/** Un état par jeu de poignées (une ligne) : replier ou montrer F ne le remet pas au départ */
const states = new WeakMap<LawHandles, LawHandleState>();

/**
 * Le dernier état de chaque ligne de l'Atelier (`LawScene.lineKey`, L1h) : une loi
 * qui suit un curseur est une scène neuve à chaque cran, ses poignées restent
 */
const lineStates = new Map<string, LawHandleState>();

/**
 * L'état des poignées de cette ligne, créé à la première demande. `lineKey` (L1h) :
 * d'autres poignées pour la même ligne (la loi a suivi un curseur) gardent les
 * nombres des précédentes
 */
/**
 * Oublier les états des lignes dont la clé commence par `prefix` : la vue de
 * l'Atelier qui les a montrées est démontée (ses clés ne reviendront pas)
 */
export function forgetLineStates(prefix: string): void {
	for (const key of lineStates.keys()) if (key.startsWith(prefix)) lineStates.delete(key);
}

export function handleStateFor(handles: LawHandles, lineKey?: string): LawHandleState {
	if (lineKey !== undefined) {
		const before = lineStates.get(lineKey);
		if (before?.handles === handles) return before;
		const state = states.get(handles) ?? new LawHandleState(handles, before?.values);
		states.set(handles, state);
		lineStates.set(lineKey, state);
		return state;
	}
	let state = states.get(handles);
	if (state === undefined) {
		state = new LawHandleState(handles);
		states.set(handles, state);
	}
	return state;
}
