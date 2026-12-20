// Module produit au build par `scripts/docs-index/plugin.ts` : docs publiées de la page
// Documentation de l'admin.
declare module 'virtual:docs-index' {
	import type { DocIndexEntry, DocReverifyState } from '#lib/server/doc-index.ts';

	/** Docs publiées, triées par chemin sous `docs/`. */
	export const DOC_INDEX: readonly DocIndexEntry[];
	/** Le texte de chaque doc publiée, chargé à la demande. */
	export const DOC_LOADERS: Readonly<Record<string, () => Promise<string>>>;
	/** L'adresse servie de chaque image citée par une doc publiée (chemin sous `docs/`). */
	export const DOC_IMAGES: Readonly<Record<string, string>>;
	/** Les docs dont le code a changé depuis leur revérification ; `null` : indisponible. */
	export const DOC_A_REVERIFIER: DocReverifyState | null;
}
