/**
 * La mémoire des objets se range et se restaure (ADR 0049, étape A4), sur un
 * rangement ordinaire — sans carte, sans annulation, sans mise en forme : la
 * pile d'annulation et l'affichage restent à l'outil.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import type { Provenance } from '#lib/atelier/parse.ts';
import type { StoredObject } from '#lib/atelier/persistence.ts';
import { ObjectMemory } from '../object-memory';
import { plainStore } from './rangement';

function bareMemory() {
	const store = plainStore();
	const memory = new ObjectMemory(store, new Atelier(), { definitionChanged: () => {} });
	return { store, memory };
}

const value = (name: string, definition: string): StoredObject => ({
	name,
	kind: 'value',
	definition
});

describe('la mémoire vide', () => {
	it('est vide sans objet, ni cellule, ni titre', () => {
		const { memory } = bareMemory();
		expect(memory.isBlank).toBe(true);
		expect(memory.storedGrid()).toEqual({});
	});

	it('ne l’est plus dès un objet, une cellule ou un titre', () => {
		const withObject = bareMemory().memory;
		withObject.create({ kind: 'value', name: 'a', definition: '2' });
		expect(withObject.isBlank).toBe(false);

		const withCell = bareMemory().memory;
		withCell.editCells([{ column: 2, row: 1, text: '4' }]);
		expect(withCell.isBlank).toBe(false);

		const withTitle = bareMemory().memory;
		withTitle.setTitle(1, 'Notes', (run) => run());
		expect(withTitle.isBlank).toBe(false);
	});
});

describe('ranger la grille', () => {
	it('range les cellules sans nom par adresse et les titres par lettre', () => {
		const { memory } = bareMemory();
		memory.editCells([
			{ column: 2, row: 3, text: 'bleu' },
			{ column: 0, row: 1, text: '4' }
		]);
		memory.setTitle(1, 'Notes', (run) => run());
		expect(memory.storedGrid()).toEqual({
			cells: { C3: 'bleu', A1: '4' },
			titles: { B: 'Notes' }
		});
	});

	it('ne range la graine que si une case tire au hasard', () => {
		const { memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '=1+1' }]);
		expect(memory.storedGrid().seed).toBeUndefined();
		memory.editCells([{ column: 0, row: 2, text: '=ALEA()' }]);
		expect(memory.storedGrid().seed).toBe(memory.gridSeed);
	});

	it('une colonne nommée n’y est pas : ses cellules sont la définition de sa liste', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '4' }]);
		memory.nameColumn(0, 'L');
		expect(memory.storedGrid()).toEqual({});
		expect(store.items.map((o) => o.name)).toEqual(['L']);
	});
});

describe('restaurer', () => {
	it('remplace les objets, les cellules et les titres', () => {
		const { store, memory } = bareMemory();
		memory.create({ kind: 'value', name: 'z', definition: '9' });
		memory.editCells([{ column: 5, row: 5, text: 'vieux' }]);
		memory.setTitle(5, 'Vieux', (run) => run());

		const skipped = memory.restore({
			objects: [value('a', '2'), value('b', 'a+1')],
			grid: { cells: { C3: 'bleu' }, titles: { B: 'Notes' } }
		});

		expect(skipped).toEqual([]);
		expect(store.items.map((o) => [o.name, o.status])).toEqual([
			['a', 'ok'],
			['b', 'ok']
		]);
		expect([...store.cells]).toEqual([['C3', 'bleu']]);
		expect([...store.titles]).toEqual([[1, 'Notes']]);
	});

	it('ce qui est rangé puis restauré se range pareil', () => {
		const first = bareMemory().memory;
		first.editCells([
			{ column: 2, row: 1, text: '3' },
			{ column: 2, row: 2, text: '=C1+ALEA()' }
		]);
		first.setTitle(2, 'Tirages', (run) => run());
		const grid = first.storedGrid();

		const second = bareMemory().memory;
		second.restore({ objects: [], grid });
		expect(second.storedGrid()).toEqual(grid);
		// ⚠️ Jusqu'à A6 les formules lisent la graine de l'HÔTE : les tirages se
		// comparent dans les tests de l'Atelier, pas ici
		expect(second.gridSeed).toBe(first.gridSeed);
	});

	it('pose la graine rangée ; sans graine rangée, une graine neuve', () => {
		const { memory } = bareMemory();
		memory.restore({ objects: [], grid: { seed: 1234 } });
		expect(memory.gridSeed).toBe(1234);
		memory.restore({ objects: [] });
		expect(Number.isInteger(memory.gridSeed)).toBe(true);
	});

	it('une cellule posée sur la colonne d’une liste est écartée : la liste gagne', () => {
		const { store, memory } = bareMemory();
		memory.restore({
			objects: [{ name: 'L', kind: 'list', definition: '1 ; 2', column: 'A' }],
			grid: { cells: { A1: 'intruse', B1: 'libre' } }
		});
		expect([...store.cells]).toEqual([['B1', 'libre']]);
		expect(memory.cell(0, 1)).toBe('1');
	});

	it('une liste rangée sans colonne prend la première colonne libre', () => {
		const { memory } = bareMemory();
		memory.restore({
			objects: [{ name: 'L', kind: 'list', definition: '1 ; 2' }],
			grid: { cells: { A1: 'prise' } }
		});
		expect(memory.columnOf('L')).toBe(1);
	});

	it('un objet refusé est écarté seul, et rendu avec sa raison', () => {
		const { store, memory } = bareMemory();
		const skipped = memory.restore({
			objects: [value('a', '2'), value('a', '3'), value('b', 'a+1')]
		});
		expect(store.items.map((o) => o.name)).toEqual(['a', 'b']);
		expect(skipped).toHaveLength(1);
		expect(skipped[0].name).toBe('a');
		expect(skipped[0].reason).not.toBe('');
	});

	it('une fonction dont l’ensemble est refusé est gardée sur son domaine', () => {
		const { store, memory } = bareMemory();
		const skipped = memory.restore({
			objects: [{ name: 'f', kind: 'function', definition: 'x^2', interval: '[[[' }]
		});
		expect(skipped).toEqual([]);
		expect(store.items).toHaveLength(1);
		expect(store.items[0]).toMatchObject({ name: 'f', status: 'ok' });
		expect(store.items[0]).not.toHaveProperty('interval');
	});

	it('une fonction dont la lettre est refusée est gardée en x', () => {
		const { store, memory } = bareMemory();
		const skipped = memory.restore({
			objects: [{ name: 'f', kind: 'function', definition: 'x^2', letter: 'f' }]
		});
		expect(skipped).toEqual([]);
		expect(store.items[0]).toMatchObject({ name: 'f', status: 'ok' });
		expect(store.items[0]).not.toHaveProperty('letter');
	});

	it('prévient l’outil après chaque objet recréé, avant le suivant, jamais pour un refusé', () => {
		const { store, memory } = bareMemory();
		const seen: [string, number][] = [];
		memory.restore(
			{ objects: [value('a', '2'), value('a', '3'), value('b', 'a+1')] },
			{ restored: (stored) => seen.push([stored.definition, store.items.length]) }
		);
		expect(seen).toEqual([
			['2', 1],
			['a+1', 2]
		]);
	});

	it('le rappel de l’outil court pendant la relecture : la règle des saisies n’y vaut pas', () => {
		const { store, memory } = bareMemory();
		const created: boolean[] = [];
		memory.restore(
			{ objects: [value('a', '6')] },
			{
				restored: () =>
					created.push(
						memory.create({ kind: 'function', name: 'f', definition: 'x^2', interval: '[a;5]' }).ok
					)
			}
		);
		expect(created).toEqual([true]);
		expect(store.items.map((o) => o.name)).toEqual(['a', 'f']);
	});

	it('relit chaque définition avec la provenance donnée', () => {
		const { store, memory } = bareMemory();
		memory.restore(
			{ objects: [value('a', '2'), value('b', '3')] },
			{ provenances: new Map<string, Provenance>([['a', 'mathfield']]) }
		);
		expect(store.items.map((o) => o.provenance)).toEqual(['mathfield', 'url']);
	});

	it('un ensemble à paramètre déjà accepté passe tel quel à la relecture', () => {
		const { store, memory } = bareMemory();
		// Tapé alors que a = 6, cet ensemble (vide) est refusé
		memory.create({ kind: 'value', name: 'a', definition: '6' });
		const typed = memory.create({
			kind: 'function',
			name: 'f',
			definition: 'x^2',
			interval: '[a;5]'
		});
		expect(typed.ok).toBe(false);

		// Relu, son écriture fait foi : la fonction est gardée, le recalcul dit l'erreur
		const skipped = memory.restore({
			objects: [
				value('a', '6'),
				{ name: 'f', kind: 'function', definition: 'x^2', interval: '[a;5]' }
			]
		});
		expect(skipped).toEqual([]);
		expect(store.items[1]).toMatchObject({ name: 'f', interval: '[a;5]', status: 'error' });

		// Et la relecture finie, la règle des saisies revient
		memory.remove('f');
		expect(
			memory.create({ kind: 'function', name: 'f', definition: 'x^2', interval: '[a;5]' }).ok
		).toBe(false);
	});
});
