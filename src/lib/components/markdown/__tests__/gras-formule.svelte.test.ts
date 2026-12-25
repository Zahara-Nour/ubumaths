/**
 * Formule écrite dans du gras, à l'écran (V401) : en gras comme le texte autour,
 * grandes parenthèses, flèches, racines et barres comprises.
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import MarkdownRenderer from '../MarkdownRenderer.svelte';

/** Les formules affichées, une fois dessinées par MathLive */
async function formules(content: string): Promise<HTMLElement[]> {
	const screen = await render(MarkdownRenderer, { props: { content } });
	const spans = () => [...screen.container.querySelectorAll<HTMLElement>('math-span')];
	await expect
		.poll(
			() => spans().length > 0 && spans().every((s) => s.shadowRoot?.querySelector('.ML__base'))
		)
		.toBe(true);
	return spans();
}

/** Style calculé d'un morceau d'une formule */
function style(formule: HTMLElement, selecteur: string, pseudo?: string): CSSStyleDeclaration {
	const morceau = formule.shadowRoot?.querySelector(selecteur);
	if (!morceau) throw new Error(`${selecteur} absent de la formule`);
	return getComputedStyle(morceau, pseudo);
}

const graisse = (formule: HTMLElement) => style(formule, '.ML__base').fontWeight;

describe('formule dans du gras (V401)', () => {
	it('grasse dans le gras, maigre hors du gras', async () => {
		const [dehors, dedans, seule] = await formules('Comme $a=1$, **on a $b=2$**. Donc **$P=G$**.');
		expect(graisse(dehors)).toBe('400');
		expect(graisse(dedans)).toBe('700');
		expect(graisse(seule)).toBe('700');
	});

	it('barre de fraction et grande parenthèse plus épaisses', async () => {
		const formule = String.raw`$\left(\dfrac{1}{2}\right)$`;
		const [maigre, grasse] = await formules(`${formule} puis **${formule}**`);
		const barre = (f: HTMLElement) => parseFloat(style(f, '.ML__frac-line', '::after').minHeight);
		const trait = (f: HTMLElement) =>
			parseFloat(
				style(f, '[class*="ML__delim-size"]').getPropertyValue('-webkit-text-stroke-width')
			);
		expect(barre(grasse)).toBeGreaterThan(barre(maigre));
		expect(trait(maigre)).toBe(0);
		expect(trait(grasse)).toBeGreaterThan(0);
	});

	it('trait de `cancel` : son épaisseur ne change pas, la formule reste lisible', async () => {
		const formule = String.raw`$\cancel{x+1}$`;
		const [maigre, grasse] = await formules(`${formule} puis **${formule}**`);
		expect(style(grasse, 'svg').strokeWidth).toBe(style(maigre, 'svg').strokeWidth);
	});

	it('flèche de vecteur épaissie', async () => {
		const formule = String.raw`$\overrightarrow{AB}$`;
		const [maigre, grasse] = await formules(`${formule} puis **${formule}**`);
		expect(parseFloat(style(grasse, 'svg').strokeWidth)).toBeGreaterThan(
			parseFloat(style(maigre, 'svg').strokeWidth)
		);
	});
});
