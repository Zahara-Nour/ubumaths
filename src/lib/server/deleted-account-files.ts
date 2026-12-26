/**
 * Fichiers des comptes supprimés : retrait du storage
 * ===================================================
 *
 * `delete_user_account` rend les chemins EXACTS des fichiers d'un compte
 * (`cleanup_result.storage_paths`, par bucket), collectés avant que la cascade n'efface
 * les lignes qui les portent. Le SQL ne peut pas les retirer lui-même (déclencheur
 * `protect_objects_delete` de Supabase) : la purge de conservation (C11) ne fait que les
 * consigner dans `account_deletion_audit`, et la route de suppression les retire au mieux.
 *
 * `sweepDeletedAccountFiles`, appelée chaque semaine par
 * `src/routes/api/cron/deleted-account-files/+server.ts`, reprend les suppressions
 * terminées dont `storage_removed_at` est nul. Retirer un fichier déjà absent ne fait
 * rien : la reprise est sans danger. Elle reprend aussi les suppressions EN ÉCHEC (base
 * nettoyée, identifiant pas effacé : la route ne retire alors rien), mais seulement quand
 * le compte n'existe plus, par exemple parce que l'élève a recommencé et réussi (écart
 * L217, David, 2026-12-21). Tant qu'il existe, ses fichiers sont encore les siens.
 *
 * Elle finit aussi les suppressions COUPÉES en plein vol, restées `requested` (David,
 * 2026-12-26) : compte disparu → `completed` et fichiers retirés ; compte présent →
 * `failed`, rien d'autre n'est supprimé. Les noms de fichiers sont vidés une fois retirés.
 */
import { z } from 'zod';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface RemoveAccountFilesResult {
	/** Tous les buckets ont été traités sans erreur. */
	ok: boolean;
	removed: number;
}

export interface SweepResult {
	checked: number;
	cleared: number;
	failed: number;
	files: number;
	/** Suppressions en échec dont le compte existe encore (ou est inconnu) : laissées. */
	kept: number;
	/** Suppressions coupées en plein vol, finies (ou passées en échec) à ce passage. */
	interrupted: number;
}

type AccountState = 'exists' | 'gone' | 'unknown';

interface PendingDeletion {
	id: string;
	status: string;
	user_id: string | null;
	cleanup_result: Json | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/deleted-account-files');

/** Suppressions reprises par passage : la table compte au plus quelques lignes par an. */
const SWEEP_LIMIT = 100;

/**
 * Noms retirés par appel à `remove()` : l'API du stockage plafonne le nombre de noms
 * d'un appel, et le dossier des captures d'un élève peut compter des milliers de
 * fichiers (il y dépose ce qu'il veut, écart T34). Sans tranches, tout échouait et le
 * cron réessayait sans fin.
 */
const REMOVE_BATCH_SIZE = 1000;

/** Une demande plus récente est peut-être encore en cours : laissée au passage suivant. */
const INTERRUPTED_AFTER_MS = 60 * 60 * 1000;

/** Ce que perd la trace d'une suppression réussie (réponse B de David, 2026-12-26). */
export const ANONYMIZED_TRACE = { user_id: null, ip_address: null, user_agent: null } as const;

/** Chemins de fichiers rendus par `delete_user_account`, par bucket. */
const storagePathsSchema = z.object({
	storage_paths: z.record(z.string(), z.array(z.string()))
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Retire du storage les fichiers d'un compte supprimé, par leurs chemins exacts, par
 * tranches de `REMOVE_BATCH_SIZE`. Un bucket ou une tranche en erreur n'empêche pas les
 * autres ; le résultat dit si TOUT a été retiré.
 */
export async function removeAccountFiles(
	serviceClient: SupabaseClient<Database>,
	cleanupResult: unknown
): Promise<RemoveAccountFilesResult> {
	const parsed = storagePathsSchema.safeParse(cleanupResult);
	if (!parsed.success) {
		logger.error('Chemins de fichiers illisibles, fichiers du compte non retirés');
		return { ok: false, removed: 0 };
	}

	let ok = true;
	let removed = 0;
	for (const [bucket, paths] of Object.entries(parsed.data.storage_paths)) {
		for (let start = 0; start < paths.length; start += REMOVE_BATCH_SIZE) {
			const batch = paths.slice(start, start + REMOVE_BATCH_SIZE);
			try {
				const { error: removeError } = await serviceClient.storage.from(bucket).remove(batch);
				if (removeError) {
					ok = false;
					logger.error('Fichiers du compte non retirés', { bucket, error: removeError });
				} else {
					removed += batch.length;
				}
			} catch (err) {
				ok = false;
				logger.error('Fichiers du compte non retirés', { bucket, error: err });
			}
		}
	}
	return { ok, removed };
}

/** Le résultat du nettoyage sans les noms des fichiers, une fois ceux-ci retirés. */
export function withoutFileNames(cleanupResult: Json | null): Json | null {
	if (!cleanupResult || typeof cleanupResult !== 'object' || Array.isArray(cleanupResult)) {
		return cleanupResult;
	}
	return { ...cleanupResult, storage_paths: {} };
}

/**
 * Le compte d'une suppression (en échec, ou sans réponse) existe-t-il encore ? Le profil part avec le compte
 * (cascade de auth.users) ; le client service lit sans RLS : zéro ligne = compte disparu.
 */
export async function accountState(
	serviceClient: SupabaseClient<Database>,
	userId: string | null
): Promise<AccountState | 'error'> {
	if (!userId) return 'unknown';
	const { data, error: readError } = await serviceClient
		.from('profiles')
		.select('id')
		.eq('id', userId)
		.limit(1);
	if (readError || !data) {
		logger.error('Compte d’une suppression en échec illisible', { error: readError });
		return 'error';
	}
	return data.length > 0 ? 'exists' : 'gone';
}

/** Suppressions d'un statut dont les fichiers ne sont pas encore retirés, plus anciennes d'abord. */
async function readPending(
	serviceClient: SupabaseClient<Database>,
	status: 'completed' | 'failed'
): Promise<PendingDeletion[]> {
	const { data, error: readError } = await serviceClient
		.from('account_deletion_audit')
		.select('id, status, user_id, cleanup_result')
		.eq('status', status)
		.is('storage_removed_at', null)
		.not('cleanup_result', 'is', null)
		.order('completed_at', { ascending: true })
		.limit(SWEEP_LIMIT);

	// Une lecture en panne ne doit pas passer pour « rien à retirer ».
	if (readError || !data) {
		throw new Error(`Suppressions de compte illisibles : ${readError?.message ?? 'aucune donnée'}`);
	}
	return data;
}

/** Suppressions restées `requested` : la route s'est arrêtée avant la fin. */
async function readInterrupted(
	serviceClient: SupabaseClient<Database>
): Promise<PendingDeletion[]> {
	const { data, error: readError } = await serviceClient
		.from('account_deletion_audit')
		.select('id, status, user_id, cleanup_result')
		.eq('status', 'requested')
		.lt('requested_at', new Date(Date.now() - INTERRUPTED_AFTER_MS).toISOString())
		.order('requested_at', { ascending: true })
		.limit(SWEEP_LIMIT);
	if (readError || !data) {
		throw new Error(`Suppressions coupées illisibles : ${readError?.message ?? 'aucune donnée'}`);
	}
	return data;
}

/**
 * Donne son vrai statut à une suppression coupée. Les fichiers d'une suppression passée à
 * `completed` sont retirés ensuite, par la lecture ordinaire des suppressions terminées.
 */
async function settleInterrupted(
	serviceClient: SupabaseClient<Database>,
	row: PendingDeletion
): Promise<'completed' | 'failed' | 'error'> {
	const state = await accountState(serviceClient, row.user_id);
	if (state === 'error') return 'error';

	// Sans identifiant, rien ne prouve que le compte a disparu : pas de fichier retiré.
	const status = state === 'gone' ? 'completed' : 'failed';
	const completedAt = new Date().toISOString();
	const { data: updated, error: updateError } = await serviceClient
		.from('account_deletion_audit')
		.update(
			status === 'completed'
				? { ...ANONYMIZED_TRACE, status, completed_at: completedAt }
				: { status, completed_at: completedAt, error_message: 'Suppression interrompue' }
		)
		.eq('id', row.id)
		.eq('status', 'requested')
		.select('id');
	if (updateError || !updated || updated.length === 0) {
		logger.error('Suppression coupée non finie', { id: row.id, error: updateError });
		return 'error';
	}
	if (status === 'completed' && row.cleanup_result === null) {
		logger.error('Suppression coupée sans liste de fichiers : rien à retirer', { id: row.id });
	}
	return status;
}

/**
 * Reprend les suppressions de compte terminées (ou en échec, compte disparu) dont les
 * fichiers ne sont pas encore retirés. Une ligne n'est datée que si tous ses fichiers ont
 * été retirés ; sinon elle revient au passage suivant.
 */
export async function sweepDeletedAccountFiles(
	serviceClient: SupabaseClient<Database>
): Promise<SweepResult> {
	const result: SweepResult = {
		checked: 0,
		cleared: 0,
		failed: 0,
		files: 0,
		kept: 0,
		interrupted: 0
	};

	// D'abord les suppressions coupées : devenues `completed`, elles sont lues juste après.
	for (const row of await readInterrupted(serviceClient)) {
		if ((await settleInterrupted(serviceClient, row)) === 'error') {
			result.checked += 1;
			result.failed += 1;
		} else {
			result.interrupted += 1;
		}
	}

	// Deux lectures, chacune sa limite : une suppression en échec dont le compte vit
	// encore reste en attente sans fin ; mêlées aux terminées, cent d'entre elles
	// suffiraient à ne plus jamais reprendre une suppression terminée.
	const rows = [
		...(await readPending(serviceClient, 'completed')),
		...(await readPending(serviceClient, 'failed'))
	];

	for (const row of rows) {
		result.checked += 1;
		if (row.status === 'failed') {
			const state = await accountState(serviceClient, row.user_id);
			if (state === 'error') {
				result.failed += 1;
				continue;
			}
			if (state !== 'gone') {
				result.kept += 1;
				continue;
			}
		}
		const removal = await removeAccountFiles(serviceClient, row.cleanup_result);
		result.files += removal.removed;
		if (!removal.ok) {
			result.failed += 1;
			continue;
		}

		// La RLS et les erreurs muettes rendent zéro ligne : seule la ligne rendue prouve
		// que la date est écrite.
		const { data: updated, error: updateError } = await serviceClient
			.from('account_deletion_audit')
			// Les noms de fichiers ne servent plus. Suppression en échec reprise : le compte
			// n'existe plus, la trace perd son identifiant (l'IP reste, un an au plus).
			.update({
				storage_removed_at: new Date().toISOString(),
				cleanup_result: withoutFileNames(row.cleanup_result),
				...(row.status === 'failed' ? { user_id: null } : {})
			})
			.eq('id', row.id)
			.is('storage_removed_at', null)
			.select('id');
		if (updateError || !updated || updated.length === 0) {
			result.failed += 1;
			logger.error('Date de retrait des fichiers non écrite', { id: row.id, error: updateError });
			continue;
		}
		result.cleared += 1;
	}

	logger.info('Fichiers des comptes supprimés : passage terminé', result);
	return result;
}
