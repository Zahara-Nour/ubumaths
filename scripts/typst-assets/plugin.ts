/**
 * Fichiers de Typst servis par Chiphre (lot d'écarts typst-local, D59)
 * ====================================================================
 *
 * Le programme typst.ts et ses deux wasm (compilateur 23 Mo, rendu 1 Mo) viennent de
 * `node_modules`, sans être commités :
 * - serveur de dev : servis sous `/typst/<version>/` (`TYPST_ASSETS_DIR`) ;
 * - build : copiés au même endroit dans les fichiers du navigateur
 *   (`.svelte-kit/output/client/`), que Vercel sert comme `static/`.
 *
 * Garde : un paquet `@myriaddreamin/*` installé dans une autre version que `TYPST_VERSION`
 * arrête le serveur et le build (les adresses portent la version, gardées sans limite par
 * le navigateur : `vercel.json`).
 *
 * Les polices par défaut de Typst, absentes de npm, sont dans `static/typst/fonts/`.
 */

import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import type { Plugin } from 'vite';
import {
	TYPST_ASSETS_DIR,
	TYPST_ASSET_FILES,
	TYPST_PACKAGES,
	TYPST_VERSION
} from '../../src/lib/typst/compiler/typst-assets.ts';

// Constantes

const require = createRequire(import.meta.url);

const CONTENT_TYPES: Record<string, string> = {
	'.js': 'text/javascript',
	'.wasm': 'application/wasm'
};

// Functions

/** Chemin sur le disque d'un fichier d'un paquet (`@scope/paquet/chemin`) */
function packageFile(source: string): string {
	return require.resolve(source);
}

/** Versions installées qui ne valent pas `TYPST_VERSION`, en phrases (vide : tout va bien) */
export function versionMismatches(readVersion: (pkg: string) => string): string[] {
	return TYPST_PACKAGES.flatMap((pkg) => {
		const installed = readVersion(pkg);
		return installed === TYPST_VERSION
			? []
			: [`${pkg} installé en ${installed}, TYPST_VERSION vaut ${TYPST_VERSION}`];
	});
}

/** Version installée d'un paquet, lue dans son `package.json` */
function installedVersion(pkg: string): string {
	const json: unknown = JSON.parse(readFileSync(require.resolve(`${pkg}/package.json`), 'utf8'));
	if (typeof json === 'object' && json !== null && 'version' in json) {
		return String(json.version);
	}
	return 'inconnue';
}

/** Arrête serveur ou build si une version ne correspond pas */
function assertVersions(): void {
	const mismatches = versionMismatches(installedVersion);
	if (mismatches.length > 0) {
		throw new Error(
			`Typst : versions en désaccord (src/lib/typst/compiler/typst-assets.ts) :\n${mismatches.join('\n')}`
		);
	}
}

/** Le plugin */
export function typstAssets(): Plugin {
	const files = Object.values(TYPST_ASSET_FILES).map(({ name, source }) => ({
		url: `${TYPST_ASSETS_DIR}/${name}`,
		fileName: `${TYPST_ASSETS_DIR.slice(1)}/${name}`,
		path: packageFile(source),
		contentType: CONTENT_TYPES[name.slice(name.lastIndexOf('.'))] ?? 'application/octet-stream'
	}));
	let isSsrBuild = false;

	return {
		name: 'typst-assets',

		configResolved(config) {
			assertVersions();
			isSsrBuild = Boolean(config.build.ssr);
		},

		configureServer(server) {
			server.middlewares.use((req, res, next) => {
				const url = req.url?.split('?')[0];
				const file = files.find((f) => f.url === url);
				if (!file) return next();
				res.setHeader('Content-Type', file.contentType);
				res.end(readFileSync(file.path));
			});
		},

		generateBundle() {
			// Une seule fois, dans les fichiers du navigateur (pas dans ceux du serveur)
			if (isSsrBuild) return;
			for (const file of files) {
				this.emitFile({ type: 'asset', fileName: file.fileName, source: readFileSync(file.path) });
			}
		}
	};
}
