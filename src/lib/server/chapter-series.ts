/**
 * Séries de chapitre — opérations serveur
 * =======================================
 *
 * Un chapitre de « Mon cours » est relié à une SÉRIE (questions de cours,
 * étape 2). La série reste celle du professeur : le lien la SUIT (Q125), son
 * titre et sa composition sont relus à chaque chargement. L'élève la lance dans
 * la forme choisie au rattachement (Q124 a), sans note : le lien est celui de
 * l'entraînement libre (`/automaths/test?modeles=…&mode=…`).
 *
 * ⚠️ Toutes ces fonctions passent par le client de la requête, donc SOUS RLS.
 * La RLS échoue en silence (docs/pratiques/rls-echecs-silencieux.md) : chaque
 * écriture relit ses lignes par `.select()` et vérifie qu'il y en a une.
 *
 * @module server/chapter-series
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ChapterSeriesForm, ChapterSeriesRow } from '#lib/types/database-helpers.ts';
import { chapterIdOf, type ChapterSeries } from '#lib/types/chapters.ts';
import {
	buildSeriesLink,
	seriesItemsSchema,
	totalQuestions,
	type SeriesItem
} from '#lib/validation/series.ts';
import { readStoredSeriesMany } from '#lib/server/series-lines.ts';
import { isDeadlinePassed } from '#lib/utils/dates.ts';
import { toSeriesType, type SeriesType } from '#lib/validation/series-type.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { ownerColumn, ownerInsert, toOwner, type ContentOwner } from './content-owner';
import { placementColumns, type SectionPlacement } from './chapters';

const logger = createServerLogger('server/chapter-series');

// Types
/**
 * Pourquoi une opération n'a pas abouti — c'est ce qui choisit le code HTTP :
 * `not_found` (introuvable, ou refusé par la RLS : zéro ligne) → 404 ;
 * `duplicate` (23505) → 409 ; `series_gone` (23503 : série supprimée
 * entre-temps) → 409 ; `linked` (élément du modèle, ADR 0029 : il se masque, il
 * ne se retire pas du chapitre) → 409 ; `db` → 500.
 */
export type ChapterSeriesErrorKind = 'not_found' | 'duplicate' | 'series_gone' | 'linked' | 'db';

export class ChapterSeriesError extends Error {
	readonly kind: ChapterSeriesErrorKind;

	constructor(kind: ChapterSeriesErrorKind, message: string) {
		super(message);
		this.name = 'ChapterSeriesError';
		this.kind = kind;
	}
}

type Result<T> = { data: T | null; error: ChapterSeriesError | null };

/** Une série du professeur, telle que le sélecteur de rattachement la montre. */
export type AvailableSeries = { id: string; title: string; questionCount: number };

/** Ce que le chapitre relit d'une série : titre, composition, et son rangement dans le bloc. */
export interface ChapterSeriesSource {
	title: string;
	items: SeriesItem[] | null;
	seriesType?: SeriesType | null;
	notion?: { id: string; name: string } | null;
	notionPart?: { id: string; name: string } | null;
	groupName?: string | null;
	partName?: string | null;
}

// Constantes
/** Plafond de séries proposées au rattachement (même plafond que les fiches). */
const AVAILABLE_SERIES_LIMIT = 100;

// Functions

function toForm(value: string): ChapterSeriesForm {
	return value === 'interactive' || value === 'typing' ? value : 'flash';
}

/**
 * Ligne de base + série relue → vue applicative, avec son lien de lancement.
 * `items` : composition relue (`server/series-lines`), `null` si illisible.
 */
export function toChapterSeries(
	row: ChapterSeriesRow,
	series: ChapterSeriesSource | undefined
): ChapterSeries {
	const form = toForm(row.form);
	const lisible = series?.items && series.items.length > 0 ? series.items : null;

	return {
		id: row.id,
		chapterId: chapterIdOf(row),
		seriesId: row.series_id,
		form,
		displayOrder: row.display_order,
		sectionId: row.section_id,
		sectionOrder: row.section_order,
		createdAt: row.created_at,
		publishedAt: row.published_at,
		sourceId: row.source_id,
		hidden: row.hidden,
		title: series?.title ?? null,
		questionCount: lisible ? totalQuestions(lisible) : 0,
		// Lien RELATIF : la même page sert l'élève connecté, sans origine à deviner.
		launchHref: lisible ? buildSeriesLink('', lisible, { mode: form }) : null,
		seriesType: series?.seriesType ?? null,
		notion: series?.notion ?? null,
		notionPart: series?.notionPart ?? null,
		groupName: series?.groupName ?? null,
		partName: series?.partName ?? null,
		templateIds: lisible ? [...new Set(lisible.map((item) => item.templateId))] : []
	};
}

/**
 * Les séries d'un chapitre, aux droits de l'appelant.
 *
 * Professeur : toutes (préparées, programmées, publiées). Élève : la RLS ne
 * rend que les rattachements publiés d'un chapitre visible de sa classe, et
 * `student_can_read_series` lui ouvre la série correspondante.
 *
 * Une série que l'appelant ne peut pas relire n'efface PAS le rattachement :
 * elle s'affiche sans titre (`title: null`) plutôt que de disparaître en
 * silence.
 */
export async function listChapterSeries(
	chapterId: string,
	supabase: SupabaseClient<Database>
): Promise<Result<ChapterSeries[]>> {
	const { data: links, error } = await supabase
		.from('chapter_series')
		.select('*')
		.eq('chapter_id', chapterId)
		.order('display_order');

	if (error) {
		logger.error('[listChapterSeries] Rattachements illisibles :', error);
		return { data: null, error: new ChapterSeriesError('db', error.message) };
	}
	if (!links || links.length === 0) return { data: [], error: null };

	const seriesIds = [...new Set(links.map((l) => l.series_id))];
	const { data: series, error: seriesError } = await supabase
		.from('series')
		.select('id, title, items, series_type, notion_node_id, group_name, part_name')
		.in('id', seriesIds);

	if (seriesError) {
		logger.error('[listChapterSeries] Séries illisibles :', seriesError);
		return { data: null, error: new ChapterSeriesError('db', seriesError.message) };
	}

	const parId = new Map((series ?? []).map((s) => [s.id, s]));
	const manquantes = seriesIds.filter((id) => !parId.has(id));
	if (manquantes.length > 0) {
		// Rattachement lisible, série non : ne devrait pas arriver (mêmes
		// conditions des deux côtés). Le tracer plutôt que de le taire.
		logger.error('[listChapterSeries] Séries rattachées mais illisibles :', manquantes);
	}

	const read = readStoredSeriesMany(series ?? []);
	const notions = await readSeriesNotions(
		(series ?? []).map((s) => s.notion_node_id),
		supabase
	);

	return {
		data: links.map((l) => {
			const s = parId.get(l.series_id);
			if (!s) return toChapterSeries(l, undefined);
			const notion = s.notion_node_id ? notions.get(s.notion_node_id) : undefined;
			return toChapterSeries(l, {
				title: s.title,
				items: read.get(s.id) ?? null,
				seriesType: toSeriesType(s.series_type),
				notion: notion ? { id: notion.id, name: notion.name } : null,
				notionPart: notion?.part ?? null,
				groupName: s.group_name,
				partName: s.part_name
			});
		}),
		error: null
	};
}

/** Une notion lue dans l'arbre, avec la notion (niveau notion) qui la contient. */
export type NotionRead = { id: string; name: string; part: { id: string; name: string } | null };

/**
 * Notions des séries (bloc « Je vérifie que j'ai compris »), avec, pour chacune,
 * la notion de niveau notion qui la contient (la partie par défaut) : elle-même
 * pour une notion, sa parente pour une sous-notion, aucune pour une branche.
 * Une lecture en échec ne fait pas tomber le chapitre : les séries restent, sans
 * notion (rangées dans « Plusieurs notions »), et l'échec se journalise.
 *
 * Aussi pour le lien de consultation sans compte : l'arbre est lisible par `anon`.
 */
export async function readSeriesNotions(
	nodeIds: readonly (string | null)[],
	supabase: SupabaseClient<Database>
): Promise<Map<string, NotionRead>> {
	const ids = [...new Set(nodeIds.filter((id): id is string => id !== null))];
	if (ids.length === 0) return new Map();
	const { data, error } = await supabase
		.from('classification_nodes')
		.select('id, name, kind, parent_id')
		.in('id', ids);
	if (error) {
		logger.error('[listChapterSeries] Notions illisibles :', error);
		return new Map();
	}
	const nodes = data ?? [];

	// Les parentes des sous-notions, en une seule lecture de plus.
	const parentIds = [
		...new Set(
			nodes.flatMap((node) => (node.kind === 'subnotion' && node.parent_id ? [node.parent_id] : []))
		)
	];
	const parents = new Map<string, { id: string; name: string }>();
	if (parentIds.length > 0) {
		const { data: parentRows, error: parentError } = await supabase
			.from('classification_nodes')
			.select('id, name, kind')
			.in('id', parentIds);
		if (parentError) {
			// Sans parente, la sous-notion reste rangée, mais sans partie par défaut.
			logger.error('[listChapterSeries] Notions parentes illisibles :', parentError);
		}
		// Seule une notion fait une partie (arbre : branche → notion → sous-notion).
		for (const row of parentRows ?? []) {
			if (row.kind === 'notion') parents.set(row.id, { id: row.id, name: row.name });
		}
	}

	return new Map(
		nodes.map((node) => {
			let part: NotionRead['part'] = null;
			if (node.kind === 'notion') part = { id: node.id, name: node.name };
			else if (node.kind === 'subnotion' && node.parent_id) {
				part = parents.get(node.parent_id) ?? null;
			}
			return [node.id, { id: node.id, name: node.name, part }];
		})
	);
}

/** Les séries enregistrées du professeur, pour le sélecteur de rattachement. */
export async function listAvailableSeries(
	teacherId: string,
	supabase: SupabaseClient<Database>
): Promise<Result<AvailableSeries[]>> {
	const { data, error } = await supabase
		.from('series')
		.select('id, title, items')
		.eq('created_by', teacherId)
		.order('updated_at', { ascending: false })
		.limit(AVAILABLE_SERIES_LIMIT);

	if (error) {
		logger.error('[listAvailableSeries] Séries illisibles :', error);
		return { data: null, error: new ChapterSeriesError('db', error.message) };
	}

	return {
		data: (data ?? []).map((s) => {
			const lines = seriesItemsSchema.safeParse(s.items);
			return {
				id: s.id,
				title: s.title,
				questionCount: lines.success ? totalQuestions(lines.data) : 0
			};
		}),
		error: null
	};
}

/**
 * Rattache une série au chapitre. Le rattachement naît PRÉPARÉ
 * (`published_at` NULL) : l'élève ne voit rien avant la publication.
 */
export async function linkSeries(
	owner: ContentOwner | string,
	seriesId: string,
	form: ChapterSeriesForm,
	ownerId: string,
	supabase: SupabaseClient<Database>,
	placement?: SectionPlacement
): Promise<Result<{ id: string }>> {
	const db = supabase;
	const proprietaire = toOwner(owner);

	// On ne rattache que SA série. La policy l'exige déjà (WITH CHECK) ; le
	// vérifier ici rend un 404 lisible au lieu d'un refus RLS anonyme.
	const { data: serie, error: serieError } = await supabase
		.from('series')
		.select('id, created_by')
		.eq('id', seriesId)
		.maybeSingle();

	if (serieError) {
		logger.error('[linkSeries] Série illisible :', serieError);
		return { data: null, error: new ChapterSeriesError('db', serieError.message) };
	}
	if (!serie || serie.created_by !== ownerId) {
		return { data: null, error: new ChapterSeriesError('not_found', 'Série introuvable') };
	}

	const { data: dernier, error: ordreError } = await db
		.from('chapter_series')
		.select('display_order')
		.eq(ownerColumn(proprietaire), proprietaire.id)
		.order('display_order', { ascending: false })
		.limit(1)
		.maybeSingle();

	// Aucune ligne = première série, cas légitime ; toute autre panne se dit.
	if (ordreError) {
		logger.error('[linkSeries] Rang suivant illisible :', ordreError);
		return { data: null, error: new ChapterSeriesError('db', ordreError.message) };
	}

	const { data, error } = await db
		.from('chapter_series')
		.insert({
			...ownerInsert(proprietaire),
			series_id: seriesId,
			form,
			display_order: (dernier?.display_order ?? -1) + 1,
			...placementColumns(placement)
		})
		.select('id');

	if (error) {
		logger.error('[linkSeries] Rattachement impossible :', error);
		const kind: ChapterSeriesErrorKind =
			error.code === '23505' ? 'duplicate' : error.code === '23503' ? 'series_gone' : 'db';
		return { data: null, error: new ChapterSeriesError(kind, error.message) };
	}
	if (!data || data.length !== 1) {
		return { data: null, error: new ChapterSeriesError('not_found', 'Rattachement refusé') };
	}

	return { data: { id: data[0].id }, error: null };
}

/** Change la forme de lancement (flash-cards ou entraînement). */
export async function setSeriesForm(
	owner: ContentOwner | string,
	chapterSeriesId: string,
	form: ChapterSeriesForm,
	supabase: SupabaseClient<Database>
): Promise<{ error: ChapterSeriesError | null }> {
	const proprietaire = toOwner(owner);
	const { data, error } = await supabase
		.from('chapter_series')
		.update({ form })
		.eq('id', chapterSeriesId)
		.eq(ownerColumn(proprietaire), proprietaire.id)
		.select('id');

	if (error) {
		logger.error('[setSeriesForm] Écriture impossible :', error);
		return { error: new ChapterSeriesError('db', error.message) };
	}
	// Zéro ligne : introuvable, ou refusé par la RLS — dans les deux cas, rien
	// n'a changé, et il faut le dire.
	if (!data || data.length !== 1) {
		return { error: new ChapterSeriesError('not_found', 'Série introuvable dans ce chapitre') };
	}
	return { error: null };
}

/**
 * Retire la série du chapitre (S4). La série elle-même reste : seul le
 * rattachement disparaît.
 */
export async function unlinkSeries(
	chapterId: string,
	chapterSeriesId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: ChapterSeriesError | null }> {
	// Une ligne de lien (élément du modèle, ADR 0029) ne se supprime pas du
	// chapitre : elle se masque. `source_id is null` la laisse hors d'atteinte.
	const { data, error } = await supabase
		.from('chapter_series')
		.delete()
		.eq('id', chapterSeriesId)
		.eq('chapter_id', chapterId)
		.is('source_id', null)
		.select('id');

	if (error) {
		logger.error('[unlinkSeries] Suppression impossible :', error);
		return { error: new ChapterSeriesError('db', error.message) };
	}
	if (!data || data.length !== 1) {
		// Zéro ligne : introuvable, refusé, ou élément du modèle — ce dernier cas
		// mérite son propre message.
		const { data: lien, error: lienError } = await supabase
			.from('chapter_series')
			.select('source_id')
			.eq('id', chapterSeriesId)
			.eq('chapter_id', chapterId)
			.maybeSingle();
		// Une relecture en échec n'invente pas de cause : on reste sur « introuvable ».
		if (lienError) {
			logger.error('[unlinkSeries] Relecture impossible :', lienError);
		}
		if (lien && lien.source_id !== null) {
			return { error: new ChapterSeriesError('linked', 'Élément du modèle : masquez-le') };
		}
		return { error: new ChapterSeriesError('not_found', 'Série introuvable dans ce chapitre') };
	}
	return { error: null };
}

/**
 * Q129 (b) : une évaluation NON TERMINÉE n'est ni archivée (clôturée), ni
 * passée sa date limite. Brouillon = à venir ; publiée = en cours.
 */
export function isEvaluationUnfinished(evaluation: {
	status: string;
	deadline: string | null;
}): boolean {
	return evaluation.status !== 'archived' && !isDeadlinePassed(evaluation.deadline);
}

/**
 * La série est-elle aussi celle d'une évaluation non terminée ? Le rattacher
 * reste permis (Q129 b), mais le professeur doit savoir que ses élèves
 * pourront s'entraîner dessus avant l'évaluation.
 */
export async function findOngoingEvaluation(
	seriesId: string,
	supabase: SupabaseClient<Database>
): Promise<Result<boolean>> {
	const { data, error } = await supabase
		.from('evaluations')
		.select('status, deadline')
		.eq('series_id', seriesId);

	if (error) {
		logger.error('[findOngoingEvaluation] Évaluations illisibles :', error);
		return { data: null, error: new ChapterSeriesError('db', error.message) };
	}

	return { data: (data ?? []).some(isEvaluationUnfinished), error: null };
}
