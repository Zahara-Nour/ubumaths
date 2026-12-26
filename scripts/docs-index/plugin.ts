/**
 * Docs publiées de la page Documentation de l'admin : `virtual:docs-index`
 * ========================================================================
 *
 * Lit `docs/` au build (et au démarrage du serveur de dev) et produit un module avec :
 * - `DOC_INDEX` : les docs publiées (chemin, titre, date `verifie:`), règle de
 *   `src/lib/server/doc-index.ts` ;
 * - `DOC_LOADERS` : un `import()` de chaque doc publiée (`?raw`), chargé à la demande ;
 * - `DOC_IMAGES` : l'adresse de chaque image citée par une doc publiée (`?url` : Vite émet le
 *   fichier dans les assets du build, servis par le site comme les autres ; chantier doc-en-clair) ;
 * - `DOC_A_REVERIFIER` : les docs dont le code a changé depuis leur revérification, ou `null`
 *   (`./a-reverifier.ts` : calculée sur l'historique complet, ou lue dans le fichier de la version).
 *
 * Seules les docs publiées partent donc dans le build : ni `wip/`, ni les archives, ni une
 * doc pas encore revérifiée. Les titres ne sont plus lus à chaque visite.
 *
 * Serveur de dev : un `.md` de `docs/` ajouté, changé ou retiré invalide le module ; une image
 * changée est suivie par Vite lui-même (module importé).
 */

import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join, relative, resolve, sep } from 'node:path';
import { Lexer, type Token } from 'marked';
import type { Plugin, ViteDevServer } from 'vite';
import {
	type DocReverifyState,
	buildDocIndex,
	isEmbeddedDoc,
	resolveDocImageKey,
	splitFrontmatter
} from '../../src/lib/server/doc-index.ts';
import { realSources, reverifyState } from './a-reverifier.ts';

// Constantes

const VIRTUAL_ID = 'virtual:docs-index';
const RESOLVED_ID = `\0${VIRTUAL_ID}`;

/**
 * « À revérifier » ne dépend pas du texte des docs mais de l'historique (~1,7 s de `git log`) :
 * gardé ce temps-là, il n'est pas recalculé à chaque doc enregistrée sur le serveur de dev.
 */
const REVERIFY_CACHE_MS = 5 * 60 * 1000;

// Functions

/** Les `.md` embarqués de `docsDir`, en chemins sous `docs/` (`systeme/atelier.md`). */
function embeddedFiles(docsDir: string): { key: string; content: string }[] {
	return readdirSync(docsDir, { recursive: true, encoding: 'utf8' })
		.map((path) => path.split(sep).join('/'))
		.filter(isEmbeddedDoc)
		.map((key) => ({ key, content: readFileSync(join(docsDir, key), 'utf8') }));
}

/**
 * Images embarquables citées par la doc `key` (texte `body`), chemins sous `docs/`, triés.
 * Lues par `marked` comme au rendu : une image dans du code n'en est pas une.
 */
export function docImageKeys(key: string, body: string): string[] {
	const keys = new Set<string>();
	const visit = (tokens: Token[]): void => {
		for (const token of tokens) {
			if (token.type === 'image') {
				const image = resolveDocImageKey(token.href, key);
				if (image !== null) keys.add(image);
			}
			if ('tokens' in token && Array.isArray(token.tokens)) visit(token.tokens);
			if (token.type === 'list') visit(token.items);
			if (token.type === 'table') {
				for (const cell of [...token.header, ...token.rows.flat()]) visit(cell.tokens);
			}
		}
	};
	visit(new Lexer({ gfm: true }).lex(body));
	return [...keys].sort();
}

/** Le code du module virtuel ; `reverify` : la liste « À revérifier » (`./a-reverifier.ts`). */
export function docsIndexModule(docsDir: string, reverify: DocReverifyState | null = null): string {
	const files = embeddedFiles(docsDir);
	const index = buildDocIndex(files);
	const published = new Set(index.map(({ key }) => key));
	const images = [
		...new Set(
			files
				.filter(({ key }) => published.has(key))
				.flatMap(({ key, content }) => docImageKeys(key, splitFrontmatter(content).body))
		)
	]
		.filter((image) => {
			// Absente du disque : pas d'import (il ferait tomber toute la page), un lien au rendu
			const found = existsSync(join(docsDir, image));
			if (!found) console.warn(`[docs-index] image citée mais absente : docs/${image}`);
			return found;
		})
		.sort();
	const imports = images
		.map((image, i) => `import __docImage${i} from ${JSON.stringify(`/docs/${image}?url`)};\n`)
		.join('');
	const imageEntries = images
		.map((image, i) => `\t${JSON.stringify(image)}: __docImage${i}`)
		.join(',\n');
	const imageMap = images.length === 0 ? '{}' : `{\n${imageEntries}\n}`;
	const loaders = index
		.map(
			({ key }) =>
				`\t${JSON.stringify(key)}: () => import(${JSON.stringify(`/docs/${key}?raw`)}).then((m) => m.default)`
		)
		.join(',\n');
	return `${imports}export const DOC_INDEX = ${JSON.stringify(index)};\nexport const DOC_LOADERS = {\n${loaders}\n};\nexport const DOC_IMAGES = ${imageMap};\nexport const DOC_A_REVERIFIER = ${JSON.stringify(reverify)};\n`;
}

function invalidate(server: ViteDevServer): void {
	for (const environment of Object.values(server.environments)) {
		const module = environment.moduleGraph.getModuleById(RESOLVED_ID);
		if (module) environment.moduleGraph.invalidateModule(module);
	}
}

export function docsIndex(): Plugin {
	let docsDir = '';
	let reverifyCache: { at: number; state: DocReverifyState | null } | null = null;
	const reverify = (): DocReverifyState | null => {
		if (reverifyCache === null || Date.now() - reverifyCache.at > REVERIFY_CACHE_MS) {
			reverifyCache = {
				at: Date.now(),
				state: reverifyState(realSources(resolve(docsDir, '..')))
			};
		}
		return reverifyCache.state;
	};
	return {
		name: 'chiphre:docs-index',
		configResolved(config) {
			docsDir = resolve(config.root, 'docs');
		},
		resolveId(id) {
			return id === VIRTUAL_ID ? RESOLVED_ID : undefined;
		},
		load(id) {
			if (id !== RESOLVED_ID) return undefined;
			return docsIndexModule(docsDir, reverify());
		},
		configureServer(server) {
			const onChange = (file: string) => {
				const key = relative(docsDir, file).split(sep).join('/');
				if (!key.startsWith('..') && isEmbeddedDoc(key)) invalidate(server);
			};
			server.watcher.on('add', onChange);
			server.watcher.on('change', onChange);
			server.watcher.on('unlink', onChange);
		}
	};
}
