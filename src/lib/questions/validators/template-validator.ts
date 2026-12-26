/**
 * Template Validator
 * ==================
 *
 * Validates question template structure and syntax.
 *
 * @module questions/validators/template-validator
 */

import { hasVariationToFill } from '#lib/ubumark/parser/variation-table-parser.ts';
import type { QuestionTemplate, QuestionVariation, SharedVariationDefaults } from '../types';
import { getQuestionType } from '../types';
import { hasCourseCardBackSource } from '../course-card';
import { findRulesSufficeBlanksWithoutRules } from '../rules-suffice';
import { assumptionCollisionMessage, findAssumptionCollisions } from '../answer-assumptions';
import { choiceAnswerCountErrors } from './choice-answer-count';
import { assignBlankIndices } from '../generator/assign-blank-indices';
import { hasCollectionToBuild } from '#lib/ubumark/parser/collection-parser.ts';
import { hasMonnaieToBuild } from '#lib/ubumark/parser/monnaie-parser.ts';
import { hasLineToPlace } from '#lib/ubumark/parser/number-line-parser.ts';
import { hasHorlogeToPlace } from '#lib/ubumark/parser/horloge-parser.ts';
import { hasStatChartToPlace } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { hasCourbeToPlace } from '#lib/ubumark/parser/courbe-parser.ts';
import { hasTrigCircleToPlace } from '#lib/ubumark/parser/trig-circle-parser.ts';
import { hasTortueToProgram } from '#lib/ubumark/parser/tortue-parser.ts';
import { hasCalculToProgram } from '#lib/ubumark/parser/calcul-parser.ts';
import { hasPythonAEcrire } from '#lib/ubumark/parser/python-a-ecrire-parser.ts';
import { hasSchemaBarresACompleter } from '#lib/ubumark/parser/schema-barres-parser.ts';
import { hasRobotToProduce } from '#lib/ubumark/parser/robot-parser.ts';
import { hasLabyrintheAParcourir } from '#lib/ubumark/parser/labyrinthe-parser.ts';
import { hasGrilleARayer } from '#lib/ubumark/parser/rayer-parser.ts';
import { hasGrilleATraverser } from '#lib/ubumark/parser/traverser-parser.ts';
import { hasYohakuARemplir } from '#lib/ubumark/parser/yohaku-parser.ts';
import { hasTableurARemplir } from '#lib/ubumark/parser/tableur-parser.ts';
import { hasEchiquierAConstruire } from '#lib/ubumark/parser/echiquier-parser.ts';
import { hasMotifAConstruire } from '#lib/ubumark/parser/motif-parser.ts';
import { hasRangerToPlace } from '#lib/ubumark/parser/ranger-parser.ts';
import { hasAssocierToPlace } from '#lib/ubumark/parser/associer-parser.ts';
import { hasTrousToPlace } from '#lib/ubumark/parser/trous-parser.ts';
import { hasPartageToColorier } from '#lib/ubumark/parser/partage-parser.ts';
import {
	hasCubesToBuild,
	hasPatronsToBuild,
	hasSolidesToBuild
} from '#lib/ubumark/parser/espace-parser.ts';
import { WORK_FIGURE_ALONE_MESSAGE } from '#lib/ubumark/parser/construction-parser.ts';

/**
 * Validate a question template
 *
 * Checks:
 * - Required fields are present
 * - Variations array has at least 1 element
 * - Each variation is valid
 * - Type-specific fields are valid
 * - Syntax of special expressions
 * - Field consistency
 *
 * @param template - Question template to validate
 * @returns Array of error messages (empty if valid)
 */
export function validateTemplate(template: QuestionTemplate): string[] {
	const errors: string[] = [];

	// Required fields
	if (!template.grades || template.grades.length === 0) {
		errors.push('Missing required field: grades');
	}

	// Validate variations array
	if (!template.variations || template.variations.length === 0) {
		errors.push('Missing required field: variations (at least 1 variation required)');
		// Cannot continue validation without variations
		return errors;
	}

	// Type for type-specific checks (carte de cours : marqueur explicite)
	const inferredType = getQuestionType({ options: template.options });

	// Validate each variation (pass shared defaults for merged field checks)
	template.variations.forEach((variation, index) => {
		const variationErrors = validateVariation(variation, inferredType, index, template.shared);
		errors.push(...variationErrors);
	});

	// Case choix : exactement une bonne réponse, au moins une avec `plusieurs: oui` (V1)
	errors.push(...choiceAnswerCountErrors(template));

	// Hypothèses de l'énoncé : jamais sur une variable tirée (ADR 0012)
	for (const name of findAssumptionCollisions(template.options?.answerAssumptions, template)) {
		errors.push(assumptionCollisionMessage(name));
	}

	// Rangement : `theme` et `domain` ne sont plus exigés (le modèle se range dans l'arbre
	// des notions par `classification_node_id`, facultatif — ADR 0035). Seul le niveau reste.
	if (template.level == null || template.level < 0) {
		errors.push('level must be a non-negative integer');
	}

	// Délai (s'il est présent) : une ligne lue en base porte `null` pour
	// « pas de délai », et `null <= 0` vaut `true` → `!= null` écarte les deux
	if (template.delay != null && template.delay <= 0) {
		errors.push('delay must be positive');
	}

	return errors;
}

/**
 * Validate a single question variation
 *
 * @param variation - Variation to validate
 * @param questionType - Question type from template
 * @param index - Variation index (for error messages)
 * @param shared - Shared defaults (for merged field checks like statement)
 * @returns Array of error messages
 */
function validateVariation(
	variation: QuestionVariation,
	questionType: string,
	index: number,
	shared?: SharedVariationDefaults
): string[] {
	const errors: string[] = [];
	const prefix = `Variation ${index + 1}:`;

	// Validate statement (now a TemplateMarkdown string, can fall back to shared)
	const hasOwnStatement =
		typeof variation.statement === 'string' && variation.statement.trim().length > 0;
	const hasSharedStatement =
		typeof shared?.statement === 'string' && shared.statement.trim().length > 0;
	if (!hasOwnStatement && !hasSharedStatement) {
		if (typeof variation.statement !== 'string') {
			errors.push(`${prefix} Missing required field: statement`);
		} else {
			errors.push(`${prefix} Statement cannot be empty`);
		}
	}

	// rulesSuffice sans aucune règle : toute réponse serait juste
	for (const blankIndex of findRulesSufficeBlanksWithoutRules(variation, shared)) {
		errors.push(
			`${prefix} blank ${blankIndex + 1} has rulesSuffice but no validationRules (every answer would be accepted)`
		);
	}

	// Validate correction (if present, now a QuestionCorrection object)
	if (variation.correction !== undefined) {
		if (typeof variation.correction !== 'object' || variation.correction === null) {
			errors.push(
				`${prefix} Correction must be an object with feedback, steps and/or generatedSteps`
			);
		} else {
			const { feedback, steps, generatedSteps } = variation.correction;
			// At least one content channel must be present for a non-empty correction.
			// Mode A = `steps` (manual) ; Mode B = `generatedSteps` (declarative).
			if (!feedback && !steps && !generatedSteps) {
				errors.push(`${prefix} Correction must have at least feedback, steps or generatedSteps`);
			}
		}
	}

	// Q36 (D4) : la réponse d'une intégrale à bornes est un nombre, sans forme à demander
	const generatedSteps = (variation.correction ?? shared?.correction)?.generatedSteps;
	if (
		generatedSteps?.kind === 'integrate' &&
		generatedSteps.definite !== undefined &&
		generatedSteps.finalForm !== undefined
	) {
		errors.push(`${prefix} generatedSteps.finalForm is not allowed on a definite integral`);
	}

	// Validate variable names (no duplicates within variation)
	if (variation.variables) {
		const varNames = new Set<string>();
		for (const variable of variation.variables) {
			if (!variable.name) {
				errors.push(`${prefix} Variable must have a name`);
			} else if (varNames.has(variable.name)) {
				errors.push(`${prefix} Duplicate variable name: ${variable.name}`);
			} else {
				varNames.add(variable.name);
			}

			if (!variable.expression) {
				errors.push(`${prefix} Variable "${variable.name}" must have an expression`);
			}
		}
	}

	// Type-specific validation (per-variation)
	switch (questionType) {
		case 'fill_in_blanks':
			errors.push(...parametricPlacementErrors(variation, prefix, shared));
			// Un bloc ```operation à remplir porte sa propre case (sa réponse vient du calcul),
			// un bloc ```figure-a-completer aussi (la figure de l'élève), un bloc ```collection
			// ou ```monnaie à construire aussi (sa réponse est sa valeur), une droite ou une horloge
			// à placer aussi, un diagramme en barres à construire aussi, des étiquettes à ranger aussi, des éléments à associer aussi, un texte à trous aussi,
			// une figure à colorier aussi,
			// un assemblage de cubes à geste aussi, un patron à geste aussi, un repère à points
			// à placer aussi, un cercle trigonométrique à points à placer aussi, un tableau de
			// signes à compléter aussi (ses cellules cachées), un programme tortue, de calcul ou Python aussi
			if (
				(!variation.blanks || variation.blanks.length === 0) &&
				!hasOperationToFill(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasCollectionToBuild(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasMonnaieToBuild(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasLineToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasHorlogeToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasStatChartToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasCourbeToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasTrigCircleToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasTortueToProgram(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasCalculToProgram(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasRobotToProduce(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasLabyrintheAParcourir(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasGrilleARayer(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasGrilleATraverser(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasYohakuARemplir(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasTableurARemplir(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasEchiquierAConstruire(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasMotifAConstruire(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasPythonAEcrire(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasSchemaBarresACompleter(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasRangerToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasAssocierToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasTrousToPlace(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasPartageToColorier(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasCubesToBuild(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasPatronsToBuild(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasSolidesToBuild(String(variation.statement ?? shared?.statement ?? '')) &&
				!hasVariationToFill(String(variation.statement ?? shared?.statement ?? '')) &&
				!/^\s*>?\s*```figure-a-completer\s*$/m.test(
					String(variation.statement ?? shared?.statement ?? '')
				)
			) {
				// Une figure de travail porte une case, mais jamais notée : le dire quand
				// l'énoncé n'en a pas d'autre (sinon, seul blanks[] manque)
				const numbered = assignBlankIndices(String(variation.statement ?? shared?.statement ?? ''));
				const workFigureCount = Object.keys(numbered.workFigureBlanks ?? {}).length;
				const workFigureOnly = workFigureCount > 0 && workFigureCount === numbered.totalBlanks;
				errors.push(
					`${prefix} ${workFigureOnly ? WORK_FIGURE_ALONE_MESSAGE : 'fill_in_blanks requires blanks[]'}`
				);
			}
			break;

		case 'course_card': {
			// Carte de cours : aucune case ; le verso (correction) est obligatoire
			if ((variation.blanks?.length ?? 0) > 0) {
				errors.push(`${prefix} course_card cannot have blanks[]`);
			}
			const correction = variation.correction ?? shared?.correction;
			if (!hasCourseCardBackSource(correction)) {
				errors.push(
					`${prefix} course_card requires a correction (verso): non-empty steps or generatedSteps`
				);
			}
			break;
		}
	}

	return errors;
}

/**
 * Case « droite-parametrique » posée ailleurs que seule dans un bloc `$$?$$` : l'élève
 * n'aurait qu'un champ, jamais les trois lignes, et aucune réponse ne serait juste
 */
function parametricPlacementErrors(
	variation: QuestionVariation,
	prefix: string,
	shared?: SharedVariationDefaults
): string[] {
	const blanks = variation.blanks ?? [];
	const defaultKind =
		variation.blankDefaults?.answerKind ?? shared?.blankDefaults?.answerKind ?? undefined;
	if (!blanks.some((blank) => (blank.answerKind ?? defaultKind) === 'droite-parametrique')) {
		return [];
	}
	const { statement } = assignBlankIndices(String(variation.statement ?? shared?.statement ?? ''));
	return blanks.flatMap((blank, i) => {
		if ((blank.answerKind ?? defaultKind) !== 'droite-parametrique') return [];
		const alone = new RegExp(`\\$\\$\\s*\\\\placeholder\\[${i}\\]\\{\\}\\s*\\$\\$`);
		return alone.test(statement)
			? []
			: [`${prefix} case ${i + 1} (droite paramétrique) : à poser seule dans un bloc $$?$$`];
	});
}

/** Énoncé avec un bloc ```operation à remplir (pas `cases: aucune` ni `cases: termes`) */
function hasOperationToFill(statement: string): boolean {
	// En retrait ou cité compris : le générateur dira qu'il doit être au premier niveau
	const blocks = statement.split(/^\s*>?\s*```operation\s*$/m).slice(1);
	return blocks.some((rest) => {
		const body = rest.replace(/^\n/, '').split(/^\s*>?\s*```\s*$|^\s*$/m)[0] ?? '';
		return !/^\s*cases\s*:\s*(aucune|termes)\s*$/im.test(body);
	});
}

/**
 * Check if template is valid (no errors)
 */
export function isValidTemplate(template: QuestionTemplate): boolean {
	return validateTemplate(template).length === 0;
}
