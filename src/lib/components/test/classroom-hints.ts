import type { StartHint } from './SeriesStartScreen.svelte';

/** Touches de la projection « En classe », dites sur son écran de départ */
export const CLASSROOM_START_HINTS: StartHint[] = [
	{ key: 'Espace', label: 'pause' },
	{ key: 'F', label: 'plein écran' },
	{ key: '← →', label: 'question précédente / suivante' },
	{ key: '−5 s / +5 s', label: 'durée des questions du modèle' }
];
