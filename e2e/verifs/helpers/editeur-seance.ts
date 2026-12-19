import { expect, type Page } from '@playwright/test';

/**
 * Éditeur du texte d'une séance du cahier de texte
 * ================================================
 *
 * Partagé par cahier-encadres, cahier-pastilles et cahier-pastilles-auto.
 *
 * Nuits des 2026-12-12, 13 et 14 : `Entrée` en fin de texte ne crée aucune ligne pendant
 * dix secondes (Chrome, Android), jamais reproduit seul, ni sous processeur ralenti. En cas
 * d'échec, le message dit l'état de l'éditeur (focus, sélection, dernière ligne) et ce que
 * sont devenus les derniers `Entrée` (`watchEnter`) pour que la nuit suivante montre pourquoi.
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

/**
 * Pose, une fois, des écouteurs qui notent ce que devient chaque `Entrée` dans l'éditeur
 * (E107) : `keydown` empêché ou non (et par qui : avant ou après ProseMirror), puis
 * `beforeinput` / `input` du navigateur. Lu par `enterTrace` pour le message d'échec.
 */
function watchEnter(el: Element): void {
	const w = window as unknown as { __enterLog?: string[] };
	if (w.__enterLog) return;
	const log: string[] = [];
	w.__enterLog = log;
	const note = (line: string) => {
		log.push(`${Math.round(performance.now())} ${line}`);
		if (log.length > 40) log.shift();
	};
	// Capture sur la fenêtre : avant tout le monde ; bulle sur la fenêtre : après tout le monde
	window.addEventListener(
		'keydown',
		(e) => {
			if (e.key === 'Enter') note(`keydown(capture) empêché=${e.defaultPrevented}`);
		},
		true
	);
	window.addEventListener('keydown', (e) => {
		if (e.key === 'Enter') note(`keydown(fin) empêché=${e.defaultPrevented}`);
	});
	el.addEventListener('beforeinput', (e) => {
		const ie = e as InputEvent;
		note(`beforeinput ${ie.inputType}`);
		setTimeout(() => note(`beforeinput ${ie.inputType} empêché=${ie.defaultPrevented}`));
	});
	el.addEventListener('input', (e) => note(`input ${(e as InputEvent).inputType}`));
}

function enterTrace(): string {
	return ((window as unknown as { __enterLog?: string[] }).__enterLog ?? []).slice(-8).join(' | ');
}

/** Nouvelle ligne vide à la fin du texte de la séance. */
export async function newLineAtEnd(page: Page): Promise<void> {
	const editor = lessonEditor(page);
	// Tout sélectionner puis flèche droite : curseur à la fin du document (les
	// raccourcis « fin du document » et le clic ne la donnent pas sûrement). Le
	// texte chargé peut être remis en place juste après l'ouverture : recommencer
	// tant que la dernière ligne n'est pas une ligne vide.
	await editor.evaluate(watchEnter);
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
		const trace = after ? '' : await page.evaluate(enterTrace);
		expect(after, `ligne vide à la fin après Entrée ; éditeur : ${state} ; Entrée : ${trace}`).toBe(
			true
		);
	}).toPass({ timeout: 10_000 });
}
