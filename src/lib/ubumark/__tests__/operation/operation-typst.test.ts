/**
 * Bloc ```operation au PDF (texte Typst produit ; compilation réelle :
 * `operation-typst-compilation.test.ts`)
 */

import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { generateOperationTypst } from '#lib/ubumark/generators/operation-typst.ts';
import { parseOperationContent } from '#lib/ubumark/parser/operation-parser.ts';
import { OPERATION_UNAVAILABLE } from '#lib/ubumark/types/operation.ts';

const typst = (...lines: string[]) =>
	generateOperationTypst(parseOperationContent(lines.join('\n')));

describe('bloc ```operation au PDF', () => {
	it('à remplir : grille de carreaux, termes écrits, résultat vide, trait sous le dernier terme', () => {
		const out = typst('calcul: 45 + 37');
		// Signe + 3 colonnes de chiffres
		expect(out).toContain('columns: (0.7cm,) * 4');
		expect(out).toContain('table.hline(y: 3,');
		expect(out).toContain('[+]');
		for (const d of ['4', '5', '3', '7']) expect(out).toContain(`[#[${d}]]`);
		// Ni le résultat ni la retenue
		expect(out).not.toContain('[#[8]]');
		expect(out).not.toContain('[#[2]]');
		expect(out).not.toContain('text(size: 7pt)');
	});

	it('résolue : résultat et retenues écrits', () => {
		const out = typst('calcul: 45 + 37', 'cases: aucune');
		expect(out).toContain('[#[8]]');
		expect(out).toContain('[#[2]]');
		expect(out).toContain('text(size: 7pt)[1]');
	});

	it('soustraction : signe moins typographique ; cassage : chiffres barrés', () => {
		expect(typst('calcul: 52 - 37')).toContain('[−]');
		const out = typst('calcul: 302 - 7', 'méthode: cassage', 'cases: aucune');
		expect(out).toContain('strike(stroke: 1pt)[3]');
		expect(out).toContain('text(size: 7pt)[12]');
	});

	it('décimaux : virgule placée sur le chiffre des unités', () => {
		expect(typst('calcul: 2,5 + 1,5')).toContain('text(weight: "bold")[,]');
	});

	it('nombres à placer (outil 119, Q5) : le calcul en ligne, puis un quadrillage vide', () => {
		const out = typst('calcul: 1245 + 87', 'placer: oui');
		expect(out).toContain('Pose et calcule : 1\u202F245 + 87');
		// Signe + 5 colonnes, retenues + 2 termes + résultat : 24 carreaux vides, aucun chiffre
		expect(out).toContain('columns: (0.7cm,) * 6');
		expect(out).not.toMatch(/\[#\[\d\]\]/);
		expect(out).not.toContain('table.hline');
		expect(typst('calcul: 12,5 - 3,75', 'placer: oui')).toContain('Pose et calcule : 12,5 − 3,75');
	});

	it('bloc en erreur : cadre neutre, jamais d’erreur de compilation', () => {
		expect(typst('calcul: 3 - 5')).toContain(OPERATION_UNAVAILABLE);
	});

	it('branché dans generateTypst', () => {
		const out = generateTypst(parseMarkdown('```operation\ncalcul: 45 + 37\n```'));
		expect(out).toContain('table.hline');
	});
});
