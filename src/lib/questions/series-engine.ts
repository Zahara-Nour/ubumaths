/**
 * Moteur d'une série : tirage des questions, mise en forme de celles du serveur, traces
 * =====================================================================================
 *
 * Tout ce dont la page du test a besoin et qui tire mathAST. ⚠️ À charger par `import()` seulement :
 * la page montre son écran de départ sans l'attendre (chantier `automaths-test-lcp`).
 */

export { buildSeriesItems, seriesSeedSequence } from '#lib/questions/series-items.ts';
export { MAX_VIEWS } from '#lib/questions/series-views.ts';
export { toDisplayInstance, unitKeysOf } from '#lib/questions/public-question.ts';
export { createTraceRecorder } from '#lib/questions/series-trace.ts';
