/**
 * Pastilles automatiques derrière une référence citée
 * ===================================================
 *
 * Chantier `cahier-de-texte`, PR 4 (David, 2026-12-09) :
 * - A1 : après la référence, ses points en pastilles pointillées, NON écrites
 *   dans le texte (le markdown n'en garde aucune trace) ;
 * - Q1 : deux pastilles, puis « +N » ;
 * - Q2 : « aucun point » pour une ressource taguable sans point ;
 * - L2 : point archivé ou hors du catalogue : pas montré ;
 * - E1 : pas de calcul → aucune pastille automatique.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { Editor } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import {
	ReferencePoints,
	describeAutoPoints,
	refreshReferencePoints,
	type PointsByReference
} from '../reference-points-extension';
import { tipTapToMarkdown } from '#lib/components/rich-text/markdown-export.ts';
import { markdownToTipTap } from '#lib/components/rich-text/markdown-import.ts';
import type { PointCatalog } from '#lib/curriculum/point-catalog.ts';

const P1 = '11111111-1111-4111-8111-111111111111';
const P2 = '22222222-2222-4222-8222-222222222222';
const P3 = '33333333-3333-4333-8333-333333333333';
const P4 = '44444444-4444-4444-8444-444444444444';
const P_ARCHIVE = '55555555-5555-4555-8555-555555555555';
const P_AILLEURS = '66666666-6666-4666-8666-666666666666';
const SERIE = '77777777-7777-4777-8777-777777777777';
const EXO = '88888888-8888-4888-8888-888888888888';
const FICHE = '99999999-9999-4999-8999-999999999999';

const point = (id: string, name: string, archived = false) => ({
	id,
	name,
	archived,
	group: 'niveau' as const,
	notion: 'Dérivation'
});

const CATALOG: PointCatalog = {
	// L'ordre du catalogue est celui du programme.
	points: [
		point(P1, 'Nombre dérivé'),
		point(P2, 'Tangente'),
		point(P3, 'Fonction dérivée'),
		point(P4, 'Variations'),
		point(P_ARCHIVE, 'Ancien', true)
	],
	chapterPoints: {},
	autoPointIds: []
};

const POINTS: PointsByReference = {
	[`series:${SERIE}`]: [P4, P2, P1, P3],
	[`exercise:${EXO}`]: [P_ARCHIVE, P_AILLEURS],
	[`worksheet:${FICHE}`]: []
};

describe('describeAutoPoints', () => {
	it('Q1 : deux pastilles dans l’ordre du programme, le reste derrière « +N »', () => {
		const view = describeAutoPoints(`series:${SERIE}`, POINTS, CATALOG);
		expect(view?.shown.map((p) => p.text)).toEqual(['Nombre dérivé', 'Tangente']);
		expect(view?.hidden.map((p) => p.text)).toEqual(['Fonction dérivée', 'Variations']);
	});

	it('L2 : archivé ou hors du catalogue → pas montré ; plus rien → « aucun point »', () => {
		const view = describeAutoPoints(`exercise:${EXO}`, POINTS, CATALOG);
		expect(view?.shown).toEqual([]);
		expect(view?.empty?.text).toBe('aucun point');
	});

	it('Q2 : fiche sans exercices choisis → « aucun point », qui dit pourquoi', () => {
		const view = describeAutoPoints(`worksheet:${FICHE}`, POINTS, CATALOG);
		expect(view?.empty?.title).toMatch(/sans exercices choisis/);
	});

	it('ressource absente du calcul (chapitre…) ou pas de calcul (E1) → rien', () => {
		expect(describeAutoPoints('chapter:x', POINTS, CATALOG)).toBeNull();
		expect(describeAutoPoints(`series:${SERIE}`, null, CATALOG)).toBeNull();
	});
});

const editors: Editor[] = [];
afterEach(() => {
	for (const e of editors.splice(0)) e.destroy();
	document.body.innerHTML = '';
});

function createEditor(markdown: string): Editor {
	const element = document.body.appendChild(document.createElement('div'));
	const editor = new Editor({
		element,
		extensions: [StarterKit, ReferencePoints],
		content: markdownToTipTap(markdown)
	});
	editors.push(editor);
	return editor;
}

function setPoints(editor: Editor, points: PointsByReference | null) {
	editor.storage.referencePoints.pointsByReference = points;
	editor.storage.referencePoints.catalog = CATALOG;
	refreshReferencePoints(editor);
}

const TEXTE = `Automatismes [[series:${SERIE}|Dérivées]] puis [[worksheet:${FICHE}|Fiche]].`;

describe('dans l’éditeur', () => {
	it('A1 : pastilles pointillées derrière la référence', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, POINTS);
		const groups = editor.view.dom.querySelectorAll('[data-reference-points]');
		expect(groups).toHaveLength(2);
		const first = [...groups[0].querySelectorAll('.curriculum-point--auto')].map(
			(el) => el.textContent
		);
		expect(first).toEqual(['Nombre dérivé', 'Tangente', '+2', 'Fonction dérivée', 'Variations']);
		expect(groups[1].textContent).toBe('aucun point');
	});

	it('A1 : rien n’est écrit dans le texte (le markdown est inchangé)', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, POINTS);
		expect(tipTapToMarkdown(editor.getJSON()).trim()).toBe(TEXTE);
	});

	it('la référence retirée emporte ses pastilles', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, POINTS);
		editor.commands.setContent(markdownToTipTap('Plus de référence.'));
		expect(editor.view.dom.querySelectorAll('[data-reference-points]')).toHaveLength(0);
	});

	it('E1 : pas de calcul → aucune pastille automatique', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, null);
		expect(editor.view.dom.querySelectorAll('[data-reference-points]')).toHaveLength(0);
	});

	it('un calcul qui ne change rien garde « +N » déplié', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, POINTS);
		const group = editor.view.dom.querySelector('[data-reference-points]');
		group?.classList.add('reference-points--ouvert');
		setPoints(editor, { ...POINTS });
		expect(editor.view.dom.querySelector('[data-reference-points]')).toBe(group);
	});

	it('un nouveau calcul redessine les pastilles', () => {
		const editor = createEditor(TEXTE);
		setPoints(editor, POINTS);
		setPoints(editor, { [`series:${SERIE}`]: [P3] });
		const groups = editor.view.dom.querySelectorAll('[data-reference-points]');
		expect(groups).toHaveLength(1);
		expect(groups[0].textContent).toBe('Fonction dérivée');
	});
});

describe('formules et mise en forme (V277, V278)', () => {
	const P_NOTATIONS = 'abababab-abab-4bab-8bab-abababababab';
	const EXO_GRAS = 'cdcdcdcd-cdcd-4dcd-8dcd-cdcdcdcdcdcd';
	const catalogue: PointCatalog = {
		...CATALOG,
		points: [...CATALOG.points, point(P_NOTATIONS, 'Notations : $u(n)$, $u_n$')]
	};

	function avecPoints(markdown: string, points: PointsByReference): Editor {
		const editor = createEditor(markdown);
		editor.storage.referencePoints.pointsByReference = points;
		editor.storage.referencePoints.catalog = catalogue;
		refreshReferencePoints(editor);
		return editor;
	}

	it('V277 : les formules de l’intitulé sont rendues, sans LaTeX brut', () => {
		const editor = avecPoints(`Exercice [[exercise:${EXO}|Suites]]`, {
			[`exercise:${EXO}`]: [P_NOTATIONS]
		});
		const pastille = editor.view.dom.querySelector('.curriculum-point--auto');
		expect(pastille?.querySelectorAll('.ML__latex')).toHaveLength(2);
		expect(pastille?.textContent).not.toContain('$');
	});

	it('V278 : une référence au libellé en partie en gras a sa pastille', () => {
		const editor = avecPoints(`Exercice [[exercise:${EXO_GRAS}|Ex 3]] à finir.`, {
			[`exercise:${EXO_GRAS}`]: [P1]
		});
		// Le prof met « Ex » en gras dans l'éditeur : la référence tient en trois nœuds texte
		const debut = editor.state.doc.textContent.indexOf('|Ex 3') + 2;
		editor
			.chain()
			.setTextSelection({ from: debut, to: debut + 2 })
			.toggleBold()
			.run();
		expect(editor.getHTML()).toContain('<strong>Ex</strong>');
		const groups = editor.view.dom.querySelectorAll('[data-reference-points]');
		expect(groups).toHaveLength(1);
		expect(groups[0].textContent).toBe('Nombre dérivé');
	});
});
