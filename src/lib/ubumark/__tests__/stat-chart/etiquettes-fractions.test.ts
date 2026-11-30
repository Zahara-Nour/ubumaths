/**
 * Fractions dans la légende d'un diagramme circulaire : ```circulaire avec
 * `étiquettes: fractions` (outil 44, chantier outil-demi-circulaire, phase 0
 * validée le 2026-11-30 ; CM2-124, CM2-158).
 *
 * La légende écrit la part de chaque catégorie, part ÷ total, simplifiée
 * (2 sur 10 → 1/5), en étage à l'écran et au PDF ; le numéro reste dans la part.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { generateStatChartTypst } from '../../generators/stat-chart-typst';
import { buildStatChartScene, type PieScene } from '../../utils/stat-chart-scene';

// =============================================================================
// Helpers
// =============================================================================

const COCKTAIL = 'Orange = 2\nAnanas = 3\nCitron = 4\nGrenadine = 1';
const FRACTIONS = `étiquettes: fractions\n${COCKTAIL}`;

function pie(source: string): PieScene {
	const node = parseStatChartContent('circulaire', source);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return buildStatChartScene(node.spec) as PieScene;
}

// =============================================================================
// Tests
// =============================================================================

describe('étiquettes: fractions — lecture', () => {
	it('lit étiquettes: fractions', () => {
		expect(parseStatChartContent('circulaire', FRACTIONS).spec?.labels).toBe('fractions');
	});

	it('« fraction » sans s : erreur qui nomme le bon mot', () => {
		const node = parseStatChartContent('circulaire', `étiquettes: fraction\n${COCKTAIL}`);
		expect(node.errors.map((e) => e.message).join(' ')).toMatch(/fractions/);
	});
});

describe('étiquettes: fractions — légende', () => {
	it('part ÷ total, simplifiée (exemple du cocktail)', () => {
		const legend = pie(FRACTIONS).legend;
		expect(legend.map((item) => item.fraction)).toEqual([
			{ num: '1', den: '5' },
			{ num: '3', den: '10' },
			{ num: '2', den: '5' },
			{ num: '1', den: '10' }
		]);
		expect(legend.map((item) => item.text)).toEqual([
			'Orange — 1/5',
			'Ananas — 3/10',
			'Citron — 2/5',
			'Grenadine — 1/10'
		]);
	});

	it('pourcentages saisis : 35 % → 7/20', () => {
		const legend = pie('étiquettes: fractions\nA = 35 %\nB = 65 %').legend;
		expect(legend.map((item) => item.text)).toEqual(['A — 7/20', 'B — 13/20']);
	});

	it('pourcentages décimaux : 12,5 % → 1/8', () => {
		const legend = pie('étiquettes: fractions\nA = 12,5 %\nB = 87,5 %').legend;
		expect(legend.map((item) => item.text)).toEqual(['A — 1/8', 'B — 7/8']);
	});

	// Revue : fromNumber abandonnait au-delà de 4 décimales et le bloc cassait
	it('pourcentages à 7 décimales : fractions exactes, sans erreur', () => {
		const legend = pie('étiquettes: fractions\nA = 12,3456789 %\nB = 87,6543211 %').legend;
		expect(legend.map((item) => item.text)).toEqual([
			'A — 123456789/1000000000',
			'B — 876543211/1000000000'
		]);
	});

	it('une part nulle : 0, sans fraction en étage ; un seul secteur : 1', () => {
		const legend = pie('étiquettes: fractions\nA = 0\nB = 4').legend;
		expect(legend.map((item) => item.text)).toEqual(['A — 0', 'B — 1']);
		expect(legend.map((item) => item.fraction)).toEqual([undefined, undefined]);
	});

	it('demi-disque : mêmes fractions (outil 88)', () => {
		const legend = pie(`forme: demi-disque\n${FRACTIONS}`).legend;
		expect(legend.map((item) => item.text)).toEqual([
			'Orange — 1/5',
			'Ananas — 3/10',
			'Citron — 2/5',
			'Grenadine — 1/10'
		]);
	});

	it('les autres étiquettes ne portent pas de fraction', () => {
		expect(pie(COCKTAIL).legend.every((item) => item.fraction === undefined)).toBe(true);
	});

	it('la description dit les fractions de la légende', () => {
		expect(pie(FRACTIONS).description).toBe(
			'Diagramme circulaire : Orange 1/5, Ananas 3/10, Citron 2/5, Grenadine 1/10.'
		);
	});

	it('le numéro reste dans la part', () => {
		expect(pie(FRACTIONS).sectors.map((s) => s.marker)).toEqual([1, 2, 3, 4]);
	});
});

describe('étiquettes: fractions — PDF', () => {
	it('fraction en étage (display(frac) de Typst) dans la légende', () => {
		const typst = generateStatChartTypst(parseStatChartContent('circulaire', FRACTIONS), {});
		expect(typst).toContain('$display(frac(1, 5))$');
		expect(typst).toContain('$display(frac(3, 10))$');
		expect(typst).not.toContain('1/5');
	});

	it('une part nulle reste écrite 0, sans frac', () => {
		const typst = generateStatChartTypst(
			parseStatChartContent('circulaire', 'étiquettes: fractions\nA = 0\nB = 4'),
			{}
		);
		expect(typst).not.toContain('frac(');
		expect(typst).toContain('stack(spacing: 4pt');
	});

	it('lignes de légende écartées : les fractions en étage ne se chevauchent pas', () => {
		const typst = generateStatChartTypst(parseStatChartContent('circulaire', FRACTIONS), {});
		expect(typst).toContain('stack(spacing: 10pt');
	});
});
