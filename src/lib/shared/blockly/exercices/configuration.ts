/**
 * Configuration d'un exercice Blocs (journal `blockly-playground`, § 6) : ce que le prof fixe pour
 * que Chiphre vérifie seul le programme de l'élève.
 *
 * - **Cas** : des valeurs de départ (« n vaut 4 »), visibles ou cachés.
 * - **Mode `solution`** : le programme de l'élève est comparé à la solution du prof, lancée avec
 *   les mêmes valeurs (affichages, et dessin s'il y en a un).
 * - **Mode `affichages`** : le prof tape, pour chaque cas, les lignes que la console doit montrer.
 * - **Exigences** : vérifiées avant le résultat (boucle, condition, nombre de blocs, blocs
 *   interdits), comme `ast_requirements` des exercices Python.
 *
 * Sans dépendance à Blockly : sert au navigateur (formulaire) et au serveur (vérification).
 */

import { z } from 'zod';

import { BLOCS_PROGRAMME } from '../programme/interpreteur';

// =============================================================================
// Constantes
// =============================================================================

export const CAS_MAX = 20;
export const VARIABLES_DE_DEPART_MAX = 10;
export const ELEMENTS_DE_DEPART_MAX = 100;
export const LONGUEUR_VALEUR_MAX = 1_000;
export const LIGNES_ATTENDUES_MAX = 1_000;
export const LONGUEUR_NOM_MAX = 50;
export const BLOCS_MAX_EXIGENCE = 500;

/** Nom d'un bloc pour le prof (liste des blocs interdits) et pour l'élève (message). */
export const NOMS_DES_BLOCS: Readonly<Record<string, string>> = {
	text_print: 'afficher',
	variables_set: 'mettre … à',
	math_change: 'augmenter … de',
	controls_if: 'si',
	controls_repeat: 'répéter … fois',
	controls_repeat_ext: 'répéter … fois',
	controls_whileUntil: 'répéter jusqu’à / tant que',
	controls_for: 'pour … allant de … à',
	liste_ajouter: 'ajouter … à la liste',
	math_number: 'nombre',
	text: 'texte',
	logic_boolean: 'vrai / faux',
	variables_get: 'variable',
	math_arithmetic: 'calcul (+, −, ×, ÷, puissance)',
	math_modulo: 'reste de la division',
	math_random_int: 'nombre au hasard',
	logic_compare: 'comparaison',
	logic_operation: 'et / ou',
	logic_negate: 'non',
	text_join: 'joindre',
	text_length: 'longueur du texte',
	lists_create_with: 'créer une liste',
	lists_length: 'longueur de la liste',
	liste_element: 'élément n° … de la liste',
	tortue_avancer: 'avancer',
	tortue_reculer: 'reculer',
	tortue_gauche: 'tourner à gauche',
	tortue_droite: 'tourner à droite',
	tortue_lever_stylo: 'lever le stylo',
	tortue_baisser_stylo: 'baisser le stylo',
	procedures_defnoreturn: 'définir une fonction',
	procedures_defreturn: 'définir une fonction qui rend un résultat',
	procedures_callnoreturn: 'appeler une fonction',
	procedures_callreturn: 'résultat d’une fonction',
	procedures_ifreturn: 'si … renvoyer',
	demander_nombre: 'demander un nombre'
};

/** Nom français d'un bloc ; son type s'il n'en a pas (jamais pour un bloc du moteur, testé). */
export function nomDuBloc(type: string): string {
	return Object.hasOwn(NOMS_DES_BLOCS, type) ? NOMS_DES_BLOCS[type] : type;
}

// =============================================================================
// Schémas
// =============================================================================

const scalaireSchema = z.union([z.number(), z.string().max(LONGUEUR_VALEUR_MAX), z.boolean()]);

/** Valeur de départ : nombre, texte, vrai / faux, ou liste de ceux-ci (une seule profondeur). */
export const valeurDeDepartSchema = z.union([
	scalaireSchema,
	z.array(scalaireSchema).max(ELEMENTS_DE_DEPART_MAX)
]);

const valeursDeDepartSchema = z
	.record(z.string().min(1).max(LONGUEUR_NOM_MAX), valeurDeDepartSchema)
	.refine((valeurs) => Object.keys(valeurs).length <= VARIABLES_DE_DEPART_MAX, {
		message: `Au plus ${VARIABLES_DE_DEPART_MAX} variables de départ par cas.`
	});

export const casSchema = z.object({
	valeurs: valeursDeDepartSchema,
	cache: z.boolean(),
	/** Mode `affichages` seulement : lignes attendues dans la console. */
	affichages: z.array(z.string().max(LONGUEUR_VALEUR_MAX)).max(LIGNES_ATTENDUES_MAX).optional()
});

export const exigencesSchema = z.object({
	boucle: z.boolean(),
	condition: z.boolean(),
	/** Absente des exercices écrits avant les fonctions (2026-12-10) : faux. */
	fonction: z.boolean().default(false),
	blocsMax: z.number().int().min(1).max(BLOCS_MAX_EXIGENCE).nullable(),
	blocsInterdits: z
		.array(z.string().refine((type) => BLOCS_PROGRAMME.has(type), 'Bloc inconnu.'))
		.max(BLOCS_PROGRAMME.size)
});

export const configurationSchema = z
	.object({
		mode: z.enum(['solution', 'affichages']),
		cas: z.array(casSchema).min(1, 'Il faut au moins un cas.').max(CAS_MAX),
		exigences: exigencesSchema
	})
	.superRefine((configuration, ctx) => {
		if (configuration.cas.every((cas) => cas.cache)) {
			ctx.addIssue({
				code: 'custom',
				path: ['cas'],
				message: 'Au moins un cas doit être visible.'
			});
		}
		if (configuration.mode === 'affichages') {
			configuration.cas.forEach((cas, i) => {
				if (cas.affichages === undefined) {
					ctx.addIssue({
						code: 'custom',
						path: ['cas', i, 'affichages'],
						message: 'Écris ce que la console doit afficher.'
					});
				}
			});
		}
	});

// =============================================================================
// Types
// =============================================================================

export type ValeurDeDepart = z.infer<typeof valeurDeDepartSchema>;
export type CasExercice = z.infer<typeof casSchema>;
export type ExigencesExercice = z.infer<typeof exigencesSchema>;
export type ConfigurationExercice = z.infer<typeof configurationSchema>;
