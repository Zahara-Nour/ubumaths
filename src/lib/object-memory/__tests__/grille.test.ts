/**
 * Les listes et les textes de la grille dans la mémoire des objets (ADR 0048,
 * étape A3), sur un rangement ordinaire — sans carte, sans annulation, sans
 * mise en forme ni diagramme (ceux-là restent à l'outil).
 */

import { describe, it, expect } from 'vitest';
import { GRID_COLUMNS, GRID_ROWS, MAX_TITLE_LENGTH } from '#lib/atelier/grid.ts';
import { ObjectMemory } from '../object-memory';
import { plainStore } from './rangement';

function bareMemory() {
	const store = plainStore();
	const memory = new ObjectMemory({ store });
	return { store, memory };
}

describe('écrire dans une colonne sans nom', () => {
	it('range le texte par adresse, le relit, et avance le compteur', () => {
		const { store, memory } = bareMemory();
		expect(memory.editCells([{ column: 2, row: 3, text: 'bleu' }])).toEqual({ ok: true });
		expect([...store.cells]).toEqual([['C3', 'bleu']]);
		expect(memory.cell(2, 3)).toBe('bleu');
		expect(memory.cell(2, 4)).toBe('');
		expect(store.revision).toBe(1);
		expect(store.items).toEqual([]);
	});

	it('un texte vide retire la cellule ; un geste sans effet ne compte pas', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '4' }]);
		memory.editCells([{ column: 0, row: 1, text: '4' }]);
		expect(store.revision).toBe(1);
		memory.editCells([{ column: 0, row: 1, text: '' }]);
		expect(store.cells.size).toBe(0);
		expect(store.revision).toBe(2);
	});

	it('répartit « 1 ; 2 » vers le bas', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 2, text: '1 ; 2' }]);
		expect([...store.cells]).toEqual([
			['A2', '1'],
			['A3', '2']
		]);
	});

	it('refuse le geste entier pour une cellule hors de la grille', () => {
		const { store, memory } = bareMemory();
		const refused = memory.editCells([
			{ column: 0, row: 1, text: '1' },
			{ column: GRID_COLUMNS, row: 1, text: '2' }
		]);
		expect(refused).toEqual({
			ok: false,
			message: 'Cette cellule est hors de la grille (A1 à Z200).'
		});
		expect(memory.editCells([{ column: 0, row: GRID_ROWS + 1, text: '1' }]).ok).toBe(false);
		expect(store.cells.size).toBe(0);
		expect(store.revision).toBe(0);
	});

	it('calcule une formule et range sa valeur', () => {
		const { store, memory } = bareMemory();
		memory.editCells([
			{ column: 0, row: 1, text: '3' },
			{ column: 1, row: 1, text: '=a1+2' }
		]);
		expect(memory.cell(1, 1)).toBe('=A1+2');
		expect(memory.cellValue(1, 1)).toMatchObject({ kind: 'number', value: 5 });
		expect(memory.cellValue(0, 1)).toMatchObject({ kind: 'number', value: 3 });
		expect(store.cellValues.get('B1')).toMatchObject({ kind: 'number', value: 5 });
		expect(memory.lastGridComputed).toBe(1);
	});
});

describe('nommer une colonne', () => {
	it('ses cellules deviennent la définition de la liste', () => {
		const { store, memory } = bareMemory();
		memory.editCells([
			{ column: 1, row: 1, text: '4' },
			{ column: 1, row: 3, text: '6' }
		]);
		const created = memory.nameColumn(1, 'L');
		expect(created.ok && created.object).toMatchObject({ kind: 'list', name: 'L', column: 1 });
		expect(store.cells.size).toBe(0);
		expect(memory.listAt(1)?.name).toBe('L');
		expect(memory.columnOf('L')).toBe(1);
		expect([memory.cell(1, 1), memory.cell(1, 2), memory.cell(1, 3)]).toEqual(['4', '', '6']);
	});

	it('refuse une colonne déjà nommée ; un nom refusé laisse les cellules en place', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '4' }]);
		memory.nameColumn(0, 'L');
		expect(memory.nameColumn(0, 'M')).toEqual({
			ok: false,
			message: 'La colonne A est déjà la liste L.'
		});
		memory.editCells([{ column: 1, row: 1, text: '7' }]);
		expect(memory.nameColumn(1, 'L').ok).toBe(false);
		expect([...store.cells]).toEqual([['B1', '7']]);
	});

	it('écrire dans une colonne nommée réécrit la liste, pas la table des cellules', () => {
		const { store, memory } = bareMemory();
		memory.nameColumn(0, 'L');
		memory.editCells([{ column: 0, row: 2, text: '9' }]);
		expect(store.cells.size).toBe(0);
		expect(memory.get('L')?.definition).toBe(' ; 9');
		expect(memory.cell(0, 2)).toBe('9');
	});
});

describe('la colonne d’une liste neuve', () => {
	it('la voulue si elle ne porte aucune donnée, sinon la première libre', () => {
		const { memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: 'x' }]);
		memory.setTitle(1, 'Notes');
		// A porte une cellule, B un titre : la première libre est C
		const first = memory.create({ kind: 'list', name: 'L', definition: '' });
		expect(first.ok && first.object.kind === 'list' && first.object.column).toBe(2);
		// Une colonne DEMANDÉE peut porter un titre : il devient le sien
		const wanted = memory.create({ kind: 'list', name: 'M', definition: '', column: 1 });
		expect(wanted.ok && wanted.object.kind === 'list' && wanted.object.column).toBe(1);
		// Demandée mais prise : la première libre
		const taken = memory.create({ kind: 'list', name: 'N', definition: '', column: 0 });
		expect(taken.ok && taken.object.kind === 'list' && taken.object.column).toBe(3);
		expect(memory.freeColumns[0]).toBe(4);
	});

	it('refuse quand la grille est pleine', () => {
		const { memory } = bareMemory();
		for (let column = 0; column < GRID_COLUMNS; column++) memory.setTitle(column, 't');
		expect(memory.create({ kind: 'list', name: 'L', definition: '' })).toEqual({
			ok: false,
			message: 'La grille est pleine : vide une colonne pour créer une liste.'
		});
		expect(memory.objects).toEqual([]);
	});
});

describe('les titres des colonnes', () => {
	it('pose, relit, retire ; le même titre ne compte pas', () => {
		const { store, memory } = bareMemory();
		expect(memory.setTitle(2, '  Taille ')).toEqual({ ok: true });
		expect(memory.titleOf(2)).toBe('Taille');
		expect(store.revision).toBe(1);
		memory.setTitle(2, 'Taille');
		expect(store.revision).toBe(1);
		memory.setTitle(2, '');
		expect(store.titles.size).toBe(0);
		expect(memory.titleOf(2)).toBe('');
	});

	it('refuse un titre trop long ou hors de la grille, sans rien écrire', () => {
		const { store, memory } = bareMemory();
		expect(memory.setTitle(0, 'x'.repeat(MAX_TITLE_LENGTH + 1)).ok).toBe(false);
		expect(memory.setTitle(GRID_COLUMNS, 'x').ok).toBe(false);
		expect(store.titles.size).toBe(0);
	});

	it('laisse l’outil entourer l’écriture (son étape d’annulation)', () => {
		const { store, memory } = bareMemory();
		const seen: number[] = [];
		memory.setTitle(0, 'Âge', (write) => {
			seen.push(store.titles.size);
			write();
			seen.push(store.titles.size);
		});
		expect(seen).toEqual([0, 1]);
		// Rien à écrire : l'outil n'est pas appelé
		memory.setTitle(0, 'Âge', () => seen.push(-1));
		expect(seen).toEqual([0, 1]);
	});
});

describe('supprimer une liste, retirer le nom d’une colonne', () => {
	it('la suppression en cascade vide le titre de la colonne', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '4' }]);
		memory.nameColumn(0, 'L');
		memory.setTitle(0, 'Notes');
		memory.setTitle(1, 'Autre');
		expect(memory.removeWithDependents('L')).toEqual({ ok: true, removed: ['L'] });
		expect([...store.titles]).toEqual([[1, 'Autre']]);
		expect(store.cells.size).toBe(0);
	});

	it('retirer le nom rend les cellules à la grille et garde le titre', () => {
		const { store, memory } = bareMemory();
		memory.editCells([
			{ column: 0, row: 1, text: '4' },
			{ column: 0, row: 3, text: '6' }
		]);
		memory.nameColumn(0, 'L');
		memory.setTitle(0, 'Notes');
		expect(memory.unnameColumn(0)).toEqual({ ok: true, removed: ['L'] });
		expect(store.items).toEqual([]);
		expect([...store.cells]).toEqual([
			['A1', '4'],
			['A3', '6']
		]);
		expect(memory.titleOf(0)).toBe('Notes');
		expect(memory.unnameColumn(0)).toEqual({ ok: false, message: "La colonne A n'a pas de nom." });
	});
});

describe('ce que la grille occupe', () => {
	it('s’étend jusqu’à la dernière colonne nommée ou remplie, la dernière ligne remplie', () => {
		const { memory } = bareMemory();
		expect(memory.usedExtent).toEqual({ columns: 0, rows: 0 });
		memory.editCells([{ column: 3, row: 5, text: 'x' }]);
		memory.create({ kind: 'list', name: 'L', definition: '1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7', column: 5 });
		expect(memory.usedExtent).toEqual({ columns: 6, rows: 7 });
	});

	it('compte les cases qui tirent au hasard, et une nouvelle graine les relance', () => {
		const { store, memory } = bareMemory();
		memory.editCells([{ column: 0, row: 1, text: '=ALEA()' }]);
		expect(memory.randomCells).toBe(1);
		const before = store.revision;
		const drawn = memory.cellValue(0, 1);
		// Une graine RELUE se pose par `restore` (`restauration.test.ts`).
		// « Relancer » : le compteur avance, le tirage change
		memory.setSeed(memory.gridSeed + 1);
		expect(store.revision).toBe(before + 1);
		expect(drawn).toMatchObject({ kind: 'number' });
		expect(memory.cellValue(0, 1)).not.toEqual(drawn);
	});

	it('une formule lit un objet de CETTE mémoire, et le suit', () => {
		const { memory } = bareMemory();
		memory.create({ kind: 'value', name: 'a', definition: '2' }, 'text');
		memory.editCells([{ column: 0, row: 1, text: '=a+1' }]);
		expect(memory.cellValue(0, 1)).toMatchObject({ kind: 'number', value: 3 });
		memory.update('a', '10', 'text');
		expect(memory.cellValue(0, 1)).toMatchObject({ kind: 'number', value: 11 });
	});
});
