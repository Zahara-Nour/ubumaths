import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import RichTextEditor from '../RichTextEditor.svelte';

/**
 * Écart V322 : la barre ne propose que ce que l'enregistrement garde.
 * Souligné, indice, exposant et alignement du paragraphe n'ont pas d'écriture
 * ubumark : plus de bouton. La couleur s'écrit `[texte]{.nom}` (ADR 0042) :
 * proposée seulement quand l'éditeur écrit du markdown, jamais dans le chat ni
 * dans un message (rendu restreint, sans couleur).
 */
describe('RichTextEditor — barre alignée sur l’enregistrement (V322)', () => {
	async function renderEditor(props: Record<string, unknown>) {
		const result = await render(RichTextEditor, props);
		await new Promise((r) => setTimeout(r, 200));
		return result;
	}

	async function openSection(container: HTMLElement, title: string) {
		container.querySelector<HTMLButtonElement>(`[title="${title}"]`)?.click();
		await new Promise((r) => setTimeout(r, 50));
	}

	it('ne propose ni souligné, ni indice, ni exposant', async () => {
		// La section « Texte » est ouverte d'office
		const { container } = await renderEditor({ markdownValue: '' });

		expect(container.querySelector('[title="Gras"]')).not.toBeNull();
		for (const title of ['Souligné', 'Indice', 'Exposant']) {
			expect(container.querySelector(`[title="${title}"]`), title).toBeNull();
		}
	});

	it('ne propose plus l’alignement du paragraphe', async () => {
		const { container } = await renderEditor({ markdownValue: '' });
		await openSection(container, 'Paragraphe');

		for (const title of ['Aligner à gauche', 'Centrer', 'Aligner à droite', 'Justifier']) {
			expect(container.querySelector(`[title="${title}"]`), title).toBeNull();
		}
	});

	it('propose la couleur quand le texte s’enregistre en markdown', async () => {
		const { container } = await renderEditor({ markdownValue: '' });
		await openSection(container, 'Insertion');

		expect(container.querySelector('[aria-label="Couleur du texte"]')).not.toBeNull();
	});

	it('ne propose pas la couleur dans un message (HTML, rendu restreint)', async () => {
		const { container } = await renderEditor({ htmlValue: '' });
		await openSection(container, 'Insertion');

		expect(container.querySelector('[title="Surlignage"]')).not.toBeNull();
		expect(container.querySelector('[aria-label="Couleur du texte"]')).toBeNull();
	});

	it('ne propose pas la couleur dans le chat', async () => {
		const { container } = await renderEditor({ mode: 'chat', markdownValue: '' });
		await openSection(container, 'Insertion');

		expect(container.querySelector('[aria-label="Couleur du texte"]')).toBeNull();
	});
});

/**
 * Le texte coloré se voit dans l'éditeur : une règle de `app.css` forçait tous
 * les mots en couleur du texte (`!important`), couleur de la barre comprise.
 */
describe('RichTextEditor — texte coloré visible à la réouverture (V322)', () => {
	it('affiche le mot dans la teinte de la palette, gras compris', async () => {
		const { container } = await render(RichTextEditor, {
			markdownValue: 'Lis [attention]{.rouge} et [**ceci**]{.bleu}.'
		});
		await new Promise((r) => setTimeout(r, 300));

		const paragraph = container.querySelector('.ProseMirror p');
		const red = container.querySelector('.ProseMirror span[style*="--color-fig-rouge"]');
		const bold = container.querySelector('.ProseMirror span[style*="--color-fig-bleu"] strong');
		expect(red, 'le mot rouge doit porter sa couleur').not.toBeNull();
		expect(bold, 'le mot bleu en gras doit porter sa couleur').not.toBeNull();

		const text = getComputedStyle(paragraph as Element).color;
		expect(getComputedStyle(red as Element).color).not.toBe(text);
		expect(getComputedStyle(bold as Element).color).not.toBe(text);
		expect(getComputedStyle(bold as Element).color).not.toBe(
			getComputedStyle(red as Element).color
		);
	});
});
