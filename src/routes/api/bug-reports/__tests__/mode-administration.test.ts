/**
 * Routes de signalement : le prof en mode administration a les droits de l'admin (écart L178)
 * ==========================================================================================
 *
 * Décision de David (2026-12-19) : comme la page de réglage des signalements
 * (`/api/bug-reports/config`, `requireAdmin`), toutes les routes de signalement
 * reconnaissent le prof en mode administration. Elles testaient le rôle du compte
 * CONNECTÉ (`profile.role === 'admin'`, toujours « teacher » pour le prof) : le prof
 * élevé ne voyait que ses propres rapports et recevait 403 ailleurs.
 *
 * La RLS de `bug_reports` réserve la lecture de tous les rapports, leur mise à jour
 * et leur suppression à `is_admin()` : en mode administration, la route DOIT passer
 * par le client admin (`locals.adminSupabase`), jamais par celui du prof (qui rendrait
 * zéro ligne, sans erreur). Le résolveur écrit est le compte admin.
 */
import { describe, it, expect, vi } from 'vitest';
import type { RequestEvent } from '@sveltejs/kit';
import { createFakeSupabase, type Call } from '#lib/server/__tests__/helpers/fake-supabase.ts';

vi.mock('#lib/server/bug-report-errors.ts', () => ({ attachReportErrors: vi.fn() }));
vi.mock('#lib/server/bug-report-export.ts', () => ({
	generateClaudeCodeExport: () => ({ markdown: '# rapport', filename: 'rapport.md' })
}));
vi.mock('#lib/server/bug-report-screenshots.ts', async (importActual) => ({
	...(await importActual<object>()),
	signBugReportScreenshot: vi.fn()
}));

import * as liste from '../+server';
import * as detail from '../[reportId]/+server';
import * as exporter from '../[reportId]/export/+server';
import * as lot from '../batch/+server';

// ============================================================================
// CONSTANTES
// ============================================================================

const PROF_ID = '550e8400-e29b-41d4-a716-446655440001';
const ADMIN_ID = '550e8400-e29b-41d4-a716-446655440002';
const ELEVE_ID = '550e8400-e29b-41d4-a716-446655440003';
const REPORT_ID = '33333333-3333-4333-8333-333333333333';

const RAPPORT = { id: REPORT_ID, user_id: ELEVE_ID, status: 'pending', screenshot_path: null };

type Handler = (event: RequestEvent) => Promise<Response>;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Client du prof : il ne doit pas servir quand le prof est en mode administration. */
function clientDuProfInterdit() {
	return {
		from: vi.fn(() => {
			throw new Error('client du prof utilisé en mode administration');
		})
	};
}

/** Client admin : rend le rapport aux lectures, une ligne aux écritures. */
function clientAdmin() {
	return createFakeSupabase((_table, calls: Call[]) => {
		if (calls.some((c) => c.method === 'delete')) return { data: [{ id: REPORT_ID }] };
		if (calls.some((c) => c.method === 'update')) return { data: [{ ...RAPPORT }] };
		return { data: calls.some((c) => c.method === 'range') ? [RAPPORT] : RAPPORT, count: 1 };
	});
}

function evenement(
	eleve: boolean,
	options: { adminClient?: unknown; profClient?: unknown; corps?: unknown; url?: string } = {}
): RequestEvent {
	const user = { id: PROF_ID };
	return {
		params: { reportId: REPORT_ID },
		request: new Request('http://localhost/x', {
			method: 'PATCH',
			body: JSON.stringify(options.corps ?? {})
		}),
		url: new URL(options.url ?? 'http://localhost/api/bug-reports'),
		locals: {
			user,
			profile: { id: PROF_ID, role: 'teacher' },
			safeGetSession: async () => ({ user }),
			supabase: options.profClient ?? clientDuProfInterdit(),
			adminElevation: eleve
				? { active: true, adminUserId: ADMIN_ID, expiresAt: Date.now() + 3600_000 }
				: null,
			adminSupabase: eleve ? options.adminClient : undefined
		}
	} as unknown as RequestEvent;
}

async function statut(promesse: Response | Promise<Response>): Promise<number> {
	try {
		return (await promesse).status;
	} catch (err) {
		return (err as { status?: number }).status ?? -1;
	}
}

/** Arguments du premier appel `method` parmi les requêtes enregistrées. */
function argumentsDe(queries: { calls: Call[] }[], method: string): unknown[] | undefined {
	return queries.flatMap((q) => q.calls).find((c) => c.method === method)?.args;
}

// ============================================================================
// TESTS
// ============================================================================

describe('routes de signalement réservées à l’admin : prof sans mode administration → 403', () => {
	const ROUTES: { nom: string; handler: Handler }[] = [
		{ nom: 'DELETE rapport', handler: detail.DELETE as unknown as Handler },
		{ nom: 'GET export', handler: exporter.GET as unknown as Handler },
		{ nom: 'PATCH lot', handler: lot.PATCH as unknown as Handler },
		{ nom: 'DELETE lot', handler: lot.DELETE as unknown as Handler }
	];

	it.each(ROUTES)('$nom', async ({ handler }) => {
		expect(await statut(handler(evenement(false)))).toBe(403);
	});
});

describe('prof en mode administration : droits de l’admin, client admin', () => {
	it('GET liste : tous les rapports, sans filtre sur l’auteur', async () => {
		const admin = clientAdmin();
		const res = await liste.GET(evenement(true, { adminClient: admin.client }) as never);

		expect(res.status).toBe(200);
		const calls = admin.queries.flatMap((q) => q.calls);
		expect(calls.some((c) => c.method === 'eq' && c.args[0] === 'user_id')).toBe(false);
	});

	it('GET détail : le rapport d’un élève', async () => {
		const admin = clientAdmin();
		expect(await statut(detail.GET(evenement(true, { adminClient: admin.client }) as never))).toBe(
			200
		);
	});

	it('PATCH : résolu par le compte admin', async () => {
		const admin = clientAdmin();
		const event = evenement(true, { adminClient: admin.client, corps: { status: 'resolved' } });

		expect(await statut(detail.PATCH(event as never))).toBe(200);
		expect(argumentsDe(admin.queries, 'update')?.[0]).toMatchObject({
			status: 'resolved',
			resolved_by: ADMIN_ID
		});
	});

	it('DELETE : supprimé avec le client admin', async () => {
		const admin = clientAdmin();
		expect(
			await statut(detail.DELETE(evenement(true, { adminClient: admin.client }) as never))
		).toBe(200);
		expect(argumentsDe(admin.queries, 'delete')).toBeDefined();
	});

	it('GET export : lu avec le client admin', async () => {
		const admin = clientAdmin();
		expect(
			await statut(exporter.GET(evenement(true, { adminClient: admin.client }) as never))
		).toBe(200);
	});

	it('PATCH lot : résolu par le compte admin', async () => {
		const admin = clientAdmin();
		const event = evenement(true, {
			adminClient: admin.client,
			corps: { reportIds: [REPORT_ID], status: 'resolved' }
		});

		const res = await lot.PATCH(event as never);
		expect(await res.json()).toMatchObject({ success: true, updated: 1 });
		expect(argumentsDe(admin.queries, 'update')?.[0]).toMatchObject({ resolved_by: ADMIN_ID });
	});

	it('DELETE lot : supprimé avec le client admin', async () => {
		const admin = clientAdmin();
		const event = evenement(true, { adminClient: admin.client, corps: { reportIds: [REPORT_ID] } });

		const res = await lot.DELETE(event as never);
		expect(await res.json()).toMatchObject({ success: true });
	});
});

describe('prof sans mode administration : ses propres rapports seulement', () => {
	it('GET liste : filtrée sur l’auteur, avec le client du prof', async () => {
		const prof = clientAdmin();
		const res = await liste.GET(evenement(false, { profClient: prof.client }) as never);

		expect(res.status).toBe(200);
		const calls = prof.queries.flatMap((q) => q.calls);
		expect(calls).toContainEqual({ method: 'eq', args: ['user_id', PROF_ID] });
	});

	it('GET détail : le rapport d’un élève → 403', async () => {
		const prof = clientAdmin();
		expect(await statut(detail.GET(evenement(false, { profClient: prof.client }) as never))).toBe(
			403
		);
	});
});
