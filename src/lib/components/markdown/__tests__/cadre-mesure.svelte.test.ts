/**
 * Cadre arrondi mesuré de la solution (chantier panier-test-ux, PR C)
 *
 * MathLive 0.111.4 retire `display` de `\htmlStyle` : le cadre d'une solution
 * avait la hauteur de la police, une fraction en débordait. La solution est
 * désormais marquée (`framedLatex`) et `MathInline` pose par-dessus un cadre
 * mesuré sur ses caractères (`measured-frame.ts`), décision de David du
 * 2026-12-09.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import InlineMarkdown from '../InlineMarkdown.svelte';
import { colorLatex } from '#lib/questions/simple-correction-markdown.ts';

// Fonctions
async function formula(content: string): Promise<{ container: HTMLElement; host: HTMLElement }> {
	const screen = await render(InlineMarkdown, { props: { content } });
	const container = screen.container as HTMLElement;
	await expect.poll(() => frameOf(container)).not.toBeNull();
	const host = container.querySelector<HTMLElement>('math-span');
	if (!host) throw new Error('formule absente');
	return { container, host };
}

function frameOf(container: HTMLElement): HTMLElement | null {
	const host = container.querySelector('math-span');
	return host?.shadowRoot?.querySelector<HTMLElement>('[data-measured-frames] > div') ?? null;
}

function frameElement(container: HTMLElement): HTMLElement {
	const frame = frameOf(container);
	if (!frame) throw new Error('cadre absent');
	return frame;
}

/** Zone des caractères de la partie encadrée, à l'écran */
function inkRect(host: HTMLElement): DOMRect {
	const part = host.shadowRoot?.querySelector('.cadre-mesure');
	if (!part) throw new Error('partie encadrée absente');
	const rects: DOMRect[] = [];
	const range = document.createRange();
	const walker = document.createTreeWalker(part, NodeFilter.SHOW_TEXT);
	for (let node = walker.nextNode(); node; node = walker.nextNode()) {
		if (!node.textContent?.replace(/\u200b/g, '').trim()) continue;
		range.selectNodeContents(node);
		rects.push(...range.getClientRects());
	}
	for (const line of part.querySelectorAll('.ML__frac-line')) {
		rects.push(line.getBoundingClientRect());
	}
	const left = Math.min(...rects.map((r) => r.left));
	const top = Math.min(...rects.map((r) => r.top));
	const right = Math.max(...rects.map((r) => r.right));
	const bottom = Math.max(...rects.map((r) => r.bottom));
	return new DOMRect(left, top, right - left, bottom - top);
}

/**
 * Le cadre entoure-t-il les caractères ? Attendu par `expect.poll` : les polices
 * de MathLive se chargent après le premier rendu (en CI surtout), la formule
 * grandit et le cadre se recale à l'image suivante.
 */
function encloses(container: HTMLElement, host: HTMLElement): boolean {
	const frame = frameOf(container)?.getBoundingClientRect();
	if (!frame || frame.height === 0) return false;
	const ink = inkRect(host);
	return (
		frame.left < ink.left &&
		frame.right > ink.right &&
		frame.top < ink.top &&
		frame.bottom > ink.bottom
	);
}

describe('cadre mesuré de la solution', () => {
	it('une fraction est entièrement dans son cadre, aux coins arrondis', async () => {
		const { container, host } = await formula(
			`avant $= ${colorLatex(String.raw`\frac{3x+1}{x^2-4}`, 'solution', true)}$ après`
		);
		await expect.poll(() => encloses(container, host), { timeout: 5000 }).toBe(true);
		expect(getComputedStyle(frameElement(container)).borderTopLeftRadius).toBe('4px');
	});

	it('le cadre reste dans la boîte de la formule (rien à rogner pour un conteneur qui défile)', async () => {
		const { container, host } = await formula(
			`$${colorLatex(String.raw`\sqrt{\frac{3}{4}}`, 'solution', true)}$`
		);
		await expect.poll(() => encloses(container, host), { timeout: 5000 }).toBe(true);
		await expect
			.poll(() => {
				const frame = frameElement(container).getBoundingClientRect();
				const box = host.getBoundingClientRect();
				return frame.top >= box.top - 0.5 && frame.bottom <= box.bottom + 0.5;
			})
			.toBe(true);
	});

	it('carte retournée (miroir) : le cadre reste sur la formule', async () => {
		const { container, host } = await formula(
			`$${colorLatex(String.raw`\frac{1}{2}+\frac{1}{3}`, 'solution', true)}$`
		);
		await expect.poll(() => encloses(container, host), { timeout: 5000 }).toBe(true);
		container.style.transform = 'scaleX(-1)';
		// Fin de la transition d'une carte retournée : les cadres se recalent
		container.dispatchEvent(new Event('transitionend', { bubbles: true }));
		await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
		expect(encloses(container, host)).toBe(true);
	});

	it('aucun style dans le HTML de la page : tout est dans le shadow DOM de la formule', async () => {
		const { container } = await formula(`$${colorLatex('8', 'correct', true)}$`);
		expect(container.innerHTML).not.toMatch(/style="/);
	});

	it('une formule sans solution encadrée ne reçoit aucun calque', async () => {
		const screen = await render(InlineMarkdown, { props: { content: String.raw`$\frac{1}{2}$` } });
		const container = screen.container as HTMLElement;
		await expect
			.poll(() => container.querySelector('math-span')?.shadowRoot?.querySelector('.ML__frac-line'))
			.not.toBeNull();
		expect(
			container.querySelector('math-span')?.shadowRoot?.querySelector('[data-measured-frames]')
		).toBeNull();
	});
});
