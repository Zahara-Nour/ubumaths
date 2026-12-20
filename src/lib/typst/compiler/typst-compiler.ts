/**
 * Shared Typst Compiler Utility
 *
 * Provides a singleton Typst compiler instance that can be used
 * across different components (PdfPreview, TypstEditor, etc.)
 *
 * Usage:
 * ```typescript
 * import { getTypstCompiler, compileToSvg, compileToPdf } from '#lib/typst/compiler/index.ts';
 *
 * // Get the compiler instance (loads if needed)
 * const typst = await getTypstCompiler();
 *
 * // Or use convenience functions
 * const svg = await compileToSvg(typstContent);
 * const pdf = await compileToPdf(typstContent);
 * ```
 */

import type { TypstCompiler, TypstCompilerState } from '../types';
import {
	COMPILER_WASM_URL,
	RENDERER_WASM_URL,
	TYPST_BUNDLE_URL,
	TYPST_FONTS_DIR,
	TYPST_VERSION
} from './typst-assets';

// ============================================================================
// TYPES
// ============================================================================

/** Fournisseur de configuration d'un compilateur typst.ts (polices, paquets…) */
export type SnippetProvider = { key: string };

/** Ce que le bundle typst.ts expose sur `window.TypstSnippet` et dont on se sert ici */
interface TypstSnippetStatics {
	preloadFontAssets: (options: {
		assets: readonly 'text'[];
		assetUrlPrefix: { text: string };
	}) => SnippetProvider;
	fetchPackageRegistry: () => SnippetProvider;
}

/** `$typst` vu comme une instance de TypstSnippet : accepte des fournisseurs */
type TypstWithProviders = TypstCompiler & { use: (...providers: SnippetProvider[]) => void };

// ============================================================================
// CONSTANTS
// ============================================================================

// Window keys for singleton state (survives HMR)
// Include version in key to force reinitialization when version changes
const TYPST_INIT_KEY = `__typst_compiler_initialized_${TYPST_VERSION}__`;
const TYPST_SCRIPT_ID = `typst-compiler-script-${TYPST_VERSION}`;

// Adresses des fichiers servis par Chiphre (`typst-assets.ts`), reprises par le Corrigé
export { COMPILER_WASM_URL, RENDERER_WASM_URL };

// ============================================================================
// SINGLETON STATE
// ============================================================================

let compilerState: TypstCompilerState = {
	instance: null,
	isLoading: false,
	error: null,
	isInitialized: false
};

// Promise for ongoing load operation (prevents multiple simultaneous loads)
let loadPromise: Promise<TypstCompiler> | null = null;

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/**
 * Check if Typst compiler is already initialized (survives HMR and navigation)
 */
function isTypstInitialized(): boolean {
	if (typeof window === 'undefined') return false;
	return !!(window as unknown as Record<string, unknown>)[TYPST_INIT_KEY];
}

/**
 * Mark Typst compiler as initialized
 */
function markTypstInitialized(): void {
	if (typeof window === 'undefined') return;
	(window as unknown as Record<string, unknown>)[TYPST_INIT_KEY] = true;
}

/**
 * Get Typst instance from window if available
 */
function getWindowTypst(): TypstCompiler | null {
	if (typeof window === 'undefined') return null;
	return (window as { $typst?: TypstCompiler }).$typst || null;
}

/** La classe TypstSnippet, exposée par le bundle une fois chargé */
function typstSnippetStatics(): TypstSnippetStatics {
	return (window as unknown as { TypstSnippet: TypstSnippetStatics }).TypstSnippet;
}

/** Adresse absolue d'un fichier servi par Chiphre (le compilateur télécharge lui-même) */
export function absoluteUrl(path: string): string {
	return new URL(path, window.location.origin).href;
}

/**
 * Les polices par défaut de Typst (Libertinus, New Computer Modern, DejaVu Sans Mono),
 * servies par Chiphre au lieu de jsDelivr. À passer à `use()` de chaque compilateur :
 * sans lui, typst.ts les télécharge depuis jsDelivr. `assetUrlPrefix` en objet : une
 * chaîne seule ne remplace pas l'adresse des polices « text » du bundle.
 */
export function defaultFontsProvider(): SnippetProvider {
	return typstSnippetStatics().preloadFontAssets({
		assets: ['text'],
		assetUrlPrefix: { text: absoluteUrl(TYPST_FONTS_DIR) }
	});
}

// ============================================================================
// MAIN API
// ============================================================================

/**
 * Get the current compiler state (for reactive UI updates)
 */
export function getCompilerState(): TypstCompilerState {
	return { ...compilerState };
}

/**
 * Load and initialize the Typst compiler
 * Returns a promise that resolves to the compiler instance
 * Uses singleton pattern - subsequent calls return the same instance
 */
export async function getTypstCompiler(): Promise<TypstCompiler> {
	// Check if already loaded
	if (compilerState.instance) {
		return compilerState.instance;
	}

	// Check window for existing instance (survives HMR)
	const windowTypst = getWindowTypst();
	if (windowTypst) {
		initializeCompiler(windowTypst);
		if (compilerState.instance) {
			return compilerState.instance;
		}
	}

	// If already loading, wait for that promise
	if (loadPromise) {
		return loadPromise;
	}

	// Start loading
	loadPromise = loadTypstLibrary();
	return loadPromise;
}

/**
 * Clean up old Typst scripts from previous versions
 */
function cleanupOldScripts(): void {
	const scripts = document.querySelectorAll('script[id^="typst-compiler-script"]');
	let hadOldScripts = false;
	scripts.forEach((script) => {
		if (script.id !== TYPST_SCRIPT_ID) {
			script.remove();
			hadOldScripts = true;
		}
	});

	// Also clean up old window flags
	const windowKeys = Object.keys(window).filter(
		(key) => key.startsWith('__typst_compiler_initialized') && key !== TYPST_INIT_KEY
	);
	windowKeys.forEach((key) => {
		delete (window as unknown as Record<string, unknown>)[key];
	});

	// If we removed old scripts, also clear $typst to force fresh initialization
	if (hadOldScripts) {
		delete (window as { $typst?: unknown }).$typst;
	}
}

/**
 * Load the Typst library (served by Chiphre, `typst-assets.ts`)
 */
async function loadTypstLibrary(): Promise<TypstCompiler> {
	compilerState = { ...compilerState, isLoading: true, error: null };

	// Clean up any old version scripts first
	cleanupOldScripts();

	return new Promise((resolve, reject) => {
		// Check if script already exists
		const existingScript = document.getElementById(TYPST_SCRIPT_ID);
		if (existingScript) {
			// Wait for $typst to be available
			waitForTypst(resolve, reject);
			return;
		}

		// Create and load script
		const script = document.createElement('script');
		script.type = 'module';
		script.src = TYPST_BUNDLE_URL;
		script.id = TYPST_SCRIPT_ID;

		script.addEventListener('load', () => {
			waitForTypst(resolve, reject);
		});

		script.addEventListener('error', () => {
			const error = 'Failed to load Typst library';
			compilerState = { ...compilerState, isLoading: false, error };
			loadPromise = null;
			reject(new Error(error));
		});

		document.head.appendChild(script);
	});
}

/**
 * Wait for $typst to be available on window
 */
function waitForTypst(
	resolve: (value: TypstCompiler) => void,
	reject: (reason: Error) => void
): void {
	let attempts = 0;
	const maxAttempts = 50; // 5 seconds max

	const check = () => {
		const typst = getWindowTypst();
		if (typst) {
			try {
				initializeCompiler(typst);
				if (compilerState.instance) {
					resolve(compilerState.instance);
				} else {
					reject(new Error(compilerState.error || 'Failed to initialize Typst'));
				}
			} catch (err) {
				reject(err instanceof Error ? err : new Error(String(err)));
			}
		} else if (attempts < maxAttempts) {
			attempts++;
			setTimeout(check, 100);
		} else {
			const error = 'Typst library not available after loading';
			compilerState = { ...compilerState, isLoading: false, error };
			loadPromise = null;
			reject(new Error(error));
		}
	};

	// Start checking after a small delay
	setTimeout(check, 100);
}

/**
 * Initialize the Typst compiler with WASM modules
 */
function initializeCompiler(typst: TypstCompiler): void {
	try {
		// Only set init options if not already initialized
		if (!isTypstInitialized()) {
			typst.setCompilerInitOptions({
				getModule: () => absoluteUrl(COMPILER_WASM_URL)
			});
			typst.setRendererInitOptions({
				getModule: () => absoluteUrl(RENDERER_WASM_URL)
			});
			// Polices par défaut servies par Chiphre (avant la première compilation). Un
			// fournisseur de polices retire l'accès aux paquets @preview que typst.ts ajoute
			// seul au compilateur partagé : on le redonne (cetz : tableaux de variations…)
			(typst as TypstWithProviders).use(
				defaultFontsProvider(),
				typstSnippetStatics().fetchPackageRegistry()
			);
			markTypstInitialized();
		}

		compilerState = {
			instance: typst,
			isLoading: false,
			error: null,
			isInitialized: true
		};
		loadPromise = null;
	} catch (err) {
		const error = `Initialization error: ${err}`;
		compilerState = { ...compilerState, isLoading: false, error };
		loadPromise = null;
		console.error('Typst initialization error:', err);
		throw new Error(error);
	}
}

// ============================================================================
// CONVENIENCE FUNCTIONS
// ============================================================================

/**
 * Compile Typst content to SVG
 * Automatically loads the compiler if needed
 */
export async function compileToSvg(typstContent: string): Promise<string> {
	const typst = await getTypstCompiler();
	return typst.svg({ mainContent: typstContent });
}

/**
 * Compile Typst content to PDF
 * Automatically loads the compiler if needed
 */
export async function compileToPdf(typstContent: string): Promise<Uint8Array> {
	const typst = await getTypstCompiler();
	return typst.pdf({ mainContent: typstContent });
}

/**
 * Check if the compiler is currently loaded and ready
 */
export function isCompilerReady(): boolean {
	return compilerState.instance !== null && compilerState.isInitialized;
}

/**
 * Check if the compiler is currently loading
 */
export function isCompilerLoading(): boolean {
	return compilerState.isLoading;
}

/**
 * Get any error that occurred during loading/initialization
 */
export function getCompilerError(): string | null {
	return compilerState.error;
}

/**
 * Reset the compiler state (useful for error recovery)
 * Note: This doesn't unload the script, just resets the state
 */
export function resetCompilerState(): void {
	compilerState = {
		instance: null,
		isLoading: false,
		error: null,
		isInitialized: false
	};
	loadPromise = null;
}

/**
 * Cleanup function - removes script and resets state
 * Call this when you want to fully unload the compiler
 */
export function cleanupCompiler(): void {
	const script = document.getElementById(TYPST_SCRIPT_ID);
	if (script) {
		script.remove();
	}
	resetCompilerState();
}
