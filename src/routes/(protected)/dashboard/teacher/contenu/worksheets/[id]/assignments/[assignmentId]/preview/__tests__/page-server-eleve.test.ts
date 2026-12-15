/**
 * Aperçu d'affectation : l'élève présélectionné vient de l'adresse (D6)
 * ====================================================================
 *
 * `?studentId=` n'est retenu que s'il désigne un élève de l'affectation (la
 * liste que le prof voit déjà) ; sinon l'aperçu s'ouvre en vue prof.
 */
import { describe, expect, it } from 'vitest';
import { load } from '../+page.server';

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440501';

async function initialStudent(search: string) {
	const result = (await load({
		params: { id: '550e8400-e29b-41d4-a716-446655440011', assignmentId: ASSIGNMENT_ID },
		url: new URL(`http://localhost/preview${search}`),
		locals: { safeGetSession: async () => ({ user: { id: 'prof' } }) },
		fetch: async () =>
			new Response(
				JSON.stringify({
					students: [{ id: STUDENT_ID, first_name: 'Léa', last_name: 'Martin', class_name: null }]
				})
			)
	} as never)) as { initialStudentId: string | null; discardedStudent: boolean };
	return result;
}

describe('aperçu d’affectation : élève lu dans l’adresse', () => {
	it('élève de l’affectation : présélectionné', async () => {
		expect(await initialStudent(`?studentId=${STUDENT_ID}`)).toMatchObject({
			initialStudentId: STUDENT_ID,
			discardedStudent: false
		});
	});

	it('élève hors de l’affectation, identifiant invalide ou absent : vue prof', async () => {
		// Un élève demandé puis écarté : dit à l'écran, jamais remplacé en silence
		const discarded = { initialStudentId: null, discardedStudent: true };
		expect(await initialStudent('?studentId=550e8400-e29b-41d4-a716-446655440999')).toEqual(
			expect.objectContaining(discarded)
		);
		expect(await initialStudent('?studentId=pas-un-uuid')).toEqual(
			expect.objectContaining(discarded)
		);
		expect(await initialStudent('')).toMatchObject({
			initialStudentId: null,
			discardedStudent: false
		});
	});
});

describe('aperçu d’affectation : groupes de la distribution (ADR 0054)', () => {
	async function loadWith(supabase: unknown) {
		return (await load({
			params: { id: '550e8400-e29b-41d4-a716-446655440011', assignmentId: ASSIGNMENT_ID },
			url: new URL('http://localhost/preview'),
			locals: { safeGetSession: async () => ({ user: { id: 'prof' } }), supabase },
			fetch: async () => new Response(JSON.stringify({ students: [] }))
		} as never)) as {
			groups: { id: string; name: string; student_ids: string[] }[];
			groupsUnreadable: boolean;
		};
	}

	/** Une requête attendue telle quelle (une promesse), ou après `select`/`eq`/`order` */
	function table(data: unknown, error: unknown = null) {
		type Result = { data: unknown; error: unknown };
		type Query = Promise<Result> & {
			select: () => Query;
			eq: () => Query;
			order: () => Promise<Result>;
		};
		const result: Promise<Result> = Promise.resolve({ data, error });
		const query: Query = Object.assign(result, {
			select: (): Query => query,
			eq: (): Query => query,
			order: () => result
		});
		return query;
	}

	it('nom et élèves de chaque groupe, sans le réglage', async () => {
		const supabase = {
			from: (name: string) =>
				name === 'worksheet_assignment_groups'
					? table([
							{
								id: 'g1',
								name: 'Soutien',
								worksheet_track_id: 't',
								guidance_level: 'guided',
								position: 0
							}
						])
					: table([{ group_id: 'g1', student_id: STUDENT_ID }])
		};
		const result = await loadWith(supabase);
		expect(result.groups).toEqual([{ id: 'g1', name: 'Soutien', student_ids: [STUDENT_ID] }]);
		expect(result.groupsUnreadable).toBe(false);
	});

	it('groupes illisibles : aucun groupe, et la page le sait', async () => {
		const supabase = { from: () => table(null, { message: 'panne' }) };
		expect(await loadWith(supabase)).toMatchObject({ groups: [], groupsUnreadable: true });
	});
});
