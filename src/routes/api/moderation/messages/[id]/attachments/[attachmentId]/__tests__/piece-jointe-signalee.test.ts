/**
 * GET /api/moderation/messages/[id]/attachments/[attachmentId] — garde de la route (L143)
 * =======================================================================================
 *
 * La route signe avec le client service : seul un prof ou un admin y passe. La garde
 * du signalement et du chemin vit dans `#lib/server/moderation-attachments.ts`
 * (prouvée de bout en bout par `tests/integration/signalement-pieces-jointes-chat.test.ts`).
 */
import { describe, it, expect, beforeEach, vi } from 'vitest';
import { GET } from '../+server';

// ============================================================================
// MOCKS
// ============================================================================

const lien = vi.hoisted(() => ({
	resultat: 'https://stockage.exemple.invalid/signe?token=zz' as string | null,
	appels: [] as Array<[string, string]>
}));

vi.mock('#lib/server/middleware/auth.ts', async (importActual) =>
	(await import('#tests/helpers/garde-auth-locals.ts')).gardeAuthDepuisLocals(importActual)
);

vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({}) }));

vi.mock('#lib/server/moderation-attachments.ts', () => ({
	getReportedAttachmentDownloadUrl: async (_client: unknown, messageId: string, id: string) => {
		lien.appels.push([messageId, id]);
		return lien.resultat;
	}
}));

// ============================================================================
// CONSTANTES
// ============================================================================

const MESSAGE = '550e8400-e29b-41d4-a716-446655440021';
const PIECE = '550e8400-e29b-41d4-a716-446655440031';

// ============================================================================
// HELPERS
// ============================================================================

async function appel(
	role: string | null,
	params = { id: MESSAGE, attachmentId: PIECE }
): Promise<Response> {
	const locals = role
		? { user: { id: '550e8400-e29b-41d4-a716-446655440001' }, profile: { role } }
		: { user: null };
	return GET({ params, locals } as unknown as Parameters<typeof GET>[0]);
}

async function statut(promesse: Promise<Response>): Promise<number> {
	try {
		return (await promesse).status;
	} catch (err) {
		return (err as { status: number }).status;
	}
}

beforeEach(() => {
	lien.resultat = 'https://stockage.exemple.invalid/signe?token=zz';
	lien.appels = [];
});

// ============================================================================
// TESTS
// ============================================================================

describe('pièce jointe du message signalé : garde de la route', () => {
	it('sans session : 401, rien n’est signé', async () => {
		expect(await statut(appel(null))).toBe(401);
		expect(lien.appels).toEqual([]);
	});

	it('élève : 403, rien n’est signé', async () => {
		expect(await statut(appel('student'))).toBe(403);
		expect(lien.appels).toEqual([]);
	});

	it('identifiant malformé : 400', async () => {
		expect(await statut(appel('teacher', { id: 'pas-un-uuid', attachmentId: PIECE }))).toBe(400);
		expect(await statut(appel('teacher', { id: MESSAGE, attachmentId: '../x' }))).toBe(400);
		expect(lien.appels).toEqual([]);
	});

	it('prof et admin : redirection vers le lien signé, sans cache ni Referer', async () => {
		for (const role of ['teacher', 'admin']) {
			const reponse = await appel(role);
			expect(reponse.status).toBe(303);
			expect(reponse.headers.get('location')).toContain('token=zz');
			expect(reponse.headers.get('cache-control')).toBe('private, no-store');
			expect(reponse.headers.get('referrer-policy')).toBe('no-referrer');
		}
		expect(lien.appels).toEqual([
			[MESSAGE, PIECE],
			[MESSAGE, PIECE]
		]);
	});

	it('message non signalé ou pièce jointe d’un autre message : 404', async () => {
		lien.resultat = null;
		expect(await statut(appel('teacher'))).toBe(404);
	});
});
