/**
 * Les trois routes d'historique mettent le nom du partenaire à l'affichage
 * ========================================================================
 *
 * La base ne garde que « un élève » : une route qui oublierait `withTradePartnerNames`
 * montrerait ce texte neutre. Le nom vient du client service, jamais de celui de l'élève.
 */
import { describe, it, expect, vi } from 'vitest';

const PARTNER = '11111111-1111-4111-8111-111111111111';
const STUDENT = '22222222-2222-4222-8222-222222222222';

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({
		from: () => ({
			select: () => ({
				in: async () => ({
					data: [{ id: PARTNER, firstname: 'Zoé', lastname: 'Fictive', full_name: null }],
					error: null
				})
			})
		})
	})
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: STUDENT } })),
	requireRoles: vi.fn(async () => ({ user: { id: 'prof' }, profile: { role: 'teacher' } }))
}));
vi.mock('#lib/server/middleware/student-access.ts', () => ({
	verifyTeacherStudentWithRole: vi.fn(async () => true)
}));

import { GET as studentJournal } from '../../../routes/api/rewards/journal/+server';
import { GET as teacherJournal } from '../../../routes/api/rewards/journal/[studentId]/+server';
import { GET as gidouillesHistory } from '../../../routes/api/student/gidouilles-activity/+server';

/** Client de la personne connectée : rend les lignes que sa RLS lui laisse. */
function sessionClient(rows: Record<string, unknown>[]) {
	const result = { data: rows, count: rows.length, error: null };
	// Une vraie promesse, qui porte les méthodes chaînées du client Supabase
	const query = Promise.resolve(result);
	for (const method of ['select', 'eq', 'order', 'gte', 'lte', 'range', 'limit']) {
		Object.assign(query, { [method]: () => query });
	}
	return { from: () => query };
}

const event = (path: string, rows: Record<string, unknown>[], params = {}) => ({
	url: new URL(`http://localhost${path}`),
	params,
	locals: { supabase: sessionClient(rows) }
});

const journalRows = [
	{
		id: '1',
		reward_type: 'vip_card',
		description: 'Carte reçue d’un élève (échange #ab12)',
		counterpart_id: PARTNER
	},
	{
		id: '2',
		reward_type: 'vip_card',
		description: 'Carte donnée à un élève (échange #ab12)',
		counterpart_id: null
	}
];
const shown = [
	'Carte reçue de Zoé Fictive (échange #ab12)',
	'Carte donnée à Élève supprimé (échange #ab12)'
];

describe('nom du partenaire d’un échange, par les routes', () => {
	it('journal de l’élève', async () => {
		const res = await studentJournal(event('/api/rewards/journal', journalRows) as never);
		const body = (await res.json()) as { events: { description: string }[] };
		expect(body.events.map((e) => e.description)).toEqual(shown);
	});

	it('journal lu par le prof', async () => {
		const res = await teacherJournal(
			event(`/api/rewards/journal/${STUDENT}`, journalRows, { studentId: STUDENT }) as never
		);
		const body = (await res.json()) as { events: { description: string }[] };
		expect(body.events.map((e) => e.description)).toEqual(shown);
	});

	it('historique des gidouilles', async () => {
		const rows = [
			{
				id: '1',
				delta: 3,
				reason: 'Reçu d’un élève (échange #ab12)',
				counterpart_id: PARTNER,
				creator: null
			}
		];
		const res = await gidouillesHistory(event('/api/student/gidouilles-activity', rows) as never);
		const body = (await res.json()) as { activity: { reason: string }[] };
		expect(body.activity[0].reason).toBe('Reçu de Zoé Fictive (échange #ab12)');
	});
});
