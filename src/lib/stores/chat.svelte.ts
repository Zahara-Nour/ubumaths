import { toaster } from '#lib/stores/toaster.svelte.ts';
import { browser } from '$app/env';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { supabaseRealtimeManager } from './supabaseRealtime.svelte';
import { createLogger } from '#lib/utils/logger.ts';
import { fetchPeerProfiles } from '#lib/utils/peer-profiles.ts';
import { z } from 'zod';
import { SvelteMap } from 'svelte/reactivity';

const logger = createLogger('chat.svelte.ts');

// =============================================================================
// ZOD VALIDATION SCHEMAS FOR BROADCAST PAYLOADS
// =============================================================================

/**
 * Signal « nouveau message » reçu sur le canal privé `chat-<id>`.
 *
 * ⚠️ Le broadcast n'est qu'un SIGNAL : la policy de `realtime.messages` vérifie
 * que l'émetteur est participant, pas ce qu'il écrit. Un participant peut donc
 * forger un payload (expéditeur « le professeur », contenu inventé). On n'en
 * garde que l'identifiant ; le message affiché est relu en base, sous RLS.
 * Les champs en trop (anciens clients) sont ignorés par Zod.
 */
const broadcastMessagePayloadSchema = z.object({
	type: z.literal('new_message'),
	message: z.object({
		id: z.string().uuid()
	})
});

/**
 * Signal « les réactions de ce message ont changé » : seul l'identifiant sert,
 * les réactions affichées sont relues en base (`message_reactions`).
 */
const broadcastReactionPayloadSchema = z.object({
	type: z.literal('message_reaction'),
	messageId: z.string().uuid()
});

/**
 * Schema for read receipt payload
 */
const broadcastReadReceiptPayloadSchema = z.object({
	type: z.literal('message_read'),
	userId: z.string().uuid(),
	messageId: z.string().uuid(),
	conversationId: z.string().uuid()
});

/**
 * Conversation type representing a chat conversation with metadata
 */
export interface Conversation {
	id: string;
	name: string | null;
	is_group: boolean;
	class_id: string | null;
	last_message_preview: string | null;
	last_message_at: string | null;
	unread_count: number;
	participant_count: number;
	other_user_id: string | null;
	other_user_firstname: string | null;
	other_user_lastname: string | null;
	other_user_avatar_url: string | null;
	is_muted: boolean;
	created_at: string | null;
	updated_at: string | null;
}

/**
 * Message attachment metadata
 */
export interface MessageAttachment {
	id: string;
	file_name: string;
	file_type: string;
	file_size: number;
	storage_path: string;
	public_url: string;
}

/**
 * Message type with client-side flags for optimistic updates
 */
export interface Message {
	id: string;
	conversation_id: string;
	sender_id: string | null;
	content: Database['public']['Tables']['messages']['Row']['content'];
	plain_text: string | null;
	created_at: string | null;
	edited_at: string | null;
	deleted_at: string | null;
	is_flagged: boolean | null;
	flag_reason: string | null;
	is_optimistic?: boolean; // Temporary message, not yet saved to DB
	sender?: {
		id: string;
		full_name: string | null;
		avatar_url: string | null;
	};
	sender_firstname?: string | null; // Flattened for convenience
	sender_lastname?: string | null; // Flattened for convenience
	sender_avatar_url?: string | null; // Flattened for convenience
	attachments?: MessageAttachment[];
	reactions?: MessageReaction[];
}

/**
 * Message reaction type
 */
export interface MessageReaction {
	id: string;
	message_id: string;
	user_id: string;
	emoji: string;
	created_at: string | null;
	count?: number; // Aggregated count from grouped reactions
	user_reacted?: boolean; // Did the current user react with this emoji
}

/**
 * Signal de nouveau message (l'identifiant seulement, cf. schéma Zod)
 */
interface BroadcastMessagePayload {
	type: 'new_message';
	message: {
		id: string;
	};
}

/**
 * Signal de changement des réactions d'un message
 */
interface BroadcastReactionPayload {
	type: 'message_reaction';
	messageId: string;
}

/**
 * Broadcast read receipt payload
 */
interface BroadcastReadReceiptPayload {
	type: 'message_read';
	userId: string;
	messageId: string;
	conversationId: string;
}

/**
 * Union type for all broadcast payloads (unused, kept for reference)
 */
// eslint-disable-next-line @typescript-eslint/no-unused-vars
type BroadcastPayload =
	BroadcastMessagePayload | BroadcastReactionPayload | BroadcastReadReceiptPayload;

/**
 * Hybrid Chat Store - Uses DUAL subscription strategy for optimal UX and quota management
 *
 * Strategy:
 * 1. Broadcast Channel privé (signal seul : l'identifiant du message)
 * 2. Lecture en base, sous RLS - source de vérité (le broadcast n'affiche jamais rien)
 *
 * Flow:
 * - Send: Optimistic UI → DB insert (+ pièces jointes) → signal Broadcast (identifiant)
 * - Receive: signal Broadcast → relecture du message en base → affichage
 *
 * Benefits:
 * - Un payload forgé ne peut rien afficher (le message est relu sous RLS)
 * - Persistance fiable (la base fait foi)
 *
 * @example
 * ```ts
 * import { chatStore } from '#lib/stores/chat.svelte.ts';
 *
 * // Initialize with Supabase client and user info
 * chatStore.init(supabase, userId, { full_name: 'John Doe', avatar_url: 'https://...' });
 *
 * // Subscribe to a conversation
 * await chatStore.subscribeToConversation('conv-123');
 *
 * // Load conversation history
 * await chatStore.loadConversationHistory('conv-123');
 *
 * // Send a message
 * await chatStore.sendMessage('conv-123', 'Hello world!');
 *
 * // Access messages
 * const messages = chatStore.getMessages('conv-123');
 *
 * // Cleanup
 * await chatStore.unsubscribeFromConversation('conv-123');
 * ```
 */
class ChatStore {
	private supabase: SupabaseClient<Database> | null = null;
	private userId: string | null = null;
	private currentUser: {
		firstname: string | null;
		lastname: string | null;
		full_name: string | null;
		avatar_url: string | null;
	} | null = null;

	// =========================================================================
	// RECONNECTION STATE (copied from presence.svelte.ts pattern)
	// =========================================================================

	/**
	 * Track reconnection attempts per conversation
	 */
	private reconnectAttempts = new Map<string, number>();
	/**
	 * Vrai si le dernier `sendMessage` a été refusé pour une raison que le store a déjà
	 * dite dans un toast explicite (garde « lecture seule », message trop long) :
	 * l'appelant n'ajoute pas le sien.
	 */
	lastSendRefusalShown = false;

	/**
	 * Maximum reconnection attempts before giving up
	 */
	private readonly MAX_RECONNECT_ATTEMPTS = 5;

	/**
	 * Base delay for exponential backoff (5 seconds)
	 */
	private readonly RECONNECT_DELAY_MS = 5000;

	/**
	 * Reconnection timers per conversation
	 */
	private reconnectTimers = new Map<string, ReturnType<typeof setTimeout>>();

	// ANTI-SATURATION DES SIGNAUX (un participant peut diffuser en rafale ;
	// chaque signal coûte une relecture en base chez chaque destinataire)

	/** Relectures autorisées par conversation et par fenêtre glissante. */
	private readonly SIGNAL_REFETCH_LIMIT = 20;

	/** Durée de la fenêtre glissante (ms). */
	private readonly SIGNAL_REFETCH_WINDOW_MS = 10_000;

	/** Regroupement des signaux de réaction d'un même message (ms). */
	private readonly REACTION_DEBOUNCE_MS = 300;

	/** Ids de messages dont la relecture (signal) est en cours. */
	private refetchesInFlight = new Set<string>();

	/** Horodatages des relectures récentes, par conversation. */
	private signalRefetchTimes = new Map<string, number[]>();

	/** Relectures de réactions en attente, par message. */
	private reactionTimers = new Map<string, ReturnType<typeof setTimeout>>();

	/**
	 * Flag to prevent concurrent reconnection attempts per conversation
	 */
	private isReconnecting = new Map<string, boolean>();

	/**
	 * Messages organized by conversation ID
	 * Using SvelteMap for reactivity
	 */
	private messages = new SvelteMap<string, Message[]>();

	/**
	 * Currently active conversation ID
	 */
	activeConversationId = $state<string | null>(null);

	/**
	 * Conversations list organized by ID
	 * Using SvelteMap for reactivity
	 */
	private conversationsMap = new SvelteMap<string, Conversation>();

	/**
	 * Loading state for conversations list
	 */
	private loadingConversations = $state<boolean>(false);

	/**
	 * Loading state for messages
	 */
	private loadingMessages = $state<boolean>(false);

	/**
	 * Pagination tracking - whether more messages exist
	 * Using SvelteMap for reactivity
	 */
	private hasMore = new SvelteMap<string, boolean>();

	/**
	 * General loading state (legacy, kept for backward compatibility)
	 */
	loading = $state<boolean>(false);

	/**
	 * Get all conversations sorted by last message timestamp
	 */
	get conversations(): Conversation[] {
		return Array.from(this.conversationsMap.values()).sort((a, b) => {
			const aTime = a.last_message_at ? new Date(a.last_message_at).getTime() : 0;
			const bTime = b.last_message_at ? new Date(b.last_message_at).getTime() : 0;
			return bTime - aTime;
		});
	}

	/**
	 * Get the currently active conversation
	 */
	get activeConversation(): Conversation | null {
		return this.activeConversationId
			? (this.conversationsMap.get(this.activeConversationId) ?? null)
			: null;
	}

	/**
	 * Get messages for the active conversation
	 */
	get activeMessages(): Message[] {
		return this.activeConversationId ? this.getMessages(this.activeConversationId) : [];
	}

	/**
	 * Check if messages are currently loading
	 */
	get isLoadingMessages(): boolean {
		return this.loadingMessages;
	}

	/**
	 * Check if conversations are currently loading
	 */
	get isLoadingConversations(): boolean {
		return this.loadingConversations;
	}

	/**
	 * Initialize the chat store
	 *
	 * @param client - Supabase client instance
	 * @param currentUserId - Current authenticated user ID
	 * @param user - Optional user profile info (will be fetched if not provided)
	 */
	init(
		client: SupabaseClient<Database>,
		currentUserId: string,
		user?: {
			firstname?: string | null;
			lastname?: string | null;
			full_name?: string | null;
			avatar_url: string | null;
		}
	): void {
		if (!browser) {
			logger.warn('Cannot initialize chat store on server');
			return;
		}

		// Guard against re-initialization
		if (this.supabase && this.userId) {
			logger.warn('Chat store already initialized. Call cleanup() first to re-initialize.');
			return;
		}

		this.supabase = client;
		this.userId = currentUserId;
		if (user) {
			const computedFullName = `${user.firstname || ''} ${user.lastname || ''}`.trim();
			this.currentUser = {
				firstname: user.firstname ?? null,
				lastname: user.lastname ?? null,
				full_name: user.full_name ?? (computedFullName || null),
				avatar_url: user.avatar_url
			};
		} else {
			this.currentUser = null;
		}

		logger.info('Chat store initialized for user:', currentUserId);
	}

	/**
	 * Subscribe to a conversation (Broadcast + postgres_changes)
	 *
	 * Canal PRIVÉ (migration `20261004090000_realtime_chat_prive.sql`) : seuls
	 * les participants le rejoignent. Le jeton de session est transmis à
	 * Realtime avant l'abonnement ; ses rafraîchissements le sont ensuite par
	 * supabase-js lui-même (`_handleTokenChanged` → `realtime.setAuth`).
	 *
	 * @param conversationId - The conversation ID to subscribe to
	 */
	async subscribeToConversation(conversationId: string): Promise<void> {
		if (!browser || !this.supabase || !this.userId) {
			logger.warn('Cannot subscribe: not initialized or not in browser');
			return;
		}

		const channelName = `chat-${conversationId}`;

		try {
			// Create channel via realtime manager
			const channel = supabaseRealtimeManager.createChannel(channelName, { private: true });

			// Broadcast = SIGNAL seulement : on n'affiche rien du payload, on relit
			// la base (cf. broadcastMessagePayloadSchema).
			channel.on('broadcast', { event: 'new_message' }, ({ payload }) => {
				const validation = broadcastMessagePayloadSchema.safeParse(payload);
				if (!validation.success) {
					logger.warn('Invalid broadcast message payload:', validation.error.issues);
					return;
				}
				void this.handleBroadcastMessage(conversationId, validation.data);
			});

			channel.on('broadcast', { event: 'message_reaction' }, ({ payload }) => {
				const validation = broadcastReactionPayloadSchema.safeParse(payload);
				if (!validation.success) {
					logger.warn('Invalid reaction payload:', validation.error.issues);
					return;
				}
				this.handleReaction(validation.data);
			});

			channel.on('broadcast', { event: 'message_read' }, ({ payload }) => {
				const validation = broadcastReadReceiptPayloadSchema.safeParse(payload);
				if (!validation.success) {
					logger.warn('Invalid read receipt payload:', validation.error.issues);
					return;
				}
				this.handleReadReceipt(validation.data);
			});

			// Subscribe to postgres_changes (COUNTS toward quota, has JOINs)
			channel.on(
				'postgres_changes',
				{
					event: 'INSERT',
					schema: 'public',
					table: 'messages',
					filter: `conversation_id=eq.${conversationId}`
				},
				(payload) => {
					this.handlePostgresMessage(
						payload.new as Database['public']['Tables']['messages']['Row']
					);
				}
			);

			// Handle system events - only trigger reconnection on actual errors
			channel.on('system', {} as never, (payload: { status?: string; message?: string }) => {
				if (payload?.status === 'ok') {
					logger.info('Chat channel system event:', payload.message);
					return;
				}
				// Only handle actual errors
				logger.error('Chat channel system error:', payload);
				this.handleSystemError(conversationId);
			});

			// Canal privé : Realtime doit connaître l'utilisateur (jeton de session,
			// pas la clé publique) au moment de la jonction.
			await this.supabase.realtime.setAuth();

			// Subscribe to the channel
			await supabaseRealtimeManager.subscribeChannel(channelName);

			// Reset reconnection state on successful subscription
			this.reconnectAttempts.set(conversationId, 0);
			this.isReconnecting.set(conversationId, false);

			logger.info(`Subscribed to conversation: ${conversationId}`);
		} catch (error) {
			logger.error(`Failed to subscribe to conversation ${conversationId}:`, error);
			throw error;
		}
	}

	/**
	 * Unsubscribe from a conversation
	 *
	 * @param conversationId - The conversation ID to unsubscribe from
	 */
	async unsubscribeFromConversation(conversationId: string): Promise<void> {
		if (!browser) {
			logger.warn('Cannot unsubscribe on server');
			return;
		}

		const channelName = `chat-${conversationId}`;

		try {
			// État de reconnexion effacé AVANT l'attente : après, il pourrait déjà
			// appartenir à un nouvel abonnement à la même conversation.
			const reconnectTimer = this.reconnectTimers.get(conversationId);
			if (reconnectTimer) {
				clearTimeout(reconnectTimer);
				this.reconnectTimers.delete(conversationId);
			}
			this.reconnectAttempts.delete(conversationId);
			this.isReconnecting.delete(conversationId);

			await supabaseRealtimeManager.unsubscribeChannel(channelName);

			logger.info(`Unsubscribed from conversation: ${conversationId}`);
		} catch (error) {
			logger.error(`Failed to unsubscribe from conversation ${conversationId}:`, error);
		}
	}

	/**
	 * Load conversation history (initial load)
	 *
	 * @param conversationId - The conversation ID
	 * @param limit - Number of messages to load (default: 50)
	 */
	async loadConversationHistory(conversationId: string, limit = 50): Promise<void> {
		if (!browser || !this.supabase) {
			logger.warn('Cannot load history: not initialized or not in browser');
			return;
		}

		this.loadingMessages = true;
		this.loading = true; // Keep for backward compatibility

		try {
			// Use the paginated function which includes JOINs
			const { data, error } = await this.supabase.rpc('get_messages_paginated', {
				p_conversation_id: conversationId,
				p_limit: limit
			});

			if (error) {
				throw error;
			}

			if (data) {
				// Transform DB messages to our Message type
				const transformedMessages: Message[] = data.map((msg) => ({
					id: msg.id,
					conversation_id: msg.conversation_id,
					sender_id: msg.sender_id,
					// Colonne obligatoire : la fonction la rend telle quelle, son type de retour ne le dit pas.
					content: msg.content as Message['content'],
					plain_text: msg.plain_text,
					created_at: msg.created_at,
					edited_at: msg.edited_at,
					deleted_at: msg.deleted_at ?? null,
					is_flagged: msg.is_flagged,
					flag_reason: null, // Not returned by function
					sender_firstname: msg.sender_firstname,
					sender_lastname: msg.sender_lastname,
					sender_avatar_url: msg.sender_avatar_url,
					sender: {
						id: msg.sender_id,
						full_name: `${msg.sender_firstname || ''} ${msg.sender_lastname || ''}`.trim() || null,
						avatar_url: msg.sender_avatar_url
					}
				}));

				// Store messages (newest first in array, but we'll reverse for display)
				this.messages.set(conversationId, transformedMessages);

				// Update hasMore flag
				this.hasMore.set(conversationId, data.length === limit);

				// Load reactions for these messages
				await this.loadReactionsForMessages(conversationId, transformedMessages);

				logger.info(`Loaded ${data.length} messages for conversation ${conversationId}`);
			}
		} catch (error) {
			logger.error(`Failed to load conversation history for ${conversationId}:`, error);
			throw error;
		} finally {
			this.loadingMessages = false;
			this.loading = false;
		}
	}

	/**
	 * Regroupe des lignes `message_reactions` par message, puis par emoji
	 * (`count`, `user_reacted`).
	 *
	 * @param reactions - Lignes lues en base
	 * @returns Réactions agrégées, par identifiant de message
	 */
	private aggregateReactions(
		reactions: Array<
			Pick<MessageReaction, 'id' | 'message_id' | 'user_id' | 'emoji' | 'created_at'>
		>
	): Map<string, MessageReaction[]> {
		const reactionsByMessage = new Map<string, MessageReaction[]>();

		for (const reaction of reactions) {
			const messageReactions = reactionsByMessage.get(reaction.message_id) || [];
			const existing = messageReactions.find((r) => r.emoji === reaction.emoji);

			if (existing) {
				existing.count = (existing.count || 1) + 1;
				if (reaction.user_id === this.userId) {
					existing.user_reacted = true;
				}
			} else {
				messageReactions.push({
					id: reaction.id,
					message_id: reaction.message_id,
					user_id: reaction.user_id,
					emoji: reaction.emoji,
					created_at: reaction.created_at,
					count: 1,
					user_reacted: reaction.user_id === this.userId
				});
			}

			reactionsByMessage.set(reaction.message_id, messageReactions);
		}

		return reactionsByMessage;
	}

	/**
	 * Load reactions for a set of messages
	 * Fetches from message_reactions table, aggregates by emoji, and merges into message objects
	 *
	 * @param conversationId - The conversation ID
	 * @param messages - Messages to load reactions for
	 */
	private async loadReactionsForMessages(
		conversationId: string,
		messages: Message[]
	): Promise<void> {
		if (!this.supabase || messages.length === 0) {
			return;
		}

		const messageIds = messages.map((m) => m.id);

		try {
			const { data: reactions, error } = await this.supabase
				.from('message_reactions')
				.select('id, message_id, user_id, emoji, created_at')
				.in('message_id', messageIds);

			if (error) {
				logger.error('Failed to load reactions:', error);
				return;
			}

			if (reactions && reactions.length > 0) {
				const reactionsByMessage = this.aggregateReactions(reactions);

				// Create NEW message objects with reactions (for Svelte 5 reactivity)
				const messagesWithReactions = messages.map((message) => ({
					...message,
					reactions: reactionsByMessage.get(message.id) || []
				}));

				// Update store with new message objects
				this.messages.set(conversationId, messagesWithReactions);

				logger.trace(`Loaded ${reactions.length} reactions for ${messages.length} messages`);
			}
		} catch (error) {
			logger.error('Failed to load reactions:', error);
		}
	}

	/**
	 * Load more messages (pagination)
	 *
	 * @param conversationId - The conversation ID
	 * @param limit - Number of messages to load (default: 50)
	 */
	async loadMoreMessages(conversationId: string, limit = 50): Promise<void> {
		if (!browser || !this.supabase) {
			logger.warn('Cannot load more messages: not initialized or not in browser');
			return;
		}

		const existingMessages = this.messages.get(conversationId);
		if (!existingMessages || existingMessages.length === 0) {
			logger.warn('No existing messages to paginate from');
			return;
		}

		// Get the oldest message to use as pagination cursor
		const oldestMessage = existingMessages[existingMessages.length - 1];

		this.loadingMessages = true;
		this.loading = true; // Keep for backward compatibility

		try {
			const { data, error } = await this.supabase.rpc('get_messages_paginated', {
				p_conversation_id: conversationId,
				p_before_id: oldestMessage.id,
				p_before_timestamp: oldestMessage.created_at ?? undefined,
				p_limit: limit
			});

			if (error) {
				throw error;
			}

			if (data && data.length > 0) {
				// Transform DB messages
				const transformedMessages: Message[] = data.map((msg) => ({
					id: msg.id,
					conversation_id: msg.conversation_id,
					sender_id: msg.sender_id,
					// Colonne obligatoire : la fonction la rend telle quelle, son type de retour ne le dit pas.
					content: msg.content as Message['content'],
					plain_text: msg.plain_text,
					created_at: msg.created_at,
					edited_at: msg.edited_at,
					deleted_at: msg.deleted_at ?? null,
					is_flagged: msg.is_flagged,
					flag_reason: null,
					sender_firstname: msg.sender_firstname,
					sender_lastname: msg.sender_lastname,
					sender_avatar_url: msg.sender_avatar_url,
					sender: {
						id: msg.sender_id,
						full_name: `${msg.sender_firstname || ''} ${msg.sender_lastname || ''}`.trim() || null,
						avatar_url: msg.sender_avatar_url
					}
				}));

				// Load reactions for these messages first
				await this.loadReactionsForMessages(conversationId, transformedMessages);

				// Append older messages (reactions already loaded)
				const updated = [...existingMessages, ...transformedMessages];
				this.messages.set(conversationId, updated);

				// Update hasMore flag
				this.hasMore.set(conversationId, data.length === limit);

				logger.info(`Loaded ${data.length} more messages for conversation ${conversationId}`);
			} else {
				// No more messages
				this.hasMore.set(conversationId, false);
				logger.info(`No more messages to load for conversation ${conversationId}`);
			}
		} catch (error) {
			logger.error(`Failed to load more messages for ${conversationId}:`, error);
			throw error;
		} finally {
			this.loadingMessages = false;
			this.loading = false;
		}
	}

	/**
	 * Send a message (Optimistic UI → DB → signal Broadcast)
	 *
	 * @param conversationId - The conversation ID
	 * @param content - The message content (plain text or rich JSON)
	 * @param attachments - Optional array of attachment records (without IDs, will be generated)
	 * @returns The sent message or null if failed
	 */
	async sendMessage(
		conversationId: string,
		content: unknown,
		attachments?: Array<{
			file_name: string;
			file_type: string;
			file_size: number;
			storage_path: string;
			public_url: string;
		}>
	): Promise<Message | null> {
		this.lastSendRefusalShown = false;
		if (!browser || !this.supabase || !this.userId) {
			logger.warn('Cannot send message: not initialized');
			return null;
		}

		// If currentUser is missing, try to fetch it
		if (!this.currentUser) {
			logger.info('Fetching user profile for message send...');
			const { data: profile, error: profileError } = await this.supabase
				.from('profiles')
				.select('firstname, lastname, avatar_url')
				.eq('id', this.userId)
				.single();

			// Statistique d'administration : son absence ne ferme pas le tableau de bord,
			// mais un « tout va bien » qu'on n'a pas pu lire doit se voir.
			if (profileError) {
				console.error('Statistique illisible :', profileError);
			}
			this.currentUser = profile
				? {
						firstname: profile.firstname,
						lastname: profile.lastname,
						full_name: `${profile.firstname || ''} ${profile.lastname || ''}`.trim() || null,
						avatar_url: profile.avatar_url
					}
				: { firstname: null, lastname: null, full_name: null, avatar_url: null };
		}

		// Convert content to the expected format
		const messageContent =
			typeof content === 'string'
				? { text: content }
				: (content as Database['public']['Tables']['messages']['Row']['content']);

		// Extract plain text for preview
		const plainText =
			typeof content === 'string' ? content : ((content as { text?: string })?.text ?? null);

		// 1. Create optimistic message
		const optimisticId = crypto.randomUUID();

		// Transform attachments to include IDs
		const messageAttachments: MessageAttachment[] = attachments
			? attachments.map((att) => ({
					id: crypto.randomUUID(),
					...att
				}))
			: [];

		const optimisticMessage: Message = {
			id: optimisticId,
			conversation_id: conversationId,
			sender_id: this.userId,
			content: messageContent,
			plain_text: plainText,
			created_at: new Date().toISOString(),
			edited_at: null,
			deleted_at: null,
			is_flagged: false,
			flag_reason: null,
			attachments: messageAttachments,
			reactions: [],
			is_optimistic: true,
			sender_firstname: this.currentUser.firstname,
			sender_lastname: this.currentUser.lastname,
			sender_avatar_url: this.currentUser.avatar_url,
			sender: {
				id: this.userId,
				full_name: this.currentUser.full_name,
				avatar_url: this.currentUser.avatar_url
			}
		};

		// 2. Add to local state (optimistic UI)
		const existingMessages = this.messages.get(conversationId) || [];
		this.messages.set(conversationId, [optimisticMessage, ...existingMessages]);

		logger.info('Added optimistic message:', optimisticId);

		// 3. Insert to database (persistent, ~200ms)
		try {
			const { data: insertedMessage, error: insertError } = await this.supabase
				.from('messages')
				.insert({
					id: optimisticId,
					conversation_id: conversationId,
					sender_id: this.userId,
					content: messageContent,
					plain_text: plainText
				})
				.select(
					`
				id,
				conversation_id,
				sender_id,
				content,
				plain_text,
				created_at,
				edited_at,
				deleted_at,
				is_flagged,
				flag_reason,
				sender:profiles!sender_id (
					id,
					firstname,
					lastname,
					avatar_url
				)
			`
				)
				.single();

			if (insertError) {
				logger.error('Failed to insert message to DB:', insertError);
				// Refus de la garde « lecture seule » de la base (trigger guard_read_only_author) :
				// reconnu à son texte, car la RLS rend aussi 42501 (élève rendu muet, par exemple).
				if (insertError.message?.includes('Consentement parental requis')) {
					this.lastSendRefusalShown = true;
					toaster.error(
						'Consentement parental requis pour envoyer des messages. Voir avec l’enseignant.'
					);
				} else if (insertError.code === '22001') {
					// Borne de taille de la base (trigger guard_message_taille, écart L124)
					this.lastSendRefusalShown = true;
					toaster.error('Message trop long : raccourcissez-le, ou envoyez-le en plusieurs fois.');
				}
				// Remove optimistic message on failure
				const currentMessages = this.messages.get(conversationId) || [];
				const rollback = currentMessages.filter((msg) => msg.id !== optimisticId);
				this.messages.set(conversationId, rollback);
				return null;
			}

			// 4. Insert attachments if provided
			if (attachments && attachments.length > 0) {
				const attachmentRecords = attachments.map((att) => ({
					message_id: optimisticId,
					file_name: att.file_name,
					file_type: att.file_type,
					file_size: att.file_size,
					storage_path: att.storage_path,
					public_url: att.public_url,
					uploaded_by: this.userId! // Safe to assert non-null as we checked at function start
				}));

				const { error: attachError } = await this.supabase
					.from('message_attachments')
					.insert(attachmentRecords);

				if (attachError) {
					logger.error('Failed to insert attachments:', attachError);
				}
			}

			// 5. Signal aux autres participants (canal privé) : l'identifiant
			// seulement, APRÈS l'écriture du message et de ses pièces jointes — le destinataire relit la ligne en base,
			// qui doit donc déjà exister.
			const channel = supabaseRealtimeManager.getChannel(`chat-${conversationId}`);
			if (channel) {
				channel
					.send({
						type: 'broadcast',
						event: 'new_message',
						payload: {
							type: 'new_message',
							message: { id: optimisticId }
						} satisfies BroadcastMessagePayload
					})
					.catch((err) => logger.error('Failed to broadcast message:', err));
			}

			// 6. Update optimistic message with DB data
			const dbSenderData = Array.isArray(insertedMessage.sender)
				? insertedMessage.sender[0]
				: insertedMessage.sender;
			const dbSenderFirstname = dbSenderData?.firstname ?? null;
			const dbSenderLastname = dbSenderData?.lastname ?? null;
			const dbSenderAvatarUrl = dbSenderData?.avatar_url ?? null;
			const dbSenderFullName =
				`${dbSenderFirstname || ''} ${dbSenderLastname || ''}`.trim() || null;

			const dbMessage: Message = {
				id: insertedMessage.id,
				conversation_id: insertedMessage.conversation_id,
				sender_id: insertedMessage.sender_id,
				content: insertedMessage.content,
				plain_text: insertedMessage.plain_text,
				created_at: insertedMessage.created_at,
				edited_at: insertedMessage.edited_at,
				deleted_at: insertedMessage.deleted_at,
				is_flagged: insertedMessage.is_flagged,
				flag_reason: insertedMessage.flag_reason,
				attachments: messageAttachments,
				reactions: [],
				is_optimistic: false,
				sender_firstname: dbSenderFirstname,
				sender_lastname: dbSenderLastname,
				sender_avatar_url: dbSenderAvatarUrl,
				sender: dbSenderData
					? {
							id: dbSenderData.id,
							full_name: dbSenderFullName,
							avatar_url: dbSenderAvatarUrl
						}
					: undefined
			};

			const currentMessages = this.messages.get(conversationId) || [];
			const updated = currentMessages.map((msg) => (msg.id === optimisticId ? dbMessage : msg));
			this.messages.set(conversationId, updated);

			logger.info('Message sent successfully:', optimisticId);
			return dbMessage;
		} catch (error) {
			logger.error('Failed to send message:', error);
			const currentMessages = this.messages.get(conversationId) || [];
			const rollback = currentMessages.filter((msg) => msg.id !== optimisticId);
			this.messages.set(conversationId, rollback);
			return null;
		}
	}

	/**
	 * Signal `new_message` reçu sur le canal privé de `conversationId`.
	 *
	 * Rien du payload n'est affiché : la ligne est relue en base par son
	 * identifiant (sous RLS). Zéro ligne (id inventé, ou illisible) → rien.
	 *
	 * @param conversationId - La conversation du CANAL (pas celle du payload)
	 * @param payload - Signal validé par Zod (identifiant seulement)
	 */
	private async handleBroadcastMessage(
		conversationId: string,
		payload: BroadcastMessagePayload
	): Promise<void> {
		const messageId = payload.message.id;

		// Déjà affiché : la ligne a déjà été lue en base (ou c'est notre envoi).
		if ((this.messages.get(conversationId) ?? []).some((msg) => msg.id === messageId)) return;

		// Relecture déjà en cours pour cet id.
		if (this.refetchesInFlight.has(messageId)) return;

		// Plafond par conversation : au-delà, on ignore ; postgres_changes reste
		// le filet pour les vrais messages.
		if (!this.acquireSignalRefetchSlot(conversationId)) {
			logger.warn('Trop de signaux sur la conversation, ignoré :', conversationId);
			return;
		}

		this.refetchesInFlight.add(messageId);
		try {
			await this.refetchAndDisplayMessage(messageId, conversationId);
		} finally {
			this.refetchesInFlight.delete(messageId);
		}
	}

	/**
	 * Réserve une relecture dans la fenêtre glissante de la conversation.
	 *
	 * @param conversationId - La conversation du canal
	 * @returns false si le plafond est atteint
	 */
	private acquireSignalRefetchSlot(conversationId: string): boolean {
		const now = Date.now();
		const recent = (this.signalRefetchTimes.get(conversationId) ?? []).filter(
			(t) => now - t < this.SIGNAL_REFETCH_WINDOW_MS
		);
		if (recent.length >= this.SIGNAL_REFETCH_LIMIT) {
			this.signalRefetchTimes.set(conversationId, recent);
			return false;
		}
		recent.push(now);
		this.signalRefetchTimes.set(conversationId, recent);
		return true;
	}

	/**
	 * Le personnel, par identifiant — pour combler ce que la RLS masque, et pour
	 * savoir quels messages le prof peut supprimer (`staffIds`).
	 *
	 * Mis en cache : l'annuaire tient en deux lignes et ne change pas tant que
	 * le chat est ouvert. Le relire à chaque message en temps réel serait un appel
	 * réseau par message reçu. `null` : pas encore lu, ou illisible.
	 */
	private annuairePersonnel = $state.raw<ReadonlyMap<
		string,
		{ id: string; firstname: string | null; lastname: string | null; avatar_url: string | null }
	> | null>(null);

	/** Lecture de l'annuaire en cours, partagée par les appels simultanés. */
	private lectureAnnuaire: Promise<void> | null = null;

	/**
	 * Identifiants du personnel (prof, admin). `null` : inconnus — ne pas en
	 * conclure qu'un auteur est un élève.
	 */
	readonly staffIds = $derived<ReadonlySet<string> | null>(
		this.annuairePersonnel ? new Set(this.annuairePersonnel.keys()) : null
	);

	/**
	 * Lit l'annuaire du personnel s'il ne l'est pas déjà. Ne lève jamais : en cas
	 * d'échec, il reste inconnu et la demande suivante le relit.
	 */
	async loadStaffDirectory(): Promise<void> {
		if (this.annuairePersonnel || !this.supabase) return;

		if (!this.lectureAnnuaire) {
			const lecture = this.fetchStaffDirectory(this.supabase).finally(() => {
				// Chat rouvert entre-temps : ne pas effacer la lecture suivante.
				if (this.lectureAnnuaire === lecture) this.lectureAnnuaire = null;
			});
			this.lectureAnnuaire = lecture;
		}
		await this.lectureAnnuaire;
	}

	private async fetchStaffDirectory(supabase: SupabaseClient<Database>): Promise<void> {
		try {
			const { data, error } = await supabase.rpc('get_staff_directory');
			// Chat fermé pendant la lecture : `cleanup()` a tout remis à zéro.
			if (this.supabase !== supabase) return;
			// Il y a toujours un prof : un annuaire vide est une lecture manquée.
			if (error || !data || data.length === 0) {
				logger.warn('Annuaire du personnel illisible :', error);
				return;
			}
			this.annuairePersonnel = new Map(
				data.map((m) => [
					m.id,
					{ id: m.id, firstname: m.firstname, lastname: m.lastname, avatar_url: m.avatar_url }
				])
			);
		} catch (error) {
			logger.warn('Annuaire du personnel illisible :', error);
		}
	}

	private async staffMember(id: string | null) {
		if (!id) return null;
		await this.loadStaffDirectory();
		return this.annuairePersonnel?.get(id) ?? null;
	}

	/** Fiche d'un autre élève (camarade, ami). Illisible ou en panne : `null`, message sans nom. */
	private async peerProfile(id: string | null) {
		if (!id || !this.supabase) return null;
		const { data, error } = await fetchPeerProfiles(this.supabase, [id]);
		if (error) logger.warn('Fiche de l’expéditeur illisible :', error);
		return data?.[0] ?? null;
	}

	/**
	 * Handle incoming postgres_changes message (300ms, source of truth with JOINs)
	 *
	 * @param newMessage - The raw message row from postgres_changes
	 */
	private async handlePostgresMessage(
		newMessage: Database['public']['Tables']['messages']['Row']
	): Promise<void> {
		await this.refetchAndDisplayMessage(newMessage.id);
	}

	/**
	 * Relit un message en base (sous RLS, expéditeur joint) et l'affiche : seule
	 * source de ce qui est affiché en temps réel.
	 *
	 * @param messageId - Identifiant du message à relire
	 * @param expectedConversationId - Si fourni (signal broadcast), une ligne d'une
	 *   autre conversation est ignorée
	 */
	private async refetchAndDisplayMessage(
		messageId: string,
		expectedConversationId?: string
	): Promise<void> {
		if (!this.supabase) {
			logger.warn('Cannot handle message: not initialized');
			return;
		}

		try {
			// Fetch full message with JOINs (sender profile)
			const { data, error } = await this.supabase
				.from('messages')
				.select(
					`
					*,
					sender:profiles!sender_id(id, firstname, lastname, avatar_url)
				`
				)
				.eq('id', messageId)
				.single();

			// Zéro ligne (PGRST116) : id inexistant, ou masqué par la RLS — la RLS
			// échoue en silence. Rien à afficher, ce n'est pas une panne.
			if (error?.code === 'PGRST116' || (!error && !data)) {
				logger.warn('Message introuvable ou illisible :', messageId);
				return;
			}
			if (error) {
				throw error;
			}

			if (expectedConversationId && data.conversation_id !== expectedConversationId) {
				logger.warn('Signal reçu pour un message d’une autre conversation :', messageId);
				return;
			}

			// Transform to Message type
			// Extract sender info (handle both array and object formats from Supabase)
			//
			// ⚠️ La jointure rend `null` quand l'expéditeur est le PROFESSEUR : la
			// lecture des profils est bornée aux camarades, amis et
			// co-participants, et un prof n'entre dans aucune de ces cases. Le
			// message arrivait alors sans nom ni avatar, puis le nom réapparaissait
			// au rechargement (le chargement passe, lui, par un RPC qui le rend) —
			// une incohérence visible à l'écran.
			const brut = Array.isArray(data.sender) ? data.sender[0] : data.sender;
			const senderData =
				brut ??
				(await this.staffMember(data.sender_id)) ??
				(await this.peerProfile(data.sender_id));
			const senderFirstname = senderData?.firstname ?? null;
			const senderLastname = senderData?.lastname ?? null;
			const senderAvatarUrl = senderData?.avatar_url ?? null;
			const senderFullName = `${senderFirstname || ''} ${senderLastname || ''}`.trim() || null;

			const fullMessage: Message = {
				id: data.id,
				conversation_id: data.conversation_id,
				sender_id: data.sender_id,
				content: data.content,
				plain_text: data.plain_text,
				created_at: data.created_at,
				edited_at: data.edited_at,
				deleted_at: data.deleted_at,
				is_flagged: data.is_flagged,
				flag_reason: data.flag_reason,
				sender_firstname: senderFirstname,
				sender_lastname: senderLastname,
				sender_avatar_url: senderAvatarUrl,
				sender: senderData
					? {
							id: senderData.id ?? '',
							full_name: senderFullName,
							avatar_url: senderAvatarUrl
						}
					: undefined
			};

			const existingMessages = this.messages.get(data.conversation_id) || [];

			// Rapprochement par identifiant SEULEMENT (l'envoi optimiste réutilise
			// l'id inséré en base). Pas de repli sur `created_at` : un participant
			// pourrait masquer le message d'un autre en copiant son horodatage.
			const existingIndex = existingMessages.findIndex((msg) => msg.id === data.id);

			if (existingIndex !== -1) {
				// Replace existing message with full DB version (with JOINs)
				const updated = [...existingMessages];
				updated[existingIndex] = fullMessage;
				this.messages.set(data.conversation_id, updated);

				logger.info('Replaced broadcast/optimistic message with DB version:', data.id);
			} else {
				// Message not found (from other device?), append
				this.messages.set(data.conversation_id, [fullMessage, ...existingMessages]);

				logger.info('Added new message from postgres_changes:', data.id);
			}
		} catch (error) {
			logger.error('Failed to handle postgres_changes message:', error);
		}
	}

	/**
	 * Signal `message_reaction` : relit en base les réactions du message et les
	 * remplace. Rien du payload (auteur, emoji, ajout/retrait) n'est appliqué.
	 * Un message absent de l'écran (donc jamais relu en base) est ignoré. Les
	 * signaux d'un même message sont regroupés (une relecture par rafale), ce
	 * qui évite aussi des lectures revenant dans le désordre.
	 *
	 * @param payload - Signal validé par Zod (identifiant du message seulement)
	 */
	private handleReaction(payload: BroadcastReactionPayload): void {
		const { messageId } = payload;
		const displayed = [...this.messages.values()].some((msgs) =>
			msgs.some((msg) => msg.id === messageId)
		);
		if (!displayed) return;

		const pending = this.reactionTimers.get(messageId);
		if (pending) clearTimeout(pending);

		this.reactionTimers.set(
			messageId,
			setTimeout(() => {
				this.reactionTimers.delete(messageId);
				void this.reloadReactions(messageId);
			}, this.REACTION_DEBOUNCE_MS)
		);
	}

	/**
	 * Relit en base les réactions d'un message affiché et les remplace.
	 *
	 * @param messageId - Message dont les réactions ont changé
	 */
	private async reloadReactions(messageId: string): Promise<void> {
		if (!this.supabase) return;

		try {
			const { data: rows, error } = await this.supabase
				.from('message_reactions')
				.select('id, message_id, user_id, emoji, created_at')
				.eq('message_id', messageId);

			if (error) {
				logger.error('Failed to reload reactions:', error);
				return;
			}

			// La conversation est recherchée APRÈS la lecture : l'écran a pu changer.
			const conversationId = [...this.messages.entries()].find(([, msgs]) =>
				msgs.some((msg) => msg.id === messageId)
			)?.[0];
			if (!conversationId) return;

			const reactions = this.aggregateReactions(rows ?? []).get(messageId) ?? [];
			const messages = this.messages.get(conversationId) ?? [];
			this.messages.set(
				conversationId,
				messages.map((msg) => (msg.id === messageId ? { ...msg, reactions } : msg))
			);

			logger.info('Reactions reloaded from DB:', messageId);
		} catch (error) {
			logger.error('Failed to reload reactions:', error);
		}
	}

	/**
	 * Handle incoming read receipt
	 *
	 * @param payload - Read receipt payload
	 */
	private handleReadReceipt(payload: BroadcastReadReceiptPayload): void {
		// This would update read status UI - implement as needed
		logger.info('Read receipt received:', payload);
	}

	/**
	 * Get messages for a conversation
	 *
	 * @param conversationId - The conversation ID
	 * @returns Array of messages (oldest first, for chronological display)
	 */
	getMessages(conversationId: string): Message[] {
		const messages = this.messages.get(conversationId);
		// Reverse to display in chronological order (oldest first)
		return messages ? messages.slice().reverse() : [];
	}

	/**
	 * Check if more messages can be loaded
	 *
	 * @param conversationId - The conversation ID
	 * @returns True if more messages exist
	 */
	canLoadMore(conversationId: string): boolean {
		return this.hasMore.get(conversationId) ?? false;
	}

	/**
	 * Set the active conversation ID and subscribe to it
	 * @param conversationId - Conversation ID or null to clear
	 */
	setActiveConversation(conversationId: string | null): void {
		if (!browser) {
			logger.warn('Cannot set active conversation on server');
			return;
		}

		// Unsubscribe from previous conversation
		if (this.activeConversationId && this.activeConversationId !== conversationId) {
			this.unsubscribeFromConversation(this.activeConversationId).catch((err) =>
				logger.error('Failed to unsubscribe:', err)
			);
		}

		// Set new active conversation
		this.activeConversationId = conversationId;

		// If setting to a conversation, subscribe to it
		if (conversationId) {
			this.subscribeToConversation(conversationId)
				.then(() => this.loadConversationHistory(conversationId))
				.catch((err) => logger.error('Failed to load conversation:', err));

			// Mark conversation as read
			this.markConversationAsRead(conversationId);
		}
	}

	/**
	 * Load all conversations for the current user
	 * Uses the get_user_conversations RPC which returns conversations with metadata
	 *
	 * @throws {Error} If RPC call fails - caller should handle gracefully
	 */
	async loadConversations(): Promise<void> {
		if (!browser || !this.supabase || !this.userId) {
			logger.warn('Cannot load conversations: not initialized');
			return;
		}

		this.loadingConversations = true;

		try {
			// Call get_user_conversations RPC (exists in migration 042)
			const { data, error } = await this.supabase.rpc('get_user_conversations', {
				p_user_id: this.userId
			});

			if (error) {
				throw error;
			}

			if (data) {
				// Clear existing conversations
				this.conversationsMap.clear();

				// Populate conversations map
				data.forEach((conv) => {
					this.conversationsMap.set(conv.conversation_id, {
						id: conv.conversation_id,
						name: conv.name,
						is_group: conv.is_group,
						class_id: conv.class_id,
						last_message_preview: conv.last_message_preview,
						last_message_at: conv.last_message_at,
						unread_count: conv.unread_count,
						participant_count: conv.participant_count,
						other_user_id: conv.other_user_id,
						other_user_firstname: conv.other_user_firstname,
						other_user_lastname: conv.other_user_lastname,
						other_user_avatar_url: conv.other_user_avatar_url,
						is_muted: conv.is_muted,
						created_at: null, // Not returned by RPC
						updated_at: null // Not returned by RPC
					});
				});

				logger.info(`Loaded ${data.length} conversations`);
			}
		} catch (error) {
			logger.error('Failed to load conversations:', error);
			throw error;
		} finally {
			this.loadingConversations = false;
		}
	}

	/**
	 * Mark a conversation as read (clears unread count)
	 * Uses optimistic update for instant UI feedback
	 *
	 * @param conversationId - Conversation ID
	 * @private
	 * @note Errors are logged but NOT thrown (non-critical operation)
	 * @note Uses optimistic update - unread count cleared immediately, rolled back on error
	 */
	private async markConversationAsRead(conversationId: string): Promise<void> {
		if (!browser || !this.supabase || !this.userId) {
			return;
		}

		// Get conversation for optimistic update and rollback
		const conv = this.conversationsMap.get(conversationId);
		if (!conv) {
			logger.warn('Cannot mark as read: conversation not found', conversationId);
			return;
		}

		// Store original unread count for potential rollback
		const originalUnreadCount = conv.unread_count;

		// Optimistic update: Set unread count to 0 immediately (instant UI feedback)
		this.conversationsMap.set(conversationId, {
			...conv,
			unread_count: 0
		});

		try {
			// Call mark_conversation_read RPC (exists in migration 037)
			const { error } = await this.supabase.rpc('mark_conversation_read', {
				p_conversation_id: conversationId,
				p_user_id: this.userId
			});

			if (error) {
				throw error;
			}

			logger.trace('Marked conversation as read:', conversationId);
		} catch (error) {
			logger.error('Failed to mark conversation as read:', error);

			// Rollback optimistic update on error
			this.conversationsMap.set(conversationId, {
				...conv,
				unread_count: originalUnreadCount
			});

			// Non-critical error, don't throw
		}
	}

	/**
	 * Create or find a 1-on-1 chat conversation with a friend
	 * RPC has built-in duplicate detection, returns existing conversation if found
	 * @param friendId - Friend's user ID
	 * @returns Conversation ID or null if failed
	 */
	async create1on1Chat(friendId: string): Promise<string | null> {
		if (!browser || !this.supabase || !this.userId) {
			logger.warn('Cannot create chat: not initialized');
			return null;
		}

		// Note: Friendship validation is done server-side in the create_1on1_chat RPC
		// via validate_1on1_chat_creation() which checks for accepted friendships

		try {
			// Call create_1on1_chat RPC (exists in migration 037)
			// RPC has built-in duplicate detection, returns existing conversation if found
			const { data, error } = await this.supabase.rpc('create_1on1_chat', {
				p_user1_id: this.userId,
				p_user2_id: friendId
			});

			if (error) {
				throw error;
			}

			if (!data) {
				logger.error('create_1on1_chat RPC returned no data');
				throw new Error('No conversation ID returned');
			}

			logger.info('Created/found 1-on-1 chat:', data);

			// Reload conversations to get the new one
			await this.loadConversations();

			return data; // RPC returns UUID
		} catch (error) {
			logger.error('Failed to create 1-on-1 chat:', error);
			return null;
		}
	}

	/**
	 * Toggle reaction on a message (add or remove)
	 * Persists to database and broadcasts to other users
	 *
	 * @param messageId - Message ID
	 * @param emoji - Emoji to toggle
	 */
	async toggleReaction(messageId: string, emoji: string): Promise<void> {
		if (!browser || !this.userId || !this.supabase) {
			logger.warn('Cannot toggle reaction: not initialized');
			return;
		}

		// Find message and conversation
		let foundConversationId: string | null = null;
		let foundMessage: Message | null = null;

		for (const [conversationId, messages] of this.messages.entries()) {
			const message = messages.find((msg) => msg.id === messageId);
			if (message) {
				foundConversationId = conversationId;
				foundMessage = message;
				break;
			}
		}

		if (!foundConversationId || !foundMessage) {
			logger.warn('Message not found for reaction:', messageId);
			return;
		}

		// Optimistic update: determine action before API call
		// Reactions are aggregated by emoji with count and user_reacted
		const currentReactions = foundMessage.reactions || [];

		// Check if user already reacted with this emoji
		const existingEmojiIndex = currentReactions.findIndex((r) => r.emoji === emoji);
		const existingReaction =
			existingEmojiIndex !== -1 ? currentReactions[existingEmojiIndex] : null;
		const isAdding = !existingReaction?.user_reacted;

		// Create new reactions array (immutable update for reactivity)
		let newReactions: MessageReaction[];
		if (isAdding) {
			if (existingReaction) {
				// Increment existing emoji count
				newReactions = currentReactions.map((r) =>
					r.emoji === emoji ? { ...r, count: (r.count || 1) + 1, user_reacted: true } : r
				);
			} else {
				// Add new emoji reaction
				newReactions = [
					...currentReactions,
					{
						id: crypto.randomUUID(),
						message_id: messageId,
						user_id: this.userId,
						emoji,
						created_at: new Date().toISOString(),
						count: 1,
						user_reacted: true
					}
				];
			}
		} else {
			// Remove user's reaction
			if (existingReaction && (existingReaction.count || 1) > 1) {
				// Decrement count
				newReactions = currentReactions.map((r) =>
					r.emoji === emoji ? { ...r, count: (r.count || 1) - 1, user_reacted: false } : r
				);
			} else {
				// Remove the emoji entirely
				newReactions = currentReactions.filter((r) => r.emoji !== emoji);
			}
		}

		// Create new message object with updated reactions (for Svelte reactivity)
		const updatedMessage = { ...foundMessage, reactions: newReactions };

		// Update messages array with new message object
		const messages = this.messages.get(foundConversationId)!;
		const updatedMessages = messages.map((msg) => (msg.id === messageId ? updatedMessage : msg));
		this.messages.set(foundConversationId, updatedMessages);

		// Update foundMessage reference for rollback
		foundMessage = updatedMessage;

		try {
			// Persist to database via RPC
			const { error } = await this.supabase.rpc('toggle_reaction', {
				p_message_id: messageId,
				p_emoji: emoji
			});

			if (error) {
				throw error;
			}

			// Broadcast to other users
			const channel = supabaseRealtimeManager.getChannel(`chat-${foundConversationId}`);
			if (channel) {
				channel
					.send({
						type: 'broadcast',
						event: 'message_reaction',
						payload: {
							type: 'message_reaction',
							messageId
						} satisfies BroadcastReactionPayload
					})
					.catch((err) => logger.error('Failed to broadcast reaction:', err));
			}

			logger.trace('Reaction toggled:', { messageId, emoji, action: isAdding ? 'add' : 'remove' });
		} catch (error) {
			// Rollback optimistic update on error
			logger.error('Failed to toggle reaction:', error);

			// Restore original reactions (reverse of what we did)
			const currentReactionsForRollback = foundMessage.reactions || [];
			let rolledBackReactions: MessageReaction[];

			if (isAdding) {
				// We added a reaction, so remove it
				const existingIdx = currentReactionsForRollback.findIndex((r) => r.emoji === emoji);
				if (existingIdx !== -1) {
					const existing = currentReactionsForRollback[existingIdx];
					if ((existing.count || 1) > 1) {
						// Decrement count
						rolledBackReactions = currentReactionsForRollback.map((r) =>
							r.emoji === emoji ? { ...r, count: (r.count || 1) - 1, user_reacted: false } : r
						);
					} else {
						// Remove entirely
						rolledBackReactions = currentReactionsForRollback.filter((r) => r.emoji !== emoji);
					}
				} else {
					rolledBackReactions = currentReactionsForRollback;
				}
			} else {
				// We removed a reaction, so add it back
				const existingIdx = currentReactionsForRollback.findIndex((r) => r.emoji === emoji);
				if (existingIdx !== -1) {
					// Increment count
					rolledBackReactions = currentReactionsForRollback.map((r) =>
						r.emoji === emoji ? { ...r, count: (r.count || 1) + 1, user_reacted: true } : r
					);
				} else {
					// Add back
					rolledBackReactions = [
						...currentReactionsForRollback,
						{
							id: crypto.randomUUID(),
							message_id: messageId,
							user_id: this.userId,
							emoji,
							created_at: new Date().toISOString(),
							count: 1,
							user_reacted: true
						}
					];
				}
			}

			// Create new message object for rollback
			const rolledBackMessage = { ...foundMessage, reactions: rolledBackReactions };

			// Update messages array
			const currentMessages = this.messages.get(foundConversationId)!;
			const rolledBackMessages = currentMessages.map((msg) =>
				msg.id === messageId ? rolledBackMessage : msg
			);
			this.messages.set(foundConversationId, rolledBackMessages);
		}
	}

	/**
	 * Report a message as inappropriate
	 * Calls the /api/chat/reports endpoint
	 *
	 * @param messageId - Message ID to report
	 * @param reason - Report reason
	 * @param details - Additional details (optional)
	 * @returns True if successful, false otherwise
	 */
	async reportMessage(
		messageId: string,
		reason: 'spam' | 'harassment' | 'inappropriate' | 'other',
		details?: string
	): Promise<boolean> {
		if (!browser || !this.supabase) {
			logger.warn('Cannot report message: not initialized');
			return false;
		}

		try {
			const response = await fetch('/api/chat/reports', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					messageId,
					reason,
					details: details ?? undefined
				})
			});

			if (!response.ok) {
				const errorData = await response.json().catch(() => ({ message: 'Unknown error' }));
				throw new Error(errorData.message || 'Impossible de signaler le message');
			}

			logger.info('Message reported:', messageId, reason);
			return true;
		} catch (error) {
			logger.error('Failed to report message:', error);
			return false;
		}
	}

	/**
	 * Load messages for a conversation (convenience wrapper)
	 * @param conversationId - Conversation ID
	 * @param limit - Number of messages to load
	 * @param beforeId - Load messages before this ID (pagination)
	 * @param _beforeTimestamp - Load messages before this timestamp
	 */
	async loadMessages(
		conversationId: string,
		limit = 50,
		beforeId?: string,
		_beforeTimestamp?: string | null
	): Promise<void> {
		if (beforeId) {
			return this.loadMoreMessages(conversationId, limit);
		}
		return this.loadConversationHistory(conversationId, limit);
	}

	/**
	 * Generate a short-lived signed URL for a chat attachment (finding M1).
	 *
	 * `chat-attachments` is a PRIVATE bucket — files have no public URL. A
	 * participant reads them through a signed URL; the storage.objects policy
	 * "Users can view chat attachments in their conversations" authorizes the
	 * signing (path prefix = conversation_id → participant check).
	 */
	async getAttachmentSignedUrl(storagePath: string): Promise<string | null> {
		if (!browser || !this.supabase || !storagePath) return null;
		const { data, error } = await this.supabase.storage
			.from('chat-attachments')
			.createSignedUrl(storagePath, 3600); // 1h
		if (error) {
			logger.error('Failed to sign chat attachment URL:', error);
			return null;
		}
		return data?.signedUrl ?? null;
	}

	// =========================================================================
	// RECONNECTION LOGIC (copied from presence.svelte.ts pattern)
	// =========================================================================

	/**
	 * Handle system errors from the Realtime channel.
	 * Triggers reconnection logic with exponential backoff.
	 *
	 * @param conversationId - The conversation that experienced the error
	 */
	private handleSystemError(conversationId: string): void {
		if (!browser) return;

		logger.warn('Chat channel system error detected', { conversationId });

		// Prevent concurrent reconnection attempts for this conversation
		if (this.isReconnecting.get(conversationId)) {
			logger.trace('Reconnection already in progress, ignoring additional error event', {
				conversationId
			});
			return;
		}

		// Clear existing reconnect timer if any
		const existingTimer = this.reconnectTimers.get(conversationId);
		if (existingTimer) {
			clearTimeout(existingTimer);
			this.reconnectTimers.delete(conversationId);
		}

		// Check if we've exceeded max attempts
		const attempts = this.reconnectAttempts.get(conversationId) ?? 0;
		if (attempts >= this.MAX_RECONNECT_ATTEMPTS) {
			logger.error('Max reconnection attempts reached for chat', {
				conversationId,
				attempts
			});
			return;
		}

		// Calculate delay with exponential backoff
		const delay = this.RECONNECT_DELAY_MS * Math.pow(2, attempts);
		this.reconnectAttempts.set(conversationId, attempts + 1);

		logger.info('Scheduling chat reconnection', {
			conversationId,
			attempt: attempts + 1,
			delayMs: delay
		});

		this.isReconnecting.set(conversationId, true);

		const timer = setTimeout(() => {
			void this.reconnectConversation(conversationId);
		}, delay);

		this.reconnectTimers.set(conversationId, timer);
	}

	/**
	 * Reconnect to a conversation's Realtime channel.
	 * Unsubscribes from current channel and re-subscribes with fresh state.
	 *
	 * @param conversationId - The conversation to reconnect
	 */
	private async reconnectConversation(conversationId: string): Promise<void> {
		if (!browser || !this.supabase || !this.userId) {
			this.isReconnecting.set(conversationId, false);
			return;
		}

		const attempts = this.reconnectAttempts.get(conversationId) ?? 0;
		logger.info('Attempting chat reconnection', {
			conversationId,
			attempt: attempts
		});

		try {
			// Unsubscribe from current channel (don't clear messages)
			const channelName = `chat-${conversationId}`;
			await supabaseRealtimeManager.unsubscribeChannel(channelName);

			// Small delay before reconnecting
			await new Promise((resolve) => setTimeout(resolve, 1000));

			// Re-subscribe to the conversation
			await this.subscribeToConversation(conversationId);

			// Reset reconnection state on success
			this.reconnectAttempts.set(conversationId, 0);
			this.isReconnecting.set(conversationId, false);

			logger.info('Chat reconnection successful', { conversationId });
		} catch (error) {
			logger.error('Chat reconnection failed', { conversationId, error });

			// Reset reconnecting flag before triggering another attempt
			this.isReconnecting.set(conversationId, false);

			// Trigger another reconnection attempt
			this.handleSystemError(conversationId);
		}
	}

	/**
	 * Full cleanup - call on logout or when chat is no longer needed
	 * Clears all state, subscriptions, and timers
	 */
	async cleanup(): Promise<void> {
		if (!browser) return;

		logger.info('Chat store cleanup starting');

		// Tout l'état est remis à zéro AVANT d'attendre la fermeture des canaux :
		// une fenêtre de chat remontée aussitôt (retour arrière) peut ainsi
		// réinitialiser le store sans que cette fin de nettoyage ne l'efface.
		// Conversations chargées ET conversation active (abonnée avant que son
		// historique ne soit arrivé).
		const conversationIds = new Set(this.messages.keys());
		if (this.activeConversationId) conversationIds.add(this.activeConversationId);

		this.messages.clear();
		this.conversationsMap.clear();
		this.hasMore.clear();
		this.activeConversationId = null;

		// Clear all reconnection state
		for (const timer of this.reconnectTimers.values()) {
			clearTimeout(timer);
		}
		this.reconnectTimers.clear();

		for (const timer of this.reactionTimers.values()) {
			clearTimeout(timer);
		}
		this.reactionTimers.clear();
		this.refetchesInFlight.clear();
		this.signalRefetchTimes.clear();
		this.reconnectAttempts.clear();
		this.isReconnecting.clear();

		// Clear client references
		this.supabase = null;
		this.userId = null;
		this.currentUser = null;
		this.annuairePersonnel = null;
		this.lectureAnnuaire = null;

		// Unsubscribe from all active conversations
		for (const conversationId of conversationIds) {
			try {
				await this.unsubscribeFromConversation(conversationId);
			} catch (error) {
				logger.error('Error unsubscribing during cleanup', { conversationId, error });
			}
		}

		logger.info('Chat store cleanup complete');
	}
}

export const chatStore = new ChatStore();
