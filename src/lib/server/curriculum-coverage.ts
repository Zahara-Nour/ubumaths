/**
 * Coverage reconciliation — materializes the AUTO curriculum coverage of a
 * cahier de texte entry from everything it designates.
 *
 * Two sources, unioned: the entry's tagged **activities**, and the resources
 * **cited in its content** (`[[exercise:…]]`, `[[worksheet_exercise:…]]`, …).
 * Asking the teacher for the same information twice — once in the text, once in
 * a card — is exactly the friction that leaves the tracking empty.
 *
 * Idempotent set-reconcile: the desired auto set = union of the curriculum
 * points tagged on everything the entry references — exercises, questions, and
 * the questions a series designates (a series worked in class, or the series of
 * an evaluation). We delete stale `source='auto'` rows
 * and insert missing ones, never touching `source='manual'` rows (the teacher's
 * explicit choices).
 *
 * Deliberately recomputed rather than frozen: tagging happens after the fact,
 * so a session recorded in September must light up when its content is tagged
 * in June. Fidelity to what was actually done is the manual layer's job, and
 * the manual layer is never overwritten here.
 *
 * Called on EVERY save of an entry, and whenever an activity is added to /
 * removed from it. Gating it on activities alone would leave a text-only session
 * without its coverage, and would never drop a point whose citation was deleted.
 */

import { extractResourceReferences, referenceIdsOfKind } from '#lib/resources/references.ts';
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

/** Distinct non-null references of one kind. */
function refsOf(rows: ActivityRef[], kind: string, column: keyof ActivityRef): string[] {
	return [
		...new Set(
			rows
				.filter((r) => r.kind === kind)
				.map((r) => r[column])
				.filter((id): id is string => id !== null)
		)
	];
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
			if (error) throw new Error(`reconcileAutoCoverage ${context}: ${error.message}`);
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
	if (error) throw new Error(`reconcileAutoCoverage automatismes: ${error.message}`);
	if ((data ?? []).length >= PAGE_SIZE) {
		throw new Error('reconcileAutoCoverage automatismes : plafond de PostgREST atteint');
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
	if (evalErr) throw new Error(`reconcileAutoCoverage evaluations: ${evalErr.message}`);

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
	if (error) throw new Error(`reconcileAutoCoverage series: ${error.message}`);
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
			if (tplErr) throw new Error(`reconcileAutoCoverage ${context} templates: ${tplErr.message}`);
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

export interface ReconcileReport {
	/**
	 * Numéros d'exercices cités mais absents de leur fiche.
	 *
	 * Remontés plutôt qu'ignorés : `#7` sur une fiche de six exercices est une
	 * faute de frappe, et le professeur doit l'apprendre en enregistrant, pas en
	 * constatant plus tard qu'un point manque.
	 */
	numerosIntrouvables: { worksheetId: string; numeros: number[] }[];
}

export async function reconcileAutoCoverage(
	supabase: Sb,
	entryId: string
): Promise<ReconcileReport> {
	// 1. what this entry's tagged activities point at
	const { data: acts, error: actErr } = await supabase
		.from('journal_entry_activities')
		.select('kind, exercise_id, question_template_id, evaluation_id, series_id')
		.eq('entry_id', entryId)
		.in('kind', TAGGED_ACTIVITY_KINDS);
	if (actErr) throw new Error(`reconcileAutoCoverage activities: ${actErr.message}`);

	const activities = (acts ?? []) as ActivityRef[];
	const exerciseIds = new Set(refsOf(activities, 'exercise', 'exercise_id'));
	const templateIds = new Set(refsOf(activities, 'question', 'question_template_id'));
	// Q29 : une activité « évaluation » pointe vers l'ÉVALUATION
	const evaluationIds = new Set(refsOf(activities, 'assessment', 'evaluation_id'));
	// Outil 108 : la série travaillée en classe
	const seriesIds = refsOf(activities, 'series', 'series_id');

	// 1bis. ce que le PROF A ÉCRIT dans la séance.
	//
	// Citer `[[exercise:…]]` dans le contenu vaut désigner l'activité : demander
	// la même information deux fois — une fois dans le texte, une fois dans une
	// carte — est la friction qui fait que le suivi n'est pas rempli.
	//
	// Une référence `[[…]]` n'est pas de la prose : c'est un jeton structuré
	// porteur d'un uuid. La retirer du texte est un geste aussi explicite que
	// décocher une case, et la réconciliation ci-dessous retire alors son point.
	const { data: entry, error: entryErr } = await supabase
		.from('class_journal_entries')
		.select('lesson_content, classes(grade)')
		.eq('id', entryId)
		.maybeSingle();
	if (entryErr) throw new Error(`reconcileAutoCoverage entry: ${entryErr.message}`);
	// Niveau de la classe de la séance : écarte les points de l'autre programme
	// des cartes partagées. Classe sans niveau → tous les points, comme avant.
	const classGrade = entry?.classes?.grade ?? null;

	// Les travaux à faire vivent dans leur propre table depuis qu'une séance peut
	// en porter plusieurs. Les oublier ici ferait disparaître de la couverture
	// tout exercice cité UNIQUEMENT dans un devoir — sans rien signaler, puisque
	// la réconciliation retire ce qu'elle ne voit plus.
	const { data: travaux, error: travauxErr } = await supabase
		.from('journal_entry_homework')
		.select('content')
		.eq('entry_id', entryId);
	if (travauxErr) throw new Error(`reconcileAutoCoverage homework: ${travauxErr.message}`);

	const references = extractResourceReferences(
		entry?.lesson_content,
		...(travaux ?? []).map((t) => t.content)
	);
	for (const id of referenceIdsOfKind(references, 'exercise')) exerciseIds.add(id);
	for (const id of referenceIdsOfKind(references, 'question')) templateIds.add(id);
	for (const id of referenceIdsOfKind(references, 'assessment')) evaluationIds.add(id);

	// Un exercice DE FICHE est cité par l'identifiant de la jonction : c'est ce
	// qui permet à l'élève de savoir quelle fiche ouvrir. Pour la couverture,
	// seul compte l'exercice qu'il désigne.
	// Une FICHE citée avec une sélection : `[[worksheet:<uuid>#3,5-7]]`.
	//
	// Sans sélection, elle n'apporte RIEN — et c'est voulu : rien ne dit lesquels
	// de ses exercices ont été faits. Avec une sélection, on résout les numéros
	// AFFICHÉS vers les exercices, puis leurs points.
	//
	// Les numéros introuvables sont remontés à l'appelant, qui les signale au
	// professeur : citer un exercice qui n'existe pas est une faute de frappe,
	// pas une intention.
	const numerosIntrouvables: { worksheetId: string; numeros: number[] }[] = [];
	for (const reference of references) {
		if (reference.kind !== 'worksheet') continue;

		const numeros = parseExerciseSelection(reference.selection);
		if (numeros.length === 0) continue;

		const resolue = await resolveExercisesAtDisplayNumbers(supabase, reference.id, numeros);
		for (const id of resolue.exerciseIds) exerciseIds.add(id);
		if (resolue.introuvables.length > 0) {
			numerosIntrouvables.push({ worksheetId: reference.id, numeros: resolue.introuvables });
		}
	}

	const worksheetExerciseIds = referenceIdsOfKind(references, 'worksheet_exercise');
	if (worksheetExerciseIds.length > 0) {
		const { data: linked, error: linkErr } = await supabase
			.from('worksheet_exercises')
			.select('exercise_id')
			.in('id', worksheetExerciseIds);
		if (linkErr) throw new Error(`reconcileAutoCoverage worksheet exercises: ${linkErr.message}`);
		for (const row of linked ?? []) exerciseIds.add(row.exercise_id);
	}

	// 2. desired auto points = union of the three sources' curriculum tags
	const desiredSet = new Set<string>();

	if (exerciseIds.size > 0) {
		const { data, error } = await supabase
			.from('exercise_curriculum_points')
			.select('point_id')
			.in('exercise_id', [...exerciseIds]);
		if (error) throw new Error(`reconcileAutoCoverage exercise tags: ${error.message}`);
		for (const t of (data ?? []) as { point_id: string }[]) desiredSet.add(t.point_id);
	}

	// Points de la liste d'automatismes de la classe : gardés même d'un autre
	// niveau (outil 108). Lus seulement s'il y a des modèles à trier.
	const automatismes =
		templateIds.size > 0 || evaluationIds.size > 0 || seriesIds.length > 0
			? await automatismePointIds(supabase, classGrade)
			: new Set<string>();

	if (templateIds.size > 0) {
		for (const pointId of await templatePointIds(
			supabase,
			[...templateIds],
			classGrade,
			'question tags',
			automatismes
		)) {
			desiredSet.add(pointId);
		}
	}

	if (evaluationIds.size > 0) {
		for (const pointId of await evaluationCurriculumPoints(
			supabase,
			[...evaluationIds],
			classGrade,
			automatismes
		)) {
			desiredSet.add(pointId);
		}
	}

	if (seriesIds.length > 0) {
		for (const pointId of await seriesCurriculumPoints(
			supabase,
			seriesIds,
			classGrade,
			automatismes
		)) {
			desiredSet.add(pointId);
		}
	}

	// B3 : même règle que le coché manuel (non archivé). Une ligne auto déjà posée sur un
	// point devenu archivé sort donc ici ; un coché manuel reste.
	const desired = await keepCheckablePointIds(supabase, [...desiredSet]);

	// 3. existing coverage rows for the entry
	const { data: existing, error: exErr } = await supabase
		.from('journal_entry_points')
		.select('point_id, source')
		.eq('entry_id', entryId);
	if (exErr) throw new Error(`reconcileAutoCoverage existing: ${exErr.message}`);

	const rows = (existing ?? []) as { point_id: string; source: string }[];
	const existingPoints = new Set(rows.map((r) => r.point_id));

	// 4. delete stale auto rows (source='auto' and no longer desired)
	const staleAuto = rows
		.filter((r) => r.source === 'auto' && !desired.includes(r.point_id))
		.map((r) => r.point_id);
	if (staleAuto.length > 0) {
		const { error } = await supabase
			.from('journal_entry_points')
			.delete()
			.eq('entry_id', entryId)
			.eq('source', 'auto')
			.in('point_id', staleAuto);
		if (error) throw new Error(`reconcileAutoCoverage delete: ${error.message}`);
	}

	// 5. insert missing desired auto rows (no row at all yet — manual rows win)
	const toInsert = desired
		.filter((pid) => !existingPoints.has(pid))
		.map((pid) => ({ entry_id: entryId, point_id: pid, source: 'auto' }));
	if (toInsert.length > 0) {
		const { error } = await supabase
			.from('journal_entry_points')
			.upsert(toInsert, { onConflict: 'entry_id,point_id', ignoreDuplicates: true });
		if (error) throw new Error(`reconcileAutoCoverage insert: ${error.message}`);
	}

	return { numerosIntrouvables };
}
