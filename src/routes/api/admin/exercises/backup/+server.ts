/**
 * Admin Exercise Backup API
 * =========================
 *
 * Endpoints:
 * - GET: Export backup (JSON or SQL format)
 * - POST: Restore from backup JSON
 *
 * Security: Admin only
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { z } from 'zod';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { assertTypedConfirmation } from '#lib/server/confirmAction.ts';
import {
	exportBackupJSON,
	exportBackupSQL,
	restoreFromBackup
} from '#lib/server/admin/exercise-backup.ts';
import { isBackupSizeValid, getMaxFileSizeDisplay } from '#lib/server/validation/backup.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/exercises/backup/+server');

// ============================================================================
// VALIDATION SCHEMAS
// ============================================================================

/**
 * Typed-confirmation keyword the admin must echo to restore a backup.
 * Global destructive op → fixed keyword (not a resource name).
 */
const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

const exportQuerySchema = z.object({
	format: z.enum(['json', 'sql']).default('json')
});

const restoreBodySchema = z.object({
	// Typed-confirmation token; re-enforced server-side via assertTypedConfirmation.
	confirm: z.string(),
	backup: z.unknown(),
	options: z.object({
		conflict_strategy: z.enum(['skip', 'replace']).default('skip'),
		reassign_orphans_to_admin: z.boolean().default(false)
	})
});

/**
 * Envoi en flux : l'hébergeur refuse une réponse d'un bloc de plus de 4,5 Mo, et la sauvegarde
 * complète la dépasse.
 */
function fileResponse(text: string, contentType: string, filename: string): Response {
	return new Response(new Blob([text]).stream(), {
		headers: {
			'Content-Type': `${contentType}; charset=utf-8`,
			'Content-Disposition': `attachment; filename="${filename}"`
		}
	});
}

// ============================================================================
// GET - Export Backup
// ============================================================================

/**
 * GET /api/admin/exercises/backup
 *
 * Export complete exercise backup in JSON or SQL format
 *
 * Query parameters:
 *   - format: 'json' (default) | 'sql'
 *
 * Response:
 *   - JSON format: ExerciseBackup object
 *   - SQL format: Plain text SQL dump
 */
export const GET: RequestHandler = async ({ url, locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged reads run via the
	// service client (RLS hides the teacher's private exercises from the admin).
	const { supabase } = await requireBackupAdmin(locals);

	// Parse query parameters
	const params = {
		format: url.searchParams.get('format') ?? 'json'
	};

	const queryValidation = exportQuerySchema.safeParse(params);
	if (!queryValidation.success) {
		throw error(400, queryValidation.error.issues[0].message);
	}

	const { format } = queryValidation.data;

	try {
		// Cosmetic label embedded in the dump (not a security/audit field). Under
		// step-up elevation `locals.profile` is the elevating user, so this may not
		// be the admin's address; falls back to a placeholder when absent.
		const adminEmail = locals.profile?.email ?? 'admin@unknown';

		if (format === 'sql') {
			const sqlDump = await exportBackupSQL(supabase, adminEmail);
			const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);

			return fileResponse(sqlDump, 'text/plain', `chiphre-exercises-backup-${timestamp}.sql`);
		}

		// JSON format (default)
		const backup = await exportBackupJSON(supabase, adminEmail);
		const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);

		return fileResponse(
			JSON.stringify(backup, null, 2),
			'application/json',
			`chiphre-exercises-backup-${timestamp}.json`
		);
	} catch (err) {
		logger.error('Error exporting backup:', err);
		throw error(500, 'Impossible d’exporter la sauvegarde');
	}
};

// ============================================================================
// POST - Restore from Backup
// ============================================================================

/**
 * POST /api/admin/exercises/backup
 *
 * Restore exercises from a backup JSON file
 *
 * Body: {
 *   backup: ExerciseBackup,
 *   options: {
 *     conflict_strategy: 'skip' | 'replace',
 *     reassign_orphans_to_admin: boolean
 *   }
 * }
 *
 * Response: RestoreResult
 */
export const POST: RequestHandler = async ({ request, locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged writes run via the
	// service client (RLS hides the teacher's private exercises from the admin).
	const { supabase, adminUserId } = await requireBackupAdmin(locals);

	// Check content length (size limit)
	const contentLength = request.headers.get('content-length');
	if (contentLength) {
		const size = parseInt(contentLength, 10);
		if (!isBackupSizeValid(size)) {
			throw error(413, `Fichier trop volumineux (${getMaxFileSizeDisplay()} au maximum)`);
		}
	}

	// 4. Parse request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête illisible');
	}

	// 5. Validate body structure
	const bodyValidation = restoreBodySchema.safeParse(body);
	if (!bodyValidation.success) {
		throw error(400, bodyValidation.error.issues[0].message);
	}

	const { confirm, backup, options } = bodyValidation.data;

	// ✅ SECURITY: global destructive op → require the fixed keyword.
	assertTypedConfirmation(confirm, RESTORE_CONFIRM_KEYWORD);

	try {
		// Add admin_id to options for orphan reassignment.
		// Acting-admin identity → use adminUserId (correct under step-up elevation).
		const restoreOptions = {
			...options,
			admin_id: options.reassign_orphans_to_admin ? adminUserId : undefined
		};

		const result = await restoreFromBackup(supabase, backup, restoreOptions);

		// Return result with appropriate status
		if (!result.success) {
			return Response.json(result, { status: 207 }); // Multi-Status (partial success)
		}

		return Response.json(result);
	} catch (err) {
		logger.error('Error restoring backup:', err);
		throw error(500, 'Impossible de restaurer la sauvegarde');
	}
};
