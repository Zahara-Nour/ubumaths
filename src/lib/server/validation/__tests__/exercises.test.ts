/**
 * Tests for exercise validation schemas
 */

import { describe, it, expect } from 'vitest';
import {
	createExerciseSchema,
	updateExerciseSchema,
	listExercisesQuerySchema,
	bulkAssignSchema,
	singleAssignSchema,
	assignmentQuerySchema,
	exportExercisesSchema,
	viewExerciseSchema,
	updateAssignmentSchema,
	exerciseResponseSchema,
	exerciseListResponseSchema,
	importExercisesSchema
} from '../exercises';

describe('exercise validation schemas', () => {
	// ============================================================================
	// CREATE & UPDATE SCHEMAS
	// ============================================================================

	describe('createExerciseSchema', () => {
		it('should accept valid exercise data', () => {
			const data = {
				statement_md: '# Problem\nSolve for x: 2x + 3 = 7',
				solution_md: '# Solution\nx = 2',
				category: 'technique',
				tags: ['algebra', 'equations'],
				grades: ['6eme', '5eme'],
				topic: 'Linear Equations',
				source: 'Textbook Chapter 3',
				title: 'Simple Linear Equation',
				variables: { x: 2 },
				is_public: false
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept minimal exercise data', () => {
			const data = {
				statement_md: 'Problem statement',
				solution_md: 'Solution',
				category: 'application'
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should use default values', () => {
			const data = {
				statement_md: 'Problem',
				solution_md: 'Solution',
				category: 'technique'
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(true);
			if (result.success) {
				expect(result.data.is_public).toBe(false);
				expect(result.data.tags).toEqual([]);
			}
		});

		it('should reject empty statement', () => {
			const data = {
				statement_md: '   ',
				solution_md: 'Solution',
				category: 'technique'
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject empty solution', () => {
			const data = {
				statement_md: 'Problem',
				solution_md: '   ',
				category: 'technique'
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject invalid category', () => {
			const invalidCategories = ['invalid', '', 123, null];
			invalidCategories.forEach((category) => {
				const data = {
					statement_md: 'Problem',
					solution_md: 'Solution',
					category
				};

				const result = createExerciseSchema.safeParse(data);
				expect(result.success).toBe(false);
			});
		});

		it('should accept all valid categories', () => {
			const validCategories = ['technique', 'application', 'synthese', 'recherche'];
			validCategories.forEach((category) => {
				const data = {
					statement_md: 'Problem',
					solution_md: 'Solution',
					category
				};

				const result = createExerciseSchema.safeParse(data);
				expect(result.success).toBe(true);
			});
		});

		it('should reject too many tags', () => {
			const data = {
				statement_md: 'Problem',
				solution_md: 'Solution',
				category: 'technique',
				tags: Array.from({ length: 21 }, (_, i) => `tag${i}`)
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject tag exceeding max length', () => {
			const data = {
				statement_md: 'Problem',
				solution_md: 'Solution',
				category: 'technique',
				tags: ['a'.repeat(51)]
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject statement exceeding max length', () => {
			const data = {
				statement_md: 'a'.repeat(50001),
				solution_md: 'Solution',
				category: 'technique'
			};

			const result = createExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});

	describe('updateExerciseSchema', () => {
		it('should accept partial updates', () => {
			const partialUpdates = [
				{ title: 'Updated Title' },
				{ category: 'synthese' },
				{ is_public: true },
				{ tags: ['new-tag'] }
			];

			partialUpdates.forEach((update) => {
				const result = updateExerciseSchema.safeParse(update);
				expect(result.success).toBe(true);
			});
		});

		it('should accept empty object', () => {
			const result = updateExerciseSchema.safeParse({});
			expect(result.success).toBe(true);
		});

		it('une mise à jour qui ne parle pas des niveaux ne les vide pas', () => {
			const result = updateExerciseSchema.safeParse({ title: 'Titre' });
			expect(result.success && 'grades' in result.data).toBe(false);
		});

		it('anciens champs (niveaux cochés, thème libre) : acceptés, ignorés (ADR 0058)', () => {
			const result = createExerciseSchema.safeParse({
				category: 'application',
				grades: ['2'],
				topic: 'Algèbre',
				variations: [{ label: 'guided', statement_md: 'É', solution_md: 'S' }]
			});
			expect(result.success).toBe(true);
			expect(result.data).not.toHaveProperty('grades');
			expect(result.data).not.toHaveProperty('topic');
		});

		it('la réponse garde le niveau calculé et « possible aussi en… »', () => {
			const level = { basis: 'nodes', computed: ['1_SPE'], extra: ['T_EXP'], unlinkedNodeIds: [] };
			const result = exerciseResponseSchema.safeParse({
				id: '550e8400-e29b-41d4-a716-446655440003',
				category: 'application',
				is_public: false,
				search_indexed: false,
				created_by: '550e8400-e29b-41d4-a716-446655440001',
				created_at: '2026-12-21T00:00:00+00:00',
				updated_at: '2026-12-21T00:00:00+00:00',
				extra_grades: ['T_EXP'],
				level
			});
			expect(result.success && result.data).toMatchObject({ extra_grades: ['T_EXP'], level });
		});

		it('« possible aussi en… » : niveaux connus, sans doublon', () => {
			expect(updateExerciseSchema.safeParse({ extra_grades: ['T_EXP', '2'] }).success).toBe(true);
			expect(updateExerciseSchema.safeParse({ extra_grades: [] }).success).toBe(true);
			expect(updateExerciseSchema.safeParse({ extra_grades: ['1re'] }).success).toBe(false);
			expect(updateExerciseSchema.safeParse({ extra_grades: ['2', '2'] }).success).toBe(false);
		});
	});

	// ============================================================================
	// QUERY SCHEMAS
	// ============================================================================

	// Pagination seulement : les filtres passent par `parseExerciseFilters`, qui ignore une
	// valeur invalide au lieu de refuser la requête (ADR 0058 point 9).
	describe('listExercisesQuerySchema', () => {
		it('sans paramètre : première page de 50', () => {
			expect(listExercisesQuerySchema.parse({})).toEqual({ page: 1, limit: 50 });
		});

		it('convertit les nombres de l’adresse', () => {
			expect(listExercisesQuerySchema.parse({ page: '3', limit: '10' })).toEqual({
				page: 3,
				limit: 10
			});
		});

		it('un filtre invalide ne fait pas refuser la requête', () => {
			const query = { category: 'invalid_cat', level: 'inconnu', search: 'a'.repeat(201) };
			expect(listExercisesQuerySchema.parse(query)).toEqual({ page: 1, limit: 50 });
		});

		it('refuse une page ou une limite hors bornes', () => {
			for (const query of [{ page: '0' }, { page: '1001' }, { limit: '0' }, { limit: '101' }]) {
				expect(listExercisesQuerySchema.safeParse(query).success).toBe(false);
			}
		});
	});

	describe('bulkAssignSchema', () => {
		it('should accept assignment with students', () => {
			const data = {
				students: ['550e8400-e29b-41d4-a716-446655440000', '6ba7b810-9dad-11d1-80b4-00c04fd430c8']
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept assignment with classes', () => {
			const data = {
				classes: ['550e8400-e29b-41d4-a716-446655440000']
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('refuse « make_public » seul : ce n’est plus une cible', () => {
			const result = bulkAssignSchema.safeParse({ make_public: true });
			expect(result.success).toBe(false);
		});

		it('retire « make_public » des données validées', () => {
			const result = bulkAssignSchema.safeParse({
				students: ['550e8400-e29b-41d4-a716-446655440000'],
				make_public: true
			});
			expect(result.success).toBe(true);
			if (result.success) expect(result.data).not.toHaveProperty('make_public');
		});

		it('should accept optional fields', () => {
			const data = {
				students: ['550e8400-e29b-41d4-a716-446655440000'],
				optional_deadline: '2025-12-31T23:59:59Z',
				notes: 'Complete by end of month'
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should reject assignment with no targets', () => {
			const data = {
				notes: 'No targets specified'
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject too many students', () => {
			const data = {
				students: Array.from(
					{ length: 201 },
					(_, i) => `550e8400-e29b-41d4-a716-44665544${String(i).padStart(4, '0')}`
				)
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject too many classes', () => {
			const data = {
				classes: Array.from(
					{ length: 51 },
					(_, i) => `550e8400-e29b-41d4-a716-44665544${String(i).padStart(4, '0')}`
				)
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject invalid datetime format', () => {
			const data = {
				students: ['550e8400-e29b-41d4-a716-446655440000'],
				optional_deadline: '2025-12-31' // Missing time
			};

			const result = bulkAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});

	describe('singleAssignSchema', () => {
		it('should accept student assignment', () => {
			const data = {
				assigned_to_type: 'student',
				student_id: '550e8400-e29b-41d4-a716-446655440000'
			};

			const result = singleAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept class assignment', () => {
			const data = {
				assigned_to_type: 'class',
				class_id: '550e8400-e29b-41d4-a716-446655440000'
			};

			const result = singleAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('refuse une affectation « public »', () => {
			const result = singleAssignSchema.safeParse({ assigned_to_type: 'public' });
			expect(result.success).toBe(false);
		});

		it('should reject student assignment without student_id', () => {
			const data = {
				assigned_to_type: 'student'
				// Missing student_id
			};

			const result = singleAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject class assignment without class_id', () => {
			const data = {
				assigned_to_type: 'class'
				// Missing class_id
			};

			const result = singleAssignSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should accept optional fields', () => {
			const data = {
				assigned_to_type: 'student',
				student_id: '550e8400-e29b-41d4-a716-446655440000',
				optional_deadline: '2025-12-31T23:59:59Z',
				notes: 'Priority assignment'
			};

			const result = singleAssignSchema.safeParse(data);
			expect(result.success).toBe(true);
		});
	});

	describe('assignmentQuerySchema', () => {
		it('should accept valid filters', () => {
			const data = {
				type: 'student',
				active: 'true',
				has_deadline: 'false'
			};

			const result = assignmentQuerySchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should transform string booleans', () => {
			const data = {
				active: 'true',
				has_deadline: 'false'
			};

			const result = assignmentQuerySchema.safeParse(data);
			expect(result.success).toBe(true);
			if (result.success) {
				expect(result.data.active).toBe(true);
				expect(result.data.has_deadline).toBe(false);
			}
		});

		it('should accept empty query', () => {
			const result = assignmentQuerySchema.safeParse({});
			expect(result.success).toBe(true);
		});
	});

	// ============================================================================
	// IMPORT/EXPORT SCHEMAS
	// ============================================================================

	describe('importExercisesSchema', () => {
		it('should accept JSON format with string content', () => {
			const data = {
				format: 'json',
				content: '{"exercise": "data"}',
				options: {
					on_duplicate: 'skip',
					validate: true
				}
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept JSON format with stringified object content', () => {
			const data = {
				format: 'json',
				content: JSON.stringify({ exercise: 'data', statement: 'Problem' }),
				options: {
					on_duplicate: 'replace'
				}
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept markdown format', () => {
			const data = {
				format: 'markdown',
				content: '# Exercise\nSolve for x'
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept missing options (defaults handled by endpoint)', () => {
			const data = {
				format: 'json',
				content: '{"test": "data"}'
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
			// Options are optional at schema level (undefined if not provided)
			// Defaults are applied in the API endpoint logic, not the schema
		});

		it('should accept all on_duplicate values', () => {
			const onDuplicateValues = ['skip', 'replace', 'create-copy'];

			onDuplicateValues.forEach((on_duplicate) => {
				const data = {
					format: 'json',
					content: '{}',
					options: { on_duplicate }
				};

				const result = importExercisesSchema.safeParse(data);
				expect(result.success).toBe(true);
			});
		});

		it('should accept validate option', () => {
			[true, false].forEach((validate) => {
				const data = {
					format: 'json',
					content: '{}',
					options: { validate }
				};

				const result = importExercisesSchema.safeParse(data);
				expect(result.success).toBe(true);
			});
		});

		it('should accept missing options', () => {
			const data = {
				format: 'json',
				content: '{}'
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should reject invalid format', () => {
			const data = {
				format: 'xml',
				content: '{}'
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject empty content', () => {
			const data = {
				format: 'json',
				content: ''
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject invalid on_duplicate value', () => {
			const data = {
				format: 'json',
				content: '{}',
				options: {
					on_duplicate: 'invalid'
				}
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should accept stringified complex object', () => {
			const data = {
				format: 'json',
				content: JSON.stringify({
					exercises: [
						{ id: '1', statement: 'Problem 1' },
						{ id: '2', statement: 'Problem 2' }
					],
					metadata: { author: 'Teacher', date: '2025-01-01' }
				})
			};

			const result = importExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept both formats with string content', () => {
			const testCases = [
				{ format: 'json', content: '{"key": "value"}' },
				{ format: 'json', content: JSON.stringify({ key: 'value' }) },
				{ format: 'markdown', content: '# Heading\nContent' }
			];

			testCases.forEach((data) => {
				const result = importExercisesSchema.safeParse(data);
				expect(result.success).toBe(true);
			});
		});

		it('should reject missing required fields', () => {
			const missingFields = [
				{ format: 'json' }, // Missing content
				{ content: '{}' } // Missing format
			];

			missingFields.forEach((data) => {
				const result = importExercisesSchema.safeParse(data);
				expect(result.success).toBe(false);
			});
		});
	});

	describe('exportExercisesSchema', () => {
		it('should accept valid export request', () => {
			const data = {
				exercise_ids: [
					'550e8400-e29b-41d4-a716-446655440000',
					'6ba7b810-9dad-11d1-80b4-00c04fd430c8'
				],
				format: 'json',
				pretty_print: true
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept markdown format', () => {
			const data = {
				exercise_ids: ['550e8400-e29b-41d4-a716-446655440000'],
				format: 'markdown'
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should use default pretty_print', () => {
			const data = {
				exercise_ids: ['550e8400-e29b-41d4-a716-446655440000'],
				format: 'json'
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(true);
			if (result.success) {
				expect(result.data.pretty_print).toBe(true);
			}
		});

		it('should reject empty exercise_ids', () => {
			const data = {
				exercise_ids: [],
				format: 'json'
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject too many exercises', () => {
			const data = {
				exercise_ids: Array.from(
					{ length: 101 },
					(_, i) => `550e8400-e29b-41d4-a716-44665544${String(i).padStart(4, '0')}`
				),
				format: 'json'
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});

		it('should reject invalid format', () => {
			const data = {
				exercise_ids: ['550e8400-e29b-41d4-a716-446655440000'],
				format: 'pdf'
			};

			const result = exportExercisesSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});

	// ============================================================================
	// OTHER SCHEMAS
	// ============================================================================

	describe('viewExerciseSchema', () => {
		it('should accept optional assignment_id', () => {
			const data = {
				assignment_id: '550e8400-e29b-41d4-a716-446655440000'
			};

			const result = viewExerciseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept empty object', () => {
			const result = viewExerciseSchema.safeParse({});
			expect(result.success).toBe(true);
		});

		it('should reject invalid assignment_id', () => {
			const data = {
				assignment_id: 'not-a-uuid'
			};

			const result = viewExerciseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});

	describe('updateAssignmentSchema', () => {
		it('should accept partial updates', () => {
			const updates = [
				{ optional_deadline: '2025-12-31T23:59:59Z' },
				{ notes: 'Updated notes' },
				{ is_active: false }
			];

			updates.forEach((update) => {
				const result = updateAssignmentSchema.safeParse(update);
				expect(result.success).toBe(true);
			});
		});

		it('should reject empty object', () => {
			const result = updateAssignmentSchema.safeParse({});
			expect(result.success).toBe(false);
		});

		it('should reject notes exceeding max length', () => {
			const data = {
				notes: 'a'.repeat(1001)
			};

			const result = updateAssignmentSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});

	// ============================================================================
	// RESPONSE SCHEMAS
	// ============================================================================

	describe('exerciseResponseSchema', () => {
		it('should accept valid exercise response', () => {
			const data = {
				id: '550e8400-e29b-41d4-a716-446655440000',
				statement_md: 'Problem',
				solution_md: 'Solution',
				category: 'technique',
				tags: ['algebra'],
				grades: ['6'],
				topic: 'Equations',
				source: 'Textbook',
				title: 'Linear Equation',
				variables: { x: 2 },
				is_public: true,
				search_indexed: false,
				created_by: '6ba7b810-9dad-11d1-80b4-00c04fd430c8',
				created_at: '2025-01-01T00:00:00.000Z',
				updated_at: '2025-01-02T00:00:00.000Z'
			};

			const result = exerciseResponseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should accept null optional fields', () => {
			const data = {
				id: '550e8400-e29b-41d4-a716-446655440000',
				statement_md: 'Problem',
				solution_md: 'Solution',
				category: 'application',
				is_public: false,
				search_indexed: false,
				created_by: '6ba7b810-9dad-11d1-80b4-00c04fd430c8',
				created_at: '2025-01-01T00:00:00.000Z',
				updated_at: '2025-01-02T00:00:00.000Z'
			};

			const result = exerciseResponseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});
	});

	describe('exerciseListResponseSchema', () => {
		it('un exercice sans correction ne fait pas échouer la liste', () => {
			const exercise = {
				id: '550e8400-e29b-41d4-a716-446655440000',
				category: 'technique',
				variations: [{ label: 'guided', statement_md: 'Calculer.' }],
				is_public: false,
				search_indexed: false,
				created_by: '550e8400-e29b-41d4-a716-446655440001',
				created_at: '2026-12-22T10:00:00+00:00',
				updated_at: '2026-12-22T10:00:00+00:00'
			};
			const result = exerciseListResponseSchema.safeParse({
				exercises: [exercise],
				pagination: { page: 1, limit: 20, total: 1, totalPages: 1 }
			});
			expect(result.success).toBe(true);
		});

		it('should accept paginated response', () => {
			const data = {
				exercises: [
					{
						id: '550e8400-e29b-41d4-a716-446655440000',
						statement_md: 'Problem',
						solution_md: 'Solution',
						category: 'technique',
						is_public: true,
						search_indexed: false,
						created_by: '6ba7b810-9dad-11d1-80b4-00c04fd430c8',
						created_at: '2025-01-01T00:00:00Z',
						updated_at: '2025-01-02T00:00:00Z'
					}
				],
				pagination: {
					page: 1,
					limit: 50,
					total: 100,
					totalPages: 2
				}
			};

			const result = exerciseListResponseSchema.safeParse(data);
			expect(result.success).toBe(true);
		});

		it('should reject missing pagination', () => {
			const data = {
				exercises: []
			};

			const result = exerciseListResponseSchema.safeParse(data);
			expect(result.success).toBe(false);
		});
	});
});

// Ressources d'un exercice : rendues en lien, donc adresse http(s) seulement.
// `z.string().url()` seul laissait passer `javascript:alert(1)`.
describe('ressources : adresse http(s) seulement (écriture)', () => {
	const base = {
		category: 'technique',
		variations: [{ label: 'default', statement_md: 'Q', solution_md: 'R' }]
	};
	const withUrl = (url: string) => ({
		...base,
		resources: [{ type: 'link', url, title: 'Lien' }]
	});

	it.each(['javascript:alert(1)', 'mailto:prof@example.org'])('refuse %s', (url) => {
		expect(createExerciseSchema.safeParse(withUrl(url)).success).toBe(false);
		expect(updateExerciseSchema.safeParse({ resources: withUrl(url).resources }).success).toBe(
			false
		);
	});

	it('accepte https', () => {
		expect(createExerciseSchema.safeParse(withUrl('https://example.org/cours')).success).toBe(true);
	});
});

describe('sujet d’examen d’un exercice (ADR 0058, PR 3)', () => {
	const PAPER = '11111111-1111-4111-8111-111111111111';

	it('sujet et numéro ensemble, ou retirés ensemble', () => {
		expect(
			updateExerciseSchema.safeParse({ exam_paper_id: PAPER, exam_exercise_number: 2 }).success
		).toBe(true);
		expect(
			updateExerciseSchema.safeParse({ exam_paper_id: null, exam_exercise_number: null }).success
		).toBe(true);
		expect(updateExerciseSchema.safeParse({ title: 'Sans sujet' }).success).toBe(true);
	});

	it.each([
		['sujet sans numéro', { exam_paper_id: PAPER }],
		['numéro sans sujet', { exam_exercise_number: 2 }],
		['sujet et numéro retiré', { exam_paper_id: PAPER, exam_exercise_number: null }],
		['numéro 0', { exam_paper_id: PAPER, exam_exercise_number: 0 }],
		['numéro 21', { exam_paper_id: PAPER, exam_exercise_number: 21 }],
		['numéro décimal', { exam_paper_id: PAPER, exam_exercise_number: 1.5 }],
		['sujet sans UUID', { exam_paper_id: 'bac-2025', exam_exercise_number: 1 }]
	])('refuse : %s', (_name, body) => {
		expect(updateExerciseSchema.safeParse(body).success).toBe(false);
	});

	it('à la création aussi, un sujet demande son numéro', () => {
		const base = {
			category: 'application',
			variations: [{ label: 'guided', statement_md: 'É', solution_md: 'C' }]
		};
		expect(createExerciseSchema.safeParse({ ...base, exam_paper_id: PAPER }).success).toBe(false);
		expect(
			createExerciseSchema.safeParse({ ...base, exam_paper_id: PAPER, exam_exercise_number: 1 })
				.success
		).toBe(true);
	});
});
