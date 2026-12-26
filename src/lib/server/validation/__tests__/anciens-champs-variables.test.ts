/**
 * Anciens champs retirés (écart L247) : `exercises.variables` (racine de l'exercice) et
 * `variant_config.parameter_overrides`. Une formule de valeur tirée ne se range plus que dans la
 * version de l'exercice (`shared.variables`, `variations[].variables`, ADR 0044).
 */
import { describe, expect, it } from 'vitest';
import { exerciseBackupRecordSchema } from '../backup.ts';
import {
	createExerciseSchema,
	exerciseResponseSchema,
	updateExerciseSchema
} from '../exercises.ts';
import {
	createWorksheetExerciseSchema,
	updateWorksheetExerciseSchema,
	worksheetExerciseWithDataResponseSchema
} from '../worksheets.ts';

const FORMULA = [{ name: 'a', expression: '{{1..10}}' }];
const ID = '550e8400-e29b-41d4-a716-446655440000';
const DATE = '2026-01-01T00:00:00.000Z';

const variation = {
	label: 'default',
	statement_md: 'Calcule {{a}} + 3',
	solution_md: 'Tu ajoutes 3.',
	variables: FORMULA
};

describe('exercises.variables', () => {
	it('création : l’ancien champ est ignoré, les variables de la version restent', () => {
		const parsed = createExerciseSchema.parse({
			category: 'technique',
			variables: FORMULA,
			shared: { variables: FORMULA },
			variations: [variation]
		});
		expect(parsed).not.toHaveProperty('variables');
		expect(parsed.shared?.variables).toEqual(FORMULA);
		expect(parsed.variations?.[0].variables).toEqual(FORMULA);
	});

	it('modification : l’ancien champ est ignoré', () => {
		const parsed = updateExerciseSchema.parse({ title: 'Titre', variables: FORMULA });
		expect(parsed).toMatchObject({ title: 'Titre' });
		expect(parsed).not.toHaveProperty('variables');
	});

	it('réponse de l’API : l’ancien champ ne part pas', () => {
		const parsed = exerciseResponseSchema.parse({
			id: ID,
			category: 'technique',
			variables: FORMULA,
			is_public: true,
			search_indexed: false,
			created_by: ID,
			created_at: DATE,
			updated_at: DATE
		});
		expect(parsed).not.toHaveProperty('variables');
	});

	it('exercice d’une fiche : lu sans l’ancien champ, qui ne part pas', () => {
		const schema = worksheetExerciseWithDataResponseSchema.shape.exercise;
		const exercise = { id: ID, title: null, shared: null, variations: null };
		expect(schema.safeParse(exercise).success).toBe(true);
		expect(schema.parse({ ...exercise, variables: FORMULA })).not.toHaveProperty('variables');
	});

	it('sauvegarde : une ancienne se lit, son champ est ignoré', () => {
		const record = {
			id: ID,
			slug: null,
			title: null,
			source: null,
			category: 'technique',
			tags: [],
			statement_md: '',
			solution_md: '',
			is_public: false,
			distribution_mode: 'on_demand',
			variations: [variation],
			shared: null,
			resources: null,
			generic_functions: null,
			created_at: DATE,
			updated_at: DATE,
			created_by: ID
		};
		const parsed = exerciseBackupRecordSchema.parse({ ...record, variables: FORMULA });
		expect(parsed).not.toHaveProperty('variables');
		expect(parsed.variations).toEqual([variation]);
	});
});

describe('variant_config.parameter_overrides', () => {
	const config = { seed_base: 4, parameter_overrides: { a: 3 } };

	it('ajout d’un exercice à une fiche : clé ignorée, le reste du réglage gardé', () => {
		const parsed = createWorksheetExerciseSchema.parse({
			exercise_id: ID,
			position: 0,
			variant_config: config
		});
		expect(parsed.variant_config).toEqual({ seed_base: 4 });
	});

	it('modification d’une ligne de fiche : clé ignorée', () => {
		const parsed = updateWorksheetExerciseSchema.parse({ variant_config: config });
		expect(parsed.variant_config).toEqual({ seed_base: 4 });
	});
});
