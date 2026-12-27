/**
 * Account Data Export API Tests
 * ==============================
 *
 * Tests for GDPR Art. 20 compliant data export.
 *
 * Tests cover:
 * - Authentication requirement
 * - Rate limiting (un export réussi par heure, cinq essais)
 * - Data structure validation
 * - All data categories included
 * - Sensitive data exclusion
 */

import { describe, test, expect, vi, beforeEach } from 'vitest';
import { GET } from '../+server';

// ============================================================================
// MOCKS
// ============================================================================

const TEST_USER = { id: 'user-123', email: 'test@example.com' };

// Mock Supabase client
let mockSupabase: {
	from: ReturnType<typeof vi.fn>;
	rpc: ReturnType<typeof vi.fn>;
	storage: { from: ReturnType<typeof vi.fn> };
};
/** Signature du lien d'une capture (client de l'élève) */
const createSignedUrl = vi.fn();

// Mock rate limiter
let mockRateLimitFn: ReturnType<typeof vi.fn>;

// Mock logger
vi.mock('#lib/utils/logger.ts', () => ({
	createServerLogger: () => ({
		info: vi.fn(),
		error: vi.fn(),
		warn: vi.fn(),
		debug: vi.fn(),
		trace: vi.fn()
	})
}));

// Mock auth middleware
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: vi.fn().mockResolvedValue({
		user: { id: 'user-123', email: 'test@example.com' }
	})
}));

// Client service : seul lecteur du jour du dernier passage (aucune policy)
const serviceClient = vi.hoisted(() => ({ current: null as unknown }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => serviceClient.current
}));

// Mock rate limiter
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({
	rateLimit: vi.fn(),
	releaseRateLimit: vi.fn()
}));

import * as rateLimit from '#lib/server/middleware/rateLimit.ts';

// ============================================================================
// MOCK DATA
// ============================================================================

const mockProfile = {
	id: 'user-123',
	email: 'test@example.com',
	firstname: 'John',
	lastname: 'Doe',
	avatar_url: '/avatars/bonnet_ubu.webp',
	google_avatar_url: 'https://lh3.googleusercontent.com/a/photo',
	worn_avatar: 'bonnet_ubu',
	role: 'student',
	grade: '6eme',
	gidouilles: 100,
	bonus: 50,
	vip_cards: 2,
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: '2024-07-01T00:00:00Z',
	age_declaration: '15_plus',
	age_declared_at: '2024-06-15T00:00:00Z',
	created_at: '2024-01-01T00:00:00Z',
	updated_at: '2024-06-01T00:00:00Z'
};

// Conversations avec le tuteur IA, messages imbriqués (C12, 2026-10-11).
const mockTutorConversations = [
	{
		id: 'conv-1',
		exercise_topic: 'fractions',
		started_at: '2024-05-01T10:00:00Z',
		tutor_messages: [
			{ role: 'user', content: 'Je ne comprends pas', created_at: '2024-05-01T10:00:05Z' }
		]
	}
];

// Pedagogical data now lives in `exercise_completions` (renamed from the old
// `student_attempts`, which no longer exists in the schema).
const mockCompletions = [
	{
		exercise_id: 'ex1',
		assignment_id: null,
		completed_at: '2024-06-01T10:00:00Z',
		last_viewed_at: '2024-06-01T10:00:00Z',
		view_count: 1,
		created_at: '2024-06-01T10:00:00Z'
	}
];

// Mémoire des Mathoux (une ligne par notion)
const mockMathoux = [
	{
		notion_id: 'notion-1',
		best_stage: 'grand_matou',
		starred_grades: ['2', '1_SPE'],
		asleep: false,
		decoration: 'cockade',
		collar: 'leather',
		glasses: 'monocle',
		hat: 'bowler',
		first_seen_at: '2026-10-01T10:00:00Z',
		updated_at: '2026-10-18T10:00:00Z'
	}
];

// Décorations achetées : panse (lot B, 2026-10-24) et colliers (lot C, 2026-10-25)
const mockMathouDecorations = [
	{ decoration: 'cockade', price_paid: 20, purchased_at: '2026-10-24T10:00:00Z' },
	{ decoration: 'leather', price_paid: 20, purchased_at: '2026-10-25T10:00:00Z' },
	{ decoration: 'monocle', price_paid: 20, purchased_at: '2026-10-26T10:00:00Z' },
	{ decoration: 'bowler', price_paid: 10, purchased_at: '2026-10-26T11:00:00Z' }
];

// Boutique d'avatars (2026-11-06) : la collection de l'élève
const mockAvatars = [
	{ avatar_key: 'bonnet_ubu', price_paid: 15, purchased_at: '2026-11-12T10:00:00Z' }
];

// Les Comptes de Mère Ubu (2026-12-19) : Comptes du jour réussis
const mockComptesDuJour = [{ played_on: '2026-12-19', created_at: '2026-12-19T10:00:00Z' }];

// Épures d'Achras (phase 0 du 2026-12-24) : épures du jour gagnées
const mockEpuresDuJour = [{ played_on: '2026-12-24', created_at: '2026-12-24T10:00:00Z' }];

// Péages d'Empoche-les-Bains (2026-12-27) : jours réussis
const mockPeagesDuJour = [{ played_on: '2026-12-27', created_at: '2026-12-27T10:00:00Z' }];

// La Descente de la Vistule (étape 2, 2026-11-18) : Bêtes et coups gagnés de l'élève
const mockBeasts = [
	{
		id: 'beast-1',
		beast_key: 'nombrilie-1',
		kind: 'ordinary',
		province: 'nombrilie',
		point_id: 'point-1',
		max_hp: 100,
		hp: 0,
		appeared_at: '2026-11-18T08:00:00Z',
		leaves_at: '2026-11-21T08:00:00Z',
		defeated_at: '2026-11-18T09:00:00Z',
		rewarded_gidouilles: 1
	}
];
const mockCombatMoves = [
	{
		move_key: 'nombrilie-fractions',
		notion_id: 'notion-1',
		earned_at: '2026-11-18T09:00:00Z',
		announced_at: null
	}
];

// Signalements « Un souci ? » (écart T58)
const mockBugReport = {
	id: 'report-1',
	category: 'content',
	title: 'Erreur dans l’exercice : Doubles',
	description: 'La réponse est bonne',
	status: 'resolved',
	resolution_notes: 'Corrigé, merci',
	screenshot_path: 'user-123/report-1/image.webp',
	session_context: {
		capturedAt: '2026-12-23T08:00:00Z',
		work: [{ kind: 'question', id: 'modele-1', answer: ['14'] }]
	},
	created_at: '2026-12-23T08:00:00Z'
};

// Palotin de l'élève (une ligne par élève)
const mockBuddy = {
	palotin_type: 'giron',
	level: 3,
	xp: 120,
	current_streak: 2,
	longest_streak: 5,
	themes_explored: ['fractions'],
	created_at: '2026-09-01T10:00:00Z',
	updated_at: '2026-10-18T10:00:00Z'
};

// Session automaths et ses réponses (jointure `test_answers(...)`)
const mockTestSessions = [
	{
		id: 'session-1',
		mode: 'interactive',
		score: 7,
		total_questions: 2,
		test_answers: [
			{
				question_instance: { statement: 'Combien font 2 + 2 ?' },
				user_answer: { blanks: ['4'] },
				is_correct: true
			}
		]
	}
];

// ============================================================================
// HELPERS
// ============================================================================

function createMockEvent() {
	return {
		locals: {
			supabase: mockSupabase,
			user: TEST_USER
		}
	};
}

/**
 * Creates a flexible chainable mock that handles all query patterns:
 * - .select().eq().single() -> for profiles
 * - .select().eq().order().limit() -> for student_attempts, messages, etc.
 * - .select().eq().maybeSingle() -> for game_players
 * - .select().eq() -> for student_progress, inventory, etc.
 * - .select().or() -> for friendships
 */
/** Tables dont la lecture échoue dans le test en cours (vidé avant chaque test). */
let failingTables: Set<string> = new Set();
/** Pages rendues par `range()` pour une table (lecture par pages) ; absente : les données de la table. */
let pagesByTable: Map<string, unknown[][]> = new Map();

function setupMockSupabase() {
	failingTables = new Set();
	pagesByTable = new Map();
	// Create a thenable that resolves to { data, error } ; `error` seulement pour une table en panne
	const createThenableFor = (table: string) => (data: unknown) => ({
		then: (resolve: (value: { data: unknown; error: { message: string } | null }) => void) => {
			return Promise.resolve(
				resolve(
					failingTables.has(table)
						? { data: null, error: { message: `${table} en panne` } }
						: { data, error: null }
				)
			);
		}
	});

	createSignedUrl.mockResolvedValue({
		data: { signedUrl: 'https://exemple.test/signe' },
		error: null
	});

	const build = () => ({
		// Titres des séries données : `series` est fermée à l'élève
		rpc: vi.fn().mockResolvedValue({ data: [{ id: 'don-1', title: 'Tables de 7' }], error: null }),
		storage: { from: vi.fn(() => ({ createSignedUrl })) },
		from: vi.fn((table: string) => {
			// Determine the data for this table
			const getData = () => {
				switch (table) {
					case 'profiles':
						return mockProfile;
					case 'exercise_completions':
						return mockCompletions;
					case 'test_sessions':
						return mockTestSessions;
					case 'tutor_conversations':
						return mockTutorConversations;
					case 'student_mathoux':
						return mockMathoux;
					case 'student_mathou_decorations':
						return mockMathouDecorations;
					case 'student_avatars':
						return mockAvatars;
					case 'comptes_daily_wins':
						return mockComptesDuJour;
					case 'epures_daily_wins':
						return mockEpuresDuJour;
					case 'peages_daily_wins':
						return mockPeagesDuJour;
					case 'student_beasts':
						return mockBeasts;
					case 'student_combat_moves':
						return mockCombatMoves;
					case 'bug_reports':
						return [mockBugReport];
					case 'student_buddies':
						return mockBuddy;
					case 'student_last_visits':
						return {
							last_visit_date: '2026-10-20',
							welcome_back_on: '2026-10-20',
							week_celebrated_on: '2026-10-19'
						};
					case 'student_emails':
						return {
							email: 'perso@exemple.fr',
							confirmed_at: '2026-12-27T10:00:00Z',
							pending_email: null
						};
					case 'game_players':
						return null; // maybeSingle returns null if no data
					default:
						return [];
				}
			};

			const data = getData();
			const createThenable = createThenableFor(table);

			// Create chain that works for all patterns
			const terminalResult = createThenable(data);

			// Methods that can be terminal
			// limit() peut être suivi d'un second limit() (table imbriquée, referencedTable)
			const limitFn = vi.fn().mockReturnValue({
				...terminalResult,
				limit: vi.fn().mockReturnValue(terminalResult)
			});
			const singleFn = vi.fn().mockReturnValue(terminalResult);
			const maybeSingleFn = vi.fn().mockReturnValue(terminalResult);
			// order() returns something with limit() or range() (lecture par pages) ;
			// order() peut s'enchaîner (second critère de tri)
			const rangeFn = vi.fn((from: number) => {
				const pages = pagesByTable.get(table);
				return pages ? createThenable(pages[Math.floor(from / 1000)] ?? []) : terminalResult;
			});
			const orderFn: ReturnType<typeof vi.fn> = vi.fn(() => ({
				limit: limitFn,
				range: rangeFn,
				order: orderFn,
				...terminalResult
			}));

			const orFn = vi.fn().mockReturnValue({ order: orderFn, ...terminalResult });

			// contains() (array filter, e.g. notifications.target_user_ids) → order/limit
			const containsFn = vi.fn().mockReturnValue({
				order: orderFn,
				limit: limitFn,
				...terminalResult
			});

			// eq() can be terminal or chained with order/single/maybeSingle
			const eqFn = vi.fn().mockReturnValue({
				order: orderFn,
				limit: limitFn,
				single: singleFn,
				maybeSingle: maybeSingleFn,
				...terminalResult
			});

			// select() returns something with eq/or/contains
			const selectFn = vi.fn().mockReturnValue({
				eq: eqFn,
				or: orFn,
				contains: containsFn,
				...terminalResult
			});

			return {
				select: selectFn
			};
		})
	});

	mockSupabase = build();
	serviceClient.current = build();
	return mockSupabase;
}

// ============================================================================
// TESTS
// ============================================================================

describe('GET /api/account/export', () => {
	beforeEach(() => {
		vi.clearAllMocks();
		mockRateLimitFn = vi.mocked(rateLimit.rateLimit);
		mockRateLimitFn.mockImplementation(() => {});
		setupMockSupabase();
	});

	// =========================================================================
	// RATE LIMITING TESTS
	// =========================================================================

	describe('Rate Limiting', () => {
		test('applies rate limit of 1 per hour', async () => {
			const event = createMockEvent();

			await GET(event as never);

			expect(mockRateLimitFn).toHaveBeenCalledWith(
				`account_export:${TEST_USER.id}`,
				1, // 1 attempt
				60 * 60 * 1000 // 1 hour in ms
			);
		});

		test('returns 429 when rate limited', async () => {
			mockRateLimitFn.mockImplementation(() => {
				const error = new Error('Rate limited') as Error & { status?: number };
				error.status = 429;
				throw error;
			});

			const event = createMockEvent();

			await expect(GET(event as never)).rejects.toMatchObject({
				status: 429
			});
			// Refusé d'emblée : le quota de l'export réussi n'est pas rendu
			expect(rateLimit.releaseRateLimit).not.toHaveBeenCalled();
		});

		// Écart L256 : un export en échec ne consomme pas l'export de l'heure
		test('L256 — export réussi : le quota reste consommé', async () => {
			await GET(createMockEvent() as never);
			expect(rateLimit.releaseRateLimit).not.toHaveBeenCalled();
		});

		test('L256 — export en échec : le quota est rendu, l’essai reste compté', async () => {
			failingTables.add('messages');
			await expect(GET(createMockEvent() as never)).rejects.toMatchObject({ status: 500 });
			expect(rateLimit.releaseRateLimit).toHaveBeenCalledTimes(1);
			expect(rateLimit.releaseRateLimit).toHaveBeenCalledWith(`account_export:${TEST_USER.id}`);
			expect(mockRateLimitFn).toHaveBeenCalledWith(
				`account_export_attempts:${TEST_USER.id}`,
				5,
				60 * 60 * 1000
			);
		});

		test('L256 — plus de cinq essais dans l’heure : 429, sans rien lire', async () => {
			mockRateLimitFn.mockImplementation((key: string) => {
				if (key.startsWith('account_export_attempts:')) {
					throw Object.assign(new Error('Rate limited'), { status: 429 });
				}
			});
			await expect(GET(createMockEvent() as never)).rejects.toMatchObject({ status: 429 });
			expect(mockSupabase.from).not.toHaveBeenCalled();
			expect(rateLimit.releaseRateLimit).toHaveBeenCalledWith(`account_export:${TEST_USER.id}`);
		});
	});

	// =========================================================================
	// RESPONSE STRUCTURE TESTS
	// =========================================================================

	describe('Response Structure', () => {
		test('returns JSON with correct content-type', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);

			expect(response.headers.get('Content-Type')).toContain('application/json');
		});

		test('includes Content-Disposition header for download', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);

			const contentDisposition = response.headers.get('Content-Disposition');
			expect(contentDisposition).toContain('attachment');
			expect(contentDisposition).toContain('chiphre-export');
			expect(contentDisposition).toContain('.json');
		});

		test('includes no-cache headers', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);

			expect(response.headers.get('Cache-Control')).toContain('no-store');
		});

		test('includes metadata section', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			expect(data._metadata).toBeDefined();
			expect(data._metadata.exported_at).toBeDefined();
			expect(data._metadata.user_id).toBe(TEST_USER.id);
			expect(data._metadata.format_version).toBe('1.4');
			expect(data._metadata.gdpr_article).toContain('Article 20');
		});

		test('includes all data categories', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			// Check all categories exist
			expect(data.profile).toBeDefined();
			expect(data.evaluation).toBeDefined();
			expect(data.activite).toBeDefined();
			expect(data.communications).toBeDefined();
			expect(data.social).toBeDefined();
			expect(data.gaming).toBeDefined();
			expect(data.rewards).toBeDefined();
			expect(data.classes).toBeDefined();
			expect(data.tuteur).toBeDefined();
		});
	});

	// =========================================================================
	// DATA CONTENT TESTS
	// =========================================================================

	describe('Data Content', () => {
		// C12 (décision de David, 2026-10-11) : le tuteur et la déclaration d'âge manquaient.
		test('contient les conversations avec le tuteur et leurs messages', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.tuteur.conversations).toEqual(mockTutorConversations);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'tutor_conversations'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			// Seulement les conversations de l'appelant : jamais celles des élèves d'un prof.
			const chaine = mockSupabase.from.mock.results[appel].value;
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
			// Les inférences sur l'élève font partie de l'accès (art. 15).
			expect(chaine.select.mock.calls[0][0]).toContain('cheat_detected');
			expect(chaine.select.mock.calls[0][0]).toContain('effort_score');
		});

		// Mémoire des Mathoux (Chatterie, 2026-10-18) : meilleur stade et étoiles par notion
		test('contient la mémoire des Mathoux de l’appelant (catégorie gaming)', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.mathoux).toEqual(mockMathoux);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_mathoux'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			expect(chaine.select.mock.calls[0][0]).toBe(
				'notion_id, best_stage, starred_grades, asleep, decoration, collar, glasses, hat, first_seen_at, updated_at'
			);
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
		});

		test('contient les décorations achetées par l’appelant, lunettes et chapeaux compris (catégorie gaming)', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.mathou_decorations).toEqual(mockMathouDecorations);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_mathou_decorations'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			expect(chaine.select.mock.calls[0][0]).toBe('decoration, price_paid, purchased_at');
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
		});

		// La Descente de la Vistule (étape 2) : Bêtes (carnet compris) et coups gagnés
		test.each([
			[
				'student_beasts',
				'beasts',
				'beast_key, kind, province, point_id, max_hp, hp, appeared_at, leaves_at, defeated_at, rewarded_gidouilles',
				mockBeasts
			],
			[
				'student_combat_moves',
				'combat_moves',
				'move_key, notion_id, earned_at, announced_at',
				mockCombatMoves
			]
		])(
			'contient %s de l’appelant (catégorie gaming.descente)',
			async (table, key, columns, rows) => {
				const response = await GET(createMockEvent() as never);
				const data = await response.json();

				expect(data.gaming.descente[key]).toEqual(rows);
				const appel = mockSupabase.from.mock.calls.findIndex((c: unknown[]) => c[0] === table);
				expect(appel).toBeGreaterThanOrEqual(0);
				const chaine = mockSupabase.from.mock.results[appel].value;
				expect(chaine.select.mock.calls[0][0]).toBe(columns);
				const eq = chaine.select.mock.results[0].value.eq;
				expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
			}
		);

		test('les Bêtes au-delà de 1 000 sont lues page après page, sans troncature', async () => {
			const beast = (i: number) => ({ ...mockBeasts[0], beast_key: `nombrilie-${i}` });
			const pageOne = Array.from({ length: 1000 }, (_, i) => beast(i));
			const pageTwo = [beast(1000), beast(1001)];
			pagesByTable.set('student_beasts', [pageOne, pageTwo]);

			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.descente.beasts).toHaveLength(1002);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_beasts'
			);
			const pages = mockSupabase.from.mock.calls
				.map((c: unknown[], i: number) => (c[0] === 'student_beasts' ? i : -1))
				.filter((i: number) => i >= 0);
			expect(appel).toBeGreaterThanOrEqual(0);
			// Deux lectures : [0, 999] puis [1000, 1999], la seconde incomplète arrête la boucle
			const ranges = pages.map(
				(i: number) =>
					mockSupabase.from.mock.results[i].value.select.mock.results[0].value.eq.mock.results[0]
						.value.order.mock.results[0].value.order.mock.results[0].value.range.mock.calls[0]
			);
			expect(ranges).toEqual([
				[0, 999],
				[1000, 1999]
			]);
		});

		// Les Comptes de Mère Ubu (2026-12-19) : les Comptes du jour réussis de l'appelant
		test('contient les Comptes du jour réussis de l’appelant (catégorie gaming)', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.comptes_du_jour).toEqual(mockComptesDuJour);
			expect(data.gaming.epures_du_jour).toEqual(mockEpuresDuJour);
			expect(data.gaming.peages_du_jour).toEqual(mockPeagesDuJour);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'comptes_daily_wins'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			expect(chaine.select.mock.calls[0][0]).toBe('played_on, created_at');
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
		});

		// Boutique d'avatars (2026-11-06, comportement 17) : collection et avatar porté
		test('contient la collection d’avatars de l’appelant (catégorie gaming)', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.avatars).toEqual(mockAvatars);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_avatars'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			expect(chaine.select.mock.calls[0][0]).toBe('avatar_key, price_paid, purchased_at');
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
		});

		test('le profil exporté dit l’avatar porté et garde la photo Google', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.profile.avatar_url).toBe('/avatars/bonnet_ubu.webp');
			expect(data.profile.worn_avatar).toBe('bonnet_ubu');
			expect(data.profile.google_avatar_url).toBe('https://lh3.googleusercontent.com/a/photo');
		});

		// Signalements « Un souci ? » (écart T58) : sa phrase, sa réponse en cours, son image
		test('contient les signalements de l’appelant, réponse en cours et image comprises', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data._metadata.categories).toContain('signalements');
			expect(data.signalements.envoyes).toEqual([
				{ ...mockBugReport, screenshot_url: 'https://exemple.test/signe' }
			]);
			// Lien d'un jour : le temps d'ouvrir le fichier téléchargé
			expect(createSignedUrl).toHaveBeenCalledWith(mockBugReport.screenshot_path, 24 * 60 * 60);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'bug_reports'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('user_id', TEST_USER.id);
			// L'identité de l'admin qui a traité le signalement n'est pas une donnée de l'élève
			expect(chaine.select.mock.calls[0][0]).not.toMatch(/resolved_by|\*/);
		});

		// Vieux signalements : copie du journal d'erreurs, réservé à l'admin (2026-10-13)
		test('signalement ancien : la copie du journal d’erreurs ne sort pas', async () => {
			pagesByTable.set('bug_reports', [
				[
					{
						...mockBugReport,
						session_context: {
							...mockBugReport.session_context,
							recentErrors: [{ message: 'réservé' }],
							slowRequests: [{ url: '/reserve' }]
						}
					}
				]
			]);
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.signalements.envoyes[0].session_context).toEqual(mockBugReport.session_context);
		});

		test('signalement sans contexte ni image, ou image illisible : exporté quand même', async () => {
			createSignedUrl.mockResolvedValue({ data: null, error: { message: 'absent' } });
			pagesByTable.set('bug_reports', [
				[mockBugReport, { ...mockBugReport, screenshot_path: null, session_context: null }]
			]);
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.signalements.envoyes).toEqual([
				{ ...mockBugReport, screenshot_url: null },
				{ ...mockBugReport, screenshot_path: null, session_context: null, screenshot_url: null }
			]);
		});

		// Palotin de l'élève (décision de David, 2026-10-18)
		test('contient le Palotin de l’appelant (catégorie gaming)', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.palotin).toEqual(mockBuddy);
			const appel = mockSupabase.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_buddies'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = mockSupabase.from.mock.results[appel].value;
			const colonnes = chaine.select.mock.calls[0][0] as string;
			for (const colonne of [
				'palotin_type',
				'xp',
				'themes_explored',
				'constance_days_this_week',
				'chosen_at',
				'choice_reminder_dismissed_at'
			]) {
				expect(colonnes).toContain(colonne);
			}
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
		});

		// Jour du dernier passage (Palotin triste au retour, 2026-10-21) : lisible par le
		// serveur seul, donc lu au client service, filtré sur l'identité de la session
		test('contient le jour du dernier passage, le retour et la semaine fêtée, lus au client service pour l’appelant', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.gaming.dernier_passage).toBe('2026-10-20');
			expect(data.gaming.retour_a_feter).toBe('2026-10-20');
			expect(data.gaming.semaine_fetee).toBe('2026-10-19');
			const service = serviceClient.current as typeof mockSupabase;
			const appel = service.from.mock.calls.findIndex(
				(c: unknown[]) => c[0] === 'student_last_visits'
			);
			expect(appel).toBeGreaterThanOrEqual(0);
			const chaine = service.from.mock.results[appel].value;
			const eq = chaine.select.mock.results[0].value.eq;
			expect(eq).toHaveBeenCalledWith('student_id', TEST_USER.id);
			expect(
				mockSupabase.from.mock.calls.some((c: unknown[]) => c[0] === 'student_last_visits')
			).toBe(false);
		});

		test('le profil exporte l’adresse personnelle de l’élève', async () => {
			const data = await (await GET(createMockEvent() as never)).json();
			expect(data.profile.adresse_personnelle).toEqual({
				email: 'perso@exemple.fr',
				confirmed_at: '2026-12-27T10:00:00Z',
				pending_email: null
			});
		});

		test('le profil exporte le consentement parental et la déclaration d’âge', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.profile).toMatchObject({
				consent_required: true,
				consent_granted_at: null,
				consent_grace_period_ends: '2024-07-01T00:00:00Z',
				age_declaration: '15_plus',
				age_declared_at: '2024-06-15T00:00:00Z'
			});
		});

		test('includes profile data', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			expect(data.profile.id).toBe(TEST_USER.id);
			expect(data.profile.email).toBe('test@example.com');
			expect(data.profile.firstname).toBeDefined();
		});

		test('evaluation and activite sections have correct structure', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			// Évaluation (points du programme + compétences mathématiques)
			expect(data.evaluation.connaissances).toBeDefined();
			expect(data.evaluation.competences).toBeDefined();
			expect(data.evaluation.tentatives).toBeDefined();
			expect(data.evaluation.observables).toBeDefined();
			// Activité exercices (section distincte de l'évaluation)
			expect(data.activite.completions).toBeDefined();
			expect(data.activite.mastery).toBeDefined();
			expect(data.activite.flashcard_decks).toBeDefined();
		});

		// Décision de David (2026-09-28) : l'export contient tout ce qu'on garde
		// sur l'élève, y compris ses sessions automaths et le détail des réponses.
		test('contient les sessions automaths avec leurs réponses', async () => {
			const response = await GET(createMockEvent() as never);
			const data = await response.json();

			expect(data.activite.automaths_sessions).toEqual(mockTestSessions);

			const call = mockSupabase.from.mock.results.find(
				(_r, i) => mockSupabase.from.mock.calls[i][0] === 'test_sessions'
			);
			const selectArg = call?.value.select.mock.calls[0][0] as string;
			expect(selectArg).toMatch(/test_answers\(/);
			// `test_sessions.assignment_id` a été supprimée (20260930150000) :
			// la citer ferait échouer toute la requête, donc l'export entier.
			expect(selectArg).not.toMatch(/\bassignment_id\b/);
			expect(selectArg).toMatch(/\bevaluation_id\b/);
			// Évaluation notée (chantier 5) : la note et les verdicts du serveur font
			// partie des données de l'élève
			const [sessionPart, answersPart] = selectArg.split('test_answers(');
			expect(sessionPart).toMatch(/\bgrade\b/);
			expect(sessionPart).toMatch(/\bpoints_earned\b/);
			expect(answersPart).toMatch(/\bpoints\b/);
			expect(answersPart).toMatch(/\bstatus\b/);
		});

		test('communications section has correct structure', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			expect(data.communications.messages_sent).toBeDefined();
			expect(data.communications.private_messages_sent).toBeDefined();
			expect(data.communications.notifications).toBeDefined();
		});

		// Écart T44 : la RLS cache les messages d'une conversation quittée ou supprimés
		test('T44 — messages de chat lus au client service, filtrés sur la session, par pages', async () => {
			const message = (n: number) => ({ id: `m${n}`, plain_text: 'zz', deleted_at: null });
			const first = Array.from({ length: 1000 }, (_, n) => message(n));
			pagesByTable.set('messages', [first, [message(1000)]]);

			const response = await GET(createMockEvent() as never);
			const data = await response.json();
			expect(data.communications.messages_sent).toHaveLength(1001);

			const service = serviceClient.current as typeof mockSupabase;
			const index = service.from.mock.calls.findIndex((call) => call[0] === 'messages');
			expect(index).toBeGreaterThanOrEqual(0);
			const select = service.from.mock.results[index].value.select;
			expect(select.mock.results[0].value.eq).toHaveBeenCalledWith('sender_id', TEST_USER.id);
			expect(select.mock.calls[0][0]).toMatch(/\bdeleted_at\b/);
			// Ce que la modération sait du message n'est pas exporté sans décision
			expect(select.mock.calls[0][0]).not.toMatch(/flag|report/);
			expect(mockSupabase.from.mock.calls.map((call) => call[0])).not.toContain('messages');
		});

		// Écart T61 : messages privés coupés à 500, et les autres listes à 200 ou 1 000, sans le dire
		type Exported = Record<string, Record<string, unknown[]>>;
		test.each<[string, (data: Exported) => unknown[]]>([
			['private_messages', (d) => d.communications.private_messages_sent],
			['notifications', (d) => d.communications.notifications],
			['reward_events', (d) => d.rewards.events],
			['skill_attempts', (d) => d.evaluation.tentatives],
			['student_point_state', (d) => d.evaluation.connaissances],
			['student_competence_level', (d) => d.evaluation.competences],
			['student_observable_state', (d) => d.evaluation.observables],
			['exercise_completions', (d) => d.activite.completions],
			['student_exercise_mastery', (d) => d.activite.mastery],
			['srs_decks', (d) => d.activite.flashcard_decks],
			['test_sessions', (d) => d.activite.automaths_sessions],
			// Sans le titre, ajouté à la ligne (test « séries données » plus bas)
			[
				'series_assignments',
				(d) =>
					d.activite.series_donnees.map((row: unknown) => {
						const { title: _title, ...line } = row as Record<string, unknown>;
						return line;
					})
			],
			['series_assignment_runs', (d) => d.activite.series_passages],
			['friendships', (d) => d.social.friendships],
			['tutor_conversations', (d) => d.tuteur.conversations],
			['class_members', (d) => d.classes.memberships],
			['student_mathoux', (d) => d.gaming.mathoux],
			['student_mathou_decorations', (d) => d.gaming.mathou_decorations],
			['student_avatars', (d) => d.gaming.avatars],
			['comptes_daily_wins', (d) => d.gaming.comptes_du_jour],
			['epures_daily_wins', (d) => d.gaming.epures_du_jour],
			['peages_daily_wins', (d) => d.gaming.peages_du_jour]
		])('T61 — %s : lu page après page, sans coupure', async (table, rowsOf) => {
			const row = (n: number) => ({ rang: n });
			pagesByTable.set(table, [Array.from({ length: 1000 }, (_, n) => row(n)), [row(1000)]]);

			const response = await GET(createMockEvent() as never);
			const rows = rowsOf(await response.json());

			expect(rows).toHaveLength(1001);
			expect(rows[1000]).toEqual(row(1000));
		});

		// Sans dernière clé unique, une ligne à cheval sur deux pages manque ou se répète
		test.each([
			['private_messages', 'eq', ['sent_at', 'id']],
			['notifications', 'contains', ['created_at', 'id']],
			['reward_events', 'eq', ['created_at', 'id']],
			['skill_attempts', 'eq', ['created_at', 'id']],
			['exercise_completions', 'eq', ['created_at', 'id']],
			['test_sessions', 'eq', ['created_at', 'id']],
			['series_assignments', 'eq', ['created_at', 'id']],
			['series_assignment_runs', 'eq', ['created_at', 'id']],
			['tutor_conversations', 'eq', ['created_at', 'id']],
			['friendships', 'or', ['id']],
			['srs_decks', 'eq', ['id']],
			['student_point_state', 'eq', ['point_id']],
			['student_competence_level', 'eq', ['math_competence_id']],
			['student_observable_state', 'eq', ['observable_id']],
			['student_exercise_mastery', 'eq', ['exercise_id']],
			['class_members', 'eq', ['class_id']],
			['student_mathoux', 'eq', ['notion_id']],
			['student_mathou_decorations', 'eq', ['decoration']],
			['student_avatars', 'eq', ['avatar_key']],
			['comptes_daily_wins', 'eq', ['played_on']],
			['epures_daily_wins', 'eq', ['played_on']],
			['peages_daily_wins', 'eq', ['played_on']]
		])('T61 — %s : pages triées sur une clé unique', async (table, filter, keys) => {
			await GET(createMockEvent() as never);
			const index = mockSupabase.from.mock.calls.findIndex((c) => c[0] === table);
			const filtered =
				mockSupabase.from.mock.results[index].value.select.mock.results[0].value[filter];
			// Le filtre porte toujours sur l'identité de la session
			expect(JSON.stringify(filtered.mock.calls[0])).toContain(TEST_USER.id);
			const { order } = filtered.mock.results[0].value;
			expect(order.mock.calls.map((c: unknown[]) => c[0])).toEqual(keys);
		});

		test('T61 — un message privé dit s’il a été retiré des envoyés', async () => {
			await GET(createMockEvent() as never);
			const index = mockSupabase.from.mock.calls.findIndex((c) => c[0] === 'private_messages');
			const { select } = mockSupabase.from.mock.results[index].value;
			expect(select.mock.calls[0][0]).toMatch(/\bdeleted_by_sender\b/);
			expect(select.mock.results[0].value.eq).toHaveBeenCalledWith('sender_id', TEST_USER.id);
		});

		test('rewards section has correct structure', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			// Rewards data was unified into the `reward_events` table; the old
			// inventory / gidouilles_history / bonus_history / purchases tables were
			// dropped and the export now reads `reward_events` (f97abdb00).
			expect(data.rewards.events).toBeDefined();
		});
	});

	// =========================================================================
	// SECURITY TESTS
	// =========================================================================

	// Un export qui omettrait une table sur une panne serait faux : 500, l'élève réessaie
	describe('Lecture en échec', () => {
		test.each([
			'student_mathoux',
			'student_mathou_decorations',
			'student_avatars',
			'comptes_daily_wins',
			'epures_daily_wins',
			'peages_daily_wins',
			'student_beasts',
			'student_combat_moves',
			'student_buddies',
			'bug_reports',
			'student_last_visits',
			'student_emails',
			'messages',
			'private_messages',
			'profiles',
			'student_point_state',
			'student_competence_level',
			'skill_attempts',
			'student_observable_state',
			'exercise_completions',
			'student_exercise_mastery',
			'srs_decks',
			'friendships',
			'notifications',
			'game_players',
			'reward_events',
			'class_members',
			'test_sessions',
			'series_assignments',
			'series_assignment_runs',
			'tutor_conversations'
		])('%s illisible → 500', async (table) => {
			failingTables.add(table);
			await expect(GET(createMockEvent() as never)).rejects.toMatchObject({ status: 500 });
		});
	});

	test('séries données : le titre, que l’élève ne peut pas lire dans `series`', async () => {
		const client = mockSupabase;
		const from = client.from.getMockImplementation() as (table: string) => unknown;
		client.from.mockImplementation((table: string) =>
			table === 'series_assignments'
				? {
						select: () => ({
							eq: () => ({
								order: () => ({
									order: () => ({
										range: async () => ({
											data: [{ id: 'don-1', series_id: 's-1' }],
											error: null
										})
									})
								})
							})
						})
					}
				: from(table)
		);
		const response = await GET(createMockEvent() as never);
		const data = await response.json();
		expect(data.activite.series_donnees).toEqual([
			{ id: 'don-1', series_id: 's-1', title: 'Tables de 7' }
		]);
	});

	describe('Security', () => {
		test('does not include sensitive OAuth tokens', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();
			const jsonString = JSON.stringify(data);

			// Should not contain token-related fields
			expect(jsonString).not.toContain('access_token');
			expect(jsonString).not.toContain('refresh_token');
			expect(jsonString).not.toContain('google_integrations');
		});

		test('profile does not include internal fields', async () => {
			const event = createMockEvent();

			const response = await GET(event as never);
			const data = await response.json();

			// Check that certain internal fields are not exposed
			// (these would depend on your actual schema)
			expect(data.profile).not.toHaveProperty('password_hash');
			expect(data.profile).not.toHaveProperty('is_test');
		});
	});

	// =========================================================================
	// DATA QUERIES TESTS
	// =========================================================================

	describe('Data Queries', () => {
		test('queries all required tables', async () => {
			const event = createMockEvent();

			await GET(event as never);

			// Verify that from() was called with expected tables
			const fromCalls = mockSupabase.from.mock.calls.map((call) => call[0]);

			expect(fromCalls).toContain('profiles');
			// Évaluation (points du programme + compétences mathématiques)
			expect(fromCalls).toContain('student_point_state');
			expect(fromCalls).toContain('student_competence_level');
			expect(fromCalls).toContain('skill_attempts');
			expect(fromCalls).toContain('student_observable_state');
			// Activité exercices
			expect(fromCalls).toContain('exercise_completions');
			expect(fromCalls).toContain('student_exercise_mastery');
			expect(fromCalls).toContain('srs_decks');
			expect(fromCalls).toContain('friendships');
			expect(fromCalls).toContain('notifications');
		});

		test('N15 — les traces exportent lieu, durées, graine, réponse et verdicts (ADR 0038)', async () => {
			await GET(createMockEvent() as never);

			const index = mockSupabase.from.mock.calls.findIndex((call) => call[0] === 'skill_attempts');
			expect(index).toBeGreaterThanOrEqual(0);
			const columns = String(
				mockSupabase.from.mock.results[index].value.select.mock.calls[0][0]
			).split(/,\s*/);
			for (const column of [
				'place',
				'response_ms',
				'allotted_ms',
				'end_reason',
				'seed',
				'answer_parts',
				'part_verdicts',
				// Idée 4 (chantier `idees-format`) : posée en QCM
				'answered_as_choice'
			]) {
				expect(columns).toContain(column);
			}
		});

		test('never queries tables removed/renamed by schema drift', async () => {
			const event = createMockEvent();

			await GET(event as never);

			const fromCalls = mockSupabase.from.mock.calls.map((call) => call[0]);
			// These tables no longer exist in the current schema — querying them
			// silently returned empty data (the bug this fix closes).
			for (const dead of [
				'student_attempts',
				'student_progress',
				'assignment_submissions',
				'srs_cards'
			]) {
				expect(fromCalls).not.toContain(dead);
			}
		});
	});
});
