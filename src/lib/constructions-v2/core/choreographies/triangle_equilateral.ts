/**
 * Chorégraphie de `triangle_equilateral(A, B)` sous `@euclide` (D27,
 * Euclide, Éléments I.1).
 *
 * Voie `deux_arcs` (seule, par défaut) :
 *   SS1 — compas pointe en A, écarté jusqu'à B (mesure |AB|, sans tracé)
 *   SS2 — pointe en A, petit arc de rayon AB autour de l'endroit où sera C
 *   SS3 — pointe en B, même écartement, second petit arc
 *   SS4 — C apparaît au croisement des deux arcs
 *   SS5… — règle : [AB] (sauté s'il est déjà tracé), [AC], [BC]
 *
 * C est le troisième sommet du polygone créé par le builtin (rotation de B
 * de +60° autour de A) : même côté, même figure qu'en `@direct`. Les arcs
 * ont pour rayon la distance AB et sont centrés sur la direction de C
 * (scalaires réactifs) : ils passent exactement par C.
 *
 * Visibilité finale (passe commune) : C charnière, arcs en traces `arc`,
 * segments d'appui des côtés en `hiddenSupport`.
 */

import type { ChoreographyCtx, ChoreographyResult, SubStep, TraceTag, Voie } from './types';
import { ChoreographyError } from './types';
import { labelAux, role } from './names';
import { buildPolygonSideTraces, type PolygonSide } from './polygon-sides';
import { isPolygon } from '#lib/geometry-core/types/elements.ts';

/** Ouverture de chaque petit arc (30°, comme la médiatrice). */
const ARC_SWEEP = Math.PI / 6;

/** « [AB] » si les deux sommets ont un nom affiché, sinon `neutral`. */
function side(a: string | null, b: string | null, neutral: string): string {
	return a && b ? `[${a}${b}]` : neutral;
}

function buildDeuxArcs(ctx: ChoreographyCtx): ChoreographyResult {
	const { figure, args, principalId } = ctx;
	const [Aid, Bid] = args.ids;
	const [A, B] = args.coords;
	const polygon = figure.getElementById(principalId);
	if (!polygon || !isPolygon(polygon)) {
		throw new ChoreographyError('triangle_equilateral : le triangle est introuvable.');
	}
	const Cid = polygon.dependsOn[2];
	if (!figure.getPosition(Cid))
		throw new ChoreographyError('triangle_equilateral : le sommet C est introuvable.');

	const nA = role(figure, Aid, 'le premier point').name;
	const nB = role(figure, Bid, 'le second point').name;
	// Lettre du troisième sommet : étiquette provisoire posée sur la figure
	const nC = labelAux(ctx, Cid, 'C');

	// Le triangle n'apparaît qu'à la fin du tracé du dernier côté.
	figure.hideElement(principalId);

	// ─── Données initiales (placement des instruments) ───
	const ab = Math.hypot(B.x - A.x, B.y - A.y);
	const half = ARC_SWEEP / 2;

	// ─── Arcs réactifs : rayon |AB|, centrés sur la direction de C ───
	const Ax = figure.createScalarCoordinate(Aid, 'x');
	const Ay = figure.createScalarCoordinate(Aid, 'y');
	const Bx = figure.createScalarCoordinate(Bid, 'x');
	const By = figure.createScalarCoordinate(Bid, 'y');
	const Cx = figure.createScalarCoordinate(Cid, 'x');
	const Cy = figure.createScalarCoordinate(Cid, 'y');
	const radius = figure.createScalarDistance(Aid, Bid);
	const dirAC = figure.createScalarExpression(
		(v) => Math.atan2((v.get(Cy) ?? 0) - (v.get(Ay) ?? 0), (v.get(Cx) ?? 0) - (v.get(Ax) ?? 0)),
		[Ax, Ay, Cx, Cy]
	);
	const dirBC = figure.createScalarExpression(
		(v) => Math.atan2((v.get(Cy) ?? 0) - (v.get(By) ?? 0), (v.get(Cx) ?? 0) - (v.get(Bx) ?? 0)),
		[Bx, By, Cx, Cy]
	);
	const startA = figure.createScalarExpression((v) => (v.get(dirAC) ?? 0) - half, [dirAC]);
	const endA = figure.createScalarExpression((v) => (v.get(dirAC) ?? 0) + half, [dirAC]);
	const startB = figure.createScalarExpression((v) => (v.get(dirBC) ?? 0) - half, [dirBC]);
	const endB = figure.createScalarExpression((v) => (v.get(dirBC) ?? 0) + half, [dirBC]);
	const arcA = figure.createArcByAngles(
		Aid,
		{ scalarRef: radius },
		{ scalarRef: startA },
		{ scalarRef: endA }
	);
	figure.hideElement(arcA);
	const arcB = figure.createArcByAngles(
		Bid,
		{ scalarRef: radius },
		{ scalarRef: startB },
		{ scalarRef: endB }
	);
	figure.hideElement(arcB);

	const angleAC = figure.getScalarValue(dirAC) ?? 0;
	const angleBC = figure.getScalarValue(dirBC) ?? 0;
	const angleAB = Math.atan2(B.y - A.y, B.x - A.x);
	const deg = (rad: number): number => (rad * 180) / Math.PI;
	// « AB » : la longueur, écrite seulement si les deux sommets sont nommés
	const nAB = nA && nB ? `${nA}${nB}` : null;

	const compassSteps: SubStep[] = [
		{
			kind: 'compass-measure',
			instrument: 'compass',
			instrumentTarget: { x: A.x, y: A.y, rotation: deg(angleAB) },
			compassRadius: ab,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: nAB
				? `On prend l'écartement ${nAB} au compas`
				: "On prend au compas l'écartement entre les deux points"
		},
		{
			kind: 'compass-draw',
			instrument: 'compass',
			instrumentTarget: { x: A.x, y: A.y, rotation: deg(angleAC - half) },
			compassRadius: ab,
			geometricDistance: ab * ARC_SWEEP,
			animateDrawableIds: [arcA],
			animatePointIds: [],
			animateLineIds: [],
			instruction: nAB
				? `Pointe en ${nA}, on trace un arc de rayon ${nAB}`
				: 'Pointe sur le premier point, on trace un arc'
		},
		{
			kind: 'compass-draw',
			instrument: 'compass',
			instrumentTarget: { x: B.x, y: B.y, rotation: deg(angleBC - half) },
			compassRadius: ab,
			geometricDistance: ab * ARC_SWEEP,
			animateDrawableIds: [arcB],
			animatePointIds: [],
			animateLineIds: [],
			instruction: nB
				? `Pointe en ${nB}, même écartement, on trace un arc`
				: 'Pointe sur le second point, même écartement, on trace un arc'
		},
		{
			kind: 'point-fade-in',
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [Cid],
			animateLineIds: [],
			instruction: `Les deux arcs se coupent en ${nC}`
		}
	];

	const trace = (from: string, to: string, name: string): PolygonSide => ({
		fromId: from,
		toId: to,
		instruction: `On trace ${name} à la règle`
	});
	const sides: PolygonSide[] = [
		trace(Aid, Bid, side(nA, nB, 'le premier côté')),
		trace(Aid, Cid, side(nA, nC, 'le deuxième côté')),
		trace(Bid, Cid, side(nB, nC, 'le troisième côté'))
	];
	const { subSteps: sideSteps, segmentIds } = buildPolygonSideTraces(figure, principalId, sides);

	return {
		subSteps: [...compassSteps, ...sideSteps],
		produced: {
			principal: principalId,
			charnieres: [Cid],
			traces: [arcA, arcB],
			traceTags: new Map<string, TraceTag>([
				[arcA, 'arc'],
				[arcB, 'arc']
			]),
			hiddenSupport: segmentIds
		}
	};
}

export const VOIES_TRIANGLE_EQUILATERAL_EUCLIDE: readonly Voie[] = [
	{
		id: 'deux_arcs',
		nom_humain: 'Deux arcs de rayon AB (Euclide I.1)',
		source: 'Euclide, Éléments I.1',
		description:
			'Compas écarté de `A` à `B`. Pointe en `A`, arc de rayon `AB` ; pointe en `B`, même écartement, second arc. Les arcs se coupent en `C`. Règle : `[AB]` (s’il n’est pas tracé), `[AC]`, `[BC]`.',
		defaut: true,
		choreography: buildDeuxArcs
	}
];
