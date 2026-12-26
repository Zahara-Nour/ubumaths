/**
 * G2 — compas ouvert sur la règle graduée (voie `@mesure`).
 *
 * `cercle(O, rayon=3) @mesure` et `arc(O, rayon=3, debut=…, fin=…) @mesure` :
 *   SS1 — la règle se pose à part, à l'horizontale, sous le cercle (ses
 *         graduations 0 à r centrées sous O) ;
 *   SS2 — pointe du compas sur le 0, mine sur la graduation r ; la règle reste ;
 *   SS3 — le compas, même ouverture, se pique en O et trace.
 *
 * Le rayon doit être un nombre fixé (`rayon=3`, `rayon=2.5`) : un rayon tiré
 * de la figure (`rayon=distance(A, B)`, curseur) ne se lit pas sur la règle,
 * et `cercle(O, passant=A)` n'a pas de rayon à lire ; la voie ne s'applique
 * pas, tracé ordinaire.
 */

import {
	ChoreographyError,
	type ChoreographyCtx,
	type ChoreographyFn,
	type ChoreographyResult,
	type SubStep,
	type Voie
} from './types';
import { en, role } from './names';
import { RULER_LENGTH, formatCm, readMm } from './graduations';
import { noChoreography } from './regle-graduee';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isScalarRef, isInfinityParam } from '#lib/geometry-core/types/geo-value.ts';
import type { ScalarParam } from '#lib/geometry-core/types/geo-value.ts';
import { isArcByAngles, isCircleByRadius } from '#lib/geometry-core/types/elements.ts';

/** Écart entre le bas du cercle et le bord gradué de la règle (unités = cm). */
const RULER_GAP = 1;

/** Nombre fixé d'un paramètre, ou null s'il suit la figure (curseur, scalaire). */
function fixedNumber(param: ScalarParam): number | null {
	if (isScalarRef(param) || isInfinityParam(param)) return null;
	return geoToNumber(param);
}

/** Rayon et balayage (radians) de l'élément tracé, ou null hors voie. */
function readShape(
	ctx: ChoreographyCtx,
	shape: 'cercle' | 'arc'
): { radius: number; start: number; sweep: number } | null {
	const el = ctx.figure.getElementById(ctx.principalId);
	if (!el) return null;
	if (shape === 'cercle') {
		if (!isCircleByRadius(el)) return null;
		const radius = fixedNumber(el.radius);
		return radius === null ? null : { radius, start: 0, sweep: 2 * Math.PI };
	}
	if (!isArcByAngles(el)) return null;
	const radius = fixedNumber(el.radius);
	const start = fixedNumber(el.startAngle);
	const end = fixedNumber(el.endAngle);
	if (radius === null || start === null || end === null) return null;
	// Balayage ramené dans [0, 2π), comme le tracé (`buildArcSVGPath`) : un arc
	// tourne toujours dans le sens trigonométrique, de `debut` à `fin`.
	const sweep = (((end - start) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
	return { radius, start, sweep };
}

function buildCompasRegle(ctx: ChoreographyCtx, shape: 'cercle' | 'arc'): ChoreographyResult {
	const { figure, args, principalId } = ctx;
	if (!args.named?.has('rayon') || args.ids.length !== 1) return noChoreography(principalId);
	const read0 = readShape(ctx, shape);
	if (!read0) return noChoreography(principalId);
	const { radius, start, sweep } = read0;
	const O = args.coords[0];

	const read = readMm(radius);
	if (read < 0) {
		throw new ChoreographyError(
			`Rayon de ${formatCm(read)} cm : un rayon se prend positif sur la règle.`
		);
	}
	if (read === 0) {
		throw new ChoreographyError("Rayon nul : il n'y a rien à prendre sur la règle.");
	}
	if (read > RULER_LENGTH) {
		throw new ChoreographyError(
			`Rayon de ${formatCm(read)} cm : trop grand pour la règle de ${RULER_LENGTH} cm, choisissez un rayon plus petit.`
		);
	}
	const cm = formatCm(read);

	// Règle à part : bord gradué horizontal sous le cercle, 0 à r centrés sous O.
	const ruler = { x: O.x - radius / 2, y: O.y - radius - RULER_GAP, rotation: 0 };

	const nameO = role(figure, args.ids[0], 'le centre');
	figure.hideElement(principalId);

	const subSteps: SubStep[] = [
		{
			kind: 'instrument-move',
			instrument: 'ruler',
			instrumentTarget: ruler,
			compassRadius: 0,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: 'On pose la règle graduée à côté de la figure'
		},
		{
			kind: 'compass-measure',
			instrument: 'compass',
			secondaryInstrument: 'ruler',
			instrumentTarget: ruler,
			compassRadius: radius,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `On ouvre le compas : pointe sur le 0, mine sur la graduation ${cm} cm`
		},
		{
			kind: 'compass-draw',
			instrument: 'compass',
			instrumentTarget: { x: O.x, y: O.y, rotation: (start * 180) / Math.PI },
			compassRadius: radius,
			geometricDistance: radius * Math.abs(sweep),
			animateDrawableIds: [principalId],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `Pointe ${en(nameO)}, on trace ${shape === 'cercle' ? 'le cercle' : 'l’arc'} de rayon ${cm} cm`
		}
	];

	return {
		subSteps,
		produced: { principal: principalId, charnieres: [], traces: [] }
	};
}

const DESCRIPTION =
	'On pose la règle graduée à côté de la figure, on ouvre le compas du 0 à la graduation du rayon, puis on le pique au centre et on trace. Rayon fixé seulement (`rayon=3`) ; sinon tracé ordinaire.';

export const VOIES_CERCLE_MESURE: readonly Voie[] = [
	{
		id: 'compas_regle',
		nom_humain: 'Compas ouvert sur la règle graduée',
		source: 'Construction du cycle 3',
		description: DESCRIPTION,
		defaut: true,
		choreography: ((ctx) => buildCompasRegle(ctx, 'cercle')) satisfies ChoreographyFn
	}
];

export const VOIES_ARC_MESURE: readonly Voie[] = [
	{
		id: 'compas_regle',
		nom_humain: 'Compas ouvert sur la règle graduée',
		source: 'Construction du cycle 3',
		description: DESCRIPTION,
		defaut: true,
		choreography: ((ctx) => buildCompasRegle(ctx, 'arc')) satisfies ChoreographyFn
	}
];
