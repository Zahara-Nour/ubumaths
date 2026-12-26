/**
 * Brique des points périodiques (ADR 0047) : des points de base, une période
 * commune et des points isolés, partagée par le domaine et le solveur sans
 * qu'elle n'importe ni l'un ni l'autre.
 *
 * @module mathAST/periodic-points
 */

export type { Period, PeriodicOptions, PeriodicPoints, PointKit } from './types';
export {
	MAX_POINTS,
	commonPeriodicPoints,
	containsPeriodicPoint,
	differencePeriodicPoints,
	unionPeriodicPoints,
	writePeriodicPoints
} from './operations';
export { nodeKit, nodeNumber } from './node-kit';
export {
	type PiAffine,
	hasPiFreeSibling,
	turnsToCentre,
	piAffineNode,
	piAffineParts,
	piMultipleNode,
	piPeriodParts,
	rationalNode,
	reduceRational
} from './exact';
