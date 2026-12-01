/**
 * `solution: oui` des blocs ```patron et ```cubes (avec leur geste)
 * =================================================================
 *
 * Outil 112 (lot `serie-gestes-ecole`, phase 0 validée le 2026-12-01) : le corrigé d'une
 * série imprimée dessine la réponse, comme ```solide (outil 24). Ni geste ni case : le
 * bloc n'est plus « à construire ».
 */
import { describe, it, expect } from 'vitest';
import {
	findCubesToBuild,
	findPatronsToBuild,
	parseEspaceContent
} from '../../parser/espace-parser';
import { generateEspaceTypst } from '../../generators/espace-typst';

const cubes = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'cubes');
const patron = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'patron');
const HAUTEURS = 'hauteurs: 2 1 1 / 1 0 1';

describe('```cubes — solution: oui', () => {
	it('avec dessiner: ou retrouver: : la solution est notée', () => {
		for (const task of ['dessiner: face', 'retrouver: face, droite']) {
			const node = cubes(HAUTEURS, task, 'solution: oui');
			expect(node.errors).toEqual([]);
			expect(node.spec?.kind === 'cubes' && node.spec.solution).toBe(true);
		}
	});

	it('sans geste, avec case:, autre valeur : erreur située', () => {
		expect(cubes(HAUTEURS, 'solution: oui').errors.join(' ; ')).toMatch(
			/sans dessiner: ni retrouver:/
		);
		expect(
			cubes(HAUTEURS, 'dessiner: face', 'case: 0', 'solution: oui').errors.join(' ; ')
		).toMatch(/case:/);
		expect(cubes(HAUTEURS, 'dessiner: face', 'solution: non').errors.join(' ; ')).toMatch(
			/seulement « oui »/
		);
	});

	it('un assemblage résolu n’est pas à construire (aucune case créée)', () => {
		const md = ['```cubes', HAUTEURS, 'dessiner: face', 'solution: oui', '```'].join('\n');
		expect(findCubesToBuild(md)).toEqual([]);
		expect(findCubesToBuild(md.replace('solution: oui\n', ''))).toHaveLength(1);
	});

	it('PDF : la vue coloriée, comme le corrigé (solved)', () => {
		const resolu = generateEspaceTypst(cubes(HAUTEURS, 'dessiner: face', 'solution: oui'));
		const corrige = generateEspaceTypst(cubes(HAUTEURS, 'dessiner: face'), { solved: true });
		const vide = generateEspaceTypst(cubes(HAUTEURS, 'dessiner: face'));
		expect(resolu).toBe(corrige);
		expect(resolu).not.toBe(vide);
	});
});

describe('```patron — solution: oui', () => {
	it('avec designer: ou completer: : la solution est notée', () => {
		for (const task of [['marquer: face 1', 'designer: voisines'], ['completer: 5']]) {
			const node = patron('solide: cube', ...task, 'solution: oui');
			expect(node.errors).toEqual([]);
			expect(node.spec?.kind === 'patron' && node.spec.solution).toBe(true);
		}
	});

	it('sans geste, avec case:, autre valeur : erreur située', () => {
		expect(patron('solide: cube', 'solution: oui').errors.join(' ; ')).toMatch(
			/sans designer: ni completer:/
		);
		expect(
			patron('solide: cube', 'completer: 5', 'case: 0', 'solution: oui').errors.join(' ; ')
		).toMatch(/case:/);
		expect(patron('solide: cube', 'completer: 5', 'solution: non').errors.join(' ; ')).toMatch(
			/seulement « oui »/
		);
	});

	it('un patron résolu n’est pas à construire (aucune case créée)', () => {
		const md = ['```patron', 'solide: cube', 'completer: 5', 'solution: oui', '```'].join('\n');
		expect(findPatronsToBuild(md)).toEqual([]);
		expect(findPatronsToBuild(md.replace('solution: oui\n', ''))).toHaveLength(1);
	});

	it('PDF : le patron résolu, comme le corrigé (solved)', () => {
		for (const task of [['marquer: face 1', 'designer: voisines'], ['completer: 5']]) {
			const resolu = generateEspaceTypst(patron('solide: cube', ...task, 'solution: oui'));
			const corrige = generateEspaceTypst(patron('solide: cube', ...task), { solved: true });
			const vide = generateEspaceTypst(patron('solide: cube', ...task));
			expect(resolu).toBe(corrige);
			expect(resolu).not.toBe(vide);
		}
	});
});
