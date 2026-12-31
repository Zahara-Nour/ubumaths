import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
// Supabase client is now accessed via locals.supabase
import { fillPeerProfiles } from '#lib/server/marketplace/helpers.ts';
import { chatMessageSchema } from '#lib/server/marketplace/validation.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/marketplace/trades/[id]/chat/+server');

// ID validation schema
const idSchema = z.string().uuid("ID d'échange invalide");

/**
 * GET /api/marketplace/trades/[id]/chat
 * Get chat messages for a trade
 */
export const GET: RequestHandler = async ({ params, locals }) => {
	const supabase = locals.supabase;
	const { user } = await requireAuth(locals);
	const userId = user.id;

	// Validate trade ID
	const idValidation = idSchema.safeParse(params.id);
	if (!idValidation.success) {
		throw error(400, idValidation.error.issues[0].message);
	}

	const tradeId = idValidation.data;

	// Verify user is a participant
	const { data: trade, error: tradeError } = await supabase
		.from('marketplace_trades')
		.select('initiator_id, partner_id')
		.eq('id', tradeId)
		.single();

	if (tradeError || !trade) {
		throw error(404, 'Échange non trouvé');
	}

	if (trade.initiator_id !== userId && trade.partner_id !== userId) {
		throw error(403, 'Accès réservé aux participants de cet échange');
	}

	// Get chat messages
	const { data: messages, error: messagesError } = await supabase
		.from('marketplace_chat_messages')
		.select(
			`
      *,
      sender:profiles!marketplace_chat_messages_sender_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      )
    `
		)
		.eq('trade_id', tradeId)
		.order('created_at', { ascending: true });

	if (messagesError) {
		logger.error('Error fetching chat messages:', messagesError);
		throw error(500, 'Erreur lors de la récupération des messages');
	}

	return Response.json(await fillPeerProfiles(supabase, messages || []));
};

/**
 * POST /api/marketplace/trades/[id]/chat
 * Send a chat message in a trade
 */
export const POST: RequestHandler = async ({ params, request, locals }) => {
	const supabase = locals.supabase;
	const { user } = await requireAuth(locals);
	const userId = user.id;

	// Validate request body
	const body = await request.json().catch(() => ({}));

	// Override trade_id from params to ensure consistency
	const messageData = { ...body, trade_id: params.id };
	const validation = chatMessageSchema.safeParse(messageData);

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { trade_id, message } = validation.data;

	// Verify user is a participant and trade is active
	const { data: trade, error: tradeError } = await supabase
		.from('marketplace_trades')
		.select('initiator_id, partner_id, status')
		.eq('id', trade_id)
		.single();

	if (tradeError || !trade) {
		throw error(404, 'Échange non trouvé');
	}

	if (trade.initiator_id !== userId && trade.partner_id !== userId) {
		throw error(403, 'Accès réservé aux participants de cet échange');
	}

	if (trade.status === 'cancelled') {
		throw error(403, "Impossible d'envoyer des messages dans un échange annulé");
	}

	// Create the chat message
	const { data: chatMessage, error: messageError } = await supabase
		.from('marketplace_chat_messages')
		.insert({
			trade_id: trade_id,
			sender_id: userId,
			message: message
		})
		.select(
			`
      *,
      sender:profiles!marketplace_chat_messages_sender_id_fkey(
        id,
        firstname,
        lastname,
        avatar_url
      )
    `
		)
		.single();

	if (messageError) {
		logger.error('Error creating chat message:', messageError);
		throw error(500, "Erreur lors de l'envoi du message");
	}

	// In Phase 5, we'll broadcast this via Supabase Realtime
	// For now, the other user will see it when they refresh

	return Response.json(chatMessage, { status: 201 });
};
