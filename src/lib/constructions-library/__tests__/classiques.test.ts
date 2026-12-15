/**
 * Les constructions classiques de la bibliothèque (chantier
 * constructions-bibliotheque, lots 1 à 4) : champs dans les bornes de l'API,
 * rangs dans l'ordre, chaque script joué jusqu'au bout sans erreur ni point
 * indéfini, et chaque chorégraphie annoncée réellement jouée.
 */
import { describe, expect, it } from 'vitest';
import { ConstructionExecutor } from '#lib/constructions-v2/core/executor.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isPointElement, isText } from '#lib/geometry-core/types/elements.ts';
import { CLASSIC_CONSTRUCTIONS, LOT_1_CONSTRUCTIONS } from '../classiques.ts';
import { LOT_2_CONSTRUCTIONS } from '../classiques-lot2.ts';
import { LOT_3_CONSTRUCTIONS } from '../classiques-lot3.ts';
import { LOT_4_CONSTRUCTIONS } from '../classiques-lot4.ts';
import { LIBRARY_GRADES } from '../library.ts';

// ===== Types =====

/** Une chorégraphie attendue : builtin appelé, contrainte et voie jouée. */
interface ExpectedChoreography {
	builtin: string;
	constraint: 'euclide' | 'equerre' | 'mesure';
	method: string;
}

// ===== Constantes =====

/** `arc(C, rayon=r, debut=a, fin=b)` écrit en dur dans un script. */
const HARD_ARC = /arc\((\w+), rayon=([\d.]+), debut=(-?[\d.]+), fin=(-?[\d.]+)\)/g;

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

/** Chorégraphie que chaque construction annonce (composées comprises, quand elles en jouent une). */
const EXPECTED: Record<string, ExpectedChoreography[]> = {
	'4bba7f7d-4686-4621-b46c-3564a6c5b531': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'6d4d2b3d-22d1-4940-a05c-290a87d7825f': [],
	'ae175c26-e5e0-447e-965a-eef3e98f98db': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'6d07626f-67fa-4618-b8a2-f589a2084efd': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'256db0d4-7c34-4c69-99f7-2c2956ac8a21': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'c91893ae-6f23-454d-a945-c58da29aff3d': [
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' }
	],
	'06c45311-bf7f-4e58-9d36-b43fc11049c7': [
		{ builtin: 'parallele', constraint: 'equerre', method: 'double_perpendiculaire' }
	],
	'1a791b3d-a984-4bef-a4a9-e3f8e29abc5f': [
		{ builtin: 'mediatrice', constraint: 'mesure', method: 'regle_equerre' }
	],
	'db7ad6cc-83fa-448d-b87a-36f4d6d4133a': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'3c118b05-6ea1-442f-bb3f-dfc40a19324c': [
		{ builtin: 'bissectrice', constraint: 'mesure', method: 'rapporteur' }
	],
	'a57ebd52-501f-46b0-8c85-944cc3b3de22': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' }
	],
	'260f44db-fc9f-4450-9d2b-ed6a8c0fc45f': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'b31a7631-f7eb-4826-924d-7215e5670a33': [
		{ builtin: 'perpendiculaire', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'f483023a-61f2-44a1-a536-c0707da561e0': [
		{ builtin: 'perpendiculaire', constraint: 'euclide', method: 'rayon_libre' }
	],
	'a567c282-cc76-4e23-a164-a95bca99cb97': [
		{ builtin: 'parallele', constraint: 'euclide', method: 'double_perpendiculaire' }
	],
	'f48b6417-ae44-419e-9714-37f485106fe0': [
		{ builtin: 'parallele', constraint: 'euclide', method: 'parallelogramme' }
	],
	'e2c2f66c-695a-49a6-a8ae-55b27a018ef7': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'cercles_rayon_ab' }
	],
	'6296e855-aa7d-49bd-b8ee-413ccfbaaab0': [
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'4fb7ae5c-770c-4c1a-8e0d-bb6cca28328b': [
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arc_milieu' }
	],
	'5db9823c-b1cb-419c-a460-081974a98e65': [
		{ builtin: 'transporte', constraint: 'euclide', method: 'compas_report' }
	],
	'604633bf-8a22-4d1e-a03b-145e7018c6a4': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'4472e248-9617-4e70-8c9b-cb6a2663f7d3': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'2fb791a3-8b63-4dc3-ab30-9b53e90bfa10': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'232afba3-a271-436b-a847-85d234163418': [
		{ builtin: 'cercle_circonscrit', constraint: 'euclide', method: 'mediatrices' }
	],
	'a7f5aad2-5d8c-417f-8791-53b738cdf08c': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	// ----- Lot 2 -----
	'47a658d7-b55b-417b-8ffd-405cb61e300a': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'57594049-2cd7-4190-8917-9202ca2e9034': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' }
	],
	'b92e0f04-5487-4f7e-b8e7-75296e60a10a': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'ad63714a-3cb0-4108-bf2a-17ddf8f70898': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'72cb038a-9f5e-4801-886a-730085b0a1d0': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'fb6f5a28-fdc8-41fc-bb60-72927b818abc': [
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' }
	],
	'f20cd3cf-a67b-419a-b47c-8f90020c6728': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'arc', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'arc', constraint: 'mesure', method: 'compas_regle' }
	],
	'a66be89e-5473-421f-9539-8fe5c42bea72': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'arc', constraint: 'mesure', method: 'compas_regle' }
	],
	'59055e78-c068-4566-926a-268843734cdb': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'5fd68e30-ec60-486f-b21b-64869de5300f': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'6aaec69e-5380-40fa-837d-a94d3930ae06': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' }
	],
	'c2208533-7cf1-4d0b-ac3d-46ff210ec6f2': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' }
	],
	'36652b8a-f24d-4fe0-bd90-445763bc4199': [
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	// ----- Lot 3 -----
	'112ea073-d594-45d8-a9c0-c79ff0b097ac': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'079a88c2-a7b9-4339-975e-c6c8f50ee9e0': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'e695e12f-c4d4-4ee5-ba32-b4b7c70a7ecd': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'9b5a83d9-ba06-491d-b8bf-1fe14b01a44c': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'8d6fde56-b369-41d1-8f2a-b1567f60f0a8': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'arc', constraint: 'mesure', method: 'compas_regle' }
	],
	'906a6a31-8296-40d7-bf1c-e3fa82c1bac6': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'7d839705-4140-41e0-8413-adbb40b1fe68': [
		{ builtin: 'transporte', constraint: 'euclide', method: 'compas_report' },
		{ builtin: 'transporte', constraint: 'euclide', method: 'compas_report' }
	],
	'9f41a264-08a5-4744-ba1c-9baea9c40d4b': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'e45bb5d5-bfc8-4a20-97e1-157ad5b05ea9': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'143c1c3d-8066-416a-a1c2-e3be601d75c5': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'4de69f13-9120-4dcb-89ea-5d6664ee9cdb': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'1243357e-b83b-469b-b477-439b36b42d15': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'8ac7ada9-c5f6-481b-aaea-2f23493f7fef': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'30e1deb6-a3d4-40f2-9c24-fcfbad95c1c3': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'arc', constraint: 'mesure', method: 'compas_regle' }
	],
	'464e3a1f-f407-4421-ac39-b4fae52c5aca': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'6a0cf0c8-95cc-419f-998a-0a8803d4a0c5': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'03848c69-e774-4628-b4e7-fa7681eb9088': [
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'1c3fd305-4478-453d-bef8-779643a57a9a': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'2a958320-f195-44cf-bd76-cad2dc52a5dc': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'7c2e2294-0204-45c9-9d09-302400e50a06': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'a10abb91-e1ae-4d84-b007-cb783b5b3cd2': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'5a543f63-7a6a-4c42-adb5-20a36a5cd92d': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'9bf5411e-44e3-4484-9f69-f2a5605db85d': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' }
	],
	'a25c2e41-ad57-485a-9ee8-5583a2f5095b': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' }
	],
	'58691140-de2f-4484-8e4f-00e1f40ca559': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' }
	],
	'8efbfb66-2be3-493b-ad36-4eb440184a08': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'2380e2cc-ea59-4a80-bf07-db38f084f578': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	// ----- Lot 4 -----
	'aa8b0631-44d4-48f7-930e-fb70e2ef0cd9': [],
	'5ef5f17e-afa3-4f7c-bf33-c7a158f66b51': [],
	'faa9449e-b5e8-48bb-8ef0-217e3d62d723': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'e6cb88ce-ed68-4737-bc5c-35954de0059f': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' }
	],
	'd160231d-45d9-4791-a80c-43d567326482': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'2f123457-4069-45dc-a993-0ff16c8a8b54': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'77aed3aa-5ea5-4ad7-b5e3-56dd75fad7c4': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' }
	],
	'1de5ee03-88d3-4fcc-8be7-27e2fa642d2e': [],
	'7cce1553-84ec-42eb-b60f-95c6006d77cb': [],
	'3b62daaf-e64a-4150-ba33-ae0b372dcb74': [
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'ce183c4f-b796-4635-92ba-1d2862519a9c': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'e6315759-2974-4764-b42b-701f770ec8b6': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'72dc9b58-cfa3-4764-8472-0983f3e523ec': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'040949e2-d53f-47d6-8359-e57343ea6c04': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' }
	],
	'5d06f06c-6a3d-430b-b883-71b6d3131d24': [
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' },
		{ builtin: 'point', constraint: 'euclide', method: 'report_compas' }
	],
	'373eaac4-54bd-4d08-88af-db7ad6db66fe': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'e1faacaa-dad0-4608-aba3-620ea1e1c186': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'fa37a435-352b-451f-83d8-893a9ce1f5e9': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'demidroite', constraint: 'mesure', method: 'rapporteur' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'094bcb53-ed3e-41fe-bf65-5c6ce3f623b5': [
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'point', constraint: 'mesure', method: 'regle_graduee' },
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'ae3cf8d4-79af-4bf5-869a-a817dd05ee90': [
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'cercle', constraint: 'mesure', method: 'compas_regle' }
	],
	'1edb1e12-b4e0-4fa9-8340-9d9b71ac6174': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' },
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' },
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' }
	]
};

// ===== Functions =====

/** Joue le script jusqu'au bout ; rend l'exécuteur. */
function play(dsl: string): { exec: ConstructionExecutor; steps: number } {
	const exec = new ConstructionExecutor();
	exec.load(dsl);
	let steps = 0;
	while (exec.step()) steps++;
	return { exec, steps };
}

/**
 * Points visibles sans nom qui flottent sur la figure finale. Un point sans nom (ni
 * étiquette affichée, ni texte posé dessus comme `texte(_m, "M′")`) n'est admis que
 * s'il est confondu avec un point nommé (pied de l'équerre sous H…), ou si c'est un
 * croisement d'arcs posé sur un trait visible (médiatrice gardée avec `+arcs`).
 */
function floatingPoints(exec: ConstructionExecutor): string[] {
	const fig = exec.figure;
	const elements = fig.getAllElements();
	const at = (id: string): { x: number; y: number } | null => {
		const p = fig.getPosition(id);
		return p ? { x: geoToNumber(p.x), y: geoToNumber(p.y) } : null;
	};
	const anchored = new Set(
		elements.flatMap((el) => (isText(el) && el.visible && el.anchorId ? [el.anchorId] : []))
	);
	const named = elements.filter(
		(el) => isPointElement(el) && el.visible && el.label && !el.labelHidden
	);
	// Traits visibles : deux points, et le domaine du paramètre (segment [0, 1], demi-droite [0, ∞)).
	const strokes = elements.flatMap((el) => {
		if (!el.visible) return [];
		if (el.type === 'segment') return [{ a: at(el.startId), b: at(el.endId), min: 0, max: 1 }];
		if (el.type === 'line')
			return [{ a: at(el.point1Id), b: at(el.point2Id), min: -Infinity, max: Infinity }];
		if (el.type === 'ray')
			return [{ a: at(el.originId), b: at(el.throughId), min: 0, max: Infinity }];
		return [];
	});
	const onStroke = (p: { x: number; y: number }) =>
		strokes.some(({ a, b, min, max }) => {
			if (!a || !b) return false;
			const ux = b.x - a.x;
			const uy = b.y - a.y;
			const len = Math.hypot(ux, uy);
			if (len < 1e-9) return false;
			if (Math.abs(ux * (p.y - a.y) - uy * (p.x - a.x)) / len > 1e-6) return false;
			const t = (ux * (p.x - a.x) + uy * (p.y - a.y)) / (len * len);
			return t >= min - 1e-9 && t <= max + 1e-9;
		});
	return elements
		.filter((el) => isPointElement(el) && el.visible)
		.filter((el) => (!el.label || el.labelHidden) && !anchored.has(el.id))
		.flatMap((el) => {
			const p = at(el.id);
			if (!p) return [];
			const onNamed = named.some((n) => {
				const q = at(n.id);
				return q !== null && Math.hypot(q.x - p.x, q.y - p.y) < 1e-6;
			});
			// Croisement d'arcs gardé (`+arcs`) : admis seulement sur une droite tracée.
			const keptCrossing = el.type === 'intersectionCC' && onStroke(p);
			return onNamed || keptCrossing ? [] : [`(${p.x.toFixed(2)}, ${p.y.toFixed(2)})`];
		});
}

/** Chorégraphies jouées : (builtin, contrainte, voie) de chaque instruction décorée. */
function playedChoreographies(exec: ConstructionExecutor): ExpectedChoreography[] {
	const played: ExpectedChoreography[] = [];
	for (const entry of exec.plan) {
		if (!entry.isStatementBoundary || !entry.voie || !entry.decoratorTriple) continue;
		const st = entry.statement;
		if (st.kind !== 'assignment' || st.value.kind !== 'call') continue;
		const constraint = entry.decoratorTriple.contrainte;
		if (constraint === 'direct') continue;
		played.push({ builtin: st.value.name, constraint, method: entry.voie.id });
	}
	return played;
}

// ===== Tests =====

describe('CLASSIC_CONSTRUCTIONS — champs', () => {
	it('compte 86 constructions : 25 au lot 1, 13 au lot 2, 27 au lot 3, 21 au lot 4', () => {
		expect(LOT_1_CONSTRUCTIONS).toHaveLength(25);
		expect(LOT_2_CONSTRUCTIONS).toHaveLength(13);
		expect(LOT_3_CONSTRUCTIONS).toHaveLength(27);
		expect(LOT_4_CONSTRUCTIONS).toHaveLength(21);
		expect(CLASSIC_CONSTRUCTIONS).toHaveLength(86);
	});

	it('rangées par niveau : le rang ne redescend jamais d’un niveau au précédent', () => {
		// Hors programme (null) après tous les niveaux.
		const order: readonly (string | null)[] = [
			'CE1',
			'CE2',
			'CM1',
			'CM2',
			'6',
			'5',
			'4',
			'3',
			null
		];
		const levels = CLASSIC_CONSTRUCTIONS.map((c) => order.indexOf(c.grade));
		for (const l of levels) expect(l).toBeGreaterThanOrEqual(0);
		for (let i = 1; i < levels.length; i++) {
			expect(levels[i], CLASSIC_CONSTRUCTIONS[i].title).toBeGreaterThanOrEqual(levels[i - 1]);
		}
	});

	it('ids uniques, au format UUID', () => {
		const ids = CLASSIC_CONSTRUCTIONS.map((c) => c.id);
		expect(new Set(ids).size).toBe(ids.length);
		for (const id of ids) expect(id).toMatch(UUID);
	});

	it('rangs entiers, uniques, et la bibliothèque rangée par rang', () => {
		const ranks = CLASSIC_CONSTRUCTIONS.map((c) => c.rank);
		for (const r of ranks) expect(Number.isInteger(r)).toBe(true);
		for (let i = 1; i < ranks.length; i++) expect(ranks[i]).toBeGreaterThan(ranks[i - 1]);
	});

	it('titres uniques et dans les bornes, descriptions et scripts aussi', () => {
		const titles = CLASSIC_CONSTRUCTIONS.map((c) => c.title);
		expect(new Set(titles).size).toBe(titles.length);
		for (const c of CLASSIC_CONSTRUCTIONS) {
			expect(c.title.length, c.title).toBeGreaterThan(0);
			expect(c.title.length, c.title).toBeLessThanOrEqual(200);
			expect(c.description.length, c.title).toBeGreaterThan(0);
			expect(c.description.length, c.title).toBeLessThanOrEqual(2000);
			expect(c.dsl.length, c.title).toBeLessThanOrEqual(50_000);
			if (c.grade !== null) expect(LIBRARY_GRADES).toContain(c.grade);
		}
	});

	it('chaque construction a sa chorégraphie attendue déclarée', () => {
		expect(Object.keys(EXPECTED).sort()).toEqual(CLASSIC_CONSTRUCTIONS.map((c) => c.id).sort());
	});
});

describe('CLASSIC_CONSTRUCTIONS — scripts', () => {
	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : se joue jusqu’au bout, tous les points définis',
		(_title, c) => {
			const { exec, steps } = play(c.dsl);
			expect(exec.loadError?.message ?? null).toBeNull();
			expect(steps).toBeGreaterThan(5);

			for (const el of exec.figure.getAllElements()) {
				const p = exec.figure.getPosition(el.id);
				if (!p) continue;
				expect(Number.isFinite(geoToNumber(p.x)), el.label ?? el.id).toBe(true);
				expect(Number.isFinite(geoToNumber(p.y)), el.label ?? el.id).toBe(true);
			}
		}
	);

	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : commence par une consigne et numérote ses étapes',
		(_title, c) => {
			const firstLine = c.dsl.split('\n').find((l) => l.trim() !== '' && !l.trim().startsWith('#'));
			expect(firstLine).toMatch(/^@instruction\("/);
			expect(c.dsl).toMatch(/@instruction\("1\. /);
		}
	);

	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : joue la chorégraphie annoncée',
		(_title, c) => {
			const expected = EXPECTED[c.id];
			for (const e of expected) {
				// Le décorateur de contrainte est écrit dans le script…
				expect(c.dsl).toMatch(
					new RegExp(`\\b${e.builtin}\\((?:[^()]|\\([^()]*\\))*\\) @${e.constraint}\\b`)
				);
			}
			// …et la voie est bien celle que le moteur joue.
			const { exec } = play(c.dsl);
			expect(exec.loadError).toBeNull();
			const played = playedChoreographies(exec);
			// Liste ENTIÈRE, dans l'ordre : une seconde chorégraphie qui change de voie fait rougir.
			expect(played).toEqual(expected);
		}
	);

	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : aucun point sans nom ne flotte sur la figure finale',
		(_title, c) => {
			const { exec } = play(c.dsl);
			expect(floatingPoints(exec)).toEqual([]);
		}
	);

	it.each(
		CLASSIC_CONSTRUCTIONS.filter((c) => c.dsl.match(HARD_ARC)).map((c) => [c.title, c] as const)
	)('%s : chaque arc écrit en dur passe par un point de la figure', (_title, c) => {
		const arcs = [...c.dsl.matchAll(HARD_ARC)];
		expect(arcs.length).toBeGreaterThan(0);
		const { exec } = play(c.dsl);
		const points = exec.figure.getAllElements().flatMap((el) => {
			const pos = exec.figure.getPosition(el.id);
			if (!el.label || !pos) return [];
			return [{ label: el.label, x: geoToNumber(pos.x), y: geoToNumber(pos.y) }];
		});
		for (const [text, centreLabel, r, start, end] of arcs) {
			const centre = points.find((p) => p.label === centreLabel);
			expect(centre, text).toBeDefined();
			if (!centre) continue;
			// Le point visé (mesure prise, ou report) est sur l'arc : à la distance r du
			// centre, dans le secteur [debut, fin] (degrés, à un demi-degré près).
			const onArc = points.some((p) => {
				if (p.label === centreLabel) return false;
				const d = Math.hypot(p.x - centre.x, p.y - centre.y);
				if (Math.abs(d - Number(r)) > 0.01) return false;
				const angle = (Math.atan2(p.y - centre.y, p.x - centre.x) * 180) / Math.PI;
				return [angle - 360, angle, angle + 360].some(
					(a) => a >= Number(start) - 0.5 && a <= Number(end) + 0.5
				);
			});
			expect(onArc, `${text} ne passe par aucun point de la figure`).toBe(true);
		}
	});
});
