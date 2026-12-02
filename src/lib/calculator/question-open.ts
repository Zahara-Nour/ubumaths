/**
 * Case du prof et bouton de l'élève MASQUÉS en production jusqu'à ce que David
 * les ouvre après essai (Q2 du chantier calculatrice, 2026-12-02).
 *
 * À part de `question.ts` : le schéma des modèles (qui lit `question.ts`) sert
 * aussi à des scripts lancés hors de SvelteKit, où `$app/env` n'existe pas.
 *
 * @module calculator/question-open
 */

import { dev } from '$app/env';

export const CALCULATOR_IN_QUESTIONS_OPEN: boolean = dev;
