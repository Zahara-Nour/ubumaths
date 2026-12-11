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

/** Éditeur du cahier : les pastilles y sont lues. */
const CAHIER = { curriculumPoints: true };

function allerRetour(md: string): string {
	return tipTapToMarkdown(markdownToTipTap(md, CAHIER));
}

describe('pastille de point dans l’éditeur', () => {
	it('revient à l’identique', () => {
		const md = `Tangente à une courbe [[point:${ID}|Équation de la tangente]].`;
		expect(allerRetour(md)).toBe(md);
	});

	it('nœud atomique `curriculumPoint`, identifiant et repère en attributs', () => {
		const json = markdownToTipTap(`x [[point:${ID}|Tangente]]`, CAHIER);
		expect(json.content?.[0].content).toContainEqual({
			type: 'curriculumPoint',
			attrs: { id: ID, label: 'Tangente' }
		});
	});

	it('dans un encadré d’activité aussi', () => {
		const md = `> [!cours]\n> Dérivée [[point:${ID}|Nombre dérivé]]`;
		expect(tipTapToMarkdown(markdownToTipTap(md, { activityCallouts: true, ...CAHIER }))).toBe(md);
	});
});

describe('pastille de point à la lecture (parser)', () => {
	it('nœud `curriculum-point`, jamais un lien', () => {
		const ast = parseMarkdown(`Cours [[point:${ID}|Tangente]] fini`, CAHIER);
		const paragraph = ast.children[0] as { children: { type: string }[] };
		expect(paragraph.children.map((c) => c.type)).toEqual(['text', 'curriculum-point', 'text']);
	});

	it('avec une sélection (`#3`), ce n’est pas une pastille', () => {
		const ast = parseMarkdown(`[[point:${ID}#3|Tangente]]`, CAHIER);
		const paragraph = ast.children[0] as { children: { type: string }[] };
		expect(paragraph.children.map((c) => c.type)).not.toContain('curriculum-point');
	});
});

/** Texte visible d'un AST (contenus des nœuds texte, dans l'ordre). */
function visibleText(md: string, options = {}): string {
	return JSON.stringify(parseMarkdown(md, options))
		.match(/"content":"[^"]*"/g)!
		.map((c) => c.slice(11, -1))
		.join('');
}

describe('hors du cahier (chat…) : la pastille reste du texte visible (audit de la PR 3)', () => {
	it('sans l’option, aucun nœud `curriculum-point` : le texte tapé se lit tel quel', () => {
		const md = `Salut [[point:${ID}|texte caché au prof]] !`;
		expect(JSON.stringify(parseMarkdown(md))).not.toContain('curriculum-point');
		expect(visibleText(md)).toContain(`[[point:${ID}|texte caché au prof]]`);
	});

	it('dans une cellule de tableau ou une liste aussi', () => {
		const md = `- a [[point:${ID}|caché]]\n\n| x | y |\n|---|---|\n| 1 | [[point:${ID}|caché]] |`;
		expect(JSON.stringify(parseMarkdown(md))).not.toContain('curriculum-point');
	});

	it('éditeur sans catalogue : la pastille reste du texte', () => {
		const json = markdownToTipTap(`x [[point:${ID}|Tangente]]`);
		expect(JSON.stringify(json)).not.toContain('curriculumPoint');
	});
});

describe('repère et tableaux (revue de la PR 3)', () => {
	it('repère avec `$`, `*`, `_`, `` ` `` : retirés à l’export, pas de marqueur interne qui fuit (F6)', () => {
		const json = {
			type: 'doc',
			content: [
				{
					type: 'paragraph',
					content: [
						{
							type: 'curriculumPoint',
							attrs: { id: ID, label: 'Dérivée de $x^2$ *vite* `code` a_b' }
						}
					]
				}
			]
		};
		const md = tipTapToMarkdown(json);
		expect(md).toBe(`[[point:${ID}|Dérivée de x^2 vite code a b]]`);
		const back = markdownToTipTap(md, CAHIER);
		expect(JSON.stringify(back)).not.toContain('§M:');
		expect(JSON.stringify(back)).toContain('"type":"curriculumPoint"');
	});

	it('pastille dans une cellule de tableau : la cellule n’est pas coupée par le `|` du repère (F7)', () => {
		const md = `| Séance | Point |\n|---|---|\n| 1 | [[point:${ID}|Tangente]] |`;
		const ast = parseMarkdown(md, CAHIER);
		const table = ast.children[0] as unknown as { rows: { content: string }[][] };
		expect(table.rows.map((r) => r.map((c) => c.content))).toEqual([
			['1', `[[point:${ID}|Tangente]]`]
		]);
	});

	it('référence de ressource dans une cellule : même règle (défaut ancien, F7)', () => {
		const md = `| a | b |\n|---|---|\n| [[exercise:${ID}|Exercice 5]] | x |`;
		const ast = parseMarkdown(md);
		const table = ast.children[0] as unknown as { rows: { content: string }[][] };
		expect(table.rows.map((r) => r.map((c) => c.content))).toEqual([
			[`[[exercise:${ID}|Exercice 5]]`, 'x']
		]);
	});
});
