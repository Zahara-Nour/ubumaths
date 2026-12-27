/**
 * Paquet de révision CALCULÉ d'un chapitre (questions de cours, étape 3)
 * =====================================================================
 *
 * Comportements validés par David (2026-10-03) : N2 (questions PUBLIÉES des
 * modèles des séries publiées), N3 (dues + au plus 10 nouvelles), N6 (union
 * sans doublon), L2 (brouillon exclu), L4 (modèle retiré ignoré).
 *
 * Le calcul est pur ; la lecture passe par un faux client qui enregistre les
 * filtres : la RLS fait le gros du tri, mais le code ne doit pas s'y reposer en
 * silence (chapitre visible, rattachement publié, modèle publié).
 */
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { SeriesItem } from '#lib/validation/series.ts';
import {
	CHAPTER_SESSION_NEW_LIMIT,
	MAX_DECK_TEMPLATES,
	loadChapterDecks,
	loadDeckStats,
	resolveDeckTemplateIds,
	selectChapterSession,
	summarizeChapterDecks,
	type DeckTemplateRow
} from '../chapter-deck';
import { IN_CHUNK_SIZE } from '#lib/server/utils/chunked-in.ts';

// Types
type Call = { table: string; method: string; args: unknown[] };

// Constantes
const NOW = new Date('2026-10-03T10:00:00Z');
const PAST = '2026-10-02T10:00:00Z';
const FUTURE = '2026-10-05T10:00:00Z';

const A1 = '00000000-0000-4000-8000-0000000000a1';
const A2 = '00000000-0000-4000-8000-0000000000a2';
const A3 = '00000000-0000-4000-8000-0000000000a3';
const B1 = '00000000-0000-4000-8000-0000000000b1';
const X1 = '00000000-0000-4000-8000-0000000000c1';
/** Modèle qui n'existe pas (retiré, ou jamais publié) */
const VIDE = '00000000-0000-4000-8000-0000000000ff';

// Functions
function item(templateId: string, quantity = 3): SeriesItem {
	return { templateId, quantity, delay: 20 };
}

function template(id: string, status: string = 'published'): DeckTemplateRow {
	return { id, status };
}

/** Identifiant de modèle fictif n° `i`. */
function uuid(i: number): string {
	return `00000000-0000-4000-8000-${String(i).padStart(12, '0')}`;
}

/**
 * Faux client : rend les lignes de chaque table et enregistre chaque appel.
 * Un `.in(colonne, liste)` filtre les lignes rendues, comme PostgREST : une
 * lecture par lots rend chaque ligne une fois, pas une fois par lot.
 */
function fakeClient(tables: Record<string, unknown[]>, calls: Call[]) {
	return {
		from(table: string) {
			const builder: Record<string, unknown> = {};
			const inFilters: [string, unknown[]][] = [];
			for (const method of ['select', 'eq', 'in', 'not', 'lte', 'order', 'is', 'or', 'limit']) {
				builder[method] = (...args: unknown[]) => {
					calls.push({ table, method, args });
					if (method === 'in') inFilters.push([args[0] as string, args[1] as unknown[]]);
					return builder;
				};
			}
			builder.then = (resolve: (value: unknown) => unknown) => {
				const rows = (tables[table] ?? []).filter((row) =>
					inFilters.every(([column, values]) =>
						values.includes((row as Record<string, unknown>)[column])
					)
				);
				return resolve({ data: rows, error: null });
			};
			return builder;
		}
	} as unknown as SupabaseClient<Database>;
}

describe('resolveDeckTemplateIds — contenu du paquet', () => {
	const templates = [template(A1), template(A2), template(A3, 'draft'), template(B1), template(X1)];

	it('N2 : les modèles publiés de la série, pas la quantité de la série', () => {
		expect(resolveDeckTemplateIds([[item(A1, 1), item(A2, 1)]], templates)).toEqual([A1, A2]);
	});

	it('L2 : un modèle repassé en brouillon sort du paquet', () => {
		expect(resolveDeckTemplateIds([[item(A1), item(A3)]], templates)).not.toContain(A3);
	});

	it('N6 : plusieurs séries → union sans doublon', () => {
		const ids = resolveDeckTemplateIds(
			[[item(A1), item(B1)], [item(B1)], [item(A1), item(A2)]],
			templates
		);
		expect(ids).toEqual([A1, B1, A2]);
	});

	it('L4 : un modèle absent des modèles publiés lus est ignoré', () => {
		expect(resolveDeckTemplateIds([[item(VIDE), item(B1)]], templates)).toEqual([B1]);
	});

	it('L4 : aucune question → paquet vide', () => {
		expect(resolveDeckTemplateIds([[item(VIDE)]], templates)).toEqual([]);
		expect(resolveDeckTemplateIds([], templates)).toEqual([]);
	});
});

describe('selectChapterSession — séance du jour', () => {
	it('N3 : les dues (échéance passée), puis les nouvelles jamais vues', () => {
		const session = selectChapterSession(
			['a', 'b', 'c', 'd'],
			[
				{ card_reference_id: 'a', next_review: FUTURE },
				{ card_reference_id: 'b', next_review: PAST }
			],
			NOW
		);
		expect(session).toEqual({ due: ['b'], fresh: ['c', 'd'] });
	});

	it('N3 : au plus 10 nouvelles', () => {
		const ids = Array.from({ length: 15 }, (_, i) => `n${i}`);
		const session = selectChapterSession(ids, [], NOW);
		expect(CHAPTER_SESSION_NEW_LIMIT).toBe(10);
		expect(session.fresh).toEqual(ids.slice(0, 10));
		expect(session.due).toEqual([]);
	});

	it('N3 : toutes les dues, même au-delà de 10, les plus en retard d’abord', () => {
		const ids = Array.from({ length: 12 }, (_, i) => `d${i}`);
		const stats = ids.map((id, i) => ({
			card_reference_id: id,
			next_review: new Date(NOW.getTime() - (i + 1) * 60_000).toISOString()
		}));
		const session = selectChapterSession(ids, stats, NOW);
		expect(session.due).toHaveLength(12);
		expect(session.due[0]).toBe('d11');
	});

	it('une fiche d’un modèle HORS du paquet ne compte pas (mémoire partagée avec le Programme)', () => {
		const session = selectChapterSession(
			['a'],
			[{ card_reference_id: 'z', next_review: PAST }],
			NOW
		);
		expect(session).toEqual({ due: [], fresh: ['a'] });
	});

	it('L3 : rien de dû ni de nouveau → séance vide', () => {
		const session = selectChapterSession(
			['a'],
			[{ card_reference_id: 'a', next_review: FUTURE }],
			NOW
		);
		expect(session).toEqual({ due: [], fresh: [] });
	});
});

describe('loadChapterDecks — lecture aux droits de l’élève', () => {
	const series = [
		{ id: 's1', items: [item(A1)] },
		{ id: 's2', items: [item(B1)] }
	];

	function decor() {
		return {
			class_chapters: [
				{ id: 'c1', title: 'Fonctions' },
				{ id: 'c2', title: 'Sans série' }
			],
			chapter_series: [
				{ chapter_id: 'c1', series_id: 's1' },
				{ chapter_id: 'c1', series_id: 's2' }
			],
			series,
			question_templates: [template(A1), template(B1), template(A3, 'draft')]
		};
	}

	it('N2/N6 : un paquet par chapitre visible, union des séries, brouillon exclu', async () => {
		const calls: Call[] = [];
		const decks = await loadChapterDecks(fakeClient(decor(), calls), { now: NOW });
		expect(decks).toEqual([
			{ chapterId: 'c1', title: 'Fonctions', seriesCount: 2, templateIds: [A1, B1] },
			{ chapterId: 'c2', title: 'Sans série', seriesCount: 0, templateIds: [] }
		]);
	});

	it('ne compte que les chapitres VISIBLES, les rattachements PUBLIÉS et les modèles PUBLIÉS', async () => {
		const calls: Call[] = [];
		await loadChapterDecks(fakeClient(decor(), calls), { now: NOW });
		const has = (table: string, method: string, args: unknown[]) =>
			calls.some(
				(c) =>
					c.table === table &&
					c.method === method &&
					JSON.stringify(c.args) === JSON.stringify(args)
			);
		expect(has('class_chapters', 'eq', ['is_visible', true])).toBe(true);
		expect(has('chapter_series', 'not', ['published_at', 'is', null])).toBe(true);
		expect(has('chapter_series', 'lte', ['published_at', NOW.toISOString()])).toBe(true);
		expect(has('question_templates', 'eq', ['status', 'published'])).toBe(true);
	});

	it('objectifs publiés : leurs modèles « m’entraîner » et « me tester » après ceux des séries', async () => {
		const calls: Call[] = [];
		const tables = {
			...decor(),
			question_templates: [template(A1), template(A2), template(B1), template(X1)],
			chapter_checklist_items: [
				{ chapter_id: 'c1', practice_template_ids: [X1, A1], test_template_ids: [A2, A3] },
				{ chapter_id: 'c2', practice_template_ids: [], test_template_ids: [X1] }
			]
		};
		const decks = await loadChapterDecks(fakeClient(tables, calls), { now: NOW });
		expect(decks[0].templateIds).toEqual([A1, B1, X1, A2]);
		expect(decks[1]).toMatchObject({ seriesCount: 0, templateIds: [X1] });
		const filters = calls.filter((c) => c.table === 'chapter_checklist_items');
		expect(filters).toContainEqual({
			table: 'chapter_checklist_items',
			method: 'not',
			args: ['published_at', 'is', null]
		});
		expect(filters).toContainEqual({
			table: 'chapter_checklist_items',
			method: 'lte',
			args: ['published_at', NOW.toISOString()]
		});
	});

	it('un chapitre sans série mais avec des objectifs a son entrée ; sans rien, non', async () => {
		const tables = {
			class_chapters: [
				{ id: 'c1', title: 'Fonctions' },
				{ id: 'c2', title: 'Vide' }
			],
			question_templates: [template(X1)],
			chapter_checklist_items: [
				{ chapter_id: 'c1', practice_template_ids: [], test_template_ids: [X1] },
				{ chapter_id: 'c2', practice_template_ids: [], test_template_ids: [] }
			]
		};
		const decks = await summarizeChapterDecks(fakeClient(tables, []), 'u1', { now: NOW });
		expect(decks).toEqual([{ chapterId: 'c1', title: 'Fonctions', deckSize: 1, toReview: 1 }]);
	});

	it('un seul chapitre demandé : filtre par identifiant', async () => {
		const calls: Call[] = [];
		await loadChapterDecks(fakeClient(decor(), calls), { now: NOW, chapterId: 'c1' });
		expect(
			calls.some((c) => c.table === 'class_chapters' && c.method === 'eq' && c.args[0] === 'id')
		).toBe(true);
	});

	it('une série à la composition illisible est ignorée, pas fatale', async () => {
		const tables = { ...decor(), series: [{ id: 's1', items: 'abîmé' }, series[1]] };
		const decks = await loadChapterDecks(fakeClient(tables, []), { now: NOW });
		expect(decks[0].templateIds).toEqual([B1]);
	});

	it('aucun chapitre visible → aucune autre lecture', async () => {
		const calls: Call[] = [];
		const decks = await loadChapterDecks(fakeClient({ class_chapters: [] }, calls), { now: NOW });
		expect(decks).toEqual([]);
		expect(calls.every((c) => c.table === 'class_chapters')).toBe(true);
	});
});

describe('loadChapterDecks — filtre et plafond', () => {
	const decor = (templates: unknown[], items = [item(A1)]) => ({
		class_chapters: [{ id: 'c1', title: 'Fonctions' }],
		chapter_series: [{ chapter_id: 'c1', series_id: 's1' }],
		series: [{ id: 's1', items: items }],
		question_templates: templates
	});

	/** Un chapitre dont les séries (10 modèles chacune) portent tous ces modèles publiés. */
	function bigDecor(ids: string[]) {
		const series = [];
		for (let i = 0; i < ids.length; i += 10) {
			series.push({ id: `s${i}`, items: ids.slice(i, i + 10).map((id) => item(id)) });
		}
		return {
			class_chapters: [{ id: 'c1', title: 'Fonctions' }],
			chapter_series: series.map((s) => ({ chapter_id: 'c1', series_id: s.id })),
			series,
			question_templates: ids.map((id) => template(id))
		};
	}

	it('lit les modèles par leurs identifiants (in), sans filtre de catégorie', async () => {
		const calls: Call[] = [];
		await loadChapterDecks(fakeClient(decor([template(A1)], [item(A1), item(B1)]), calls), {
			now: NOW
		});
		const templateCalls = calls.filter((c) => c.table === 'question_templates');
		expect(templateCalls.find((c) => c.method === 'in')?.args).toEqual(['id', [A1, B1]]);
		expect(templateCalls.some((c) => c.method === 'or')).toBe(false);
	});

	it('aucun modèle dans les séries : les modèles ne sont pas lus', async () => {
		const calls: Call[] = [];
		await loadChapterDecks(fakeClient(decor([], []), calls), { now: NOW });
		expect(calls.some((c) => c.table === 'question_templates')).toBe(false);
	});

	it('plafond atteint → erreur explicite, jamais une troncature silencieuse', async () => {
		const ids = Array.from({ length: MAX_DECK_TEMPLATES }, (_, i) => uuid(i));
		await expect(loadChapterDecks(fakeClient(bigDecor(ids), []), { now: NOW })).rejects.toThrow(
			/plafond/
		);
	});

	it('le plafond vaut par chapitre : beaucoup de chapitres ne ferment pas les révisions', async () => {
		const ids = Array.from({ length: MAX_DECK_TEMPLATES + 200 }, (_, i) => uuid(i));
		const half = ids.length / 2;
		const tables = {
			class_chapters: [
				{ id: 'c1', title: 'Fonctions' },
				{ id: 'c2', title: 'Suites' }
			],
			question_templates: ids.map((id) => template(id)),
			chapter_checklist_items: [
				{ chapter_id: 'c1', practice_template_ids: ids.slice(0, half), test_template_ids: [] },
				{ chapter_id: 'c2', practice_template_ids: [], test_template_ids: ids.slice(half) }
			]
		};
		const decks = await loadChapterDecks(fakeClient(tables, []), { now: NOW });
		expect(decks.map((d) => d.templateIds.length)).toEqual([half, half]);
	});

	// V296 : 339 modèles en un seul .in() → « URI too long », page vide
	it('V296 : beaucoup de modèles → lus par lots courts, aucun perdu ni doublé', async () => {
		const ids = Array.from({ length: 339 }, (_, i) => uuid(i));
		const calls: Call[] = [];
		const decks = await loadChapterDecks(fakeClient(bigDecor(ids), calls), { now: NOW });

		const inCalls = calls.filter((c) => c.table === 'question_templates' && c.method === 'in');
		expect(inCalls.length).toBeGreaterThan(1);
		for (const c of inCalls)
			expect((c.args[1] as string[]).length).toBeLessThanOrEqual(IN_CHUNK_SIZE);
		expect(decks[0].templateIds).toEqual(ids);
	});
});

describe('loadDeckStats — fiches de mémoire de l’élève', () => {
	// V296 : même .in() sur tous les modèles du paquet
	it('V296 : beaucoup de modèles → lus par lots courts, aucune fiche perdue ni doublée', async () => {
		const ids = Array.from({ length: 339 }, (_, i) => uuid(i));
		const rows = ids.map((id) => ({ card_reference_id: id, next_review: PAST }));
		const calls: Call[] = [];
		const stats = await loadDeckStats(fakeClient({ srs_card_stats: rows }, calls), 'u1', ids);

		const inCalls = calls.filter((c) => c.table === 'srs_card_stats' && c.method === 'in');
		expect(inCalls.length).toBeGreaterThan(1);
		for (const c of inCalls)
			expect((c.args[1] as string[]).length).toBeLessThanOrEqual(IN_CHUNK_SIZE);
		expect(stats.map((s) => s.card_reference_id)).toEqual(ids);
	});

	it('aucun modèle → aucune lecture', async () => {
		const calls: Call[] = [];
		expect(await loadDeckStats(fakeClient({}, calls), 'u1', [])).toEqual([]);
		expect(calls).toEqual([]);
	});
});
