/**
 * Bloc ```operation — `placer: oui` (outil 119) : la grille arrive avec chaque nombre
 * mal calé, l'élève décale chaque ligne d'une colonne (◀ ▶) puis calcule le résultat
 * (phase 0 : `docs/wip/outil-operation-placer-progress.md`).
 *
 * Lecture des lignes : `_` carreau vide, `,` virgule après le chiffre.
 */

import { describe, expect, it } from 'vitest';
import { parseOperationContent } from '#lib/ubumark/parser/operation-parser.ts';
import {
	buildOperationScene,
	operationPlacement,
	placedTermRow,
	type OperationCell,
	type OperationScene
} from '#lib/ubumark/utils/operation-scene.ts';
import {
	commaFromAnswer,
	digitsFromAnswer,
	placedAnswer,
	readPlacedAnswer,
	misplacedLines,
	wrongComma
} from '#lib/ubumark/utils/operation-answer.ts';
import type { OperationSpec } from '#lib/ubumark/types/operation.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { validateAnswer, validateAnswerDetailed } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection } from '#lib/questions/simple-correction.ts';

const parse = (...lines: string[]) => parseOperationContent(lines.join('\n'));
const messages = (...lines: string[]) => parse(...lines).errors.map((e) => e.message);

function spec(...lines: string[]): OperationSpec {
	const node = parse(...lines);
	expect(node.errors).toEqual([]);
	return node.spec!;
}

const line = (cells: readonly OperationCell[]) =>
	cells.map((c) => `${c.digit === '' ? '_' : c.digit}${c.comma ? ',' : ''}`).join('');

/** Les lignes de termes posées aux colonnes `firsts` */
function rowsAt(s: OperationSpec, scene: OperationScene, firsts: readonly number[]): string[] {
	return s.terms.map((t, r) => line(placedTermRow(t, firsts[r], scene.columns)));
}

describe('placer: oui — lecture du bloc', () => {
	it('réglage lu, cases du résultat à remplir', () => {
		const s = spec('calcul: 1245 + 87', 'placer: oui');
		expect(s.placer).toBe(true);
		expect(s.cells).toBe('résultat');
	});

	it('placer: non ou absent : rien ne change', () => {
		expect(spec('calcul: 1245 + 87', 'placer: non').placer).toBeUndefined();
		expect(spec('calcul: 1245 + 87').placer).toBeUndefined();
	});

	it('soustraction aussi (Q6)', () => {
		expect(spec('calcul: 52 - 7', 'placer: oui').placer).toBe(true);
	});
});

describe('placer: — erreurs (message à l’auteur, comportement 12)', () => {
	it('avec cases: aucune ou termes : refusé', () => {
		expect(messages('calcul: 1245 + 87', 'cases: aucune', 'placer: oui')).toEqual([
			'Ligne 3 : placer: seulement avec des cases à remplir (cases: résultat)'
		]);
		expect(messages('calcul: 1245 + 87', 'cases: termes', 'placer: oui')).toEqual([
			'Ligne 3 : placer: seulement avec des cases à remplir (cases: résultat)'
		]);
	});

	it('avec alignement: refusé', () => {
		expect(messages('calcul: 1245 + 87', 'placer: oui', 'alignement: gauche')).toContain(
			'Ligne 2 : placer: et alignement: ne vont pas ensemble (l’élève place lui-même les nombres)'
		);
	});

	it('sur une multiplication ou une division : refusé', () => {
		expect(messages('calcul: 245 × 3', 'placer: oui')).toEqual([
			'Ligne 2 : placer: seulement pour une addition ou une soustraction'
		]);
		expect(messages('calcul: 245 ÷ 5', 'placer: oui')).toEqual([
			'Ligne 2 : placer: seulement pour une addition ou une soustraction'
		]);
	});

	it('valeur inconnue', () => {
		expect(messages('calcul: 1245 + 87', 'placer: peut-être')).toEqual([
			'Ligne 2 : placer « peut-être » : valeurs possibles oui, non'
		]);
	});
});

describe('la scène : largeur de l’opération bien posée, virgule du résultat non dessinée', () => {
	it('addition d’entiers : la colonne de la retenue finale en plus, comme aujourd’hui', () => {
		const s = spec('calcul: 1245 + 87', 'placer: oui');
		const scene = buildOperationScene(s);
		expect(scene.columns).toBe(5);
		expect(scene.result.every((c) => c.blank && !c.comma)).toBe(true);
	});

	it('décimaux : la virgule du résultat n’est pas dessinée (Q2)', () => {
		const scene = buildOperationScene(spec('calcul: 12,5 + 3,75', 'placer: oui'));
		expect(scene.columns).toBe(5);
		expect(scene.decimals).toBe(2);
		expect(scene.result.some((c) => c.comma)).toBe(false);
	});

	it('cases: aucune (bonne réponse affichée) : l’opération résolue ordinaire', () => {
		const s = { ...spec('calcul: 12,5 + 3,75', 'placer: oui'), cells: 'aucune' as const };
		const scene = buildOperationScene(s);
		expect(scene.result.some((c) => c.comma)).toBe(true);
		expect(scene.terms.map(line)).toEqual(['12,5_', '_3,75']);
	});
});

describe('operationPlacement : bonne place et place de départ (comportements 2, 6, Q3)', () => {
	it('ligne 119 : 87 collé à gauche sous 12 de 1 245, deux ▶ pour le bien placer', () => {
		const s = spec('calcul: 1245 + 87', 'placer: oui');
		const scene = buildOperationScene(s);
		const p = operationPlacement(s, scene);
		expect(rowsAt(s, scene, p.start)).toEqual(['_1245', '_87__']);
		expect(rowsAt(s, scene, p.correct)).toEqual(['_1245', '___87']);
		expect(p.correct.map((c, r) => c - p.start[r])).toEqual([0, 2]);
	});

	it('bornes : un nombre ne sort jamais de la grille', () => {
		const s = spec('calcul: 1245 + 87', 'placer: oui');
		const p = operationPlacement(s, buildOperationScene(s));
		expect(p.min).toEqual([0, 0]);
		expect(p.max).toEqual([1, 3]);
	});

	it('décimaux collés à gauche : la virgule tombe où elle tombe', () => {
		const s = spec('calcul: 125,4 + 3,75', 'placer: oui');
		const scene = buildOperationScene(s);
		const p = operationPlacement(s, scene);
		expect(rowsAt(s, scene, p.start)).toEqual(['_125,4_', '_3,75__']);
		expect(rowsAt(s, scene, p.correct)).toEqual(['_125,4_', '___3,75']);
	});

	it('soustraction : pas de colonne de plus', () => {
		const s = spec('calcul: 52 - 7', 'placer: oui');
		const scene = buildOperationScene(s);
		const p = operationPlacement(s, scene);
		expect(rowsAt(s, scene, p.start)).toEqual(['52', '7_']);
		expect(rowsAt(s, scene, p.correct)).toEqual(['52', '_7']);
	});

	it('trois termes', () => {
		const s = spec('calcul: 1245 + 87 + 6', 'placer: oui');
		const scene = buildOperationScene(s);
		expect(rowsAt(s, scene, operationPlacement(s, scene).start)).toEqual([
			'_1245',
			'_87__',
			'_6___'
		]);
	});

	it('déjà bien placés collés à gauche : collés à droite au départ (Q3)', () => {
		const s = spec('calcul: 12,5 + 34,75', 'placer: oui');
		const scene = buildOperationScene(s);
		const p = operationPlacement(s, scene);
		expect(rowsAt(s, scene, p.start)).toEqual(['__12,5', '_34,75']);
		expect(p.start).not.toEqual(p.correct);
	});

	it('même forme (45 + 37) : bien placés au départ, le bloc laisse passer (Q3)', () => {
		const s = spec('calcul: 45 + 37', 'placer: oui');
		const p = operationPlacement(s, buildOperationScene(s));
		expect(p.start).toEqual(p.correct);
	});
});

describe('la réponse : le résultat, et le décalage de chaque ligne s’il y en a un', () => {
	it('bien placés : le résultat seul (juge ordinaire inchangé)', () => {
		expect(placedAnswer('1\\,332', [0, 0], false)).toBe('1\\,332');
	});

	it('mal placés : le résultat suivi des décalages', () => {
		expect(placedAnswer('1\\,332', [0, -2], false)).toBe('1\\,332@0;-2');
		expect(placedAnswer('', [0, -2], false)).toBe('@0;-2');
	});

	it('rien saisi, nombres à leur place de départ : vide', () => {
		expect(placedAnswer('', [0, -2], true)).toBe('');
	});

	it('bien placés, résultat vide : les décalages gardés (retour sur la question)', () => {
		expect(placedAnswer('', [0, 0], false)).toBe('@0;0');
	});

	it('lecture', () => {
		expect(readPlacedAnswer('1\\,332@0;-2')).toEqual({ result: '1\\,332', shifts: [0, -2] });
		expect(readPlacedAnswer('1\\,332')).toEqual({ result: '1\\,332', shifts: null });
		expect(readPlacedAnswer('')).toEqual({ result: '', shifts: null });
		expect(readPlacedAnswer('@0;0')).toEqual({ result: '', shifts: [0, 0] });
	});

	it('lignes mal placées : les décalages non nuls', () => {
		expect(misplacedLines('1\\,332@0;-2')).toEqual([false, true]);
		expect(misplacedLines('1\\,332')).toEqual([]);
		expect(misplacedLines('@0;0')).toEqual([false, false]);
	});

	it('décimaux : la virgule de l’élève remise dans la grille au retour', () => {
		const scene = buildOperationScene(spec('calcul: 12,5 + 3,75', 'placer: oui'));
		expect(digitsFromAnswer(scene, '16{,}25')).toEqual(['', '1', '6', '2', '5']);
		expect(commaFromAnswer(scene, '16{,}25')).toBe(2);
	});

	it('décimaux : virgule oubliée ou mal placée signalée, comme la multiplication', () => {
		const scene = buildOperationScene(spec('calcul: 12,5 + 3,75', 'placer: oui'));
		expect(wrongComma(scene, 2)).toBeNull();
		expect(wrongComma(scene, null)).toBe('absente');
		expect(wrongComma(scene, 3)).toBe('mal placée');
	});
});

describe('dans une question : une case, jugée placement compris (comportements 4, 10, 11, Q4)', () => {
	const instance = (() => {
		const statement = ['```operation', 'calcul: 1245 + 87', 'placer: oui', '```'].join('\n');
		const template = {
			id: 'test-operation-placer',
			title: 'Opération à poser',
			status: 'draft',
			variations: [{ statement: templateMarkdown(statement) }],
			grades: ['CE2'],
			level: 1
		} as QuestionTemplate;
		const result = generateInstance(template, 42);
		if (!result.success) throw new Error(result.errors.join(' ; '));
		return result.instance;
	})();

	it('une seule case, réponse = le résultat', () => {
		expect(instance.blanks).toHaveLength(1);
		expect(instance.blanks?.[0]).toMatchObject({ expectedAnswer: '1332', operation: true });
	});

	it('bien placés et résultat juste : juste', () => {
		expect(validateAnswer('1\\,332', instance, '1\\,332').status).toBe('correct');
	});

	it('bien placés, résultat faux : faux', () => {
		expect(validateAnswer('1\\,322', instance, '1\\,322').isCorrect).toBe(false);
	});

	it('résultat juste mais un nombre mal placé : faux, avec le message (Q4)', () => {
		const verdict = validateAnswer('1\\,332@0;-2', instance, '1\\,332@0;-2');
		expect(verdict.isCorrect).toBe(false);
		const detailed = validateAnswerDetailed(instance, { values: ['1\\,332@0;-2'] });
		expect(detailed.status).toBe('incorrect');
		// Pas de remarque du juge : la grille et le corrigé le disent déjà (revue, message en double)
		// Ni relue comme une formule (« Nombre « 0 » écrit après un facteur… », CI de #3838)
		expect(detailed.blanks[0].remarks).toEqual([]);
	});

	it('bien placés, résultat vide : faux', () => {
		expect(validateAnswer('@0;0', instance, '@0;0').isCorrect).toBe(false);
	});

	it('décalage illisible (valeur forgée) : faux, sans remarque', () => {
		expect(validateAnswer('1332@x', instance, '1332@x').isCorrect).toBe(false);
		for (const value of ['1332@x', '@0;0', '1332@0;0;0']) {
			const detailed = validateAnswerDetailed(instance, { values: [value] });
			expect(detailed.status).toBe('incorrect');
			expect(detailed.blanks[0].remarks).toEqual([]);
		}
	});
});

describe('au corrigé : la réponse de l’élève, jamais les décalages', () => {
	const statement = ['```operation', 'calcul: 1245 + 87', 'placer: oui', '```'].join('\n');
	const result = generateInstance(
		{
			id: 'test-operation-placer-corrige',
			title: 'Opération à poser',
			status: 'draft',
			variations: [{ statement: templateMarkdown(statement) }],
			grades: ['CE2'],
			level: 1
		} as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	const instance = result.instance;

	const studentOf = (value: string) => {
		const answer = { values: [value] };
		const verdict = validateAnswerDetailed(instance, answer);
		return JSON.stringify(buildSimpleCorrection(instance, answer, verdict));
	};

	it('mal placé : le résultat et « nombre mal placé », sans @', () => {
		const shown = studentOf('1332@0;-2');
		expect(shown).toContain('nombre mal placé');
		expect(shown).toContain('1332');
		expect(shown).not.toContain('@');
	});

	it('bien placé : le résultat seul', () => {
		const shown = studentOf('1332');
		expect(shown).not.toContain('mal placé');
		expect(shown).not.toContain('@');
	});
});
