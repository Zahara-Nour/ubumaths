/**
 * La pochette (ADR 0049, étape A5) : la mémoire des objets la transporte sans
 * l'ouvrir, et la demande à l'outil chaque fois qu'elle range un objet neuf ou
 * refait. Sur un rangement ordinaire, avec un outil qui n'est pas l'Atelier.
 */

import { readFileSync } from 'node:fs';
import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import type { AtelierObject, Pouch } from '#lib/atelier/types.ts';
import { NO_POUCH, ObjectMemory, type ObjectMemoryOwner, type PouchCause } from '../object-memory';
import { plainStore } from './rangement';

/** Une pochette d'un autre outil que l'Atelier : la mémoire n'a pas à savoir ce qu'elle contient. */
function pouch(label: string): Pouch {
	return { ecran: label } as unknown as Pouch;
}

/** Un outil qui garde la pochette d'avant, et note ce qu'on lui demande. */
function keepingMemory() {
	const store = plainStore();
	const asked: [string, PouchCause, boolean][] = [];
	const owner: ObjectMemoryOwner = {
		pouch: (next: AtelierObject, previous: AtelierObject | undefined, cause: PouchCause) => {
			asked.push([next.name, cause, 'pouch' in next]);
			return previous?.pouch;
		}
	};
	return { store, asked, memory: new ObjectMemory(store, new Atelier(), owner) };
}

describe('la mémoire transporte la pochette', () => {
	it('la range telle quelle, sans recalcul, et dit si l’objet existe', () => {
		const { store, memory } = keepingMemory();
		memory.create({ kind: 'function', name: 'g', definition: '' });
		const mine = pouch('rouge');
		const revision = store.revision;
		expect(memory.setPouch('g', mine)).toBe(true);
		expect(store.items[0].pouch).toBe(mine);
		expect(store.revision).toBe(revision);
		expect(memory.setPouch('h', mine)).toBe(false);
	});

	it('la retire quand l’outil n’en donne plus', () => {
		const { store, memory } = keepingMemory();
		memory.create({ kind: 'function', name: 'g', definition: '' });
		memory.setPouch('g', pouch('rouge'));
		memory.setPouch('g', undefined);
		expect('pouch' in store.items[0]).toBe(false);
	});

	it('elle suit l’objet renommé, et survit aux recalculs', () => {
		const { store, memory } = keepingMemory();
		memory.create({ kind: 'function', name: 'g', definition: '' });
		memory.create({ kind: 'function', name: 'h', definition: '' });
		const mine = pouch('rouge');
		memory.setPouch('g', mine);
		memory.rename('g', 'p');
		memory.recomputeAll();
		expect(store.items.map((o) => [o.name, o.pouch])).toEqual([
			['p', mine],
			['h', undefined]
		]);
	});

	it('elle part avec l’objet supprimé', () => {
		const { store, memory } = keepingMemory();
		memory.create({ kind: 'function', name: 'g', definition: '' });
		memory.create({ kind: 'function', name: 'h', definition: '' });
		memory.setPouch('g', pouch('rouge'));
		memory.remove('g');
		expect(store.items.map((o) => [o.name, o.pouch])).toEqual([['h', undefined]]);
	});
});

describe('la mémoire demande la pochette à l’outil', () => {
	it('pour un objet neuf, puis à chaque définition récrite — l’objet lui est tendu SANS pochette', () => {
		const { store, asked, memory } = keepingMemory();
		memory.create({ kind: 'function', name: 'g', definition: 'k x' }, 'text');
		const mine = pouch('rouge');
		memory.setPouch('g', mine);
		memory.update('g', 'm x', 'text');
		expect(asked).toEqual([
			['g', 'created', false],
			['g', 'defined', false]
		]);
		// L'outil a rendu celle d'avant : elle est rangée sur l'objet refait
		expect(store.items[0].pouch).toBe(mine);
	});

	it('pour les réglages d’une suite', () => {
		const { store, asked, memory } = keepingMemory();
		memory.create({ kind: 'sequence', name: 'u', definition: '' });
		const mine = pouch('escalier');
		memory.setPouch('u', mine);
		asked.length = 0;
		memory.setSequence('u', { firstIndex: 2 });
		expect(asked).toEqual([['u', 'settings', false]]);
		expect(store.items[0].pouch).toBe(mine);
	});

	it('un outil sans affichage ne range aucune pochette', () => {
		const store = plainStore();
		const memory = new ObjectMemory(store, new Atelier(), NO_POUCH);
		memory.create({ kind: 'value', name: 'a', definition: '' });
		memory.update('a', '', 'text');
		expect(store.items.some((o) => 'pouch' in o)).toBe(false);
	});

	it('une valeur dit si elle est pilotable : un fait de calcul, hors de la pochette', () => {
		const store = plainStore();
		const memory = new ObjectMemory(store, new Atelier(), NO_POUCH);
		memory.create({ kind: 'value', name: 'a', definition: '' });
		expect(store.items[0]).toMatchObject({ kind: 'value', steerable: true });
	});
});

describe('garde : la mémoire n’ouvre jamais la pochette', () => {
	const source = readFileSync(new URL('../object-memory.ts', import.meta.url), 'utf8');

	it('n’importe pas le module de la pochette de l’Atelier', () => {
		expect(source).not.toMatch(/atelier\/pouch/);
		expect(source).not.toMatch(/\bpouchOf\b|\btoPouch\b/);
	});

	it('ne lit aucun champ d’une pochette', () => {
		// `x.pouch` se transporte en entier ; `x.pouch.y`, `x.pouch?.y`, `x.pouch[…]` l'ouvriraient
		expect(source).not.toMatch(/\bpouch\s*(\?\.|\.|\[)/);
		// … ni par un détour : un type forcé, une décomposition, un parcours de ses clés
		expect(source).not.toMatch(/\bpouch\s+as\b/);
		expect(source).not.toMatch(/\}\s*=\s*[^;\n]*\.pouch\b/);
		expect(source).not.toMatch(/(Object\.(keys|values|entries)|JSON\.stringify)\([^)]*pouch/);
		// Aucun mot de l'affichage de l'Atelier n'a à y figurer
		expect(source).not.toMatch(/\b(plotted|plottedWith|inFigure|sliderShown|slider|display)\b/i);
	});
});
