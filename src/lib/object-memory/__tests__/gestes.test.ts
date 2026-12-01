/**
 * Créer, modifier, renommer, supprimer : les gestes de la mémoire des objets
 * (ADR 0048, étape A2), sur un rangement ordinaire — sans carte ni annulation.
 *
 * ⚠️ Jusqu'à A6, les calculateurs lisent l'HÔTE : seuls des objets en attente ou
 * vides se jugent ici. Le comportement complet est tenu par les tests de l'Atelier.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { nameRejectionMessage } from '#lib/atelier/names.ts';
import { ObjectMemory, type ObjectMemoryOwner, type ObjectStore } from '../object-memory';

/** Une mémoire sur un tableau ordinaire, et le journal de ce dont l'outil est prévenu. */
function bareMemory(columns: (number | undefined)[] = []) {
	const store: ObjectStore = { items: [], revision: 0 };
	const told: string[] = [];
	const owner: ObjectMemoryOwner = {
		afterStatuses: () =>
			told.push(
				`états posés (${store.items.map((o) => o.name).join(' ')}), compteur ${store.revision}`
			),
		columnFor: (wanted) => {
			told.push(`colonne voulue : ${wanted}`);
			return columns.shift();
		},
		definitionChanged: (index) =>
			told.push(`définition de ${store.items[index].name}, compteur ${store.revision}`),
		renamed: (from, to) => told.push(`${from} devient ${to}, compteur ${store.revision}`),
		removed: (names) => told.push(`partis : ${names.join(' ')}, compteur ${store.revision}`)
	};
	return { store, told, memory: new ObjectMemory(store, new Atelier(), owner) };
}

describe('créer', () => {
	it('range l’objet, pose son état et avance le compteur', () => {
		const { store, memory } = bareMemory();
		const created = memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		expect(created.ok && created.object.name).toBe('g');
		expect(store.items.map((o) => [o.name, o.status])).toEqual([['g', 'pending']]);
		expect(store.revision).toBe(1);
	});

	it('propose un nom quand on n’en donne pas, refuse un nom pris', () => {
		const { store, memory } = bareMemory();
		memory.create({ kind: 'function', definition: '' });
		expect(store.items[0].name).toBe('f');
		expect(memory.create({ kind: 'value', name: 'f', definition: '' })).toEqual({
			ok: false,
			message: nameRejectionMessage('taken', 'f')
		});
		expect(store.items).toHaveLength(1);
	});

	it('refuse comme nom la lettre d’une fonction', () => {
		const { memory } = bareMemory();
		memory.create({ kind: 'function', name: 'f', definition: '', letter: 't' });
		const refused = memory.create({ kind: 'value', name: 't', definition: '' });
		expect(refused).toEqual({
			ok: false,
			message: '« t » est la variable de f(t) : choisis un autre nom.'
		});
	});

	it('demande à l’outil la colonne d’une liste, et refuse quand il n’en a plus', () => {
		const { store, told, memory } = bareMemory([4, undefined]);
		const created = memory.create({ kind: 'list', name: 'L', definition: '', column: 7 });
		expect(told[0]).toBe('colonne voulue : 7');
		expect(created.ok && created.object.kind === 'list' && created.object.column).toBe(4);
		expect(memory.create({ kind: 'list', name: 'M', definition: '' })).toEqual({
			ok: false,
			message: 'La grille est pleine : vide une colonne pour créer une liste.'
		});
		expect(store.items.map((o) => o.name)).toEqual(['L']);
	});
});

describe('modifier', () => {
	it('remplace la définition, prévient l’outil avant le recalcul, rend les dépendants', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		memory.create({ kind: 'function', name: 'h', definition: 'g(x) + m' }, 'text');
		told.length = 0;
		const updated = memory.update('g', 'm x', 'text');
		expect(updated.ok && updated.recomputed).toEqual(['h']);
		expect(store.items[0].definition).toBe('m x');
		expect(told).toEqual(['définition de g, compteur 2', 'états posés (g h), compteur 3']);
	});

	it('refuse un objet absent', () => {
		expect(bareMemory().memory.update('z', '1')).toEqual({
			ok: false,
			message: "« z » n'existe pas."
		});
	});
});

describe('renommer', () => {
	it('réécrit les définitions qui citaient l’ancien nom et prévient l’outil avant le recalcul', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		memory.create({ kind: 'function', name: 'h', definition: 'g(x) + m' }, 'text');
		told.length = 0;
		expect(memory.rename('g', 'p')).toEqual({ ok: true, updated: ['h'] });
		expect(store.items.map((o) => [o.name, o.definition])).toEqual([
			['p', 'k x'],
			['h', 'p(x) + m']
		]);
		expect(told).toEqual(['g devient p, compteur 2', 'états posés (p h), compteur 3']);
	});

	it('refuse un nom pris, sans rien toucher', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'function', name: 'g', definition: '' });
		memory.create({ kind: 'function', name: 'h', definition: '' });
		told.length = 0;
		expect(memory.rename('g', 'h').ok).toBe(false);
		expect(store.items.map((o) => o.name)).toEqual(['g', 'h']);
		expect(told).toEqual([]);
	});
});

describe('supprimer', () => {
	it('seul : rend ceux qui en dépendaient, qui restent', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		memory.create({ kind: 'function', name: 'h', definition: 'g(x) + m' }, 'text');
		told.length = 0;
		expect(memory.remove('g')).toEqual({ ok: true, broken: ['h'] });
		expect(store.items.map((o) => o.name)).toEqual(['h']);
		expect(told).toEqual(['partis : g, compteur 2', 'états posés (h), compteur 3']);
	});

	it('en cascade : l’objet et ses dépendants, dans l’ordre des cartes', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		memory.create({ kind: 'function', name: 'p', definition: 'm x' }, 'text');
		memory.create({ kind: 'function', name: 'h', definition: 'g(x) + m' }, 'text');
		told.length = 0;
		expect(memory.removalOf('g')).toEqual(['h']);
		expect(memory.removeWithDependents('g')).toEqual({ ok: true, removed: ['g', 'h'] });
		expect(store.items.map((o) => o.name)).toEqual(['p']);
		expect(told).toEqual(['partis : g h, compteur 3', 'états posés (p), compteur 4']);
	});

	it('refuse un objet absent', () => {
		const { memory } = bareMemory();
		expect(memory.remove('z').ok).toBe(false);
		expect(memory.removeWithDependents('z')).toEqual({
			ok: false,
			message: "« z » n'existe pas."
		});
	});
});

describe('régler une suite', () => {
	it('pose le rang et le premier terme, refuse une suite qui serait son propre premier terme', () => {
		const { store, told, memory } = bareMemory();
		memory.create({ kind: 'sequence', name: 'u', definition: '' });
		told.length = 0;
		expect(memory.setSequence('u', { firstIndex: 2, firstTerm: 'a' })).toEqual({ ok: true });
		expect(store.items[0]).toMatchObject({ firstIndex: 2, firstTerm: 'a' });
		expect(told).toEqual(['définition de u, compteur 1', 'états posés (u), compteur 2']);
		expect(memory.setSequence('u', { firstTerm: 'u' })).toEqual({
			ok: false,
			message: 'Le premier terme de « u » ne peut pas être la suite elle-même.'
		});
		expect(memory.setSequence('u', { firstIndex: -1 }).ok).toBe(false);
		expect(memory.setSequence('g', { firstIndex: 1 }).ok).toBe(false);
	});
});
