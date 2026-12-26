/**
 * « Mon cours » public — rendu en lecture seule (ADR 0025)
 * ========================================================
 *
 * Un lecteur sans compte voit le plan du cours, et rien de ce qui suppose un
 * compte : aucune case à cocher (objectifs en texte seul), aucun lien vers un
 * exercice, une révision ou l'espace élève. Les documents passent par
 * l'adresse du lien, jamais par `/api/documents` ; Drive reste externe.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import Page from '../+page.svelte';
import type { PageData } from '../$types';

const JETON = 'AbCdEfGhJkMnPqRs';
const FICHE = '44444444-4444-4444-8444-444444444444';

/**
 * La page ne lit que `course` et `token` : le reste de PageData (session,
 * profil, venus du layout) ne la concerne pas.
 */
function donnees() {
	const data = {
		token: JETON,
		course: {
			className: '4e B',
			classGrade: '4e',
			chapters: [
				{
					id: 'chap-1',
					title: 'Fractions',
					description: 'Comparer et simplifier',
					color: 'blue',
					plan: [
						{
							id: 'sec-1',
							title: 'Le cours',
							items: [
								{
									kind: 'checklist' as const,
									items: [
										{ id: 'o1', content: 'Comparer deux fractions', description: null },
										{ id: 'o2', content: 'Simplifier', description: 'par le PGCD' }
									]
								},
								{
									kind: 'document' as const,
									document: {
										id: 'doc-1',
										title: 'Polycopié',
										description: 'À lire avant le cours',
										sourceType: 'upload' as const,
										mimeType: 'application/pdf',
										fileSize: 1200,
										googleDriveUrl: null
									}
								},
								{
									kind: 'series' as const,
									series: {
										id: 'cs-1',
										title: 'Tables',
										form: 'flash' as const,
										questionCount: 2,
										launchHref: '/automaths/test?modeles=abc&mode=flash',
										seriesType: null,
										notion: null,
										notionPart: null,
										groupName: null,
										partName: null
									}
								}
							]
						},
						{
							id: 'non-classe',
							title: null,
							items: [
								{ kind: 'worksheet' as const, worksheetId: FICHE, title: 'Fiche 1' },
								{
									kind: 'document' as const,
									document: {
										id: 'doc-2',
										title: 'Sur Drive',
										description: null,
										sourceType: 'google_drive' as const,
										mimeType: null,
										fileSize: null,
										googleDriveUrl: 'https://drive.google.com/file/d/abc'
									}
								}
							]
						}
					],
					checkBlock: [] as PageData['course']['chapters'][number]['checkBlock']
				}
			]
		}
	} satisfies Pick<PageData, 'course' | 'token'>;
	return data as PageData;
}

/** Une série typée du bloc, telle que `buildPublicCourseView` la range. */
function serieDuBloc(id: string, seriesType: 'course' | 'applications', launchHref: string | null) {
	return {
		id,
		title: `1ère Spé · Somme · ${id}`,
		form: 'typing' as const,
		questionCount: 6,
		launchHref,
		seriesType,
		notion: { id: 'n1', name: 'Somme' },
		notionPart: { id: 'n0', name: 'Fractions' },
		groupName: null,
		partName: null
	};
}

const hrefs = (c: HTMLElement) =>
	[...c.querySelectorAll('a')].map((a) => a.getAttribute('href') ?? '');

describe('/cours/[token]', () => {
	it('affiche le plan : chapitre, section, objectifs en texte, fiche, série, documents', async () => {
		const { container } = await render(Page, { data: donnees() });
		const texte = container.textContent!.replace(/\s+/g, ' ');
		expect(texte).toContain('4e B · 4e');
		expect(texte).toContain('Fractions');
		expect(texte).toContain('Le cours');
		expect(texte).toContain('Comparer deux fractions');
		expect(texte).toContain('par le PGCD');
		expect(texte).toContain('Fiche 1');

		const liens = hrefs(container as HTMLElement);
		expect(liens).toContain(`/cours/${JETON}/fiche/${FICHE}`);
		expect(liens).toContain('/automaths/test?modeles=abc&mode=flash');
		expect(liens).toContain(`/cours/${JETON}/document/doc-1`);
		expect(liens).toContain(`/cours/${JETON}/document/doc-1?download`);
		expect(liens).toContain('https://drive.google.com/file/d/abc');
	});

	it('lecture seule : aucune case à cocher, aucun formulaire, aucun lien vers un espace à compte', async () => {
		const { container } = await render(Page, { data: donnees() });
		expect(container.querySelector('input')).toBeNull();
		expect(container.querySelector('[role="checkbox"]')).toBeNull();
		expect(container.querySelector('form')).toBeNull();

		for (const href of hrefs(container as HTMLElement)) {
			expect(href).not.toMatch(/\/dashboard|\/exercises|\/api\/documents|\/revision/);
		}
	});

	it('niveau connu : en toutes lettres, jamais le code brut', async () => {
		const data = donnees();
		data.course.classGrade = '1_SPE';
		const { container } = await render(Page, { data });
		const texte = container.textContent!.replace(/\s+/g, ' ');
		expect(texte).toContain('4e B · 1ère spécialité maths');
		expect(texte).not.toContain('1_SPE');
	});

	it('hiérarchie : chapitre en h2, section en h3, documents en lignes sans titre HTML', async () => {
		const { container } = await render(Page, { data: donnees() });
		const titres = (tag: string) =>
			[...container.querySelectorAll(tag)].map((h) => h.textContent!.trim());
		expect(titres('h2')).toContain('Fractions');
		expect(titres('h3')).toContain('Le cours');
		// Le titre d'un document n'est pas un titre : la règle globale `main h3` le
		// grossirait à la taille d'une section.
		const lien = container.querySelector(`a[href="/cours/${JETON}/document/doc-1"]`);
		expect(lien).not.toBeNull();
		expect(lien!.closest('ul')).not.toBeNull();
		expect(lien!.querySelector('h1, h2, h3, h4, h5, h6')).toBeNull();
		// Ni type ni taille sous le titre ; la description du professeur, si.
		expect(lien!.textContent).toContain('À lire avant le cours');
		expect(lien!.textContent).not.toMatch(/Ko|KB|1200/);
	});

	it('bloc « Je vérifie que j’ai compris » : en bas du chapitre, en h3, sans maîtrise (C1, C2, C3)', async () => {
		const data = donnees();
		data.course.chapters[0].checkBlock = [
			{
				key: 'part:fractions',
				title: null,
				groups: [
					{
						key: 'part:fractions/group:somme',
						title: 'Somme',
						series: [
							serieDuBloc('cs-cours', 'course', '/automaths/test?modeles=c&mode=typing'),
							serieDuBloc('cs-app', 'applications', null)
						]
					}
				]
			}
		];
		const { container } = await render(Page, { data });
		const titres = (tag: string) =>
			[...container.querySelectorAll(tag)].map((h) => h.textContent!.trim());
		// Sous le chapitre (h2) : le bloc en h3, ses groupes en h4
		expect(titres('h3')).toContain("Je vérifie que j'ai compris");
		expect(titres('h4')).toContain('Somme');
		expect(hrefs(container as HTMLElement)).toContain('/automaths/test?modeles=c&mode=typing');
		// L2 : composition illisible, carte sans lien
		expect(container.textContent).toContain('Pas disponible pour l’instant');
		// C2 : ni couleur, ni ronds, ni « Progression indisponible »
		expect(container.querySelector('[data-mastery]')).toBeNull();
		expect(container.querySelector('[data-dot], [data-bar]')).toBeNull();
		expect(container.textContent).not.toContain('Progression indisponible');
		// Le bloc vient après le plan
		const bloc = container.querySelector('section[aria-labelledby]')!;
		const derniereSection = [...container.querySelectorAll('h3')].find(
			(h) => h.textContent!.trim() === 'Le cours'
		)!;
		expect(
			derniereSection.compareDocumentPosition(bloc) & Node.DOCUMENT_POSITION_FOLLOWING
		).toBeTruthy();
	});

	it('chapitre sans plan mais avec un bloc : le bloc, pas « ne contient encore rien »', async () => {
		const data = donnees();
		data.course.chapters[0].plan = [];
		data.course.chapters[0].checkBlock = [
			{
				key: 'no-part',
				title: null,
				groups: [
					{
						key: 'no-part/several',
						title: 'Plusieurs notions',
						series: [serieDuBloc('cs-app', 'applications', '/automaths/test?modeles=a&mode=typing')]
					}
				]
			}
		];
		const { container } = await render(Page, { data });
		expect(container.textContent).not.toContain('ne contient encore rien');
		expect(container.textContent).toContain('Plusieurs notions');
	});

	it('sans chapitre : un message, pas une page vide', async () => {
		const data = donnees();
		data.course.chapters = [];
		const { container } = await render(Page, { data });
		expect(container.textContent).toContain('Aucun chapitre publié');
	});
});
