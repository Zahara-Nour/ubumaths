/**
 * Les séries dans le plan du chapitre, côté professeur
 * ====================================================
 *
 * Une série rattachée se range comme les autres ressources, et porte trois
 * gestes : changer sa forme (Q124 a), publier / retirer (ADR 0005), la
 * détacher du chapitre (S4). Chaque geste part vers SA propre action, avec le
 * bon champ — une erreur de nom de champ serait muette (rien ne serait écrit).
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { ChapterSection, ChapterSeries } from '#lib/types/chapters.ts';
import ChapterSectionsEditor from '../ChapterSectionsEditor.svelte';

const CHAPITRE = '11111111-1111-4111-8111-111111111111';
const METHODES = '33333333-3333-4333-8333-333333333333';
const LIEN = '55555555-5555-4555-8555-555555555555';
const QUAND = '2026-10-02T05:36:02.215Z';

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

function serie(partiel: Partial<ChapterSeries> = {}): ChapterSeries {
	return {
		id: LIEN,
		chapterId: CHAPITRE,
		seriesId: '66666666-6666-4666-8666-666666666666',
		form: 'flash',
		displayOrder: 0,
		sectionId: METHODES,
		sectionOrder: 0,
		createdAt: QUAND,
		publishedAt: null,
		sourceId: null,
		hidden: false,
		title: 'Étude de fonction — méthode',
		questionCount: 4,
		launchHref: '/automaths/test?mode=flash',
		seriesType: null,
		notion: null,
		notionPart: null,
		groupName: null,
		partName: null,
		templateIds: [],
		...partiel
	};
}

async function rendre(series: ChapterSeries[]) {
	const { container } = await render(ChapterSectionsEditor, {
		chapterId: CHAPITRE,
		sections: [section(METHODES, 'Méthodes', 1)],
		documents: [],
		exercises: [],
		checklistItems: [],
		worksheets: [],
		chapterSeries: series,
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

describe('ChapterSectionsEditor — séries de chapitre', () => {
	it('range la série dans sa section, sous l’étiquette « Série »', async () => {
		const racine = await rendre([serie()]);
		const listes = racine.querySelectorAll('[role="list"]');
		// [0] = liste des sections, [1] = Méthodes, [2] = Non classé
		expect(listes[1].textContent).toContain('Étude de fonction — méthode');
		expect(listes[1].textContent).toContain('Série');
		expect(listes[2].textContent).not.toContain('Étude de fonction');
	});

	it('le bouton de forme affiche la forme actuelle et bascule vers la suivante (Saisie)', async () => {
		const racine = await rendre([serie({ form: 'flash' })]);
		const form = formulaire(racine, '?/setSeriesForm');
		expect(form?.textContent).toContain('Flash-cards');
		expect(champ(form, 'chapterSeriesId')).toBe(LIEN);
		expect(champ(form, 'form')).toBe('typing');
	});

	it('forme Saisie : bascule vers Contrôle blanc', async () => {
		const racine = await rendre([serie({ form: 'typing' })]);
		const form = formulaire(racine, '?/setSeriesForm');
		expect(form?.textContent).toContain('Saisie');
		expect(champ(form, 'form')).toBe('interactive');
	});

	it('forme interactive : bascule vers flash', async () => {
		const racine = await rendre([serie({ form: 'interactive' })]);
		const form = formulaire(racine, '?/setSeriesForm');
		expect(form?.textContent).toContain('Contrôle blanc');
		expect(champ(form, 'form')).toBe('flash');
	});

	it('publier vise le type « series » et le rattachement', async () => {
		const racine = await rendre([serie()]);
		const form = formulaire(racine, '?/setPublication');
		expect(champ(form, 'contentType')).toBe('series');
		expect(champ(form, 'itemId')).toBe(LIEN);
		expect(champ(form, 'published')).toBe('true');
		expect(racine.textContent).toContain('Préparé');
	});

	it('une série publiée se dit visible, et le bouton la retire', async () => {
		const racine = await rendre([serie({ publishedAt: QUAND })]);
		const form = formulaire(racine, '?/setPublication');
		expect(champ(form, 'published')).toBe('false');
		expect(racine.textContent).toContain('Visible par les élèves');
	});

	it('retirer détache via unlinkSeries, avec le bon champ', async () => {
		const racine = await rendre([serie()]);
		const form = formulaire(racine, '?/unlinkSeries');
		expect(champ(form, 'chapterSeriesId')).toBe(LIEN);
	});
});

describe('ChapterSectionsEditor — zone « Je vérifie que j’ai compris »', () => {
	const COURS = '77777777-7777-4777-8777-777777777771';
	const METHODE = '77777777-7777-4777-8777-777777777772';
	const AUTRE_PARTIE = '77777777-7777-4777-8777-777777777773';

	function seriesTypees(): ChapterSeries[] {
		return [
			// Rangée en base dans « Méthodes » : la zone la prend quand même (le type décide).
			serie({
				id: METHODE,
				title: '1ère Spé · Arbres · Méthodes',
				seriesType: 'methods',
				groupName: 'Arbres pondérés',
				partName: 'Probabilités conditionnelles',
				sectionId: METHODES
			}),
			serie({
				id: COURS,
				title: '1ère Spé · Arbres · Cours',
				seriesType: 'course',
				groupName: 'Arbres pondérés',
				partName: 'Probabilités conditionnelles',
				sectionId: null
			}),
			serie({
				id: AUTRE_PARTIE,
				title: '1ère Spé · Espérance · Applications',
				seriesType: 'applications',
				groupName: 'Espérance',
				partName: 'Variables aléatoires',
				sectionId: null
			})
		];
	}

	function zone(racine: HTMLElement): HTMLElement | null {
		return racine.querySelector<HTMLElement>('[data-zone="bloc-verification"]');
	}

	it('une série typée quitte sa section et « Non classé » pour la zone', async () => {
		const racine = await rendre([...seriesTypees(), serie()]);
		const listes = racine.querySelectorAll('[role="list"]');
		// [1] = Méthodes, [2] = Non classé : ni l’une ni l’autre n’a de série typée
		expect(listes[1].textContent).not.toContain('1ère Spé');
		expect(listes[2].textContent).not.toContain('1ère Spé');
		// La série sans type reste dans sa section
		expect(listes[1].textContent).toContain('Étude de fonction — méthode');
		expect(zone(racine)?.textContent).toContain('Je vérifie que j’ai compris');
		expect(zone(racine)?.textContent).toContain('1ère Spé · Arbres · Méthodes');
	});

	it('rangée comme chez l’élève : parties, groupes, Cours avant Méthodes', async () => {
		const racine = await rendre(seriesTypees());
		const texte = zone(racine)?.textContent ?? '';
		expect(texte).toContain('Probabilités conditionnelles');
		expect(texte).toContain('Variables aléatoires');
		expect(texte).toContain('Arbres pondérés');
		expect(texte.indexOf('Arbres · Cours')).toBeLessThan(texte.indexOf('Arbres · Méthodes'));
		expect(texte.indexOf('Probabilités conditionnelles')).toBeLessThan(
			texte.indexOf('Variables aléatoires')
		);
	});

	it('sans glisser-déposer, mais avec ses gestes (forme, publication, retrait)', async () => {
		const racine = await rendre(seriesTypees());
		const z = zone(racine)!;
		expect(z.querySelector('[role="list"]')).toBeNull();
		const publier = z.querySelector<HTMLFormElement>('form[action="?/setPublication"]');
		expect(champ(publier, 'itemId')).toBe(COURS);
		expect(z.querySelector('form[action="?/setSeriesForm"]')).not.toBeNull();
		expect(z.querySelector('form[action="?/unlinkSeries"]')).not.toBeNull();
	});

	it('une série typée d’une section masquée disparaît avec sa section (interrupteur éteint)', async () => {
		const { container } = await render(ChapterSectionsEditor, {
			chapterId: CHAPITRE,
			sections: [{ ...section(METHODES, 'Méthodes', 1), hidden: true }],
			documents: [],
			exercises: [],
			checklistItems: [],
			worksheets: [],
			chapterSeries: [
				serie({ id: METHODE, title: 'Typée masquée', seriesType: 'methods', sectionId: METHODES }),
				serie({ id: COURS, title: 'Typée visible', seriesType: 'course', sectionId: null })
			],
			onAdd: () => {},
			onEditChecklistItem: () => {}
		});
		const texte = zone(container as HTMLElement)?.textContent ?? '';
		expect(texte).toContain('Typée visible');
		expect(texte).not.toContain('Typée masquée');
	});

	it('aucune série typée → pas de zone', async () => {
		const racine = await rendre([serie()]);
		expect(zone(racine)).toBeNull();
	});

	it('dans un modèle de chapitre aussi', async () => {
		const { container } = await render(ChapterSectionsEditor, {
			templateId: CHAPITRE,
			sections: [section(METHODES, 'Méthodes', 1)],
			documents: [],
			exercises: [],
			checklistItems: [],
			worksheets: [],
			chapterSeries: seriesTypees(),
			onAdd: () => {},
			onEditChecklistItem: () => {}
		});
		const racine = container as HTMLElement;
		expect(zone(racine)?.textContent).toContain('1ère Spé · Arbres · Cours');
		const listes = racine.querySelectorAll('[role="list"]');
		expect(listes[2].textContent).not.toContain('1ère Spé');
	});
});

describe('ChapterSectionsEditor — tester une série', () => {
	const bouton = (racine: HTMLElement) =>
		racine.querySelector<HTMLAnchorElement>('a[aria-label^="Tester"]');

	it('« Tester » lance la série, aussi dans « Je vérifie que j’ai compris » et reliée au modèle', async () => {
		for (const partiel of [
			{},
			{ seriesType: 'course' as const },
			{ seriesType: 'course' as const, sourceId: LIEN }
		]) {
			const racine = await rendre([serie(partiel)]);
			expect(bouton(racine)?.getAttribute('href')).toBe('/automaths/test?mode=flash');
			racine.remove();
		}
	});

	it('série sans question lisible : pas de bouton', async () => {
		expect(bouton(await rendre([serie({ launchHref: null })]))).toBeNull();
	});
});
