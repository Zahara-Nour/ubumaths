import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
// Supabase client is now accessed via locals.supabase
import { createTradeSchema } from '#lib/server/marketplace/validation.ts';
import { dailyTradeLimitSchema } from '#lib/server/validation/marketplace-rpc.ts';
import {
	fillPeerProfiles,
	validateCardOwnership,
	isMarketplaceEnabled,
	verifyFriendship,
	createMarketplaceNotification,
	getStudentGidouilles
} from '#lib/server/marketplace/helpers.ts';
import { requireConsent, hasConsentFields } from '#lib/server/middleware/consent.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/marketplace/trades/+server');

// Query schema - use union with null because url.searchParams.get() returns null, not undefined
const tradesQuerySchema = z.object({
	status: z.enum(['negotiating', 'completed', 'cancelled']).nullish(),
	page: z
		.union([z.coerce.number().int().min(1).finite(), z.null()])
		.transform((val) => val ?? 1)
		.default(1),
	limit: z
		.union([z.coerce.number().int().min(1).max(50).finite(), z.null()])
		.transform((val) => val ?? 20)
		.default(20)
});

/**
 * GET /api/marketplace/trades
 * Get user's active trades
 */
export const GET: RequestHandler = async ({ url, locals }) => {
	const supabase = locals.supabase;
	const { user } = await requireAuth(locals);
	const userId = user.id;

	// Validate query parameters
	const queryValidation = tradesQuerySchema.safeParse({
		status: url.searchParams.get('status'),
		page: url.searchParams.get('page'),
		limit: url.searchParams.get('limit')
	});

	if (!queryValidation.success) {
		throw error(400, queryValidation.error.issues[0].message);
	}

	const { status, page, limit } = queryValidation.data;

	// Check if marketplace is enabled
	const marketplaceEnabled = await isMarketplaceEnabled(supabase, userId);
	if (!marketplaceEnabled) {
		throw error(403, "Le marketplace n'est pas activé pour cette classe");
	}

	// Build query - use column hints instead of FK names for compatibility
	let query = supabase
		.from('marketplace_trades')
		.select(
			`
      *,
      initiator:profiles!marketplace_trades_initiator_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      ),
      partner:profiles!marketplace_trades_partner_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      ),
      latest_offer:marketplace_trade_offers(
        *
      )
    `,
			{ count: 'exact' }
		)
		.or(`initiator_id.eq.${userId},partner_id.eq.${userId}`)
		.order('created_at', { ascending: false });

	// Apply status filter
	if (status) {
		query = query.eq('status', status);
	}

	// Apply pagination
	const offset = (page - 1) * limit;
	query = query.range(offset, offset + limit - 1);

	// Add ordering for nested offers
	query = query.order('created_at', {
		foreignTable: 'latest_offer',
		ascending: false
	});

	const { data: trades, error: tradesError, count } = await query;

	if (tradesError) {
		logger.error('Error fetching trades:', tradesError);
		throw error(500, 'Erreur lors de la récupération des échanges');
	}

	// Helper to transform user data with username
	const transformUser = (
		user: { id: string; firstname: string; lastname: string; avatar_url: string | null } | null
	) => {
		if (!user) return undefined;
		return {
			id: user.id,
			username: `${user.firstname} ${user.lastname}`.trim(),
			avatar_url: user.avatar_url,
			first_name: user.firstname,
			last_name: user.lastname
		};
	};

	// Process trades to include only the latest offer and transform user data
	const processedTrades = (await fillPeerProfiles(supabase, trades || [])).map((trade) => ({
		...trade,
		initiator: transformUser(
			trade.initiator as {
				id: string;
				firstname: string;
				lastname: string;
				avatar_url: string | null;
			} | null
		),
		partner: transformUser(
			trade.partner as {
				id: string;
				firstname: string;
				lastname: string;
				avatar_url: string | null;
			} | null
		),
		latest_offer: trade.latest_offer?.[0] || null
	}));

	return Response.json({
		trades: processedTrades,
		pagination: {
			page,
			limit,
			total: count || 0,
			totalPages: Math.ceil((count || 0) / limit)
		}
	});
};

/**
 * POST /api/marketplace/trades
 * Initiate a friend trade
 */
export const POST: RequestHandler = async ({ request, locals }) => {
	const supabase = locals.supabase;
	const { user, profile } = await requireAuth(locals);
	const userId = user.id;

	// Check consent for students (teachers/admins can trade without consent)
	if (hasConsentFields(profile)) {
		requireConsent(profile, 'purchase_items');
	}

	// Validate request body
	const body = await request.json().catch(() => ({}));
	const validation = createTradeSchema.safeParse(body);

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { partner_id, initial_offer } = validation.data;

	// Check if marketplace is enabled for initiator
	const marketplaceEnabled = await isMarketplaceEnabled(supabase, userId);
	if (!marketplaceEnabled) {
		throw error(403, "Le marketplace n'est pas activé pour cette classe");
	}

	// Amitié vérifiée AVANT toute lecture sur le partenaire : les fonctions qui
	// le concernent n'acceptent que soi, un ami ou le prof (lot 5).
	const areFriends = await verifyFriendship(supabase, userId, partner_id);
	if (!areFriends) {
		throw error(403, 'Amitié requise pour échanger');
	}

	// Check if marketplace is enabled for partner
	const partnerMarketplaceEnabled = await isMarketplaceEnabled(supabase, partner_id);
	if (!partnerMarketplaceEnabled) {
		throw error(403, "Le marketplace n'est pas activé pour le partenaire");
	}

	// Check daily trade limit for initiator
	const { data: limitCheck, error: limitError } = await supabase.rpc('check_daily_trade_limit', {
		p_user_id: userId
	});

	if (limitError) {
		logger.error('Error checking trade limit:', limitError);
		throw error(500, 'Erreur lors de la vérification de la limite quotidienne');
	}

	// La fonction renvoie `json` : on valide la forme au lieu de lire des clés à
	// l'aveugle. Son chemin d'exception ne porte pas `can_create_trade`, et
	// `!undefined` faisait passer une panne SQL pour un quota atteint.
	const limit = dailyTradeLimitSchema.parse(limitCheck);

	if (!limit.success) {
		logger.error('check_daily_trade_limit a échoué:', limit.error);
		throw error(500, 'Erreur lors de la vérification de la limite quotidienne');
	}

	if (!limit.can_create_trade) {
		throw error(
			429, // 429 Too Many Requests
			`Limite quotidienne de ${limit.max_trades} échanges atteinte. Nouveaux échanges possibles demain.`
		);
	}

	// Check daily trade limit for partner (to prevent circumventing limits)
	const { data: partnerLimitCheck, error: partnerLimitError } = await supabase.rpc(
		'check_daily_trade_limit',
		{
			p_user_id: partner_id
		}
	);

	if (partnerLimitError) {
		logger.error('Error checking partner trade limit:', partnerLimitError);
		throw error(500, 'Erreur lors de la vérification de la limite quotidienne du partenaire');
	}

	const partnerLimit = dailyTradeLimitSchema.parse(partnerLimitCheck);

	if (!partnerLimit.success) {
		logger.error('check_daily_trade_limit (partenaire) a échoué:', partnerLimit.error);
		throw error(500, 'Erreur lors de la vérification de la limite quotidienne du partenaire');
	}

	if (!partnerLimit.can_create_trade) {
		throw error(
			429,
			`Cet ami a atteint sa limite quotidienne de ${partnerLimit.max_trades} échanges. Réessayer demain.`
		);
	}

	// Check for existing active trade between these users
	const { data: existingTrade, error: existingTradeError } = await supabase
		.from('marketplace_trades')
		.select('id')
		.or(
			`and(initiator_id.eq.${userId},partner_id.eq.${partner_id}),and(initiator_id.eq.${partner_id},partner_id.eq.${userId})`
		)
		.eq('status', 'negotiating')
		.limit(1)
		.single();

	// PGRST116 = la ligne n'existe pas, ce que la suite traite déjà. Une AUTRE
	// panne prenait le même visage et faisait conclure « rien ici », donc créer
	// par-dessus ce qu'on n'avait simplement pas su lire.
	if (existingTradeError && existingTradeError.code !== 'PGRST116') {
		logger.error('Lecture impossible :', existingTradeError);
		throw error(500, 'Impossible de vérifier l’état actuel');
	}

	if (existingTrade) {
		throw error(403, 'Un échange est déjà en cours avec cet ami');
	}

	// Validate card ownership if offering cards
	if (initial_offer.cards.length > 0) {
		const ownsCards = await validateCardOwnership(supabase, userId, initial_offer.cards);
		if (!ownsCards) {
			throw error(403, 'Certaines des cartes spécifiées manquent dans la collection');
		}
	}

	// Validate user has enough gidouilles if offering them
	if (initial_offer.gidouilles > 0) {
		const userGidouilles = await getStudentGidouilles(supabase, userId);
		if (userGidouilles < initial_offer.gidouilles) {
			throw error(403, 'Gidouilles insuffisantes');
		}
	}

	// Create the trade (without initial offer - will be added in negotiation modal)
	const { data: trade, error: tradeError } = await supabase
		.from('marketplace_trades')
		.insert({
			initiator_id: userId,
			partner_id: partner_id,
			trade_type: 'friend',
			status: 'negotiating',
			current_offer: null
		})
		.select(
			`
      *,
      initiator:profiles!marketplace_trades_initiator_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      ),
      partner:profiles!marketplace_trades_partner_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      )
    `
		)
		.single();

	if (tradeError) {
		// Garde « lecture seule » de la base (A2) : le partenaire n'a pas le consentement
		// parental. Refus lisible, sans dire lequel des deux est concerné.
		if (tradeError.message?.includes('Consentement parental requis')) {
			throw error(403, "Cet échange n'est pas possible pour le moment.");
		}
		logger.error('Error creating trade:', tradeError);
		throw error(500, "Erreur lors de la création de l'échange");
	}

	// Create notification for partner
	await createMarketplaceNotification(partner_id, 'trade_offer', {
		trade_id: trade.id,
		initiator_id: userId
	});

	// Transform user data with username for response
	const transformUserResponse = (
		user: { id: string; firstname: string; lastname: string; avatar_url: string | null } | null
	) => {
		if (!user) return undefined;
		return {
			id: user.id,
			username: `${user.firstname} ${user.lastname}`.trim(),
			avatar_url: user.avatar_url,
			first_name: user.firstname,
			last_name: user.lastname
		};
	};

	const [tradeWithPeers] = await fillPeerProfiles(supabase, [trade]);
	const processedTrade = {
		...tradeWithPeers,
		initiator: transformUserResponse(
			tradeWithPeers.initiator as {
				id: string;
				firstname: string;
				lastname: string;
				avatar_url: string | null;
			} | null
		),
		partner: transformUserResponse(
			tradeWithPeers.partner as {
				id: string;
				firstname: string;
				lastname: string;
				avatar_url: string | null;
			} | null
		)
	};

	return Response.json(processedTrade, { status: 201 });
};
