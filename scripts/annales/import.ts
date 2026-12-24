/**
 * Annales du bac : écriture en base (ADR 0058, point 10)
 * ======================================================
 *
 * Pour chaque annale : sujet d'examen (créé s'il manque), exercice PRIVÉ et sa version 1, tags,
 * nœuds déduits des points, points du programme, thèmes. Une annale déjà en base (même sujet,
 * même numéro) est sautée : relancer reprend où on s'était arrêté. Un échec retire l'exercice en
 * cours (nœuds, points, thèmes et version partent en cascade), puis arrête tout.
 *
 * `preparerImport` ne fait que lire : tout ce qui peut être refusé l'est avant la première écriture.
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import { createExercise } from '#lib/server/exercises.ts';
import type { Database } from '#lib/types/database.ts';
import type { Annale, Sujet } from './lecture';

// ============================================================================
// Types
// ============================================================================

type Client = SupabaseClient<Database>;

export interface PointDuProgramme {
	id: string;
	code: string;
	nodeId: string;
	/** Notion au-dessus du nœud, quand le nœud est une sous-notion */
	parentId: string | null;
}

export interface AnnalePrete {
	annale: Annale;
	donnees: Record<string, unknown>;
	noeuds: string[];
	pointIds: string[];
	themeIds: string[];
}

export interface PlanImport {
	typeBac: string;
	aCreer: AnnalePrete[];
	dejaLa: string[];
	/** Déjà en base mais sans nœud, sans point ou sans thème (import coupé en route) : base et id */
	incompletes: string[];
	sujetsACreer: string[];
}

// ============================================================================
// Constantes
// ============================================================================

/** Champs hérités, encore obligatoires ou lus en prod (retirés par la PR destructive de l'ADR 0058) */
const TOPIC = 'BAC';
const GRADES = ['T_SPE'];

// ============================================================================
// Règles pures
// ============================================================================

/** Même clé pour un sujet lu dans un fichier et pour une ligne de `exam_papers` */
export const cleSujet = (s: Omit<Sujet, 'variant'> & { variant: string | null }) =>
	[s.year, s.month, (s.centre ?? '').toLowerCase(), s.day ?? '', s.variant ?? ''].join('|');

/**
 * Nœuds de l'exercice, déduits de ses points dans l'ordre écrit (le premier est le principal).
 * Une notion dont une sous-notion est posée ne s'ajoute pas : la sous-notion la couvre déjà.
 */
export function noeudsDesPoints(points: readonly PointDuProgramme[]): string[] {
	const couvertes = new Set(points.map((p) => p.parentId).filter((id) => id !== null));
	return [...new Set(points.map((p) => p.nodeId))].filter((id) => !couvertes.has(id));
}

function manquants(voulus: Iterable<string>, connus: ReadonlyMap<string, unknown>): string[] {
	return [...new Set(voulus)].filter((v) => !connus.has(v)).sort();
}

// ============================================================================
// Lectures
// ============================================================================

async function lirePoints(supabase: Client, codes: string[]) {
	const { data, error } = await supabase
		.from('curriculum_points')
		.select('id, code, node_id, classification_nodes!inner(kind, parent_id, archived_at)')
		.in('code', codes)
		.is('archived_at', null);
	if (error) throw new Error(`Lecture des points impossible : ${error.message}`);
	const parCode = new Map<string, PointDuProgramme>();
	for (const p of data) {
		if (p.classification_nodes.archived_at !== null) continue;
		const { kind, parent_id } = p.classification_nodes;
		parCode.set(p.code, {
			id: p.id,
			code: p.code,
			nodeId: p.node_id,
			parentId: kind === 'subnotion' ? parent_id : null
		});
	}
	return parCode;
}

async function lireThemes(supabase: Client) {
	const { data, error } = await supabase
		.from('exercise_themes')
		.select('id, key')
		.is('archived_at', null);
	if (error) throw new Error(`Lecture des thèmes impossible : ${error.message}`);
	return new Map(data.map((t) => [t.key, t.id]));
}

async function lireSujets(supabase: Client, typeBac: string, annees: number[]) {
	const { data, error } = await supabase
		.from('exam_papers')
		.select('id, year, month, centre, day, variant')
		.eq('source_type_id', typeBac)
		.in('year', annees);
	if (error) throw new Error(`Lecture des sujets impossible : ${error.message}`);
	return new Map(data.map((p) => [cleSujet(p), p.id]));
}

// ============================================================================
// Préparation (aucune écriture)
// ============================================================================

export async function preparerImport(supabase: Client, annales: Annale[]): Promise<PlanImport> {
	const { data: types, error } = await supabase.from('source_types').select('id').eq('name', 'Bac');
	if (error) throw new Error(`Lecture des types de source impossible : ${error.message}`);
	if (types.length !== 1) throw new Error(`Type de source « Bac » : ${types.length} trouvé(s)`);
	const typeBac = types[0].id;

	const points = await lirePoints(supabase, [...new Set(annales.flatMap((a) => a.points))]);
	const themes = await lireThemes(supabase);
	const absents = [
		...manquants(
			annales.flatMap((a) => a.points),
			points
		),
		...manquants(
			annales.flatMap((a) => a.themes),
			themes
		)
	];
	if (absents.length > 0) throw new Error(`Points ou thèmes introuvables : ${absents.join(', ')}`);

	const sujets = await lireSujets(supabase, typeBac, [
		...new Set(annales.map((a) => a.sujet.year))
	]);
	const idsSujets = [...sujets.values()];
	/** (sujet, numéro) → id de l'exercice, et s'il est classé */
	const pris = new Map<string, { id: string; complet: boolean }>();
	if (idsSujets.length > 0) {
		const { data: existants, error: ee } = await supabase
			.from('exercises')
			.select(
				'id, exam_paper_id, exam_exercise_number, exercise_classifications(node_id), exercise_curriculum_points(point_id), exercise_theme_links(theme_id)'
			)
			.in('exam_paper_id', idsSujets);
		if (ee) throw new Error(`Lecture des annales en base impossible : ${ee.message}`);
		for (const e of existants) {
			pris.set(`${e.exam_paper_id}|${e.exam_exercise_number}`, {
				id: e.id,
				complet:
					e.exercise_classifications.length > 0 &&
					e.exercise_curriculum_points.length > 0 &&
					e.exercise_theme_links.length > 0
			});
		}
	}

	const plan: PlanImport = { typeBac, aCreer: [], dejaLa: [], incompletes: [], sujetsACreer: [] };
	const nouveaux = new Set<string>();
	for (const annale of annales) {
		const cle = cleSujet(annale.sujet);
		const sujetId = sujets.get(cle);
		const deja = sujetId ? pris.get(`${sujetId}|${annale.numero}`) : undefined;
		if (deja) {
			plan.dejaLa.push(annale.base);
			if (!deja.complet) plan.incompletes.push(`${annale.base} (${deja.id})`);
			continue;
		}
		if (!sujetId) nouveaux.add(cle);
		const donnees = {
			title: annale.title,
			topic: TOPIC,
			grades: GRADES,
			category: annale.category,
			format: annale.format,
			is_public: false,
			tags: annale.tags,
			variations: [
				{
					label: 'guided' as const,
					statement_md: annale.statement,
					solution_md: annale.solution,
					hints: []
				}
			]
		};
		const v = createExerciseSchema.safeParse(donnees);
		if (!v.success) {
			const { path, message } = v.error.issues[0];
			throw new Error(`${annale.base} : ${path.join('.')} ${message}`);
		}
		const siens = annale.points.map((c) => points.get(c)!);
		plan.aCreer.push({
			annale,
			donnees,
			noeuds: noeudsDesPoints(siens),
			pointIds: siens.map((p) => p.id),
			themeIds: annale.themes.map((t) => themes.get(t)!)
		});
	}
	plan.sujetsACreer = [...nouveaux].sort();
	return plan;
}

// ============================================================================
// Écriture
// ============================================================================

/** Insère des lignes de liaison et vérifie qu'elles y sont toutes (un refus RLS est silencieux) */
function verifier(
	quoi: string,
	attendu: number,
	r: { data: unknown[] | null; error: { message: string } | null }
) {
	if (r.error) throw new Error(`${quoi} : ${r.error.message}`);
	if (r.data?.length !== attendu)
		throw new Error(`${quoi} : ${r.data?.length ?? 0} ligne(s) au lieu de ${attendu}`);
}

async function idDuSujet(supabase: Client, typeBac: string, sujet: Sujet): Promise<string> {
	const deja = (await lireSujets(supabase, typeBac, [sujet.year])).get(cleSujet(sujet));
	if (deja) return deja;
	const { data, error } = await supabase
		.from('exam_papers')
		.insert({ source_type_id: typeBac, ...sujet })
		.select('id')
		.single();
	if (error) throw new Error(`Sujet ${cleSujet(sujet)} refusé : ${error.message}`);
	return data.id;
}

async function creerAnnale(supabase: Client, typeBac: string, prete: AnnalePrete, auteur: string) {
	const { annale } = prete;
	const exam_paper_id = await idDuSujet(supabase, typeBac, annale.sujet);
	const { data, error } = await createExercise(
		supabase,
		{
			...prete.donnees,
			source_type_id: typeBac,
			exam_paper_id,
			exam_exercise_number: annale.numero
		} as Parameters<typeof createExercise>[1],
		auteur
	);
	if (error || !data) throw new Error(`${annale.base} : ${error?.message ?? 'création refusée'}`);
	const exercise_id = data.id;
	try {
		// Les nœuds d'abord : la base refuse un point hors des nœuds de l'exercice.
		verifier(
			'nœuds',
			prete.noeuds.length,
			await supabase
				.from('exercise_classifications')
				.insert(
					prete.noeuds.map((node_id, i) => ({
						exercise_id,
						node_id,
						is_primary: i === 0,
						position: i
					}))
				)
				.select('node_id')
		);
		verifier(
			'points',
			prete.pointIds.length,
			await supabase
				.from('exercise_curriculum_points')
				.insert(prete.pointIds.map((point_id) => ({ exercise_id, point_id })))
				.select('point_id')
		);
		verifier(
			'thèmes',
			prete.themeIds.length,
			await supabase
				.from('exercise_theme_links')
				.insert(prete.themeIds.map((theme_id) => ({ exercise_id, theme_id })))
				.select('theme_id')
		);
	} catch (e) {
		const message = e instanceof Error ? e.message : String(e);
		const { data: retires, error: er } = await supabase
			.from('exercises')
			.delete()
			.eq('id', exercise_id)
			.select('id');
		const suite =
			er || retires?.length !== 1
				? `⚠️ exercice ${exercise_id} NON retiré (${er?.message ?? 'aucune ligne'})`
				: 'exercice retiré';
		throw new Error(`${annale.base} : ${message} — ${suite}`);
	}
	return exercise_id;
}

/** Crée les annales du plan, une par une ; s'arrête au premier échec. */
export async function importerAnnales(
	supabase: Client,
	plan: PlanImport,
	auteur: string,
	suivi: (base: string, id: string) => void = () => {}
): Promise<string[]> {
	const ids: string[] = [];
	for (const prete of plan.aCreer) {
		const id = await creerAnnale(supabase, plan.typeBac, prete, auteur);
		ids.push(id);
		suivi(prete.annale.base, id);
	}
	return ids;
}
