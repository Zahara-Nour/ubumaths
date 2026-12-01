/**
 * Lire l'ensemble écrit après « sur » (`[0;+∞[`, `ℝ \ {0}`) ou la condition
 * écrite après « pour » (`x > 2`).
 *
 * Descendu de l'Atelier (`atelier/interval.ts`, `readInterval`, qui l'appelle)
 * le 2026-11-30 : la commande `.réciproque` du registre lit `EXPR sur I` avec
 * les mêmes refus (chantier `registre-reference`, Q1).
 *
 * @module mathAST/cli/core/written-set
 */

import type { MathNode } from '../../types';
import type { Domain } from '../../domain/types';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import { expandExcludedPoints } from '../../domain/validation/compare-domains';
import { isEmpty, isUniversal } from '../../domain/algebra';
import { evaluate } from '../../eval/index';
import { domainText, isConditionWritten, UNREADABLE_CONDITION } from './interval-words';

// =============================================================================
// Types
// =============================================================================

/** L'ensemble lu : `null` pour ℝ (rien à retenir), ou le refus en français. */
export type ReadSet =
	| { readonly ok: true; readonly domain: Domain | null }
	| { readonly ok: false; readonly message: string };

export interface ReadSetOptions {
	/** Remplacer les valeurs citées dans une borne (`[k;5]`), avant de la lire */
	readonly bound?: (node: MathNode) => MathNode;
	/** Accepter un ensemble fait de points (`x = 0`) : la condition d'un morceau */
	readonly points?: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** Longueur d'un ensemble écrit après « sur » : saisie, sauvegarde, lien. */
export const MAX_WRITTEN_SET_LENGTH = 200;

export const UNREADABLE_INTERVAL =
	"Je n'ai pas su lire l'intervalle : écris par exemple sur [0;+∞[.";

/** Q7 (PR 3) : `f(x) = 1 pour x = 0`, une fonction faite seulement de points. */
export const POINTS_ONLY =
	'Une fonction ne se définit pas seulement en des points isolés : ajoute un morceau sur un intervalle, ou « sinon ».';

// =============================================================================
// Fonctions
// =============================================================================

/** Lire l'ensemble écrit après « sur », ou la condition écrite après « pour ». */
export function readWrittenSet(
	written: string,
	letter = 'x',
	options: ReadSetOptions = {}
): ReadSet {
	const condition = isConditionWritten(written);
	const unreadable = condition ? UNREADABLE_CONDITION : UNREADABLE_INTERVAL;
	if (written.trim() === '' || written.length > MAX_WRITTEN_SET_LENGTH) {
		return { ok: false, message: unreadable };
	}
	const { bound } = options;
	const read = parseStudentDomain(domainText(written, letter), letter, bound && { bound });
	if (!read.success) return { ok: false, message: unreadable };
	const domain = read.domain;
	if (isUniversal(domain)) return { ok: true, domain: null };
	// `x ≠ 1 et x = 1` se lit {1} \ {1} : vide une fois les points exclus développés
	if (isEmpty(expandExcludedPoints(domain))) {
		return { ok: false, message: "L'intervalle est vide." };
	}
	if (options.points === true) return { ok: true, domain };
	const isolated = isolatedPoints(domain);
	if (isolated > 0 && condition) return { ok: false, message: POINTS_ONLY };
	if (isolated === 1) return { ok: false, message: "L'intervalle est réduit à un point." };
	if (isolated > 1) return { ok: false, message: "L'ensemble est réduit à des points isolés." };
	return { ok: true, domain };
}

/** Nombre de points isolés d'un ensemble fait SEULEMENT de points (`[2;2]`, `{1;2}`), sinon 0. */
export function isolatedPoints(domain: Domain): number {
	if (domain.kind !== 'interval_set' || domain.intervals.length === 0) return 0;
	const degenerate = domain.intervals.every((interval) => {
		const lower = numericValue(interval.lower.value);
		return lower !== null && lower === numericValue(interval.upper.value);
	});
	return degenerate ? domain.intervals.length : 0;
}

function numericValue(node: MathNode): number | null {
	try {
		const result = evaluate(node, { mode: 'decimal' });
		return result.status === 'value' &&
			typeof result.value === 'number' &&
			Number.isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}
