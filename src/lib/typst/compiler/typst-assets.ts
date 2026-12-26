/**
 * Fichiers de Typst servis par Chiphre (lot d'écarts typst-local, D59)
 * ====================================================================
 *
 * Le programme typst.ts, le compilateur et le moteur de rendu (wasm) viennent de
 * `node_modules` : le plugin Vite `scripts/typst-assets/plugin.ts` les sert au serveur de
 * dev et les copie dans le build, sous `/typst/<version>/`. Les polices par défaut de
 * Typst (`typst/typst-assets` v0.13.1, absentes de npm) sont commitées dans
 * `static/typst/fonts/v0.13.1/`. Plus aucune requête Typst ne part vers jsDelivr ; les
 * paquets `@preview` viennent encore de packages.typst.org (D61).
 *
 * Adresses versionnées : `vercel.json` les fait garder sans limite par le navigateur.
 *
 * Partagé par le navigateur et par `vite.config.ts` : aucune dépendance.
 *
 * @module typst/compiler/typst-assets
 */

// ============================================================================
// CONSTANTES
// ============================================================================

/**
 * Version des trois paquets `@myriaddreamin/*` (`package.json`) ; le plugin Vite refuse de
 * démarrer si l'un des paquets installés en a une autre
 */
export const TYPST_VERSION = '0.6.1-rc5';

/** Version de `typst/typst-assets` d'où viennent les polices (celle du bundle) */
export const TYPST_FONTS_VERSION = 'v0.13.1';

/** Dossier servi des fichiers venus de `node_modules` */
export const TYPST_ASSETS_DIR = `/typst/${TYPST_VERSION}`;

/** Dossier servi des polices par défaut (`static/typst/fonts/v0.13.1/`) */
export const TYPST_FONTS_DIR = `/typst/fonts/${TYPST_FONTS_VERSION}/`;

/** Chaque fichier servi : son nom sous `TYPST_ASSETS_DIR` et sa source dans `node_modules` */
export const TYPST_ASSET_FILES = {
	bundle: {
		name: 'all-in-one-lite.bundle.js',
		source: '@myriaddreamin/typst.ts/dist/esm/contrib/all-in-one-lite.bundle.js'
	},
	compiler: {
		name: 'typst_ts_web_compiler_bg.wasm',
		source: '@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm'
	},
	renderer: {
		name: 'typst_ts_renderer_bg.wasm',
		source: '@myriaddreamin/typst-ts-renderer/pkg/typst_ts_renderer_bg.wasm'
	}
} as const;

/** Les paquets dont la version doit valoir `TYPST_VERSION` */
export const TYPST_PACKAGES = [
	'@myriaddreamin/typst.ts',
	'@myriaddreamin/typst-ts-web-compiler',
	'@myriaddreamin/typst-ts-renderer'
] as const;

export const TYPST_BUNDLE_URL = `${TYPST_ASSETS_DIR}/${TYPST_ASSET_FILES.bundle.name}`;
export const COMPILER_WASM_URL = `${TYPST_ASSETS_DIR}/${TYPST_ASSET_FILES.compiler.name}`;
export const RENDERER_WASM_URL = `${TYPST_ASSETS_DIR}/${TYPST_ASSET_FILES.renderer.name}`;
