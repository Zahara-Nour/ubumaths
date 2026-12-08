/**
 * Docs publiées de la page Documentation de l'admin : `virtual:docs-index`
 * ========================================================================
 *
 * Lit `docs/` au build (et au démarrage du serveur de dev) et produit un module avec :
 * - `DOC_INDEX` : les docs publiées (chemin, titre, date `verifie:`), règle de
 *   `src/lib/server/doc-index.ts` ;
 * - `DOC_LOADERS` : un `import()` de chaque doc publiée (`?raw`), chargé à la demande.
 *
 * Seules les docs publiées partent donc dans le build : ni `wip/`, ni les archives, ni une
 * doc pas encore revérifiée. Les titres ne sont plus lus à chaque visite.
 *
 * Serveur de dev : un `.md` de `docs/` ajouté, changé ou retiré invalide le module.
 */

import { readFileSync, readdirSync } from 'node:fs';
import { join, relative, resolve, sep } from 'node:path';
import type { Plugin, ViteDevServer } from 'vite';
import { buildDocIndex, isEmbeddedDoc } from '../../src/lib/server/doc-index.ts';

// Constantes

const VIRTUAL_ID = 'virtual:docs-index';
const RESOLVED_ID = `\0${VIRTUAL_ID}`;

// Functions

/** Les `.md` embarqués de `docsDir`, en chemins sous `docs/` (`systeme/atelier.md`). */
function embeddedFiles(docsDir: string): { key: string; content: string }[] {
	return readdirSync(docsDir, { recursive: true, encoding: 'utf8' })
		.map((path) => path.split(sep).join('/'))
		.filter(isEmbeddedDoc)
		.map((key) => ({ key, content: readFileSync(join(docsDir, key), 'utf8') }));
}

/** Le code du module virtuel. */
export function docsIndexModule(docsDir: string): string {
	const index = buildDocIndex(embeddedFiles(docsDir));
	const loaders = index
		.map(
			({ key }) =>
				`\t${JSON.stringify(key)}: () => import(${JSON.stringify(`/docs/${key}?raw`)}).then((m) => m.default)`
		)
		.join(',\n');
	return `export const DOC_INDEX = ${JSON.stringify(index)};\nexport const DOC_LOADERS = {\n${loaders}\n};\n`;
}

function invalidate(server: ViteDevServer): void {
	for (const environment of Object.values(server.environments)) {
		const module = environment.moduleGraph.getModuleById(RESOLVED_ID);
		if (module) environment.moduleGraph.invalidateModule(module);
	}
}

export function docsIndex(): Plugin {
	let docsDir = '';
	return {
		name: 'chiphre:docs-index',
		configResolved(config) {
			docsDir = resolve(config.root, 'docs');
		},
		resolveId(id) {
			return id === VIRTUAL_ID ? RESOLVED_ID : undefined;
		},
		load(id) {
			return id === RESOLVED_ID ? docsIndexModule(docsDir) : undefined;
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
