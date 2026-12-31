import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { isMarketplaceEnabled } from '#lib/server/marketplace/helpers.ts';
import { fetchPeerProfiles } from '#lib/utils/peer-profiles.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { VipCardInstance } from '#lib/types/vip-card.ts';

const logger = createServerLogger('dashboard/student/marketplace/trade/[id]');

/**
 * Page server load for the trade board
 *
 * Validates:
 * - User is authenticated
 * - Marketplace is enabled for student
 * - User is a participant (initiator or partner) of the trade
 *
 * Returns:
 * - trade: Full trade object with initiator/partner profiles
 * - myCards: Current user's VIP cards available for trade
 * - gidouillesBalance: Current user's gidouilles balance
 * - isInitiator: Whether current user is the trade initiator
 */
export const load: PageServerLoad = async ({ locals, params }) => {
	const supabase = locals.supabase;
	const userId = locals.user?.id;

	if (!userId) {
		redirect(303, '/dashboard');
	}

	// Check if marketplace is enabled for this student
	const marketplaceEnabled = await isMarketplaceEnabled(supabase, userId);
	if (!marketplaceEnabled) {
		redirect(303, '/dashboard');
	}

	const tradeId = params.id;

	const { data: trade, error: tradeError } = await supabase
		.from('marketplace_trades')
		.select('*')
		.eq('id', tradeId)
		.single();

	if (tradeError || !trade) {
		error(404, 'Échange introuvable');
	}

	// Check that user is a participant
	const isInitiator = trade.initiator_id === userId;
	const isPartner = trade.partner_id === userId;

	if (!isInitiator && !isPartner) {
		error(403, 'Accès réservé aux participants de cet échange');
	}

	// Check trade status - only allow access to active trades
	if (trade.status !== 'negotiating') {
		redirect(303, '/dashboard/student/marketplace?tab=exchanges');
	}

	// Ma fiche entière (cartes, gidouilles) ; de l'autre, son nom et son avatar seulement.
	// Ses cartes offertes sont lues par le store, au fil de la négociation.
	const [mine, peers] = await Promise.all([
		supabase.from('profiles').select('vip_cards, gidouilles').eq('id', userId).single(),
		fetchPeerProfiles(supabase, [trade.initiator_id, trade.partner_id])
	]);
	if (mine.error) {
		logger.error('Cartes illisibles :', mine.error);
		error(500, 'Impossible de charger tes cartes');
	}
	if (peers.error) logger.error('Fiches des participants illisibles :', peers.error);

	const player = (id: string) => {
		const peer = peers.data?.find((p) => p.id === id);
		if (!peer) return null;
		const { firstname, lastname, avatar_url } = peer;
		return { id, firstname, lastname, avatar_url };
	};

	// Parse VIP cards - filter out used cards and map to VipCardInstance
	// vip_cards is stored as Record<instanceId, VipCardInstance> in the database
	const parseVipCards = (vipCards: unknown): (VipCardInstance & { instanceId: string })[] => {
		if (!vipCards || typeof vipCards !== 'object') return [];

		// Handle both object format (Record<string, VipCardInstance>) and array format
		const entries = Array.isArray(vipCards)
			? vipCards.map((card) => [card.id || card.instanceId, card] as const)
			: Object.entries(vipCards as Record<string, unknown>);

		return entries
			.filter(([, card]) => {
				if (!card || typeof card !== 'object') return false;
				const c = card as Record<string, unknown>;
				// Only include unused cards
				if (c.usedAt || c.used_at) return false;
				return true;
			})
			.map(([instanceId, card]) => {
				const c = card as Record<string, unknown>;
				return {
					instanceId: String(instanceId),
					cardId: String(c.cardId || c.template_id || ''),
					earnedAt: String(c.earnedAt || c.earned_at || c.obtained_at || ''),
					usedAt: (c.usedAt || c.used_at || null) as string | null
				};
			});
	};

	const myCards = parseVipCards(mine.data.vip_cards);
	const gidouillesBalance = mine.data.gidouilles ?? 0;

	// Build trade info for client
	const tradeInfo = {
		id: trade.id,
		status: trade.status,
		initiator_id: trade.initiator_id,
		partner_id: trade.partner_id,
		current_offer: trade.current_offer,
		validated_by_initiator: trade.validated_by_initiator,
		validated_by_partner: trade.validated_by_partner,
		confirmation_started_at: trade.confirmation_started_at,
		created_at: trade.created_at,
		updated_at: trade.updated_at,
		initiator: player(trade.initiator_id),
		partner: player(trade.partner_id)
	};

	return {
		trade: tradeInfo,
		myCards,
		gidouillesBalance,
		isInitiator
	};
};
