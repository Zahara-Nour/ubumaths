/**
 * Boîte à outils de la page « Blocs » (journal `blockly-playground`, étape 1 validée le
 * 2026-12-09) : uniquement des blocs que `executerProgramme` sait exécuter (`BLOCS_PROGRAMME`,
 * ADR 0039). Chaque entrée porte une ombre, pour que l'élève voie une valeur à changer.
 *
 * Fonctions : catégorie dynamique de Blockly (`PROCEDURE`), journal `blockly-suites` (2026-12-10).
 * « Demander un nombre » (même journal) : boîte de la page seulement (`PROGRAMME_TOOLBOX`) ; les
 * exercices ont `PROGRAMME_TOOLBOX_EXERCICE`, sans lui.
 *
 * Sans import de Blockly : se charge partout.
 */

import { CATEGORIE_DES_VARIABLES, COULEURS_CALCUL } from '../calcul/toolbox';
import { TORTUE } from '../tortue/toolbox';

// =============================================================================
// Constantes
// =============================================================================

/** Couleurs des catégories propres à la page (même saturation que les autres). */
export const COULEURS_PROGRAMME = {
	texte: '#70603D',
	listes: '#553D70',
	fonctions: '#703D6A'
} as const;

/** Catégorie dynamique des fonctions de Blockly : « pour … », « pour … rendre », les appels. */
export const CATEGORIE_DES_FONCTIONS = {
	kind: 'category',
	name: 'Fonctions',
	colour: COULEURS_PROGRAMME.fonctions,
	custom: 'PROCEDURE'
} as const;

function nombre(valeur: number) {
	return { shadow: { type: 'math_number', fields: { NUM: valeur } } } as const;
}

function texte(valeur: string) {
	return { shadow: { type: 'text', fields: { TEXT: valeur } } } as const;
}

function comparaison(op: 'EQ' | 'NEQ' | 'LT' | 'LTE' | 'GT' | 'GTE') {
	return {
		kind: 'block',
		type: 'logic_compare',
		fields: { OP: op },
		inputs: { A: nombre(0), B: nombre(10) }
	} as const;
}

function operation(op: 'ADD' | 'MINUS' | 'MULTIPLY' | 'DIVIDE' | 'POWER', b: number) {
	return {
		kind: 'block',
		type: 'math_arithmetic',
		fields: { OP: op },
		inputs: { A: nombre(1), B: nombre(b) }
	} as const;
}

const AFFICHER = { kind: 'block', type: 'text_print', inputs: { TEXT: texte('Bonjour') } } as const;

const DEMANDER = {
	kind: 'block',
	type: 'demander_nombre',
	inputs: { QUESTION: texte('Un nombre ?') }
} as const;

/** Catégories communes, après « Afficher ». */
const SUITE = [
	{
		kind: 'category',
		name: 'Calcul',
		colour: COULEURS_CALCUL.calcul,
		contents: [
			{ kind: 'block', type: 'math_number', fields: { NUM: 0 } },
			operation('ADD', 2),
			operation('MINUS', 2),
			operation('MULTIPLY', 2),
			operation('DIVIDE', 2),
			operation('POWER', 2),
			{ kind: 'block', type: 'math_modulo', inputs: { DIVIDEND: nombre(7), DIVISOR: nombre(2) } },
			{ kind: 'block', type: 'math_random_int', inputs: { FROM: nombre(1), TO: nombre(6) } }
		]
	},
	CATEGORIE_DES_VARIABLES,
	{
		kind: 'category',
		name: 'Conditions',
		colour: COULEURS_CALCUL.conditions,
		contents: [
			{ kind: 'block', type: 'controls_if' },
			{ kind: 'block', type: 'controls_if', extraState: { hasElse: true } },
			comparaison('EQ'),
			comparaison('NEQ'),
			comparaison('LT'),
			comparaison('LTE'),
			comparaison('GT'),
			comparaison('GTE'),
			{ kind: 'block', type: 'logic_operation', fields: { OP: 'AND' } },
			{ kind: 'block', type: 'logic_operation', fields: { OP: 'OR' } },
			{ kind: 'block', type: 'logic_negate' },
			{ kind: 'block', type: 'logic_boolean', fields: { BOOL: 'TRUE' } }
		]
	},
	{
		kind: 'category',
		name: 'Boucles',
		colour: COULEURS_CALCUL.boucles,
		contents: [
			{ kind: 'block', type: 'controls_repeat_ext', inputs: { TIMES: nombre(10) } },
			{
				kind: 'block',
				type: 'controls_for',
				inputs: { FROM: nombre(1), TO: nombre(10), BY: nombre(1) }
			},
			{ kind: 'block', type: 'controls_whileUntil', fields: { MODE: 'UNTIL' } },
			{ kind: 'block', type: 'controls_whileUntil', fields: { MODE: 'WHILE' } }
		]
	},
	{
		kind: 'category',
		name: 'Texte',
		colour: COULEURS_PROGRAMME.texte,
		contents: [
			{ kind: 'block', type: 'text', fields: { TEXT: '' } },
			{
				kind: 'block',
				type: 'text_join',
				extraState: { itemCount: 2 },
				inputs: { ADD0: texte('a = '), ADD1: nombre(1) }
			},
			{ kind: 'block', type: 'text_length', inputs: { VALUE: texte('abc') } }
		]
	},
	{
		kind: 'category',
		name: 'Listes',
		colour: COULEURS_PROGRAMME.listes,
		contents: [
			{ kind: 'block', type: 'lists_create_with', extraState: { itemCount: 0 } },
			{
				kind: 'block',
				type: 'lists_create_with',
				extraState: { itemCount: 3 },
				inputs: { ADD0: nombre(1), ADD1: nombre(2), ADD2: nombre(3) }
			},
			{ kind: 'block', type: 'liste_ajouter', inputs: { ELEMENT: nombre(1) } },
			{ kind: 'block', type: 'liste_element', inputs: { RANG: nombre(1) } },
			{ kind: 'block', type: 'lists_length' }
		]
	},
	CATEGORIE_DES_FONCTIONS,
	TORTUE
] as const;

/** Boîte de la page « Blocs » : « demander un nombre » compris. */
export const PROGRAMME_TOOLBOX = {
	kind: 'categoryToolbox',
	contents: [
		{
			kind: 'category',
			name: 'Afficher',
			colour: COULEURS_CALCUL.afficher,
			contents: [AFFICHER, DEMANDER]
		},
		...SUITE
	]
} as const;

/** Boîte des exercices : sans « demander un nombre » (une correction ne répond pas). */
export const PROGRAMME_TOOLBOX_EXERCICE = {
	kind: 'categoryToolbox',
	contents: [
		{ kind: 'category', name: 'Afficher', colour: COULEURS_CALCUL.afficher, contents: [AFFICHER] },
		...SUITE
	]
} as const;
