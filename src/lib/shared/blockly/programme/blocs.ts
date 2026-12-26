/**
 * Blocs propres à la page « Blocs » : définitions Blockly des listes numérotées à partir de 1
 * (« ajouter … à la liste … », « élément n° … de … »), « demander un nombre » et aperçu Python du
 * programme.
 *
 * Ce fichier importe Blockly : seuls l'éditeur et les tests le chargent. L'interpréteur
 * (`interpreteur.ts`) n'en dépend pas et tourne sous Node : ne jamais le faire importer d'ici.
 *
 * Le code Python n'est qu'un aperçu montré à l'élève : le programme est exécuté par
 * `executerProgramme` (ADR 0039), jamais par ce code.
 */

import * as Blockly from 'blockly';
import { pythonGenerator, Order as OrdrePy } from 'blockly/python';
import { generateCode } from '../generators/index';
import { COULEURS_CALCUL } from '../calcul/toolbox';
import { COULEURS_PROGRAMME } from './toolbox';

// =============================================================================
// Constantes
// =============================================================================

/**
 * Textes des blocs génériques de Blockly réécrits pour la page (étape 1 validée le 2026-12-09) :
 * « pour i allant de … à … », « joindre ». Passés à `BlocklyWorkspace` (`textes`) par la page
 * seule : les autres espaces de travail gardent ceux de Blockly (revue de la PR 1b).
 */
export const MESSAGES_PROGRAMME: Readonly<Record<string, string>> = {
	CONTROLS_FOR_TITLE: 'pour %1 allant de %2 à %3 par pas de %4',
	CONTROLS_FOR_TOOLTIP:
		'La variable %1 prend chaque valeur, du début à la fin, en avançant du pas donné.',
	TEXT_JOIN_TITLE_CREATEWITH: 'joindre',
	// « renvoyer » plutôt que « retourner » (calque de `return`) : décision de David, 2026-12-10
	PROCEDURES_DEFRETURN_RETURN: 'renvoyer',
	TEXT_JOIN_TOOLTIP: 'Colle les morceaux bout à bout en un seul texte (les nombres sont écrits).'
};

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Définit les blocs de listes de la page et leurs générateurs Python. Idempotente ; à appeler
 * avant de créer un espace de travail ou de générer du code (jamais au chargement du module).
 */
export function definirBlocsProgramme(): void {
	if (Blockly.Blocks['liste_ajouter']) return;

	Blockly.common.defineBlocksWithJsonArray([
		{
			type: 'liste_ajouter',
			message0: 'ajouter %1 à la fin de la liste %2',
			args0: [
				{ type: 'input_value', name: 'ELEMENT' },
				{ type: 'input_value', name: 'LISTE', check: 'Array' }
			],
			inputsInline: true,
			previousStatement: null,
			nextStatement: null,
			colour: COULEURS_PROGRAMME.listes,
			tooltip: 'Ajoute un élément à la fin de la liste.'
		},
		{
			type: 'liste_element',
			message0: 'élément n° %1 de %2',
			args0: [
				{ type: 'input_value', name: 'RANG', check: 'Number' },
				{ type: 'input_value', name: 'LISTE', check: 'Array' }
			],
			inputsInline: true,
			output: null,
			colour: COULEURS_PROGRAMME.listes,
			tooltip: 'L’élément de la liste à ce rang ; le premier élément a le n° 1.'
		},
		{
			type: 'demander_nombre',
			message0: 'demander un nombre %1',
			args0: [{ type: 'input_value', name: 'QUESTION' }],
			inputsInline: true,
			output: 'Number',
			colour: COULEURS_CALCUL.afficher,
			tooltip: 'Le programme s’arrête, pose la question et attend un nombre.'
		}
	]);

	pythonGenerator.forBlock['liste_ajouter'] = (block, generateur) => {
		const element = generateur.valueToCode(block, 'ELEMENT', OrdrePy.NONE) || 'None';
		const liste = generateur.valueToCode(block, 'LISTE', OrdrePy.MEMBER) || '[]';
		return `${liste}.append(${element})\n`;
	};
	pythonGenerator.forBlock['liste_element'] = (block, generateur) => {
		const liste = generateur.valueToCode(block, 'LISTE', OrdrePy.MEMBER) || '[]';
		const rang = generateur.valueToCode(block, 'RANG', OrdrePy.ADDITIVE) || '1';
		// Python numérote à partir de 0 : un rang écrit en chiffres est converti directement
		const indice = /^\d+$/.test(rang) ? String(Number(rang) - 1) : `${rang} - 1`;
		return [`${liste}[${indice}]`, OrdrePy.MEMBER];
	};
	pythonGenerator.forBlock['demander_nombre'] = (block, generateur) => {
		const question = generateur.valueToCode(block, 'QUESTION', OrdrePy.NONE);
		// Texte écrit tel quel, suivi d'une espace comme dans la console (« n ? 4 ») ; sinon `str(…)`
		const argument = /^'.*'$/.test(question)
			? `${question.slice(0, -1)} '`
			: question
				? `str(${question}) + ' '`
				: '';
		return [`float(input(${argument}))`, OrdrePy.FUNCTION_CALL];
	};
}

/**
 * « ajouter 1 à x » : Blockly écrit `x = (x if isinstance(x, Number) else 0) + 1` (une variable
 * sans valeur vaut 0 chez lui) ; le moteur refuse une variable sans valeur, l'aperçu suit le
 * moteur. Posé le temps de `apercuPython` seulement : l'aperçu de la tortue n'en dépend pas.
 */
const ajouterA: (typeof pythonGenerator.forBlock)[string] = (block, generateur) => {
	const nom = generateur.getVariableName(String(block.getFieldValue('VAR')));
	const pas = generateur.valueToCode(block, 'DELTA', OrdrePy.ADDITIVE) || '0';
	return `${nom} = ${nom} + ${pas}\n`;
};

/**
 * Aperçu Python du programme, sans les lignes `x = None` que Blockly place en tête pour déclarer
 * les variables (Python n'en a pas besoin). Chaîne vide si rien n'est généré.
 */
export function apercuPython(espace: Blockly.Workspace): string {
	definirBlocsProgramme();
	// `generateCode` ne lit que les blocs : un espace sans affichage (tests) convient
	const avant = pythonGenerator.forBlock['math_change'];
	pythonGenerator.forBlock['math_change'] = ajouterA;
	let genere: ReturnType<typeof generateCode>;
	try {
		genere = generateCode(espace as Blockly.WorkspaceSvg, 'python');
	} finally {
		pythonGenerator.forBlock['math_change'] = avant;
	}
	if (!genere.success) return '';
	return (
		genere.code
			.split('\n')
			.filter((ligne) => !/^\w+ = None$/.test(ligne))
			.join('\n')
			// Blockly encode les lettres accentuées des noms (`carrés` → `carr_C3_A9s`) ; Python 3 les
			// accepte telles quelles. Suites UTF-8 de plusieurs octets seulement : `x_10` reste
			// `x_10` (revue de la PR 1b)
			.replace(/(?:_[C-F][0-9A-F](?:_[89AB][0-9A-F])+)+/g, decoderNom)
			.replace(/^\n+/, '')
			.replace(/\n{3,}/g, '\n\n')
			.trimEnd()
	);
}

/** `_C3_A9` → `é` ; une suite qui n'est pas de l'UTF-8 encodé reste telle quelle. */
function decoderNom(suite: string): string {
	try {
		return decodeURIComponent(suite.replaceAll('_', '%'));
	} catch {
		return suite;
	}
}
