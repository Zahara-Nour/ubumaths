/**
 * Ce que l'élève a sous les yeux : question ou exercice, et réponse commencée
 * ==========================================================================
 *
 * Joint à « Un souci ? » (chantier `un-souci`, partie 2). Chaque carte de question et chaque
 * affichage d'exercice se déclare tant qu'il est monté ; rien n'est lu avant l'ouverture du
 * panneau. Une correction affichée joint aussi l'attendu et le verdict (partie 4).
 *
 * Plusieurs à l'écran (course aux nombres, catalogue) : celui que l'élève a touché en dernier ;
 * aucun touché, ceux qui sont visibles, du plus centré au moins centré, plutôt qu'un choix au hasard.
 */

import { readPythonAnswer } from '#lib/questions/python/python-answer.ts';
import { parseChoiceAnswer } from '#lib/questions/choice-case.ts';
import { isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import { globalVerdictOf } from '#lib/questions/correction-card-verdict.ts';
import type { InstanceBlank, QuestionInstance } from '#lib/questions/types.ts';
import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
import {
	MAX_WORK_ANSWER_CHARS,
	MAX_WORK_ITEMS,
	type QuestionSource,
	type WorkCorrection,
	type WorkInProgress
} from '#lib/types/bug-reports.ts';

export { MAX_WORK_ANSWER_CHARS };

// Types
interface Entry {
	/** Absent : occupe tout l'écran (fiche ouverte, page d'un exercice Python) */
	element: HTMLElement | undefined;
	read: () => WorkInProgress | null;
	/** Rang du dernier appui ou de la dernière saisie dedans ; 0 : jamais touché */
	touched: number;
}

// Variables
// Simple registre, jamais affiché : pas besoin de réactivité
// eslint-disable-next-line svelte/prefer-svelte-reactivity -- lu à l'ouverture du panneau seulement
const entries = new Set<Entry>();
let touches = 0;

// Functions

/**
 * À appeler à l'initialisation d'un composant. `element` : ce qui doit être visible pour que
 * ce travail compte ; sans lui, il compte tant que `read` ne rend pas `null`.
 */
export function provideWorkInProgress(
	read: () => WorkInProgress | null,
	element?: () => HTMLElement | undefined
): void {
	$effect(() => {
		const node = element?.();
		// Élément attendu, pas encore posé
		if (element && !node) return;
		const entry: Entry = { element: node, read, touched: 0 };
		const touch = () => {
			entry.touched = ++touches;
		};
		// Case qui a pris le focus d'elle-même, avant ces écouteurs
		if (node?.contains(document.activeElement)) touch();
		entries.add(entry);
		node?.addEventListener('pointerdown', touch, true);
		node?.addEventListener('focusin', touch);
		return () => {
			entries.delete(entry);
			node?.removeEventListener('pointerdown', touch, true);
			node?.removeEventListener('focusin', touch);
		};
	});
}

function isOnScreen(element: HTMLElement): boolean {
	// Absent avant iOS 17.4 : la boîte, vide quand l'élément est caché, suffit alors
	if (element.checkVisibility?.({ visibilityProperty: true }) === false) return false;
	const box = element.getBoundingClientRect();
	return (
		box.width > 0 &&
		box.height > 0 &&
		box.bottom > 0 &&
		box.right > 0 &&
		box.top < window.innerHeight &&
		box.left < window.innerWidth
	);
}

/** Distance du centre de l'élément à celui de l'écran */
function distanceToCenter(element: HTMLElement): number {
	const box = element.getBoundingClientRect();
	return Math.hypot(
		(box.left + box.right - window.innerWidth) / 2,
		(box.top + box.bottom - window.innerHeight) / 2
	);
}

/** Travail en cours à cet instant ; vide hors d'un exercice. */
export function currentWork(): WorkInProgress[] {
	const wholeScreen: WorkInProgress[] = [];
	const visible: { touched: number; distance: number; work: WorkInProgress }[] = [];
	for (const { element, read, touched } of entries) {
		if (element && !isOnScreen(element)) continue;
		const work = read();
		if (!work) continue;
		if (element) visible.push({ touched, distance: distanceToCenter(element), work });
		else wholeScreen.push(work);
	}
	if (wholeScreen.length > 0) return wholeScreen.slice(0, MAX_WORK_ITEMS);
	const last = visible.reduce((max, { touched }) => Math.max(max, touched), 0);
	return visible
		.filter(({ touched }) => touched === last)
		.sort((a, b) => a.distance - b.distance)
		.slice(0, MAX_WORK_ITEMS)
		.map(({ work }) => work);
}

/** Cases coupées à la borne du serveur, toutes ensemble : une réponse longue part quand même. */
export function boundedAnswer(values: string[]): string[] {
	let left = MAX_WORK_ANSWER_CHARS;
	return values.map((value) => {
		const kept = value.slice(0, left);
		left -= kept.length;
		return kept;
	});
}

/** Case telle qu'on la relira : texte des choix cochés, code sans son emballage */
function readableValue(value: string, blank: InstanceBlank | undefined): string {
	if (blank?.choice) {
		const { choices } = blank.choice;
		const picked = parseChoiceAnswer(value, choices.length);
		return picked ? picked.map((index) => choices[index]).join(' ; ') : value;
	}
	return readPythonAnswer(value)?.code ?? value;
}

/** Verdict détaillé tel que la carte l'a montré : global, puis case par case s'il est connu */
function shownVerdict(detail: CorrectedDetail): Pick<WorkCorrection, 'verdict' | 'cases'> {
	const verdict = globalVerdictOf(detail.status).kind;
	if ('unavailable' in detail || detail.blanks.length === 0) return { verdict };
	return {
		verdict,
		cases: detail.blanks.map((blank) =>
			blank.ungraded ? 'ungraded' : globalVerdictOf(blank.status).kind
		)
	};
}

function readableCases(instance: QuestionInstance, values: string[]): string[] {
	return boundedAnswer(
		values.map((value, index) => readableValue(value, instance.blanks?.[index]))
	);
}

/** Correction affichée ; `detail` : son verdict, si l'élève avait répondu */
function correctionOf(instance: QuestionInstance, detail?: CorrectedDetail): WorkCorrection {
	const expected = readableCases(
		instance,
		(instance.blanks ?? []).map((blank) => blank.expectedAnswer ?? '')
	);
	return {
		...(expected.some((value) => value !== '') && { expected }),
		...(detail && shownVerdict(detail))
	};
}

/**
 * Question affichée ; `values` : ses cases, si l'élève a commencé à répondre. ⚠️ Seulement SA
 * réponse : jamais celle d'un élève dont on regarde la copie.
 */
export function questionWork(
	instance: QuestionInstance,
	values?: string[],
	shown: {
		source?: QuestionSource;
		/** La correction est à l'écran, avec ce verdict si l'élève a répondu */
		correction?: { detail?: CorrectedDetail };
	} = {}
): WorkInProgress {
	const answer = values && readableCases(instance, values);
	// Coupée, une réponse brute ne se rejouerait pas : tout ou rien
	const replayable =
		values &&
		values.join('').length <= MAX_WORK_ANSWER_CHARS &&
		values.some((value, index) => value !== answer?.[index]);
	return {
		kind: 'question',
		// Contrôle, Grand Prix, Czar : le serveur cache le modèle, l'énoncé dit la question
		...(instance.templateId
			? { id: instance.templateId }
			: { statement: instance.statement.slice(0, 500) }),
		...(instance.title && { title: instance.title.slice(0, 200) }),
		...(instance.seed !== undefined && { seed: instance.seed }),
		...(instance.selectedVariationIndex !== undefined && {
			variation: instance.selectedVariationIndex
		}),
		...(isAnsweredAsChoice(instance) && { asChoice: true as const }),
		...(answer && { answer }),
		...(replayable && { values: [...values] }),
		...(shown.correction && { correction: correctionOf(instance, shown.correction.detail) }),
		...(shown.source && { source: { ...shown.source } })
	};
}
