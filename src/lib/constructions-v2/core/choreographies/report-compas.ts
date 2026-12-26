/**
 * G3 — report d'une longueur au compas (voie `@euclide`).
 *
 * `E = point(A, longueur=distance(B, C), direction=D) @euclide` (aussi
 * `angle=`, `vecteur=`) :
 *   SS1 — le compas prend l'écartement [BC] : pointe en B, mine en C ;
 *   SS2 — même écartement, pointe en A : petit arc qui coupe [AD) ;
 *   SS3 — E apparaît au croisement.
 *
 * B ou C peut être A lui-même (carré : `longueur=distance(A, B)`). L'arc,
 * de 30° centré sur la direction de E, reste en trace `arc` (visible en
 * `@complet`). Sans `longueur=distance(B, C)` (`longueur=5`), la voie ne
 * s'applique pas : le point apparaît comme d'ordinaire.
 */

import {
	ChoreographyError,
	type ChoreographyFn,
	type ChoreographyResult,
	type SubStep,
	type TraceTag,
	type Voie
} from './types';
import { capitalize, en, nom, role } from './names';
import { noChoreography } from './regle-graduee';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { numeric } from '#lib/geometry-core/types/geo-value.ts';
import { isPointElement } from '#lib/geometry-core/types/elements.ts';

/** Ouverture du petit arc (30°, comme les arcs du triangle équilatéral). */
const ARC_SWEEP = Math.PI / 6;

/** Tolérance des comparaisons (unités math). */
const EPS = 1e-9;

const reportChoreography: ChoreographyFn = (ctx): ChoreographyResult => {
	const { figure, args, principalId } = ctx;
	const ref = args.named?.get('longueur')?.call;
	if (!ref || ref.name !== 'distance' || ref.ids.length !== 2 || args.ids.length !== 1)
		return noChoreography(principalId);
	const [Bid, Cid] = ref.ids;
	const Bel = Bid ? figure.getElementById(Bid) : undefined;
	const Cel = Cid ? figure.getElementById(Cid) : undefined;
	// distance(P, d) (point-droite) : pas un écartement de compas.
	if (!Bid || !Cid || !Bel || !Cel || !isPointElement(Bel) || !isPointElement(Cel))
		return noChoreography(principalId);
	const Bpos = figure.getPosition(Bid);
	const Cpos = figure.getPosition(Cid);
	const Epos = figure.getPosition(principalId);
	if (!Bpos || !Cpos || !Epos) return noChoreography(principalId);
	const B = { x: geoToNumber(Bpos.x), y: geoToNumber(Bpos.y) };
	const C = { x: geoToNumber(Cpos.x), y: geoToNumber(Cpos.y) };
	const E = { x: geoToNumber(Epos.x), y: geoToNumber(Epos.y) };
	const Aid = args.ids[0];
	const A = args.coords[0];

	const nB = role(figure, Bid, 'le premier point');
	const nC = role(figure, Cid, 'le second point');
	const radius = Math.hypot(C.x - B.x, C.y - B.y);
	if (radius < EPS) {
		// « confondus » dans tous les cas : les noms de repli sont au masculin.
		throw new ChoreographyError(
			`${capitalize(nom(nB))} et ${nom(nC)} sont confondus : il n'y a pas d'écartement à prendre au compas.`
		);
	}

	// Noms lus avant de cacher E (un élément caché n'a pas de nom affiché).
	const nA = role(figure, Aid, 'le point de départ');
	const nE = role(figure, principalId, '');
	const Did = args.named?.get('direction')?.id ?? null;
	const nD = role(figure, Did ?? undefined, '');
	const ray = nA.name && nD.name ? `[${nA.name}${nD.name})` : null;
	// Point déclaré caché (`visible=faux`) : l'arc seul est le geste (premier arc
	// d'un croisement) ; on ne marque rien, le point reste caché.
	const declaredHidden = figure.getElementById(principalId)?.visible === false;

	const dir = Math.atan2(E.y - A.y, E.x - A.x);
	const half = ARC_SWEEP / 2;
	const arc = figure.createArcByAngles(
		Aid,
		numeric(radius),
		numeric(dir - half),
		numeric(dir + half)
	);
	figure.hideElement(arc);
	figure.hideElement(principalId);

	const deg = (rad: number): number => (rad * 180) / Math.PI;
	const bc = nB.name && nC.name ? `${nB.name}${nC.name}` : null;
	const subSteps: SubStep[] = [
		{
			kind: 'compass-measure',
			instrument: 'compass',
			instrumentTarget: { x: B.x, y: B.y, rotation: deg(Math.atan2(C.y - B.y, C.x - B.x)) },
			compassRadius: radius,
			geometricDistance: 0,
			animateDrawableIds: [],
			animatePointIds: [],
			animateLineIds: [],
			instruction: bc
				? `On prend l’écartement ${bc} au compas`
				: 'On prend au compas l’écartement entre les deux points'
		},
		{
			kind: 'compass-draw',
			instrument: 'compass',
			instrumentTarget: { x: A.x, y: A.y, rotation: deg(dir - half) },
			compassRadius: radius,
			geometricDistance: radius * ARC_SWEEP,
			animateDrawableIds: [arc],
			animatePointIds: [],
			animateLineIds: [],
			instruction: `Pointe ${en(nA)}, même écartement, on trace un arc${ray ? ` qui coupe ${ray}` : ''}`
		},
		...(declaredHidden
			? []
			: [
					{
						kind: 'point-fade-in' as const,
						geometricDistance: 0,
						animateDrawableIds: [],
						animatePointIds: [principalId],
						animateLineIds: [],
						instruction: ray
							? `L’arc coupe ${ray}${nE.name ? ` en ${nE.name}` : ' : on marque le point'}`
							: `On marque ${nE.name ?? 'le point'} sur l’arc`
					}
				])
	];

	return {
		subSteps,
		produced: {
			principal: principalId,
			charnieres: [],
			traces: [arc],
			traceTags: new Map<string, TraceTag>([[arc, 'arc']]),
			principalHidden: declaredHidden
		}
	};
};

export const VOIES_POINT_EUCLIDE: readonly Voie[] = [
	{
		id: 'report_compas',
		nom_humain: 'Report au compas',
		source: 'Euclide, Éléments I.3',
		description:
			'`point(A, longueur=distance(B, C), direction=D)` : on prend l’écartement `[BC]` au compas, on pique en `A` et on trace un arc qui coupe `[AD)` ; le point est à leur croisement. `B` ou `C` peut être `A`. Sans `longueur=distance(…)`, le point apparaît comme d’ordinaire.',
		defaut: true,
		choreography: reportChoreography
	}
];
