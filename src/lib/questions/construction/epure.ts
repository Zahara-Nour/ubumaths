/**
 * Épure : figure à compléter à budget de gestes (chantier `epures-achras`, étape 1)
 * ================================================================================
 *
 * `gestes: 3` dans un bloc ```figure-a-completer, et la solution de l'auteur, un trait
 * par ligne (`tracer: c = cercle(A, passant=B)`). Règle et compas seuls, papier uni.
 *
 * - Un geste = un trait encore là à la fin (droite, segment, cercle, report) ; un trait
 *   effacé ou un point placé ne compte pas (Q3 de David, 2026-12-22).
 * - Juste mais trop long reste JUSTE, avec un message (Q4).
 * - Les points cachés de la figure ne servent pas de départ (D3) : `startingPoints`.
 * - `nommer: P, R` : les points que le texte de la correction cite, montrés avec leur nom au
 *   corrigé seulement (V366).
 * - La solution passe au juge à l'écriture (Q8) : preuve que la construction se fait
 *   dans la fenêtre, budget, et corrigé.
 *
 * Pur : la solution est calculée par `positions-setup.ts` (langage des figures).
 *
 * @module questions/construction/epure
 */

import type { DrawnObject } from './answer';
import type { Position } from './judge';
import type { FigureWindow } from '#lib/ubumark/types/figure.ts';
import { isInFrame } from './instruments';

/** L'épure d'un bloc, sa solution calculée sur la figure */
export interface ResolvedEpure {
	readonly budget: number;
	/** Les traits de l'auteur, comme si l'élève les avait tracés */
	readonly solution: readonly DrawnObject[];
	/** Les croisements que l'auteur a nommés : l'élève doit pouvoir les toucher */
	readonly crossings: readonly { name: string; at: Position }[];
	/** `nommer:` : les points du corrigé ; `at` null : le point n'existe pas */
	readonly named: readonly { name: string; at: Position | null }[];
	/** Pourquoi la solution ne se calcule pas ; null si elle se calcule */
	readonly error: string | null;
}

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class EpureAuthorError extends Error {}

const GESTURE_KINDS: ReadonlySet<DrawnObject['kind']> = new Set<DrawnObject['kind']>([
	'droite',
	'segment',
	'demidroite',
	'cercle',
	'report'
]);

/** Nombre de gestes d'une construction : ses traits, pas ses points */
export function countGestures(objects: readonly DrawnObject[]): number {
	return objects.filter((o) => GESTURE_KINDS.has(o.kind)).length;
}

export function tooManyGesturesFeedback(count: number, budget: number): string {
	return `Construite en ${count} gestes, on peut en ${budget}.`;
}

/** Points de départ d'une épure : seulement ceux que l'élève voit */
export function startingPoints(
	points: ReadonlyMap<string, Position>,
	visible: ReadonlySet<string>
): ReadonlyMap<string, Position> {
	return new Map([...points].filter(([name]) => visible.has(name)));
}

/** Les points que l'élève touche pour tracer un trait de la solution */
function supportsOf(o: DrawnObject): Position[] {
	switch (o.kind) {
		case 'droite':
		case 'segment':
		case 'demidroite':
			return [
				{ x: o.x1, y: o.y1 },
				{ x: o.x2, y: o.y2 }
			];
		case 'cercle':
			return [
				{ x: o.cx, y: o.cy },
				{ x: o.x, y: o.y }
			];
		case 'report':
			return [
				{ x: o.cx, y: o.cy },
				{ x: o.ax, y: o.ay },
				{ x: o.bx, y: o.by }
			];
		default:
			return [];
	}
}

/**
 * La solution de l'auteur se calcule-t-elle, et tous ses points (croisements et points de
 * la figure) sont-ils dans la fenêtre (l'élève ne peut pas toucher un point hors de la figure) ? Qu'elle soit
 * juste se vérifie au juge (`assertConstructionChecks`).
 */
export function assertEpure(epure: ResolvedEpure, window: FigureWindow | null): void {
	if (epure.error) throw new EpureAuthorError(`tracer: ${epure.error}`);
	if (!window) return;
	const outside = epure.crossings.find(({ at }) => !isInFrame(at, window));
	if (outside) {
		throw new EpureAuthorError(
			`tracer: ${outside.name} est hors de la fenêtre (l’élève ne peut pas s’en servir) : agrandir la fenêtre ou déplacer les points`
		);
	}
	// Les points de la figure aussi : centres, points de passage, bouts des traits
	if (epure.solution.some((o) => supportsOf(o).some((p) => !isInFrame(p, window)))) {
		throw new EpureAuthorError(
			'tracer: la solution se sert d’un point de la figure hors de la fenêtre : agrandir la fenêtre ou déplacer les points'
		);
	}
}

/** Deux positions confondues, pour l'œil de l'élève (unités du repère) */
const SAME_POINT = 1e-6;

/**
 * Les points de `nommer:` se montrent-ils sans tromper ? Ils existent, ne sont pas déjà sur la
 * figure ni la réponse (nommée à part), sont dans la fenêtre et ne tombent pas sur un point
 * visible ou déjà nommé : deux cercles
 * qui passent par A se recoupent en A et en P, et le nom doit aller à P.
 */
export function assertNamedPoints(
	epure: ResolvedEpure,
	starts: ReadonlyMap<string, Position>,
	answers: ReadonlySet<string>,
	window: FigureWindow | null
): void {
	const taken = new Map(starts);
	for (const { name, at } of epure.named) {
		if (answers.has(name)) {
			throw new EpureAuthorError(`nommer: ${name} est la réponse, le corrigé la nomme déjà`);
		}
		if (starts.has(name)) {
			throw new EpureAuthorError(`nommer: ${name} est déjà visible sur la figure`);
		}
		if (!at) throw new EpureAuthorError(`nommer: le point ${name} n’existe pas`);
		if (window && !isInFrame(at, window)) {
			throw new EpureAuthorError(
				`nommer: ${name} est hors de la fenêtre : agrandir la fenêtre ou déplacer les points`
			);
		}
		const over = [...taken].find(([, p]) => Math.hypot(p.x - at.x, p.y - at.y) < SAME_POINT);
		if (over) {
			throw new EpureAuthorError(
				`nommer: ${name} tombe sur ${over[0]} : prendre l’autre croisement`
			);
		}
		taken.set(name, at);
	}
}
