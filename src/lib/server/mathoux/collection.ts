/**
 * Chatterie de Faustroll — chargement de la collection (Mathoux v1)
 * =================================================================
 *
 * La collection se CALCULE à chaque affichage depuis
 *   - le PARCOURS de l'élève : son niveau et ses niveaux antérieurs
 *     (`grade_ancestors`, clôture transitive de `grade_predecessors`),
 *   - `curriculum_points` de ces niveaux (non archivés, rattachés à un nœud),
 *   - `question_template_points`, par la fonction `published_point_templates`, en un
 *     appel (un point est travaillable s'il est tagué par
 *     au moins un modèle PUBLIÉ : un brouillon ne fait jamais naître un Mathou) ;
 *     la même lecture rapporte les modèles publiés de chaque point, d'où le lien
 *     « Faire grandir » (Entraînement sur la notion) sans requête de plus,
 *   - `classification_nodes` (branches et notions non archivées, sous-notions
 *     référencées),
 *   - `student_point_state` (acquisition, réussites),
 *   - les badges FSRS (`computePointBadges`) et les points PERDUS (seuil du régime
 *     `regime_acquisition` atteint, non acquis : `isPointLost`) pour la sieste,
 *   - la MÉMOIRE `student_mathoux` (meilleur stade, étoiles : `./memory.ts`),
 *     lue au client de l'élève ; un Mathou ne rapetisse jamais.
 *
 * Puis, s'il y a du nouveau (un Mathou né ou grandi, une étoile), la mémoire est
 * écrite au client SERVICE (`rememberMathoux`, écriture qui ne redescend jamais).
 * Une panne d'écriture est journalisée et ne change pas la collection rendue.
 * Ce que ce calcul a écrit devient les NOUVEAUTÉS annoncées en fin de séance
 * (`loadMathouCollectionWithNews`, `#lib/mathoux/news.ts`) ; une panne
 * d'écriture n'annonce rien.
 *
 * Vue du PROFESSEUR : `readMathouCollection` fait le même calcul avec le client
 * du prof (RLS : il lit les états, les cartes et la mémoire de ses élèves) et
 * n'écrit JAMAIS la mémoire, pour ne pas consommer les nouveautés de l'élève.
 *
 * Tout est lu avec le client de L'ÉLÈVE (RLS) : `grade_predecessors` (via la
 * fonction, SECURITY INVOKER) et les trois tables suivantes sont lisibles par
 * tout utilisateur connecté, `student_point_state` et
 * `srs_card_stats` par l'élève lui-même (et par son prof, pour la vue du
 * professeur, depuis 20261021173000). ⚠️ Un refus RLS rendrait zéro ligne,
 * donc une Chatterie vide, sans erreur : le cas suspect (des points, aucun nœud)
 * est tracé. Prouvé en intégration : `tests/integration/mathoux-collection.test.ts`.
 *
 * Coût, en 4 allers-retours : 1 appel (parcours), la mémoire et l'identité
 * (`auth.getUser`), en parallèle ; une requête de points PAR
 * NIVEAU en parallèle (chacune sous le plafond de 1 000 lignes de PostgREST, que
 * le parcours entier d'une Terminale dépasserait) ; les modèles publiés (un appel,
 * V439), branches et notions, sous-notions référencées ; puis les états de l'élève
 * (par pages de 1 000 lignes) et, sur les seuls points travaillables, l'appel unique de `computePointBadges` (`my_point_badges`, en parallèle
 * des états). Puis l'écriture éventuelle de la
 * mémoire, au client service : 0 requête s'il n'y a rien de nouveau (le cas
 * courant) ; sinon 1 insert groupé pour les naissances (+ 1 relecture si une
 * ligne a été créée entre-temps) et, par Mathou qui grandit, 1 mise à jour
 * conditionnelle (jusqu'à 3 essais, chacun suivi d'une relecture en cas de
 * conflit). Chiffres mesurés : docs/systeme/mathoux.md.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import {
	computePointBadges,
	computeStudentPointBadges
} from '#lib/server/srs/curriculum-point-badge.ts';
import { fetchInChunks } from '#lib/server/utils/chunked-in.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import {
	MathouMemoryWriteError,
	readMathouMemory,
	rememberMathoux,
	type StoredMathouMemory,
	type WrittenMathoux
} from './memory';
import { payMathouMilestones, type MathouNames } from './gidouilles';
import {
	buildMathouCollection,
	isPointLost,
	memoryUpdates,
	trainingTemplateFrom,
	type CollectionNodeKind,
	type CollectionTreeNode,
	type MathouCollection,
	type MathouMemoryUpdate,
	type PointProgress,
	type TrainingTemplate,
	type WorkablePoint
} from '#lib/mathoux/collection-logic.ts';
import { mathouNews, NO_NEWS, type MathouNews } from '#lib/mathoux/news.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/mathoux/collection');

type SB = SupabaseClient<Database>;

const EMPTY_COLLECTION: MathouCollection = {
	races: [],
	counts: { born: 0, napping: 0, toDiscover: 0 }
};

/** Plafond `max_rows` de PostgREST (supabase/config.toml). */
const STATE_PAGE_SIZE = 1000;

/** Réponse de `published_point_templates` : `{ point: [[modèle, durée], …] }`. */
const publishedPointTemplatesSchema = z.record(
	z.string(),
	z.array(z.tuple([z.string(), z.number().nullable()]))
);
type PublishedPointTemplates = z.infer<typeof publishedPointTemplatesSchema>;

const NODE_KINDS: readonly CollectionNodeKind[] = ['branch', 'notion', 'subnotion'];

function isNodeKind(kind: string): kind is CollectionNodeKind {
	return (NODE_KINDS as readonly string[]).includes(kind);
}

/** La collection, et les nouveautés que ce calcul a écrites en mémoire. */
export interface MathouCollectionWithNews {
	collection: MathouCollection;
	news: MathouNews;
}

/**
 * Collection de Mathoux de l'élève pour son niveau, mémoire comprise, et mise à
 * jour de la mémoire s'il y a du nouveau. Mêmes paramètres que
 * `loadMathouCollectionWithNews`, sans les nouveautés.
 */
export async function loadMathouCollection(
	supabase: SB,
	studentId: string,
	grade: string | null
): Promise<MathouCollection> {
	return (await loadMathouCollectionWithNews(supabase, studentId, grade)).collection;
}

/**
 * Collection de Mathoux de l'élève, mise à jour de la mémoire, et nouveautés
 * (naissances, croissances, étoiles) que CE calcul a écrites.
 *
 * @param studentId l'élève de la SESSION (jamais une entrée client) : la mémoire
 *   de cet élève est écrite au client service.
 * @param grade `profiles.grade`. NULL → collection vide, aucune requête.
 * @throws si une lecture échoue : une panne ne doit pas se lire « Chatterie vide ».
 */
export async function loadMathouCollectionWithNews(
	supabase: SB,
	studentId: string,
	grade: string | null
): Promise<MathouCollectionWithNews> {
	if (!grade) return { collection: EMPTY_COLLECTION, news: NO_NEWS };

	// Identité en parallèle des lectures : vérifiée avant toute écriture
	const [, { collection, memory }] = await Promise.all([
		assertSessionStudent(supabase, studentId),
		computeCollection(supabase, studentId, grade, 'student')
	]);

	// Mémoire : n'écrit que s'il y a du nouveau ; une panne n'empêche pas l'affichage
	const written = await rememberSafely(studentId, memoryUpdates(collection, memory), memory);

	// Gidouilles des étapes, APRÈS la mémoire (le versement change `updated_at`) ;
	// aucune requête s'il n'y a rien à payer (le cas courant)
	const unpaid = written.size > 0 || [...memory.values()].some((entry) => !entry.paid);
	const gidouilles = unpaid
		? await payMathouMilestones(createServiceRoleClient(), studentId, namesOf(collection))
		: 0;

	const news = mathouNews(collection, memory, written);
	return { collection, news: gidouilles > 0 ? { ...news, gidouilles } : news };
}

/** Nom affiché de chaque Mathou né, par notion (libellé du journal des gidouilles). */
function namesOf(collection: MathouCollection): MathouNames {
	const names: MathouNames = {};
	for (const mathou of collection.races.flatMap((race) => race.mathoux)) {
		if (mathou.growth !== 'a_decouvrir') names[mathou.notionId] = mathou.name;
	}
	return names;
}

/**
 * Collection de Mathoux d'un élève en LECTURE SEULE : la vue du professeur.
 *
 * Même calcul que la page de l'élève, mémoire comprise, mais n'écrit JAMAIS la
 * mémoire : une écriture ici « consommerait » les nouveautés que l'élève doit
 * voir annoncées à sa prochaine fin de séance. Un Mathou né depuis la dernière
 * visite de l'élève s'affiche donc sans être retenu.
 *
 * ⚠️ Aucune garde d'accès ici : c'est la RLS du client passé qui borne ce qu'il
 * lit (un élève ne lit rien d'un autre élève, en silence). L'appelant vérifie
 * d'abord que l'utilisateur a le droit de voir cet élève
 * (`verifyTeacherStudentWithRole`).
 *
 * @param grade `profiles.grade` de l'élève. NULL → collection vide, aucune requête.
 * @throws si une lecture échoue : une panne ne doit pas se lire « Chatterie vide ».
 */
export async function readMathouCollection(
	supabase: SB,
	studentId: string,
	grade: string | null
): Promise<MathouCollection> {
	if (!grade) return EMPTY_COLLECTION;
	return (await computeCollection(supabase, studentId, grade, 'teacher')).collection;
}

/**
 * Le calcul seul, sans écriture : la collection et la mémoire lue.
 *
 * @param reader `student` : l'élève connecté lit sa Chatterie (badges en une
 *   demande, `my_point_badges`) ; `teacher` : un prof lit celle d'un élève
 *   (badges de `studentId`, ancien calcul, sous sa RLS).
 */
async function computeCollection(
	supabase: SB,
	studentId: string,
	grade: string,
	reader: 'student' | 'teacher'
): Promise<{ collection: MathouCollection; memory: Map<string, StoredMathouMemory> }> {
	// 1. Parcours (le niveau et ses niveaux antérieurs) et mémoire, en parallèle
	const [grades, memory] = await Promise.all([
		loadPathGrades(supabase, grade),
		readMathouMemory(supabase, studentId)
	]);

	// 2. Points de chaque niveau (une requête par niveau)
	const pointResults = await Promise.all(
		grades.map((g) =>
			supabase
				.from('curriculum_points')
				.select('id, node_id, grade, regime_acquisition')
				.eq('grade', g)
				.is('archived_at', null)
		)
	);

	const gradePoints: WorkablePoint[] = [];
	// Régime d'acquisition par point : fixe le seuil d'un point « perdu » (`isPointLost`)
	const regimeByPoint = new Map<string, string>();
	for (const result of pointResults) {
		if (result.error) throw new Error(`Points du parcours illisibles : ${result.error.message}`);
		for (const row of result.data ?? []) {
			if (row.grade) {
				gradePoints.push({ id: row.id, nodeId: row.node_id, grade: row.grade });
				regimeByPoint.set(row.id, row.regime_acquisition);
			}
		}
	}
	if (gradePoints.length === 0 && memory.size === 0) {
		return { collection: EMPTY_COLLECTION, memory };
	}

	const pointIds = gradePoints.map((p) => p.id);
	const subnotionCandidateIds = [...new Set(gradePoints.map((p) => p.nodeId))];

	// 3. Tags par un modèle publié, arbre (branches + notions, puis nœuds référencés), en parallèle
	const [publishedTemplates, treeResult, referencedResult] = await Promise.all([
		loadPublishedPointTemplates(supabase, pointIds),
		supabase
			.from('classification_nodes')
			.select('id, kind, parent_id, name, position')
			.in('kind', ['branch', 'notion'])
			.is('archived_at', null),
		fetchInChunks(subnotionCandidateIds, (batch) =>
			supabase
				.from('classification_nodes')
				.select('id, kind, parent_id, name, position')
				.eq('kind', 'subnotion')
				.is('archived_at', null)
				.in('id', batch)
		)
	]);

	if (treeResult.error) throw new Error(`Arbre illisible : ${treeResult.error.message}`);
	if (referencedResult.error) {
		throw new Error(`Sous-notions illisibles : ${referencedResult.error.message}`);
	}

	const templatesByPoint = templatesByPointFrom(publishedTemplates);
	const workablePoints = gradePoints.filter((p) => templatesByPoint.has(p.id));
	// Un Mathou mémorisé reste même quand plus aucun de ses points n'est travaillable
	if (workablePoints.length === 0 && memory.size === 0) {
		return { collection: EMPTY_COLLECTION, memory };
	}

	const nodes: CollectionTreeNode[] = [];
	for (const row of [...(treeResult.data ?? []), ...(referencedResult.data ?? [])]) {
		if (!isNodeKind(row.kind)) continue;
		nodes.push({
			id: row.id,
			kind: row.kind,
			parentId: row.parent_id,
			name: row.name,
			position: row.position
		});
	}

	// ⚠️ Des points travaillables mais aucun nœud : l'arbre est lisible par tout
	// connecté, donc c'est un refus RLS ou un arbre vidé — pas une Chatterie vide.
	if (nodes.length === 0 && workablePoints.length > 0) {
		logger.warn(
			`[mathoux] ${workablePoints.length} points travaillables pour "${grade}" (parcours) mais aucun nœud lu — RLS ?`
		);
	}

	// 4. États et sieste des points travaillables (presque tout le parcours : 2 288 points
	//    sur 2 540, tous niveaux, le 2026-12-29)
	const workableIds = workablePoints.map((p) => p.id);
	const { progress, nappingPointIds } =
		workableIds.length > 0
			? await loadProgress(supabase, studentId, workableIds, regimeByPoint, reader)
			: { progress: new Map<string, PointProgress>(), nappingPointIds: new Set<string>() };

	const collection = buildMathouCollection({
		points: workablePoints,
		nodes,
		progress,
		nappingPointIds,
		memory,
		templatesByPoint
	});

	return { collection, memory };
}

/**
 * La mémoire de `studentId` est écrite au client service : il DOIT être
 * l'utilisateur du client passé (audit de la PR 3). Sinon on lève, avant toute
 * écriture : un appel futur avec un identifiant venu d'ailleurs (un prof, une
 * entrée client) n'écrira jamais dans la mémoire d'un autre élève.
 */
async function assertSessionStudent(supabase: SB, studentId: string): Promise<void> {
	const { data, error } = await supabase.auth.getUser();
	if (error || data.user?.id !== studentId) {
		throw new Error('Chatterie : l’élève demandé n’est pas l’utilisateur de la session');
	}
}

/**
 * Écrit la mémoire au client service ; journalise une panne au lieu de la
 * propager. Rend ce que cet appel a écrit, y compris avant une panne (ces
 * lignes sont en base : non annoncées maintenant, elles ne le seraient jamais).
 */
async function rememberSafely(
	studentId: string,
	updates: MathouMemoryUpdate[],
	memory: Map<string, StoredMathouMemory>
): Promise<WrittenMathoux> {
	if (updates.length === 0) return new Map();
	try {
		return await rememberMathoux(createServiceRoleClient(), studentId, updates, memory);
	} catch (err) {
		logger.error(`[mathoux] mémoire non écrite (${updates.length} Mathoux) :`, err);
		return err instanceof MathouMemoryWriteError ? err.written : new Map();
	}
}

/** États de l'élève et points en sieste (badge FSRS « à revoir »). */
async function loadProgress(
	supabase: SB,
	studentId: string,
	workableIds: string[],
	regimeByPoint: Map<string, string>,
	reader: 'student' | 'teacher'
): Promise<{ progress: Map<string, PointProgress>; nappingPointIds: Set<string> }> {
	const [statesResult, badges] = await Promise.all([
		fetchStudentStates(supabase, studentId),
		// Sieste : badge FSRS « à revoir », sur un point de n'importe quel niveau ; une
		// panne lève (sinon toutes les siestes disparaîtraient en silence)
		reader === 'student'
			? computePointBadges(supabase, workableIds, { onError: 'throw' })
			: computeStudentPointBadges(supabase, studentId, workableIds, { onError: 'throw' })
	]);
	if (statesResult.error) throw new Error(`États illisibles : ${statesResult.error.message}`);

	const workable = new Set(workableIds);
	const progress = new Map<string, PointProgress>();
	for (const row of statesResult.data) {
		if (!workable.has(row.point_id)) continue;
		progress.set(row.point_id, {
			isAcquired: row.is_acquired,
			hasSuccess: row.total_successes > 0 || row.last_success_at !== null,
			// Régime absent (impossible : NOT NULL) → `diversite`, le défaut de la colonne
			lost: isPointLost(regimeByPoint.get(row.point_id) ?? 'diversite', {
				isAcquired: row.is_acquired,
				totalSuccesses: row.total_successes,
				distinctTemplateSuccesses: row.distinct_template_successes,
				successDays: row.success_days
			})
		});
	}

	const nappingPointIds = new Set<string>();
	for (const [pointId, badge] of badges) {
		if (badge === 'a_renforcer' || badge === 'a_remedier') nappingPointIds.add(pointId);
	}
	return { progress, nappingPointIds };
}

/**
 * Le niveau de l'élève puis ses niveaux antérieurs, sans doublon.
 *
 * `grade_ancestors` rend un ensemble de textes ; PostgREST le sérialise en
 * tableau de chaînes. Une forme inattendue lève plutôt que de réduire le
 * parcours en silence au seul niveau courant.
 */
async function loadPathGrades(supabase: SB, grade: string): Promise<string[]> {
	const { data, error } = await supabase.rpc('grade_ancestors', { p_grade: grade });
	if (error) throw new Error(`Parcours illisible : ${error.message}`);
	const ancestors: unknown = data ?? [];
	if (!Array.isArray(ancestors) || !ancestors.every((g) => typeof g === 'string')) {
		throw new Error('Parcours illisible : réponse inattendue de grade_ancestors');
	}
	return [...new Set([grade, ...ancestors])];
}

/**
 * Modèles PUBLIÉS de chaque point, en un appel (`published_point_templates`, V439).
 * Un brouillon ne rend pas un point travaillable. Lève sur une panne ou une
 * réponse inattendue : elle ne doit pas se lire « Chatterie vide ».
 */
async function loadPublishedPointTemplates(
	supabase: SB,
	pointIds: string[]
): Promise<PublishedPointTemplates> {
	if (pointIds.length === 0) return {};
	const { data, error } = await supabase.rpc('published_point_templates', {
		p_point_ids: pointIds
	});
	if (error) throw new Error(`Tags illisibles : ${error.message}`);
	const parsed = publishedPointTemplatesSchema.safeParse(data);
	if (!parsed.success) {
		throw new Error('Tags illisibles : réponse inattendue de published_point_templates');
	}
	return parsed.data;
}

/** Modèles de l'Entraînement par point travaillable, pour « Faire grandir ». */
function templatesByPointFrom(published: PublishedPointTemplates): Map<string, TrainingTemplate[]> {
	return new Map(
		Object.entries(published).map(([pointId, templates]) => [
			pointId,
			templates.flatMap(([id, delay]) => {
				const template = trainingTemplateFrom({ id, status: 'published', delay });
				return template ? [template] : [];
			})
		])
	);
}

type StudentStateRow = Pick<
	Database['public']['Tables']['student_point_state']['Row'],
	| 'point_id'
	| 'is_acquired'
	| 'total_successes'
	| 'distinct_template_successes'
	| 'success_days'
	| 'last_success_at'
>;

/**
 * Tous les états de l'élève, par pages de 1 000 lignes. Pas de liste de points :
 * l'élève n'a d'état que sur ce qu'il a travaillé, bien moins que son parcours.
 */
async function fetchStudentStates(
	supabase: SB,
	studentId: string
): Promise<{ data: StudentStateRow[]; error: { message: string } | null }> {
	const rows: StudentStateRow[] = [];
	for (let from = 0; ; from += STATE_PAGE_SIZE) {
		const { data, error } = await supabase
			.from('student_point_state')
			.select(
				'point_id, is_acquired, total_successes, distinct_template_successes, success_days, last_success_at'
			)
			.eq('student_id', studentId)
			.order('point_id')
			.range(from, from + STATE_PAGE_SIZE - 1);
		if (error) return { data: [], error };
		const page = data ?? [];
		rows.push(...page);
		if (page.length < STATE_PAGE_SIZE) return { data: rows, error: null };
	}
}
