/**
 * La boucle du Palotin tourne (étape 1, docs/wip/mathoux-conception.md § 8)
 * ==========================================================================
 *
 * Vrais clients, vraie RLS, vraie fonction `add_buddy_xp`, par les vraies
 * routes. Chaque gain est relu dans `student_buddies` au client service :
 *
 * - un Entraînement fait grossir le Palotin, et le thème du programme de la
 *   question rejoint `themes_explored` (bonus « nouveau thème ») ;
 * - une séance flash ne rapporte rien (auto-évaluée) ;
 * - un élève sans Palotin enregistre sa séance, aucune ligne Palotin n'est créée ;
 * - révision espacée (règle du 2026-10-18) : forfait à la 10e carte du jour même
 *   sans carte due (révision forcée) ; pas pour un paquet d'une carte ; forfait
 *   quand le paquet est vidé après au moins 3 cartes ; jamais deux fois par jour ;
 * - écritures au client service sous verrou optimiste (PR 2) : deux ajouts de
 *   thèmes simultanés n'en perdent aucun, et le bonus « nouveau thème » n'est
 *   payé qu'une fois ;
 * - Constance Royale hebdomadaire (PR 4) : le 3e jour travaillé de la semaine
 *   (Entraînement ou forfait de révision) tient la semaine, +30 une seule fois ;
 *   une semaine finie à 2 jours remet la Constance à 0 à la lecture de présence
 *   suivante (`GET /api/student/buddy/presence`, avec la réplique). Les dates passées sont posées sur la
 *   ligne `student_buddies` au client service.
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import {
	REVIEW_REWARD_CARDS_ANY_DECK,
	REVIEW_REWARD_CARDS_EMPTIED_DECK,
	XP_SOURCES
} from '#lib/utils/buddy-xp.ts';

// `add_buddy_xp` et la lecture des cartes de cours partent au client service :
// le brancher sur la base LOCALE.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

import { POST as testsSaveRoute } from '../../src/routes/api/tests/save/+server';
import { POST as reviewSubmitRoute } from '../../src/routes/api/srs/review/submit/+server';
import { addExploredThemes } from '#lib/server/buddy-queries.ts';
import { addBuddyXpFromTest } from '#lib/server/buddy-xp-service.ts';
import { GET as presenceRoute } from '../../src/routes/api/student/buddy/presence/+server';
import { utcDay, weekStartOf } from '#lib/utils/buddy-constance.ts';

// Types
type Person = { id: string; client: SupabaseClient<Database> };

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
/** Modèle du décor (identifiant fixe, supprimé avant et après). */
const TEMPLATE_ID = 'a0c0e5e0-0000-4000-8000-0000000b0dd1';
const THEME_NAME = 'TEST Palotin boucle';

// Variables
const service = createServiceRoleClient();
let teacher: Person;
let withBuddy: Person;
let withoutBuddy: Person;
/** Id de la BRANCHE du décor : c'est lui que `themes_explored` reçoit. */
let themeId: string;

// Functions
async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function person(role: 'student' | 'teacher'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await clientFor(profile.email) };
}

function buildLocals(p: Person): App.Locals {
	const user = { id: p.id } as User;
	return {
		supabase: p.client as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user, session: null }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

/** Lecture de présence du Palotin (première page d'une zone du Palotin) */
async function readPresence(
	locals: App.Locals
): Promise<{ buddy: { current_streak: number } | null; returnAfterPause: boolean }> {
	const response = await presenceRoute({ locals } as never);
	expect(response.status, 'statut de /api/student/buddy/presence').toBe(200);
	return (await response.json()) as {
		buddy: { current_streak: number } | null;
		returnAfterPause: boolean;
	};
}

function postRequest(body: unknown): Request {
	return new Request('http://localhost/x', {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(body)
	});
}

async function insertRow(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`décor ${table} : ${error.message}`);
	return (data as { id: string }).id;
}

/** Jour UTC décalé de `days` jours. */
function dayOffset(day: string, days: number): string {
	return utcDay(new Date(Date.parse(`${day}T00:00:00Z`) + days * 86_400_000));
}

/** Pose la Constance sur la ligne du Palotin (client service, dates passées). */
async function setConstance(
	p: Person,
	fields: {
		current_streak: number;
		longest_streak: number;
		last_activity_date: string;
		constance_week_start: string;
		constance_days_this_week: number;
	}
) {
	const { data, error } = await service
		.from('student_buddies')
		.update(fields)
		.eq('student_id', p.id)
		.select('student_id');
	expect(error).toBeNull();
	expect(data).toHaveLength(1);
}

/** La Constance de l'élève, relue HORS RLS. */
async function constanceOf(p: Person) {
	const { data, error } = await service
		.from('student_buddies')
		.select('xp, current_streak, longest_streak, constance_week_start, constance_days_this_week')
		.eq('student_id', p.id)
		.single();
	expect(error).toBeNull();
	return data;
}

/** Le Palotin de l'élève, relu HORS RLS. */
async function buddyOf(p: Person) {
	const { data, error } = await service
		.from('student_buddies')
		.select('xp, themes_explored')
		.eq('student_id', p.id)
		.maybeSingle();
	expect(error).toBeNull();
	return data;
}

/** Une séance d'une question (le modèle du décor), juste. */
function saveBody(mode: 'interactive' | 'flash') {
	return {
		result: {
			mode,
			score: 1,
			scorePercentage: 100,
			totalQuestions: 1,
			correctAnswers: 1,
			timeSpent: 20,
			averageTime: 20,
			completedAt: new Date().toISOString(),
			answers: [
				{
					index: 0,
					instance: {
						templateId: TEMPLATE_ID,
						statement: 'Combien font 2 + 2 ?',
						generatedAt: new Date().toISOString()
					},
					isCorrect: true,
					timeSpent: 20,
					attempts: 1
				}
			]
		},
		items: [
			{
				templateId: TEMPLATE_ID,
				quantity: 1,
				delay: 20
			}
		]
	};
}

async function save(p: Person, mode: 'interactive' | 'flash') {
	const response = await testsSaveRoute({
		locals: buildLocals(p),
		request: postRequest(saveBody(mode))
	} as never);
	expect(response.status, 'statut de /api/tests/save').toBe(200);
	return (await response.json()) as { buddy_xp: unknown };
}

async function review(p: Person, deckId: string, cardId: string) {
	const response = await reviewSubmitRoute({
		locals: buildLocals(p),
		request: postRequest({ cardId, deckId, grade: 3 })
	} as never);
	expect(response.status, 'statut de /api/srs/review/submit').toBe(200);
	return (await response.json()) as {
		success: boolean;
		buddy_xp: { xpResult: { xp_gained: number } } | null;
	};
}

/** Un élève qui a déjà son Palotin (posé au service, comme après le quiz). */
async function studentWithBuddy(): Promise<Person> {
	const p = await person('student');
	const { error } = await service
		.from('student_buddies')
		// Le tirage à la création du compte a déjà posé une ligne : on la fixe
		.upsert({ student_id: p.id, palotin_type: 'pile' }, { onConflict: 'student_id' });
	if (error) throw new Error(`décor student_buddies : ${error.message}`);
	return p;
}

/**
 * Paquet de `count` cartes libres. `notDue` : chaque carte a déjà été révisée
 * hier et n'est due que dans un mois (seule une révision forcée la propose).
 */
async function deckOf(owner: Person, count: number, notDue = false) {
	const deckId = await insertRow('srs_decks', {
		owner_id: owner.id,
		name: `Paquet Palotin ${crypto.randomUUID().slice(0, 8)}`,
		deck_type: 'personal'
	});
	const cardIds: string[] = [];
	for (let i = 0; i < count; i++) {
		const cardId = await insertRow('srs_cards', {
			deck_id: deckId,
			card_type: 'custom',
			front_content: `Recto ${i + 1}`,
			back_content: 'Verso'
		});
		cardIds.push(cardId);
		if (notDue) {
			await insertRow('srs_card_stats', {
				user_id: owner.id,
				card_reference_type: 'custom',
				card_reference_id: cardId,
				difficulty: 5,
				stability: 30,
				state: 'review',
				last_review: new Date(Date.now() - 86_400_000).toISOString(),
				next_review: new Date(Date.now() + 30 * 86_400_000).toISOString(),
				total_reviews: 1,
				review_history: []
			});
		}
	}
	return { deckId, cardIds };
}

/** Révise les cartes dans l'ordre ; rend l'XP gagnée par le forfait à chaque carte. */
async function reviewAll(p: Person, deck: { deckId: string; cardIds: string[] }) {
	const gains: (number | null)[] = [];
	for (const cardId of deck.cardIds) {
		const body = await review(p, deck.deckId, cardId);
		gains.push(body.buddy_xp?.xpResult.xp_gained ?? null);
	}
	return gains;
}

async function removeDecor() {
	await service.from('skill_attempts').delete().eq('template_id', TEMPLATE_ID);
	await service.from('srs_card_stats').delete().eq('card_reference_id', TEMPLATE_ID);
	await service.from('question_template_points').delete().eq('template_id', TEMPLATE_ID);
	await service.from('question_templates').delete().eq('id', TEMPLATE_ID);
	// Le « thème » du décor est une BRANCHE de l'arbre : points, puis notions, puis branche.
	const { data: branches } = await service
		.from('classification_nodes')
		.select('id')
		.eq('kind', 'branch')
		.eq('name', THEME_NAME);
	const branchIds = (branches ?? []).map((n) => n.id);
	if (branchIds.length === 0) return;
	const { data: notions } = await service
		.from('classification_nodes')
		.select('id')
		.in('parent_id', branchIds);
	const notionIds = (notions ?? []).map((n) => n.id);
	if (notionIds.length > 0) {
		// Supprimer un point travaillé ou couvert est refusé (L112) : son travail d'abord
		const { data: points } = await service
			.from('curriculum_points')
			.select('id')
			.in('node_id', notionIds);
		const pointIds = (points ?? []).map((p) => p.id);
		await service.from('journal_entry_points').delete().in('point_id', pointIds);
		await service.from('student_point_state').delete().in('point_id', pointIds);
		await service.from('curriculum_points').delete().in('node_id', notionIds);
		await service.from('classification_nodes').delete().in('id', notionIds);
	}
	await service.from('classification_nodes').delete().in('id', branchIds);
}

describe('la boucle du Palotin tourne', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		await removeDecor();
		teacher = await person('teacher');
		withBuddy = await person('student');
		withoutBuddy = await person('student');
		// Élève sans Palotin (compte antérieur au tirage à la création) : on retire le tiré
		const { data: retire, error: retireError } = await service
			.from('student_buddies')
			.delete()
			.eq('student_id', withoutBuddy.id)
			.select('student_id');
		if (retireError || retire?.length !== 1)
			throw new Error(
				`décor : Palotin tiré non retiré : ${retireError?.message ?? 'aucune ligne'}`
			);

		// Programme : branche (= le « thème ») > notion > point neuf, validé par le modèle du décor
		themeId = await insertRow('classification_nodes', {
			kind: 'branch',
			name: THEME_NAME,
			parent_id: null,
			position: 900
		});
		const notionId = await insertRow('classification_nodes', {
			kind: 'notion',
			name: 'Notion Palotin',
			parent_id: themeId,
			position: 0
		});
		const pointId = await insertRow('curriculum_points', {
			code: 'TST-PALOTIN',
			name: 'Point Palotin',
			kind: 'savoir_faire',
			grade: '5',
			display_order: 0,
			node_id: notionId
		});
		await insertRow('question_templates', {
			id: TEMPLATE_ID,
			type: 'numerical_exact',
			title: 'Palotin boucle',
			level: 1,
			grades: ['5'],
			classification_node_id: notionId,
			status: 'published',
			variations: [{}],
			created_by: teacher.id
		});
		const { error: linkError } = await service
			.from('question_template_points')
			.insert({ template_id: TEMPLATE_ID, point_id: pointId });
		if (linkError) throw new Error(`décor question_template_points : ${linkError.message}`);

		// Le Palotin de l'élève (posé au service, comme après le quiz de choix)
		const { error: buddyError } = await service
			.from('student_buddies')
			.upsert({ student_id: withBuddy.id, palotin_type: 'giron' }, { onConflict: 'student_id' });
		if (buddyError) throw new Error(`décor student_buddies : ${buddyError.message}`);
	}, 120_000);

	afterAll(async () => {
		await removeDecor();
		await cleanupAllTestData();
	});

	it('un Entraînement fait grossir le Palotin et explore le thème du programme', async () => {
		const before = await buddyOf(withBuddy);
		expect(before?.xp).toBe(0);

		const body = await save(withBuddy, 'interactive');

		const after = await buddyOf(withBuddy);
		expect(after?.xp ?? 0).toBeGreaterThan(0);
		// Le bonus « nouveau thème » est dans le gain, et le thème est enregistré
		expect(after?.xp ?? 0).toBeGreaterThanOrEqual(XP_SOURCES.correct + XP_SOURCES.new_theme);
		expect(after?.themes_explored).toEqual([themeId]);
		expect(body.buddy_xp).not.toBeNull();
	});

	it('une séance flash ne rapporte rien', async () => {
		const before = await buddyOf(withBuddy);
		const body = await save(withBuddy, 'flash');
		expect(body.buddy_xp).toBeNull();
		expect((await buddyOf(withBuddy))?.xp).toBe(before?.xp);
	});

	// Fin de série = gain seulement (chantier `formes-de-serie`, PR 4) : plus de séance libre
	it('élève sans Palotin : aucun gain, aucune séance libre, aucune ligne Palotin créée', async () => {
		const body = await save(withoutBuddy, 'interactive');
		expect(body.buddy_xp).toBeNull();

		const { data: sessions, error } = await service
			.from('test_sessions')
			.select('id')
			.eq('user_id', withoutBuddy.id);
		expect(error).toBeNull();
		expect(sessions).toEqual([]);
		expect(await buddyOf(withoutBuddy)).toBeNull();
	});

	it('révision forcée, une carte due jamais passée (écartée) : forfait à la 10e carte', async () => {
		const p = await studentWithBuddy();
		// 10 cartes non dues, repassées en révision forcée ; une carte due restera
		// due (comme une carte que `review/due` écarte) : la règle (b) ne joue pas.
		const forced = await deckOf(p, REVIEW_REWARD_CARDS_ANY_DECK, true);
		await insertRow('srs_cards', {
			deck_id: forced.deckId,
			card_type: 'custom',
			front_content: 'Carte écartée',
			back_content: 'Verso'
		});

		const gains = await reviewAll(p, forced);

		expect(gains.slice(0, -1)).toEqual(Array(REVIEW_REWARD_CARDS_ANY_DECK - 1).fill(null));
		expect(gains.at(-1)).toBe(XP_SOURCES.review_session);
		expect((await buddyOf(p))?.xp).toBe(XP_SOURCES.review_session);
	});

	it('révision forcée d’un paquet sans carte due : forfait dès la 3e carte (règle b)', async () => {
		const p = await studentWithBuddy();
		const gains = await reviewAll(p, await deckOf(p, 4, true));
		expect(gains).toEqual([null, null, XP_SOURCES.review_session, null]);
	});

	it('paquet d’une seule carte : pas de forfait pour un clic', async () => {
		const p = await studentWithBuddy();
		const gains = await reviewAll(p, await deckOf(p, 1));

		expect(gains).toEqual([null]);
		expect((await buddyOf(p))?.xp).toBe(0);
	});

	it('deux ajouts de thèmes simultanés : aucun thème perdu, chaque thème « nouveau » une seule fois', async () => {
		const p = await studentWithBuddy();

		const [first, second] = await Promise.all([
			addExploredThemes(p.id, ['A', 'B']),
			addExploredThemes(p.id, ['B', 'C'])
		]);

		const after = await buddyOf(p);
		expect([...(after?.themes_explored ?? [])].sort()).toEqual(['A', 'B', 'C']);
		// B n'est rendu nouveau qu'à un seul des deux envois
		expect(Number(first.has('B')) + Number(second.has('B'))).toBe(1);
		expect(first.has('A')).toBe(true);
		expect(second.has('C')).toBe(true);
	});

	it('deux séances simultanées sur un même thème neuf : bonus « nouveau thème » payé une fois', async () => {
		const p = await studentWithBuddy();
		// Déjà actif aujourd'hui (jour UTC) : ni bonus du premier exercice, ni série
		const today = new Date().toISOString().split('T')[0];
		const { error } = await service
			.from('student_buddies')
			.update({ last_activity_date: today })
			.eq('student_id', p.id)
			.select('student_id');
		expect(error).toBeNull();

		const answers = [{ isCorrect: true, theme: 'Thème neuf' }];
		const results = await Promise.all([
			addBuddyXpFromTest(p.client, p.id, answers),
			addBuddyXpFromTest(p.client, p.id, answers)
		]);

		expect(results.filter((r) => r?.isNewTheme)).toHaveLength(1);
		const after = await buddyOf(p);
		expect(after?.themes_explored).toEqual(['Thème neuf']);
		expect(after?.xp).toBe(2 * XP_SOURCES.correct + XP_SOURCES.new_theme);
	});

	it('paquet vidé après 3 cartes : forfait à la dernière, une seule fois ; autre paquet fini ensuite : rien', async () => {
		const p = await studentWithBuddy();
		const first = await deckOf(p, REVIEW_REWARD_CARDS_EMPTIED_DECK);

		expect(await reviewAll(p, first)).toEqual([null, null, XP_SOURCES.review_session]);
		expect((await buddyOf(p))?.xp).toBe(XP_SOURCES.review_session);

		const { data: sessions } = await service
			.from('srs_review_sessions')
			.select('completed_at')
			.eq('user_id', p.id)
			.eq('deck_id', first.deckId);
		expect(sessions).toHaveLength(1);
		expect(sessions?.[0]?.completed_at).not.toBeNull();

		// Même paquet repassé, puis un autre paquet vidé le même jour : plus de forfait
		expect(await reviewAll(p, first)).toEqual([null, null, null]);
		const second = await deckOf(p, REVIEW_REWARD_CARDS_EMPTIED_DECK);
		expect(await reviewAll(p, second)).toEqual([null, null, null]);
		expect((await buddyOf(p))?.xp).toBe(XP_SOURCES.review_session);
	});

	describe('Constance Royale hebdomadaire', () => {
		const today = utcDay();
		const thisWeek = weekStartOf(today);
		const lastWeek = dayOffset(thisWeek, -7);

		it('3e jour travaillé de la semaine (Entraînement) : semaine tenue, +30 une seule fois', async () => {
			// Décor cohérent quel que soit le jour d'exécution : un lundi ou un mardi,
			// deux jours déjà travaillés « cette semaine » n'existent pas encore. Le
			// serveur est donc placé au mercredi de la semaine dernière (horloge JS
			// seule ; la base garde la sienne), après le lundi et le mardi travaillés.
			const monday = lastWeek;
			const wednesday = dayOffset(monday, 2);
			vi.useFakeTimers({ toFake: ['Date'], shouldAdvanceTime: true });
			vi.setSystemTime(new Date(`${wednesday}T12:00:00Z`));
			try {
				const p = await studentWithBuddy();
				await setConstance(p, {
					current_streak: 0,
					longest_streak: 0,
					last_activity_date: dayOffset(monday, 1),
					constance_week_start: monday,
					constance_days_this_week: 2
				});

				const body = (await save(p, 'interactive')) as {
					buddy_xp: { streakUpdated: boolean; newStreak: number; streakBonusXp: number } | null;
				};
				expect(body.buddy_xp).toMatchObject({
					streakUpdated: true,
					newStreak: 1,
					streakBonusXp: XP_SOURCES.week_held
				});
				const held = await constanceOf(p);
				expect(held).toMatchObject({
					current_streak: 1,
					longest_streak: 1,
					constance_week_start: monday,
					constance_days_this_week: 3
				});

				// Deuxième séance le même jour : jour déjà compté, pas de second +30
				const again = (await save(p, 'interactive')) as {
					buddy_xp: { streakUpdated: boolean; streakBonusXp: number } | null;
				};
				expect(again.buddy_xp).toMatchObject({ streakUpdated: false, streakBonusXp: 0 });
				const after = await constanceOf(p);
				expect(after?.constance_days_this_week).toBe(3);
				expect(after?.current_streak).toBe(1);
				expect((after?.xp ?? 0) - (held?.xp ?? 0)).toBe(XP_SOURCES.correct);
			} finally {
				vi.useRealTimers();
			}
		});

		it('3e jour travaillé par le forfait de révision : semaine tenue, +30 avec le forfait', async () => {
			const p = await studentWithBuddy();
			await setConstance(p, {
				current_streak: 2,
				longest_streak: 2,
				last_activity_date: dayOffset(today, -1),
				constance_week_start: thisWeek,
				constance_days_this_week: 2
			});

			const gains = await reviewAll(p, await deckOf(p, REVIEW_REWARD_CARDS_EMPTIED_DECK));

			expect(gains).toEqual([null, null, XP_SOURCES.review_session + XP_SOURCES.week_held]);
			expect(await constanceOf(p)).toMatchObject({
				xp: XP_SOURCES.review_session + XP_SOURCES.week_held,
				current_streak: 3,
				constance_days_this_week: 3
			});
		});

		it('semaine finie à 2 jours : Constance à 0 à la lecture de présence suivante', async () => {
			const p = await studentWithBuddy();
			await setConstance(p, {
				current_streak: 3,
				longest_streak: 5,
				last_activity_date: dayOffset(lastWeek, 1),
				constance_week_start: lastWeek,
				constance_days_this_week: 2
			});
			const { data: profile, error } = await service
				.from('profiles')
				.select('*')
				.eq('id', p.id)
				.single();
			expect(error).toBeNull();

			const data = await readPresence({ ...buildLocals(p), profile } as App.Locals);

			// Remise à zéro en silence (R1, 2026-11-12) : aucune réplique à demander
			expect(data).not.toHaveProperty('streakLost');
			expect(data.buddy?.current_streak).toBe(0);
			expect(await constanceOf(p)).toMatchObject({ current_streak: 0, longest_streak: 5 });
		});

		it('semaine d’avant tenue, semaine en cours pas finie : rien ne casse à la lecture de présence', async () => {
			const p = await studentWithBuddy();
			await setConstance(p, {
				current_streak: 3,
				longest_streak: 3,
				last_activity_date: dayOffset(lastWeek, 2),
				constance_week_start: lastWeek,
				constance_days_this_week: 3
			});
			const { data: profile } = await service.from('profiles').select('*').eq('id', p.id).single();

			const data = await readPresence({ ...buildLocals(p), profile } as App.Locals);

			expect(data.buddy?.current_streak).toBe(3);
			expect((await constanceOf(p))?.current_streak).toBe(3);
		});
	});
});
