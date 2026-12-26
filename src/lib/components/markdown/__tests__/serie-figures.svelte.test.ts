/**
 * Série d'automatismes à l'écran : figure à compléter (outil 112, PR 2)
 * ====================================================================
 *
 * L'énoncé et le corrigé figés (`buildSerie`) passent par le rendu de l'écran : la figure
 * à compléter, dans un item de liste, est dessinée (jamais du code) ; au corrigé
 * (`solution: oui`), la construction attendue est montrée, comme en mode correction ;
 * à l'énoncé, non.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import MarkdownRenderer from '../MarkdownRenderer.svelte';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '#lib/worksheets/serie-automatismes.ts';

const CERCLE = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 10',
	'verifier: cercle c = cercle(O, passant=A)',
	'---',
	'O = point(5, 5)',
	'A = point(8, 5)',
	'```'
].join('\n');

const MODELE = {
	id: 'cercle',
	title: 't',
	grades: ['6e'],
	level: 1,
	status: 'draft',
	variations: [
		{
			statement: `Trace le cercle de centre $O$ qui passe par $A$.\n\n${CERCLE}`,
			variables: [{ name: 'a', expression: '3' }]
		}
	]
} as unknown as QuestionTemplate;

const serie = buildSerie(new Map([[MODELE.id, MODELE]]), [{ templateId: MODELE.id, seed: 1 }]);

async function rendu(content: string): Promise<HTMLElement> {
	const screen = await render(MarkdownRenderer, { props: { content } });
	const el = screen.container as HTMLElement;
	await expect.poll(() => el.querySelectorAll('svg').length).toBeGreaterThan(0);
	return el;
}

describe('série d’automatismes — figure à compléter à l’écran', () => {
	it('énoncé : la figure de départ dessinée, sans la construction attendue', async () => {
		const el = await rendu(serie.statement);
		expect(el.textContent).not.toContain('verifier:');
		expect(el.querySelector('[data-testid="bon-cercle"]')).toBeNull();
	});

	it('corrigé : le cercle attendu, comme en mode correction', async () => {
		const el = await rendu(serie.solution);
		expect(el.textContent).not.toContain('verifier:');
		await expect.poll(() => el.querySelector('[data-testid="bon-cercle"]')).not.toBeNull();
	});
});
