import { describe, expect, it } from 'vitest';
import { findFigureBlocks, parseFigure } from '../../src/lib/ubumark/parser/figure-parser';
import { buildFigureScene } from '../../src/lib/ubumark/utils/figure-scene';
import { lignesASonder } from './lignes-a-sonder';

// Ce que sonde-figures fait de chaque texte tiré : messages de la scène de chaque bloc
function messagesDesFigures(texte: string): { blocs: number; messages: string[] } {
	const lignes = lignesASonder(texte);
	const messages: string[] = [];
	const blocs = findFigureBlocks(lignes);
	for (const b of blocs) {
		const scene = buildFigureScene(parseFigure(lignes, b.startIndex, b.endIndex));
		for (const e of [...scene.errors, ...scene.warnings]) messages.push(e.message);
	}
	return { blocs: blocs.length, messages };
}

const FIGURE_JUSTE = [
	'```figure',
	'fenetre: -1 ; 3 ; -1 ; 1',
	'---',
	'A = point(0, 0)',
	'B = point(2, 0)',
	'segment(A, B)',
	'```'
];
const FIGURE_FAUSSE = [
	'```figure',
	'fenetre: -1 ; 3 ; -1 ; 1',
	'---',
	'A = point(0, 0)',
	'segment(A, D)',
	'```'
];

/** Bloc à éléments (choix ou associer) dont chaque élément est une figure */
function blocDeFigures(ouverture: string, figures: string[][]): string {
	const elements = figures.flatMap(([premiere, ...suite]) => [
		`- ${premiere}`,
		...suite.map((l) => `  ${l}`)
	]);
	return ['Laquelle montre un segment ?', '', ouverture, ...elements, '````'].join('\n');
}

describe('lignesASonder — figures posées dans un élément (outil 87)', () => {
	it('voit chaque figure des choix', () => {
		const texte = blocDeFigures('````choix', [FIGURE_JUSTE, FIGURE_JUSTE, FIGURE_JUSTE]);
		expect(messagesDesFigures(texte)).toEqual({ blocs: 3, messages: [] });
	});

	it("signale la figure fausse d'un choix", () => {
		const texte = blocDeFigures('````choix', [FIGURE_JUSTE, FIGURE_FAUSSE]);
		const { blocs, messages } = messagesDesFigures(texte);
		expect(blocs).toBe(2);
		expect(messages.length).toBeGreaterThan(0);
		expect(messages.join(' ')).toMatch(/D/);
	});

	it("signale la figure fausse d'un élément d'associer", () => {
		const texte = blocDeFigures('````associer', [FIGURE_FAUSSE, FIGURE_JUSTE]);
		const { blocs, messages } = messagesDesFigures(texte);
		expect(blocs).toBe(2);
		expect(messages.length).toBeGreaterThan(0);
	});

	it("juge comme avant une figure de premier niveau posée à côté d'un choix", () => {
		const texte = [...FIGURE_FAUSSE, '', blocDeFigures('````choix', [FIGURE_JUSTE])].join('\n');
		const { blocs, messages } = messagesDesFigures(texte);
		expect(blocs).toBe(2);
		expect(messages.join(' ')).toMatch(/D/);
	});

	it('laisse intact un texte sans bloc à éléments', () => {
		const texte = ['Énoncé', '', ...FIGURE_FAUSSE, '', '  - une ligne en retrait'].join('\n');
		expect(lignesASonder(texte)).toEqual(texte.split('\n'));
		expect(messagesDesFigures(texte).blocs).toBe(1);
	});
});
