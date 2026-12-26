/**
 * Server-side notification utilities
 *
 * Écriture des notifications système (client service), lecture et accusés de lecture
 * (client du compte). Personne n'écrit de notification à la main : le prof passe par la
 * messagerie.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { fetchStaffDirectory, indexStaffById } from './staff-directory';
import type { Database } from '#lib/types/database.ts';
import type {
	CreateSystemNotificationData,
	NotificationWithDetails,
	NotificationType,
	NotificationPriority,
	NotificationTargetType,
	SystemEventType
} from '#lib/types/notification.ts';
import { escapeHtml } from '#lib/utils/html-escape.ts';
import { createServiceRoleClient } from './serviceRoleClient';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/notifications');

/**
 * Assainit le HTML d'une notification, en chargeant l'assainisseur à la demande.
 *
 * `./sanitization` s'appuie sur `isomorphic-dompurify`, donc sur jsdom (~650 modules,
 * ~70 % du démarrage du serveur mesuré le 2026-11-09). Ce module est importé par
 * `hooks.server.ts` (via `errorMonitoring`) : un import statique faisait payer jsdom à
 * chaque démarrage à froid, alors qu'on n'en a besoin qu'à l'écriture d'une notification.
 */
async function sanitizeMessage(html: string): Promise<string> {
	const { sanitizeNotificationHtml } = await import('./sanitization');
	return sanitizeNotificationHtml(html);
}

type SupabaseClientType = SupabaseClient<Database>;

/** Rang d'affichage d'une priorité : urgente d'abord, puis importante, puis normale. */
const PRIORITY_RANK: Record<NotificationPriority, number> = { urgent: 0, important: 1, normal: 2 };

/** Une priorité inconnue passe en dernier, avec les normales. */
function priorityRank(priority: string): number {
	return priority in PRIORITY_RANK ? PRIORITY_RANK[priority as NotificationPriority] : 2;
}
type NotificationInsert = Database['public']['Tables']['notifications']['Insert'];

/**
 * Champs d'une notification système : `is_system` et `created_by` sont imposés par
 * `insertSystemNotification`, l'appelant ne peut pas les choisir.
 */
export type SystemNotificationRow = Omit<NotificationInsert, 'is_system' | 'created_by'> & {
	system_event_type: string;
};

/**
 * Insère une notification système (sans auteur) avec le client service.
 *
 * C'est le SEUL chemin d'écriture d'une notification système : la base refuse
 * désormais ces insertions aux comptes connectés (sinon un élève pouvait diffuser
 * une notification « système » à toute l'école). Le client service passe outre la RLS,
 * donc les cibles sont décidées ici, par le code serveur, jamais par le navigateur.
 */
export async function insertSystemNotification(
	row: SystemNotificationRow
): Promise<{ error: { message: string } | null }> {
	const { error } = await createServiceRoleClient()
		.from('notifications')
		.insert({
			...row,
			// Défense en profondeur : le message peut contenir un texte saisi par un élève.
			message: await sanitizeMessage(row.message),
			is_system: true,
			created_by: null
		});
	return { error };
}

/**
 * Create a system notification (automatic)
 *
 * Écrite par le client service (cf. `insertSystemNotification`).
 */
export async function createSystemNotification(
	data: CreateSystemNotificationData
): Promise<{ success: boolean; error?: string }> {
	try {
		const expiresAt = new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString();

		const { error: insertError } = await insertSystemNotification({
			title: data.title,
			message: data.message, // nettoyé par insertSystemNotification
			type: data.type,
			priority: data.priority,
			action_label: data.action_label || null,
			action_url: data.action_url || null,
			target_type: data.target_type,
			target_roles: data.target_roles || null,
			target_class_ids: data.target_class_ids || null,
			target_user_ids: data.target_user_ids || null,
			about_user_id: data.about_user_id || null,
			expires_at: expiresAt,
			system_event_type: data.system_event_type,
			deleted_at: null
		});

		if (insertError) {
			logger.error('Error creating system notification:', insertError);
			return { success: false, error: 'Erreur lors de la création de la notification système' };
		}

		return { success: true };
	} catch (error) {
		logger.error('Error in createSystemNotification:', error);
		return { success: false, error: 'Erreur inattendue' };
	}
}

/**
 * Get unread notifications for a user with pagination
 *
 * Returns notifications sorted by priority (urgent first) then date (newest first)
 *
 * Performance: Uses RPC call to database view/function for efficient pagination at DB level
 *
 * @param supabase - Supabase client
 * @param userId - User ID
 * @param options - Pagination options (page, limit)
 * @returns Notifications with pagination metadata
 */
export async function getUnreadNotifications(
	supabase: SupabaseClientType,
	userId: string,
	options: { page?: number; limit?: number } = {}
): Promise<{
	notifications: NotificationWithDetails[];
	pagination: {
		page: number;
		limit: number;
		total: number;
		totalPages: number;
		hasMore: boolean;
	};
}> {
	try {
		const page = options.page || 1;
		const limit = options.limit || 20;
		const offset = (page - 1) * limit;

		// Get user's role and classes
		const { data: profile, error: profileError } = await supabase
			.from('profiles')
			.select('role, class_ids')
			.eq('id', userId)
			.single();

		// Le profil décide QUELLES notifications sont visibles. Une failure les
		// faisait toutes disparaître, sans distinction avec « rien de nouveau ».
		if (profileError) {
			logger.error('[getNotifications] Profil illisible :', profileError);
			throw new Error(profileError.message);
		}

		if (!profile) {
			return {
				notifications: [],
				pagination: { page, limit, total: 0, totalPages: 0, hasMore: false }
			};
		}

		// Build targeting conditions
		const conditions = [`target_type.eq.all`];

		// By role
		// `role`, PAS `roles` : c'est la valeur que la contrainte accepte et que
		// `createSystemNotification` écrit. Au pluriel, cette condition ne
		// correspondait à rien — les administrateurs ne voyaient donc jamais
		// « nouvel utilisateur en attente », « nouveau signalement » ni les
		// alertes d'erreur, qui ciblent tous `target_type: 'role'`.
		conditions.push(`and(target_type.eq.role,target_roles.cs.{${profile.role}})`);

		// By classes (if user has classes)
		if (profile.class_ids && profile.class_ids.length > 0) {
			conditions.push(
				`and(target_type.eq.classes,target_class_ids.ov.{${profile.class_ids.join(',')}})`
			);
		}

		// Directly targeted
		conditions.push(`and(target_type.eq.users,target_user_ids.cs.{${userId}})`);

		// Step 1: Get ALL targeted notifications with sorting (for correct pagination)
		// We need to fetch all to properly filter unread, then apply in-memory pagination
		// This is a known limitation: Supabase doesn't support anti-joins (NOT EXISTS)
		// Alternative would be a database view, but that adds complexity
		const { data: allNotifications, error } = await supabase
			.from('notifications')
			.select(
				`
				*,
				creator:profiles!created_by(firstname, lastname, full_name)
			`
			)
			.is('deleted_at', null)
			// `now` évalué par Postgres, comme la policy (`expires_at > now()`) : une
			// heure de Node en avance cachait une notification pas encore expirée.
			.gt('expires_at', 'now')
			.or(conditions.join(','))
			.order('created_at', { ascending: false });

		if (error) {
			logger.error('Error fetching notifications:', error);
			return {
				notifications: [],
				pagination: { page, limit, total: 0, totalPages: 0, hasMore: false }
			};
		}

		if (!allNotifications || allNotifications.length === 0) {
			return {
				notifications: [],
				pagination: { page, limit, total: 0, totalPages: 0, hasMore: false }
			};
		}

		// Step 2: Get read status for all notifications (batch query)
		const notificationIds = allNotifications.map((n) => n.id);
		const { data: reads, error: readsError } = await supabase
			.from('notification_reads')
			.select('notification_id')
			.eq('user_id', userId)
			.in('notification_id', notificationIds);

		// Sans les accusés de lecture, TOUT réapparaît comme non lu : l'élève
		// croit avoir perdu son historique.
		if (readsError) {
			logger.error('[getNotifications] Accusés de lecture illisibles :', readsError);
			throw new Error(readsError.message);
		}

		const readSet = new Set(reads?.map((r) => r.notification_id) || []);

		// Step 3: Filter to unread only (in-memory), puis tri par priorité.
		// Le tri se fait ici et non en SQL : `order('priority')` rangeait la colonne
		// texte par ordre alphabétique (urgent > normal > important), si bien qu'une
		// notification « importante » passait après les « normales » (écart V107).
		// `sort` est stable : à priorité égale, l'ordre par date de la requête reste.
		const allUnreadNotifications = allNotifications
			.filter((n) => !readSet.has(n.id))
			.sort((a, b) => priorityRank(a.priority) - priorityRank(b.priority));

		// Step 4: Calculate pagination metadata
		const total = allUnreadNotifications.length;
		const totalPages = Math.ceil(total / limit);
		const hasMore = page < totalPages;

		// Step 5: Apply in-memory pagination
		const paginatedNotifications = allUnreadNotifications.slice(offset, offset + limit);

		// ⚠️ La jointure `creator:profiles!created_by` rend `null` à un élève :
		// depuis que la lecture des profils est bornée, il ne voit pas celui de
		// son professeur — qui n'est ni un camarade, ni un ami, ni un
		// co-participant. L'écran affichait alors « Utilisateur inconnu » sur une
		// notification pourtant signée.
		//
		// L'annuaire n'est lu que si au moins une notification a un auteur : les
		// notifications système n'en ont pas, et elles sont la quasi-totalité.
		const auteursManquants = paginatedNotifications.some((n) => n.created_by && !n.creator);
		const annuaire = auteursManquants
			? indexStaffById(await fetchStaffDirectory(supabase))
			: new Map();

		// Step 6: Enrich with proper types
		const unreadNotifications: NotificationWithDetails[] = paginatedNotifications.map((n) => ({
			id: n.id,
			created_at: n.created_at,
			created_by: n.created_by,
			title: n.title,
			message: n.message,
			type: n.type as NotificationType,
			priority: n.priority as NotificationPriority,
			action_label: n.action_label,
			action_url: n.action_url,
			target_type: n.target_type as NotificationTargetType,
			expires_at: n.expires_at,
			is_system: n.is_system,
			system_event_type: n.system_event_type as SystemEventType | null,
			metadata: (n as { metadata?: Record<string, unknown> | null }).metadata || null,
			creator: n.creator || (n.created_by ? annuaire.get(n.created_by) : undefined) || undefined,
			is_read: false
		}));

		return {
			notifications: unreadNotifications,
			pagination: {
				page,
				limit,
				total,
				totalPages,
				hasMore
			}
		};
	} catch (error) {
		logger.error('Error in getUnreadNotifications:', error);
		return {
			notifications: [],
			pagination: { page: 1, limit: 20, total: 0, totalPages: 0, hasMore: false }
		};
	}
}

/**
 * Get count of unread notifications for a user
 */
export async function getUnreadCount(
	supabase: SupabaseClientType,
	userId: string
): Promise<number> {
	const result = await getUnreadNotifications(supabase, userId);
	return result.pagination.total;
}

/**
 * Mark a notification as read
 */
export async function markAsRead(
	supabase: SupabaseClientType,
	notificationId: string,
	userId: string
): Promise<{ success: boolean; error?: string }> {
	try {
		const { error } = await supabase.from('notification_reads').insert({
			notification_id: notificationId,
			user_id: userId
		});

		if (error) {
			// Ignore duplicate key errors (already read)
			if (error.code === '23505') {
				return { success: true };
			}
			logger.error('Error marking notification as read:', error);
			return { success: false, error: 'Erreur lors de la mise à jour' };
		}

		return { success: true };
	} catch (error) {
		logger.error('Error in markAsRead:', error);
		return { success: false, error: 'Erreur inattendue' };
	}
}

/**
 * Mark all unread notifications as read for a user
 */
export async function markAllAsRead(
	supabase: SupabaseClientType,
	userId: string
): Promise<{ success: boolean; error?: string }> {
	try {
		// Get all unread notification IDs (without pagination - fetch all)
		const result = await getUnreadNotifications(supabase, userId, { limit: 10000 });
		const notificationIds = result.notifications.map((n) => n.id);

		if (notificationIds.length === 0) {
			return { success: true };
		}

		// Insert read records for all
		const readRecords = notificationIds.map((id) => ({
			notification_id: id,
			user_id: userId
		}));

		const { error } = await supabase.from('notification_reads').insert(readRecords);

		if (error) {
			logger.error('Error marking all as read:', error);
			return { success: false, error: 'Erreur lors de la mise à jour' };
		}

		return { success: true };
	} catch (error) {
		logger.error('Error in markAllAsRead:', error);
		return { success: false, error: 'Erreur inattendue' };
	}
}

/**
 * Notify admins when a new user is pending approval
 *
 * Creates a system notification targeting admins only with type 'pending_user'
 *
 * @param userId - Compte cité : la notification est effacée avec lui (RGPD)
 * @param email - Email of the pending user
 * @param fullName - Full name of the pending user (optional)
 * @returns { success: boolean, error?: string }
 */
export async function notifyAdminsOfPendingUser(
	userId: string,
	email: string,
	fullName: string | null
): Promise<{ success: boolean; error?: string }> {
	const displayName = fullName || email;
	const message = `Un nouvel utilisateur attend une approbation: <strong>${displayName}</strong>`;

	return createSystemNotification({
		title: 'Nouvel utilisateur en attente',
		message,
		type: 'alert',
		priority: 'important',
		system_event_type: 'pending_user',
		target_type: 'role',
		target_roles: ['admin'],
		about_user_id: userId,
		action_label: 'Voir les utilisateurs',
		action_url: '/dashboard/admin/users?status=pending'
	});
}

/**
 * Notify admins of a new bug report
 *
 * @param data - Bug report data
 * @returns { success: boolean, error?: string }
 */
export async function notifyAdminsOfNewBugReport(data: {
	reportId: string;
	/** Auteur du signalement : son nom est dans le message. */
	userId: string;
	userName: string;
	category: string;
	severity: string;
	title: string;
}): Promise<{ success: boolean; error?: string }> {
	const categoryLabels: Record<string, string> = {
		bug: '🐛 Bug',
		content: '📝 Contenu',
		ux: '🎨 UX',
		feature: '💡 Suggestion',
		other: '❓ Autre'
	};

	const severityLabels: Record<string, string> = {
		low: 'Faible',
		medium: 'Moyenne',
		high: '⚠️ Haute',
		critical: '🔴 Critique'
	};

	const categoryLabel = categoryLabels[data.category] || data.category;
	const severityLabel = severityLabels[data.severity] || data.severity;

	const message = `<p><strong>${escapeHtml(data.userName)}</strong> a signalé : ${categoryLabel}</p><p>${escapeHtml(data.title)}</p>`;

	return createSystemNotification({
		title: `Nouveau signalement (${severityLabel})`,
		message,
		type: data.severity === 'critical' ? 'alert' : 'info',
		priority: data.severity === 'critical' || data.severity === 'high' ? 'important' : 'normal',
		system_event_type: 'bug_reported',
		target_type: 'role',
		target_roles: ['admin'],
		about_user_id: data.userId,
		action_label: 'Voir le rapport',
		action_url: `/dashboard/admin/bug-reports?id=${data.reportId}`
	});
}
