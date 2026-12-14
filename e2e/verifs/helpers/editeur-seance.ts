import { expect, type Page } from '@playwright/test';

/**
 * Éditeur du texte d'une séance du cahier de texte
 * ================================================
 *
 * Partagé par cahier-encadres, cahier-pastilles et cahier-pastilles-auto.
 *
 * Nuits des 2026-12-12, 13 et 14 : `Entrée` en fin de texte ne crée aucune ligne pendant
 * dix secondes (Chrome, Android), jamais reproduit seul, ni sous processeur ralenti. En cas
 * d'échec, le message dit l'état de l'éditeur (focus, sélection, dernière ligne) pour que la
 * nuit suivante montre pourquoi.
 */

/** Éditeur du texte de la séance : le premier de la page. */
export function lessonEditor(page: Page) {
	return page.locator('.ProseMirror').first();
}

/** État de l'éditeur, lu dans la page, pour le message d'échec */
function editorState(el: Element): string {
	const selection = window.getSelection();
	const anchor = selection?.anchorNode ?? null;
	const active = document.activeElement;
	return JSON.stringify({
		editable: el.getAttribute('contenteditable'),
		focusDansEditeur: active !== null && el.contains(active),
		actif: active ? `${active.tagName}.${active.className}`.slice(0, 80) : null,
		selectionDansEditeur: anchor !== null && el.contains(anchor),
		selection: anchor
			? `${anchor.nodeName} « ${(anchor.textContent ?? '').slice(-30)} » @${selection?.anchorOffset}`
			: null,
		lignes: el.childElementCount,
		derniere: el.lastElementChild?.outerHTML.slice(0, 200) ?? null
	});
}

/** Nouvelle ligne vide à la fin du texte de la séance. */
export async function newLineAtEnd(page: Page): Promise<void> {
	const editor = lessonEditor(page);
	// Tout sélectionner puis flèche droite : curseur à la fin du document (les
	// raccourcis « fin du document » et le clic ne la donnent pas sûrement). Le
	// texte chargé peut être remis en place juste après l'ouverture : recommencer
	// tant que la dernière ligne n'est pas une ligne vide.
	await expect(async () => {
		await editor.click();
		await page.keyboard.press('ControlOrMeta+a');
		await page.keyboard.press('ArrowRight');
		const lastIsEmpty = await editor.evaluate(
			(el) => el.lastElementChild?.tagName === 'P' && el.lastElementChild.textContent === ''
		);
		if (!lastIsEmpty) await page.keyboard.press('Enter');
		await page.waitForTimeout(300);
		const after = await editor.evaluate(
			(el) => el.lastElementChild?.tagName === 'P' && el.lastElementChild.textContent === ''
		);
		const state = after ? '' : await editor.evaluate(editorState);
		expect(after, `ligne vide à la fin après Entrée ; éditeur : ${state}`).toBe(true);
	}).toPass({ timeout: 10_000 });
}
