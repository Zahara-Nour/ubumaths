/**
 * Socle du site : pas de moteur de maths
 * ======================================
 *
 * Le layout racine et `hooks.client.ts` sont chargés par TOUTES les pages. Le 2026-12-23, le
 * bouton « Un souci ? » y a fait entrer la correction des réponses et mathAST : 542 Ko
 * compressés de plus partout, page de connexion comprise (mesuré le 2026-12-26).
 *
 * Ce test suit les imports statiques du socle et échoue, en nommant le chemin, si l'un d'eux
 * mène au moteur de maths ou à MathLive. Un `import()` dynamique ne compte pas.
 *
 * Angle mort assumé : seuls les fichiers du dépôt sont suivis, pas l'intérieur des paquets.
 */
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';
import { describe, expect, it } from 'vitest';

const ROOT = process.cwd();
const LIB = join(ROOT, 'src/lib');

/** Chargés par toutes les pages */
const ENTRIES = [
	'src/routes/+layout.svelte',
	'src/routes/+layout.ts',
	// Chargée d'avance avec le layout racine
	'src/routes/+error.svelte',
	'src/hooks.client.ts'
];

const HEAVY_FOLDER = 'src/lib/mathAST/';
const HEAVY_PACKAGES = ['mathlive', 'katex'];

/** Imports et ré-exports statiques, hors `import type` */
const STATIC_IMPORT =
	/^\s*(?:import|export)\s+(?!type\b)[^;]*?from\s+['"]([^'"]+)['"]|^\s*import\s+['"]([^'"]+)['"]/gm;

function specifiersOf(file: string): string[] {
	const source = readFileSync(file, 'utf8');
	return [...source.matchAll(STATIC_IMPORT)].map((match) => match[1] ?? match[2]);
}

function isLocal(specifier: string): boolean {
	return specifier.startsWith('#lib/') || specifier.startsWith('.');
}

function resolveLocal(from: string, specifier: string): string | undefined {
	const base = specifier.startsWith('#lib/')
		? join(LIB, specifier.slice('#lib/'.length))
		: resolve(dirname(from), specifier);
	// `./normalize.js` désigne `normalize.ts` (imports de mathAST)
	const candidates = [
		// L'extension écrite d'abord : `Foo.svelte` n'est pas `Foo.svelte.ts`
		base,
		`${base.replace(/\.js$/, '')}.ts`,
		`${base}.ts`,
		`${base}.svelte`,
		`${base}.svelte.ts`,
		`${base}.js`,
		join(base, 'index.ts')
	];
	return candidates.find((candidate) => existsSync(candidate) && statSync(candidate).isFile());
}

/** Premier chemin d'imports statiques vers le moteur de maths, et les imports non ouverts */
function walk(entry: string): { heavy?: string; unresolved: string[]; visited: number } {
	const seen = new Set<string>();
	const unresolved: string[] = [];

	function visit(file: string, trail: string[]): string[] | undefined {
		if (seen.has(file)) return undefined;
		seen.add(file);
		const name = relative(ROOT, file);
		const here = [...trail, name];
		if (name.startsWith(HEAVY_FOLDER)) return here;
		for (const specifier of specifiersOf(file)) {
			if (HEAVY_PACKAGES.some((pkg) => specifier === pkg || specifier.startsWith(`${pkg}/`)))
				return [...here, specifier];
			if (!isLocal(specifier)) continue;
			const next = resolveLocal(file, specifier);
			if (!next) unresolved.push(`${name} → ${specifier}`);
			// Images et feuilles de style : rien à suivre
			const found = next && /\.(ts|js|svelte)$/.test(next) ? visit(next, here) : undefined;
			if (found) return found;
		}
		return undefined;
	}

	const heavy = visit(join(ROOT, entry), [])?.join(' → ');
	return { heavy, unresolved, visited: seen.size };
}

describe('imports statiques du socle', () => {
	it('le parcours sait trouver le moteur de maths (une carte de question y mène)', () => {
		expect(walk('src/lib/components/questions/QuestionCard.svelte').heavy).toBeDefined();
	});

	it.each(ENTRIES)('%s ne mène pas au moteur de maths', (entry) => {
		const { heavy, unresolved } = walk(entry);

		expect(heavy).toBeUndefined();
		// Un import local non ouvert cacherait toute sa branche : faux vert
		expect(unresolved).toEqual([]);
	});

	it('le parcours du layout racine visite bien ses composants', () => {
		expect(walk('src/routes/+layout.svelte').visited).toBeGreaterThan(50);
	});
});
