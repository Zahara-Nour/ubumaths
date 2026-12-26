/**
 * Le Polonais masqué — le serveur du duel par lien (lot 3b du chantier `qui-est-ce`)
 * =================================================================================
 *
 * Décisions de David du 2026-12-19 : docs/archive/wip/qui-est-ce-progress.md (D3 à D5,
 * D8, D12 à D17, D20 à D23, D29). Base : `20261219143731_polonais_duel_base.sql`.
 *
 * PACKS (lot 4c, D29) : une partie porte son pack, choisi à la création. Grille,
 * questions, trappe et devinette se vérifient avec le pack de la PARTIE, lu en
 * base, jamais avec ce que le client envoie.
 *
 * - CRÉER (élève d'une école, consentement) : une invitation d'une heure ; un
 *   élève qui en a déjà une ouverte la retrouve.
 * - LIRE : un joueur lit sa partie ; un élève de la MÊME école qui n'y joue pas
 *   voit seulement « <prénom> te défie » tant que l'invitation est ouverte.
 * - REJOINDRE (même école, consentement) : la garde de la base vérifie tout
 *   (école, invitation ouverte, limites D13) et démarre la partie.
 * - JOUER (joueur, consentement) : poser, répondre, finir son tour, deviner,
 *   abandonner. L'arbitre du lot 1 (`referee.ts`) décide ; la base n'accepte le
 *   coup que si la partie n'a pas bougé (`version`) et si les 5 minutes ne sont
 *   pas écoulées (D12).
 * - TRAPPE (joueur, consentement) : n'est pas un coup ; ni version, ni annonce,
 *   ni délai.
 *
 * CE QUI N'EST JAMAIS RENDU (D8, D16)
 * - Le Polonais de l'autre avant la fin : la vue n'a pas la clé.
 * - Quoi que ce soit (prénom compris) à un élève d'une autre école : même refus
 *   qu'une partie inconnue.
 * - La trappe de l'autre.
 *
 * DROITS. Les tables du duel n'acceptent aucune écriture client : tout passe par
 * le client service_role, APRÈS que ce module a vérifié l'identité (utilisateur
 * de la session, jamais un identifiant reçu). Le joueur (0 ou 1) n'est jamais
 * reçu : il se déduit de la ligne de joueur de l'utilisateur.
 */

import { z } from 'zod';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { hasValidConsent } from '#lib/utils/consent.ts';
import { drawGrid, drawSecrets, GRID_SIZE } from '#lib/games/polonais-masque/grid.ts';
import {
	DEFAULT_PACK,
	DUEL_PACK_IDS,
	isPackCard,
	type DuelPackId,
	type PackId
} from '#lib/games/polonais-masque/packs.ts';
import {
	questionFromKey,
	questionKey,
	type Question
} from '#lib/games/polonais-masque/questions.ts';
import {
	answer,
	ask,
	endTurn,
	guess,
	newGame,
	trap,
	untrap,
	wrongTraps,
	type Exchange,
	type GameState,
	type MoveResult,
	type Phase,
	type PlayerIndex,
	type TrapMark,
	type WrongTrap
} from '#lib/games/polonais-masque/referee.ts';
import type { DuelAnnouncer } from '#lib/server/polonais-masque/announce.ts';
import {
	duelEndRewards,
	duelRewardValue,
	type CacheCacheReward
} from '#lib/games/polonais-masque/reward.ts';
import { creditCacheCacheWin, duelRewardOf } from '#lib/server/polonais-masque/reward.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/polonais-masque/duel');

// Types
type Db = SupabaseClient<Database>;
type DuelRow = Database['public']['Tables']['polonais_duels']['Row'];

export interface DuelActors {
	/** Client service_role : toutes les lectures et écritures du duel */
	service: Db;
	/** Utilisateur de la session */
	userId: string;
	announce: DuelAnnouncer;
	/** Hasard injectable (tests) : réel dans [0, 1[ */
	random?: () => number;
	/** Horloge injectable (tests) */
	now?: () => Date;
}

export type DuelStatus = 'waiting' | 'playing' | 'finished';
export type EndReason = 'found' | 'wrong_guess' | 'timeout' | 'resigned';

export interface DuelEnd {
	winner: PlayerIndex;
	reason: EndReason;
	/** Le Polonais de l'autre : seulement une fois la partie finie (D8) */
	opponentSecret: number;
	/** Bilan de fin (D4) : les cartes de MA trappe passées trop tôt */
	wrongTraps: WrongTrap[];
	/**
	 * Ma gidouille (lot 6, D41) : seulement si j'ai gagné une partie jouée jusqu'au bout ;
	 * null sinon, ou si rien n'a pu s'écrire
	 */
	reward: CacheCacheReward | null;
}

/** Ce que voit un joueur de sa partie */
export interface DuelView {
	kind: 'duel';
	duelId: string;
	pack: PackId;
	status: DuelStatus;
	version: number;
	grid: number[];
	me: PlayerIndex;
	/** Prénom de l'autre (D8) ; null tant que personne n'a rejoint */
	opponentFirstName: string | null;
	turn: PlayerIndex;
	phase: Phase;
	pendingQuestion: Question | null;
	exchanges: Exchange[];
	/** MA trappe seulement */
	trap: TrapMark[];
	mySecret: number;
	/** Fin de l'invitation (en attente) */
	expiresAt: string | null;
	/** Heure à laquelle celui qui doit jouer perd (en cours, D12) */
	deadline: string | null;
	end: DuelEnd | null;
}

/** Ce que voit un élève de la même école qui ouvre le lien d'une invitation */
export interface InvitationView {
	kind: 'invitation';
	duelId: string;
	pack: PackId;
	creatorFirstName: string;
	expiresAt: string;
}

/** Une ligne de « Tes défis en cours » (D20) */
export interface DuelSummary {
	duelId: string;
	pack: PackId;
	status: 'waiting' | 'playing';
	opponentFirstName: string | null;
	myTurn: boolean;
	expiresAt: string | null;
	deadline: string | null;
}

export type DuelMove =
	| { type: 'ask'; question: Question; version: number }
	| { type: 'answer'; value: boolean; version: number }
	| { type: 'end_turn'; version: number }
	| { type: 'guess'; card: number; version: number }
	| { type: 'resign'; version: number };

export class DuelError extends Error {
	constructor(
		public readonly status: number,
		message: string,
		public readonly details: Record<string, unknown> = {}
	) {
		super(message);
		this.name = 'DuelError';
	}
}

interface Loaded {
	duel: DuelRow;
	pack: PackId;
	grid: number[];
	exchanges: Exchange[];
	pendingQuestion: Question | null;
	players: { player: PlayerIndex; studentId: string; trap: TrapMark[] }[];
}

// Constantes
export const DUEL_TIMEOUT_MS = 5 * 60_000;
const MAX_EXCHANGES = 500;

/** Même refus pour une partie inconnue et pour une autre école (rien ne fuit) */
export const DUEL_NOT_FOUND = "Ce défi n'existe pas, ou il vient d'une autre école.";

const MESSAGES = {
	notFound: DUEL_NOT_FOUND,
	expired: 'Ce défi a expiré.',
	full: 'Cette partie a déjà deux joueurs.',
	noSchool: 'Il faut être rattaché à une école pour défier un camarade.',
	notStudent: 'Seuls les élèves jouent en duel.',
	consent: 'Consentement parental requis pour jouer aux jeux. Voir avec l’enseignant.',
	tooMany: 'Trop de parties en cours : 3 au plus par élève.',
	tooManyJoin: 'Toi ou ton camarade avez déjà 3 parties en cours.',
	tooLong: 'Plus de question possible : il faut deviner.',
	stale: 'La partie a bougé : elle a été relue.',
	notStarted: "La partie n'a pas encore commencé.",
	gameOver: 'La partie est finie.',
	notYourTurn: "Ce n'est pas ton tour.",
	wrongPhase: "Ce coup n'est pas possible maintenant.",
	notInGrid: "Cette carte n'est pas dans la grille."
} as const;

const playerSchema = z.union([z.literal(0), z.literal(1)]);

/** Le pack en base (identifiant SQL, `polonais_duels_pack_check`) et dans le code (`DuelPackId`) */
const DB_PACKS = {
	'entiers-2-99': 'integers_2_99',
	fractions: 'fractions',
	figures: 'figures',
	courbes: 'courbes'
} as const satisfies Record<DuelPackId, string>;

const storedPackSchema = z
	.enum([DB_PACKS['entiers-2-99'], DB_PACKS.fractions, DB_PACKS.figures, DB_PACKS.courbes])
	.transform(
		(value): DuelPackId => DUEL_PACK_IDS.find((pack) => DB_PACKS[pack] === value) ?? DEFAULT_PACK
	);

/** Les lectures de la base, pour le pack de la partie */
function storedSchemas(pack: PackId) {
	const card = z
		.number()
		.int()
		.refine((value) => isPackCard(pack, value), 'carte hors du pack');

	/** Une question lue en base : ramenée à celle de la liste du pack, sinon refusée */
	const question = z.unknown().transform((value, ctx): Question => {
		const listed =
			typeof value === 'object' && value !== null && 'kind' in value
				? questionFromKey(String(questionKey(value as Question)), pack)
				: undefined;
		if (!listed) {
			ctx.addIssue({ code: 'custom', message: 'question hors de la liste' });
			return z.NEVER;
		}
		return listed;
	});

	return {
		question,
		grid: z
			.array(card)
			.length(GRID_SIZE)
			.refine((grid) => new Set(grid).size === grid.length, 'cartes en double'),
		exchanges: z
			.array(
				z.object({
					asker: playerSchema,
					question,
					given: z.boolean(),
					truth: z.boolean()
				})
			)
			.max(MAX_EXCHANGES),
		trap: z
			.array(
				z.object({
					card,
					afterExchange: z.number().int().min(0).max(MAX_EXCHANGES).nullable()
				})
			)
			.max(GRID_SIZE)
	};
}

// Functions
function other(player: PlayerIndex): PlayerIndex {
	return player === 0 ? 1 : 0;
}

/** Hasard du serveur : réel dans [0, 1[, tiré par crypto */
function cryptoRandom(): number {
	return crypto.getRandomValues(new Uint32Array(1))[0] / 2 ** 32;
}

function parseStored<T>(schema: z.ZodType<T>, value: unknown, what: string): T {
	const result = schema.safeParse(value);
	// Une ligne illisible vient d'un défaut du serveur, jamais d'un élève : 500
	if (!result.success) throw new Error(`[polonais] ${what} illisible : ${result.error.message}`);
	return result.data;
}

/** Le profil de l'utilisateur, relu en base : rôle, école, consentement */
async function readProfile(actors: DuelActors) {
	const { data, error } = await actors.service
		.from('profiles')
		.select('id, role, school_id, consent_required, consent_granted_at, consent_grace_period_ends')
		.eq('id', actors.userId)
		.single();
	if (error || !data) throw new Error(`[polonais] profil illisible : ${error?.message}`);
	return data;
}

type Profile = Awaited<ReturnType<typeof readProfile>>;

/** Élève d'une école ; le consentement seulement pour ce qui écrit */
function requireStudentOfSchool(profile: Profile, needsConsent: boolean): string {
	if (profile.role !== 'student') throw new DuelError(403, MESSAGES.notStudent);
	if (needsConsent && !hasValidConsent(profile)) throw new DuelError(403, MESSAGES.consent);
	if (!profile.school_id) throw new DuelError(403, MESSAGES.noSchool);
	return profile.school_id;
}

async function firstNameOf(actors: DuelActors, studentId: string): Promise<string> {
	const { data } = await actors.service
		.from('profiles')
		.select('firstname')
		.eq('id', studentId)
		.single();
	return data?.firstname?.trim() || 'Un camarade';
}

/** Termine les parties sans coup depuis 5 minutes (D12) et annonce chacune */
async function settle(actors: DuelActors, duelIds: string[]): Promise<void> {
	if (duelIds.length === 0) return;
	// Celles qui vont finir : seules elles sont annoncées, pas les fins plus anciennes
	const cutoff = new Date(Date.now() - DUEL_TIMEOUT_MS).toISOString();
	const { data: late, error: lateError } = await actors.service
		.from('polonais_duels')
		.select('id')
		.in('id', duelIds)
		.eq('status', 'playing')
		.lt('last_move_at', cutoff);
	if (lateError) throw new Error(`[polonais] délai non vérifié : ${lateError.message}`);
	if (!late || late.length === 0) return;

	const lateIds = late.map((d) => d.id);
	const { error } = await actors.service.rpc('polonais_duels_settle', { p_duel_ids: lateIds });
	if (error) throw new Error(`[polonais] délai non vérifié : ${error.message}`);

	const { data: finished } = await actors.service
		.from('polonais_duels')
		.select('id, version')
		.in('id', lateIds)
		.eq('end_reason', 'timeout');
	for (const duel of finished ?? []) {
		await actors.announce(duel.id, 'moved', { version: duel.version });
	}
}

async function load(actors: DuelActors, duelId: string): Promise<Loaded | null> {
	const { data: duel, error } = await actors.service
		.from('polonais_duels')
		.select('*')
		.eq('id', duelId)
		.maybeSingle();
	if (error) throw new Error(`[polonais] partie illisible : ${error.message}`);
	if (!duel) return null;
	const { data: players, error: playersError } = await actors.service
		.from('polonais_duel_players')
		.select('player, student_id, trap')
		.eq('duel_id', duelId);
	if (playersError) throw new Error(`[polonais] joueurs illisibles : ${playersError.message}`);
	const pack = parseStored(storedPackSchema, duel.pack, 'pack');
	const stored = storedSchemas(pack);
	return {
		duel,
		pack,
		grid: parseStored(stored.grid, duel.grid, 'grille'),
		exchanges: parseStored(stored.exchanges, duel.exchanges, 'échanges'),
		pendingQuestion:
			duel.pending_question === null
				? null
				: parseStored(stored.question, duel.pending_question, 'question'),
		players: (players ?? []).map((p) => ({
			player: parseStored(playerSchema, p.player, 'place'),
			studentId: p.student_id,
			trap: parseStored(stored.trap, p.trap, 'trappe')
		}))
	};
}

async function readSecrets(actors: DuelActors, duelId: string): Promise<[number, number]> {
	const { data, error } = await actors.service
		.from('polonais_duel_secrets')
		.select('player, card')
		.eq('duel_id', duelId);
	if (error) throw new Error(`[polonais] Polonais illisibles : ${error.message}`);
	const of = (player: PlayerIndex) => data?.find((s) => s.player === player)?.card;
	const secrets = [of(0), of(1)];
	if (secrets[0] === undefined || secrets[1] === undefined) {
		throw new Error('[polonais] Polonais absents');
	}
	return [secrets[0], secrets[1]];
}

/** L'état de l'arbitre, rebâti depuis la base (grille et Polonais revérifiés) */
function gameState(loaded: Loaded, secrets: [number, number]): GameState {
	// newGame refuse des Polonais hors de la grille ou égaux : la base ne le vérifie pas
	const base = newGame(loaded.grid, secrets, loaded.pack);
	const trapOf = (player: PlayerIndex) =>
		loaded.players.find((p) => p.player === player)?.trap ?? [];
	const { duel } = loaded;
	return {
		...base,
		turn: parseStored(playerSchema, duel.turn, 'tour'),
		phase: parseStored(
			z.enum(['asking', 'answering', 'trapping', 'finished']),
			duel.phase,
			'phase'
		),
		pendingQuestion: loaded.pendingQuestion,
		exchanges: loaded.exchanges,
		trap: [trapOf(0), trapOf(1)],
		outcome: null
	};
}

function deadlineOf(duel: DuelRow): string | null {
	if (duel.status !== 'playing' || !duel.last_move_at) return null;
	return new Date(new Date(duel.last_move_at).getTime() + DUEL_TIMEOUT_MS).toISOString();
}

async function view(actors: DuelActors, loaded: Loaded, me: PlayerIndex): Promise<DuelView> {
	const { duel } = loaded;
	const secrets = await readSecrets(actors, duel.id);
	const state = gameState(loaded, secrets);
	const opponent = loaded.players.find((p) => p.player === other(me));
	const status = parseStored(z.enum(['waiting', 'playing', 'finished']), duel.status, 'statut');

	let end: DuelEnd | null = null;
	if (status === 'finished') {
		const winner = parseStored(playerSchema, duel.winner, 'gagnant');
		const reason = parseStored(
			z.enum(['found', 'wrong_guess', 'timeout', 'resigned']),
			duel.end_reason,
			'raison'
		);
		const mine = loaded.players.find((p) => p.player === me);
		end = {
			winner,
			reason,
			opponentSecret: secrets[other(me)],
			wrongTraps: wrongTraps(state, me),
			reward:
				winner === me && duelEndRewards(reason) && mine
					? await duelRewardOf(actors.service, duel.id, mine.studentId)
					: null
		};
	}

	return {
		kind: 'duel',
		duelId: duel.id,
		pack: loaded.pack,
		status,
		version: duel.version,
		grid: [...state.grid],
		me,
		opponentFirstName: opponent ? await firstNameOf(actors, opponent.studentId) : null,
		turn: state.turn,
		phase: state.phase,
		pendingQuestion: state.pendingQuestion,
		exchanges: [...state.exchanges],
		trap: [...state.trap[me]],
		mySecret: secrets[me],
		expiresAt: status === 'waiting' ? duel.expires_at : null,
		deadline: deadlineOf(duel),
		end
	};
}

function playerOf(loaded: Loaded, userId: string): PlayerIndex | null {
	return loaded.players.find((p) => p.studentId === userId)?.player ?? null;
}

/**
 * Une partie où joue l'utilisateur, délai de 5 minutes constaté. Ni joueur, ni
 * partie : le refus « introuvable » (aucune différence visible).
 */
async function loadAsPlayer(
	actors: DuelActors,
	duelId: string
): Promise<{ loaded: Loaded; me: PlayerIndex }> {
	let loaded = await load(actors, duelId);
	const me = loaded ? playerOf(loaded, actors.userId) : null;
	if (!loaded || me === null) throw new DuelError(404, MESSAGES.notFound);
	if (loaded.duel.status === 'playing') {
		await settle(actors, [duelId]);
		loaded = await load(actors, duelId);
		if (!loaded) throw new DuelError(404, MESSAGES.notFound);
	}
	return { loaded, me };
}

/** L'invitation ouverte d'un élève, avec son pack, s'il en a une */
async function openInvitationOf(
	actors: DuelActors
): Promise<{ duelId: string; pack: DuelPackId } | null> {
	const { data, error } = await actors.service
		.from('polonais_duel_players')
		.select('duel_id, polonais_duels!inner(status, expires_at, pack)')
		.eq('student_id', actors.userId)
		.eq('player', 0)
		.eq('polonais_duels.status', 'waiting')
		.gt('polonais_duels.expires_at', new Date().toISOString());
	if (error) throw new Error(`[polonais] invitations illisibles : ${error.message}`);
	const open = data?.[0];
	if (!open) return null;
	return {
		duelId: open.duel_id,
		pack: parseStored(storedPackSchema, open.polonais_duels.pack, 'pack')
	};
}

/** Traduit un refus de la garde d'inscription (messages sans accent) */
function guardError(message: string, code: string | undefined, joining: boolean): DuelError | null {
	if (code === '23505') return new DuelError(409, MESSAGES.full);
	if (message.includes('polonais_other_school')) return new DuelError(404, MESSAGES.notFound);
	if (message.includes('polonais_not_student')) return new DuelError(403, MESSAGES.notStudent);
	if (message.includes('polonais_too_many_duels')) {
		// En rejoignant, la limite peut être celle du créateur : la garde ne dit pas laquelle
		return new DuelError(409, joining ? MESSAGES.tooManyJoin : MESSAGES.tooMany, {
			code: 'too_many_duels'
		});
	}
	return null;
}

/**
 * Constate les 5 minutes (D12) dans les parties en cours de ces élèves, avec
 * annonce, avant que la garde de la base ne le fasse sans rien annoncer.
 */
async function settleDuelsOf(actors: DuelActors, studentIds: string[]): Promise<void> {
	const { data, error } = await actors.service
		.from('polonais_duel_players')
		.select('duel_id, polonais_duels!inner(status)')
		.in('student_id', studentIds)
		.eq('polonais_duels.status', 'playing');
	if (error) throw new Error(`[polonais] parties illisibles : ${error.message}`);
	await settle(actors, [...new Set((data ?? []).map((d) => d.duel_id))]);
}

/** La plus tardive des deux dates : jamais avant ce que la base a déjà écrit */
function notBefore(now: Date, iso: string | null): string {
	if (!iso) return now.toISOString();
	return new Date(Math.max(now.getTime(), new Date(iso).getTime())).toISOString();
}

/**
 * Créer une invitation (D13 : une heure, une à la fois) avec le pack choisi
 * (D29). Un élève qui en a déjà une ouverte la retrouve, avec SON pack : la
 * réponse le rend, pour que l'écran le dise s'il diffère du pack choisi.
 */
export async function createDuel(
	actors: DuelActors,
	pack: DuelPackId = DEFAULT_PACK
): Promise<{ duelId: string; existing: boolean; pack: DuelPackId }> {
	const schoolId = requireStudentOfSchool(await readProfile(actors), true);

	const existing = await openInvitationOf(actors);
	if (existing) return { ...existing, existing: true };
	await settleDuelsOf(actors, [actors.userId]);

	const random = actors.random ?? cryptoRandom;
	const grid = drawGrid(random, pack);
	const secrets = drawSecrets(grid, random);

	const { data: duel, error } = await actors.service
		.from('polonais_duels')
		.insert({ school_id: schoolId, grid, pack: DB_PACKS[pack] })
		.select('id')
		.single();
	if (error || !duel) throw new Error(`[polonais] partie non créée : ${error?.message}`);

	const { error: secretsError } = await actors.service.from('polonais_duel_secrets').insert([
		{ duel_id: duel.id, player: 0, card: secrets[0] },
		{ duel_id: duel.id, player: 1, card: secrets[1] }
	]);
	const { error: playerError } = secretsError
		? { error: secretsError }
		: await actors.service
				.from('polonais_duel_players')
				.insert({ duel_id: duel.id, player: 0, student_id: actors.userId });

	if (secretsError || playerError) {
		// Pas de partie sans créateur (les Polonais partent avec, CASCADE)
		const { error: deleteError } = await actors.service
			.from('polonais_duels')
			.delete()
			.eq('id', duel.id);
		// Échec : la partie sans créateur reste jusqu'à la purge de nuit (invitation expirée)
		if (deleteError) logger.error('[polonais] partie orpheline :', deleteError);
		const message = (secretsError ?? playerError)?.message ?? '';
		// Deux demandes simultanées : la seconde retrouve l'invitation de la première
		if (message.includes('polonais_one_invitation')) {
			const again = await openInvitationOf(actors);
			if (again) return { ...again, existing: true };
		}
		const known = guardError(message, (secretsError ?? playerError)?.code, false);
		if (known) throw known;
		throw new Error(`[polonais] invitation non créée : ${message}`);
	}
	return { duelId: duel.id, existing: false, pack };
}

/**
 * Lire une partie. Un joueur la voit (son Polonais, sa trappe) ; un élève de
 * la même école qui n'y joue pas voit l'invitation tant qu'elle est ouverte.
 */
export async function readDuel(
	actors: DuelActors,
	duelId: string
): Promise<DuelView | InvitationView> {
	const loaded = await load(actors, duelId);
	if (loaded && playerOf(loaded, actors.userId) !== null) {
		const { loaded: fresh, me } = await loadAsPlayer(actors, duelId);
		return view(actors, fresh, me);
	}

	// Pas joueur : l'école d'abord, avant de dire quoi que ce soit (pas de prénom)
	const profile = await readProfile(actors);
	if (
		!loaded ||
		profile.role !== 'student' ||
		!profile.school_id ||
		profile.school_id !== loaded.duel.school_id
	) {
		throw new DuelError(404, MESSAGES.notFound);
	}
	if (loaded.duel.status !== 'waiting') throw new DuelError(409, MESSAGES.full);
	if (new Date(loaded.duel.expires_at).getTime() <= Date.now()) {
		throw new DuelError(410, MESSAGES.expired);
	}
	const creator = loaded.players.find((p) => p.player === 0);
	if (!creator) throw new DuelError(410, MESSAGES.expired);
	return {
		kind: 'invitation',
		duelId,
		pack: loaded.pack,
		creatorFirstName: await firstNameOf(actors, creator.studentId),
		expiresAt: loaded.duel.expires_at
	};
}

/** Rejoindre une invitation de son école : la partie démarre (garde de la base) */
export async function joinDuel(actors: DuelActors, duelId: string): Promise<DuelView> {
	const loaded = await load(actors, duelId);
	if (loaded && playerOf(loaded, actors.userId) !== null) {
		const { loaded: fresh, me } = await loadAsPlayer(actors, duelId);
		return view(actors, fresh, me);
	}

	const profile = await readProfile(actors);
	// L'école avant tout autre refus : une autre école ne sait rien de la partie
	if (
		!loaded ||
		profile.role !== 'student' ||
		!profile.school_id ||
		profile.school_id !== loaded.duel.school_id
	) {
		throw new DuelError(404, MESSAGES.notFound);
	}
	requireStudentOfSchool(profile, true);
	if (loaded.duel.status !== 'waiting') throw new DuelError(409, MESSAGES.full);
	if (new Date(loaded.duel.expires_at).getTime() <= Date.now()) {
		throw new DuelError(410, MESSAGES.expired);
	}

	const creator = loaded.players.find((p) => p.player === 0);
	await settleDuelsOf(actors, creator ? [actors.userId, creator.studentId] : [actors.userId]);

	const { error } = await actors.service
		.from('polonais_duel_players')
		.insert({ duel_id: duelId, player: 1, student_id: actors.userId });
	if (error) {
		// Double envoi : la première demande l'a déjà fait entrer
		const mine = await load(actors, duelId);
		if (mine && playerOf(mine, actors.userId) !== null) {
			const { loaded: fresh, me } = await loadAsPlayer(actors, duelId);
			return view(actors, fresh, me);
		}
		const known = guardError(error.message, error.code, true);
		if (known) throw known;
		if (error.message.includes('polonais_invitation_closed')) {
			// Fermée entre la lecture et l'insertion : prise, ou expirée
			const again = await load(actors, duelId);
			if (again && again.duel.status !== 'waiting') throw new DuelError(409, MESSAGES.full);
			throw new DuelError(410, MESSAGES.expired);
		}
		throw new Error(`[polonais] arrivée non enregistrée : ${error.message}`);
	}

	const joined = await load(actors, duelId);
	if (!joined) throw new DuelError(404, MESSAGES.notFound);
	await actors.announce(duelId, 'moved', { version: joined.duel.version });
	return view(actors, joined, 1);
}

function refusal(result: Extract<MoveResult, { ok: false }>): DuelError {
	switch (result.error) {
		case 'not_your_turn':
			return new DuelError(409, MESSAGES.notYourTurn, { code: 'not_your_turn' });
		case 'wrong_phase':
			return new DuelError(409, MESSAGES.wrongPhase, { code: 'wrong_phase' });
		case 'game_over':
			return new DuelError(409, MESSAGES.gameOver, { code: 'game_over' });
		case 'not_in_grid':
			return new DuelError(400, MESSAGES.notInGrid, { code: 'not_in_grid' });
	}
}

/** Jouer un coup. La partie n'est écrite que si elle n'a pas bougé entre-temps */
export async function playMove(
	actors: DuelActors,
	duelId: string,
	move: DuelMove
): Promise<DuelView> {
	// Joueur d'abord (une autre école lit « introuvable »), consentement ensuite
	const { loaded, me } = await loadAsPlayer(actors, duelId);
	if (!hasValidConsent(await readProfile(actors))) throw new DuelError(403, MESSAGES.consent);

	const { duel } = loaded;
	if (duel.status === 'waiting') throw new DuelError(409, MESSAGES.notStarted, { code: 'waiting' });
	if (duel.status === 'finished') {
		throw new DuelError(409, MESSAGES.gameOver, { code: 'game_over' });
	}
	if (move.version !== duel.version) {
		throw new DuelError(409, MESSAGES.stale, { code: 'stale' });
	}

	const now = actors.now?.() ?? new Date();
	// Jamais avant le dernier coup ni le départ (horloges de l'app et de la base)
	const at = notBefore(now, duel.last_move_at);
	let update: Database['public']['Tables']['polonais_duels']['Update'];
	if (move.type === 'resign') {
		update = {
			status: 'finished',
			phase: 'finished',
			pending_question: null,
			winner: other(me),
			end_reason: 'resigned',
			finished_at: at
		};
	} else {
		if (move.type === 'ask' && !questionFromKey(questionKey(move.question), loaded.pack)) {
			// Une question de la liste du pack DE LA PARTIE seulement (D5, D29) : la route
			// accepte celles de tous les packs, faute de connaître la partie
			throw new DuelError(400, 'Question inconnue.', { code: 'unknown_question' });
		}
		// Au-delà, la partie deviendrait illisible (bornes de lecture)
		if (move.type === 'ask' && loaded.exchanges.length >= MAX_EXCHANGES) {
			throw new DuelError(409, MESSAGES.tooLong, { code: 'too_long' });
		}
		const state = gameState(loaded, await readSecrets(actors, duelId));
		const result = applyMove(state, me, move, loaded.pack);
		if (!result.ok) throw refusal(result);
		const next = result.state;
		update = {
			turn: next.turn,
			phase: next.phase,
			pending_question: next.pendingQuestion === null ? null : toJson(next.pendingQuestion),
			exchanges: toJson(next.exchanges),
			...(next.outcome
				? {
						status: 'finished',
						winner: next.outcome.winner,
						end_reason: next.outcome.reason,
						finished_at: at
					}
				: {})
		};
	}

	const { data: written, error } = await actors.service
		.from('polonais_duels')
		.update({ ...update, version: duel.version + 1, last_move_at: at })
		.eq('id', duelId)
		.eq('status', 'playing')
		.eq('version', duel.version)
		// D12 : au-delà des 5 minutes, le coup arrive trop tard
		.gt('last_move_at', new Date(now.getTime() - DUEL_TIMEOUT_MS).toISOString())
		.select('id');
	if (error) throw new Error(`[polonais] coup non enregistré : ${error.message}`);
	if (!written || written.length !== 1) {
		// Coup concurrent, ou délai écoulé : la partie est relue (et terminée s'il le faut)
		await settle(actors, [duelId]);
		throw new DuelError(409, MESSAGES.stale, { code: 'stale' });
	}

	const fresh = await load(actors, duelId);
	if (!fresh) throw new DuelError(404, MESSAGES.notFound);
	await creditDuelWinner(actors, fresh);
	await actors.announce(duelId, 'moved', { version: fresh.duel.version });
	return view(actors, fresh, me);
}

/**
 * Lot 6 (D41) : la gidouille du gagnant d'une partie jouée jusqu'au bout. Appelée par le seul
 * coup qui a fini la partie (écriture gardée par la version) : jamais deux fois. Le gagnant
 * peut être l'autre (devinette fausse) ; il lit le résultat en rechargeant sa partie.
 */
async function creditDuelWinner(actors: DuelActors, loaded: Loaded): Promise<void> {
	const { duel } = loaded;
	if (duel.status !== 'finished' || duel.winner === null || duel.end_reason === null) return;
	const reason = z.enum(['found', 'wrong_guess', 'timeout', 'resigned']).safeParse(duel.end_reason);
	if (!reason.success || !duelEndRewards(reason.data)) return;
	const winner = loaded.players.find((p) => p.player === duel.winner);
	if (!winner) return;
	// Sur une devinette fausse, le gagnant n'est pas celui qui joue : son consentement n'a pas
	// été relu par `playMove` (audit du lot 6)
	if (!hasValidConsent(await readProfile({ ...actors, userId: winner.studentId }))) return;
	await creditCacheCacheWin({
		service: actors.service,
		studentId: winner.studentId,
		schoolId: duel.school_id,
		gameId: duel.id,
		value: duelRewardValue(loaded.pack)
	});
}

function applyMove(
	state: GameState,
	me: PlayerIndex,
	move: Exclude<DuelMove, { type: 'resign' }>,
	pack: PackId
): MoveResult {
	switch (move.type) {
		case 'ask': {
			// Toujours la question de la liste, jamais l'objet reçu
			const listed = questionFromKey(questionKey(move.question), pack);
			return listed ? ask(state, me, listed) : { ok: false, error: 'wrong_phase' };
		}
		case 'answer':
			return answer(state, me, move.value);
		case 'end_turn':
			return endTurn(state, me);
		case 'guess':
			return guess(state, me, move.card);
	}
}

/**
 * Ma trappe : l'ensemble des cartes passées à la trappe, tel que l'écran le
 * montre. L'arbitre date chaque carte ajoutée (bilan de fin, D4). Ce n'est pas
 * un coup : ni version, ni annonce, ni délai (D12).
 */
export async function setTrap(
	actors: DuelActors,
	duelId: string,
	cards: number[]
): Promise<DuelView> {
	const { loaded, me } = await loadAsPlayer(actors, duelId);
	if (!hasValidConsent(await readProfile(actors))) throw new DuelError(403, MESSAGES.consent);
	if (loaded.duel.status === 'waiting') {
		throw new DuelError(409, MESSAGES.notStarted, { code: 'waiting' });
	}
	if (loaded.duel.status === 'finished') {
		throw new DuelError(409, MESSAGES.gameOver, { code: 'game_over' });
	}

	let state = gameState(loaded, await readSecrets(actors, duelId));
	const wanted = new Set(cards);
	for (const mark of state.trap[me]) {
		if (wanted.has(mark.card)) continue;
		const result = untrap(state, me, mark.card);
		if (!result.ok) throw refusal(result);
		state = result.state;
	}
	for (const card of wanted) {
		const result = trap(state, me, card);
		if (!result.ok) throw refusal(result);
		state = result.state;
	}

	const { data: written, error } = await actors.service
		.from('polonais_duel_players')
		// Limite connue : une fin concurrente (devinette de l'autre) peut précéder cette
		// écriture ; seule la trappe du joueur change, le bilan la relit tel quel.
		.update({ trap: toJson(state.trap[me]) })
		.eq('duel_id', duelId)
		.eq('player', me)
		.eq('student_id', actors.userId)
		.select('player');
	if (error) throw new Error(`[polonais] trappe non enregistrée : ${error.message}`);
	if (!written || written.length !== 1) throw new DuelError(404, MESSAGES.notFound);

	const fresh = await load(actors, duelId);
	if (!fresh) throw new DuelError(404, MESSAGES.notFound);
	return view(actors, fresh, me);
}

/** « Tes défis en cours » (D20) : l'invitation ouverte et les parties en cours */
export async function listMyDuels(actors: DuelActors): Promise<DuelSummary[]> {
	// Seulement les parties ouvertes : les finies (gardées 30 jours) n'allongent pas la requête
	const { data: mine, error } = await actors.service
		.from('polonais_duel_players')
		.select('duel_id, player, polonais_duels!inner(status)')
		.eq('student_id', actors.userId)
		.in('polonais_duels.status', ['waiting', 'playing']);
	if (error) throw new Error(`[polonais] parties illisibles : ${error.message}`);
	const ids = (mine ?? []).map((m) => m.duel_id);
	if (ids.length === 0) return [];
	await settle(actors, ids);

	const { data: duels, error: duelsError } = await actors.service
		.from('polonais_duels')
		.select('*')
		.in('id', ids)
		.in('status', ['waiting', 'playing'])
		.order('created_at', { ascending: false });
	if (duelsError) throw new Error(`[polonais] parties illisibles : ${duelsError.message}`);
	const open = (duels ?? []).filter(
		(d) => d.status === 'playing' || new Date(d.expires_at).getTime() > Date.now()
	);
	if (open.length === 0) return [];

	const { data: opponents, error: opponentsError } = await actors.service
		.from('polonais_duel_players')
		.select('duel_id, student_id')
		.in(
			'duel_id',
			open.map((d) => d.id)
		)
		.neq('student_id', actors.userId);
	if (opponentsError) throw new Error(`[polonais] joueurs illisibles : ${opponentsError.message}`);

	const summaries: DuelSummary[] = [];
	for (const duel of open) {
		const me = parseStored(playerSchema, mine?.find((m) => m.duel_id === duel.id)?.player, 'place');
		const opponent = opponents?.find((o) => o.duel_id === duel.id);
		const turn = parseStored(playerSchema, duel.turn, 'tour');
		// Doit jouer : le questionneur, ou l'autre pendant la phase de réponse
		const toPlay = duel.phase === 'answering' ? other(turn) : turn;
		summaries.push({
			duelId: duel.id,
			pack: parseStored(storedPackSchema, duel.pack, 'pack'),
			status: duel.status === 'playing' ? 'playing' : 'waiting',
			opponentFirstName: opponent ? await firstNameOf(actors, opponent.student_id) : null,
			myTurn: duel.status === 'playing' && toPlay === me,
			expiresAt: duel.status === 'waiting' ? duel.expires_at : null,
			deadline: deadlineOf(duel)
		});
	}
	return summaries;
}
