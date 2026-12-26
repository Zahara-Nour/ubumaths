/**
 * Encadrés d'activité du cahier de texte : `> [!cours]`, `> [!exercices]`,
 * `> [!évaluation]`, `> [!automatismes]`, `> [!correction]` (chantier
 * cahier-de-texte, PR 2). Reconnus seulement avec l'option `activityCallouts`
 * (le cahier) ; ailleurs, citation ordinaire, texte intact (décision de David du
 * 2026-12-08).
 */

import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import type { BlockquoteNode } from '#lib/ubumark/index.ts';

function firstQuote(md: string, activityCallouts?: boolean): BlockquoteNode {
	const node = parseMarkdown(md, { activityCallouts }).children[0] as BlockquoteNode;
	expect(node.type).toBe('blockquote');
	return node;
}

describe('encadré d’activité, option activityCallouts', () => {
	it.each([
		['cours', 'lesson'],
		['exercices', 'exercises'],
		['évaluation', 'assessment'],
		['evaluation', 'assessment'],
		['Automatismes', 'automatisms'],
		['correction', 'correction']
	] as const)('> [!%s] → activité %s, marqueur retiré', (word, kind) => {
		const node = firstQuote(`> [!${word}]\n> Manuel p. 112, ex. 4`, true);
		expect(node.activity).toBe(kind);
		expect(node.callout).toBeUndefined();
		const text = JSON.stringify(node.children);
		expect(text).toContain('Manuel p. 112');
		expect(text).not.toContain('[!');
	});

	it('texte sur la ligne du marqueur : début du contenu', () => {
		const node = firstQuote('> [!exercices] Feuille 3', true);
		expect(node.activity).toBe('exercises');
		expect(JSON.stringify(node.children)).toContain('Feuille 3');
	});

	it('rappel / méthode / attention restent des encadrés de détail', () => {
		const node = firstQuote('> [!méthode] On isole x', true);
		expect(node.callout).toBe('method');
		expect(node.activity).toBeUndefined();
	});

	it('mot inconnu : citation ordinaire, texte intact', () => {
		const node = firstQuote('> [!devoir] Lire', true);
		expect(node.activity).toBeUndefined();
		expect(node.callout).toBeUndefined();
		expect(JSON.stringify(node.children)).toContain('[!devoir]');
	});
});

describe('hors du cahier (sans l’option)', () => {
	it('> [!cours] : citation ordinaire, texte intact', () => {
		const node = firstQuote('> [!cours] Les suites');
		expect(node.activity).toBeUndefined();
		expect(JSON.stringify(node.children)).toContain('[!cours]');
	});
});
