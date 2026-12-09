/**
 * Boîte à outils de la page « Blocs » (journal `blockly-playground`, étape 1 validée le
 * 2026-12-09) : uniquement des blocs que `executerProgramme` sait exécuter (`BLOCS_PROGRAMME`,
 * ADR 0039). Chaque entrée porte une ombre, pour que l'élève voie une valeur à changer.
 *
 * Pas encore : fonctions, « demander un nombre ».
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
	listes: '#553D70'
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

export const PROGRAMME_TOOLBOX = {
	kind: 'categoryToolbox',
	contents: [
		{
			kind: 'category',
			name: 'Afficher',
			colour: COULEURS_CALCUL.afficher,
			contents: [{ kind: 'block', type: 'text_print', inputs: { TEXT: texte('Bonjour') } }]
		},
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
		TORTUE
	]
} as const;
