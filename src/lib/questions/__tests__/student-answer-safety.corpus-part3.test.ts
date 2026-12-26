/**
 * Liste blanche des réponses d'élève — corpus du dépôt, morceau 3/4
 * (voir `student-answer-safety-corpus.ts`).
 *
 * @module questions/__tests__/student-answer-safety.corpus-part3.test
 */

import { describeSafetyCorpusPart } from './student-answer-safety-corpus.ts';

// `scripts/questions` en clair : la CI d'une PR de contenu retrouve ainsi ce test.
describeSafetyCorpusPart(3, 'scripts/questions');
