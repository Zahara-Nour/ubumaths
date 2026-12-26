/**
 * `pnpm math` est un outil sans écran (ADR 0048, étape B) : il ne charge ni
 * Svelte, ni un module à runes, ni la classe `Atelier` — et il tourne pour de
 * bon sous `tsx`, hors de Vite (la mémoire des objets y lisait
 * `import.meta.env.DEV`, absent sous `tsx`).
 */

import { describe, it, expect } from 'vitest';
import { execFileSync } from 'node:child_process';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = join(import.meta.dirname, '..');
const ENTRY = join(ROOT, 'cli.ts');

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

/** Lancer `pnpm math` pour de bon, avec ces arguments. */
function math(...args: string[]): string {
	return execFileSync('pnpm', ['exec', 'tsx', ENTRY, ...args], {
		encoding: 'utf8',
		cwd: process.cwd()
	});
}

describe('l’outil est sans écran', () => {
	const files = readdirSync(ROOT).filter((name) => name.endsWith('.ts'));

	it('a ses trois fichiers', () => {
		expect(files.sort()).toEqual(['cli.ts', 'session.ts', 'terminal.ts']);
	});

	it.each(files)('%s ne charge lui-même ni Svelte ni un module à runes', (file) => {
		const loaded = loadedBy(readFileSync(join(ROOT, file), 'utf8'));
		expect(loaded.length).toBeGreaterThan(0);
		expect(loaded.filter((from) => SCREEN.test(from))).toEqual([]);
	});
});

// La vraie preuve : tout ce que l'outil charge, de proche en proche, tourne sans Vite ni Svelte
describe('sous tsx, hors de Vite', () => {
	it('B6 — rejoue des lignes dans une session, puis rend la main', () => {
		expect(math('a = 2', 'f(x) = a x + 3', 'f(2)', 'a = 5', 'f(2)', '0,5 + 1')).toBe(
			['a = 2', 'f(x) = a x + 3', '7', 'a = 5', '13', '1,5', ''].join('\n')
		);
	}, 30_000);

	it('une sous-commande à un coup de mathAST répond comme avant', () => {
		expect(math('tree', 'x^2')).toContain('Superscript');
	}, 30_000);
});
