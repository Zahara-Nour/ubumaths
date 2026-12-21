/**
 * Catégorie et format d'un exercice (ADR 0058, PR 1).
 *
 * - Quatre catégories : Technique (ex-« automatisme »), Application, Synthèse, Recherche.
 * - `automatisme` est encore en base jusqu'au renommage (après le `deploy:prod`) : à la lecture il
 *   devient `technique`, et le filtre « Technique » trouve aussi ces lignes.
 * - Trois formats : Classique (défaut), QCM, Vrai ou faux.
 */
import { describe, it, expect } from 'vitest';
import {
	EXERCISE_CATEGORIES,
	EXERCISE_FORMATS,
	categoryDbValues,
	exerciseCategoryLabel,
	exerciseFormatLabel
} from '../types.ts';
import { asExerciseCategory, asExerciseFormat } from '#lib/types/exercise-row.ts';
import {
	createExerciseSchema,
	exerciseResponseSchema,
	listExercisesQuerySchema
} from '#lib/server/validation/exercises.ts';
import { validateExerciseExport } from '../validation.ts';

describe('liste des catégories', () => {
	it('quatre catégories, dans cet ordre', () => {
		expect(EXERCISE_CATEGORIES).toEqual([
			{ value: 'technique', label: 'Technique' },
			{ value: 'application', label: 'Application' },
			{ value: 'synthese', label: 'Synthèse' },
			{ value: 'recherche', label: 'Recherche' }
		]);
	});

	it('libellé d’une catégorie, ancienne valeur comprise', () => {
		expect(exerciseCategoryLabel('technique')).toBe('Technique');
		expect(exerciseCategoryLabel('automatisme')).toBe('Technique');
		expect(exerciseCategoryLabel('synthese')).toBe('Synthèse');
	});
});

describe('lecture de la catégorie en base', () => {
	it('« automatisme » se lit « technique »', () => {
		expect(asExerciseCategory('automatisme')).toBe('technique');
	});

	it('une valeur connue reste elle-même', () => {
		expect(asExerciseCategory('recherche')).toBe('recherche');
	});

	it('une valeur inconnue se lit « technique »', () => {
		expect(asExerciseCategory('tache_complexe')).toBe('technique');
	});
});

describe('filtre par catégorie', () => {
	it('« Technique » trouve aussi les lignes encore en « automatisme »', () => {
		expect(categoryDbValues('technique')).toEqual(['technique', 'automatisme']);
	});

	it('les autres catégories ne cherchent qu’elles-mêmes', () => {
		expect(categoryDbValues('application')).toEqual(['application']);
	});

	it('le paramètre d’adresse refuse « automatisme »', () => {
		expect(listExercisesQuerySchema.safeParse({ category: 'automatisme' }).success).toBe(false);
		expect(listExercisesQuerySchema.safeParse({ category: 'technique' }).success).toBe(true);
	});
});

describe('formats', () => {
	it('trois formats, Classique en premier', () => {
		expect(EXERCISE_FORMATS).toEqual([
			{ value: 'classic', label: 'Classique' },
			{ value: 'mcq', label: 'QCM' },
			{ value: 'true_false', label: 'Vrai ou faux' }
		]);
		expect(exerciseFormatLabel('true_false')).toBe('Vrai ou faux');
	});

	it('un format inconnu se lit « classic »', () => {
		expect(asExerciseFormat('mcq')).toBe('mcq');
		expect(asExerciseFormat('autre')).toBe('classic');
	});
});

describe('création d’un exercice (API)', () => {
	const base = { category: 'technique', statement_md: 'Calculer 2 + 2.', solution_md: '4' };

	it('accepte les quatre catégories', () => {
		for (const category of ['technique', 'application', 'synthese', 'recherche']) {
			expect(createExerciseSchema.safeParse({ ...base, category }).success).toBe(true);
		}
	});

	it('refuse « automatisme » et les anciennes catégories jamais employées', () => {
		for (const category of ['automatisme', 'mission', 'tache_complexe']) {
			expect(createExerciseSchema.safeParse({ ...base, category }).success).toBe(false);
		}
	});

	it('accepte un format connu, refuse un format inconnu', () => {
		expect(createExerciseSchema.safeParse({ ...base, format: 'mcq' }).success).toBe(true);
		expect(createExerciseSchema.safeParse({ ...base, format: 'qcm' }).success).toBe(false);
	});
});

describe('réponse de l’API', () => {
	it('une ligne encore en « automatisme » repart en « technique »', () => {
		const parsed = exerciseResponseSchema.safeParse({
			id: '00000000-0000-4000-8000-000000000001',
			category: 'automatisme',
			format: 'classic',
			is_public: false,
			search_indexed: false,
			created_by: '00000000-0000-4000-8000-000000000002',
			created_at: '2026-12-21T10:00:00Z',
			updated_at: '2026-12-21T10:00:00Z'
		});
		expect(parsed.success).toBe(true);
		expect(parsed.data?.category).toBe('technique');
		expect(parsed.data?.format).toBe('classic');
	});
});

describe('import d’un fichier exporté', () => {
	it('un ancien export en « automatisme » s’importe en « technique »', () => {
		const result = validateExerciseExport({
			version: '1.0',
			category: 'automatisme',
			statement_md: 'Calculer 2 + 2.',
			solution_md: '4'
		});
		expect(result.success).toBe(true);
		expect(result.data?.category).toBe('technique');
	});
});

describe('format à l’export et à l’import', () => {
	it('un export V2 garde le format, l’import le relit', () => {
		const result = validateExerciseExport({
			version: '2.0',
			category: 'technique',
			format: 'true_false',
			statement_md: 'Vrai ou faux ?',
			solution_md: 'Vrai.'
		});
		expect(result.success).toBe(true);
		expect(result.data && 'format' in result.data ? result.data.format : undefined).toBe(
			'true_false'
		);
	});

	it('un format inconnu est refusé à l’import', () => {
		const result = validateExerciseExport({
			version: '2.0',
			category: 'technique',
			format: 'qcm',
			statement_md: 'Vrai ou faux ?',
			solution_md: 'Vrai.'
		});
		expect(result.success).toBe(false);
	});
});
