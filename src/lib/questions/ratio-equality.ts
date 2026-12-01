/**
 * Case « égalité de rapports de longueurs » (outil 68, lot `egalite-rapports`)
 * ============================================================================
 *
 * L'élève ÉCRIT l'égalité de Thalès : `\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}`.
 * Elle est juste, comme en classe, à trois libertés près (décisions de David,
 * 2026-11-30) :
 *
 * - l'ordre des lettres d'un segment (`MA` = `AM`) ;
 * - l'ordre des rapports ;
 * - l'inversion de TOUS les rapports (`\frac{AB}{AM} = \frac{AC}{AN} = …`).
 *
 * Rien d'autre : `\frac{AM}{AN} = \frac{AB}{AC}` (vraie en nombres) et le produit en
 * croix sont faux, ce n'est pas l'égalité attendue. Le modèle fixe le nombre de
 * rapports : un rapport manquant est faux.
 *
 * Aucune syntaxe d'auteur : la case est reconnue à sa réponse attendue, quand le
 * modèle lit deux majuscules collées comme une longueur (`capitalPairs: 'length'`)
 * et que l'attendue est une égalité de rapports de segments. Le juge compare des
 * NOMS de segments, jamais des valeurs (des écritures fausses tombent juste en
 * nombres). Cf. docs/wip/outil-egalite-rapports-progress.md.
 */

import { parseLatexSafe, type MathNode } from '#lib/mathAST/index.ts';
import { formatPointNames } from '#lib/mathAST/common/point-names.ts';
import type { CapitalPairs } from '#lib/mathAST/parser/types.ts';

// Types

/** Un rapport de deux segments, chacun noté par ses points rangés (`AM` pour `MA`) */
interface SegmentRatio {
	numerator: string;
	denominator: string;
}

/** Lecture d'une écriture : une égalité de rapports, ou ce qui l'en empêche */
type ChainReading =
	{ kind: 'ratios'; ratios: SegmentRatio[] } | { kind: 'not-equality' } | { kind: 'not-ratios' };

export type RatioEqualityStatus = 'correct' | 'incorrect' | 'empty';

export interface RatioEqualityVerdict {
	status: RatioEqualityStatus;
	feedback?: string;
}

// Constantes

/** Messages à l'élève (phase 0 validée le 2026-11-30) */
export const RATIO_EQUALITY_FEEDBACK = {
	notEquality: 'Écris une égalité de rapports.',
	notRatios: 'Écris les rapports des longueurs des deux triangles.',
	mixedDirections: 'Tes rapports ne sont pas tous dans le même sens.',
	missingOne: 'Il manque un rapport.',
	missingMany: 'Il manque des rapports.',
	wrongSegments: "Cette égalité n'est pas celle de Thalès pour cette figure.",
	duplicate: 'Tu as écrit deux fois le même rapport.'
} as const;

// Fonctions

/** Le nom d'un segment, ses deux points rangés : `MA` et `AM` donnent la même clé */
function segmentKey(node: MathNode): string | null {
	if (node.type !== 'segmentLength') return null;
	return node.points
		.map((point) => formatPointNames([point]))
		.sort()
		.join('');
}

/** Un membre `\frac{AM}{AB}` (ou `AM \div AB`) ; `null` pour tout autre membre */
function segmentRatio(node: MathNode): SegmentRatio | null {
	if (node.type !== 'division') return null;
	const numerator = segmentKey(node.numerator);
	const denominator = segmentKey(node.denominator);
	return numerator && denominator ? { numerator, denominator } : null;
}

/** Membres d'une chaîne `a = b = c` (lue `(a = b) = c`) ; `null` si ce n'en est pas une */
function equalityMembers(node: MathNode): MathNode[] | null {
	if (node.type !== 'relation' || node.relation !== '=') return null;
	if (node.left.type !== 'relation') return [node.left, node.right];
	// `a ≤ b = c` : une autre relation dans la chaîne, ce n'est pas une égalité
	const left = equalityMembers(node.left);
	return left ? [...left, node.right] : null;
}

function readChain(latex: string): ChainReading {
	const { ast } = parseLatexSafe(latex, { capitalPairs: 'length' });
	const members = ast ? equalityMembers(ast) : null;
	if (!members) return { kind: 'not-equality' };
	const ratios = members.map(segmentRatio);
	if (ratios.some((ratio) => ratio === null)) return { kind: 'not-ratios' };
	return { kind: 'ratios', ratios: ratios.filter((ratio) => ratio !== null) };
}

/**
 * Rapports de l'attendue d'une case « égalité de rapports », `null` si ce n'en est
 * pas une (au moins deux rapports de segments, et le modèle en mode longueur).
 */
function expectedRatios(
	expectedAnswer: string,
	capitalPairs: CapitalPairs | undefined
): SegmentRatio[] | null {
	if (capitalPairs !== 'length' || !expectedAnswer.includes('=')) return null;
	const reading = readChain(expectedAnswer);
	return reading.kind === 'ratios' ? reading.ratios : null;
}

/** La case attend-elle une égalité de rapports de longueurs ? */
export function isRatioEqualityExpected(
	expectedAnswer: string,
	capitalPairs: CapitalPairs | undefined
): boolean {
	return expectedRatios(expectedAnswer, capitalPairs) !== null;
}

function sameRatio(a: SegmentRatio, b: SegmentRatio): boolean {
	return a.numerator === b.numerator && a.denominator === b.denominator;
}

function inverted(ratio: SegmentRatio): SegmentRatio {
	return { numerator: ratio.denominator, denominator: ratio.numerator };
}

/** Sens d'un rapport de l'élève face aux rapports attendus : `null` s'il n'en est aucun */
function directionOf(
	ratio: SegmentRatio,
	expected: readonly SegmentRatio[]
): 'direct' | 'inverse' | null {
	if (expected.some((e) => sameRatio(e, ratio))) return 'direct';
	if (expected.some((e) => sameRatio(e, inverted(ratio)))) return 'inverse';
	return null;
}

/** Les segments de l'élève sont-ils tous ceux de la figure attendue ? */
function usesExpectedSegments(
	ratios: readonly SegmentRatio[],
	expected: readonly SegmentRatio[]
): boolean {
	const segments = new Set(expected.flatMap((e) => [e.numerator, e.denominator]));
	return ratios.every((r) => segments.has(r.numerator) && segments.has(r.denominator));
}

/**
 * Verdict d'une réponse à une case « égalité de rapports ». `expectedAnswer` doit
 * en être une (cf. `isRatioEqualityExpected`), sinon tout est faux.
 */
export function judgeRatioEquality(answer: string, expectedAnswer: string): RatioEqualityVerdict {
	if (!answer.trim()) return { status: 'empty' };
	const expected = expectedRatios(expectedAnswer, 'length');
	if (!expected) return { status: 'incorrect' };

	const reading = readChain(answer);
	if (reading.kind === 'not-equality') {
		return { status: 'incorrect', feedback: RATIO_EQUALITY_FEEDBACK.notEquality };
	}
	if (reading.kind === 'not-ratios') {
		return { status: 'incorrect', feedback: RATIO_EQUALITY_FEEDBACK.notRatios };
	}

	const { ratios } = reading;
	const directions = ratios.map((ratio) => directionOf(ratio, expected));
	if (directions.some((direction) => direction === null)) {
		return {
			status: 'incorrect',
			feedback: usesExpectedSegments(ratios, expected)
				? RATIO_EQUALITY_FEEDBACK.notRatios
				: RATIO_EQUALITY_FEEDBACK.wrongSegments
		};
	}
	if (new Set(directions).size > 1) {
		return { status: 'incorrect', feedback: RATIO_EQUALITY_FEEDBACK.mixedDirections };
	}

	// Un seul sens : chaque rapport attendu écrit au moins une fois
	const direct = directions[0] === 'direct' ? ratios : ratios.map(inverted);
	const missing = expected.filter((e) => !direct.some((ratio) => sameRatio(ratio, e))).length;
	if (missing === 0) {
		// Tous là, mais l'un écrit deux fois : le modèle fixe le nombre de rapports
		return direct.length === expected.length
			? { status: 'correct' }
			: { status: 'incorrect', feedback: RATIO_EQUALITY_FEEDBACK.duplicate };
	}
	return {
		status: 'incorrect',
		feedback:
			missing === 1 ? RATIO_EQUALITY_FEEDBACK.missingOne : RATIO_EQUALITY_FEEDBACK.missingMany
	};
}
