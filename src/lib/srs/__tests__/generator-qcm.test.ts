/**
 * Tirage d'une carte de révision en QCM (chantier `revision-qcm`)
 * ===============================================================
 *
 * Phase 0 validée par David le 2026-12-17 :
 * - Q3 : en séance QCM, on tire de préférence une variation qui peut se poser
 *   en QCM (`mayBeChoice`), puis la question tirée devient un QCM
 *   (`asChoiceInstance`, comme en série) ;
 * - Q2 : aucune variation possible, ou aucun tirage utilisable → la question
 *   reste en saisie.
 * Hors QCM, rien ne change : tirage au hasard, jamais de QCM.
 *
 * Générateur RÉEL (le fichier `generator.test.ts` le remplace par un faux).
 */
import { describe, it, expect } from 'vitest';
import { generateSRSInstance } from '../generator';
import { isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import { createRandomSource } from '#lib/utils/random.ts';
import type {
	QuestionInstance,
	QuestionTemplate,
	QuestionVariation,
	TemplateBlank
} from '#lib/questions/types.ts';

const ERREUR = { answer: '4', message: 'Tu as soustrait.' };

function variation(statement: string, blanks: TemplateBlank[]): QuestionVariation {
	return { statement, blanks, variables: [] } as unknown as QuestionVariation;
}

const AVEC_ERREUR = variation('$8 + 4 = ?$', [{ expectedAnswer: '12', expectedErrors: [ERREUR] }]);
const SANS_ERREUR = variation('$8 \\times 4 = ?$', [{ expectedAnswer: '32' }]);
/** L'erreur prévue vaut la bonne réponse : aucun choix utilisable sur aucun tirage */
const ERREUR_INUTILISABLE = variation('$8 + 4 = ?$', [
	{ expectedAnswer: '12', expectedErrors: [{ answer: '12', message: 'même valeur' }] }
]);

function modele(variations: QuestionVariation[]): QuestionTemplate {
	return {
		id: 't',
		status: 'published',
		level: 1,
		grades: ['6'],
		title: 't',
		variations
	} as unknown as QuestionTemplate;
}

function tirer(template: QuestionTemplate, asChoice: boolean, graine: number): QuestionInstance {
	const result = generateSRSInstance(template, {
		asChoice,
		random: createRandomSource(graine)
	});
	if (!result.success) throw new Error(result.errors.join('; '));
	return result.instance;
}

const GRAINES = Array.from({ length: 20 }, (_, index) => index + 1);

describe('generateSRSInstance — séance en QCM', () => {
	it('variation possible en QCM : la question devient un QCM', () => {
		const instance = tirer(modele([AVEC_ERREUR]), true, 1);
		expect(isAnsweredAsChoice(instance)).toBe(true);
		expect(instance.blanks?.[0].type).toBe('choice');
	});

	it('Q3 : certaines variations seulement → toujours l’une d’elles, en QCM', () => {
		const template = modele([SANS_ERREUR, AVEC_ERREUR, SANS_ERREUR]);
		for (const graine of GRAINES) {
			const instance = tirer(template, true, graine);
			expect(instance.selectedVariationIndex).toBe(1);
			expect(isAnsweredAsChoice(instance)).toBe(true);
		}
	});

	it('Q2 : aucune variation possible → la question en saisie', () => {
		const instance = tirer(modele([SANS_ERREUR]), true, 1);
		expect(isAnsweredAsChoice(instance)).toBe(false);
		expect(instance.blanks?.[0].type).not.toBe('choice');
	});

	it('Q2 : aucun tirage utilisable (erreur = bonne réponse) → la question en saisie', () => {
		const instance = tirer(modele([ERREUR_INUTILISABLE]), true, 1);
		expect(isAnsweredAsChoice(instance)).toBe(false);
	});
});

describe('generateSRSInstance — hors QCM (inchangé)', () => {
	it('jamais de QCM, même pour une variation qui le pourrait', () => {
		for (const graine of GRAINES) {
			expect(isAnsweredAsChoice(tirer(modele([AVEC_ERREUR]), false, graine))).toBe(false);
		}
	});

	it('toutes les variations restent tirées', () => {
		const template = modele([SANS_ERREUR, AVEC_ERREUR]);
		const vues = new Set(
			GRAINES.map((graine) => tirer(template, false, graine).selectedVariationIndex)
		);
		expect(vues).toEqual(new Set([0, 1]));
	});
});
