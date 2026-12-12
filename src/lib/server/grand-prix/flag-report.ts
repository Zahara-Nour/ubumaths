/**
 * Grand Prix : le rapport de bug d'une question signalée (chantier grand-prix, PR B)
 * ==================================================================================
 *
 * Phase 0 validée par David (docs/wip/grand-prix-progress.md § B) : le SERVEUR
 * compose le rapport à partir de la question tirée (modèle, graine, variation,
 * variables, énoncé, réponse attendue) ; le navigateur n'envoie que la course
 * et le rang. Le rapport a pour auteur le prof de la course, jamais l'élève
 * (il porte la graine et la réponse attendue d'une question qui revient au tour
 * suivant) ; il ne nomme aucun élève. La fonction `grand_prix_flag` ajoute au
 * titre le nombre d'élèves qui l'ont signalée.
 */

import type { QuestionInstance } from '#lib/questions/types.ts';

// Types
export interface FlaggedQuestion {
	raceId: string;
	raceTitle: string;
	/** Rang de la question tirée (le tour suivant reprend la même) */
	questionPosition: number;
	templateId: string;
	seed: number;
	instance: QuestionInstance;
}

export interface FlagReport {
	title: string;
	description: string;
	context: Record<string, string | number | null>;
}

// Constantes
/** Titre sans le « (N élèves) » ajouté par la base (bornée à 200) */
const MAX_TITLE = 170;
/** Description (bornée à 5 000 par la base) */
const MAX_DESCRIPTION = 4_800;
const MAX_STATEMENT = 1_500;
const MAX_VARIABLES = 30;
const MAX_VARIABLE = 120;

// Functions
function cut(text: string, max: number): string {
	return text.length <= max ? text : `${text.slice(0, max - 1)}…`;
}

/** Lien de l'éditeur du modèle (la graine se rejoue à la main) */
export function templateEditorHref(templateId: string): string {
	return `/dashboard/teacher/contenu/templates/${templateId}`;
}

export function composeFlagReport(question: FlaggedQuestion): FlagReport {
	const { instance } = question;
	const templateTitle = (instance.title ?? '').trim() || 'Modèle sans titre';
	const variation = instance.selectedVariationIndex ?? null;
	const variables = (instance.resolvedVariables ?? [])
		.slice(0, MAX_VARIABLES)
		.map((v) => `${v.name} = ${cut(v.value, MAX_VARIABLE)}`);
	const expected = (instance.blanks ?? []).map((blank, i) => `${i + 1}. ${blank.expectedAnswer}`);

	const lines = [
		'Question signalée par un élève en pleine course du Grand Prix (bouton « Signaler cette question »).',
		'',
		`Modèle : ${templateTitle}`,
		`Éditeur : ${templateEditorHref(question.templateId)}`,
		`Graine : ${question.seed}`,
		`Variation : ${variation === null ? 'non précisée' : variation}`,
		`Course : ${question.raceTitle} (rang ${question.questionPosition})`,
		'',
		'Énoncé :',
		cut(String(instance.statement ?? ''), MAX_STATEMENT),
		'',
		'Réponse attendue :',
		...(expected.length > 0 ? expected : ['(aucune case)']),
		...(variables.length > 0 ? ['', 'Variables tirées :', ...variables] : [])
	];

	return {
		title: cut(`Grand Prix : question signalée — ${templateTitle}`, MAX_TITLE),
		description: cut(lines.join('\n'), MAX_DESCRIPTION),
		context: {
			source: 'grand_prix',
			raceId: question.raceId,
			questionPosition: question.questionPosition,
			templateId: question.templateId,
			templateHref: templateEditorHref(question.templateId),
			seed: question.seed,
			variation
		}
	};
}
