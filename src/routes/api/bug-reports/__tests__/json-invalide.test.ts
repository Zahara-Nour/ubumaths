/**
 * Routes de signalement — corps qui n'est pas du JSON (écart L177)
 *
 * `await request.json()` sans garde levait une SyntaxError : la route répondait 500
 * au lieu de 400. Un corps illisible est une erreur de l'appelant, pas du serveur.
 */
import { describe, it, expect, vi } from 'vitest';

vi.mock('#lib/server/middleware/auth.ts', () => ({
	adminContext: () => null,
	requireAuth: vi.fn().mockResolvedValue({
		user: { id: 'eleve-json' },
		profile: { id: 'eleve-json', role: 'student' }
	})
}));
vi.mock('#lib/server/notifications.ts', () => ({
	notifyAdminsOfNewBugReport: vi.fn()
}));
vi.mock(
	'#lib/server/rateLimiter.ts',
	() => import('#lib/server/__tests__/helpers/fake-rate-limiter.ts')
);

import { POST } from '../+server';
import { PATCH } from '../[reportId]/+server';

const REPORT_ID = '33333333-3333-4333-8333-333333333333';
const CORPS_ILLISIBLE = '{pas du json';

async function statut(appel: () => Promise<unknown>): Promise<number> {
	try {
		const res = await appel();
		return (res as Response).status;
	} catch (e) {
		return (e as { status: number }).status;
	}
}

function requete(methode: string): Request {
	return new Request('http://localhost/api/bug-reports', {
		method: methode,
		body: CORPS_ILLISIBLE
	});
}

describe('Routes de signalement — corps illisible', () => {
	it('POST /api/bug-reports répond 400', async () => {
		const event = { locals: { supabase: {} }, request: requete('POST') };
		expect(await statut(() => POST(event as unknown as Parameters<typeof POST>[0]))).toBe(400);
	});

	it('PATCH /api/bug-reports/[reportId] répond 400 sans lire la base', async () => {
		const event = {
			params: { reportId: REPORT_ID },
			locals: { supabase: {} },
			request: requete('PATCH')
		};
		expect(await statut(() => PATCH(event as unknown as Parameters<typeof PATCH>[0]))).toBe(400);
	});
});
