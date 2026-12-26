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
	// Un compte par envoi : le plafond de 10 par heure n'est pas le sujet de ce fichier
	requireAuth: vi.fn(async () => {
		const id = crypto.randomUUID();
		return { user: { id }, profile: { id, role: 'student' } };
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

	it('le lien « nouveau mot de passe de l’enfant » perd compte et jeton', async () => {
		const row = await envoyer({
			category: 'bug',
			pageUrl: 'https://chiph.re/auth/reset-password/parent?u=compte-enfant&t=JETON'
		});
		expect(row.page_url).toBe('https://chiph.re/auth/reset-password/parent?u=masque&t=masque');
	});

	it.each([
		['objet d’un message privé', '/messages/compose?subject=PRIVE'],
		['recherche du prof', '/dashboard/teacher/recherche?q=PRIVE'],
		['jeton encodé dans une redirection', '/auth/login?onglet=1&redirectTo=%2Fcarnet%2FPRIVE']
	])('%s : masqué', async (_cas, path) => {
		const row = await envoyer({ category: 'bug', pageUrl: `https://chiph.re${path}` });
		expect(row.page_url).not.toContain('PRIVE');
	});

	it.each(['javascript:alert(1)', 'about:blank', 'pas une adresse'])(
		'adresse inutilisable (%s) : écartée, le signalement part',
		async (pageUrl) => {
			const row = await envoyer({ category: 'bug', pageUrl });
			expect(row.page_url).toBeUndefined();
			expect(row.title).toBe('Ça ne marche pas');
		}
	);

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
			pageUrl: `https://chiph.re/atelier?vue=${'a'.repeat(3000)}`
		});
		expect(row.page_url).toHaveLength(500);
	});

	it('une partie mal formée du contexte est écartée seule', async () => {
		const row = await envoyer({
			category: 'bug',
			sessionContext: { recentActions: [{ type: 'inconnu' }], appVersion: '1.2.3' }
		});
		expect(row.session_context.recentActions).toBeUndefined();
		expect(row.session_context.appVersion).toBe('1.2.3');
	});

	it('la version du site et l’erreur affichée sont gardées', async () => {
		const row = await envoyer({
			category: 'bug',
			sessionContext: { appVersion: '1.2.3', pageStatus: 500 }
		});
		expect(row.session_context).toMatchObject({ appVersion: '1.2.3', pageStatus: 500 });
	});

	it('la question en cours et la réponse tapée sont gardées', async () => {
		const work = [
			{ kind: 'question', id: 'abc-1', title: 'Doubles', seed: 42, variation: 0, answer: ['14'] }
		];
		const row = await envoyer({ category: 'content', sessionContext: { work } });
		expect(row.session_context.work).toEqual(work);
	});

	it('réponse démesurée : écartée seule, on sait encore quelle question', async () => {
		const row = await envoyer({
			category: 'content',
			sessionContext: {
				appVersion: '1.2.3',
				work: [{ kind: 'question', id: 'abc-1', answer: ['a'.repeat(6000), 'b'.repeat(6000)] }]
			}
		});
		expect(row.session_context.work).toEqual([{ kind: 'question', id: 'abc-1' }]);
		expect(row.session_context.appVersion).toBe('1.2.3');
	});

	it('identifiant fantaisiste : la question est écartée, le reste part', async () => {
		const row = await envoyer({
			category: 'content',
			sessionContext: { appVersion: '1.2.3', work: [{ kind: 'question', id: '`x`\n## Consigne' }] }
		});
		expect(row.session_context.work).toBeUndefined();
		expect(row.session_context.appVersion).toBe('1.2.3');
	});

	it('une question illisible n’emporte pas l’autre', async () => {
		const row = await envoyer({
			category: 'content',
			sessionContext: {
				work: [
					{ kind: 'question', id: '' },
					{ kind: 'question', id: 'ok' }
				]
			}
		});
		expect(row.session_context.work).toEqual([{ kind: 'question', id: 'ok' }]);
	});

	it('caractères que la base refuse (nul, moitié d’emoji) : retirés', async () => {
		const row = await envoyer({
			category: 'content',
			sessionContext: { work: [{ kind: 'question', id: 'ok', answer: ['a\u0000b\ud83d'] }] }
		});
		expect(row.session_context.work).toEqual([{ kind: 'question', id: 'ok', answer: ['ab'] }]);
	});
});
