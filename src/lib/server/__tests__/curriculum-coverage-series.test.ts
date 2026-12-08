/**
 * Couverture d'une séance — série travaillée (outil 108).
 *
 * Revue de code du 2026-12-01 : une série porte au plus 50 modèles, mais une
 * séance peut noter plusieurs séries (jusqu'à 100 activités). PostgREST
 * plafonne une réponse à 1 000 lignes et coupe sans erreur, et une URL trop
 * longue est refusée : les lectures par identifiants se font par lots, et
 * chaque lot se lit par pages.
 */
import { describe, it, expect } from 'vitest';
import { reconcileCoverage } from '../curriculum-coverage';
import { createFakeSupabase, type Call, journalEntryPointsResponse } from './helpers/fake-supabase';

const ENTRY = 'entry-1';
const TEMPLATES = Array.from(
	{ length: 450 },
	(_, i) => `88888888-8888-4888-8888-${String(i).padStart(12, '0')}`
);
/** Neuf séries de 50 modèles (le maximum d'une série). */
const SERIES = Array.from({ length: 9 }, (_, i) => ({
	id: `77777777-7777-4777-8777-${String(i).padStart(12, '0')}`,
	items: TEMPLATES.slice(i * 50, i * 50 + 50).map((templateId) => ({
		templateId,
		quantity: 1,
		delay: 20
	}))
}));
/** Trois points par modèle : 1 350 liens, plus qu'une page de PostgREST. */
const TAGS = TEMPLATES.flatMap((t) =>
	[0, 1, 2].map((k) => ({
		template_id: t,
		point_id: `${t}-p${k}`,
		curriculum_points: { grade: '1_SPE' }
	}))
);

function argsOf(calls: Call[], method: string): unknown[] | undefined {
	return calls.find((c) => c.method === method)?.args;
}

/** Applique le filtre `in` puis la page `range` demandés, comme PostgREST (plafond 1 000). */
function page<T>(rows: T[], calls: Call[], key: (r: T) => string): { data: T[] } {
	const ids = argsOf(calls, 'in')?.[1] as string[];
	const kept = rows.filter((r) => ids.includes(key(r)));
	const range = argsOf(calls, 'range') as [number, number] | undefined;
	const [from, to] = range ?? [0, kept.length - 1];
	return { data: kept.slice(from, Math.min(to, from + 999) + 1) };
}

async function reconcile() {
	const fake = createFakeSupabase((table, calls) => {
		switch (table) {
			case 'journal_entry_activities':
				return {
					data: SERIES.map((x) => ({
						kind: 'series',
						exercise_id: null,
						question_template_id: null,
						evaluation_id: null,
						series_id: x.id
					}))
				};
			case 'class_journal_entries':
				return { data: { lesson_content: null, classes: { grade: '1_SPE' } } };
			case 'curriculum_point_automatismes':
			case 'journal_entry_homework':
			case 'journal_entry_points':
				return journalEntryPointsResponse(calls);
			case 'series':
				return { data: SERIES };
			case 'question_templates':
				return page(
					TEMPLATES.map((id) => ({ id })),
					calls,
					(r) => r.id
				);
			case 'question_template_points':
				return page(TAGS, calls, (r) => r.template_id);
			case 'curriculum_points': {
				const ids = argsOf(calls, 'in')?.[1] as string[];
				return { data: ids.map((id) => ({ id, archived_at: null })) };
			}
			default:
				throw new Error(`Table inattendue : ${table}`);
		}
	});
	await reconcileCoverage(fake.client as never, ENTRY);
	return fake;
}

describe('reconcileCoverage — séance de plusieurs séries', () => {
	it('retient les points de TOUS les modèles, au-delà d’une page de 1 000 liens', async () => {
		const fake = await reconcile();
		const upsert = fake
			.on('journal_entry_points')
			.flatMap((q) => q.calls)
			.find((c) => c.method === 'upsert');
		const rows = (upsert?.args[0] ?? []) as { point_id: string }[];
		expect(rows).toHaveLength(TAGS.length);
	});

	it('lit les modèles et leurs liens par lots de 200 identifiants au plus', async () => {
		const fake = await reconcile();
		for (const table of ['question_templates', 'question_template_points']) {
			const sizes = fake.on(table).map((q) => (argsOf(q.calls, 'in')?.[1] as string[]).length);
			expect(sizes.length).toBeGreaterThan(1);
			expect(Math.max(...sizes)).toBeLessThanOrEqual(200);
		}
	});
});
