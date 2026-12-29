/** « Tout publier » dans le plan du chapitre : où est le bouton, et ce qu'il envoie. */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { ComponentProps } from 'svelte';
import ChapterSectionsEditor from '../ChapterSectionsEditor.svelte';

const CHAPITRE = '11111111-1111-4111-8111-111111111111';
const SECTION = '33333333-3333-4333-8333-333333333333';
const QUAND = '2026-10-02T05:36:02.215Z';

type Props = ComponentProps<typeof ChapterSectionsEditor>;
type Objectif = Props['checklistItems'][number];
type Serie = NonNullable<Props['chapterSeries']>[number];

function objectif(id: string, partiel: Partial<Objectif> = {}): Objectif {
	return {
		id,
		content: `Objectif ${id}`,
		description: null,
		groupName: null,
		sectionId: SECTION,
		sectionOrder: 0,
		publishedAt: null,
		...partiel
	} as Objectif;
}

function serie(id: string, groupName: string | null): Serie {
	return {
		id,
		seriesId: `s-${id}`,
		form: 'flash',
		title: `Série ${id}`,
		seriesType: 'course',
		groupName,
		partName: null,
		notion: null,
		notionPart: null,
		sectionId: null,
		sectionOrder: 0,
		publishedAt: null
	};
}

async function rendre(
	partiel: Partial<Pick<Props, 'checklistItems' | 'chapterSeries'>> & { masquee?: boolean },
	modele = false
) {
	const { masquee, ...contenu } = partiel;
	const { container } = await render(ChapterSectionsEditor, {
		...(modele ? { templateId: CHAPITRE } : { chapterId: CHAPITRE }),
		sections: [{ id: SECTION, title: 'Les exercices', displayOrder: 0, hidden: masquee ?? false }],
		documents: [],
		exercises: [],
		checklistItems: [],
		worksheets: [],
		onAdd: () => {},
		onEditChecklistItem: () => {},
		...contenu
	} as Props);
	return container as HTMLElement;
}

function boutons(racine: HTMLElement): HTMLButtonElement[] {
	return [...racine.querySelectorAll('button')].filter((b) =>
		b.textContent?.includes('Tout publier')
	);
}

describe('« Tout publier »', () => {
	it('compte les seuls éléments préparés de la section', async () => {
		const racine = await rendre({
			checklistItems: [objectif('a'), objectif('b'), objectif('c', { publishedAt: QUAND })]
		});
		expect(boutons(racine)).toHaveLength(1);
		expect(boutons(racine)[0].textContent).toContain('Tout publier (2)');
	});

	it('disparaît quand il ne reste rien à publier', async () => {
		const racine = await rendre({ checklistItems: [objectif('a', { publishedAt: QUAND })] });
		expect(boutons(racine)).toHaveLength(0);
	});

	it('n’existe pas dans un modèle', async () => {
		expect(boutons(await rendre({ checklistItems: [objectif('a')] }, true))).toHaveLength(0);
	});

	it('n’existe pas sur une section masquée, même affichée', async () => {
		const racine = await rendre({ checklistItems: [objectif('a')], masquee: true });
		await page.getByRole('switch').click();
		await expect.element(page.getByText('Les exercices')).toBeVisible();
		expect(boutons(racine)).toHaveLength(0);
	});

	it('existe sur « Non classé »', async () => {
		const racine = await rendre({ checklistItems: [objectif('a', { sectionId: null })] });
		expect(boutons(racine)[0].getAttribute('aria-label')).toContain('Non classé');
	});

	it('bloc « Je vérifie… » : un bouton pour le bloc et un par groupe', async () => {
		const racine = await rendre({
			chapterSeries: [serie('a', 'Arbres'), serie('b', 'Arbres'), serie('c', 'Espérance')]
		});
		expect(boutons(racine).map((b) => b.textContent?.trim())).toEqual([
			'Tout publier (3)',
			'Tout publier (2)',
			'Tout publier (1)'
		]);
	});

	it('un seul groupe : pas de bouton en double', async () => {
		const racine = await rendre({ chapterSeries: [serie('a', 'Arbres'), serie('b', 'Arbres')] });
		expect(boutons(racine)).toHaveLength(1);
	});

	it('demande confirmation, puis envoie les éléments', async () => {
		const racine = await rendre({ checklistItems: [objectif('a'), objectif('b')] });
		const form = racine.querySelector<HTMLFormElement>('form[action="?/publishMany"]')!;
		let envoye: string | null = null;
		form.addEventListener(
			'submit',
			(e) => {
				e.preventDefault();
				e.stopImmediatePropagation();
				envoye = String(new FormData(form).get('items'));
			},
			{ capture: true }
		);

		boutons(racine)[0].click();
		await expect
			.element(page.getByText('2 objectifs seront visibles par les élèves.'))
			.toBeVisible();
		expect(envoye).toBeNull();

		await page.getByRole('dialog').getByRole('button', { name: 'Tout publier' }).click();
		await expect.poll(() => envoye).not.toBeNull();
		expect(JSON.parse(envoye!)).toEqual([
			{ contentType: 'checklist', itemId: 'a', label: 'Objectif a' },
			{ contentType: 'checklist', itemId: 'b', label: 'Objectif b' }
		]);
	});
});
