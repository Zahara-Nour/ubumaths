/**
 * Encadrés d'activité dans l'éditeur (chantier cahier-de-texte, PR 2)
 * ===================================================================
 *
 * Menu `/` en début de ligne (cahier seulement), commande du bouton
 * « Activité ▾ », étiquette de l'encadré qui change le type ou le retire.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { Editor } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import { findSuggestionMatch } from '@tiptap/suggestion';
import { ActivityCallout, activityItemsForQuery } from '../activity-callout-extension';
import { tipTapToMarkdown } from '#lib/components/rich-text/markdown-export.ts';
import { markdownToTipTap } from '#lib/components/rich-text/markdown-import.ts';

let editors: Editor[] = [];
let elements: HTMLElement[] = [];
afterEach(() => {
	for (const e of editors) e.destroy();
	for (const el of elements) el.remove();
	editors = [];
	elements = [];
});

function createEditor(markdown: string, enabled = true): Editor {
	const element = document.body.appendChild(document.createElement('div'));
	elements.push(element);
	const editor = new Editor({
		element,
		extensions: [StarterKit, ActivityCallout],
		content: markdownToTipTap(markdown, { activityCallouts: true })
	});
	editor.storage.activityCallout.enabled = enabled;
	editors.push(editor);
	return editor;
}

/** Markdown de l'éditeur, sans le paragraphe vide final que StarterKit ajoute. */
function markdown(editor: Editor): string {
	return tipTapToMarkdown(editor.getJSON()).trimEnd();
}

function slashMatch(text: string) {
	const editor = createEditor(text);
	editor.commands.focus('end');
	const position = editor.state.selection.$from;
	return findSuggestionMatch({
		char: '/',
		allowSpaces: false,
		allowToIncludeChar: false,
		allowedPrefixes: [' '],
		startOfLine: true,
		$position: position
	});
}

describe('menu `/`', () => {
	it('en début de ligne : déclenché', () => {
		expect(slashMatch('/ex')?.query).toBe('ex');
	});

	it('au milieu d’une phrase : un `/` ordinaire', () => {
		expect(slashMatch('1 /ex')).toBeNull();
	});

	it('filtre à la frappe, sans accent ni majuscule', () => {
		expect(activityItemsForQuery('ex').map((i) => i.label)).toEqual(['Exercices']);
		expect(activityItemsForQuery('EVAL').map((i) => i.label)).toEqual(['Évaluation']);
		expect(activityItemsForQuery('').map((i) => i.label)).toEqual([
			'Cours',
			'Exercices',
			'Évaluation',
			'Automatismes',
			'Correction'
		]);
		expect(activityItemsForQuery('zz')).toEqual([]);
	});
});

describe('commande setActivityCallout (bouton « Activité ▾ »)', () => {
	it('ligne vide : elle devient l’encadré, curseur dedans', () => {
		const editor = createEditor('Avant\n\n');
		editor.commands.focus('end');
		editor.commands.insertContent({ type: 'paragraph' });
		editor.chain().setActivityCallout('lesson').insertContent('Suites').run();
		expect(markdown(editor)).toBe('Avant\n\n> [!cours]\n> Suites');
	});

	it('curseur dans une ligne écrite : encadré vide inséré après, curseur dedans', () => {
		const editor = createEditor('Ligne écrite');
		editor.commands.focus('end');
		editor.chain().setActivityCallout('exercises').insertContent('Manuel p. 12').run();
		expect(markdown(editor)).toBe('Ligne écrite\n\n> [!exercices]\n> Manuel p. 12');
	});

	it('dans un élément de liste écrit : encadré inséré après l’élément, pas après la liste', () => {
		const editor = createEditor('- un\n- deux');
		// Curseur à la fin de « un »
		editor.commands.setTextSelection(5);
		editor.chain().setActivityCallout('lesson').insertContent('x').run();
		expect(markdown(editor)).toMatch(/^- un\n\n\s+> \[!cours\]\n\s+> x\n- deux$/);
	});

	it('texte sélectionné : ses paragraphes passent dans l’encadré', () => {
		const editor = createEditor('Un\n\nDeux');
		editor.commands.selectAll();
		editor.commands.setActivityCallout('correction');
		expect(markdown(editor)).toBe('> [!correction]\n> Un\n> Deux');
	});

	it('dans un encadré : change son type (pas d’encadré dans un encadré)', () => {
		const editor = createEditor('> [!cours]\n> Suites');
		editor.commands.focus('end');
		editor.commands.setActivityCallout('assessment');
		expect(markdown(editor)).toBe('> [!évaluation]\n> Suites');
	});
});

describe('étiquette de l’encadré', () => {
	it('affiche le type, sans marqueur', () => {
		const editor = createEditor('> [!automatismes]\n> Série');
		const box = editor.view.dom.querySelector('[data-activity="automatisms"]');
		expect(box?.textContent).toContain('Automatismes');
		expect(editor.view.dom.textContent).not.toContain('[!');
	});

	it('menu : changer de type', () => {
		const editor = createEditor('> [!cours]\n> Suites');
		const label = editor.view.dom.querySelector<HTMLButtonElement>('[data-activity] button');
		label?.click();
		const item = [...editor.view.dom.querySelectorAll<HTMLButtonElement>('[role="menuitem"]')].find(
			(b) => b.textContent === 'Exercices'
		);
		item?.click();
		expect(markdown(editor)).toBe('> [!exercices]\n> Suites');
	});

	it('menu : retirer l’encadré, le contenu reste', () => {
		const editor = createEditor('> [!cours]\n> Suites\n> Limites');
		editor.view.dom.querySelector<HTMLButtonElement>('[data-activity] button')?.click();
		const item = [...editor.view.dom.querySelectorAll<HTMLButtonElement>('[role="menuitem"]')].find(
			(b) => b.textContent === 'Retirer l’encadré'
		);
		item?.click();
		expect(markdown(editor)).toBe('Suites\nLimites');
	});

	it('encadré de détail (rappel) : étiquette fixe, pas de menu', () => {
		const editor = createEditor('> [!rappel]\n> x');
		const box = editor.view.dom.querySelector('[data-callout="reminder"]');
		expect(box?.textContent).toContain('Rappel');
		expect(box?.querySelector('button')).toBeNull();
	});
});
