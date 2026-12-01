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

/** Les fichiers `.ts` du module, sous-dossiers compris, hors tests. */
function sources(folder = ROOT): string[] {
	return readdirSync(folder, { withFileTypes: true }).flatMap((entry) => {
		const path = join(folder, entry.name);
		if (entry.isDirectory()) return entry.name === '__tests__' ? [] : sources(path);
		return entry.name.endsWith('.ts') ? [path] : [];
	});
}

/** Ce qu'un fichier charge à l'exécution : `import`, `export … from`, `import()` — pas `import type`. */
function loadedBy(source: string): string[] {
	const statements = [
		...source.matchAll(/^(?:import|export)\s+(type\s+)?(?:[^;'"]*?from\s+)?['"]([^'"]+)['"]/gm)
	]
		.filter((match) => match[1] === undefined)
		.map((match) => match[2]);
	const dynamic = [...source.matchAll(/\bimport\(\s*['"]([^'"]+)['"]/g)].map((match) => match[1]);
	return [...statements, ...dynamic];
}

const SCREEN = /^svelte(\/|$)|\.svelte(\.[jt]s)?$/;

describe('la mémoire des objets est sans écran', () => {
	const files = sources();

	it('a au moins un fichier à garder', () => {
		expect(files.map((file) => file.slice(ROOT.length + 1))).toContain('object-memory.ts');
	});

	it.each(files)('%s ne charge ni Svelte ni un module à runes', (file) => {
		const loaded = loadedBy(readFileSync(file, 'utf8'));
		expect(loaded.length).toBeGreaterThan(0);
		expect(loaded.filter((from) => SCREEN.test(from))).toEqual([]);
	});

	it('la garde voit toutes les écritures d’un chargement', () => {
		const seen = loadedBy(
			[
				`import 'svelte/internal/client';`,
				`import { SvelteMap } from "svelte/reactivity";`,
				`import {\n\tAtelier\n} from '#lib/atelier/atelier.svelte.ts';`,
				`export { writable } from 'svelte/store';`,
				`const later = await import('./panel.svelte.js');`,
				`import type { Atelier } from '#lib/atelier/atelier.svelte.ts';`
			].join('\n')
		);
		expect(seen.filter((from) => SCREEN.test(from))).toEqual([
			'svelte/internal/client',
			'svelte/reactivity',
			'#lib/atelier/atelier.svelte.ts',
			'svelte/store',
			'./panel.svelte.js'
		]);
	});
});

describe('la mémoire range dans le rangement que l’outil lui prête', () => {
	// ⚠️ Jusqu'à A6, les calculateurs lisent l'HÔTE, pas ce rangement : seuls des objets
	// qui n'en ont pas besoin (en attente, vide) se jugent ici. Le reste : tests de l'Atelier.
	it('un tableau ordinaire reçoit les états d’objets en attente ou vides, le compteur avance', () => {
		const store: ObjectStore = { items: [], revision: 0 };
		let after = 0;
		const memory = new ObjectMemory(store, new Atelier(), {
			afterStatuses: () => after++,
			columnFor: () => undefined,
			definitionChanged: () => {},
			renamed: () => {},
			removed: () => {}
		});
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
