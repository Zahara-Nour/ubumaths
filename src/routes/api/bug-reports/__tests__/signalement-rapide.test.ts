/**
 * POST /api/bug-reports — signalement en deux gestes (chantier `un-souci`).
 * ========================================================================
 *
 * Un choix suffit : le serveur compose le titre, masque les secrets de l'adresse, et ne
 * refuse jamais un signalement pour un contexte technique trop long ou mal formé.
 *
 * @module routes/api/bug-reports/signalement-rapide.test
 */

import { describe, it, expect, vi } from 'vitest';
import { createWriteVerdictSupabase } from '#tests/helpers/write-verdict-supabase.ts';

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: vi.fn().mockResolvedValue({
		user: { id: '550e8400-e29b-41d4-a716-446655440001' },
		profile: { id: '550e8400-e29b-41d4-a716-446655440001', role: 'student' }
	})
}));
vi.mock('#lib/server/notifications.ts', () => ({ notifyAdminsOfNewBugReport: vi.fn() }));
vi.mock(
	'#lib/server/rateLimiter.ts',
	() => import('#lib/server/__tests__/helpers/fake-rate-limiter.ts')
);

import { POST } from '../+server';

async function envoyer(body: Record<string, unknown>) {
	const { client, chains } = createWriteVerdictSupabase({
		bug_reports: { single: { data: { id: 'r1', title: 'x' }, error: null } }
	});
	const response = await POST({
		locals: { supabase: client },
		request: new Request('http://localhost/api/bug-reports', {
			method: 'POST',
			body: JSON.stringify(body)
		})
	} as never);
	expect(response.status).toBe(201);
	return (chains.bug_reports.insert as ReturnType<typeof vi.fn>).mock.calls[0][0] as {
		title: string;
		description: string;
		severity: string;
		page_url: string | null;
		session_context: Record<string, unknown>;
	};
}

describe('POST /api/bug-reports, signalement rapide', () => {
	it('un choix sans phrase suffit ; le titre dit le choix et la page', async () => {
		const row = await envoyer({ category: 'bug', pageTitle: 'Révisions' });
		expect(row).toMatchObject({
			title: 'Ça ne marche pas : Révisions',
			description: '',
			severity: 'medium'
		});
	});

	it('sans titre de page, le chemin le remplace', async () => {
		const row = await envoyer({
			category: 'content',
			pageUrl: 'https://chiph.re/automaths?serie=3'
		});
		expect(row.title).toBe('Erreur dans l’exercice : /automaths');
	});

	it('une phrase courte est gardée telle quelle', async () => {
		const row = await envoyer({ category: 'other', description: ' bug ' });
		expect(row.description).toBe('bug');
		expect(row.title).toBe('Autre');
	});

	it('titre de page très long : coupé à 200 caractères', async () => {
		const row = await envoyer({ category: 'bug', pageTitle: 'a'.repeat(300) });
		expect(row.title).toHaveLength(200);
	});

	it('les secrets de l’adresse sont masqués, le reste est gardé', async () => {
		const row = await envoyer({
			category: 'bug',
			pageUrl: 'https://chiph.re/auth/reset?token=abc123&onglet=2#access_token=zzz'
		});
		expect(row.page_url).toContain('onglet=2');
		expect(row.page_url).not.toMatch(/abc123|zzz/);
	});

	it('le jeton d’un lien personnel est masqué, dans les actions aussi', async () => {
		const row = await envoyer({
			category: 'bug',
			pageUrl: 'https://chiph.re/carnet/JETON-secret_1',
			sessionContext: {
				recentActions: [
					{ type: 'navigation', target: 'https://chiph.re/carnet/JETON-secret_1', timestamp: 't' }
				]
			}
		});
		expect(JSON.stringify(row)).not.toContain('JETON');
	});

	it('une adresse de plus de 500 caractères est coupée, pas refusée', async () => {
		const row = await envoyer({
			category: 'bug',
			pageUrl: `https://chiph.re/atelier?etat=${'a'.repeat(3000)}`
		});
		expect(row.page_url).toHaveLength(500);
	});

	it('un contexte mal formé est écarté, le signalement part', async () => {
		const row = await envoyer({
			category: 'bug',
			sessionContext: { recentActions: [{ type: 'inconnu' }] }
		});
		expect(row.session_context).not.toHaveProperty('recentActions');
	});

	it('la version du site et l’erreur affichée sont gardées', async () => {
		const row = await envoyer({
			category: 'bug',
			sessionContext: { appVersion: '1.2.3', pageStatus: 500 }
		});
		expect(row.session_context).toMatchObject({ appVersion: '1.2.3', pageStatus: 500 });
	});
});
