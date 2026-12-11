/**
 * G1 — longueur donnée reportée à la règle graduée (voie `@mesure`).
 *
 * `segment(A, longueur=5, direction=B) @mesure` (aussi `angle=`, `vecteur=`) :
 *   SS1 — la règle se pose, son 0 sur A, le long de la direction ;
 *   SS2 — le crayon va à la graduation 5, la règle reste en place ;
 *   SS3 — l'extrémité apparaît ;
 *   SS4 — le segment se trace le long de la règle.
 *
 * `M = point(A, longueur=5, direction=B) @mesure` : SS1 à SS3, sans trait
 * (report d'une distance, symétrique à l'équerre).
 *
 * Le 0 se pose toujours sur A (point de départ du script), quelle que soit
 * la direction. La longueur est lue au millimètre pour la consigne ; le
 * point, lui, est à la longueur exacte. Sans `longueur=` (`segment(A, B)
 * @mesure`), la voie ne s'applique pas : aucune sous-étape, tracé ordinaire.
 */

import {
	ChoreographyError,
	type ChoreographyCtx,
	type ChoreographyFn,
	type ChoreographyResult,
	type SubStep,
	type Voie
} from './types';
import { de, nom, role } from './names';
import { RULER_LENGTH, formatCm, readMm } from './graduations';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isSegment } from '#lib/geometry-core/types/elements.ts';

/** Voie qui ne s'applique pas : le tracé ordinaire prend le relais. */
export function noChoreography(principalId: string): ChoreographyResult {
	return { subSteps: [], produced: { principal: principalId, charnieres: [], traces: [] } };
}

function buildRegleGraduee(ctx: ChoreographyCtx, withTrace: boolean): ChoreographyResult {
	const { figure, args, principalId } = ctx;
	if (!args.named?.has('longueur') || args.ids.length !== 1) return noChoreography(principalId);
	const Aid = args.ids[0];
	const A = args.coords[0];

	// Extrémité : celle que le builtin crée (segment) ou le point lui-même.
	let Eid = principalId;
	if (withTrace) {
		const seg = figure.getElementById(principalId);
		if (!seg || !isSegment(seg) || seg.startId !== Aid) return noChoreography(principalId);
		Eid = seg.endId;
	}
	const Epos = figure.getPosition(Eid);
	if (!Epos) return noChoreography(principalId);
	const E = { x: geoToNumber(Epos.x), y: geoToNumber(Epos.y) };

	const length = Math.hypot(E.x - A.x, E.y - A.y);
	const read = readMm(length);
	const what = withTrace ? 'Segment' : 'Report';
	if (read === 0) {
		throw new ChoreographyError(`${what} de longueur nulle : il n'y a rien à reporter à la règle.`);
	}
	if (read > RULER_LENGTH) {
		throw new ChoreographyError(
			`${what} de ${formatCm(read)} cm : trop long pour la règle de ${RULER_LENGTH} cm, choisissez une longueur plus petite.`
		);
	}
	const cm = formatCm(read);
	const rotation = (Math.atan2(E.y - A.y, E.x - A.x) * 180) / Math.PI;

	// Noms lus avant de cacher quoi que ce soit (un élément caché n'a pas de nom affiché).
	const nameA = role(figure, Aid, 'le point de départ');
	const nameE = role(figure, Eid, '');

	figure.hideElement(Eid);
	if (withTrace) figure.hideElement(principalId);

	const subSteps: SubStep[] = [
		{
			kind: 'instrument-move',
			instrument: 'ruler',
			instrumentTarget: { x: A.x, y: A.y, rotation },
			compassRadius: 0,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `On place le 0 de la règle sur ${nom(nameA)}`
		},
		{
			kind: 'instrument-move',
			instrument: 'pencil',
			secondaryInstrument: 'ruler',
			instrumentTarget: { x: E.x, y: E.y, rotation: 0 },
			compassRadius: 0,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `On marque la graduation ${cm} cm`
		},
		{
			kind: 'point-fade-in',
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [Eid],
			animateLineIds: [],
			instruction: `${nameE.name ?? 'Ce point'} est à ${cm} cm ${de(nameA)}`
		}
	];
	if (withTrace) {
		subSteps.push({
			kind: 'ruler-trace',
			instrument: 'ruler',
			secondaryInstrument: 'pencil',
			instrumentTarget: { x: A.x, y: A.y, rotation },
			geometricDistance: length,
			animateDrawableIds: [principalId],
			animatePointIds: [],
			animateLineIds: [],
			instruction: 'On trace le segment à la règle'
		});
	}

	return {
		subSteps,
		produced: {
			principal: principalId,
			// Extrémité du segment : gardée comme le builtin la crée (visible).
			charnieres: withTrace ? [Eid] : [],
			traces: []
		}
	};
}

const segmentChoreography: ChoreographyFn = (ctx) => buildRegleGraduee(ctx, true);
const pointChoreography: ChoreographyFn = (ctx) => buildRegleGraduee(ctx, false);

const SOURCE = 'Construction du cycle 2';

export const VOIES_SEGMENT_MESURE: readonly Voie[] = [
	{
		id: 'regle_graduee',
		nom_humain: 'À la règle graduée',
		source: SOURCE,
		description:
			'`segment(A, longueur=L, direction=B)` (ou `angle=`, `vecteur=`) : on pose le 0 de la règle sur `A` le long de la direction, on marque la graduation `L`, puis on trace le segment. Sans `longueur=`, tracé ordinaire.',
		defaut: true,
		choreography: segmentChoreography
	}
];

export const VOIES_POINT_MESURE: readonly Voie[] = [
	{
		id: 'regle_graduee',
		nom_humain: 'À la règle graduée',
		source: SOURCE,
		description:
			'`point(A, longueur=L, direction=B)` (ou `angle=`, `vecteur=`) : on pose le 0 de la règle sur `A` le long de la direction et on marque le point à la graduation `L`. Sans `longueur=`, le point apparaît comme d’ordinaire.',
		defaut: true,
		choreography: pointChoreography
	}
];
