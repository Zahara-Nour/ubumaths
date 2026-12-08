/**
 * Pastille de point `[[point:<uuid>|<intitulé>]]` : aller-retour Markdown → TipTap → Markdown
 * ===========================================================================================
 *
 * Chantier `cahier-de-texte`, PR 3 (David, 2026-12-08) : la pastille est un nœud
 * atomique dans l'éditeur (on l'efface d'un bloc) et revient à l'identique.
 */

import { describe, it, expect } from 'vitest';
import { tipTapToMarkdown } from '../markdown-export';
import { markdownToTipTap } from '../markdown-import';
import { parseMarkdown } from '#lib/ubumark/index.ts';

const ID = '11111111-1111-4111-8111-111111111111';

function allerRetour(md: string): string {
	return tipTapToMarkdown(markdownToTipTap(md));
}

describe('pastille de point dans l’éditeur', () => {
	it('revient à l’identique', () => {
		const md = `Tangente à une courbe [[point:${ID}|Équation de la tangente]].`;
		expect(allerRetour(md)).toBe(md);
	});

	it('nœud atomique `curriculumPoint`, identifiant et repère en attributs', () => {
		const json = markdownToTipTap(`x [[point:${ID}|Tangente]]`);
		expect(json.content?.[0].content).toContainEqual({
			type: 'curriculumPoint',
			attrs: { id: ID, label: 'Tangente' }
		});
	});

	it('dans un encadré d’activité aussi', () => {
		const md = `> [!cours]\n> Dérivée [[point:${ID}|Nombre dérivé]]`;
		expect(tipTapToMarkdown(markdownToTipTap(md, { activityCallouts: true }))).toBe(md);
	});
});

describe('pastille de point à la lecture (parser)', () => {
	it('nœud `curriculum-point`, jamais un lien', () => {
		const ast = parseMarkdown(`Cours [[point:${ID}|Tangente]] fini`);
		const paragraph = ast.children[0] as { children: { type: string }[] };
		expect(paragraph.children.map((c) => c.type)).toEqual(['text', 'curriculum-point', 'text']);
	});

	it('avec une sélection (`#3`), ce n’est pas une pastille', () => {
		const ast = parseMarkdown(`[[point:${ID}#3|Tangente]]`);
		const paragraph = ast.children[0] as { children: { type: string }[] };
		expect(paragraph.children.map((c) => c.type)).not.toContain('curriculum-point');
	});
});
