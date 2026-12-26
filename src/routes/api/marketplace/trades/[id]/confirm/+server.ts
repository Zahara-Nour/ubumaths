import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { notifyTradeCompleted } from '#lib/server/marketplace/notifications.ts';
import { executeTradeSchema } from '#lib/server/validation/marketplace-rpc.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/marketplace/trades/[id]/confirm/+server');

/**
 * Délai de confirmation : 5 minutes après confirmation_started_at.
 *
 * ⚠️ Même valeur côté base : le trigger guard_marketplace_trade_update refuse
 * une confirmation après `interval '5 minutes'` (migration
 * 20261004233000_echanges_delai_confirmation.sql). Changer l'un, c'est
 * changer l'autre.
 */
const CONFIRMATION_TIMEOUT = 5 * 60 * 1000;

/**
 * POST /api/marketplace/trades/[id]/confirm
 * Confirm the trade after both parties have validated
 *
 * This endpoint handles the final confirmation phase:
 * 1. Verifies both parties have validated the current offer
 * 2. Checks the confirmation hasn't expired (5 min window)
 * 3. Records the user's confirmation
 * 4. If BOTH have confirmed, executes the trade via RPC
 */
export const POST: RequestHandler = async ({ params, locals }) => {
	const tradeId = validateUuidParam(params.id);
	const supabase = locals.supabase;
	const { user } = await requireAuth(locals);
	const userId = user.id;

	// Get trade details
	const { data: trade, error: tradeError } = await supabase
		.from('marketplace_trades')
		.select('*')
		.eq('id', tradeId)
		.single();

	if (tradeError || !trade) {
		throw error(404, 'Echange non trouve');
	}

	// Verify user is a participant
	const isInitiator = trade.initiator_id === userId;
	const isPartner = trade.partner_id === userId;

	if (!isInitiator && !isPartner) {
		throw error(403, 'Accès réservé aux participants de cet échange');
	}

	// Verify trade is still negotiating
	if (trade.status !== 'negotiating') {
		// Trade already completed or cancelled
		return Response.json({
			success: true,
			confirmed: true,
			executed: trade.status === 'completed',
			message: trade.status === 'completed' ? 'Echange deja complete' : 'Echange annule'
		});
	}

	// Verify both have validated
	if (!trade.validated_by_initiator || !trade.validated_by_partner) {
		throw error(400, "Les deux participants doivent d'abord valider l'offre");
	}

	// Verify confirmation phase has started
	if (!trade.confirmation_started_at) {
		throw error(400, "La phase de confirmation n'a pas encore commence");
	}

	// Verify confirmation hasn't expired
	const confirmationStartedAt = new Date(trade.confirmation_started_at).getTime();
	const now = Date.now();
	if (now - confirmationStartedAt > CONFIRMATION_TIMEOUT) {
		// Délai dépassé : validations et confirmations remises à zéro.
		// Un refus de la RLS rend zéro ligne sans erreur : on relit les lignes
		// écrites, sinon on annoncerait une remise à zéro qui n'a pas eu lieu.
		const { data: resetRows, error: resetError } = await supabase
			.from('marketplace_trades')
			.update({
				validated_by_initiator: false,
				validated_by_partner: false,
				confirmed_by_initiator: false,
				confirmed_by_partner: false,
				confirmation_started_at: null,
				updated_at: new Date().toISOString()
			})
			.eq('id', tradeId)
			.select('id');

		if (resetError || !resetRows || resetRows.length === 0) {
			logger.error('Remise a zero de l echange expire impossible :', resetError ?? '0 ligne');
			throw error(
				500,
				"La confirmation a expiré, mais l'échange n'a pas pu être réinitialisé. Réessayer."
			);
		}

		throw error(410, 'La confirmation a expiré : nouvelle validation nécessaire.');
	}

	// Record this user's confirmation.
	//
	// Clés littérales plutôt qu'une clé calculée : `{ [champ]: true }` élargit
	// l'objet en signature d'index, que le type d'écriture généré refuse — et
	// avec lui toute vérification des colonnes visées.
	const { error: confirmError } = await supabase
		.from('marketplace_trades')
		.update(
			isInitiator
				? { confirmed_by_initiator: true, updated_at: new Date().toISOString() }
				: { confirmed_by_partner: true, updated_at: new Date().toISOString() }
		)
		.eq('id', tradeId)
		.eq('status', 'negotiating');

	if (confirmError) {
		throw error(500, 'Erreur lors de la confirmation');
	}

	// Re-fetch trade to get LATEST state (handles race condition where both confirm simultaneously)
	const { data: updatedTradeState, error: refetchError } = await supabase
		.from('marketplace_trades')
		.select('confirmed_by_initiator, confirmed_by_partner, status')
		.eq('id', tradeId)
		.single();

	if (refetchError || !updatedTradeState) {
		throw error(500, 'Erreur lors de la verification');
	}

	// Trade may have been completed by the other user in a race condition
	if (updatedTradeState.status !== 'negotiating') {
		return Response.json({
			success: true,
			confirmed: true,
			executed: updatedTradeState.status === 'completed',
			message: updatedTradeState.status === 'completed' ? 'Echange complete' : 'Echange annule'
		});
	}

	// Check if BOTH have now confirmed (using LATEST state)
	if (!updatedTradeState.confirmed_by_initiator || !updatedTradeState.confirmed_by_partner) {
		// Partner hasn't confirmed yet - wait for them
		return Response.json({
			success: true,
			confirmed: true,
			executed: false,
			message: 'En attente de la confirmation du partenaire'
		});
	}

	// BOTH have confirmed - execute the trade!
	// Note: execute_trade RPC handles setting status to 'completed' and all transfers
	// It expects status to be 'negotiating' and returns JSONB with success field

	const { data: rpcResult, error: rpcError } = await supabase.rpc('execute_trade', {
		p_trade_id: tradeId
	});

	// Check for RPC call error (HTTP/connection level)
	if (rpcError) {
		logger.error('RPC call error:', rpcError);
		throw error(500, "Erreur lors de l'execution de l'echange");
	}

	// `execute_trade` renvoie du `jsonb` : on valide sa forme réelle plutôt que
	// de lire des clés sur le type `Json`.
	const result = executeTradeSchema.parse(rpcResult);

	if (!result.success) {
		const errorMsg = result.error;
		logger.error('Trade execution failed:', errorMsg);

		// If trade was already completed by another request, that's OK
		if (errorMsg.includes('not in negotiating status')) {
			return Response.json({
				success: true,
				confirmed: true,
				executed: true,
				message: 'Echange deja complete'
			});
		}

		throw error(500, `Erreur: ${errorMsg}`);
	}

	// Notify both participants of completion
	const { data: initiatorProfile, error: initiatorProfileError } = await supabase
		.from('profiles')
		.select('firstname, lastname')
		.eq('id', trade.initiator_id)
		.single();

	// Le nom n'orne que la notification ; le repli « Un élève » existe déjà.
	if (initiatorProfileError && initiatorProfileError.code !== 'PGRST116') {
		logger.error('Nom illisible :', initiatorProfileError);
	}

	const { data: partnerProfile, error: partnerProfileError } = await supabase
		.from('profiles')
		.select('firstname, lastname')
		.eq('id', trade.partner_id)
		.single();

	// Le nom n'orne que la notification ; le repli « Un élève » existe déjà.
	if (partnerProfileError && partnerProfileError.code !== 'PGRST116') {
		logger.error('Nom illisible :', partnerProfileError);
	}

	const initiatorName = initiatorProfile
		? `${initiatorProfile.firstname || ''} ${initiatorProfile.lastname || ''}`.trim() || 'Un eleve'
		: 'Un eleve';

	const partnerName = partnerProfile
		? `${partnerProfile.firstname || ''} ${partnerProfile.lastname || ''}`.trim() || 'Un eleve'
		: 'Un eleve';

	// Notify both participants
	await notifyTradeCompleted(trade.initiator_id, trade.partner_id, partnerName, tradeId);
	await notifyTradeCompleted(trade.partner_id, trade.initiator_id, initiatorName, tradeId);

	// Get the updated trade to return
	const { data: completedTrade, error: completedTradeError } = await supabase
		.from('marketplace_trades')
		.select('*')
		.eq('id', tradeId)
		.single();

	// Relecture de la ligne qu'on vient d'écrire : son échec ne remet pas
	// l'opération en cause, mais la réponse renvoyée serait incomplète.
	if (completedTradeError && completedTradeError.code !== 'PGRST116') {
		logger.error('Relecture impossible :', completedTradeError);
	}

	return Response.json({
		success: true,
		confirmed: true,
		executed: true,
		trade: completedTrade
	});
};
