/**
 * Bloc ```operation — `cases: termes` et `alignement: gauche | droite` : l'opération
 * posée sans résultat, bien ou mal alignée exprès, pour un QCM « Quelle opération est
 * bien posée ? » (phase 0 : `docs/wip/operation-alignement-progress.md`).
 *
 * Lecture des lignes : `_` carreau vide, `,` virgule après le chiffre.
 */

import { describe, expect, it } from 'vitest';
import { parseOperationContent } from '#lib/ubumark/parser/operation-parser.ts';
import {
	buildOperationScene,
	type OperationCell,
	type OperationResultCell,
	type OperationScene
} from '#lib/ubumark/utils/operation-scene.ts';
import { isSolvedOperation } from '#lib/questions/generator/assign-blank-indices.ts';

const parse = (...lines: string[]) => parseOperationContent(lines.join('\n'));
const messages = (...lines: string[]) => parse(...lines).errors.map((e) => e.message);

function scene(...lines: string[]): OperationScene {
	const node = parse(...lines);
	expect(node.errors).toEqual([]);
	return buildOperationScene(node.spec!);
}

const line = (cells: readonly (OperationCell | OperationResultCell)[]) =>
	cells.map((c) => `${c.digit === '' ? '_' : c.digit}${c.comma ? ',' : ''}`).join('');

const rows = (s: OperationScene) => s.terms.map(line);

describe('cases: termes — les nombres seuls, bien posés', () => {
	it('entiers : unités sous unités, pas de colonne de plus, rien au-dessus ni au résultat', () => {
		const s = scene('calcul: 1245 + 87', 'cases: termes');
		expect(rows(s)).toEqual(['1245', '__87']);
		expect(s.result.every((c) => c.digit === '' && !c.blank && !c.comma)).toBe(true);
		expect(s.above.every((m) => m === null)).toBe(true);
	});

	it('décimaux : virgule sous virgule', () => {
		const s = scene('calcul: 125,4 + 3,75', 'cases: termes');
		expect(rows(s)).toEqual(['125,4_', '__3,75']);
	});

	it('soustraction aussi (Q2)', () => {
		expect(rows(scene('calcul: 52 - 7', 'cases: termes'))).toEqual(['52', '_7']);
	});

	it('retenues: oui sans effet : rien à retenir sans résultat', () => {
		const s = scene('calcul: 45 + 37', 'cases: termes', 'retenues: oui');
		expect(s.above.every((m) => m === null)).toBe(true);
		expect(s.terms.flat().every((c) => c.mark === null)).toBe(true);
	});

	it('sans case de question : comptée comme une opération résolue', () => {
		expect(isSolvedOperation(['calcul: 45 + 37', 'cases: termes'])).toBe(true);
		expect(isSolvedOperation(['calcul: 45 + 37', 'cases: Termes'])).toBe(true);
		expect(isSolvedOperation(['calcul: 45 + 37'])).toBe(false);
	});
});

describe('alignement: gauche | droite — mal posée exprès', () => {
	it('gauche, entiers : chaque nombre commence à la première colonne', () => {
		const s = scene('calcul: 1245 + 87', 'cases: termes', 'alignement: gauche');
		expect(rows(s)).toEqual(['1245', '87__']);
	});

	it('gauche, décimaux : la virgule tombe où elle tombe', () => {
		const s = scene('calcul: 125,4 + 3,75', 'cases: termes', 'alignement: gauche');
		expect(rows(s)).toEqual(['125,4', '3,75_']);
	});

	it('droite, décimaux : dernier chiffre sous dernier chiffre, virgule ignorée', () => {
		const s = scene('calcul: 125,4 + 3,75', 'cases: termes', 'alignement: droite');
		expect(rows(s)).toEqual(['125,4', '_3,75']);
	});

	it('soustraction, gauche (Q2)', () => {
		expect(rows(scene('calcul: 52 - 7', 'cases: termes', 'alignement: gauche'))).toEqual([
			'52',
			'7_'
		]);
	});

	it('trois termes', () => {
		const s = scene('calcul: 1245 + 87 + 6', 'cases: termes', 'alignement: gauche');
		expect(rows(s)).toEqual(['1245', '87__', '6___']);
	});

	it('même longueur : grille identique à la bonne, le bloc laisse passer (Q3)', () => {
		const good = scene('calcul: 45 + 37', 'cases: termes');
		const left = scene('calcul: 45 + 37', 'cases: termes', 'alignement: gauche');
		expect(rows(left)).toEqual(rows(good));
	});

	it('autant de décimales : droite redonne la bonne grille, le bloc laisse passer (Q3)', () => {
		const good = scene('calcul: 12,5 + 3,4', 'cases: termes');
		const right = scene('calcul: 12,5 + 3,4', 'cases: termes', 'alignement: droite');
		expect(rows(right)).toEqual(rows(good));
	});

	it('valeur sans accent ni casse', () => {
		expect(parse('calcul: 1245 + 87', 'cases: termes', 'alignement: Gauche').errors).toEqual([]);
	});
});

describe('alignement: — erreurs (message à l’auteur)', () => {
	it('sans cases: termes : refusé', () => {
		expect(messages('calcul: 1245 + 87', 'alignement: gauche')).toEqual([
			'Ligne 2 : alignement: seulement avec cases: termes (une opération mal posée ne se calcule pas)'
		]);
		expect(messages('calcul: 1245 + 87', 'cases: aucune', 'alignement: gauche')).toHaveLength(1);
	});

	it('droite avec des entiers : refusé, ils seraient bien posés', () => {
		expect(messages('calcul: 1245 + 87', 'cases: termes', 'alignement: droite')).toEqual([
			'Ligne 3 : alignement: droite avec des entiers donne une opération bien posée (utilise gauche)'
		]);
	});

	it('valeur inconnue', () => {
		expect(messages('calcul: 1245 + 87', 'cases: termes', 'alignement: milieu')).toEqual([
			'Ligne 3 : alignement « milieu » : valeurs possibles gauche, droite'
		]);
	});

	it('cases: termes sur une multiplication ou une division : refusé', () => {
		expect(messages('calcul: 245 × 3', 'cases: termes')).toEqual([
			'Ligne 2 : cases: termes seulement pour une addition ou une soustraction'
		]);
		expect(messages('calcul: 245 ÷ 5', 'cases: termes')).toEqual([
			'Ligne 2 : cases: termes seulement pour une addition ou une soustraction'
		]);
	});

	it('case: avec cases: termes : refusé (rien à remplir)', () => {
		expect(messages('calcul: 45 + 37', 'cases: termes', 'case: 0')).toEqual([
			'Ligne 3 : case: sans objet avec cases: termes'
		]);
	});
});
