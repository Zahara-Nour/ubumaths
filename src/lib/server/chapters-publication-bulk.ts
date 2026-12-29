/**
 * Publier en lot les éléments préparés d'un chapitre (« Tout publier »).
 * ======================================================================
 *
 * Mêmes effets que la publication un par un (`setContentPublication`) : une fiche
 * est distribuée, un exercice est ouvert à la classe. Un élément refusé n'arrête
 * pas les autres : il est rendu avec sa raison.
 *
 * Un élément déjà publié est laissé tel quel, sa date comprise.
 *
 * @module server/chapters-publication-bulk
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import {
	CHAPTER_CONTENT_TABLES,
	CHAPTER_CONTENT_TYPES,
	ChapterExerciseOpenError,
	setContentPublication,
	type ChapterContentType
} from './chapters-publication.ts';
import {
	ChapterBlocklyError,
	HIDDEN_ON_PUBLISH_ERROR,
	PUBLISH_FAILED_ERROR
} from './chapter-blockly.ts';
import { UnreleasedAssessmentError } from './journal-assessments.ts';
import { uuidSchema } from './validation/common.ts';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/chapters-publication-bulk');

// ===== Types =====

export interface PublishItem {
	contentType: ChapterContentType;
	itemId: string;
}

export interface RefusedItem extends PublishItem {
	/** Raison, à montrer au professeur (jamais le message brut de Postgres). */
	message: string;
}

export interface PublishManyResult {
	publishedCount: number;
	refused: RefusedItem[];
}

// ===== Constantes =====

/** Un chapitre bien rempli en compte une cinquantaine. */
const MAX_ITEMS = 300;

/** Les identifiants voyagent dans l'adresse de la requête : on borne sa longueur. */
const CHUNK_SIZE = 100;

/** Publier ces types donne ou ouvre quelque chose à la classe : un par un. */
const DISTRIBUTING_TYPES: ReadonlySet<ChapterContentType> = new Set([
	'worksheet',
	'exercise',
	'blockly'
]);

const NOT_FOUND_ERROR = 'Introuvable dans ce chapitre.';

/** Ce que le formulaire « Tout publier » envoie ; `label` ne sert qu'à nommer un refusé. */
export const publishManySchema = z
	.array(
		z.object({
			contentType: z.enum(CHAPTER_CONTENT_TYPES),
			itemId: uuidSchema,
			label: z.string().max(200)
		})
	)
	.min(1)
	.max(MAX_ITEMS);

// ===== Functions =====

/**
 * Ce qu'on dit au professeur d'une publication refusée : un refus typé donne sa
 * raison, une panne donne un message neutre.
 */
export function publicationErrorMessage(error: Error): string {
	return error instanceof ChapterBlocklyError ||
		error instanceof ChapterExerciseOpenError ||
		error instanceof UnreleasedAssessmentError
		? error.message
		: PUBLISH_FAILED_ERROR;
}

function chunk<T>(items: T[], size: number): T[][] {
	const chunks: T[][] = [];
	for (let i = 0; i < items.length; i += size) chunks.push(items.slice(i, i + size));
	return chunks;
}

/**
 * Publie, parmi ces éléments, ceux de CE chapitre qui sont encore préparés.
 *
 * @param supabase - Client **aux droits du professeur** : la RLS vérifie que le
 *   chapitre est le sien
 */
export async function publishChapterContents(
	input: { chapterId: string; teacherId: string; items: PublishItem[] },
	supabase: SupabaseClient<Database>
): Promise<PublishManyResult> {
	const result: PublishManyResult = { publishedCount: 0, refused: [] };

	for (const contentType of CHAPTER_CONTENT_TYPES) {
		const ids = [
			...new Set(input.items.filter((i) => i.contentType === contentType).map((i) => i.itemId))
		];
		for (const lot of chunk(ids, CHUNK_SIZE)) {
			const { publishedCount, refused } = await publishOneType(
				{ chapterId: input.chapterId, teacherId: input.teacherId, contentType, ids: lot },
				supabase
			);
			result.publishedCount += publishedCount;
			result.refused.push(...refused);
		}
	}

	return result;
}

async function publishOneType(
	input: { chapterId: string; teacherId: string; contentType: ChapterContentType; ids: string[] },
	supabase: SupabaseClient<Database>
): Promise<PublishManyResult> {
	const { chapterId, teacherId, contentType, ids } = input;
	const table = CHAPTER_CONTENT_TABLES[contentType];
	const refuse = (itemId: string, message: string): RefusedItem => ({
		contentType,
		itemId,
		message
	});

	const { data: rows, error: readError } = await supabase
		.from(table)
		.select('id, hidden, published_at')
		.eq('chapter_id', chapterId)
		.in('id', ids);

	if (readError) {
		logger.error('[publishOneType] Lecture impossible :', readError);
		return { publishedCount: 0, refused: ids.map((id) => refuse(id, PUBLISH_FAILED_ERROR)) };
	}

	const rowById = new Map((rows ?? []).map((row) => [row.id, row]));
	const refused: RefusedItem[] = [];
	const toPublish: string[] = [];
	for (const id of ids) {
		const row = rowById.get(id);
		if (!row) refused.push(refuse(id, NOT_FOUND_ERROR));
		else if (row.published_at !== null) continue;
		else if (row.hidden) refused.push(refuse(id, HIDDEN_ON_PUBLISH_ERROR));
		else toPublish.push(id);
	}
	if (toPublish.length === 0) return { publishedCount: 0, refused };

	/** Un par un : chaque élément a son sort, et sa raison s'il est refusé. */
	const publishOneByOne = async (): Promise<PublishManyResult> => {
		let publishedCount = 0;
		for (const itemId of toPublish) {
			const { error } = await setContentPublication(
				{ contentType, itemId, published: true, teacherId },
				supabase
			);
			if (error) {
				logger.error('[publishOneType] Publication refusée :', error);
				refused.push(refuse(itemId, publicationErrorMessage(error)));
			} else {
				publishedCount += 1;
			}
		}
		return { publishedCount, refused };
	};

	if (DISTRIBUTING_TYPES.has(contentType)) return publishOneByOne();

	// La base remplace cette date par son propre `now()` (`published_at_horloge_base`).
	const { data: written, error: writeError } = await supabase
		.from(table)
		.update({ published_at: new Date().toISOString() })
		.eq('chapter_id', chapterId)
		.in('id', toPublish)
		// Publié entre-temps (autre onglet) : sa date reste.
		.is('published_at', null)
		.select('id');

	if (writeError) {
		// L'écriture groupée est tout ou rien : une seule ligne refusée les bloque toutes.
		logger.error('[publishOneType] Écriture groupée impossible, reprise un par un :', writeError);
		return publishOneByOne();
	}

	// Un refus de la RLS rend moins de lignes, sans erreur : on compte les lignes écrites.
	const writtenIds = new Set((written ?? []).map((row) => row.id));
	const missing = toPublish.filter((id) => !writtenIds.has(id));
	if (missing.length > 0) {
		// Publié entre-temps : rien à signaler. Sinon, l'écriture a été refusée.
		const { data: current, error: rereadError } = await supabase
			.from(table)
			.select('id, published_at')
			.eq('chapter_id', chapterId)
			.in('id', missing);
		// Relecture en panne : dans le doute, ces éléments sont dits refusés.
		if (rereadError) logger.error('[publishOneType] Relecture impossible :', rereadError);
		const publishedMeanwhile = new Set(
			(current ?? []).filter((row) => row.published_at !== null).map((row) => row.id)
		);
		for (const id of missing) {
			if (!publishedMeanwhile.has(id)) refused.push(refuse(id, PUBLISH_FAILED_ERROR));
		}
	}
	return { publishedCount: writtenIds.size, refused };
}
