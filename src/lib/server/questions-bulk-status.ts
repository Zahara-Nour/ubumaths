/**
 * Publication par lot des modèles de questions
 * =============================================
 *
 * Publier : chaque modèle repasse dans `templatePublicationErrors`, le contrôle
 * partagé avec la publication d'un modèle seul (`checkTemplate` : structure,
 * schéma strict, specs vertes, une spec « correct » par variation, 50 tirages
 * par variation). Un modèle qui échoue reste en brouillon.
 * Aucun contrôle de catégorie : les modèles sont rangés dans l'arbre des notions
 * (`classification_node_id`), où plusieurs modèles cohabitent ; l'index unique des
 * anciens quadruplets (thème, domaine, sous-domaine, niveau) a été supprimé
 * (migration `20261104224856_automaths_fin_ancienne_forme`). Une erreur de la base
 * à l'écriture rend une 500.
 *
 * Repasser en brouillon : aucun contrôle.
 *
 * La RLS échoue en silence (docs/pratiques/rls-echecs-silencieux.md) : une mise à
 * jour refusée rend zéro ligne sans erreur. Seules les lignes RENDUES par
 * `.update().select()` comptent comme changées ; les autres sont des refus.
 */

import { error } from '@sveltejs/kit';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { templatePublicationErrors } from '#lib/server/template-publication.ts';
import type {
	BulkPublishResult,
	BulkTemplateEntry,
	BulkTemplateRefusal,
	BulkUnpublishResult
} from '#lib/questions/bulk-status.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/questions-bulk-status');

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

// ============================================================================
// CONSTANTS
// ============================================================================

/**
 * `.in('id', …)` part dans l'URL : 700 UUID ≈ 26 Ko de query string, au-delà de
 * ce que les proxys acceptent. On découpe.
 */
const ID_CHUNK_SIZE = 100;

const NOT_FOUND = 'modèle introuvable';
const NOT_SAVED = "la modification n'a pas été enregistrée par la base (droits insuffisants ?)";

// ============================================================================
// FUNCTIONS
// ============================================================================

function chunk<T>(items: T[], size: number): T[][] {
	const chunks: T[][] = [];
	for (let start = 0; start < items.length; start += size) {
		chunks.push(items.slice(start, start + size));
	}
	return chunks;
}

/**
 * `toQuestionTemplate` porte les horodatages de la ligne ; le schéma strict de
 * `checkTemplate` (celui de l'éditeur) les refuse comme clés inconnues. Sans ce
 * retrait, TOUS les modèles seraient refusés pour « 1 erreur(s) de schéma ».
 */
export function withoutDbMetadata(template: QuestionTemplate): QuestionTemplate {
	const {
		created_at: _createdAt,
		updated_at: _updatedAt,
		created_by: _createdBy,
		...rest
	} = template;
	return rest;
}

async function fetchTemplates(supabase: Client, ids: string[]): Promise<QuestionTemplateRow[]> {
	const rows: QuestionTemplateRow[] = [];
	for (const part of chunk(ids, ID_CHUNK_SIZE)) {
		const { data, error: readError } = await supabase
			.from('question_templates')
			.select('*')
			.in('id', part);
		if (readError) {
			logger.error('Lecture des modèles impossible :', readError);
			throw error(500, 'Impossible de lire les modèles');
		}
		rows.push(...(data ?? []));
	}
	return rows;
}

/**
 * Passe `ids` au statut `status` (seulement depuis `from`) et rend les lignes
 * réellement modifiées.
 */
async function updateStatus(
	supabase: Client,
	ids: string[],
	from: 'draft' | 'published',
	to: 'draft' | 'published'
): Promise<BulkTemplateEntry[]> {
	const updated: BulkTemplateEntry[] = [];
	for (const part of chunk(ids, ID_CHUNK_SIZE)) {
		const { data, error: updateError } = await supabase
			.from('question_templates')
			.update({ status: to })
			.in('id', part)
			.eq('status', from)
			.select('id, title');
		if (updateError) {
			logger.error('Mise à jour du statut impossible :', updateError);
			throw error(500, 'Impossible de modifier le statut des modèles');
		}
		updated.push(...(data ?? []).map((row) => ({ id: row.id, title: row.title })));
	}
	return updated;
}

/** Répartit le résultat d'une mise à jour : lignes rendues = changées, le reste = refus */
function settle(
	candidates: QuestionTemplateRow[],
	updated: BulkTemplateEntry[]
): { changed: BulkTemplateEntry[]; refused: BulkTemplateRefusal[] } {
	const updatedIds = new Set(updated.map((entry) => entry.id));
	const refused: BulkTemplateRefusal[] = [];
	for (const row of candidates) {
		if (updatedIds.has(row.id)) continue;
		refused.push({
			id: row.id,
			title: row.title,
			reasons: [NOT_SAVED]
		});
	}
	return { changed: updated, refused };
}

/**
 * Publie les brouillons `ids` qui passent le contrôle complet (aucun contrôle de catégorie).
 * `simulation` : mêmes contrôles, aucune écriture ; `published` liste ce qui serait publié
 * (la simulation de `scripts/questions/publier-lot.ts`).
 */
export async function publishTemplates(
	supabase: Client,
	ids: string[],
	{ simulation = false }: { simulation?: boolean } = {}
): Promise<BulkPublishResult> {
	const uniqueIds = [...new Set(ids)];
	const rows = await fetchTemplates(supabase, uniqueIds);
	const byId = new Map(rows.map((row) => [row.id, row]));
	const refused: BulkTemplateRefusal[] = [];

	// 1. Contrôle complet de chaque modèle
	const checked: QuestionTemplateRow[] = [];
	for (const id of uniqueIds) {
		const row = byId.get(id);
		if (!row) {
			refused.push({ id, title: '', reasons: [NOT_FOUND] });
			continue;
		}
		if (row.status === 'published') {
			refused.push({ id, title: row.title, reasons: ['déjà publié'] });
			continue;
		}
		// `toQuestionTemplate` ramène un statut inconnu à « draft » : sans ce garde,
		// un modèle archivé passerait le contrôle puis échouerait en « droits insuffisants ? »
		if (row.status !== 'draft') {
			refused.push({
				id,
				title: row.title,
				reasons: [`statut « ${row.status} » : seul un brouillon peut être publié`]
			});
			continue;
		}
		const reasons = templatePublicationErrors(withoutDbMetadata(toQuestionTemplate(row)));
		if (reasons.length > 0) {
			refused.push({ id, title: row.title, reasons });
			continue;
		}
		checked.push(row);
	}

	const candidates = checked;

	// 2. Écriture, vérifiée ligne à ligne
	if (candidates.length === 0) return { published: [], refused };
	if (simulation) {
		return { published: candidates.map((row) => ({ id: row.id, title: row.title })), refused };
	}
	const updated = await updateStatus(
		supabase,
		candidates.map((row) => row.id),
		'draft',
		'published'
	);
	const settled = settle(candidates, updated);
	return { published: settled.changed, refused: [...refused, ...settled.refused] };
}

export async function unpublishTemplates(
	supabase: Client,
	ids: string[]
): Promise<BulkUnpublishResult> {
	const uniqueIds = [...new Set(ids)];
	const rows = await fetchTemplates(supabase, uniqueIds);
	const byId = new Map(rows.map((row) => [row.id, row]));
	const refused: BulkTemplateRefusal[] = [];
	const candidates: QuestionTemplateRow[] = [];

	for (const id of uniqueIds) {
		const row = byId.get(id);
		if (!row) {
			refused.push({ id, title: '', reasons: [NOT_FOUND] });
		} else if (row.status === 'draft') {
			refused.push({ id, title: row.title, reasons: ['déjà en brouillon'] });
		} else if (row.status !== 'published') {
			refused.push({
				id,
				title: row.title,
				reasons: [`statut « ${row.status} » : seul un modèle publié peut repasser en brouillon`]
			});
		} else {
			candidates.push(row);
		}
	}

	if (candidates.length === 0) return { unpublished: [], refused };
	const updated = await updateStatus(
		supabase,
		candidates.map((row) => row.id),
		'published',
		'draft'
	);
	const settled = settle(candidates, updated);
	return { unpublished: settled.changed, refused: [...refused, ...settled.refused] };
}
