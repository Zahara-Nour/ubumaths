/**
 * Master registry of construction choreographies.
 *
 * Maps `builtin → contrainte → list of voies`. Selected at runtime by the
 * `ConstructionExecutor` via `resolveDecorators` (see `resolve.ts`).
 *
 * Adding a new builtin to the registry :
 *   1. Create `<builtin>.ts` exposing `VOIES_<BUILTIN>_<CONTRAINTE>`.
 *   2. Reference it below.
 *   3. Add documentation source/description to each voie.
 *   4. Implement the `choreography` function (Phase 4 work).
 *
 * Adding a new constraint to an existing builtin :
 *   1. Add a new `VOIES_<BUILTIN>_<CONSTRAINT>` export.
 *   2. Reference it in the same row below.
 */

import type { ChoreographyRegistry } from './types';
import { VOIES_MEDIATRICE_EUCLIDE, VOIES_MEDIATRICE_MESURE } from './mediatrice';
import { VOIES_BISSECTRICE_EUCLIDE, VOIES_BISSECTRICE_MESURE } from './bissectrice';
import { VOIES_PARALLELE_EUCLIDE, VOIES_PARALLELE_EQUERRE } from './parallele';
import { VOIES_PERPENDICULAIRE_EUCLIDE, VOIES_PERPENDICULAIRE_EQUERRE } from './perpendiculaire';
import { VOIES_CERCLE_CIRCONSCRIT_EUCLIDE } from './cercle_circonscrit';
import { VOIES_TRANSPORTE_EUCLIDE } from './transporte';
import { VOIES_MILIEU_MESURE } from './milieu';
import { VOIES_TRIANGLE_EQUILATERAL_EUCLIDE } from './triangle_equilateral';
import { VOIES_POINT_MESURE, VOIES_SEGMENT_MESURE } from './regle-graduee';
import { VOIES_ARC_MESURE, VOIES_CERCLE_MESURE } from './compas-regle';
import { VOIES_POINT_EUCLIDE } from './report-compas';
import { VOIES_DEMIDROITE_MESURE } from './demidroite';

export const REGISTRY: ChoreographyRegistry = {
	mediatrice: {
		direct: undefined,
		euclide: VOIES_MEDIATRICE_EUCLIDE,
		equerre: undefined,
		mesure: VOIES_MEDIATRICE_MESURE
	},
	bissectrice: {
		direct: undefined,
		euclide: VOIES_BISSECTRICE_EUCLIDE,
		equerre: undefined,
		mesure: VOIES_BISSECTRICE_MESURE
	},
	parallele: {
		direct: undefined,
		euclide: VOIES_PARALLELE_EUCLIDE,
		equerre: VOIES_PARALLELE_EQUERRE,
		mesure: undefined
	},
	perpendiculaire: {
		direct: undefined,
		euclide: VOIES_PERPENDICULAIRE_EUCLIDE,
		equerre: VOIES_PERPENDICULAIRE_EQUERRE,
		mesure: undefined
	},
	cercle_circonscrit: {
		direct: undefined,
		euclide: VOIES_CERCLE_CIRCONSCRIT_EUCLIDE,
		equerre: undefined,
		mesure: undefined
	},
	transporte: {
		direct: undefined,
		euclide: VOIES_TRANSPORTE_EUCLIDE,
		equerre: undefined,
		mesure: undefined
	},
	milieu: {
		direct: undefined,
		euclide: undefined,
		equerre: undefined,
		mesure: VOIES_MILIEU_MESURE
	},
	triangle_equilateral: {
		direct: undefined,
		euclide: VOIES_TRIANGLE_EQUILATERAL_EUCLIDE,
		equerre: undefined,
		mesure: undefined
	},
	// Gestes du lot 2 : chaque voie ne s'applique qu'à la forme qu'elle sait
	// animer (`longueur=`, `rayon=` fixé, `angle=`) ; sinon aucune sous-étape,
	// tracé ordinaire (sans erreur).
	point: {
		direct: undefined,
		euclide: VOIES_POINT_EUCLIDE,
		equerre: undefined,
		mesure: VOIES_POINT_MESURE
	},
	segment: {
		direct: undefined,
		euclide: undefined,
		equerre: undefined,
		mesure: VOIES_SEGMENT_MESURE
	},
	cercle: {
		direct: undefined,
		euclide: undefined,
		equerre: undefined,
		mesure: VOIES_CERCLE_MESURE
	},
	arc: {
		direct: undefined,
		euclide: undefined,
		equerre: undefined,
		mesure: VOIES_ARC_MESURE
	},
	demidroite: {
		direct: undefined,
		euclide: undefined,
		equerre: undefined,
		mesure: VOIES_DEMIDROITE_MESURE
	}
};

/** List of builtins that have at least one declared choreography (any constraint). */
export const CHOREOGRAPHED_BUILTINS: ReadonlySet<string> = new Set(Object.keys(REGISTRY));
