import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { insertSystemNotification } from '#lib/server/notifications.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { completerParticipant, fetchParticipants } from './participants';
import { createServerLogger } from '#lib/utils/logger.ts';
import { fetchPeerProfiles } from '#lib/utils/peer-profiles.ts';

const logger = createServerLogger('server/marketplace/helpers');

// ============================================================================
// PROFILE HELPERS
// ============================================================================

/**
 * Adds a `username` field (firstname + lastname) to profile objects
 * returned by Supabase joins. The DB has firstname/lastname but
 * marketplace components expect a `username` field.
 */
export function addUsername<T extends Record<string, unknown>>(
	profile: T & { firstname?: string; lastname?: string }
): T & { username: string } {
	const firstname = (profile.firstname as string) || '';
	const lastname = (profile.lastname as string) || '';
	return { ...profile, username: `${firstname} ${lastname}`.trim() || 'Anonyme' };
}

/**
 * Transforms all profile relations in a marketplace record to include username.
 * Handles common relation names: creator, proposer, initiator, partner, sender.
 */
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function enrichWithUsernames<T extends Record<string, any>>(record: T): T {
	const profileKeys = [
		'creator',
		'proposer',
		'initiator',
		'partner',
		'sender',
		'offer_by_profile'
	] as const;
	// eslint-disable-next-line @typescript-eslint/no-explicit-any
	const result = { ...record } as any;
	for (const key of profileKeys) {
		if (result[key] && typeof result[key] === 'object' && !Array.isArray(result[key])) {
			result[key] = addUsername(result[key]);
		}
	}
	return result;
}

/**
 * Les clés de profil et l'identifiant qui les porte.
 *
 * ⚠️ Miroir de `profileKeys` ci-dessus : ajouter une relation de profil sans
 * l'ajouter ici la laisserait sans nom après le retrait de
 * `Anyone can view profiles for leaderboard`.
 */
const CLES_PARTICIPANTS = {
	creator: 'creator_id',
	proposer: 'proposer_id',
	initiator: 'initiator_id',
	partner: 'partner_id',
	sender: 'sender_id',
	offer_by_profile: 'offer_by'
} as const;

/**
 * Pose la fiche (prénom, nom, avatar) des élèves que la jointure n'a pas rendus et que
 * l'appelant a le droit de voir : camarade, ami. Les autres restent sans fiche.
 *
 * Une panne dégrade l'affichage du nom, elle ne ferme pas la page.
 */
export async function fillPeerProfiles<T extends Record<string, unknown>>(
	supabase: SupabaseClient<Database>,
	records: T[]
): Promise<T[]> {
	const relations = Object.entries(CLES_PARTICIPANTS);
	const manquants = records.flatMap((record) =>
		relations.flatMap(([cle, cleId]) => {
			const id = record[cleId];
			return !record[cle] && typeof id === 'string' ? [id] : [];
		})
	);
	const { data, error } = await fetchPeerProfiles(supabase, manquants);
	if (error) logger.error('Fiches des participants illisibles :', error);
	const fiches = new Map((data ?? []).map((fiche) => [fiche.id, fiche]));
	if (fiches.size === 0) return records;

	return records.map((record) => {
		const sortie: Record<string, unknown> = { ...record };
		for (const [cle, cleId] of relations) {
			const fiche = sortie[cle] ? undefined : fiches.get(String(sortie[cleId]));
			if (fiche) {
				const { id, firstname, lastname, avatar_url } = fiche;
				sortie[cle] = { id, firstname, lastname, avatar_url };
			}
		}
		return sortie as T;
	});
}

/**
 * Comme `enrichWithUsernames`, mais comble ce que la RLS a masqué.
 *
 * ⚠️ Le marché est à l'échelle de l'ÉCOLE, alors qu'un élève ne lit plus que
 * lui-même, ses camarades ACTIFS, ses amis et ses co-participants. La jointure
 * `creator:creator_id(...)` rend donc `null` pour presque tout le monde — sans
 * erreur, et l'affichage retombe sur « Anonyme ».
 *
 * Mesuré avant d'écrire ceci : 949 couples annonce × élève sur 1040, et 10
 * propositions sur 31.
 *
 * Priorité à la jointure, puis à la fiche (camarade, ami) : elles rendent le nom
 * que l'intéressé a déjà le droit de voir. La fonction bornée du marché ne sert
 * qu'aux trous restants, et elle rend un nom pseudonymisé.
 */
export async function enrichWithParticipants<T extends Record<string, unknown>>(
	supabase: SupabaseClient<Database>,
	rows: T[]
): Promise<T[]> {
	if (rows.length === 0) return rows;
	const records = await fillPeerProfiles(supabase, rows);

	const manquants: string[] = [];
	for (const record of records) {
		for (const [cle, cleId] of Object.entries(CLES_PARTICIPANTS)) {
			if (!record[cle] && typeof record[cleId] === 'string') {
				manquants.push(record[cleId] as string);
			}
		}
	}

	const annuaire = await fetchParticipants(supabase, manquants);

	return records.map((record) => {
		const sortie = { ...record } as Record<string, unknown>;
		for (const [cle, cleId] of Object.entries(CLES_PARTICIPANTS)) {
			const complete = completerParticipant(
				sortie[cle] as { id: string; username: string } | null,
				sortie[cleId] as string | null,
				annuaire
			);
			if (complete) sortie[cle] = complete;
		}
		return enrichWithUsernames(sortie as T);
	});
}

// ============================================================================
// CONSTANTS
// ============================================================================

/**
 * Default maximum number of trades a student can complete per day
 * Used when no class-specific configuration exists
 */
const DEFAULT_MAX_TRADES_PER_DAY = 10;

/** Plafond de `resolve_card_instances` par appel */
const RESOLVE_BATCH = 500;

/**
 * Default maximum number of active listings a student can have
 * Used when no class-specific configuration exists
 */
const DEFAULT_MAX_LISTINGS_PER_STUDENT = 5;

// vip_cards JSONB is Record<instanceId, { cardId, earnedAt, usedAt? }>
type VipCardsJson = Record<string, { cardId: string; earnedAt: string; usedAt?: string }>;

// ============================================================================
// CARD OWNERSHIP AND VALIDATION
// ============================================================================

/**
 * Validates that a student owns the specified cards, they are not used,
 * and not locked for another entity.
 * @param supabase Supabase client
 * @param studentId Student ID to check ownership for
 * @param cardIds Array of card IDs to validate
 * @param excludeEntityId If provided, locks for this entity are ignored
 *   (e.g. when updating an offer in an existing trade)
 * @returns true if student owns all cards and they are available
 */
export async function validateCardOwnership(
	supabase: SupabaseClient<Database>,
	studentId: string,
	cardIds: string[],
	excludeEntityId?: string
): Promise<boolean> {
	if (cardIds.length === 0) return true;

	// Get student's VIP cards from profile
	const { data: profile, error } = await supabase
		.from('profiles')
		.select('vip_cards')
		.eq('id', studentId)
		.single();

	if (error || !profile || !profile.vip_cards) {
		return false;
	}

	const ownedCards = profile.vip_cards as VipCardsJson;
	const ownedCardIds = new Set(Object.keys(ownedCards));

	// Check if all specified cards are owned and not used
	const allOwnedAndUnused = cardIds.every(
		(cardId) => ownedCardIds.has(cardId) && !ownedCards[cardId].usedAt
	);
	if (!allOwnedAndUnused) return false;

	// Check if any cards are locked in another listing/trade
	let query = supabase
		.from('marketplace_locked_cards')
		.select('card_instance_id')
		.in('card_instance_id', cardIds)
		.eq('student_id', studentId);

	if (excludeEntityId) {
		query = query.neq('locked_entity_id', excludeEntityId);
	}

	const { data: locks, error: locksError } = await query;

	if (locksError) {
		logger.error('Lecture impossible :', locksError);
		throw new Error(locksError.message);
	}

	return !locks || locks.length === 0;
}

// ============================================================================
// CARD LOCKING
// ============================================================================

/**
 * Locks cards for a specific entity (listing or trade)
 *
 * ⚠️ `lock_cards` est réservée au serveur (migration 20261003150000, Q131) :
 * l'appel passe par le client service. La RPC vérifie que chaque carte
 * appartient à `studentId` ; c'est à L'APPELANT de garantir que `studentId`
 * est l'utilisateur de la session et que l'entité est la sienne.
 *
 * @param studentId Student who owns the cards (identité de session)
 * @param cardIds Array of card IDs to lock
 * @param entityId ID of the listing or trade
 * @param lockType Type of entity locking the cards
 * @returns Success status and optional error message
 */
export async function lockCardsForEntity(
	studentId: string,
	cardIds: string[],
	entityId: string,
	lockType: 'listing' | 'trade'
): Promise<{ success: boolean; error?: string }> {
	if (cardIds.length === 0) {
		return { success: true };
	}

	const { data, error } = await createServiceRoleClient().rpc('lock_cards', {
		p_student_id: studentId,
		p_card_ids: cardIds,
		p_entity_id: entityId,
		p_lock_type: lockType
	});

	if (error) {
		return {
			success: false,
			error: error.message || 'Impossible de verrouiller les cartes'
		};
	}

	return { success: !!data };
}

/**
 * Unlocks all cards associated with an entity
 *
 * ⚠️ `unlock_cards` est réservée au serveur (Q131) et libère TOUTES les cartes
 * de l'entité, quel qu'en soit le propriétaire : l'appelant doit avoir vérifié
 * que l'utilisateur de la session a le droit d'agir sur cette entité.
 *
 * @param entityId ID of the listing or trade
 * @returns true if successful, false otherwise
 */
export async function unlockCardsForEntity(entityId: string): Promise<boolean> {
	const { data, error } = await createServiceRoleClient().rpc('unlock_cards', {
		p_entity_id: entityId
	});

	return !error && !!data;
}

/**
 * Traduit des identifiants d'INSTANCE de carte en identifiants de MODÈLE.
 *
 * `resolve_card_instances` est réservée au serveur (Q134) : l'appel passe par
 * le client service. Les identifiants doivent venir de lignes déjà lues sous
 * RLS par l'utilisateur (annonces, propositions), jamais de la requête.
 */
export async function resolveCardInstances(instanceIds: string[]) {
	const resolues: { instance_id: string; card_id: string }[] = [];
	// Par lots : au-delà de 500 identifiants, la fonction rend zéro ligne, sans erreur.
	for (let i = 0; i < instanceIds.length; i += RESOLVE_BATCH) {
		const { data, error } = await createServiceRoleClient().rpc('resolve_card_instances', {
			p_instance_ids: instanceIds.slice(i, i + RESOLVE_BATCH)
		});
		if (error) return { data: null, error };
		resolues.push(...(data ?? []));
	}
	return { data: resolues, error: null };
}

// ============================================================================
// TRADE LIMITS
// ============================================================================

/**
 * Checks if a student has reached their daily trade limit
 * @param supabase Supabase client
 * @param studentId Student ID to check
 * @returns true if under limit, false if at or over limit
 */
export async function checkDailyTradeLimit(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<boolean> {
	// Get student's class configuration
	const { data: classConfig, error: configError } = await supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', studentId)
		// Depuis le 2026-09-13, retirer un élève d'une classe l'ARCHIVE. Sans ce
		// filtre, la configuration lue est celle de son ancienne classe — et le
		// `.single()` levait dès qu'il avait une adhésion active ET une archivée.
		.eq('status', 'active')
		.single();

	if (configError || !classConfig) {
		return true; // Allow trading if we can't find class config
	}

	// Get marketplace config for the class
	const { data: config, error: marketplaceError } = await supabase
		.from('marketplace_config')
		.select('max_trades_per_day')
		.eq('class_id', classConfig.class_id)
		.single();

	if (marketplaceError || !config) {
		return true; // Allow trading if no specific config exists
	}

	const maxTrades = config.max_trades_per_day || DEFAULT_MAX_TRADES_PER_DAY;

	// Count today's completed trades
	const today = new Date();
	today.setHours(0, 0, 0, 0);

	const { count, error: countError } = await supabase
		.from('marketplace_trades')
		.select('*', { count: 'exact', head: true })
		.or(`initiator_id.eq.${studentId},partner_id.eq.${studentId}`)
		.eq('status', 'completed')
		.gte('completed_at', today.toISOString());

	if (countError) {
		return false;
	}

	return (count || 0) < maxTrades;
}

/**
 * Checks if a student has reached their active listings limit
 * @param supabase Supabase client
 * @param studentId Student ID to check
 * @returns true if under limit, false if at or over limit
 */
export async function checkActiveListingsLimit(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<boolean> {
	// Get student's class configuration
	const { data: classConfig, error: configError } = await supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', studentId)
		// Depuis le 2026-09-13, retirer un élève d'une classe l'ARCHIVE. Sans ce
		// filtre, la configuration lue est celle de son ancienne classe — et le
		// `.single()` levait dès qu'il avait une adhésion active ET une archivée.
		.eq('status', 'active')
		.single();

	if (configError || !classConfig) {
		return true; // Allow listing if we can't find class config
	}

	// Get marketplace config for the class
	const { data: config, error: marketplaceError } = await supabase
		.from('marketplace_config')
		.select('max_listings_per_student')
		.eq('class_id', classConfig.class_id)
		.single();

	if (marketplaceError || !config) {
		return true; // Allow listing if no specific config exists
	}

	const maxListings = config.max_listings_per_student || DEFAULT_MAX_LISTINGS_PER_STUDENT;

	// Count active listings
	const { count, error: countError } = await supabase
		.from('marketplace_listings')
		.select('*', { count: 'exact', head: true })
		.eq('creator_id', studentId)
		.eq('status', 'active');

	if (countError) {
		return false;
	}

	return (count || 0) < maxListings;
}

// ============================================================================
// MARKETPLACE STATUS
// ============================================================================

/**
 * Checks if marketplace is enabled for a student
 * @param supabase Supabase client
 * @param studentId Student ID to check
 * @returns true if marketplace is enabled, false otherwise
 */
export async function isMarketplaceEnabled(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<boolean> {
	// Use the RPC function to check if marketplace is enabled
	const { data, error } = await supabase.rpc('check_marketplace_enabled', {
		p_student_id: studentId
	});

	return !error && !!data;
}

// ============================================================================
// NOTIFICATIONS
// ============================================================================

/**
 * Creates a marketplace notification for a user
 * @param recipientId User ID to send notification to
 * @param type Type of marketplace notification
 * @param metadata Additional data for the notification
 */
export async function createMarketplaceNotification(
	recipientId: string,
	type:
		| 'proposal_received'
		| 'proposal_accepted'
		| 'proposal_rejected'
		| 'trade_offer'
		| 'trade_completed'
		| 'trade_cancelled',
	_metadata: Record<string, unknown>
): Promise<void> {
	// Map notification types to messages
	const messages: Record<typeof type, string> = {
		proposal_received: 'Vous avez reçu une nouvelle proposition',
		proposal_accepted: 'Votre proposition a été acceptée',
		proposal_rejected: 'Votre proposition a été refusée',
		trade_offer: "Vous avez reçu une nouvelle offre d'échange",
		trade_completed: 'Votre échange a été complété',
		trade_cancelled: 'Un échange a été annulé'
	};

	const actionUrls: Record<typeof type, string> = {
		proposal_received: '/dashboard/student/marketplace',
		proposal_accepted: '/dashboard/student/marketplace',
		proposal_rejected: '/dashboard/student/marketplace',
		trade_offer: '/dashboard/student/marketplace',
		trade_completed: '/dashboard/student/marketplace',
		trade_cancelled: '/dashboard/student/marketplace'
	};

	// Create the notification
	// type must be 'info'|'alert'|'announcement'|'reminder' (DB constraint)
	const { error: insertError } = await insertSystemNotification({
		target_user_ids: [recipientId],
		target_type: 'users',
		type: 'info',
		system_event_type: `marketplace_${type}`,
		title: 'Marketplace',
		message: messages[type],
		action_url: actionUrls[type],
		action_label: 'Voir',
		priority: 'normal'
	});
	if (insertError) {
		logger.error('[marketplace] Notification non créée :', insertError);
	}
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Gets the school ID for a student
 * @param supabase Supabase client
 * @param studentId Student ID
 * @returns School ID or null if not found
 */
export async function getStudentSchoolId(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('profiles')
		.select('school_id')
		.eq('id', studentId)
		.single();

	return error || !data ? null : data.school_id;
}

/**
 * Verifies that two users are friends
 * @param supabase Supabase client
 * @param userId1 First user ID
 * @param userId2 Second user ID
 * @returns true if users are friends, false otherwise
 */
export async function verifyFriendship(
	supabase: SupabaseClient<Database>,
	userId1: string,
	userId2: string
): Promise<boolean> {
	const { data, error } = await supabase
		.from('friendships')
		.select('id')
		.or(
			`and(requester_id.eq.${userId1},addressee_id.eq.${userId2}),and(requester_id.eq.${userId2},addressee_id.eq.${userId1})`
		)
		.eq('status', 'accepted')
		.limit(1);

	return !error && data && data.length > 0;
}

/**
 * Gets a student's current gidouilles balance
 * @param supabase Supabase client
 * @param studentId Student ID
 * @returns Gidouilles balance or 0 if error
 */
export async function getStudentGidouilles(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<number> {
	const { data, error } = await supabase
		.from('profiles')
		.select('gidouilles')
		.eq('id', studentId)
		.single();

	return error || !data ? 0 : data.gidouilles;
}

// ============================================================================
// LISTING ENRICHMENT
// ============================================================================

/**
 * Template data structure for card display
 */
export interface CardTemplateInfo {
	id: string;
	name: string;
	description: string;
	image_path: string | null;
	rarity: 'common' | 'rare' | 'epic' | 'legendary';
	category: string | null;
}

/**
 * Enriched card data for offered cards
 */
export interface OfferedCardInfo {
	id: string;
	template_id: string;
	template: CardTemplateInfo;
}

/**
 * Enriches marketplace listings with card template data
 * @param supabase Supabase client
 * @param listings Array of marketplace listings to enrich
 * @returns Enriched listings with offered_cards and wanted_templates populated
 */
export async function enrichListingsWithCardData<
	T extends {
		creator_id: string;
		offered_card_ids: string[] | null;
		wanted_card_template_ids: string[] | null;
	}
>(
	supabase: SupabaseClient<Database>,
	listings: T[]
): Promise<
	(T & {
		offered_cards?: OfferedCardInfo[];
		/** Au moins une carte offerte n'a pas pu être résolue : ne pas laisser croire l'offre complète. */
		offre_incomplete?: boolean;
		wanted_templates?: CardTemplateInfo[];
		/** Au moins un modèle DEMANDÉ n'a pas pu être résolu : la demande affichée est plus courte que la vraie. */
		demande_incomplete?: boolean;
	})[]
> {
	if (listings.length === 0) return listings;

	// Collect unique creator IDs and template IDs
	const creatorIds = new Set<string>();
	const wantedTemplateIds = new Set<string>();

	for (const listing of listings) {
		creatorIds.add(listing.creator_id);
		if (listing.wanted_card_template_ids) {
			for (const id of listing.wanted_card_template_ids) {
				wantedTemplateIds.add(id);
			}
		}
	}

	// Traduire les identifiants d'INSTANCE offerts en identifiants de MODÈLE.
	//
	// ⚠️ Par la RPC, PAS par `profiles.vip_cards` du vendeur. Depuis
	// `20260915580000`, l'acheteur ne lit plus le profil du vendeur — et une
	// lecture filtrée par la RLS ne rend AUCUNE erreur, elle rend zéro ligne.
	// La garde ci-dessous ne se serait donc jamais déclenchée : l'offre se
	// serait affichée VIDE, et l'élève aurait accepté un échange sans voir ce
	// qu'on lui propose. Mesuré : 5 annonces sur 13, invisibles pour 64 à 75
	// élèves sur 76.
	//
	// `resolve_card_instances` est SECURITY DEFINER et ne rend aucune colonne
	// de profil : seulement instance → modèle.
	const instancesOffertes = [
		...new Set(listings.flatMap((l) => (l.offered_card_ids as string[] | null) ?? []))
	];

	const { data: resolues, error: creatorsError } = await resolveCardInstances(instancesOffertes);

	// Une carte non résolue est SIGNALÉE, jamais retirée en silence (cf. la
	// construction de `offered_cards` plus bas).
	if (creatorsError) {
		logger.error('[marketplace] Cartes des vendeurs illisibles :', creatorsError);
		throw new Error(creatorsError.message);
	}

	// La correspondance instance → modèle, tous vendeurs confondus. La RPC ne
	// dit pas à qui appartient quoi, et l'affichage n'en a pas besoin : une
	// annonce porte déjà ses propres `offered_card_ids`.
	const instanceMap = new Map<string, string>();
	const offeredTemplateIds = new Set<string>();

	for (const ligne of resolues ?? []) {
		instanceMap.set(ligne.instance_id, ligne.card_id);
		offeredTemplateIds.add(ligne.card_id);
	}

	// Fetch all needed templates in one query
	const allTemplateIds = [...offeredTemplateIds, ...wantedTemplateIds];
	const templateMap = new Map<string, CardTemplateInfo>();

	if (allTemplateIds.length > 0) {
		const { data: templates, error: templatesError } = await supabase
			.from('vip_card_templates')
			.select('id, name, description, image_path, rarity, category')
			.in('id', allTemplateIds);

		if (templatesError) {
			logger.error('[marketplace] Modèles de cartes illisibles :', templatesError);
			throw new Error(templatesError.message);
		}

		if (templates) {
			for (const template of templates) {
				templateMap.set(template.id, {
					id: template.id,
					name: template.name,
					description: template.description,
					image_path: template.image_path,
					rarity: template.rarity as 'common' | 'rare' | 'epic' | 'legendary',
					category: template.category
				});
			}
		}
	}

	// ⚠️ Le repli « à l'échelle de l'école » a disparu, et ce n'est pas un
	// oubli : il relisait `profiles.vip_cards` de toute l'école avec le client
	// de l'élève, donc sous la même RLS que la lecture qu'il devait rattraper.
	// Il ne pouvait rien rattraper du tout. `resolve_card_instances` cherche
	// déjà dans TOUS les profils, côté serveur : ce qu'elle ne trouve pas
	// n'existe plus nulle part.
	const globalInstanceMap = instanceMap;

	// Une carte que plus personne ne détient — transférée, ou supprimée.
	const instancesIntrouvables = new Set(
		listings.flatMap((l) =>
			((l.offered_card_ids as string[] | null) ?? []).filter((id) => !globalInstanceMap.has(id))
		)
	);

	if (instancesIntrouvables.size > 0) {
		// Bruyant exprès : une offre incomplète est un problème de consentement,
		// pas un détail d'affichage.
		logger.warn(
			`[marketplace] ${instancesIntrouvables.size} carte(s) offerte(s) introuvable(s) — les annonces concernées seront marquées incomplètes.`
		);
	}

	// Enrich each listing
	return listings.map((listing) => {
		// Map offered card IDs to templates using global map
		//
		// ⚠️ `offreIncomplete` n'est pas cosmétique. Une carte qu'on n'arrive pas
		// à résoudre était RETIRÉE en silence : l'annonce s'affichait avec moins
		// de cartes qu'elle n'en contient, et l'élève acceptait un échange sur ce
		// qu'il voyait. Mieux vaut dire « offre incomplète » que mentir par
		// omission.
		const offeredCards: OfferedCardInfo[] = [];
		let offreIncomplete = false;
		if (listing.offered_card_ids) {
			for (const cardId of listing.offered_card_ids) {
				const templateId = globalInstanceMap.get(cardId);
				const template = templateId ? templateMap.get(templateId) : undefined;

				if (templateId && template) {
					offeredCards.push({
						id: cardId,
						template_id: templateId,
						template
					});
				} else {
					offreIncomplete = true;
				}
			}
		}

		// Get wanted templates
		// ⚠️ SYMÉTRIQUE de `offre_incomplete` ci-dessus, et pour la même raison :
		// un modèle demandé qui ne se résout pas disparaissait de l'annonce SANS
		// le dire. L'élève lisait donc une demande plus courte que la vraie, et
		// pouvait accepter en croyant devoir moins qu'il ne doit.
		const wantedTemplates: CardTemplateInfo[] = [];
		let demandeIncomplete = false;
		if (listing.wanted_card_template_ids) {
			for (const templateId of listing.wanted_card_template_ids) {
				const template = templateMap.get(templateId);
				if (template) {
					wantedTemplates.push(template);
				} else {
					demandeIncomplete = true;
				}
			}
		}

		return {
			...listing,
			offered_cards: offeredCards.length > 0 ? offeredCards : undefined,
			offre_incomplete: offreIncomplete || undefined,
			wanted_templates: wantedTemplates.length > 0 ? wantedTemplates : undefined,
			demande_incomplete: demandeIncomplete || undefined
		};
	});
}

/**
 * Enriches marketplace proposals with card template data
 * Maps offered_card_ids (instance IDs) to template info using proposer's vip_cards
 */
export async function enrichProposalsWithCardData<
	T extends {
		proposer_id: string;
		offered_card_ids: string[] | null;
	}
>(
	supabase: SupabaseClient<Database>,
	proposals: T[]
): Promise<
	(T & {
		offered_cards?: OfferedCardInfo[];
		/** Au moins une carte proposée n'a pas pu être résolue. */
		offre_incomplete?: boolean;
	})[]
> {
	if (proposals.length === 0) return proposals;

	// ⚠️ Le chemin MIROIR de celui des annonces, et le plus exposé des deux :
	// une annonce se consulte, une proposition s'ACCEPTE ou se REFUSE. Lire
	// `profiles.vip_cards` du proposant sous RLS rendrait zéro ligne sans
	// erreur, et l'élève trancherait sur une offre affichée vide.
	//
	// `proposerIds` n'est plus utilisé pour indexer : la RPC ne dit pas à qui
	// appartient quoi, et c'est inutile — une proposition porte déjà ses
	// propres `offered_card_ids`.
	const instancesProposees = [...new Set(proposals.flatMap((p) => p.offered_card_ids ?? []))];

	const { data: resolues, error: proposersError } = await resolveCardInstances(instancesProposees);

	if (proposersError) {
		logger.error('[marketplace] Cartes des proposants illisibles :', proposersError);
		throw new Error(proposersError.message);
	}

	const instanceMap = new Map<string, string>();
	const templateIds = new Set<string>();

	for (const ligne of resolues ?? []) {
		instanceMap.set(ligne.instance_id, ligne.card_id);
		templateIds.add(ligne.card_id);
	}

	// Fetch all needed templates
	const templateMap = new Map<string, CardTemplateInfo>();
	if (templateIds.size > 0) {
		const { data: templates, error: templatesError } = await supabase
			.from('vip_card_templates')
			.select('id, name, description, image_path, rarity, category')
			.in('id', Array.from(templateIds));

		if (templatesError) {
			logger.error('[marketplace] Modèles de cartes illisibles :', templatesError);
			throw new Error(templatesError.message);
		}

		if (templates) {
			for (const t of templates) {
				templateMap.set(t.id, {
					id: t.id,
					name: t.name,
					description: t.description,
					image_path: t.image_path,
					rarity: t.rarity as CardTemplateInfo['rarity'],
					category: t.category
				});
			}
		}
	}

	return proposals.map((proposal) => {
		const offeredCards: OfferedCardInfo[] = [];
		let offreIncomplete = false;

		if (proposal.offered_card_ids) {
			for (const cardId of proposal.offered_card_ids) {
				const templateId = instanceMap.get(cardId);
				const template = templateId ? templateMap.get(templateId) : undefined;

				if (templateId && template) {
					offeredCards.push({ id: cardId, template_id: templateId, template });
				} else {
					// Jamais escamotée : l'élève accepte ou refuse sur ce qu'il voit.
					offreIncomplete = true;
				}
			}
		}

		return {
			...proposal,
			offered_cards: offeredCards.length > 0 ? offeredCards : undefined,
			offre_incomplete: offreIncomplete || undefined
		};
	});
}
