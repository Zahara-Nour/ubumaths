/**
 * Code de la page du test, chargé avant les tests
 *
 * La page charge le moteur de maths et la forme demandée par `import()`. En test, les modules ne
 * sont pas regroupés : le premier chargement prend plusieurs secondes, plus que l'attente d'un
 * `vi.waitFor` (1 s). À appeler dans un `beforeAll`, sauf pour tester ce chargement lui-même.
 */
import { loadEvaluationResults, loadSeriesForm } from '#lib/components/test/load-series-form.ts';
import type { TestMode } from '#lib/types/test.ts';

export async function preloadSeriesCode(modes: readonly TestMode[]): Promise<void> {
	await Promise.all([
		import('#lib/questions/series-engine.ts'),
		loadEvaluationResults(),
		...modes.map((mode) => loadSeriesForm(mode))
	]);
}
