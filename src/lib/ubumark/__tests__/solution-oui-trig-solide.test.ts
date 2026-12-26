/**
 * `solution: oui` des blocs ```trig (avec `placer:`) et ```solide (avec `tracer:`)
 * ===============================================================================
 *
 * Outil 24 (lot `corrige-pdf`, phase 0 validée le 2026-11-30) : le corrigé d'une série
 * imprimée dessine la réponse. Cercle : les points justes en vert sur le cercle à crans ;
 * solide : la flèche juste, en vert. Ni geste ni case : le bloc n'est plus « à construire ».
 */
import { describe, it, expect } from 'vitest';
import { findTrigCirclesToPlace, parseTrigCircleContent } from '../parser/trig-circle-parser';
import { generateTrigCircleTypst } from '../generators/trig-circle-typst';
import { findSolidesToBuild, parseEspaceContent } from '../parser/espace-parser';
import { parseSolideContent } from '../parser/solide-parser';
import { generateEspaceTypst } from '../generators/espace-typst';
import { authorColorTypst, resolveAuthorColor } from '#lib/theme/author-color.ts';

const VERT = authorColorTypst(resolveAuthorColor('vert', 'vert'));

const trig = (...lines: string[]) => parseTrigCircleContent(lines.join('\n'));
const trigErrors = (...lines: string[]) =>
	trig(...lines)
		.errors.map((e) => e.message)
		.join(' ; ');

const CUBE = ['forme: cube 2', 'sommets: A B C D E F G H'];
const solide = (...lines: string[]) => parseSolideContent([...CUBE, ...lines].join('\n'));

describe('```trig — solution: oui', () => {
	it('avec placer: : le cercle est résolu, ses points gardés', () => {
		const { node, errors } = trig('placer: M = 2*pi/3 ; N = -pi/4', 'solution: oui');
		expect(errors).toEqual([]);
		expect(node?.solved).toBe(true);
		expect(node?.placer?.map((p) => p.name)).toEqual(['M', 'N']);
	});

	it('sans placer:, avec case:, avec un angle masqué, autre valeur : erreur située', () => {
		expect(trigErrors('preset: quarters', 'solution: oui')).toMatch(/sans placer:/);
		expect(trigErrors('placer: M = pi/3', 'case: 0', 'solution: oui')).toMatch(/case:/);
		expect(trigErrors('placer: M = ?', 'solution: oui')).toMatch(/masqué/);
		expect(trigErrors('placer: M = pi/3', 'solution: non')).toMatch(/seulement « oui »/);
	});

	it('un cercle résolu n’est pas à placer (aucune case créée)', () => {
		const md = ['```trig', 'placer: M = pi/3', 'solution: oui', '```'].join('\n');
		expect(findTrigCirclesToPlace(md)).toEqual([]);
		expect(findTrigCirclesToPlace(md.replace('solution: oui\n', ''))).toHaveLength(1);
	});

	it('PDF : les crans, puis les points justes nommés, en vert', () => {
		const typst = generateTrigCircleTypst(trig('placer: M = 2*pi/3', 'solution: oui').node!);
		expect(typst).toContain('// Graduations du cercle');
		expect(typst).toContain(`fill: ${VERT}`);
		expect(typst).toContain('text(style: "italic")[M]');
	});

	it('PDF sans solution: oui : jamais le point attendu', () => {
		const typst = generateTrigCircleTypst(trig('placer: M = 2*pi/3').node!);
		expect(typst).not.toContain('text(style: "italic")[M]');
	});
});

describe('```solide — solution: oui', () => {
	it('avec tracer: : la solution est notée', () => {
		const { spec, errors } = solide('tracer: vecteur AB + AD depuis A', 'solution: oui');
		expect(errors).toEqual([]);
		expect(spec?.solution).toBe(true);
	});

	it('sans tracer:, avec case:, autre valeur : erreur située', () => {
		expect(solide('solution: oui').errors.join(' ; ')).toMatch(/sans tracer:/);
		expect(
			solide('tracer: vecteur AB depuis A', 'case: 0', 'solution: oui').errors.join(' ; ')
		).toMatch(/case:/);
		expect(solide('tracer: vecteur AB depuis A', 'solution: non').errors.join(' ; ')).toMatch(
			/seulement « oui »/
		);
	});

	it('un solide résolu n’est pas à construire (aucune case créée)', () => {
		const md = ['```solide', ...CUBE, 'tracer: vecteur AB depuis A', 'solution: oui', '```'].join(
			'\n'
		);
		expect(findSolidesToBuild(md)).toEqual([]);
		expect(findSolidesToBuild(md.replace('solution: oui\n', ''))).toHaveLength(1);
	});

	it('PDF : une flèche de plus que l’énoncé, la seule en vert', () => {
		const lignes = [...CUBE, 'tracer: vecteur AB + AD depuis A'].join('\n');
		const enonce = generateEspaceTypst(parseEspaceContent(lignes, 'solide'));
		const corrige = generateEspaceTypst(parseEspaceContent(`${lignes}\nsolution: oui`, 'solide'));
		expect(enonce).not.toContain(VERT);
		const pointes = (t: string) => (t.match(/polygon\(fill: (black|rgb)/g) ?? []).length;
		expect(pointes(corrige)).toBe(pointes(enonce) + 1);
		expect(
			corrige.match(new RegExp(`polygon\\(fill: ${VERT.replace(/[()]/g, '\\$&')}`, 'g'))
		).toHaveLength(1);
	});
});
