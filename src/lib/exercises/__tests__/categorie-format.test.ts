/**
 * Catégorie et format d'un exercice (ADR 0058, PR 1).
 *
 * - Quatre catégories : Technique (ex-« automatisme »), Application, Synthèse, Recherche.
 * - `automatisme` n'est plus en base (renommé en `technique`, PR 1 bis) : il n'est plus lu que dans
 *   les anciens fichiers (export, sauvegarde) et les anciennes adresses, qui le convertissent.
 * - Trois formats : Classique (défaut), QCM, Vrai ou faux.
 */
import { describe, it, expect } from 'vitest';
import {
	EXERCISE_CATEGORIES,
	EXERCISE_FORMATS,
	exerciseCategoryLabel,
	exerciseFormatLabel
} from '../types.ts';
import { asExerciseCategory, asExerciseFormat } from '#lib/types/exercise-row.ts';
import { createExerciseSchema, exerciseResponseSchema } from '#lib/server/validation/exercises.ts';
import { parseExerciseFilters } from '../filters.ts';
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

	it('libellé d’une catégorie', () => {
		expect(exerciseCategoryLabel('technique')).toBe('Technique');
		expect(exerciseCategoryLabel('synthese')).toBe('Synthèse');
	});

	it('« automatisme » n’a plus de libellé : il n’est plus en base', () => {
		expect(exerciseCategoryLabel('automatisme')).toBe('Non catégorisé');
	});
});

describe('lecture de la catégorie en base', () => {
	it('une valeur connue reste elle-même', () => {
		expect(asExerciseCategory('recherche')).toBe('recherche');
	});

	it('une valeur inconnue se lit « technique »', () => {
		expect(asExerciseCategory('tache_complexe')).toBe('technique');
		expect(asExerciseCategory('automatisme')).toBe('technique');
	});
});

describe('filtre par catégorie', () => {
	// ADR 0058 point 9 : une ancienne adresse marche encore, une valeur inconnue est ignorée
	it('l’adresse convertit « automatisme » en « technique » et ignore une valeur inconnue', () => {
		const category = (value: string) =>
			parseExerciseFilters(new URLSearchParams({ category: value })).category;
		expect(category('technique')).toBe('technique');
		expect(category('automatisme')).toBe('technique');
		expect(category('tache_complexe')).toBeNull();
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
	it('une valeur inconnue (ex. « automatisme ») repart en « technique »', () => {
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
