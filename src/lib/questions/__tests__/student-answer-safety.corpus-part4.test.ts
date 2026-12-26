/**
 * Liste blanche des réponses d'élève — corpus du dépôt, morceau 4/4
 * (voir `student-answer-safety-corpus.ts`).
 *
 * @module questions/__tests__/student-answer-safety.corpus-part4.test
 */

import { describeSafetyCorpusPart } from './student-answer-safety-corpus.ts';

// `scripts/questions` en clair : la CI d'une PR de contenu retrouve ainsi ce test.
describeSafetyCorpusPart(4, 'scripts/questions');
