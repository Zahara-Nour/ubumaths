/**
 * Pièces jointes d'un message du chat signalé, lues par le modérateur (écart L143)
 * ===============================================================================
 *
 * Le modérateur juge ce que le destinataire voyait (principe de T36) : le texte du
 * message ET ses pièces jointes. Décision de David (2026-12-05, accès (a)) : le prof
 * ou l'admin qui examine un signalement ouvre les pièces jointes du MESSAGE SIGNALÉ
 * seulement, jamais celles des messages de contexte.
 *
 * Le bucket `chat-attachments` est privé et sa policy de storage réserve la signature
 * aux participants de la conversation : le modérateur n'en est pas. L'accès est donc
 * décidé ici (l'appelant a déjà vérifié le rôle prof/admin), puis le client service
 * lit les lignes et signe le lien :
 *   - un signalement existe pour ce message (`message_reports`) ;
 *   - la pièce jointe appartient à ce message ;
 *   - son chemin a la forme que l'application produit, rangé sous la conversation du
 *     message (`<conversation>/<uuid>/<nom>`, cf. `uploadChatAttachment`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

/** Pièce jointe montrée au modérateur : ce que la liste du destinataire affiche. */
export interface ReportedAttachment {
	id: string;
	file_name: string;
	file_type: string;
	file_size: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Bucket privé des pièces jointes du chat. */
export const CHAT_ATTACHMENT_BUCKET = 'chat-attachments';

/** Durée de vie du lien de lecture : celle du chat (une heure). */
export const REPORTED_ATTACHMENT_URL_TTL_SECONDS = 3600;

const UUID = '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}';

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Le chemin a la forme que l'application produit, sous la conversation du message :
 * `<conversation>/<uuid>/<horodatage>_<nom nettoyé par sanitizeForStorage>`. Le client
 * service signe ce qu'on lui donne : sans cette garde, une ligne pointant ailleurs
 * (`..`, `%2e%2e`, autre conversation) ferait signer un fichier hors du message.
 */
export function isChatAttachmentPath(path: string, conversationId: string): boolean {
	if (!new RegExp(`^${UUID}$`).test(conversationId)) return false;
	const match = new RegExp(`^(${UUID})/${UUID}/([A-Za-z0-9._-]{1,220})$`).exec(path);
	if (!match) return false;
	if (match[1].toLowerCase() !== conversationId.toLowerCase()) return false;
	return match[2] !== '.' && match[2] !== '..';
}

/** Le message a au moins un signalement (quel que soit son statut). */
async function isReported(serviceClient: Client, messageId: string): Promise<boolean> {
	const { count, error } = await serviceClient
		.from('message_reports')
		.select('id', { count: 'exact', head: true })
		.eq('message_id', messageId);
	if (error || count === null) {
		throw new Error(`Signalements illisibles : ${error?.message ?? 'inconnu'}`);
	}
	return count > 0;
}

/**
 * Pièces jointes du message signalé, sans lien (le lien est signé à l'ouverture).
 * Liste vide si le message n'est pas signalé. L'appelant a vérifié le rôle prof/admin.
 */
export async function listReportedMessageAttachments(
	serviceClient: Client,
	messageId: string
): Promise<ReportedAttachment[]> {
	if (!(await isReported(serviceClient, messageId))) return [];

	const { data, error } = await serviceClient
		.from('message_attachments')
		.select('id, file_name, file_type, file_size, created_at')
		.eq('message_id', messageId)
		.order('created_at', { ascending: true });
	if (error) {
		throw new Error(`Pièces jointes illisibles : ${error.message}`);
	}
	return (data ?? []).map(({ id, file_name, file_type, file_size }) => ({
		id,
		file_name,
		file_type,
		file_size
	}));
}

/**
 * Lien de lecture temporaire d'une pièce jointe du message signalé, ou null si le
 * message n'est pas signalé, si la pièce jointe n'est pas la sienne ou si son chemin
 * n'a pas la forme attendue. L'appelant a vérifié le rôle prof/admin.
 */
export async function getReportedAttachmentDownloadUrl(
	serviceClient: Client,
	messageId: string,
	attachmentId: string
): Promise<string | null> {
	if (!(await isReported(serviceClient, messageId))) return null;

	const { data: attachment, error } = await serviceClient
		.from('message_attachments')
		.select('storage_path, file_name, message:messages!inner(conversation_id)')
		.eq('id', attachmentId)
		.eq('message_id', messageId)
		.maybeSingle();
	if (error) {
		throw new Error(`Pièce jointe illisible : ${error.message}`);
	}
	if (!attachment) return null;
	const message = Array.isArray(attachment.message) ? attachment.message[0] : attachment.message;
	if (!message || !isChatAttachmentPath(attachment.storage_path, message.conversation_id)) {
		return null;
	}

	const { data, error: signError } = await serviceClient.storage
		.from(CHAT_ATTACHMENT_BUCKET)
		.createSignedUrl(attachment.storage_path, REPORTED_ATTACHMENT_URL_TTL_SECONDS, {
			download: attachment.file_name
		});
	if (signError || !data) {
		throw new Error(`Lien de lecture impossible : ${signError?.message ?? 'inconnu'}`);
	}
	return data.signedUrl;
}
