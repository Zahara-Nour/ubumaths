/**
 * Les exercices Blocs dans le plan du chapitre, côté professeur
 * =============================================================
 *
 * Mon-travail PR 5 : un exercice Blocs se range comme les autres ressources.
 * Publier l'ouvre à la classe (« Publier et ouvrir ») ; archivé et non publié, il
 * ne se publie plus (point 5) ; retirer part vers `unlinkBlockly` avec le bon champ.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { ChapterSection } from '#lib/types/chapters.ts';
import ChapterSectionsEditor from '../ChapterSectionsEditor.svelte';

const CHAPITRE = '11111111-1111-4111-8111-111111111111';
const EXERCICES = '33333333-3333-4333-8333-333333333333';
const LIGNE = '55555555-5555-4555-8555-555555555555';
const EXERCICE_BLOCS = '66666666-6666-4666-8666-666666666666';
const QUAND = '2026-12-13T05:36:02.215Z';

function section(id: string, title: string, displayOrder: number): ChapterSection {
	return {
		id,
		chapterId: CHAPITRE,
		sourceId: null,
		hidden: false,
		title,
		displayOrder,
		createdAt: QUAND,
		updatedAt: QUAND
	};
}

function blocs(
	partiel: Partial<{ publishedAt: string | null; archived: boolean; title: string | null }> = {}
) {
	return {
		id: LIGNE,
		blocklyExerciseId: EXERCICE_BLOCS,
		title: 'Le carré',
		archived: false,
		sectionId: EXERCICES,
		sectionOrder: 0,
		publishedAt: null,
		sourceId: null,
		hidden: false,
		...partiel
	};
}

async function rendre(chapterBlockly: ReturnType<typeof blocs>[]) {
	const { container } = await render(ChapterSectionsEditor, {
		chapterId: CHAPITRE,
		sections: [section(EXERCICES, 'Les exercices', 1)],
		documents: [],
		exercises: [],
		checklistItems: [],
		worksheets: [],
		chapterBlockly,
		onAdd: () => {},
		onEditChecklistItem: () => {}
	});
	return container as HTMLElement;
}

function formulaire(racine: HTMLElement, action: string): HTMLFormElement | null {
	return racine.querySelector<HTMLFormElement>(`form[action="${action}"]`);
}

function champ(form: HTMLFormElement | null, nom: string): string | null {
	return form?.querySelector<HTMLInputElement>(`input[name="${nom}"]`)?.value ?? null;
}

describe('ChapterSectionsEditor — exercices Blocs', () => {
	it('range l’exercice dans sa section, sous l’étiquette « Exercice Blocs », avec son lien', async () => {
		const racine = await rendre([blocs()]);
		const listes = racine.querySelectorAll('[role="list"]');
		expect(listes[1].textContent).toContain('Le carré');
		expect(listes[1].textContent).toContain('Exercice Blocs');
		const lien = racine.querySelector<HTMLAnchorElement>(
			`a[href$="/blocs/exercices/${EXERCICE_BLOCS}"]`
		);
		expect(lien).not.toBeNull();
	});

	it('publier vise le type « blockly » et se dit « Publier et ouvrir »', async () => {
		const racine = await rendre([blocs()]);
		const form = formulaire(racine, '?/setPublication');
		expect(champ(form, 'contentType')).toBe('blockly');
		expect(champ(form, 'itemId')).toBe(LIGNE);
		expect(champ(form, 'published')).toBe('true');
		expect(form?.textContent).toContain('Publier et ouvrir');
	});

	it('archivé et non publié : « Archivé », plus de bouton de publication', async () => {
		const racine = await rendre([blocs({ archived: true })]);
		expect(formulaire(racine, '?/setPublication')).toBeNull();
		expect(racine.textContent).toContain('Archivé');
	});

	it('archivé mais déjà publié : « Archivé », reste visible et se retire (R7)', async () => {
		const racine = await rendre([blocs({ archived: true, publishedAt: QUAND })]);
		const form = formulaire(racine, '?/setPublication');
		expect(champ(form, 'published')).toBe('false');
		expect(racine.textContent).toContain('Visible par les élèves');
		expect(racine.textContent).toContain('Archivé');
	});

	it('dans un modèle : un exercice archivé porte « Archivé », sans publication (R6)', async () => {
		const { container } = await render(ChapterSectionsEditor, {
			templateId: CHAPITRE,
			sections: [section(EXERCICES, 'Les exercices', 1)],
			documents: [],
			exercises: [],
			checklistItems: [],
			worksheets: [],
			chapterBlockly: [blocs({ archived: true })],
			onAdd: () => {},
			onEditChecklistItem: () => {}
		});
		const racine = container as HTMLElement;
		expect(racine.textContent).toContain('Archivé');
		expect(formulaire(racine, '?/setPublication')).toBeNull();
	});

	it('retirer part vers unlinkBlockly, avec le bon champ', async () => {
		const racine = await rendre([blocs()]);
		const form = formulaire(racine, '?/unlinkBlockly');
		expect(champ(form, 'chapterBlocklyId')).toBe(LIGNE);
	});
});
