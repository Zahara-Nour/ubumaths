/**
 * GET /api/teacher/classes/[classId]/class-game — bouton « Grand Prix » / « Czar »
 * du dashboard prof : garde de rôle, Zod sur l'adresse, erreurs sans détail de la base.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const requireRole = vi.fn();
const readClassGameLaunch = vi.fn();

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: (...args: unknown[]) => requireRole(...args)
}));
vi.mock('#lib/server/class-game/launch-context.ts', async (importOriginal) => {
	const original =
		await importOriginal<typeof import('#lib/server/class-game/launch-context.ts')>();
	return {
		...original,
		readClassGameLaunch: (...args: unknown[]) => readClassGameLaunch(...args)
	};
});

import { GET } from '../+server';
import { ClassGameLaunchError } from '#lib/server/class-game/launch-context.ts';

const CLASS_ID = '11111111-1111-4111-8111-111111111111';
const TEACHER = '22222222-2222-4222-8222-222222222222';
const SUPABASE = { fake: true };

function get(classId: string, query: string) {
	return GET({
		params: { classId },
		url: new URL(`http://localhost/api/teacher/classes/${classId}/class-game${query}`),
		locals: { supabase: SUPABASE }
	} as never);
}

beforeEach(() => {
	requireRole.mockReset();
	readClassGameLaunch.mockReset();
	requireRole.mockResolvedValue({ user: { id: TEACHER }, profile: { role: 'teacher' } });
});

describe('GET class-game', () => {
	it('réservé au prof : la garde commune est appelée avec « teacher »', async () => {
		requireRole.mockRejectedValue({ status: 403, body: { message: 'Accès refusé' } });
		await expect(get(CLASS_ID, '?game=grand_prix')).rejects.toMatchObject({ status: 403 });
		expect(requireRole).toHaveBeenCalledWith(expect.anything(), 'teacher');
		expect(readClassGameLaunch).not.toHaveBeenCalled();
	});

	it('classe qui n’est pas un UUID : 400', async () => {
		const response = await get('pas-un-uuid', '?game=grand_prix');
		expect(response.status).toBe(400);
		expect(readClassGameLaunch).not.toHaveBeenCalled();
	});

	it('jeu absent ou inconnu : 400', async () => {
		for (const query of ['', '?game=bingo']) {
			const response = await get(CLASS_ID, query);
			expect(response.status).toBe(400);
		}
		expect(readClassGameLaunch).not.toHaveBeenCalled();
	});

	it('rend la partie ouverte et les séries, lues pour le prof de la session', async () => {
		const context = { openGame: null, series: [{ id: 'a', title: 'Fractions' }] };
		readClassGameLaunch.mockResolvedValue(context);
		const response = await get(CLASS_ID, '?game=czar');
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual(context);
		expect(readClassGameLaunch).toHaveBeenCalledWith(SUPABASE, TEACHER, CLASS_ID, 'czar');
	});

	it('classe d’un autre prof : 404', async () => {
		readClassGameLaunch.mockRejectedValue(new ClassGameLaunchError(404, 'Classe introuvable'));
		const response = await get(CLASS_ID, '?game=grand_prix');
		expect(response.status).toBe(404);
		expect(await response.json()).toEqual({ error: 'Classe introuvable' });
	});

	it('panne de lecture : 500 avec le message prévu, rien de la base', async () => {
		readClassGameLaunch.mockRejectedValue(
			new ClassGameLaunchError(500, 'Lecture impossible, réessayer dans un instant')
		);
		const response = await get(CLASS_ID, '?game=grand_prix');
		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({
			error: 'Lecture impossible, réessayer dans un instant'
		});
	});
});
