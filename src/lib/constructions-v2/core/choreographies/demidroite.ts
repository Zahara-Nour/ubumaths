/**
 * G4 — angle de mesure donnée au rapporteur (voie `@mesure`).
 *
 * `x = demidroite(O, A, angle=50) @mesure` :
 *   SS1 — rapporteur centré en O, son 0 sur [OA) (retourné si l'angle est
 *         négatif, sens des aiguilles d'une montre) ;
 *   SS2 — le crayon va en face de la graduation 50, juste hors du rapporteur ;
 *   SS3 — un repère P y est marqué ;
 *   SS4 — la règle joint O et P : la demi-droite se trace.
 *
 * Le repère suit O et A (point d'appui de la demi-droite, ramené à la
 * distance du bord du rapporteur) : il reste sur la demi-droite quand on
 * bouge la figure. Angle nul ou de plus de 180° en valeur absolue : erreur
 * (le rapporteur ne le lit pas). Sans `angle=`, la voie ne s'applique pas.
 */

import {
	ChoreographyError,
	type ChoreographyFn,
	type ChoreographyResult,
	type SubStep,
	type Voie
} from './types';
import { de, labelAux, nom, role } from './names';
import { formatDeg } from './graduations';
import { noChoreography } from './regle-graduee';
import { PROTRACTOR_RADIUS } from '../../constants';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isInfinityParam, isScalarRef } from '#lib/geometry-core/types/geo-value.ts';
import { isRay, isRotatedPoint } from '#lib/geometry-core/types/elements.ts';

/** Repère juste hors du bord du rapporteur (comme `bissectrice @mesure`). */
const REPERE_DISTANCE = PROTRACTOR_RADIUS + 0.3;
/** Longueur du trait tracé à la règle depuis O (la demi-droite apparaît ensuite entière). */
const TRACE_LENGTH = Math.max(REPERE_DISTANCE + 2, 7);
/** Tolérance des comparaisons (degrés). */
const EPS = 1e-9;

/** Angle en degrés dans ]-180 ; 180]. */
function normalizeDeg(value: number): number {
	let d = value % 360;
	if (d > 180) d -= 360;
	if (d <= -180) d += 360;
	return d;
}

const rapporteurChoreography: ChoreographyFn = (ctx): ChoreographyResult => {
	const { figure, args, principalId } = ctx;
	if (!args.named?.has('angle') || args.ids.length !== 2) return noChoreography(principalId);
	const ray = figure.getElementById(principalId);
	if (!ray || !isRay(ray)) return noChoreography(principalId);
	const support = figure.getElementById(ray.throughId);
	if (!support || !isRotatedPoint(support) || support.centerId !== ray.originId)
		return noChoreography(principalId);
	const [Oid, Aid] = args.ids;
	const [O, A] = args.coords;

	// Angle tel que le script le donne (curseur : sa valeur au moment du tracé).
	const angleRad = isScalarRef(support.angle)
		? figure.getScalarValue(support.angle.scalarRef)
		: isInfinityParam(support.angle)
			? undefined
			: geoToNumber(support.angle);
	if (angleRad === undefined || !Number.isFinite(angleRad)) return noChoreography(principalId);
	const angleDeg = (angleRad * 180) / Math.PI;
	if (Math.abs(angleDeg) < EPS) {
		throw new ChoreographyError(
			'Angle de 0° : la demi-droite serait le côté de départ lui-même, il n’y a rien à construire au rapporteur.'
		);
	}
	if (Math.abs(angleDeg) > 180 + EPS) {
		const other = angleDeg > 0 ? angleDeg - 360 : angleDeg + 360;
		if (Math.abs(other) < EPS) {
			throw new ChoreographyError(
				`Angle de ${formatDeg(angleDeg)}° : un tour complet ramène la demi-droite sur le côté de départ, il n’y a rien à construire au rapporteur.`
			);
		}
		throw new ChoreographyError(
			`Angle de ${formatDeg(angleDeg)}° : le rapporteur ne va que jusqu’à 180°, écrivez angle=${formatDeg(other).replace(',', '.')}.`
		);
	}
	const shown = formatDeg(Math.abs(angleDeg));

	// Corps du rapporteur côté trigonométrique de sa base : retourné quand
	// l'angle se compte dans le sens des aiguilles d'une montre.
	const sideRad = Math.atan2(A.y - O.y, A.x - O.x);
	const sideDeg = (sideRad * 180) / Math.PI;
	const rotation = angleDeg < 0 ? (sideDeg > 0 ? sideDeg - 180 : sideDeg + 180) : sideDeg;
	const dirRad = sideRad + angleRad;
	const ux = Math.cos(dirRad);
	const uy = Math.sin(dirRad);

	// Noms lus avant de cacher la demi-droite.
	const nO = role(figure, Oid, 'le sommet');
	const nA = role(figure, Aid, '');
	const side = nO.name && nA.name ? `[${nO.name}${nA.name})` : 'le côté de départ';

	// Repère P et bout du trait : le point d'appui (image de A, à |OA| de O)
	// ramené à la bonne distance de O ; ils suivent O et A.
	const distOA = figure.createScalarDistance(Oid, Aid);
	const repereFactor = figure.createScalarExpression(
		(v) => REPERE_DISTANCE / (v.get(distOA) || 1),
		[distOA]
	);
	const traceFactor = figure.createScalarExpression(
		(v) => TRACE_LENGTH / (v.get(distOA) || 1),
		[distOA]
	);
	const P = figure.createDilatedPoint(ray.throughId, Oid, { scalarRef: repereFactor });
	figure.hideElement(P);
	const nP = labelAux(ctx, P, 'P');
	const traceEnd = figure.createDilatedPoint(ray.throughId, Oid, { scalarRef: traceFactor });
	figure.hideElement(traceEnd);
	const trace = figure.createSegment(Oid, traceEnd);
	figure.hideElement(trace);

	figure.hideElement(principalId);

	const subSteps: SubStep[] = [
		{
			kind: 'instrument-move',
			instrument: 'protractor',
			instrumentTarget: { x: O.x, y: O.y, rotation },
			compassRadius: 0,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `On place le centre du rapporteur sur ${nom(nO)}, le 0 sur ${side}`
		},
		{
			kind: 'instrument-move',
			instrument: 'pencil',
			secondaryInstrument: 'protractor',
			instrumentTarget: {
				x: O.x + ux * REPERE_DISTANCE,
				y: O.y + uy * REPERE_DISTANCE,
				rotation: 0
			},
			compassRadius: 0,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `On repère la graduation ${shown}°`
		},
		{
			kind: 'point-fade-in',
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [P],
			animateLineIds: [],
			instruction: `On marque un repère ${nP} en face de ${shown}°`
		},
		{
			kind: 'ruler-trace',
			instrument: 'ruler',
			secondaryInstrument: 'pencil',
			instrumentTarget: { x: O.x, y: O.y, rotation: normalizeDeg((dirRad * 180) / Math.PI) },
			geometricDistance: TRACE_LENGTH,
			animateDrawableIds: [trace],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `Règle ${de(nO)} à ${nP} : on trace la demi-droite`
		}
	];

	return {
		subSteps,
		produced: {
			principal: principalId,
			charnieres: [P],
			traces: [],
			hiddenSupport: [trace, traceEnd, distOA, repereFactor, traceFactor]
		}
	};
};

export const VOIES_DEMIDROITE_MESURE: readonly Voie[] = [
	{
		id: 'rapporteur',
		nom_humain: 'Au rapporteur',
		source: 'Construction de 6e',
		description:
			'`demidroite(O, A, angle=50)` : on pose le centre du rapporteur sur `O`, le 0 sur `[OA)`, on marque un repère `P` en face de la graduation 50 et on trace `[OP)` à la règle. Angle négatif : rapporteur retourné, de l’autre côté de `[OA)`. Sans `angle=`, tracé ordinaire.',
		defaut: true,
		choreography: rapporteurChoreography
	}
];
