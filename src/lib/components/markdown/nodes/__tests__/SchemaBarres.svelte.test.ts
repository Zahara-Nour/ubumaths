/**
 * Bloc ```schema-barres à l'écran (spécification : `docs/wip/schema-barres-progress.md` § 2,
 * comportements 4, 8, 10 et erreurs)
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { createRawSnippet } from 'svelte';
import { render } from 'vitest-browser-svelte';
import SchemaBarres from '../SchemaBarres.svelte';
import MarkdownRenderer from '../../MarkdownRenderer.svelte';
import { parseSchemaBarresContent } from '#lib/ubumark/parser/schema-barres-parser.ts';
import { SCHEMA_BARRES_UNAVAILABLE } from '#lib/ubumark/types/schema-barres.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

const node = (...lines: string[]) => parseSchemaBarresContent(lines.join('\n'));

const PRIMES = [
	'Or : ? (4) ; 70 (2)',
	'Argent : ? (4)',
	'Bronze : ? (2,5) ; -80 (1,5)',
	'total : 320 €'
];

describe('SchemaBarres — schéma', () => {
	it('8. un SVG role="img" dont le nom donne les barres, jamais les étiquettes', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...PRIMES) }
		});
		const svgs = screen.container.querySelectorAll('svg[role="img"]');
		expect(svgs).toHaveLength(1);
		const label = svgs[0].getAttribute('aria-label') ?? '';
		expect(label).toBe('Schéma en barres : Or, Argent, Bronze');
		expect(label).not.toContain('320');
		expect(label).not.toContain('70');
	});

	it('un rectangle par segment, une partie manquante en pointillés sans fond', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...PRIMES) }
		});
		const rects = screen.container.querySelectorAll('rect');
		expect(rects).toHaveLength(5);
		const missing = screen.container.querySelectorAll('.schema-barres-manquant');
		expect(missing).toHaveLength(1);
		expect(getComputedStyle(missing[0]).fill).toBe('none');
		expect(missing[0].getAttribute('stroke-dasharray')).not.toBeNull();
		const full = screen.container.querySelector(
			'.schema-barres-segment:not(.schema-barres-manquant)'
		)!;
		expect(getComputedStyle(full).fill).not.toBe('none');
	});

	it('étiquettes, noms et accolades écrits dans le dessin', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...PRIMES, 'Cuivre : ? (2) = 9 €') }
		});
		const text = screen.container.textContent ?? '';
		for (const expected of ['Or', 'Argent', 'Bronze', '70', '80', '320 €', '9 €']) {
			expect(text, expected).toContain(expected);
		}
		expect(screen.container.querySelectorAll('polyline')).toHaveLength(2);
	});

	it('couleurs du thème : aucune écrite en dur, fond discret des segments pleins', async () => {
		const target = mainElement();
		const screen = await render(SchemaBarres, { target, props: { node: node(...PRIMES) } });
		const svg = screen.container.querySelector('svg')!;
		for (const el of svg.querySelectorAll('*')) {
			expect(el.hasAttribute('fill'), el.tagName).toBe(false);
			expect(el.hasAttribute('stroke'), el.tagName).toBe(false);
		}
		const probe = target.appendChild(document.createElement('span'));
		probe.style.color = 'var(--color-muted)';
		const muted = getComputedStyle(probe).color;
		probe.remove();
		const full = svg.querySelector('.schema-barres-segment:not(.schema-barres-manquant)')!;
		expect(getComputedStyle(full).fill).toBe(muted);
	});

	it('tient sur un téléphone de 390 px', async () => {
		const narrow = mainElement();
		narrow.style.width = '358px';
		const screen = await render(SchemaBarres, {
			target: narrow,
			props: { node: node(...PRIMES, 'Cuivre : ? (2) = 9 € le lot') }
		});
		const width = screen.container.querySelector('svg')!.getBoundingClientRect().width;
		expect(width).toBeLessThanOrEqual(358);
		expect(width).toBeGreaterThan(250);
	});
});

describe('SchemaBarres — bloc en erreur', () => {
	it('le prof voit le message situé', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node('sans deux-points'), showErrors: true }
		});
		expect(screen.container.textContent).toContain('Ligne 1 :');
		expect(screen.container.querySelector('svg')).toBeNull();
	});

	it('l’élève voit un cadre neutre', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node('sans deux-points'), showErrors: false }
		});
		expect(screen.container.textContent).toContain(SCHEMA_BARRES_UNAVAILABLE);
		expect(screen.container.textContent).not.toContain('Ligne 1');
	});
});

describe('SchemaBarres — branché dans le rendu Markdown', () => {
	it('10. au premier niveau et dans un item de liste', async () => {
		const screen = await render(MarkdownRenderer, {
			target: mainElement(),
			props: {
				content: [
					'```schema-barres',
					'Or : ? (4)',
					'```',
					'',
					'1. Et celui-ci ?',
					'',
					'   ```schema-barres',
					'   A : ? ; ?',
					'   total : 9',
					'   ```'
				].join('\n') as ResolvedMarkdown
			}
		});
		expect(screen.container.querySelectorAll('svg[role="img"]')).toHaveLength(2);
	});
});

describe('SchemaBarres — colonne étroite (case choix sur téléphone, n° 34)', () => {
	/** Corps du texte rendu, en px : la police en unités, réduite comme le dessin */
	function renderedFontPx(svg: SVGSVGElement): number {
		return (
			(Number(svg.getAttribute('font-size')) * svg.getBoundingClientRect().width) /
			svg.viewBox.baseVal.width
		);
	}

	async function inColumn(widthPx: number) {
		const column = mainElement().appendChild(document.createElement('div'));
		column.style.width = `${widthPx}px`;
		const screen = await render(SchemaBarres, {
			target: column,
			props: { node: node('Tom : ? (3)', 'Léa : ? (3) ; 20 (1)', 'total : 220') }
		});
		const svg = screen.container.querySelector('svg[role="img"]') as SVGSVGElement;
		await expect.poll(() => svg.viewBox.baseVal.width).toBeGreaterThan(0);
		return svg;
	}

	it('258 px : barres raccourcies, le texte rendu garde au moins 12 px', async () => {
		const svg = await inColumn(258);
		await expect.poll(() => renderedFontPx(svg)).toBeGreaterThanOrEqual(11.9);
		expect(svg.getBoundingClientRect().width).toBeLessThanOrEqual(258);
	});

	it('colonne large : dessin à sa taille de fiche, texte au-dessus de 12 px', async () => {
		const svg = await inColumn(1100);
		expect(svg.getBoundingClientRect().width).toBeLessThan(1100);
		expect(renderedFontPx(svg)).toBeGreaterThan(13);
	});
});

describe('SchemaBarres — nombres à écrire (outil n° 32)', () => {
	const LEA = ['Tom : ?', 'Léa : ? ; ?12', 'total : ?84 €'];
	const texts = (container: Element) =>
		[...container.querySelectorAll('text')].map((t) => t.textContent);

	it('sans case de saisie : un cadre vide par nombre caché, jamais le nombre', async () => {
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...LEA) }
		});
		expect(screen.container.querySelectorAll('rect.schema-barres-case')).toHaveLength(2);
		expect(texts(screen.container)).not.toContain('12');
		expect(texts(screen.container)).toContain('€');
	});

	it('`solution: oui` ou `fill` : les nombres écrits, teintés selon leur verdict', async () => {
		const solution = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...LEA, 'solution: oui') }
		});
		expect(texts(solution.container)).toEqual(expect.arrayContaining(['12', '84 €']));
		const answers = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...LEA), fill: ['12', '80'], verdicts: [true, false] }
		});
		const written = [...answers.container.querySelectorAll('text')];
		expect(written.find((t) => t.textContent === '12')?.classList).toContain('schema-barres-juste');
		expect(written.find((t) => t.textContent === '80 €')?.classList).toContain(
			'schema-barres-faux'
		);
	});

	it('case de saisie : posée sur chaque cadre, dans le dessin', async () => {
		const cell = createRawSnippet((rank: () => number) => ({
			render: () => `<input data-rang="${rank()}" />`
		}));
		const screen = await render(SchemaBarres, {
			target: mainElement(),
			props: { node: node(...LEA), cell }
		});
		const inputs = [...screen.container.querySelectorAll('input')];
		expect(inputs.map((i) => i.dataset.rang)).toEqual(['0', '1']);
		expect(screen.container.querySelectorAll('rect.schema-barres-case')).toHaveLength(0);
		const frame = screen.container.querySelector('.schema-barres-cadre')?.getBoundingClientRect();
		const box = screen.container.querySelector('.schema-barres-saisie')?.getBoundingClientRect();
		expect(box).toBeDefined();
		if (!box) return;
		expect(frame).toBeDefined();
		if (!frame) return;
		expect(box.left).toBeGreaterThanOrEqual(frame.left);
		expect(box.right).toBeLessThanOrEqual(frame.right);
	});
});
