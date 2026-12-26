/**
 * Pas de moteur de maths à l'ouverture d'une page qui n'en a pas besoin
 * =====================================================================
 *
 * - **Socle** : le layout racine, la page d'erreur et `hooks.client.ts` sont chargés par TOUTES les
 *   pages. Le 2026-12-23, le bouton « Un souci ? » y a fait entrer la correction des réponses et
 *   mathAST : 542 Ko compressés de plus partout, page de connexion comprise (mesuré le 2026-12-26).
 * - **Page du test** : son écran de départ s'affiche avant le moteur, chargé à part
 *   (`series-engine.ts`, `load-series-form.ts`).
 */
import { describe, expect, it } from 'vitest';
import { walkStaticImports } from '#tests/helpers/static-imports.ts';

const LIGHT_ENTRIES = [
	'src/routes/+layout.svelte',
	'src/routes/+layout.ts',
	// Chargée d'avance avec le layout racine
	'src/routes/+error.svelte',
	'src/hooks.client.ts',
	'src/routes/(public)/automaths/test/+page.svelte'
];

describe('imports statiques sans moteur de maths', () => {
	it('le parcours sait trouver le moteur de maths (une carte de question y mène)', () => {
		expect(
			walkStaticImports('src/lib/components/questions/QuestionCard.svelte').heavy
		).toBeDefined();
	});

	it.each(LIGHT_ENTRIES)('%s ne mène pas au moteur de maths', (entry) => {
		const { heavy, unresolved } = walkStaticImports(entry);

		expect(heavy).toBeUndefined();
		// Un import local non ouvert cacherait toute sa branche : faux vert
		expect(unresolved).toEqual([]);
	});

	it('le parcours du layout racine visite bien ses composants', () => {
		expect(walkStaticImports('src/routes/+layout.svelte').visited).toBeGreaterThan(50);
	});
});
