/**
 * Paragraphe entre deux sous-listes, à l'écran (écart V315)
 *
 * « On note X » écrit entre deux sous-listes d'un item s'affichait après la seconde.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import MarkdownRenderer from '../MarkdownRenderer.svelte';

const contenu = [
	'1. Une urne contient des boules.',
	'   - 3 rouges',
	'   - 2 vertes',
	'',
	'   On note X le nombre de boules rouges tirées.',
	'',
	'   a) Loi de X ?',
	'   b) Espérance de X ?'
].join('\n');

describe('V315 — paragraphe entre deux sous-listes', () => {
	it('s’affiche entre elles, dans l’ordre du texte', async () => {
		const screen = await render(MarkdownRenderer, { props: { content: contenu } });
		const el = screen.container;
		await expect.poll(() => el.textContent ?? '').toContain('Espérance');
		const texte = (el.textContent ?? '').replace(/\s+/g, ' ');
		const ordre = ['2 vertes', 'On note X', 'Loi de X'].map((t) => texte.indexOf(t));
		expect(ordre.every((i) => i >= 0)).toBe(true);
		expect(ordre).toEqual([...ordre].sort((a, b) => a - b));
	});
});
