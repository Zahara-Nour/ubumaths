/**
 * Atelier — les lois qui suivent un curseur (chantier lois-post-bac, L1h ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6h, validée le 2026-12-07)
 *
 * `.normale Y m s` : bouger le curseur de `m` refait le DESSIN de la ligne, pas
 * sa réponse (Q-H-1) — la ligne reste un journal. Ce module tient, pour chaque
 * ligne, la dernière loi refaite :
 *
 * - une fois par état de l'atelier (`revision`), pas à chaque rendu ;
 * - le cadre du dessin s'élargit pendant le glissé, ne rétrécit qu'au relâchement ;
 * - une loi lourde (un cran au-delà de `SLOW_FOLLOW_MS`) ne se refait qu'au relâchement ;
 * - une ligne qui ne suit plus rien (valeur supprimée) garde sa dernière loi.
 *
 * @module atelier/law-follow
 */

import { followLaw, type FollowedLaw, type LineSession } from '#lib/conduite/line.ts';
import { lawChartFor } from '#lib/mathAST/cli/core/law-commands.ts';
import type { LawFrame } from '#lib/ubumark/types/stat-chart.ts';
import { lawFrameOf, unitedLawFrame } from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Types
// =============================================================================

/** L'état de l'atelier pour lequel une ligne est refaite */
export interface FollowMoment {
	/** `Atelier.revision` : un changement de l'atelier, une loi à refaire */
	readonly revision: number;
	/** `Atelier.sliding` : un curseur de valeur en plein glissé */
	readonly sliding: boolean;
}

interface LineFollow {
	readonly moment: string;
	readonly result: FollowedLaw | null;
	/** Le cadre du dernier dessin (L1h : il s'élargit pendant le glissé) */
	readonly frame: LawFrame | null;
	/** Le dernier calcul a dépassé `SLOW_FOLLOW_MS` : refait au relâchement seulement */
	readonly slow: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà (un vingtième de seconde par cran), la loi se refait au relâchement (§ 6h) */
export const SLOW_FOLLOW_MS = 50;

// =============================================================================
// Functions
// =============================================================================

function sameFrame(a: LawFrame, b: LawFrame): boolean {
	return a.xMin === b.xMin && a.xMax === b.xMax && a.yMax === b.yMax;
}

// =============================================================================
// Classe
// =============================================================================

export class LawFollower {
	readonly #lines = new Map<number, LineFollow>();
	readonly #now: () => number;

	/** `now` : l'horloge, en millisecondes (remplacée par les tests) */
	constructor(now: () => number = () => performance.now()) {
		this.#now = now;
	}

	/**
	 * La ligne `id` (tapée `line`) refaite pour l'état `moment` de l'atelier, ou
	 * `null` : elle ne suit aucune valeur, et n'en a jamais suivi.
	 */
	follow(id: number, line: string, session: LineSession, moment: FollowMoment): FollowedLaw | null {
		const before = this.#lines.get(id);
		const key = `${moment.revision}|${moment.sliding}`;
		if (before?.moment === key) return before.result;
		// Lourde : on attend le relâchement, le dessin reste celui d'avant le glissé
		if (moment.sliding && before?.slow === true) return before.result;
		const start = this.#now();
		let result = followLaw(session, line);
		const slow = this.#now() - start > SLOW_FOLLOW_MS;
		// Plus rien à suivre (valeur supprimée) : la dernière loi reste
		if (result === null && before?.result != null) result = before.result;
		let frame = before?.frame ?? null;
		if (result?.ok === true) {
			const natural = lawFrameOf(result.chart);
			frame = natural;
			if (natural !== null && moment.sliding && before?.frame != null) {
				const united = unitedLawFrame(before.frame, natural);
				const block = result.chart.block;
				const chart =
					sameFrame(united, natural) || block === undefined ? null : lawChartFor(block, united);
				if (chart !== null) result = { ...result, chart };
				frame = united;
			}
		}
		this.#lines.set(id, { moment: key, result, frame, slow });
		return result;
	}

	/** Oublier les lignes qui ne sont plus dans l'historique (« Repartir de zéro ») */
	keep(ids: ReadonlySet<number>): void {
		for (const id of this.#lines.keys()) if (!ids.has(id)) this.#lines.delete(id);
	}
}
