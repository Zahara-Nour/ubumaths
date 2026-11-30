/**
 * Garde du poids du code de correction (décision C, 2026-11-30) : le graphe statique de
 * `answer-validator.ts` — le code de correction chargé par toutes les pages de questions — ne
 * contient AUCUN fichier de `src/lib/atelier/`. Le bloc ```tableur a son propre calculateur
 * (`tableur-calcul.ts`) ; le tableur de l'Atelier y ajoutait 120 Ko (gzip).
 *
 * Lecture du graphe par esbuild (metafile), comme le paquet du navigateur : Svelte, `$app` et
 * `$env` restent dehors.
 */
import { describe, it, expect } from 'vitest';
import { build } from 'esbuild';

describe('code de correction sans le tableur de l’Atelier', () => {
	it('answer-validator.ts n’importe rien de src/lib/atelier/', async () => {
		/** Chaque chemin d'import demandé : un import de l'Atelier sorti du graphe se voit aussi */
		const demandes: string[] = [];
		const resultat = await build({
			entryPoints: ['src/lib/utils/answer-validator.ts'],
			bundle: true,
			write: false,
			metafile: true,
			format: 'esm',
			platform: 'browser',
			logLevel: 'silent',
			external: ['*.css'],
			plugins: [
				{
					name: 'dehors',
					setup(b) {
						b.onResolve({ filter: /.*/ }, (a) => {
							demandes.push(a.path);
							return undefined;
						});
						// `.svelte` dehors, sauf l'Atelier (`#lib/atelier/atelier.svelte` est un module
						// `.svelte.ts` : il doit entrer dans le graphe et faire échouer la garde)
						b.onResolve({ filter: /\.svelte$|^\$app|^\$env|^svelte/ }, (a) =>
							a.path.includes('atelier') ? undefined : { path: a.path, external: true }
						);
					}
				}
			]
		});
		const fichiers = Object.keys(resultat.metafile.inputs);
		// Témoin : le graphe est bien lu (le juge du tableur y est)
		expect(fichiers).toContain('src/lib/ubumark/utils/tableur-answer.ts');
		expect(fichiers.filter((f) => f.startsWith('src/lib/atelier/'))).toEqual([]);
		expect(demandes.filter((chemin) => /(^|\/)atelier\//.test(chemin))).toEqual([]);
	}, 120_000);
});
