/**
 * Suggestions du sélecteur `[[` d'une séance — comportements validés par David
 * (phase 0, 2026-12-08) : avant toute frappe, l'éditeur propose le contenu des
 * chapitres cités et les ressources citées récemment.
 */
import { describe, it, expect } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';
import {
	buildChapterSuggestions,
	loadJournalResourceSuggestions
} from '#lib/server/journal-resource-suggestions.ts';
import { recentReferences, citedChapterIds } from '#lib/resources/suggestions.ts';

const CLASS_ID = '11111111-1111-4111-8111-111111111111';
const CH_DERIVEES = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
const CH_SUITES = 'bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb';
const FICHE = 'cccccccc-cccc-4ccc-8ccc-cccccccccccc';
const EXO = 'dddddddd-dddd-4ddd-8ddd-dddddddddddd';
const EXO_2 = 'eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee';

describe('références récentes', () => {
	it('la séance la plus récente d’abord, sans doublon', () => {
		const recent = recentReferences([
			`Fiche [[worksheet:${FICHE}|Dérivées]] et [[exercise:${EXO}|Tangente]]`,
			`Revoir [[exercise:${EXO}|Tangente]] puis [[exercise:${EXO_2}|Sens de variation]]`
		]);

		expect(recent.map((r) => r.id)).toEqual([FICHE, EXO, EXO_2]);
	});

	it('une fiche citée avec deux sélections reste deux références', () => {
		const recent = recentReferences([
			`[[worksheet:${FICHE}#3|Dérivées — exercice 3]]`,
			`[[worksheet:${FICHE}#5-7|Dérivées — exercices 5 à 7]]`
		]);

		expect(recent.map((r) => r.selection)).toEqual(['3', '5-7']);
	});

	it('s’arrête au plafond', () => {
		const contents = [EXO, EXO_2, FICHE].map((id) => `[[exercise:${id}|X]]`);
		expect(recentReferences(contents, 2)).toHaveLength(2);
	});

	it('séances vides ou sans référence : aucune suggestion', () => {
		expect(recentReferences([null, '', 'Cours sur les dérivées.'])).toEqual([]);
	});
});

describe('chapitres cités dans le texte', () => {
	it('dans l’ordre du texte, les autres types ignorés', () => {
		const text = `[[chapter:${CH_SUITES}|Suites]] puis [[exercise:${EXO}|X]] et [[chapter:${CH_DERIVEES}|Dérivées]]`;
		expect(citedChapterIds(text)).toEqual([CH_SUITES, CH_DERIVEES]);
	});
});

describe('contenu des chapitres', () => {
	it('range fiches puis exercices sous leur chapitre', () => {
		const chapters = buildChapterSuggestions(
			[
				{ id: CH_DERIVEES, title: 'Dérivées' },
				{ id: CH_SUITES, title: 'Suites' }
			],
			[{ chapter_id: CH_DERIVEES, exercise_id: EXO, exercise: { title: 'Tangente', slug: null } }],
			[{ chapter_id: CH_DERIVEES, worksheet_id: FICHE, worksheet: { title: 'Fiche dérivées' } }]
		);

		expect(chapters[0].items).toEqual([
			{ kind: 'worksheet', id: FICHE, title: 'Fiche dérivées', subtitle: null },
			{ kind: 'exercise', id: EXO, title: 'Tangente', subtitle: null }
		]);
		// Un chapitre sans contenu reste listé : on peut le citer.
		expect(chapters[1]).toEqual({ chapterId: CH_SUITES, title: 'Suites', items: [] });
	});

	it('les séries du chapitre suivent fiches et exercices', () => {
		const SERIE = 'ffffffff-ffff-4fff-8fff-ffffffffffff';
		const [chapter] = buildChapterSuggestions(
			[{ id: CH_DERIVEES, title: 'Dérivées' }],
			[{ chapter_id: CH_DERIVEES, exercise_id: EXO, exercise: { title: 'Tangente', slug: null } }],
			[{ chapter_id: CH_DERIVEES, worksheet_id: FICHE, worksheet: { title: 'Fiche dérivées' } }],
			[{ chapter_id: CH_DERIVEES, series_id: SERIE, series: { title: 'Dérivées usuelles' } }]
		);
		expect(chapter.items.map((i) => i.kind)).toEqual(['worksheet', 'exercise', 'series']);
		expect(chapter.items[2]).toEqual({
			kind: 'series',
			id: SERIE,
			title: 'Dérivées usuelles',
			subtitle: null
		});
	});

	it('un élément au titre illisible garde une ligne', () => {
		const [chapter] = buildChapterSuggestions(
			[{ id: CH_DERIVEES, title: 'Dérivées' }],
			[{ chapter_id: CH_DERIVEES, exercise_id: EXO, exercise: null }],
			[]
		);
		expect(chapter.items[0].title).toBe('Sans titre');
	});
});

describe('chargement', () => {
	function fake(options: { failChapters?: boolean } = {}) {
		return createFakeSupabase((table) => {
			switch (table) {
				case 'class_chapters':
					return options.failChapters
						? { data: null, error: { message: 'panne' } }
						: { data: [{ id: CH_DERIVEES, title: 'Dérivées' }] };
				case 'class_journal_entries':
					return { data: [{ lesson_content: `[[exercise:${EXO_2}|Sens de variation]]` }] };
				case 'chapter_exercises':
					return {
						data: [
							{
								chapter_id: CH_DERIVEES,
								exercise_id: EXO,
								exercise: { title: 'Tangente', slug: null }
							}
						]
					};
				case 'chapter_worksheets':
					return { data: [] };
				case 'chapter_series':
					return { data: [] };
				default:
					return { data: null };
			}
		});
	}

	it('rend chapitres et références récentes', async () => {
		const supabase = fake();
		const suggestions = await loadJournalResourceSuggestions(
			supabase.client,
			CLASS_ID,
			'2026-12-08'
		);

		expect(suggestions.chapters[0].items.map((i) => i.id)).toEqual([EXO]);
		expect(suggestions.recent.map((r) => r.id)).toEqual([EXO_2]);
	});

	it('ne relit ni la séance en cours, ni les éléments masqués ou retirés', async () => {
		const supabase = fake();
		await loadJournalResourceSuggestions(supabase.client, CLASS_ID, '2026-12-08');

		const entries = supabase.queries.find((q) => q.table === 'class_journal_entries');
		expect(entries?.calls).toContainEqual({ method: 'neq', args: ['entry_date', '2026-12-08'] });
		for (const table of ['chapter_exercises', 'chapter_worksheets', 'chapter_series']) {
			const query = supabase.queries.find((q) => q.table === table);
			expect(query?.calls).toContainEqual({ method: 'eq', args: ['hidden', false] });
			expect(query?.calls).toContainEqual({ method: 'is', args: ['retired_at', null] });
		}
	});

	it('une lecture en échec laisse la page s’ouvrir', async () => {
		const supabase = fake({ failChapters: true });
		const suggestions = await loadJournalResourceSuggestions(
			supabase.client,
			CLASS_ID,
			'2026-12-08'
		);

		expect(suggestions.chapters).toEqual([]);
		// Les références récentes ne dépendent pas des chapitres.
		expect(suggestions.recent).toHaveLength(1);
	});
});
