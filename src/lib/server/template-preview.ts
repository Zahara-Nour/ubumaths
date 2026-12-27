/**
 * Aperçu d'un modèle de chapitre « comme un élève »
 * =================================================
 *
 * Le professeur veut voir le rendu d'un modèle sans le lier à une classe. Cette
 * vue range le contenu NON RETIRÉ du modèle comme `buildChapterPlan` (sections
 * dans leur ordre, contenus par `section_order`, objectifs d'une section en une
 * liste, « Non classé » à la fin) et sort les séries typées dans le bloc « Je
 * vérifie que j'ai compris » (`buildCheckBlock`).
 *
 * Ce qu'un élève ne verrait pas n'y figure pas : un élément retiré (déjà exclu de
 * `listTemplateContent`), une fiche en brouillon (non distribuable), une section
 * sans ressource. Un modèle n'a ni masquage ni publication : ce sont des notions
 * du chapitre (`hidden`, `publishedAt`).
 *
 * Lecture seule : aucune écriture, aucune classe, aucun élève. Tout s'ouvre comme
 * chez l'élève (décision de David du 2026-12-27, qui remplace les pages de
 * modification) : une série se LANCE ; un exercice et une fiche ouvrent les pages
 * `…/apercu/exercice/` et `…/apercu/fiche/`, qui rendent les écrans de l'élève sans
 * rien enregistrer ; une fiche se montre par la carte de l'élève, sans date ni
 * correction ; les objectifs ont l'état et les boutons d'un élève qui commence, ou
 * leur case, non cochée.
 *
 * Écart assumé avec le lien de consultation (`buildPublicCourseView`) : celui-ci
 * range la charge utile d'une fonction SQL publique, sans exercices, et ses
 * ressources mènent aux pages publiques ; l'aperçu lit des tables aux droits du
 * professeur. Les composants d'affichage, eux, sont partagés.
 *
 * @module server/template-preview
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { TemplateContent } from '#lib/types/chapter-templates.ts';
import type { CheckPart, CheckSeries, ObjectiveStudy, SeriesMastery } from '#lib/types/chapters.ts';
import { toSeriesType, type SeriesType } from '#lib/validation/series-type.ts';
import { buildSeriesLink, totalQuestions, type SeriesItem } from '#lib/validation/series.ts';
import { buildCheckBlock } from '#lib/utils/chapter-check-block.ts';
import { readStoredSeriesMany } from '#lib/server/series-lines.ts';
import {
	objectiveStudy,
	readUsableTemplates,
	type UsableTemplates
} from '#lib/server/objective-mastery.ts';
import { seriesMastery, templateMastery } from '#lib/server/series-mastery.ts';
import { readSeriesNotions, type NotionRead } from '#lib/server/chapter-series.ts';
import { fetchTrackLabels } from '#lib/server/worksheets/track-labels.ts';
import { mainWorksheetTrackId } from '#lib/server/worksheets/worksheet-track.ts';
import { readLatestReadyWorksheetVersionId } from '#lib/server/worksheets/worksheet-version.ts';
import { safeExternalUrl } from '#lib/server/course-share-tokens.ts';
import {
	fromTemplatePreview,
	templatePreviewExerciseHref,
	templatePreviewWorksheetHref
} from '#lib/navigation/return-links.ts';
import type { StudentWorksheetListItem, WorksheetType } from '#lib/types/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/template-preview');

// Types

/** Ce que la construction lit du contenu : un sous-ensemble de `TemplateContent`. */
type Placed = { sectionId: string | null; sectionOrder: number };

type PreviewContent = {
	sections: Pick<TemplateContent['sections'][number], 'id' | 'title' | 'displayOrder'>[];
	documents: (Placed &
		Pick<
			TemplateContent['documents'][number],
			'id' | 'title' | 'description' | 'sourceType' | 'storagePath' | 'mimeType' | 'googleDriveUrl'
		>)[];
	checklistItems: (Placed &
		Pick<
			TemplateContent['checklistItems'][number],
			| 'id'
			| 'content'
			| 'description'
			| 'groupName'
			| 'practiceTemplateIds'
			| 'testTemplateIds'
			| 'displayOrder'
		>)[];
	exercises: (Placed & Pick<TemplateContent['exercises'][number], 'id' | 'exerciseId'>)[];
	worksheets: (Placed & Pick<TemplateContent['worksheets'][number], 'id' | 'worksheetId'>)[];
	series: (Placed & Pick<TemplateContent['series'][number], 'id' | 'seriesId' | 'form'>)[];
	blockly: (Placed & Pick<TemplateContent['blockly'][number], 'id' | 'blocklyExerciseId'>)[];
};

export interface PreviewSeriesSource {
	title: string | null;
	/** Composition relue ; `null` = illisible. */
	items: SeriesItem[] | null;
	seriesType: SeriesType | null;
	notionNodeId: string | null;
	groupName: string | null;
	partName: string | null;
}

export interface PreviewWorksheetSource {
	title: string | null;
	status: string | null;
	type: string;
	/** Exercices de la dernière version prête ; `null` : aucune version prête */
	exerciseCount: number | null;
}

export interface TemplatePreviewInput {
	templateId: string;
	content: PreviewContent;
	/** Fiches, par `worksheet_id` ; `null` = lecture en échec. */
	worksheets: Map<string, PreviewWorksheetSource> | null;
	/** Titre des exercices, par `exercise_id` ; `null` = lecture en échec. */
	exercises: Map<string, { title: string | null }> | null;
	/** Titre et archivage des exercices Blocs, par id ; `null` = lecture en échec. */
	blockly: Map<string, { title: string; archived: boolean }> | null;
	/** Séries relues, par `series_id` ; `null` = lecture en échec. */
	series: Map<string, PreviewSeriesSource> | null;
	notions: ReadonlyMap<string, NotionRead>;
	/** Modèles des objectifs qui servent ; `null` = lecture en échec. */
	usableTemplates: UsableTemplates | null;
}

export interface PreviewDocument {
	id: string;
	title: string;
	description: string | null;
	sourceType: string;
	mimeType: string | null;
	/** `null` : pas de fichier à ouvrir, ou adresse Drive qui n'est pas en `https:`. */
	view: string | null;
	download: string | null;
}

export type PreviewItem =
	| { kind: 'document'; document: PreviewDocument }
	| { kind: 'exercise'; title: string; href: string }
	| { kind: 'worksheet'; worksheet: StudentWorksheetListItem; href: string }
	| { kind: 'blockly'; title: string; href: string }
	| { kind: 'checklist'; items: PreviewObjective[] }
	| { kind: 'series'; series: CheckSeries };

/** Un objectif tel que le lit un élève qui n'a rien coché */
export interface PreviewObjective {
	id: string;
	content: string;
	description: string | null;
	groupName: string | null;
	displayOrder: number;
	isCompleted: boolean;
	study: ObjectiveStudy;
}

export interface PreviewSection {
	id: string;
	/** `null` pour « Non classé » : l'élève voit les ressources, pas l'étiquette. */
	title: string | null;
	items: PreviewItem[];
}

/** Les parties du chapitre qu'on n'a pas pu lire (nommées dans le message). */
export type UnavailablePart = 'fiches' | 'exercices' | 'séries' | 'exercices Blocs';

export interface TemplatePreview {
	plan: PreviewSection[];
	checkBlock: CheckPart<CheckSeries>[];
	/** Maîtrise d'un élève qui commence (« 0 / 6 »), par rattachement de série. */
	checkMastery: Record<string, SeriesMastery>;
	/** Rien à montrer ET aucune partie illisible : le modèle est vraiment vide. */
	empty: boolean;
	unavailable: UnavailablePart[];
}

// Constantes
const UNASSIGNED_SECTION_ID = 'non-classe';
const BLOCKLY_EXERCISE = '/blocs/exercices';

// Functions

type Place = { sectionId: string | null; order: number; item: PreviewItem };

function toPreviewDocument(d: PreviewContent['documents'][number]): PreviewDocument {
	// Même calcul que la page du modèle : un fichier passe par la route signée,
	// un Drive garde son adresse d'origine (jamais un lien hors `https:`).
	let view: string | null;
	let download: string | null = null;
	if (d.sourceType === 'google_drive') {
		view = safeExternalUrl(d.googleDriveUrl);
	} else if (d.storagePath) {
		view = `/api/documents/${d.id}`;
		download = `/api/documents/${d.id}?download`;
	} else {
		view = null;
	}
	return {
		id: d.id,
		title: d.title,
		description: d.description,
		sourceType: d.sourceType,
		mimeType: d.mimeType,
		view,
		download
	};
}

function toPreviewSeries(
	link: PreviewContent['series'][number],
	source: PreviewSeriesSource | undefined,
	input: TemplatePreviewInput
): CheckSeries {
	const notion = source?.notionNodeId ? input.notions.get(source.notionNodeId) : undefined;
	const lisible = source?.items && source.items.length > 0 ? source.items : null;
	return {
		id: link.id,
		title: source?.title ?? null,
		form: link.form,
		questionCount: lisible ? totalQuestions(lisible) : 0,
		// Le lien de l'élève (`toChapterSeries`), plus de quoi revenir à l'aperçu.
		launchHref: lisible
			? fromTemplatePreview(buildSeriesLink('', lisible, { mode: link.form }), input.templateId)
			: null,
		seriesType: source?.seriesType ?? null,
		notion: notion ? { id: notion.id, name: notion.name } : null,
		notionPart: notion?.part ?? null,
		groupName: source?.groupName ?? null,
		partName: source?.partName ?? null
	};
}

/** Le plan et le bloc « Je vérifie… » d'un modèle, tels qu'un élève les lirait. */
export function buildTemplatePreview(input: TemplatePreviewInput): TemplatePreview {
	const { content, templateId } = input;
	const unavailable: UnavailablePart[] = [];
	if (input.worksheets === null) unavailable.push('fiches');
	if (input.exercises === null) unavailable.push('exercices');
	if (input.series === null) unavailable.push('séries');
	if (input.blockly === null) unavailable.push('exercices Blocs');

	// ⚠️ L'ordre d'insertion décide à `section_order` égal (tri stable) :
	// documents, séries, exercices Blocs, exercices, fiches, puis objectifs —
	// celui de `buildChapterPlan`.
	const places: Place[] = content.documents.map((d) => ({
		sectionId: d.sectionId,
		order: d.sectionOrder,
		item: { kind: 'document', document: toPreviewDocument(d) }
	}));

	if (input.series) {
		const seriesMap = input.series;
		for (const s of content.series) {
			places.push({
				sectionId: s.sectionId,
				order: s.sectionOrder,
				item: { kind: 'series', series: toPreviewSeries(s, seriesMap.get(s.seriesId), input) }
			});
		}
	}

	if (input.blockly) {
		const blocs = input.blockly;
		for (const b of content.blockly) {
			const exercice = blocs.get(b.blocklyExerciseId);
			// Archivé : il ne se publie plus, l'élève ne le verrait pas (point 5).
			// Illisible (supprimé) : la ligne n'a plus rien à ouvrir.
			if (!exercice || exercice.archived) continue;
			places.push({
				sectionId: b.sectionId,
				order: b.sectionOrder,
				item: {
					kind: 'blockly',
					title: exercice.title,
					href: fromTemplatePreview(`${BLOCKLY_EXERCISE}/${b.blocklyExerciseId}`, templateId)
				}
			});
		}
	}

	if (input.exercises) {
		const exercises = input.exercises;
		for (const e of content.exercises) {
			places.push({
				sectionId: e.sectionId,
				order: e.sectionOrder,
				item: {
					kind: 'exercise',
					// Un exercice sans titre reste ouvrable : les replis de la page élève.
					title: exercises.has(e.exerciseId)
						? (exercises.get(e.exerciseId)?.title ?? 'Exercice sans titre')
						: 'Exercice',
					href: templatePreviewExerciseHref(templateId, e.exerciseId)
				}
			});
		}
	}

	if (input.worksheets) {
		const worksheets = input.worksheets;
		for (const w of content.worksheets) {
			const fiche = worksheets.get(w.worksheetId);
			// Une fiche en brouillon (ou illisible, ou sans version prête) n'est pas distribuable.
			if (!fiche || fiche.status !== 'published' || fiche.exerciseCount === null) continue;
			places.push({
				sectionId: w.sectionId,
				order: w.sectionOrder,
				item: {
					kind: 'worksheet',
					href: templatePreviewWorksheetHref(templateId, w.worksheetId),
					// La carte de la liste élève, comme distribuée sans rien régler. Aucune
					// affectation : l'identifiant de la fiche en tient lieu (`href` prime).
					worksheet: {
						assignment_id: w.worksheetId,
						worksheet_id: w.worksheetId,
						title: fiche.title ?? 'Fiche',
						type: fiche.type as WorksheetType,
						class_id: null,
						class_name: null,
						available_from: null,
						closes_at: null,
						show_corrections: false,
						exercise_count: fiche.exerciseCount
					}
				}
			});
		}
	}

	// Les objectifs d'une section : une liste, posée à la position du premier.
	const objectifs = new Map<string | null, PreviewContent['checklistItems']>();
	for (const item of content.checklistItems) {
		const liste = objectifs.get(item.sectionId);
		if (liste) liste.push(item);
		else objectifs.set(item.sectionId, [item]);
	}
	for (const [sectionId, liste] of objectifs) {
		const tries = [...liste].sort((a, b) => a.sectionOrder - b.sectionOrder);
		places.push({
			sectionId,
			order: tries[0].sectionOrder,
			item: {
				kind: 'checklist',
				items: tries.map((i) => ({
					id: i.id,
					content: i.content,
					description: i.description,
					groupName: i.groupName,
					displayOrder: i.displayOrder,
					isCompleted: false,
					study: objectiveStudy(i, input.usableTemplates, templateMastery([]), (href) =>
						fromTemplatePreview(href, templateId)
					)
				}))
			}
		});
	}

	const parSection = new Map<string | null, Place[]>();
	for (const p of places) {
		const liste = parSection.get(p.sectionId);
		if (liste) liste.push(p);
		else parSection.set(p.sectionId, [p]);
	}
	const ordonner = (liste: Place[]) =>
		[...liste].sort((a, b) => a.order - b.order).map((p) => p.item);

	const fullPlan: PreviewSection[] = [];
	for (const section of [...content.sections].sort((a, b) => a.displayOrder - b.displayOrder)) {
		const items = parSection.get(section.id);
		if (!items || items.length === 0) continue;
		fullPlan.push({ id: section.id, title: section.title, items: ordonner(items) });
	}
	const nonClassees = parSection.get(null);
	if (nonClassees && nonClassees.length > 0) {
		fullPlan.push({ id: UNASSIGNED_SECTION_ID, title: null, items: ordonner(nonClassees) });
	}

	// Les séries typées quittent leur section pour le bloc ; une section qui
	// n'avait qu'elles disparaît (comme `splitCheckSeries`).
	const checkSeries: CheckSeries[] = [];
	const plan: PreviewSection[] = [];
	for (const section of fullPlan) {
		const items = section.items.filter((item) => {
			if (item.kind === 'series' && item.series.seriesType !== null) {
				checkSeries.push(item.series);
				return false;
			}
			return true;
		});
		if (items.length > 0) plan.push({ ...section, items });
	}
	const checkBlock = buildCheckBlock(checkSeries);

	const checkMastery: Record<string, SeriesMastery> = {};
	for (const link of content.series) {
		const modeles = (input.series?.get(link.seriesId)?.items ?? []).map((i) => i.templateId);
		checkMastery[link.id] = seriesMastery(modeles, templateMastery([]));
	}

	return {
		plan,
		checkBlock,
		checkMastery,
		empty: plan.length === 0 && checkBlock.length === 0 && unavailable.length === 0,
		unavailable
	};
}

/**
 * Nombre d'exercices de chaque fiche telle qu'une distribution neuve la donnerait : dernière version
 * prête, déclinaison principale (comme la page d'aperçu de la fiche, `loadPreviewWorksheet`). Fiche
 * sans version prête : absente. `null` : lecture en échec.
 */
async function readDistributedLineCounts(
	worksheetIds: readonly string[],
	supabase: SupabaseClient<Database>
): Promise<Map<string, number> | null> {
	try {
		const counts = await Promise.all(
			worksheetIds.map(async (worksheetId): Promise<[string, number] | null> => {
				const versionId = await readLatestReadyWorksheetVersionId(supabase, worksheetId);
				if (!versionId) return null;
				const trackId = await mainWorksheetTrackId(supabase, worksheetId);
				if (!trackId) throw new Error(`Déclinaison principale illisible : ${worksheetId}`);
				const labels = await fetchTrackLabels(supabase, {
					worksheet_version_id: versionId,
					worksheet_track_id: trackId
				});
				return [worksheetId, labels.size];
			})
		);
		return new Map(counts.filter((entry) => entry !== null));
	} catch (e) {
		logger.error('[loadTemplatePreview] Exercices des fiches illisibles :', e);
		return null;
	}
}

/**
 * Lit ce que la construction attend (titres des fiches et exercices, séries,
 * notions) aux droits du professeur, puis construit. Une lecture en échec ne
 * fait pas tomber l'aperçu : la partie est nommée dans `unavailable`.
 */
export async function loadTemplatePreview(
	templateId: string,
	content: TemplateContent,
	supabase: SupabaseClient<Database>
): Promise<TemplatePreview> {
	const exerciseIds = [...new Set(content.exercises.map((e) => e.exerciseId))];
	const worksheetIds = [...new Set(content.worksheets.map((w) => w.worksheetId))];
	const seriesIds = [...new Set(content.series.map((s) => s.seriesId))];
	const blocklyIds = [...new Set(content.blockly.map((b) => b.blocklyExerciseId))];

	const [exercices, fiches, series, blocs] = await Promise.all([
		exerciseIds.length > 0
			? supabase.from('exercises').select('id, title').in('id', exerciseIds)
			: Promise.resolve({ data: [], error: null }),
		worksheetIds.length > 0
			? supabase.from('worksheets').select('id, title, status, type').in('id', worksheetIds)
			: Promise.resolve({ data: [], error: null }),
		seriesIds.length > 0
			? supabase
					.from('series')
					.select('id, title, items, series_type, notion_node_id, group_name, part_name')
					.in('id', seriesIds)
			: Promise.resolve({ data: [], error: null }),
		blocklyIds.length > 0
			? supabase.from('blockly_exercises').select('id, title, archived_at').in('id', blocklyIds)
			: Promise.resolve({ data: [], error: null })
	]);

	if (exercices.error)
		logger.error('[loadTemplatePreview] Exercices illisibles :', exercices.error);
	if (fiches.error) logger.error('[loadTemplatePreview] Fiches illisibles :', fiches.error);
	if (series.error) logger.error('[loadTemplatePreview] Séries illisibles :', series.error);
	if (blocs.error) logger.error('[loadTemplatePreview] Exercices Blocs illisibles :', blocs.error);

	// La carte d'une fiche compte les exercices de la version qu'on distribuerait
	const counts = fiches.error ? null : await readDistributedLineCounts(worksheetIds, supabase);

	const seriesRows = series.error ? [] : (series.data ?? []);
	const compositions = readStoredSeriesMany(seriesRows);
	const notions = await readSeriesNotions(
		seriesRows.map((s) => s.notion_node_id),
		supabase
	);

	const usableTemplates = await readUsableTemplates(supabase, [
		...new Set(
			content.checklistItems.flatMap((i) => [...i.practiceTemplateIds, ...i.testTemplateIds])
		)
	]);

	return buildTemplatePreview({
		templateId,
		content,
		usableTemplates,
		exercises: exercices.error
			? null
			: new Map((exercices.data ?? []).map((e) => [e.id, { title: e.title }])),
		blockly: blocs.error
			? null
			: new Map(
					(blocs.data ?? []).map((b) => [
						b.id,
						{ title: b.title, archived: b.archived_at !== null }
					])
				),
		worksheets:
			fiches.error || counts === null
				? null
				: new Map(
						(fiches.data ?? []).map((w) => [
							w.id,
							{
								title: w.title,
								status: w.status,
								type: w.type,
								exerciseCount: counts.get(w.id) ?? null
							}
						])
					),
		series: series.error
			? null
			: new Map(
					seriesRows.map((s) => [
						s.id,
						{
							title: s.title,
							items: compositions.get(s.id) ?? null,
							seriesType: toSeriesType(s.series_type),
							notionNodeId: s.notion_node_id,
							groupName: s.group_name,
							partName: s.part_name
						}
					])
				),
		notions
	});
}
