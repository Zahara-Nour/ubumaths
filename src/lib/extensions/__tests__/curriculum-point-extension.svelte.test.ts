/**
 * Pastilles de points du programme dans l'éditeur du cahier
 * =========================================================
 *
 * Chantier `cahier-de-texte`, PR 3 (David, 2026-12-08) :
 * - N1 : « Point du programme » en tête des types de `[[`, seulement dans une
 *   séance (catalogue fourni) ; `[[point:tang` cherche sans réseau ;
 * - N2, L2, E1, E2 : la pastille affiche l'intitulé ACTUEL, marque un archivé,
 *   barre un point introuvable.
 */
import { describe, it, expect, vi } from 'vitest';
import { resourceItemsForQuery } from '../resource-link-extension';
import { Editor } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import { CurriculumPoint, describePastille } from '../curriculum-point-extension';
import { markdownToTipTap } from '#lib/components/rich-text/markdown-import.ts';
import type { PointCatalog } from '#lib/curriculum/point-catalog.ts';

const P_TANGENTE = '11111111-1111-4111-8111-111111111111';
const P_ARCHIVE = '33333333-3333-4333-8333-333333333333';
const CH = '55555555-5555-4555-8555-555555555555';

const CATALOG: PointCatalog = {
	points: [
		{
			id: P_TANGENTE,
			name: 'Équation de la tangente',
			archived: false,
			group: 'niveau',
			notion: 'Dérivation'
		},
		{ id: P_ARCHIVE, name: 'Ancien point', archived: true, group: 'niveau', notion: 'X' }
	],
	chapterPoints: { [CH]: [P_TANGENTE] },
	autoPointIds: []
};

function context(points: PointCatalog | null, editorText = '') {
	const search = vi.fn(async () => ({ entries: [], failed: false }));
	return {
		search,
		ctx: {
			search,
			maxSuggestions: 8,
			minQueryLength: 2,
			grades: null,
			suggestions: null,
			editorText,
			points
		}
	};
}

describe('`[[` dans une séance', () => {
	it('« Point du programme » en tête des types', async () => {
		const { ctx } = context(CATALOG);
		const { items } = await resourceItemsForQuery('', ctx);
		expect(items[0]).toMatchObject({ label: 'Point du programme', id: '[[point:' });
	});

	it('hors d’une séance (pas de catalogue) : pas de type Point', async () => {
		const { ctx } = context(null);
		const { items } = await resourceItemsForQuery('', ctx);
		expect(items.map((i) => i.label)).not.toContain('Point du programme');
	});

	it('`[[point:tang` : les points, sans requête réseau', async () => {
		const { ctx, search } = context(CATALOG, `[[chapter:${CH}|Dérivées]]`);
		const { items } = await resourceItemsForQuery('point:tang', ctx);
		expect(items.map((i) => [i.group, i.label])).toEqual([
			['Chapitres cités', 'Équation de la tangente']
		]);
		expect(search).not.toHaveBeenCalled();
	});
});

describe('describePastille', () => {
	it('intitulé actuel du point, pas le repère écrit (E2)', () => {
		expect(describePastille(CATALOG, P_TANGENTE, 'vieux repère')).toMatchObject({
			text: 'Équation de la tangente',
			title: 'Équation de la tangente',
			state: 'programme'
		});
	});

	it('point archivé : marqué, ne compte plus (L2)', () => {
		const view = describePastille(CATALOG, P_ARCHIVE, 'x');
		expect(view.state).toBe('archive');
		expect(view.text).toMatch(/archivé$/);
	});

	it('point introuvable : barré, ne compte pas (E1)', () => {
		const view = describePastille(CATALOG, '99999999-9999-4999-8999-999999999999', 'Disparu');
		expect(view.state).toBe('introuvable');
		expect(view.title).toMatch(/ne compte pas/);
	});

	it('sans catalogue : le repère écrit', () => {
		expect(describePastille(null, P_TANGENTE, 'Repère')).toMatchObject({ text: 'Repère' });
	});
});

describe('pastille dans l’éditeur : formules rendues (V277)', () => {
	const P_NOTATIONS = 'abababab-abab-4bab-8bab-abababababab';

	it('les formules de l’intitulé sont rendues, sans LaTeX brut', () => {
		const element = document.body.appendChild(document.createElement('div'));
		const editor = new Editor({
			element,
			extensions: [StarterKit, CurriculumPoint],
			content: markdownToTipTap(`Suites : [[point:${P_NOTATIONS}|Notations]]`, {
				curriculumPoints: true
			})
		});
		editor.storage.curriculumPoint.catalog = {
			...CATALOG,
			points: [
				...CATALOG.points,
				{
					id: P_NOTATIONS,
					name: 'Notations : $u(n)$, $u_n$, $(u(n))$, $(u_n)$',
					archived: false,
					group: 'niveau',
					notion: 'Suites'
				}
			]
		};
		editor.storage.curriculumPoint.refresh();
		const pastille = editor.view.dom.querySelector('[data-point-id]');
		expect(pastille?.querySelectorAll('.ML__latex')).toHaveLength(4);
		expect(pastille?.textContent).not.toContain('$');
		editor.destroy();
		element.remove();
	});
});
