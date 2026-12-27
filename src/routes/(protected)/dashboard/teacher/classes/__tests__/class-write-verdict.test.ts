/**
 * Code d'inscription et ouverture des inscriptions : écritures vérifiées.
 * ======================================================================
 *
 * ⚠️ Une mise à jour refusée par la RLS (ou d'une classe inconnue) touche zéro
 * ligne sans erreur. Sans `.select()`, `newJoinCode` affichait un code qui
 * n'existait nulle part, et `toggleRegistration` un état qui n'avait pas changé.
 * « Nouveau code » remplace l'ancien « Régénérer » à un clic, avec une fenêtre de
 * confirmation (décision de David du 2026-12-08, chantier `lien-inscription-classe`).
 *
 * @module routes/teacher/classes/class-write-verdict.test
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createWriteVerdictSupabase } from '#tests/helpers/write-verdict-supabase.ts';

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440001';
const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';

function teacherLocals(client: unknown) {
	return {
		supabase: client,
		user: { id: TEACHER_ID },
		safeGetSession: vi.fn().mockResolvedValue({
			user: { id: TEACHER_ID },
			session: { access_token: 'token' }
		})
	};
}

function formRequest(fields: Record<string, string>): Request {
	const body = new FormData();
	for (const [k, v] of Object.entries(fields)) body.append(k, v);
	return new Request('http://localhost', { method: 'POST', body });
}

function createFake(classesRows: unknown[], isPrivateLessons = false) {
	return createWriteVerdictSupabase(
		{
			profiles: { single: { data: { id: TEACHER_ID, role: 'teacher' }, error: null } },
			classes: {
				awaited: { data: classesRows, error: null },
				single: { data: { school: { is_private_lessons: isPrivateLessons } }, error: null }
			}
		},
		{ data: 'NEWCODE1', error: null }
	);
}

function createClient(classesRows: unknown[]) {
	return createFake(classesRows).client;
}

describe('actions de classe : le serveur vérifie ce qu’il a écrit', () => {
	beforeEach(() => {
		vi.resetModules();
	});

	it('newJoinCode : zéro ligne modifiée n’est PAS un succès', async () => {
		const { actions } = await import('../+page.server');

		const result = await actions.newJoinCode({
			request: formRequest({ classId: CLASS_ID }),
			locals: teacherLocals(createClient([]))
		} as never);

		expect(result).toMatchObject({ status: 404 });
		expect(result).not.toHaveProperty('joinCode');
	});

	it('newJoinCode : une ligne modifiée rend le nouveau code', async () => {
		const { actions } = await import('../+page.server');

		const { client, chains } = createFake([{ id: CLASS_ID }]);

		const result = await actions.newJoinCode({
			request: formRequest({ classId: CLASS_ID }),
			locals: teacherLocals(client)
		} as never);

		expect(result).toMatchObject({ success: true, joinCode: 'NEWCODE1' });
		// Le code affiché est bien celui écrit, et sur la classe demandée
		expect(client.rpc).toHaveBeenCalledWith('generate_join_code');
		expect(chains.classes.update).toHaveBeenCalledWith({ join_code: 'NEWCODE1' });
		expect(chains.classes.eq).toHaveBeenCalledWith('id', CLASS_ID);
	});

	it('newJoinCode : classe qui n’est pas un UUID → 400, sans requête', async () => {
		const { actions } = await import('../+page.server');
		const client = createClient([{ id: CLASS_ID }]);

		const result = await actions.newJoinCode({
			request: formRequest({ classId: 'pas-un-uuid' }),
			locals: teacherLocals(client)
		} as never);

		expect(result).toMatchObject({ status: 400 });
		expect(client.rpc).not.toHaveBeenCalled();
	});

	it('l’ancienne action « Régénérer » à un clic n’existe plus', async () => {
		const { actions } = await import('../+page.server');

		expect(actions).not.toHaveProperty('regenerateJoinCode');
	});

	it('toggleRegistration : zéro ligne modifiée n’est PAS un succès', async () => {
		const { actions } = await import('../+page.server');

		const result = await actions.toggleRegistration({
			request: formRequest({ classId: CLASS_ID, open: 'true' }),
			locals: teacherLocals(createClient([]))
		} as never);

		expect(result).toMatchObject({ status: 404 });
		expect(result).not.toHaveProperty('success');
	});

	it('toggleRegistration : ouvrir une classe de cours particuliers → 409, rien d’écrit', async () => {
		const { actions } = await import('../+page.server');
		const { client, chains } = createFake([{ id: CLASS_ID }], true);

		const result = await actions.toggleRegistration({
			request: formRequest({ classId: CLASS_ID, open: 'true' }),
			locals: teacherLocals(client)
		} as never);

		expect(result).toMatchObject({ status: 409 });
		expect(chains.classes.update).not.toHaveBeenCalled();
	});

	it('toggleRegistration : une ligne modifiée est un succès', async () => {
		const { actions } = await import('../+page.server');

		const result = await actions.toggleRegistration({
			request: formRequest({ classId: CLASS_ID, open: 'false' }),
			locals: teacherLocals(createClient([{ id: CLASS_ID }]))
		} as never);

		expect(result).toMatchObject({ success: true });
	});
});
