/**
 * Couleurs de la correction d'une réponse (`--color-answer-*`, app.css) : palette
 * de TinyMath, lisible dans les deux modes — contraste ≥ 4,5 sur la page et sur
 * une carte, comme les couleurs nommées des figures (`named-colors.test.ts`).
 */

import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { describe, expect, it } from 'vitest';

// Outils
function luminance(hex: string): number {
	const [r, g, b] = [1, 3, 5]
		.map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
		.map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
	return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrast(a: string, b: string): number {
	const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
	return (hi + 0.05) / (lo + 0.05);
}

const css = readFileSync(resolve(process.cwd(), 'src/app.css'), 'utf8');

/** Lit `--<nom>: light-dark(#clair, #sombre)` dans app.css */
function readLightDark(name: string): { light: string; dark: string } {
	const match = css.match(
		new RegExp(`--${name}:\\s*light-dark\\(\\s*(#[0-9a-fA-F]{6})\\s*,\\s*(#[0-9a-fA-F]{6})\\s*\\)`)
	);
	if (!match) throw new Error(`--${name} absent de app.css ou hors de la forme light-dark(#…, #…)`);
	return { light: match[1].toLowerCase(), dark: match[2].toLowerCase() };
}

// Constantes
const STATUSES = ['correct', 'unoptimal', 'incorrect'] as const;
const TINYMATH = { correct: '#a3d651', unoptimal: '#ffc400', incorrect: '#ef9a9a' };
const LIGHT_BACKGROUNDS = [
	readLightDark('color-background').light,
	readLightDark('color-card').light
];
const DARK_BACKGROUNDS = [readLightDark('color-background').dark, readLightDark('color-card').dark];

// Tests
describe('couleurs de la correction', () => {
	it.each(STATUSES)(
		'%s : contraste ≥ 4,5 sur la page et sur une carte, dans les deux modes',
		(status) => {
			const { light, dark } = readLightDark(`color-answer-${status}`);
			for (const bg of LIGHT_BACKGROUNDS) expect(contrast(light, bg)).toBeGreaterThanOrEqual(4.5);
			for (const bg of DARK_BACKGROUNDS) expect(contrast(dark, bg)).toBeGreaterThanOrEqual(4.5);
		}
	);

	it.each(STATUSES)('%s : en sombre, la teinte de TinyMath telle quelle', (status) => {
		expect(readLightDark(`color-answer-${status}`).dark).toBe(TINYMATH[status]);
	});
});
