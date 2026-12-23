/**
 * SRS Instance Generator
 * ======================
 *
 * Generates QuestionInstances for template-based SRS cards.
 *
 * For SRS, we generate a NEW instance with a random seed at each review.
 * This provides variety and prevents memorization of specific values.
 *
 * Workflow:
 * 1. User reviews a card (template-based)
 * 2. Generate new instance with random seed
 * 3. Display FlashCard with new instance
 * 4. User grades the card
 * 5. FSRS updates stats (same template, different instance)
 *
 * This is different from the Test system where instances are pre-generated
 * with a fixed seed for reproducibility.
 */

import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { asChoiceInstance, mayBeChoice } from '#lib/questions/choice-from-errors.ts';
import { seedForVariation } from '#lib/questions/series-draw.ts';
import { randomIndex, type RandomSource } from '#lib/utils/random.ts';
import type { GenerationResult, QuestionTemplate, QuestionInstance } from '#lib/questions/types.ts';

// Types

/** Réglages du tirage d'une carte */
export interface SRSGenerationOptions {
	/** Séance en QCM (chantier `revision-qcm`) : la question en QCM quand elle le peut */
	asChoice?: boolean;
	/** Source du hasard (tests) ; par défaut `Math.random` */
	random?: RandomSource;
}

// Constantes

/** Graines tirées de 0 à cette borne (exclue), comme avant le QCM */
const SEED_RANGE = 1000000;

/** Tirages essayés pour obtenir un QCM avant de garder la question en saisie */
const MAX_CHOICE_DRAWS = 5;

/**
 * Generate instance for SRS review
 *
 * Uses a random seed to create variety at each review.
 *
 * Séance en QCM (`asChoice`, chantier `revision-qcm`, phase 0 validée par
 * David le 2026-12-17) : Q3, on tire une variation qui peut se poser en QCM
 * (`mayBeChoice`), puis la question tirée devient un QCM (`asChoiceInstance`,
 * comme en série) ; Q2, aucune variation possible ou aucun tirage utilisable
 * → la question reste en saisie.
 *
 * @param template - Question template
 * @returns Instance generation result
 */
export function generateSRSInstance(
	template: QuestionTemplate,
	options: SRSGenerationOptions = {}
): GenerationResult {
	const random = options.random ?? Math.random;
	if (options.asChoice) return generateChoiceInstance(template, random);
	return generateInstance(template, randomSeed(random));
}

/** Graine d'un tirage */
function randomSeed(random: RandomSource): number {
	return Math.floor(random() * SEED_RANGE);
}

/**
 * Question en QCM si possible : variation tirée parmi celles qui le peuvent ;
 * tirage qui ne donne pas de QCM (erreurs prévues égales à la bonne réponse sur
 * ces nombres…) → on retire, puis on garde la première question tirée, en saisie ;
 * aucune génération réussie → tirage ordinaire, toutes variations confondues.
 */
function generateChoiceInstance(
	template: QuestionTemplate,
	random: RandomSource
): GenerationResult {
	const eligible = (template.variations ?? []).flatMap((variation, index) =>
		mayBeChoice(variation, template.shared?.statement) ? [index] : []
	);
	if (eligible.length === 0) return generateInstance(template, randomSeed(random));

	let typed: GenerationResult | null = null;
	for (let draw = 0; draw < MAX_CHOICE_DRAWS; draw++) {
		const variationIndex = eligible[randomIndex(eligible.length, random)];
		const seed = seedForVariation(template, variationIndex, random) ?? randomSeed(random);
		const result = generateInstance(template, seed);
		if (!result.success) {
			typed ??= result;
			continue;
		}
		const choice = asChoiceInstance(result.instance, seed);
		if (choice) return { ...result, instance: choice };
		if (!typed?.success) typed = result;
	}
	// Aucun tirage réussi : un tirage ordinaire, sur toutes les variations
	return typed?.success ? typed : generateInstance(template, randomSeed(random));
}

/**
 * Generate multiple instances for preview/testing
 *
 * Useful for previewing how a template will look in SRS.
 *
 * @param template - Question template
 * @param count - Number of instances to generate (default: 5)
 * @returns Array of instances
 */
export function generateSRSPreviewInstances(
	template: QuestionTemplate,
	count: number = 5
): QuestionInstance[] {
	const instances: QuestionInstance[] = [];

	for (let i = 0; i < count; i++) {
		const result = generateSRSInstance(template);

		if (result.success && result.instance) {
			instances.push(result.instance);
		}
	}

	return instances;
}

/**
 * Validate template for SRS use
 *
 * Checks if a template is suitable for spaced repetition:
 * - Must be published
 * - Must have valid variations
 * - Must generate instances successfully
 *
 * @param template - Question template
 * @returns Validation result
 */
export function validateTemplateForSRS(template: QuestionTemplate): {
	isValid: boolean;
	errors: string[];
} {
	const errors: string[] = [];

	// Must be published
	if (template.status !== 'published') {
		errors.push('Template must be published for SRS use');
	}

	// Must have variations
	if (!template.variations || template.variations.length === 0) {
		errors.push('Template must have at least one variation');
	}

	// Try generating an instance
	try {
		const result = generateSRSInstance(template);

		if (!result.success) {
			errors.push(`Instance generation failed: ${result.errors?.join(', ')}`);
		}
	} catch (error) {
		errors.push(
			`Instance generation error: ${error instanceof Error ? error.message : 'Unknown error'}`
		);
	}

	return {
		isValid: errors.length === 0,
		errors
	};
}
