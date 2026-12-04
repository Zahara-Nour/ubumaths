/**
 * Lien élève vers un exercice de fiche — la distribution dont la copie le contient (ADR 0050, B10)
 * ===============================================================================================
 *
 * Deux distributions de la même version peuvent viser deux déclinaisons : la ligne réservée
 * aux « Autonomes » n'est pas sur la copie « Soutien ». Le lien mène à la distribution la plus
 * récente dont la copie contient la ligne, jamais à une autre ; aucune → 404.
 */

import { describe, it, expect, vi } from 'vitest';

// ============================================================================
// MOCKS
// ============================================================================

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '550e8400-e29b-41d4-a716-446655440021' } })
}));

// ============================================================================
// FIXTURES
// ============================================================================

const LINE_ID = '550e8400-e29b-41d4-a716-446655440031';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const VERSION_ID = '550e8400-e29b-41d4-a716-446655440012';
/** Distributions de la version, la plus récente d'abord (ordre rendu par la base) */
const SOUTIEN = '550e8400-e29b-41d4-a716-446655440041';
const AUTONOMES = '550e8400-e29b-41d4-a716-446655440042';

interface Scenario {
	/** Distributions rendues par la base (RLS élève), dans l'ordre */
	candidates: string[];
	/** Distributions dont la copie contient la ligne */
	copiesWithLine: string[];
}

function supabase({ candidates, copiesWithLine }: Scenario) {
	const rpcArgs: Array<Record<string, unknown>> = [];
	const chain = (response: unknown) => {
		const query: Record<string, unknown> = {};
		for (const method of ['select', 'eq', 'order', 'limit']) query[method] = () => query;
		query.maybeSingle = () => Promise.resolve(response);
		// oxlint-disable-next-line unicorn/no-thenable
		query.then = (resolve: (value: unknown) => unknown) => Promise.resolve(response).then(resolve);
		return query;
	};
	const client = {
		from: (table: string) =>
			table === 'worksheet_exercises'
				? chain({
						data: { worksheet_id: WORKSHEET_ID, worksheet_version_id: VERSION_ID },
						error: null
					})
				: chain({ data: candidates.map((id) => ({ id })), error: null }),
		rpc: (name: string, args: Record<string, unknown>) => {
			rpcArgs.push(args);
			if (name !== 'student_can_report_worksheet_line') {
				return Promise.resolve({ data: null, error: { message: `rpc : ${name}` } });
			}
			return Promise.resolve({
				data: copiesWithLine.includes(String(args.p_assignment_id)),
				error: null
			});
		}
	};
	return { client, rpcArgs };
}

async function follow(scenario: Scenario): Promise<{ status: number; location?: string }> {
	const { load } = await import('../+page.server');
	const { client } = supabase(scenario);
	try {
		await load({ params: { id: LINE_ID }, locals: { supabase: client } } as never);
	} catch (thrown) {
		const t = thrown as { status: number; location?: string };
		return { status: t.status, location: t.location };
	}
	throw new Error('ni redirection ni erreur');
}

// ============================================================================
// TESTS
// ============================================================================

describe('lien élève vers un exercice de fiche : déclinaisons', () => {
	it('saute la distribution dont la copie ne contient pas la ligne', async () => {
		const result = await follow({ candidates: [SOUTIEN, AUTONOMES], copiesWithLine: [AUTONOMES] });
		expect(result).toEqual({
			status: 303,
			location: `/dashboard/student/worksheets/${AUTONOMES}`
		});
	});

	it('plusieurs copies contiennent la ligne : la plus récente', async () => {
		const result = await follow({
			candidates: [SOUTIEN, AUTONOMES],
			copiesWithLine: [SOUTIEN, AUTONOMES]
		});
		expect(result.location).toBe(`/dashboard/student/worksheets/${SOUTIEN}`);
	});

	it('aucune copie ne contient la ligne : 404, pas une copie qui ne la montre pas', async () => {
		const result = await follow({ candidates: [SOUTIEN], copiesWithLine: [] });
		expect(result.status).toBe(404);
	});

	it('demande à la base pour la ligne visée, distribution par distribution', async () => {
		const { load } = await import('../+page.server');
		const { client, rpcArgs } = supabase({
			candidates: [SOUTIEN, AUTONOMES],
			copiesWithLine: [AUTONOMES]
		});
		await Promise.resolve(
			load({ params: { id: LINE_ID }, locals: { supabase: client } } as never)
		).catch(() => undefined);
		expect(rpcArgs).toEqual([
			{ p_assignment_id: SOUTIEN, p_line_id: LINE_ID },
			{ p_assignment_id: AUTONOMES, p_line_id: LINE_ID }
		]);
	});
});
