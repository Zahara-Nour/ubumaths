/**
 * La mémoire des objets est sans écran (ADR 0048) : aucun fichier du module ne
 * charge Svelte, ni un composant, ni un module à runes (`.svelte.ts`) — sauf le
 * TYPE de l'`Atelier`, que les calculateurs voisins lisent encore (étape A6).
 */

import { describe, it, expect } from 'vitest';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { ObjectMemory, type ObjectStore } from '../object-memory';

const ROOT = join(import.meta.dirname, '..');

function imports(file: string): string[] {
	const source = readFileSync(join(ROOT, file), 'utf8');
	return [...source.matchAll(/^import\s+(type\s+)?[^;]*?from\s+'([^']+)';/gms)]
		.filter((match) => match[1] === undefined)
		.map((match) => match[2]);
}

describe('la mémoire des objets est sans écran', () => {
	const files = readdirSync(ROOT).filter((name) => name.endsWith('.ts'));

	it('a au moins un fichier à garder', () => {
		expect(files).toContain('object-memory.ts');
	});

	it.each(files)('%s ne charge ni Svelte ni un module à runes', (file) => {
		const loaded = imports(file);
		expect(loaded.length).toBeGreaterThan(0);
		expect(loaded.filter((from) => /^svelte(\/|$)|\.svelte(\.ts)?$/.test(from))).toEqual([]);
	});
});

describe('la mémoire range dans le rangement que l’outil lui prête', () => {
	it('un tableau ordinaire suffit : les états y sont posés, le compteur avance', () => {
		const store: ObjectStore = { items: [], revision: 0 };
		let after = 0;
		const memory = new ObjectMemory(store, new Atelier(), () => after++);
		store.items.push(memory.build('g', 'function', 'k x'), memory.build('h', 'function', ''));
		memory.recomputeAll();
		expect(store.revision).toBe(1);
		expect(after).toBe(1);
		expect(memory.get('g')).toMatchObject({ status: 'pending', missing: [{ name: 'k' }] });
		expect(memory.get('h')?.status).toBe('incomplete');
		expect(memory.names).toEqual(['g', 'h']);
		expect(memory.functionNames).toEqual(['g', 'h']);
		expect(memory.citedNames('g')).toEqual(['k']);
	});
});
