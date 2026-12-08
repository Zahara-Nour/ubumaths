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
	referenceIdsOfKind,
	referenceKey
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

/** Une page de lecture PostgREST, telle que la rend un `.range(from, to)`. */
type PageRead<T> = (
	from: number,
	to: number
) => PromiseLike<{ data: T[] | null; error: { message: string } | null }>;

/**
 * Lit toutes les pages d'une requête : PostgREST coupe sans erreur à 1 000
 * lignes, et une page tronquée ferait disparaître des points en silence. La
 * requête doit être triée (sinon deux pages peuvent se chevaucher).
 */
async function readAllPages<T>(read: PageRead<T>, context: string): Promise<T[]> {
	const out: T[] = [];
	for (let from = 0; ; from += PAGE_SIZE) {
		const { data, error } = await read(from, from + PAGE_SIZE - 1);
		if (error) throw new Error(`${context}: ${error.message}`);
		out.push(...(data ?? []));
		if (!data || data.length < PAGE_SIZE) break;
	}
	return out;
}

/** Identifiant → points. Les clés sont en minuscules (un uuid cité peut ne pas l'être). */
type PointsOf = Map<string, Set<string>>;

function addPoint(map: PointsOf, key: string, pointId: string): void {
	const k = key.toLowerCase();
	const set = map.get(k) ?? new Set<string>();
	set.add(pointId);
	map.set(k, set);
}

/** Réunion des points de plusieurs identifiants, dans l'ordre des identifiants. */
function pointsOfIds(map: PointsOf, ids: readonly string[]): Set<string> {
	const out = new Set<string>();
	for (const id of ids) for (const p of map.get(id.toLowerCase()) ?? []) out.add(p);
	return out;
}

/**
 * Points de chaque modèle de question, restreints au niveau de la classe
 * quand il est connu.
 *
 * Une carte partagée entre deux référentiels (ex. T_SPE et T_COMP) porte un
 * point de chaque programme : sans ce filtre, la séance d'une classe de T_SPE
 * couvrirait aussi le point de T_COMP, et le compte de points couverts du
 * cahier de texte serait gonflé. Règle détaillée : `keepLinksOfGrade` (carte
 * par carte : le regroupement par modèle ne la change pas).
 *
 * Exception (outil 108) : un point de la liste d'automatismes du niveau de la
 * classe (`automatismes`) est toujours gardé, même d'un autre niveau — c'est
 * un point que la classe doit entretenir.
 *
 * Lu par lots d'identifiants, chaque lot par pages : une série entière peut
 * porter des centaines de modèles, et PostgREST coupe sans erreur à 1 000.
 */
async function templatePointsByTemplate(
	supabase: Sb,
	templateIds: string[],
	grade: string | null,
	context: string,
	automatismes: ReadonlySet<string> = new Set()
): Promise<PointsOf> {
	const data: TemplatePointRow[] = [];
	for (const batch of batches([...new Set(templateIds)])) {
		const rows = await readAllPages(
			(from, to) =>
				supabase
					.from('question_template_points')
					.select('template_id, point_id, curriculum_points(grade)')
					.in('template_id', batch)
					.order('template_id', { ascending: true })
					.order('point_id', { ascending: true })
					.range(from, to),
			`reconcileCoverage ${context}`
		);
		data.push(...(rows as unknown as TemplatePointRow[]));
	}

	// Un point illisible (absent de la jointure) est écarté AVANT la règle du niveau.
	const programmeRows = data.filter((r) => r.curriculum_points !== null);
	const rows = keepLinksOfGrade(programmeRows, grade, (r) => ({
		template_id: r.template_id,
		grade: r.curriculum_points?.grade ?? null
	}));
	const out: PointsOf = new Map();
	for (const r of rows) addPoint(out, r.template_id, r.point_id);
	for (const r of programmeRows) {
		if (automatismes.has(r.point_id)) addPoint(out, r.template_id, r.point_id);
	}
	return out;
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
 * Points de chaque évaluation citée : les modèles PUBLIÉS de sa série, puis
 * leurs points.
 *
 * Remplace la fonction SQL `assessment_curriculum_points` (qui lisait
 * `assessments`) : le calcul se fait ici, sur des tables lisibles par le prof.
 * Un identifiant cité peut être celui d'une évaluation OU, dans un texte écrit
 * avant la séparation, celui de l'ancien assessment (`legacy_assessment_id`) :
 * la carte rendue est indexée par l'identifiant CITÉ, l'un ou l'autre.
 */
async function evaluationPointsById(
	supabase: Sb,
	ids: string[],
	grade: string | null,
	automatismes: ReadonlySet<string>
): Promise<PointsOf> {
	const uuids = [...new Set(ids.filter((id) => /^[0-9a-f-]{36}$/i.test(id)))];
	const out: PointsOf = new Map();
	if (uuids.length === 0) return out;

	const evaluations: {
		id: string;
		legacy_assessment_id: string | null;
		series: { items: unknown } | null;
	}[] = [];
	for (const batch of batches(uuids)) {
		const list = batch.join(',');
		const { data, error } = await supabase
			.from('evaluations')
			.select('id, legacy_assessment_id, series:series(items)')
			.or(`id.in.(${list}),legacy_assessment_id.in.(${list})`);
		if (error) throw new Error(`reconcileCoverage evaluations: ${error.message}`);
		evaluations.push(...(data ?? []));
	}

	const byEvaluation = await compositionPointsById(
		supabase,
		evaluations.flatMap((e) => (e.series ? [{ id: e.id, items: e.series.items }] : [])),
		grade,
		'evaluation',
		automatismes
	);
	for (const e of evaluations) {
		for (const p of byEvaluation.get(e.id.toLowerCase()) ?? []) {
			addPoint(out, e.id, p);
			if (e.legacy_assessment_id) addPoint(out, e.legacy_assessment_id, p);
		}
	}
	return out;
}

/**
 * Points du programme couverts par des évaluations (toutes ensemble).
 */
export async function evaluationCurriculumPoints(
	supabase: Sb,
	ids: string[],
	/** Niveau de la classe de la séance ; `null` = tous les points. */
	grade: string | null = null,
	/** Points de la liste d'automatismes du niveau, gardés quel que soit leur niveau. */
	automatismes: ReadonlySet<string> = new Set()
): Promise<string[]> {
	const byId = await evaluationPointsById(supabase, ids, grade, automatismes);
	return [...pointsOfIds(byId, ids)];
}

/**
 * Points de chaque série travaillée en classe (outil 108) : même règle qu'une
 * évaluation, les modèles PUBLIÉS de la composition.
 */
async function seriesPointsById(
	supabase: Sb,
	ids: string[],
	grade: string | null,
	automatismes: ReadonlySet<string>
): Promise<PointsOf> {
	const rows: { id: string; items: unknown }[] = [];
	for (const batch of batches([...new Set(ids)])) {
		const { data, error } = await supabase.from('series').select('id, items').in('id', batch);
		if (error) throw new Error(`reconcileCoverage series: ${error.message}`);
		rows.push(...(data ?? []));
	}
	return compositionPointsById(supabase, rows, grade, 'series', automatismes);
}

/**
 * Points des modèles PUBLIÉS de chaque composition de série. Une composition
 * illisible est ignorée, pas fatale (relue comme partout, ADR 0035).
 */
async function compositionPointsById(
	supabase: Sb,
	compositions: { id: string; items: unknown }[],
	grade: string | null,
	context: string,
	automatismes: ReadonlySet<string>
): Promise<PointsOf> {
	const out: PointsOf = new Map();
	const read = readStoredSeriesMany(compositions);
	const templateIds = [...new Set([...read.values()].flatMap((r) => r.map((i) => i.templateId)))];
	if (templateIds.length === 0) return out;

	// Seuls les modèles PUBLIÉS comptent ; par lots (longueur de l'URL) et par pages.
	const published = new Set<string>();
	for (const batch of batches(templateIds)) {
		const page = await readAllPages(
			(from, to) =>
				supabase
					.from('question_templates')
					.select('id')
					.eq('status', 'published')
					.in('id', batch)
					.order('id', { ascending: true })
					.range(from, to),
			`reconcileCoverage ${context} templates`
		);
		for (const t of page) published.add(t.id.toLowerCase());
	}
	if (published.size === 0) return out;

	const ofTemplate = await templatePointsByTemplate(
		supabase,
		[...published],
		grade,
		`${context} tags`,
		automatismes
	);
	for (const [compositionId, items] of read) {
		const ids = items.map((i) => i.templateId).filter((id) => published.has(id.toLowerCase()));
		for (const p of pointsOfIds(ofTemplate, ids)) addPoint(out, compositionId, p);
	}
	return out;
}

/**
 * Pastilles qui comptent : celles d'un point du programme de la classe (son
 * niveau) ou de sa liste d'automatismes — exactement les points que le bilan
 * de la page sait montrer. Une pastille hors de cet arbre (collée depuis une
 * classe d'un autre niveau, tapée à la main) reste dans le texte, barrée chez
 * le prof, et ne compte pas (E1) : sans ce filtre, le serveur la comptait
 * quand le bilan l'ignorait (revue de la PR 3). Classe sans niveau : pas
 * d'arbre, aucune pastille ne compte.
 */
async function pastillesOfClass(
	supabase: Sb,
	pointIds: string[],
	grade: string | null,
	automatismes: ReadonlySet<string>
): Promise<string[]> {
	if (pointIds.length === 0 || !grade) return [];
	const ofGrade = new Set<string>();
	for (const batch of batches(pointIds)) {
		const { data, error } = await supabase
			.from('curriculum_points')
			.select('id, grade')
			.in('id', batch);
		if (error) throw new Error(`reconcileCoverage pastilles: ${error.message}`);
		for (const p of data ?? []) if (p.grade === grade) ofGrade.add(p.id);
	}
	return pointIds.filter((id) => ofGrade.has(id) || automatismes.has(id));
}

/**
 * Points du programme des exercices, par exercice. Par lots et par pages
 * (revue de la PR 3 : un chapitre peut porter des milliers de rattachements).
 */
async function exercisePointsById(supabase: Sb, exerciseIds: string[]): Promise<PointsOf> {
	const out: PointsOf = new Map();
	for (const batch of batches([...new Set(exerciseIds)])) {
		const rows = await readAllPages(
			(from, to) =>
				supabase
					.from('exercise_curriculum_points')
					.select('exercise_id, point_id')
					.in('exercise_id', batch)
					.order('exercise_id', { ascending: true })
					.order('point_id', { ascending: true })
					.range(from, to),
			'reconcileCoverage exercise tags'
		);
		for (const t of rows) addPoint(out, t.exercise_id, t.point_id);
	}
	return out;
}

/**
 * Séance introuvable ou illisible pour ce lecteur (RLS : zéro ligne, sans
 * erreur). Levée plutôt que rendre une couverture vide, que `reconcileCoverage`
 * prendrait pour « plus aucun point » et effacerait.
 */
export class EntryNotReadableError extends Error {
	constructor(entryId: string) {
		super(`Séance introuvable ou illisible : ${entryId}`);
		this.name = 'EntryNotReadableError';
	}
}

/** D'où vient un point du bilan. */
export type CoverageOrigin =
	{ kind: 'pastille' } | { kind: 'reference'; label: string } | { kind: 'activity'; label: string };

/**
 * Classe introuvable ou illisible pour ce lecteur (RLS : zéro ligne, sans
 * erreur). Sans son niveau, le calcul ne saurait pas quels points garder.
 */
export class ClassNotReadableError extends Error {
	constructor(classId: string) {
		super(`Classe introuvable ou illisible : ${classId}`);
		this.name = 'ClassNotReadableError';
	}
}

export interface EntryCoverage {
	/** Point → ses origines (pastille d'abord), points cochables seulement. */
	origins: Map<string, CoverageOrigin[]>;
	/**
	 * Référence citée (`referenceKey` : `series:<uuid>`, `worksheet:<uuid>#3`…)
	 * → les points qu'elle apporte, points cochables seulement (PR 4, A1 : les
	 * pastilles automatiques affichées derrière la référence). Une ressource qui
	 * peut porter des points mais n'en apporte aucun → liste vide (Q2, « aucun
	 * point ») ; une ressource qui n'en porte jamais (chapitre, document) → absente.
	 */
	pointsByReference: Map<string, string[]>;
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

/** Les anciennes activités taguées d'une séance (menus « Activités », retirés en PR 6). */
async function readActivities(supabase: Sb, entryId: string): Promise<ActivityRef[]> {
	const { data, error } = await supabase
		.from('journal_entry_activities')
		.select('kind, exercise_id, question_template_id, evaluation_id, series_id')
		.eq('entry_id', entryId)
		.in('kind', TAGGED_ACTIVITY_KINDS);
	if (error) throw new Error(`reconcileCoverage activities: ${error.message}`);
	return (data ?? []) as ActivityRef[];
}

/**
 * Points travaillés dans une séance ENREGISTRÉE, chacun avec ses origines.
 * Lecture seule.
 */
export async function computeEntryCoverage(supabase: Sb, entryId: string): Promise<EntryCoverage> {
	const activities = await readActivities(supabase, entryId);

	// Ce que le PROF A ÉCRIT : texte de la séance et travaux à faire.
	const { data: entry, error: entryErr } = await supabase
		.from('class_journal_entries')
		.select('lesson_content, classes(grade)')
		.eq('id', entryId)
		.maybeSingle();
	if (entryErr) throw new Error(`reconcileCoverage entry: ${entryErr.message}`);
	// Séance illisible (RLS : zéro ligne, sans erreur) : sans ce refus, le calcul
	// rendrait une couverture vide, et `reconcileCoverage` effacerait TOUT.
	if (!entry) throw new EntryNotReadableError(entryId);

	// Les travaux à faire vivent dans leur propre table : les oublier ferait
	// disparaître tout ce qui n'est cité QUE dans un travail, sans rien signaler.
	const { data: travaux, error: travauxErr } = await supabase
		.from('journal_entry_homework')
		.select('content')
		.eq('entry_id', entryId);
	if (travauxErr) throw new Error(`reconcileCoverage homework: ${travauxErr.message}`);

	return coverageOfTexts(supabase, {
		contents: [entry.lesson_content, ...(travaux ?? []).map((t) => t.content)],
		// Niveau de la classe : écarte les points de l'autre programme des cartes
		// partagées. Classe sans niveau → tous les points, comme avant.
		classGrade: entry.classes?.grade ?? null,
		activities
	});
}

/**
 * Calcul À BLANC, sur le texte que le prof est en train d'écrire (PR 4, A2 /
 * A3) : rien n'est lu de la séance enregistrée hormis ses anciennes activités,
 * rien n'est écrit. Sert au bilan et aux pastilles automatiques après une
 * pause de frappe, avant tout « Enregistrer ».
 *
 * La classe est relue sous RLS : son niveau décide des points gardés, et une
 * classe illisible est refusée plutôt que calculée sans niveau. La séance, si
 * elle existe, doit être de cette classe : sinon ses activités se mêleraient à
 * une autre classe.
 */
export async function previewCoverage(
	supabase: Sb,
	input: { classId: string; entryId: string | null; contents: string[] }
): Promise<EntryCoverage> {
	const { data: classe, error: classErr } = await supabase
		.from('classes')
		.select('id, grade')
		.eq('id', input.classId)
		.maybeSingle();
	if (classErr) throw new Error(`previewCoverage class: ${classErr.message}`);
	if (!classe) throw new ClassNotReadableError(input.classId);

	let activities: ActivityRef[] = [];
	if (input.entryId) {
		const { data: entry, error: entryErr } = await supabase
			.from('class_journal_entries')
			.select('class_id')
			.eq('id', input.entryId)
			.maybeSingle();
		if (entryErr) throw new Error(`previewCoverage entry: ${entryErr.message}`);
		if (!entry || entry.class_id !== input.classId) throw new EntryNotReadableError(input.entryId);
		activities = await readActivities(supabase, input.entryId);
	}

	return coverageOfTexts(supabase, {
		contents: input.contents,
		classGrade: classe.grade ?? null,
		activities
	});
}

/** Les types de référence qui peuvent apporter des points du programme. */
const POINT_BEARING_KINDS: ReadonlySet<string> = new Set([
	'exercise',
	'question',
	'assessment',
	'series',
	'worksheet_exercise',
	'worksheet'
]);

/**
 * Le calcul commun : des textes (séance + travaux), le niveau de la classe et
 * les anciennes activités → chaque point avec ses origines, et les points de
 * chaque référence citée.
 */
async function coverageOfTexts(
	supabase: Sb,
	input: {
		contents: (string | null | undefined)[];
		classGrade: string | null;
		activities: ActivityRef[];
	}
): Promise<EntryCoverage> {
	const { contents, classGrade } = input;
	const sources: CoverageSource[] = [];
	for (const a of input.activities) {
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

	const references = extractResourceReferences(...contents);
	// Référence → sa source, pour rendre ensuite ses points (pastilles automatiques).
	const referenceSources = new Map<string, CoverageSource>();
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
		if (!POINT_BEARING_KINDS.has(reference.kind)) continue;
		const origin: CoverageOrigin = { kind: 'reference', label: reference.label };
		let ids: Partial<Omit<CoverageSource, 'origin'>> = {};
		switch (reference.kind) {
			case 'exercise':
				ids = { exerciseIds: [reference.id] };
				break;
			case 'question':
				ids = { templateIds: [reference.id] };
				break;
			case 'assessment':
				ids = { evaluationIds: [reference.id] };
				break;
			case 'series':
				ids = { seriesIds: [reference.id] };
				break;
			case 'worksheet_exercise': {
				const exerciseId = exerciseOfJonction.get(reference.id);
				if (exerciseId) ids = { exerciseIds: [exerciseId] };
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
				ids = { exerciseIds: resolue.exerciseIds };
				break;
			}
			default:
				break;
		}
		const s = source(origin, ids);
		sources.push(s);
		referenceSources.set(referenceKey(reference), s);
	}

	// 3. Résolution vers les points, source par source (l'origine est le but).
	const origins = new Map<string, CoverageOrigin[]>();
	const add = (pointId: string, origin: CoverageOrigin) => {
		const list = origins.get(pointId) ?? [];
		list.push(origin);
		origins.set(pointId, list);
	};

	const pastilles = extractPointIds(...contents);

	// Une lecture par TYPE de ressource, toutes origines ensemble, puis répartie
	// origine par origine (revue de la PR 3 : une lecture par référence citée).
	const all = (pick: (s: CoverageSource) => string[]) => [...new Set(sources.flatMap(pick))];
	const allExerciseIds = all((s) => s.exerciseIds);
	const allTemplateIds = all((s) => s.templateIds);
	const allEvaluationIds = all((s) => s.evaluationIds);
	const allSeriesIds = all((s) => s.seriesIds);

	// Points de la liste d'automatismes de la classe : gardés même d'un autre
	// niveau (outil 108). Lus seulement s'il y a des modèles à trier.
	const needsAutomatismes =
		pastilles.length > 0 ||
		allTemplateIds.length > 0 ||
		allEvaluationIds.length > 0 ||
		allSeriesIds.length > 0;
	const automatismes = needsAutomatismes
		? await automatismePointIds(supabase, classGrade)
		: new Set<string>();

	// Pastilles d'abord : elles ouvrent la liste des origines de leur point.
	for (const pointId of await pastillesOfClass(supabase, pastilles, classGrade, automatismes)) {
		add(pointId, { kind: 'pastille' });
	}

	const empty: PointsOf = new Map();
	const ofExercise =
		allExerciseIds.length > 0 ? await exercisePointsById(supabase, allExerciseIds) : empty;
	const ofTemplate =
		allTemplateIds.length > 0
			? await templatePointsByTemplate(
					supabase,
					allTemplateIds,
					classGrade,
					'question tags',
					automatismes
				)
			: empty;
	const ofEvaluation =
		allEvaluationIds.length > 0
			? await evaluationPointsById(supabase, allEvaluationIds, classGrade, automatismes)
			: empty;
	const ofSeries =
		allSeriesIds.length > 0
			? await seriesPointsById(supabase, allSeriesIds, classGrade, automatismes)
			: empty;

	const pointsOfSource = (s: CoverageSource) =>
		new Set([
			...pointsOfIds(ofExercise, s.exerciseIds),
			...pointsOfIds(ofTemplate, s.templateIds),
			...pointsOfIds(ofEvaluation, s.evaluationIds),
			...pointsOfIds(ofSeries, s.seriesIds)
		]);
	for (const s of sources) for (const p of pointsOfSource(s)) add(p, s.origin);

	// B3 : seul un point lisible et non archivé compte. Une pastille d'un point
	// archivé ou disparu reste dans le texte, mais ne compte plus (L2, E1).
	const checkable = new Set(await keepCheckablePointIds(supabase, [...origins.keys()]));
	for (const pointId of origins.keys()) if (!checkable.has(pointId)) origins.delete(pointId);

	const pointsByReference = new Map<string, string[]>();
	for (const [key, s] of referenceSources) {
		pointsByReference.set(
			key,
			[...pointsOfSource(s)].filter((p) => checkable.has(p))
		);
	}

	return { origins, pointsByReference, numerosIntrouvables };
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
		// Un refus RLS rend zéro ligne, sans erreur. Mais une réconciliation
		// concurrente (deux enregistrements rapprochés) peut aussi avoir supprimé
		// la ligne avant nous : seul compte ce qui RESTE, relu.
		if ((deleted ?? []).length !== lot.length) {
			const { data: left, error: leftErr } = await supabase
				.from('journal_entry_points')
				.select('point_id')
				.eq('entry_id', entryId)
				.in('point_id', lot);
			if (leftErr) throw new Error(`reconcileCoverage delete (relecture): ${leftErr.message}`);
			if ((left ?? []).length > 0) {
				throw new Error('reconcileCoverage delete : lignes non supprimées (droits ?)');
			}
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

	// Exercices des fiches, par fiche (par lots et par pages : revue de la PR 3)
	const worksheetIds = [...new Set(chapters.flatMap((c) => ofKind(c, 'worksheet')))];
	const exercisesOfWorksheet = new Map<string, string[]>();
	for (const lot of batches(worksheetIds)) {
		const rows = await readAllPages(
			(from, to) =>
				supabase
					.from('worksheet_exercises')
					.select('worksheet_id, exercise_id')
					.in('worksheet_id', lot)
					.order('worksheet_id', { ascending: true })
					.order('exercise_id', { ascending: true })
					.range(from, to),
			'chapterCurriculumPoints fiches'
		);
		for (const row of rows) {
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

	const exerciseIds = [...new Set(chapters.flatMap(exercisesOf))];
	const ofExercise: PointsOf =
		exerciseIds.length > 0 ? await exercisePointsById(supabase, exerciseIds) : new Map();

	// Séries de tous les chapitres lues ensemble, puis réparties
	const seriesIds = [...new Set(chapters.flatMap((c) => ofKind(c, 'series')))];
	const automatismes =
		seriesIds.length > 0 ? await automatismePointIds(supabase, grade) : new Set<string>();
	const ofSeries: PointsOf =
		seriesIds.length > 0
			? await seriesPointsById(supabase, seriesIds, grade, automatismes)
			: new Map();

	for (const chapter of chapters) {
		const points = new Set([
			...pointsOfIds(ofExercise, exercisesOf(chapter)),
			...pointsOfIds(ofSeries, ofKind(chapter, 'series'))
		]);
		out[chapter.chapterId] = [...points];
	}
	return out;
}
