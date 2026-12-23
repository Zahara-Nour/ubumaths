/**
 * Ce que l'élève a sous les yeux : question ou exercice, et réponse commencée
 * ==========================================================================
 *
 * Joint à « Un souci ? » (chantier `un-souci`, partie 2). Chaque carte de question et chaque
 * affichage d'exercice se déclare tant qu'il est monté ; rien n'est lu avant l'ouverture du
 * panneau.
 *
 * Plusieurs à l'écran (course aux nombres, catalogue) : celui que l'élève a touché en dernier ;
 * aucun touché, tous ceux qui sont visibles, plutôt qu'un choix au hasard.
 */

import { readPythonAnswer } from '#lib/questions/python/python-answer.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import {
	MAX_WORK_ANSWER_CHARS,
	MAX_WORK_ITEMS,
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
	if (!element.checkVisibility({ visibilityProperty: true })) return false;
	const box = element.getBoundingClientRect();
	return (
		box.bottom > 0 && box.right > 0 && box.top < window.innerHeight && box.left < window.innerWidth
	);
}

/** Travail en cours à cet instant ; vide hors d'un exercice. */
export function currentWork(): WorkInProgress[] {
	const wholeScreen: WorkInProgress[] = [];
	const visible: { touched: number; work: WorkInProgress }[] = [];
	for (const { element, read, touched } of entries) {
		if (element && !isOnScreen(element)) continue;
		const work = read();
		if (!work) continue;
		if (element) visible.push({ touched, work });
		else wholeScreen.push(work);
	}
	if (wholeScreen.length > 0) return wholeScreen.slice(0, MAX_WORK_ITEMS);
	const last = visible.reduce((max, { touched }) => Math.max(max, touched), 0);
	return visible
		.filter(({ touched }) => touched === last)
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

/** Question affichée ; `values` : ses cases, si l'élève a commencé à répondre. */
export function questionWork(instance: QuestionInstance, values?: string[]): WorkInProgress {
	return {
		kind: 'question',
		id: instance.templateId,
		...(instance.title && { title: instance.title.slice(0, 200) }),
		...(instance.seed !== undefined && { seed: instance.seed }),
		...(instance.selectedVariationIndex !== undefined && {
			variation: instance.selectedVariationIndex
		}),
		...(values && {
			answer: boundedAnswer(values.map((value) => readPythonAnswer(value)?.code ?? value))
		})
	};
}
