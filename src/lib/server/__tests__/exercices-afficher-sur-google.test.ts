/**
 * « Afficher sur Google » — écritures serveur de `exercises.search_indexed`
 * ========================================================================
 *
 * La base refuse un exercice privé affiché sur Google (CHECK 23514). Chaque
 * écriture qui peut rendre un exercice privé doit donc écrire aussi
 * `search_indexed: false` dans la même requête — sinon dépublier, restaurer ou
 * importer un exercice coché échouerait. Une valeur venue d'ailleurs
 * (restauration, import) ne met jamais la case à `true` implicitement.
 *
 * Mocks à la forme réelle : la ligne `exercises` complète, colonne comprise.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ExerciseVersionContent } from '#lib/types/database-helpers.ts';
import {
	SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE,
	SearchIndexedRequiresPublicError,
	consistentSearchIndexed,
	isSearchIndexedViolation
} from '../exercise-search-indexed';
import { createExerciseSchema, updateExerciseSchema } from '../validation/exercises';
import { createExercise, updateExercise } from '../exercises';
import { restoreFromBackup } from '../admin/exercise-backup';
import { importExerciseFromJSON } from '../exercise-import-export';

vi.mock('#lib/server/resource-tags.ts', () => ({
	syncResourceTags: vi.fn().mockResolvedValue(undefined),
	fetchResourceTagNames: vi.fn().mockResolvedValue([]),
	fetchTagNamesForResources: vi.fn().mockResolvedValue(new Map()),
	fetchResourceIdsByAnyTag: vi.fn().mockResolvedValue([])
}));

// Thèmes de l'exercice : couverts par `exercices-sans-anciens-champs.test.ts` (intégration).
vi.mock('#lib/server/exercise-themes.ts', async (original) => ({
	...(await original<typeof import('#lib/server/exercise-themes.ts')>()),
	fetchExerciseThemeRefs: vi.fn().mockResolvedValue(new Map())
}));

// Niveau calculé (vue `exercise_levels`) : couvert par son test d'intégration.
vi.mock('#lib/server/exercise-levels.ts', () => ({
	fetchExerciseLevels: vi.fn().mockResolvedValue(new Map()),
	fetchExerciseLevel: vi.fn().mockResolvedValue(null)
}));

// Types

// Un exercice tel que le code le rend : fiche d'identité + contenu de sa version (ADR 0044)
type ExerciseRow = Database['public']['Tables']['exercises']['Row'] & ExerciseVersionContent;

// Constantes

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440001';
const EXERCISE_ID = '550e8400-e29b-41d4-a716-446655440003';
const VARIATIONS = [{ label: 'default', statement_md: 'Q ?', solution_md: 'R' }];

/** Erreur telle que PostgREST la rend quand la contrainte refuse l'écriture. */
const CHECK_ERROR = {
	code: '23514',
	message:
		'new row for relation "exercises" violates check constraint "exercises_search_indexed_requires_public"',
	details: null,
	hint: null
};

function exerciseRow(overrides: Partial<ExerciseRow> = {}): ExerciseRow {
	return {
		id: EXERCISE_ID,
		slug: 'google-zz',
		title: 'Google ZZ',
		source: null,
		source_type_id: null,
		exam_paper_id: null,
		exam_exercise_number: null,
		search_text: null,
		category: 'technique',
		format: 'classic',
		grades: null,
		extra_grades: [],
		off_programme: false,
		topic: null,
		created_at: '2026-10-01T08:00:00+00:00',
		updated_at: '2026-10-02T08:00:00+00:00',
		created_by: TEACHER_ID,
		distribution_mode: 'on_demand',
		is_public: true,
		search_indexed: true,
		variables: [],
		resources: null,
		generic_functions: null,
		translations: null,
		shared: null,
		variations: VARIATIONS,
		...overrides
	};
}

/** Une ligne d'`exercise_versions` (ADR 0044) : le contenu de l'exercice vit là. */
function versionRow(overrides: Record<string, unknown> = {}) {
	return {
		id: 'version-1',
		number: 1,
		exercise_id: EXERCISE_ID,
		variations: VARIATIONS,
		shared: null,
		generic_functions: null,
		...overrides
	};
}

/**
 * Table `exercise_versions` : `written` est ce que rend une écriture (`insert … .select()`),
 * utilisée par la création (version 1).
 */
function versionsQuery(written = [versionRow()]) {
	const q = { insert: vi.fn(), select: vi.fn() };
	q.insert.mockReturnValue(q);
	q.select.mockImplementation(() => Promise.resolve({ data: written, error: null }));
	return q;
}

/**
 * Les deux fonctions de la base (`rpc`) : `latest_exercise_versions` rend la dernière version de
 * chaque exercice, `save_exercise_with_version` écrit identité + contenu ensemble et rend la
 * version écrite (ou l'erreur PostgREST donnée). `calls` garde les arguments passés.
 */
function versionsRpc(
	saved: { data: unknown; error: unknown } = { data: versionRow(), error: null },
	latest = [versionRow()]
) {
	const calls: { name: string; args: Record<string, unknown> }[] = [];
	const rpc = vi.fn((name: string, args: Record<string, unknown>) => {
		calls.push({ name, args });
		if (name === 'latest_exercise_versions') {
			return { select: vi.fn().mockResolvedValue({ data: latest, error: null }) };
		}
		return {
			select: vi.fn(() => ({ single: vi.fn().mockResolvedValue(saved) }))
		};
	});
	return {
		rpc,
		/** Arguments du premier appel à `save_exercise_with_version` */
		saveArgs: () => calls.find((c) => c.name === 'save_exercise_with_version')?.args,
		saveCount: () => calls.filter((c) => c.name === 'save_exercise_with_version').length
	};
}

/**
 * Client minimal pour create/update de `server/exercises.ts` : chaque appel
 * renvoie la chaîne ; `single` rend successivement les réponses données.
 */
function chainClient(singleResponses: unknown[], saved?: { data: unknown; error: unknown }) {
	const query = {
		select: vi.fn().mockReturnThis(),
		eq: vi.fn().mockReturnThis(),
		insert: vi.fn().mockReturnThis(),
		update: vi.fn().mockReturnThis(),
		delete: vi.fn().mockReturnThis(),
		single: vi.fn()
	};
	for (const response of singleResponses) query.single.mockResolvedValueOnce(response);
	const versions = versionsQuery();
	const base = versionsRpc(saved);
	const client = {
		from: vi.fn((table: string) => (table === 'exercise_versions' ? versions : query)),
		rpc: base.rpc
	};
	return { client: client as unknown as SupabaseClient<Database>, query, versions, ...base };
}

beforeEach(() => {
	vi.clearAllMocks();
});

// ============================================================================
// Règle pure et détection de l'erreur de la base
// ============================================================================

describe('consistentSearchIndexed', () => {
	it('ne vaut vrai que pour un exercice public explicitement coché', () => {
		expect(consistentSearchIndexed(true, true)).toBe(true);
		expect(consistentSearchIndexed(false, true)).toBe(false);
		expect(consistentSearchIndexed(true, false)).toBe(false);
		expect(consistentSearchIndexed(true, undefined)).toBe(false);
		expect(consistentSearchIndexed(undefined, true)).toBe(false);
	});
});

describe('isSearchIndexedViolation', () => {
	it('reconnaît la contrainte de la base et l’erreur métier', () => {
		expect(isSearchIndexedViolation(CHECK_ERROR)).toBe(true);
		expect(isSearchIndexedViolation(new SearchIndexedRequiresPublicError())).toBe(true);
	});

	it('ne confond pas une autre contrainte CHECK ni une autre erreur', () => {
		expect(
			isSearchIndexedViolation({
				code: '23514',
				message: 'violates check constraint "exercises_category_check"'
			})
		).toBe(false);
		expect(isSearchIndexedViolation(new Error('boom'))).toBe(false);
		expect(isSearchIndexedViolation(null)).toBe(false);
	});
});

// ============================================================================
// Validation Zod des requêtes
// ============================================================================

describe('validation : search_indexed', () => {
	it('création : non coché par défaut', () => {
		const result = createExerciseSchema.safeParse({
			category: 'technique',
			variations: VARIATIONS,
			is_public: true
		});
		expect(result.success).toBe(true);
		expect(result.data?.search_indexed).toBe(false);
	});

	it('création : public + Google accepté', () => {
		const result = createExerciseSchema.safeParse({
			category: 'technique',
			variations: VARIATIONS,
			is_public: true,
			search_indexed: true
		});
		expect(result.success).toBe(true);
		expect(result.data?.search_indexed).toBe(true);
	});

	it('création : privé + Google refusé, message en français', () => {
		const result = createExerciseSchema.safeParse({
			category: 'technique',
			variations: VARIATIONS,
			is_public: false,
			search_indexed: true
		});
		expect(result.success).toBe(false);
		expect(result.error?.issues.map((i) => i.message)).toContain(
			SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE
		);
		expect(result.error?.issues.find((i) => i.path[0] === 'search_indexed')).toBeDefined();
	});

	it('mise à jour : privé + Google refusé', () => {
		const result = updateExerciseSchema.safeParse({ is_public: false, search_indexed: true });
		expect(result.success).toBe(false);
		expect(result.error?.issues[0].message).toBe(SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE);
	});

	it('mise à jour : public + Google accepté', () => {
		const result = updateExerciseSchema.safeParse({ is_public: true, search_indexed: true });
		expect(result.success).toBe(true);
	});

	it('mise à jour partielle : ni la visibilité ni la case ne sont inventées', () => {
		const result = updateExerciseSchema.safeParse({ title: 'Nouveau titre' });
		expect(result.success).toBe(true);
		expect(result.data).not.toHaveProperty('is_public');
		expect(result.data).not.toHaveProperty('search_indexed');
	});

	it('création : privée par défaut', () => {
		const result = createExerciseSchema.safeParse({
			category: 'technique',
			variations: VARIATIONS
		});
		expect(result.data?.is_public).toBe(false);
	});

	it('mise à jour : un booléen seulement', () => {
		const result = updateExerciseSchema.safeParse({ is_public: true, search_indexed: 'oui' });
		expect(result.success).toBe(false);
	});
});

// ============================================================================
// createExercise / updateExercise (formulaire et API)
// ============================================================================

describe('createExercise : search_indexed', () => {
	it('écrit search_indexed: true pour un exercice public coché', async () => {
		const { client, query } = chainClient([{ data: exerciseRow(), error: null }]);
		await createExercise(
			client,
			{ category: 'technique', variations: VARIATIONS, is_public: true, search_indexed: true },
			TEACHER_ID
		);
		expect(query.insert).toHaveBeenCalledWith(
			expect.objectContaining({ is_public: true, search_indexed: true })
		);
	});

	it('écrit search_indexed: false quand la case n’est pas fournie', async () => {
		const { client, query } = chainClient([
			{ data: exerciseRow({ search_indexed: false }), error: null }
		]);
		await createExercise(
			client,
			{ category: 'technique', variations: VARIATIONS, is_public: true },
			TEACHER_ID
		);
		expect(query.insert).toHaveBeenCalledWith(expect.objectContaining({ search_indexed: false }));
	});

	it('refuse privé + Google sans écrire', async () => {
		const { client, query } = chainClient([]);
		const result = await createExercise(
			client,
			{ category: 'technique', variations: VARIATIONS, is_public: false, search_indexed: true },
			TEACHER_ID
		);
		expect(result.error).toBeInstanceOf(SearchIndexedRequiresPublicError);
		expect(query.insert).not.toHaveBeenCalled();
	});
});

describe('updateExercise : search_indexed', () => {
	it('dépublier un exercice coché décoche Google dans la même écriture', async () => {
		const existing = exerciseRow();
		const { client, query, saveArgs, saveCount } = chainClient([
			{ data: existing, error: null },
			{ data: { ...existing, is_public: false, search_indexed: false }, error: null }
		]);
		const result = await updateExercise(client, EXERCISE_ID, { is_public: false }, TEACHER_ID);
		expect(result.error).toBeNull();
		// Un seul appel d'écriture, qui porte les DEUX colonnes (sinon la base refuse : 23514)
		expect(saveCount()).toBe(1);
		expect(saveArgs()?.p_identity).toMatchObject({ is_public: false, search_indexed: false });
		expect(query.update).not.toHaveBeenCalled();
	});

	it('une mise à jour partielle (titre) garde l’exercice public et coché', async () => {
		const existing = exerciseRow();
		const { client, saveArgs } = chainClient([
			{ data: existing, error: null },
			{ data: { ...existing, title: 'Nouveau titre' }, error: null }
		]);
		const parsed = updateExerciseSchema.parse({ title: 'Nouveau titre' });
		// Même pont que la route (api/exercises/[id]) : le schéma accepte `variables: null`, que
		// `updateExercise` ramène à une liste vide avant d'écrire.
		await updateExercise(
			client,
			EXERCISE_ID,
			parsed as Parameters<typeof updateExercise>[2],
			TEACHER_ID
		);
		const payload = saveArgs()?.p_identity as Record<string, unknown>;
		expect(payload).toMatchObject({ title: 'Nouveau titre' });
		expect(payload).not.toHaveProperty('is_public');
		expect(payload).not.toHaveProperty('search_indexed');
	});

	it('cocher Google sur un exercice resté privé est refusé sans écrire', async () => {
		const existing = exerciseRow({ is_public: false, search_indexed: false });
		const { client, query, saveCount } = chainClient([{ data: existing, error: null }]);
		const result = await updateExercise(client, EXERCISE_ID, { search_indexed: true }, TEACHER_ID);
		expect(result.error).toBeInstanceOf(SearchIndexedRequiresPublicError);
		expect(saveCount()).toBe(0);
		expect(query.update).not.toHaveBeenCalled();
	});

	it('cocher Google sur un exercice public passe tel quel', async () => {
		const existing = exerciseRow({ search_indexed: false });
		const { client, saveArgs } = chainClient([
			{ data: existing, error: null },
			{ data: { ...existing, search_indexed: true }, error: null }
		]);
		await updateExercise(
			client,
			EXERCISE_ID,
			{ is_public: true, search_indexed: true },
			TEACHER_ID
		);
		expect(saveArgs()?.p_identity).toMatchObject({ is_public: true, search_indexed: true });
	});

	it('remonte le refus de la base tel quel, reconnaissable', async () => {
		const existing = exerciseRow({ search_indexed: false });
		// La base refuse l'écriture groupée : l'erreur PostgREST ressort de l'appel `rpc`
		const { client } = chainClient([{ data: existing, error: null }], {
			data: null,
			error: CHECK_ERROR
		});
		const result = await updateExercise(
			client,
			EXERCISE_ID,
			{ is_public: true, search_indexed: true },
			TEACHER_ID
		);
		expect(isSearchIndexedViolation(result.error)).toBe(true);
	});
});

// ============================================================================
// Restauration d'une sauvegarde (admin)
// ============================================================================

/**
 * Client de restauration : `profiles` connaît le prof ; `exercises` dit si la
 * ligne existe déjà, puis enregistre chaque update/insert.
 */
function restoreClient(rowExists: boolean) {
	const updates: unknown[] = [];
	const inserts: unknown[] = [];
	const versionUpserts: unknown[][] = [];
	const existsResponse = rowExists
		? { data: { id: EXERCISE_ID }, error: null }
		: { data: null, error: { code: 'PGRST116', message: 'no rows' } };

	const from = vi.fn((table: string) => {
		if (table === 'profiles') {
			return {
				select: () => ({
					in: () => ({
						order: () => ({
							range: () => Promise.resolve({ data: [{ id: TEACHER_ID }], error: null })
						})
					})
				})
			};
		}
		if (table === 'exercise_versions') {
			return {
				// Lecture de la dernière version existante (`select().eq().order().limit()`) : aucune
				select: () => ({
					eq: () => ({
						order: () => ({ limit: () => Promise.resolve({ data: [], error: null }) })
					})
				}),
				upsert: (rows: unknown[]) => {
					versionUpserts.push(rows);
					return {
						select: () => Promise.resolve({ data: rows.map(() => ({ id: 'v' })), error: null })
					};
				}
			};
		}
		return {
			// `select('id')` est suivi de order().range() (liste) ou de eq().single()
			select: () => ({
				order: () => ({
					range: () => Promise.resolve({ data: [{ id: EXERCISE_ID }], error: null })
				}),
				eq: () => ({ single: () => Promise.resolve(existsResponse) })
			}),
			update: (payload: unknown) => {
				updates.push(payload);
				// Une ligne rendue : zéro ligne = refus silencieux, compté en échec
				return {
					eq: () => ({
						select: () => Promise.resolve({ data: [{ id: EXERCISE_ID }], error: null })
					})
				};
			},
			insert: (payload: unknown) => {
				inserts.push(payload);
				return Promise.resolve({ error: null });
			}
		};
	});
	return {
		client: { from } as unknown as SupabaseClient<Database>,
		updates,
		inserts,
		versionUpserts
	};
}

function backupWith(record: Record<string, unknown>) {
	const now = '2026-10-02T08:00:00.000Z';
	return {
		version: '1.0',
		format: 'chiphre-backup',
		created_at: now,
		created_by: 'admin@test.com',
		metadata: {
			tables_included: ['exercises'],
			record_counts: {
				exercises: 1,
				exercise_templates: 0,
				exercise_favorites: 0,
				exercise_share_tokens: 0
			}
		},
		data: {
			exercises: [
				{
					id: EXERCISE_ID,
					slug: 'google-zz',
					title: 'Google ZZ',
					source: null,
					category: 'technique',
					tags: [],
					statement_md: 'Q ?',
					solution_md: 'R',
					grades: null,
					topic: null,
					distribution_mode: 'on_demand',
					variables: [],
					variations: VARIATIONS,
					shared: null,
					resources: null,
					generic_functions: null,
					created_at: now,
					updated_at: now,
					created_by: TEACHER_ID,
					...record
				}
			],
			exercise_templates: [],
			exercise_favorites: [],
			exercise_share_tokens: []
		}
	};
}

describe('restauration : search_indexed', () => {
	it('remplacer par une version privée décoche Google dans la même écriture', async () => {
		const { client, updates, versionUpserts } = restoreClient(true);
		const result = await restoreFromBackup(client, backupWith({ is_public: false }), {
			conflict_strategy: 'replace'
		});
		expect(result.errors).toEqual([]);
		expect(updates).toHaveLength(1);
		expect(updates[0]).toMatchObject({ is_public: false, search_indexed: false });
		// Sauvegarde antérieure aux versions : son contenu devient la version 1
		expect(versionUpserts[0]).toEqual([
			expect.objectContaining({ exercise_id: EXERCISE_ID, number: 1, variations: VARIATIONS })
		]);
	});

	it('une sauvegarde ancienne (sans la colonne) ne coche jamais Google', async () => {
		const { client, updates } = restoreClient(true);
		await restoreFromBackup(client, backupWith({ is_public: true }), {
			conflict_strategy: 'replace'
		});
		expect(updates[0]).toMatchObject({ is_public: true, search_indexed: false });
	});

	it('restaure la case quand elle est présente et cohérente', async () => {
		const { client, inserts } = restoreClient(false);
		await restoreFromBackup(client, backupWith({ is_public: true, search_indexed: true }), {});
		expect(inserts[0]).toMatchObject({ is_public: true, search_indexed: true });
	});

	it('une case incohérente (privé + Google) est restaurée à false', async () => {
		const { client, inserts } = restoreClient(false);
		await restoreFromBackup(client, backupWith({ is_public: false, search_indexed: true }), {});
		expect(inserts[0]).toMatchObject({ is_public: false, search_indexed: false });
	});
});

// ============================================================================
// Import JSON (professeur)
// ============================================================================

describe('import : search_indexed', () => {
	/**
	 * Le format d'échange ne porte ni `is_public` ni `search_indexed` : un
	 * fichier qui les contient ne doit rien afficher sur Google.
	 */
	const forgedFile = {
		version: '2.0',
		category: 'technique',
		tags: [],
		statement_md: 'Q ?',
		solution_md: 'R',
		title: 'Google ZZ',
		variations: VARIATIONS,
		is_public: true,
		search_indexed: true
	};

	function importClient(duplicate: boolean) {
		const query = {
			select: vi.fn().mockReturnThis(),
			eq: vi.fn().mockReturnThis(),
			order: vi.fn().mockReturnThis(),
			range: vi.fn(),
			insert: vi.fn().mockReturnThis(),
			update: vi.fn().mockReturnThis(),
			single: vi.fn()
		};
		// L'identité seule est lue sur `exercises` ; le contenu comparé vient de la dernière version
		query.range.mockResolvedValue({
			data: duplicate ? [{ id: EXERCISE_ID, title: 'Google ZZ' }] : [],
			error: null
		});
		const versions = versionsQuery();
		const base = versionsRpc();
		if (duplicate) {
			// Le remplacement ne lit que l'auteur ; l'écriture passe par `save_exercise_with_version`
			query.single.mockResolvedValueOnce({ data: { created_by: TEACHER_ID }, error: null });
		} else {
			query.single.mockResolvedValueOnce({ data: exerciseRow(), error: null });
		}
		const client = {
			from: vi.fn((table: string) => (table === 'exercise_versions' ? versions : query)),
			rpc: base.rpc
		};
		return { client: client as unknown as SupabaseClient<Database>, query, versions, ...base };
	}

	it('un nouvel exercice importé n’est jamais affiché sur Google', async () => {
		const { client, query } = importClient(false);
		const result = await importExerciseFromJSON(client, forgedFile, TEACHER_ID);
		expect(result.success).toBe(true);
		expect(query.insert).toHaveBeenCalledWith(expect.objectContaining({ search_indexed: false }));
		expect(query.insert).not.toHaveBeenCalledWith(expect.objectContaining({ is_public: true }));
	});

	it('remplacer un exercice ne touche ni à sa visibilité ni à Google', async () => {
		const { client, query, saveArgs, saveCount } = importClient(true);
		const newVariations = [{ label: 'default', statement_md: 'Autre Q ?', solution_md: 'Autre R' }];
		const result = await importExerciseFromJSON(
			client,
			{ ...forgedFile, variations: newVariations },
			TEACHER_ID,
			{ onDuplicate: 'replace' }
		);
		expect(result.success).toBe(true);
		expect(saveCount()).toBe(1);
		expect(query.update).not.toHaveBeenCalled();
		const payload = saveArgs()?.p_identity as Record<string, unknown>;
		expect(payload).not.toHaveProperty('is_public');
		expect(payload).not.toHaveProperty('search_indexed');
		// Le contenu remplacé part vers la version, pas dans l'identité
		expect(payload).not.toHaveProperty('variations');
		expect(saveArgs()?.p_content).toEqual(expect.objectContaining({ variations: newVariations }));
	});
});
