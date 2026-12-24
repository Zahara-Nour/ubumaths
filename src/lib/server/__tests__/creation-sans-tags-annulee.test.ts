/**
 * Créer une fiche, une construction ou une presque-évaluation quand l'enregistrement
 * des tags échoue (L252) : la ligne créée par la requête est supprimée, la réponse est
 * une erreur ; un nouvel essai ne laisse donc pas de doublon.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import { POST as createWorksheet } from '../../../routes/api/worksheets/+server';
import { POST as createConstruction } from '../../../routes/api/constructions/+server';
import { actions } from '../../../routes/(protected)/dashboard/teacher/presques-evaluations/+page.server';

// ============================================================================
// TYPES
// ============================================================================

interface Options {
	/** Lignes rendues par la suppression : `[]` = refus RLS silencieux */
	deletedRows?: { id: string }[];
	tagsFail?: boolean;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440001';
const ROW_ID = '550e8400-e29b-41d4-a716-446655440011';
const TAG_ID = '550e8400-e29b-41d4-a716-446655440021';

/** Une fiche telle que la base la rend ; les autres tables n'en lisent que l'id */
const ROW = {
	id: ROW_ID,
	title: 'zz',
	description: null,
	type: 'worksheet',
	config: {},
	translations: null,
	status: 'draft',
	version: 1,
	style_id: null,
	estimated_duration_minutes: null,
	total_points: null,
	grades: [],
	created_by: TEACHER_ID,
	school_id: null,
	archived_at: null,
	published_at: null,
	created_at: '2026-10-01T10:00:00Z',
	updated_at: '2026-10-01T10:00:00Z'
};

// ============================================================================
// MOCKS
// ============================================================================

vi.mock('#lib/server/middleware/auth.ts', () => {
	const teacher = async () => ({
		user: { id: TEACHER_ID },
		profile: { role: 'teacher', school_id: null }
	});
	return { requireAuth: teacher, requireRole: teacher, requireRoles: teacher };
});

let deletes: { table: string; filters: [string, unknown][] }[] = [];
let removedFiles: string[] = [];

/** Faux client : note les suppressions de lignes et de fichiers */
function fakeLocals({ deletedRows = [{ id: ROW_ID }], tagsFail = true }: Options = {}) {
	const supabase = {
		rpc: async () =>
			tagsFail
				? { data: null, error: { message: 'panne' } }
				: { data: [{ id: TAG_ID }], error: null },
		from: (table: string) => {
			let result: { data: unknown; error: null } = { data: null, error: null };
			const query = {
				insert: () => {
					result = { data: ROW, error: null };
					return query;
				},
				upsert: () => query,
				delete: () => {
					const call: (typeof deletes)[number] = { table, filters: [] };
					if (table !== 'resource_tags') deletes.push(call);
					result = { data: deletedRows, error: null };
					query.eq = (column: string, value: unknown) => {
						call.filters.push([column, value]);
						return query;
					};
					return query;
				},
				eq: (_column: string, _value: unknown) => query,
				select: () => query,
				single: async () => result,
				then: (onFulfilled: (value: typeof result) => unknown) =>
					Promise.resolve(result).then(onFulfilled)
			};
			return query;
		},
		storage: {
			from: () => ({
				upload: async () => ({ error: null }),
				remove: async (paths: string[]) => {
					removedFiles.push(...paths);
					return { data: paths.map((name) => ({ name })), error: null };
				}
			})
		}
	};
	return { supabase } as unknown as App.Locals;
}

function jsonRequest(body: unknown): Request {
	return new Request('http://localhost/api', { method: 'POST', body: JSON.stringify(body) });
}

function postWorksheet(options?: Options) {
	const request = jsonRequest({ title: 'zz', type: 'worksheet', tags: ['suites'] });
	return createWorksheet({ locals: fakeLocals(options), request } as never);
}

function postConstruction(options?: Options) {
	const request = jsonRequest({ title: 'zz', dsl_script: 'A = point(0, 0)', tags: ['suites'] });
	return createConstruction({ locals: fakeLocals(options), request } as never);
}

function uploadEvaluation(options?: Options) {
	const form = new FormData();
	form.set('file', new File(['%PDF-1.4'], 'zz.pdf', { type: 'application/pdf' }));
	form.set('title', 'zz');
	form.set('description', '');
	form.set('gradeLevels', JSON.stringify(['6']));
	form.set('tags', JSON.stringify(['suites']));
	const request = { formData: async () => form };
	return actions.upload({ locals: fakeLocals(options), request } as never);
}

// ============================================================================
// TESTS
// ============================================================================

beforeEach(() => {
	deletes = [];
	removedFiles = [];
});

describe('tags en échec à la création : la ligne créée est supprimée', () => {
	it('fiche → 500 qui le dit, fiche (et elle seule) supprimée', async () => {
		await expect(postWorksheet()).rejects.toMatchObject({
			status: 500,
			body: { message: expect.stringContaining('pas été créée') }
		});
		expect(deletes).toEqual([{ table: 'worksheets', filters: [['id', ROW_ID]] }]);
	});

	it('construction → 500 qui le dit, construction (et elle seule) supprimée', async () => {
		await expect(postConstruction()).rejects.toMatchObject({
			status: 500,
			body: { message: expect.stringContaining('pas été créée') }
		});
		expect(deletes).toEqual([{ table: 'constructions', filters: [['id', ROW_ID]] }]);
	});

	it('presque-évaluation → échec affiché dans la page, ligne et PDF supprimés', async () => {
		expect(await uploadEvaluation()).toMatchObject({
			status: 500,
			data: { action: 'upload', error: expect.stringContaining('pas été déposée') }
		});
		expect(deletes).toEqual([{ table: 'parody_evaluations', filters: [['id', ROW_ID]] }]);
		expect(removedFiles).toHaveLength(1);
	});

	it('presque-évaluation restée en base (suppression refusée en silence) → son PDF est gardé', async () => {
		expect(await uploadEvaluation({ deletedRows: [] })).toMatchObject({
			status: 500,
			data: { action: 'upload', error: expect.stringContaining('existe déjà') }
		});
		expect(removedFiles).toEqual([]);
	});

	it.each([
		['fiche', postWorksheet],
		['construction', postConstruction]
	])('%s restée en base → le message dit qu’elle existe déjà', async (_nom, post) => {
		await expect(post({ deletedRows: [] })).rejects.toMatchObject({
			status: 500,
			body: { message: expect.stringContaining('existe déjà') }
		});
	});
});

describe('tags enregistrés : rien n’est supprimé', () => {
	it('fiche et construction → 201, presque-évaluation → succès', async () => {
		expect((await postWorksheet({ tagsFail: false })).status).toBe(201);
		expect((await postConstruction({ tagsFail: false })).status).toBe(201);
		expect(await uploadEvaluation({ tagsFail: false })).toMatchObject({ success: true });
		expect(deletes).toEqual([]);
		expect(removedFiles).toEqual([]);
	});
});
