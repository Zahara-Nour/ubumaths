/**
 * Couverture du programme d'une séance du cahier de texte, et son origine.
 *
 * Le TEXTE fait foi (chantier `cahier-de-texte`, décision 3) : plus aucune case
 * à cocher. Un point est travaillé dans une séance quand
 * - une **pastille** `[[point:…]]` le cite (pastille « manuelle », `source='manual'`) ;
 * - une **ressource citée** l'apporte (`[[exercise:…]]`, fiche avec sélection,
 *   série, contrôle…) ou une ancienne **activité** taguée (`source='auto'`).
 * Séance ET travaux à faire : un travail donné compte pour la séance qui le donne.
 *
 * Volontairement recalculé, jamais figé : le tag arrive après coup, et une
 * séance de septembre doit s'allumer quand son contenu est tagué en juin.
 *
 * `computeEntryCoverage` lit (bilan « Programme travaillé », avec l'origine de
 * chaque point) ; `reconcileCoverage` écrit `journal_entry_points` d'après ce
 * calcul, à chaque enregistrement et à chaque activité ajoutée / retirée.
 */

import {
	extractPointIds,
	extractResourceReferences,
	referenceIdsOfKind
} from '#lib/resources/references.ts';
import { parseExerciseSelection } from '#lib/resources/exercise-selection.ts';
import { resolveExercisesAtDisplayNumbers } from '#lib/server/worksheets/display-number.ts';
import { keepLinksOfGrade } from '#lib/server/curriculum-grade.ts';
import { keepCheckablePointIds } from '#lib/server/curriculum-point-status.ts';
import { readStoredSeriesMany } from '#lib/server/series-lines.ts';

type Sb = App.Locals['supabase'];

/**
 * Les types d'activité qui portent des points du programme : en ajouter ou en
 * retirer un relance la réconciliation. Liste unique, lue par les routes
 * d'activités.
 */
export const TAGGED_ACTIVITY_KINDS: readonly string[] = [
	'exercise',
	'question',
	'assessment',
	'series'
];

interface ActivityRef {
	kind: string;
	exercise_id: string | null;
	question_template_id: string | null;
	evaluation_id: string | null;
	series_id: string | null;
}

interface TemplatePointRow {
	template_id: string;
	point_id: string;
	curriculum_points: { grade: string | null } | null;
}

/** Taille d'un lot d'identifiants dans un filtre `in` (longueur de l'URL PostgREST). */
const ID_BATCH = 200;

/** Plafond de lignes d'une réponse PostgREST (`max_rows`) : au-delà, lecture par pages. */
const PAGE_SIZE = 1000;

/** Découpe une liste en lots de `ID_BATCH`. */
function batches<T>(items: T[]): T[][] {
	const out: T[][] = [];
	for (let i = 0; i < items.length; i += ID_BATCH) out.push(items.slice(i, i + ID_BATCH));
	return out;
}

/**
 * Points rattachés à des modèles de question, restreints au niveau de la
 * classe quand il est connu.
 *
 * Une carte partagée entre deux référentiels (ex. T_SPE et T_COMP) porte un
 * point de chaque programme : sans ce filtre, la séance d'une classe de T_SPE
 * couvrirait aussi le point de T_COMP, et le compte de points couverts du
 * cahier de texte serait gonflé. Règle détaillée : `keepLinksOfGrade`.
 *
 * Exception (outil 108) : un point de la liste d'automatismes du niveau de la
 * classe (`automatismes`) est toujours gardé, même d'un autre niveau — c'est
 * un point que la classe doit entretenir, et la page le montre à cocher.
 *
 * Lu par lots d'identifiants, chaque lot par pages : une série entière peut
 * porter des centaines de modèles, et PostgREST coupe sans erreur à 1 000.
 */
async function templatePointIds(
	supabase: Sb,
	templateIds: string[],
	grade: string | null,
	context: string,
	automatismes: ReadonlySet<string> = new Set()
): Promise<string[]> {
	const data: TemplatePointRow[] = [];
	for (const batch of batches(templateIds)) {
		for (let from = 0; ; from += PAGE_SIZE) {
			const { data: page, error } = await supabase
				.from('question_template_points')
				.select('template_id, point_id, curriculum_points(grade)')
				.in('template_id', batch)
				.order('template_id', { ascending: true })
				.order('point_id', { ascending: true })
				.range(from, from + PAGE_SIZE - 1);
			if (error) throw new Error(`reconcileCoverage ${context}: ${error.message}`);
			const rows = (page ?? []) as unknown as TemplatePointRow[];
			data.push(...rows);
			if (rows.length < PAGE_SIZE) break;
		}
	}

	// Un point illisible (absent de la jointure) est écarté AVANT la règle du niveau.
	const programmeRows = data.filter((r) => r.curriculum_points !== null);
	const rows = keepLinksOfGrade(programmeRows, grade, (r) => ({
		template_id: r.template_id,
		grade: r.curriculum_points?.grade ?? null
	}));
	const kept = new Set(rows.map((r) => r.point_id));
	for (const r of programmeRows) if (automatismes.has(r.point_id)) kept.add(r.point_id);
	return [...kept];
}

/**
 * Points de la liste d'automatismes d'un niveau (outil 108). Un niveau en
 * compte moins de deux cents : une page suffit, une page pleine est refusée
 * plutôt que lue amputée.
 */
async function automatismePointIds(supabase: Sb, grade: string | null): Promise<Set<string>> {
	if (!grade) return new Set();
	const { data, error } = await supabase
		.from('curriculum_point_automatismes')
		.select('point_id')
		.eq('grade', grade);
	if (error) throw new Error(`reconcileCoverage automatismes: ${error.message}`);
	if ((data ?? []).length >= PAGE_SIZE) {
		throw new Error('reconcileCoverage automatismes : plafond de PostgREST atteint');
	}
	return new Set((data ?? []).map((r) => r.point_id));
}

/**
 * Points du programme couverts par des évaluations : les modèles PUBLIÉS de
 * leur série, puis leurs points.
 *
 * Remplace la fonction SQL `assessment_curriculum_points` (qui lisait
 * `assessments`) : le calcul se fait ici, sur des tables lisibles par le prof.
 * Un identifiant cité peut être celui d'une évaluation OU, dans un texte écrit
 * avant la séparation, celui de l'ancien assessment (`legacy_assessment_id`).
 */
export async function evaluationCurriculumPoints(
	supabase: Sb,
	ids: string[],
	/** Niveau de la classe de la séance ; `null` = tous les points. */
	grade: string | null = null,
	/** Points de la liste d'automatismes du niveau, gardés quel que soit leur niveau. */
	automatismes: ReadonlySet<string> = new Set()
): Promise<string[]> {
	const uuids = ids.filter((id) => /^[0-9a-f-]{36}$/i.test(id));
	if (uuids.length === 0) return [];

	const list = uuids.join(',');
	const { data: evaluations, error: evalErr } = await supabase
		.from('evaluations')
		.select('id, series:series(items)')
		.or(`id.in.(${list}),legacy_assessment_id.in.(${list})`);
	if (evalErr) throw new Error(`reconcileCoverage evaluations: ${evalErr.message}`);

	return compositionPoints(
		supabase,
		(evaluations ?? []).flatMap((e) => (e.series ? [{ id: e.id, items: e.series.items }] : [])),
		grade,
		'evaluation',
		automatismes
	);
}

/**
 * Points du programme couverts par des séries travaillées en classe (outil
 * 108) : même règle qu'une évaluation, les modèles PUBLIÉS de la composition.
 */
async function seriesCurriculumPoints(
	supabase: Sb,
	ids: string[],
	grade: string | null,
	automatismes: ReadonlySet<string>
): Promise<string[]> {
	const { data, error } = await supabase.from('series').select('id, items').in('id', ids);
	if (error) throw new Error(`reconcileCoverage series: ${error.message}`);
	return compositionPoints(supabase, data ?? [], grade, 'series', automatismes);
}

/**
 * Points des modèles PUBLIÉS de compositions de séries. Une composition
 * illisible est ignorée, pas fatale (relue comme partout, ADR 0035).
 */
async function compositionPoints(
	supabase: Sb,
	compositions: { id: string; items: unknown }[],
	grade: string | null,
	context: string,
	automatismes: ReadonlySet<string>
): Promise<string[]> {
	const read = readStoredSeriesMany(compositions);
	const templateIds = [...new Set([...read.values()].flatMap((r) => r.map((i) => i.templateId)))];
	if (templateIds.length === 0) return [];

	// Seuls les modèles PUBLIÉS comptent ; par lots (longueur de l'URL) et par
	// pages : PostgREST plafonne une lecture à 1000 lignes, et une page tronquée
	// ferait disparaître des points en silence.
	const matching: { id: string }[] = [];
	for (const batch of batches(templateIds)) {
		for (let from = 0; ; from += PAGE_SIZE) {
			const { data: page, error: tplErr } = await supabase
				.from('question_templates')
				.select('id')
				.eq('status', 'published')
				.in('id', batch)
				.order('id', { ascending: true })
				.range(from, from + PAGE_SIZE - 1);
			if (tplErr) throw new Error(`reconcileCoverage ${context} templates: ${tplErr.message}`);
			matching.push(...(page ?? []));
			if (!page || page.length < PAGE_SIZE) break;
		}
	}
	if (matching.length === 0) return [];

	return templatePointIds(
		supabase,
		matching.map((t) => t.id),
		grade,
		`${context} tags`,
		automatismes
	);
}

/** D'où vient un point du bilan. */
export type CoverageOrigin =
	{ kind: 'pastille' } | { kind: 'reference'; label: string } | { kind: 'activity'; label: string };

export interface EntryCoverage {
	/** Point → ses origines (pastille d'abord), points cochables seulement. */
	origins: Map<string, CoverageOrigin[]>;
	/**
	 * Numéros d'exercices cités mais absents de leur fiche.
	 *
	 * Remontés plutôt qu'ignorés : `#7` sur une fiche de six exercices est une
	 * faute de frappe, et le professeur doit l'apprendre en enregistrant, pas en
	 * constatant plus tard qu'un point manque.
	 */
	numerosIntrouvables: { worksheetId: string; numeros: number[] }[];
}

export type ReconcileReport = Pick<EntryCoverage, 'numerosIntrouvables'>;

/** Ce qu'une origine désigne, avant résolution vers les points. */
interface CoverageSource {
	origin: CoverageOrigin;
	exerciseIds: string[];
	templateIds: string[];
	evaluationIds: string[];
	seriesIds: string[];
}

/** Libellé d'une ancienne activité (menus « Activités », retirés en PR 6). */
const ACTIVITY_LABELS: Record<string, string> = {
	exercise: 'activité Exercice',
	question: 'activité Question',
	assessment: 'activité Contrôle',
	series: 'activité Série'
};

function source(
	origin: CoverageOrigin,
	ids: Partial<Omit<CoverageSource, 'origin'>>
): CoverageSource {
	return {
		origin,
		exerciseIds: ids.exerciseIds ?? [],
		templateIds: ids.templateIds ?? [],
		evaluationIds: ids.evaluationIds ?? [],
		seriesIds: ids.seriesIds ?? []
	};
}

/**
 * Points travaillés dans une séance, chacun avec ses origines. Lecture seule.
 */
export async function computeEntryCoverage(supabase: Sb, entryId: string): Promise<EntryCoverage> {
	// 1. Les anciennes activités taguées de la séance
	const { data: acts, error: actErr } = await supabase
		.from('journal_entry_activities')
		.select('kind, exercise_id, question_template_id, evaluation_id, series_id')
		.eq('entry_id', entryId)
		.in('kind', TAGGED_ACTIVITY_KINDS);
	if (actErr) throw new Error(`reconcileCoverage activities: ${actErr.message}`);

	const sources: CoverageSource[] = [];
	for (const a of (acts ?? []) as ActivityRef[]) {
		const origin: CoverageOrigin = {
			kind: 'activity',
			label: ACTIVITY_LABELS[a.kind] ?? 'activité'
		};
		if (a.kind === 'exercise' && a.exercise_id)
			sources.push(source(origin, { exerciseIds: [a.exercise_id] }));
		if (a.kind === 'question' && a.question_template_id) {
			sources.push(source(origin, { templateIds: [a.question_template_id] }));
		}
		// Q29 : une activité « évaluation » pointe vers l'ÉVALUATION
		if (a.kind === 'assessment' && a.evaluation_id) {
			sources.push(source(origin, { evaluationIds: [a.evaluation_id] }));
		}
		// Outil 108 : la série travaillée en classe
		if (a.kind === 'series' && a.series_id)
			sources.push(source(origin, { seriesIds: [a.series_id] }));
	}

	// 2. Ce que le PROF A ÉCRIT : texte de la séance et travaux à faire.
	const { data: entry, error: entryErr } = await supabase
		.from('class_journal_entries')
		.select('lesson_content, classes(grade)')
		.eq('id', entryId)
		.maybeSingle();
	if (entryErr) throw new Error(`reconcileCoverage entry: ${entryErr.message}`);
	// Niveau de la classe de la séance : écarte les points de l'autre programme
	// des cartes partagées. Classe sans niveau → tous les points, comme avant.
	const classGrade = entry?.classes?.grade ?? null;

	// Les travaux à faire vivent dans leur propre table : les oublier ferait
	// disparaître tout ce qui n'est cité QUE dans un travail, sans rien signaler.
	const { data: travaux, error: travauxErr } = await supabase
		.from('journal_entry_homework')
		.select('content')
		.eq('entry_id', entryId);
	if (travauxErr) throw new Error(`reconcileCoverage homework: ${travauxErr.message}`);
	const contents = [entry?.lesson_content, ...(travaux ?? []).map((t) => t.content)];

	const references = extractResourceReferences(...contents);
	const numerosIntrouvables: EntryCoverage['numerosIntrouvables'] = [];

	// Un exercice DE FICHE est cité par l'identifiant de la jonction : seul
	// compte, pour la couverture, l'exercice qu'il désigne.
	const jonctions = referenceIdsOfKind(references, 'worksheet_exercise');
	const exerciseOfJonction = new Map<string, string>();
	if (jonctions.length > 0) {
		const { data: linked, error: linkErr } = await supabase
			.from('worksheet_exercises')
			.select('id, exercise_id')
			.in('id', jonctions);
		if (linkErr) throw new Error(`reconcileCoverage worksheet exercises: ${linkErr.message}`);
		for (const row of linked ?? []) exerciseOfJonction.set(row.id, row.exercise_id);
	}

	for (const reference of references) {
		const origin: CoverageOrigin = { kind: 'reference', label: reference.label };
		switch (reference.kind) {
			case 'exercise':
				sources.push(source(origin, { exerciseIds: [reference.id] }));
				break;
			case 'question':
				sources.push(source(origin, { templateIds: [reference.id] }));
				break;
			case 'assessment':
				sources.push(source(origin, { evaluationIds: [reference.id] }));
				break;
			case 'series':
				sources.push(source(origin, { seriesIds: [reference.id] }));
				break;
			case 'worksheet_exercise': {
				const exerciseId = exerciseOfJonction.get(reference.id);
				if (exerciseId) sources.push(source(origin, { exerciseIds: [exerciseId] }));
				break;
			}
			case 'worksheet': {
				// Une fiche SANS sélection n'apporte rien : rien ne dit lesquels de
				// ses exercices ont été faits. Avec une sélection, les numéros
				// AFFICHÉS sont résolus vers les exercices.
				const numeros = parseExerciseSelection(reference.selection);
				if (numeros.length === 0) break;
				const resolue = await resolveExercisesAtDisplayNumbers(supabase, reference.id, numeros);
				if (resolue.introuvables.length > 0) {
					numerosIntrouvables.push({ worksheetId: reference.id, numeros: resolue.introuvables });
				}
				sources.push(source(origin, { exerciseIds: resolue.exerciseIds }));
				break;
			}
			default:
				break;
		}
	}

	// 3. Résolution vers les points, source par source (l'origine est le but).
	const origins = new Map<string, CoverageOrigin[]>();
	const add = (pointId: string, origin: CoverageOrigin) => {
		const list = origins.get(pointId) ?? [];
		list.push(origin);
		origins.set(pointId, list);
	};

	// Pastilles d'abord : elles ouvrent la liste des origines de leur point.
	for (const pointId of extractPointIds(...contents)) add(pointId, { kind: 'pastille' });

	const allExerciseIds = [...new Set(sources.flatMap((s) => s.exerciseIds))];
	const pointsOfExercise = new Map<string, string[]>();
	if (allExerciseIds.length > 0) {
		const { data, error } = await supabase
			.from('exercise_curriculum_points')
			.select('exercise_id, point_id')
			.in('exercise_id', allExerciseIds);
		if (error) throw new Error(`reconcileCoverage exercise tags: ${error.message}`);
		for (const t of data ?? []) {
			pointsOfExercise.set(t.exercise_id, [
				...(pointsOfExercise.get(t.exercise_id) ?? []),
				t.point_id
			]);
		}
	}

	// Points de la liste d'automatismes de la classe : gardés même d'un autre
	// niveau (outil 108). Lus seulement s'il y a des modèles à trier.
	const needsAutomatismes = sources.some(
		(s) => s.templateIds.length > 0 || s.evaluationIds.length > 0 || s.seriesIds.length > 0
	);
	const automatismes = needsAutomatismes
		? await automatismePointIds(supabase, classGrade)
		: new Set<string>();

	for (const s of sources) {
		const points = new Set<string>();
		for (const id of s.exerciseIds) for (const p of pointsOfExercise.get(id) ?? []) points.add(p);
		if (s.templateIds.length > 0) {
			for (const p of await templatePointIds(
				supabase,
				s.templateIds,
				classGrade,
				'question tags',
				automatismes
			)) {
				points.add(p);
			}
		}
		if (s.evaluationIds.length > 0) {
			for (const p of await evaluationCurriculumPoints(
				supabase,
				s.evaluationIds,
				classGrade,
				automatismes
			)) {
				points.add(p);
			}
		}
		if (s.seriesIds.length > 0) {
			for (const p of await seriesCurriculumPoints(
				supabase,
				s.seriesIds,
				classGrade,
				automatismes
			)) {
				points.add(p);
			}
		}
		for (const p of points) add(p, s.origin);
	}

	// B3 : seul un point lisible et non archivé compte. Une pastille d'un point
	// archivé ou disparu reste dans le texte, mais ne compte plus (L2, E1).
	const checkable = new Set(await keepCheckablePointIds(supabase, [...origins.keys()]));
	for (const pointId of origins.keys()) if (!checkable.has(pointId)) origins.delete(pointId);

	return { origins, numerosIntrouvables };
}

/** Une pastille → `manual` ; sinon le point vient d'une ressource → `auto`. */
function sourceOf(origins: CoverageOrigin[]): 'manual' | 'auto' {
	return origins.some((o) => o.kind === 'pastille') ? 'manual' : 'auto';
}

/**
 * Écrit la couverture d'une séance d'après `computeEntryCoverage` : une ligne
 * par point, `manual` s'il a une pastille, `auto` sinon. Tout le reste part,
 * anciennes cases cochées comprises (décision 3 : le texte seul fait foi).
 *
 * Idempotent. Appelé à chaque enregistrement et à chaque activité ajoutée /
 * retirée : sans cela, une citation effacée laisserait son point.
 */
export async function reconcileCoverage(supabase: Sb, entryId: string): Promise<ReconcileReport> {
	const { origins, numerosIntrouvables } = await computeEntryCoverage(supabase, entryId);

	const { data: existing, error: exErr } = await supabase
		.from('journal_entry_points')
		.select('point_id, source')
		.eq('entry_id', entryId);
	if (exErr) throw new Error(`reconcileCoverage existing: ${exErr.message}`);
	const rows = (existing ?? []) as { point_id: string; source: string }[];

	// 1. Ce qui n'est plus dans la séance
	const stale = rows.filter((r) => !origins.has(r.point_id)).map((r) => r.point_id);
	for (const lot of batches(stale)) {
		const { data: deleted, error } = await supabase
			.from('journal_entry_points')
			.delete()
			.eq('entry_id', entryId)
			.in('point_id', lot)
			.select('point_id');
		if (error) throw new Error(`reconcileCoverage delete: ${error.message}`);
		// Un refus RLS rend zéro ligne, sans erreur.
		if ((deleted ?? []).length !== lot.length) {
			throw new Error('reconcileCoverage delete : lignes non supprimées (droits ?)');
		}
	}

	// 2. Ce qui manque, ou dont l'origine a changé (pastille ajoutée ou retirée)
	const current = new Map(rows.map((r) => [r.point_id, r.source]));
	const toWrite = [...origins.entries()]
		.map(([pointId, list]) => ({ entry_id: entryId, point_id: pointId, source: sourceOf(list) }))
		.filter((row) => current.get(row.point_id) !== row.source);
	if (toWrite.length > 0) {
		const { data: written, error } = await supabase
			.from('journal_entry_points')
			.upsert(toWrite, { onConflict: 'entry_id,point_id' })
			.select('point_id');
		if (error) throw new Error(`reconcileCoverage upsert: ${error.message}`);
		if ((written ?? []).length !== toWrite.length) {
			throw new Error('reconcileCoverage upsert : lignes non écrites (droits ?)');
		}
	}

	return { numerosIntrouvables };
}

/** Contenu d'un chapitre de la classe, tel que le lit le sélecteur `[[`. */
export interface ChapterContent {
	chapterId: string;
	items: { kind: string; id: string }[];
}

/**
 * Points du programme de chaque chapitre, déduits de son contenu : exercices,
 * exercices des fiches, modèles publiés des séries (rien n'est stocké dans le
 * chapitre : recalculé à l'ouverture de la séance, David 2026-12-08).
 *
 * Ne sert qu'à RANGER les propositions de `[[point:` (points des chapitres cités
 * d'abord). Un confort : une lecture en échec rend une liste vide, pas une erreur.
 */
export async function chapterCurriculumPoints(
	supabase: Sb,
	grade: string | null,
	chapters: ChapterContent[]
): Promise<Record<string, string[]>> {
	const out: Record<string, string[]> = {};
	const ofKind = (c: ChapterContent, kind: string) =>
		c.items.filter((i) => i.kind === kind).map((i) => i.id);

	// Exercices des fiches, par fiche
	const worksheetIds = [...new Set(chapters.flatMap((c) => ofKind(c, 'worksheet')))];
	const exercisesOfWorksheet = new Map<string, string[]>();
	for (const lot of batches(worksheetIds)) {
		const { data, error } = await supabase
			.from('worksheet_exercises')
			.select('worksheet_id, exercise_id')
			.in('worksheet_id', lot);
		if (error) throw new Error(`chapterCurriculumPoints fiches : ${error.message}`);
		for (const row of data ?? []) {
			exercisesOfWorksheet.set(row.worksheet_id, [
				...(exercisesOfWorksheet.get(row.worksheet_id) ?? []),
				row.exercise_id
			]);
		}
	}

	const exercisesOf = (c: ChapterContent) => [
		...ofKind(c, 'exercise'),
		...ofKind(c, 'worksheet').flatMap((w) => exercisesOfWorksheet.get(w) ?? [])
	];

	// Points des exercices
	const exerciseIds = [...new Set(chapters.flatMap(exercisesOf))];
	const pointsOfExercise = new Map<string, string[]>();
	for (const lot of batches(exerciseIds)) {
		const { data, error } = await supabase
			.from('exercise_curriculum_points')
			.select('exercise_id, point_id')
			.in('exercise_id', lot);
		if (error) throw new Error(`chapterCurriculumPoints exercices : ${error.message}`);
		for (const t of data ?? []) {
			pointsOfExercise.set(t.exercise_id, [
				...(pointsOfExercise.get(t.exercise_id) ?? []),
				t.point_id
			]);
		}
	}

	const automatismes = chapters.some((c) => ofKind(c, 'series').length > 0)
		? await automatismePointIds(supabase, grade)
		: new Set<string>();

	for (const chapter of chapters) {
		const points = new Set<string>();
		for (const id of exercisesOf(chapter)) {
			for (const p of pointsOfExercise.get(id) ?? []) points.add(p);
		}
		const seriesIds = ofKind(chapter, 'series');
		if (seriesIds.length > 0) {
			for (const p of await seriesCurriculumPoints(supabase, seriesIds, grade, automatismes)) {
				points.add(p);
			}
		}
		out[chapter.chapterId] = [...points];
	}
	return out;
}
