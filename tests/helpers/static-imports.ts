/**
 * Parcours des imports statiques, pour les gardes de poids
 * ========================================================
 *
 * Suit les imports statiques d'un fichier du dépôt et rend le premier chemin qui mène au moteur de
 * maths ou à MathLive. Un `import()` dynamique ne compte pas : il ne charge rien à l'ouverture.
 *
 * Angle mort assumé : seuls les fichiers du dépôt sont suivis, pas l'intérieur des paquets.
 */
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';

const ROOT = process.cwd();
const LIB = join(ROOT, 'src/lib');

const HEAVY_FOLDER = 'src/lib/mathAST/';
const HEAVY_PACKAGES = ['mathlive', 'katex'];

/** Imports et ré-exports statiques, hors `import type` */
const STATIC_IMPORT =
	/^\s*(?:import|export)\s+(?!type\b)[^;]*?from\s+['"]([^'"]+)['"]|^\s*import\s+['"]([^'"]+)['"]/gm;

export interface ImportWalk {
	/** Chemin jusqu'au moteur de maths ; absent : aucun */
	heavy?: string;
	/** Imports locaux non ouverts : chacun cacherait sa branche, donc un faux vert */
	unresolved: string[];
	/** Nombre de fichiers visités */
	visited: number;
}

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

/** Premier chemin d'imports statiques de `entry` vers le moteur de maths */
export function walkStaticImports(entry: string): ImportWalk {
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
			// `./$types` : types engendrés par SvelteKit, rien à l'exécution
			if (!next && !specifier.endsWith('/$types')) unresolved.push(`${name} → ${specifier}`);
			// Images et feuilles de style : rien à suivre
			const found = next && /\.(ts|js|svelte)$/.test(next) ? visit(next, here) : undefined;
			if (found) return found;
		}
		return undefined;
	}

	const heavy = visit(join(ROOT, entry), [])?.join(' → ');
	return { heavy, unresolved, visited: seen.size };
}
