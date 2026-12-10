/**
 * Multivue : les autres versions d'une question
 * =============================================
 *
 * Forme « En classe », réglage « Multivue » (chantier `multivue`, idée 2 du
 * chantier `inspiration`, phase 0 validée par David le 2026-12-10) : l'écran
 * se coupe en 2 ou 3 cases A / B / C, une par rangée d'élèves. Chaque case
 * montre la même question avec d'autres nombres.
 *
 * - Les versions B et C : même modèle, MÊME variation, autres nombres ; jamais
 *   le doublon d'une autre version (mêmes empreintes que le tirage d'une série,
 *   `questionFingerprints`).
 * - Graines tirées de celle de la question A : « Mêmes nombres pour tous »
 *   redonne aussi B et C ; « Recommencer » (nouvelle question A) en tire d'autres.
 * - Carte de cours, question sans tirage, modèle qui ne donne pas assez de
 *   questions différentes : moins de versions que demandé. La projection montre
 *   alors la question une seule fois, pour toute la classe.
 * - Case de la question A en QCM (idée 4) : les autres aussi quand leur tirage
 *   le permet.
 */

import { asChoiceInstance, isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import {
	emptySeen,
	isSeen,
	questionFingerprints,
	remember,
	seedForVariation,
	type DrawnQuestion,
	type Generate
} from '#lib/questions/series-draw.ts';
import {
	isCourseCard,
	type QuestionInstance,
	type QuestionTemplate
} from '#lib/questions/types.ts';
import { createRandomSource } from '#lib/utils/random.ts';

// Constantes
/** Plus grand nombre de versions d'une question (A, B, C) */
export const MAX_VIEWS = 3;

/**
 * Générations essayées pour une version avant d'abandonner. Plus bas que pour
 * une série (50) : les versions sont tirées pour chaque question En classe,
 * même au réglage 1, et une question sans tirage les épuiserait toutes.
 */
const MAX_GENERATIONS_PER_VIEW = 10;

/** Mêlée à la graine de A : la suite des versions ne rejoue pas celle de la ligne */
const VIEWS_SALT = 0x5eed;

// Functions
/**
 * Jusqu'à `count` autres versions de la question tirée (B, puis C), dans
 * l'ordre ; s'arrête à la première qui manque (génération en échec, plus de
 * question neuve). Carte de cours : aucune.
 */
export function drawOtherViews(
	template: QuestionTemplate,
	question: DrawnQuestion,
	count: number,
	generate: Generate
): QuestionInstance[] {
	if (count <= 0 || isCourseCard(template)) return [];
	const variationIndex = question.instance.selectedVariationIndex ?? 0;
	const asChoice = isAnsweredAsChoice(question.instance);
	const random = createRandomSource((question.seed ^ VIEWS_SALT) >>> 0);
	const seen = emptySeen();
	remember(questionFingerprints(template, question.instance), seen);
	const views: QuestionInstance[] = [];

	while (views.length < count) {
		const view = findView();
		if (!view) break;
		views.push(view);
	}
	return views;

	function findView(): QuestionInstance | undefined {
		for (let tries = 0; tries < MAX_GENERATIONS_PER_VIEW; tries++) {
			const seed = seedForVariation(template, variationIndex, random);
			if (seed === undefined) return undefined;
			const result = generate(template, seed);
			if (!result.success) return undefined;
			const instance = (asChoice && asChoiceInstance(result.instance, seed)) || result.instance;
			const fingerprints = questionFingerprints(template, instance);
			if (isSeen(fingerprints, seen)) continue;
			remember(fingerprints, seen);
			return instance;
		}
		return undefined;
	}
}
