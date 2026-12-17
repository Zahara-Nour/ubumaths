#!/usr/bin/env tsx

/**
 * DM de vacances, 1re spécialité — trois exercices de l'épreuve anticipée (2026-12-17)
 * =====================================================================================
 *
 * À la demande de David : un devoir maison de vacances fait de trois exercices d'annales de
 * l'épreuve anticipée de mathématiques (probabilités, suites, second degré), recopiés avec des
 * corrigés plus détaillés.
 *
 * Écrit :
 *  - 3 exercices neufs (brouillons, un thème chacun, catégorie et source du plan), avec leur
 *    texte libre `source` et leur type de source « Épreuve anticipée » (`source_type_id`) ;
 *  - leur rangement dans `exercise_classifications` (chemin branche > notion > sous-notion,
 *    nœuds non archivés, casse ignorée ; un chemin introuvable ou ambigu arrête tout) ;
 *  - 1 fiche de type `homework` (devoir maison), brouillon, titre libre (`custom_title`), sans
 *    catégorie (seule une fiche d'exercices en a une), qui range les 3 exercices dans l'ordre
 *    du plan, chacun dans sa dernière version (ADR 0044, `latestVersionId`).
 *
 * Contenu dans data/fiches/dm-vacances-eam-1spe/ : `plan.json`, énoncés (`md/<CLÉ>-guided.md`) et
 * corrigés (`sol/<CLÉ>-guided.md`), une seule variation `guided` par exercice.
 *
 * Le type de source « Épreuve anticipée » vient d'une migration : tant qu'elle n'est pas
 * appliquée sur la base visée, le script s'arrête, avant toute écriture.
 *
 * Garde-fous : base = prod (lecture seule en simulation) ; tout validé (Zod) AVANT la moindre
 * écriture ; arrêt si un titre d'exercice existe déjà dans son thème ou si une fiche de même
 * titre existe ; chaque écriture doit rendre sa ligne ; en cas d'échec, tout est défait.
 *
 * Usage :
 *   pnpm tsx scripts/create-dm-vacances-eam-1spe.ts               # simulation + rendu Typst
 *   pnpm tsx scripts/create-dm-vacances-eam-1spe.ts --essai-local # écrit en base LOCALE, vérifie, puis efface
 *   pnpm tsx scripts/create-dm-vacances-eam-1spe.ts --local       # écrit en base LOCALE et laisse en place
 *   pnpm tsx scripts/create-dm-vacances-eam-1spe.ts --publier     # écrit en prod
 *
 * La simulation écrit `fiche.typ` et `corrige.typ` dans `data/fiches/dm-vacances-eam-1spe/`
 * (vrai générateur, type `homework`) ; compiler avec `node scripts/fiches/compile-prod.mjs`.
 */

import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { z } from 'zod';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	validateCreateWorksheet,
	validateCreateWorksheetExercise
} from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import { editedWorksheetVersionId } from '#lib/server/worksheets/worksheet-version.ts';
import { WorksheetGenerator } from '#lib/typst/generators/worksheet-generator.ts';
import { STUDENT_STYLE_TEMPLATE } from '#lib/typst/templates/default-templates.ts';
import type { Database } from '#lib/types/database.ts';
import type {
	InstanceData,
	WorksheetConfig,
	WorksheetRow,
	WorksheetTemplateRow
} from '#lib/types/worksheets.ts';

/** Essai de l'écriture sur la base LOCALE (prof local comme auteur), tout effacé à la fin */
const ESSAI_LOCAL = process.argv.includes('--essai-local');
/** Base LOCALE (essai, ou `--local`) : `.env.local`, hôte 127.0.0.1 exigé */
const BASE_LOCALE = ESSAI_LOCAL || process.argv.includes('--local');
config({ path: BASE_LOCALE ? '.env.local' : '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const PUBLIER = process.argv.includes('--publier') || BASE_LOCALE;
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const GRADES = ['1_SPE'];
const DIR = join(import.meta.dirname, '..', 'data', 'fiches', 'dm-vacances-eam-1spe');
const DESCRIPTION =
	"Trois exercices d'annales de l'épreuve anticipée de mathématiques, à chercher pendant les vacances puis à rédiger soigneusement.";
const CONFIG_FICHE = { language: 'fr', shuffle_exercises: false } as const;

// ============================================================================
// Plan
// ============================================================================

const cheminSchema = z.object({
	branch: z.string().trim().min(1).max(100),
	notion: z.string().trim().min(1).max(100),
	subnotion: z.string().trim().min(1).max(100).nullable()
});

const planSchema = z.object({
	fiche: z.object({
		title: z.string().trim().min(1).max(255),
		type: z.literal('homework'),
		grades: z.array(z.string().trim().min(1).max(20)).min(1).max(7)
	}),
	sourceType: z.string().trim().min(1).max(100),
	exercises: z
		.array(
			z.object({
				key: z.string().trim().min(1).max(20),
				title: z.string().trim().min(1).max(200),
				source: z.string().trim().min(1).max(200),
				topic: z.string().trim().min(1).max(100),
				category: z.string().trim().min(1).max(50),
				generic: z.array(z.string().trim().min(1).max(50)).max(50),
				classifications: z.array(cheminSchema).min(1).max(10)
			})
		)
		.min(1)
		.max(20)
});

type Plan = z.infer<typeof planSchema>;
type Chemin = z.infer<typeof cheminSchema>;
type Exo = Plan['exercises'][number] & { statement: string; solution: string };
type Client = ReturnType<typeof createClient<Database>>;

function lirePlan(): Plan {
	const brut: unknown = JSON.parse(readFileSync(join(DIR, 'plan.json'), 'utf8'));
	const p = planSchema.safeParse(brut);
	if (!p.success)
		throw new Error(
			`plan.json refusé : ${p.error.issues[0].path.join('.')} ${p.error.issues[0].message}`
		);
	return p.data;
}

function chargerExercices(plan: Plan): Exo[] {
	const manquants: string[] = [];
	const exos = plan.exercises.map((e) => {
		const md = join(DIR, 'md', `${e.key}-guided.md`);
		const sol = join(DIR, 'sol', `${e.key}-guided.md`);
		if (!existsSync(md)) manquants.push(md);
		if (!existsSync(sol)) manquants.push(sol);
		return { ...e, md, sol };
	});
	if (manquants.length > 0)
		throw new Error(
			`Fichiers manquants (énoncés ou corrigés pas encore écrits) :\n  ${manquants.join('\n  ')}`
		);
	return exos.map(({ md, sol, ...e }) => ({
		...e,
		statement: readFileSync(md, 'utf8').trim(),
		solution: readFileSync(sol, 'utf8').trim()
	}));
}

/** Contenu et identité d'un exercice, comme `createExercise` les attend (brouillon, ADR 0044) */
function donneesExercice(e: Exo, sourceTypeId: string): Parameters<typeof createExercise>[1] {
	return {
		title: e.title,
		topic: e.topic,
		category: e.category,
		grades: GRADES,
		source: e.source,
		source_type_id: sourceTypeId,
		is_public: false,
		variations: [
			{ label: 'guided', statement_md: e.statement, solution_md: e.solution, hints: [] }
		],
		generic_functions: e.generic.length > 0 ? e.generic : null
	};
}

function donneesFiche(plan: Plan) {
	return {
		title: plan.fiche.title,
		description: DESCRIPTION,
		type: plan.fiche.type,
		config: CONFIG_FICHE,
		style_id: MODELE_FICHE_ELEVE,
		grades: plan.fiche.grades,
		// Titre libre : un devoir maison n'a ni catégorie ni titre composé (ADR 0041)
		custom_title: true
	};
}

// ============================================================================
// Lectures en base
// ============================================================================

/** Le type de source, lu par son nom (non archivé, casse ignorée) */
async function lireTypeSource(supabase: Client, nom: string): Promise<string> {
	const { data, error } = await supabase
		.from('source_types')
		.select('id, name')
		.is('archived_at', null);
	if (error) throw new Error(`Lecture des types de source impossible : ${error.message}`);
	const trouves = (data ?? []).filter(
		(t) => t.name.trim().toLowerCase() === nom.trim().toLowerCase()
	);
	if (trouves.length === 0)
		throw new Error(`type de source "${nom}" absent : migration à appliquer d'abord`);
	if (trouves.length > 1) throw new Error(`type de source "${nom}" : ${trouves.length} trouvés`);
	return trouves[0].id;
}

/**
 * Les nœuds non archivés de l'arbre, résolus par chemin branche > notion > sous-notion (casse
 * ignorée) : « Second degré » est à la fois une notion de Fonctions et une sous-notion d'ailleurs.
 */
async function resoudreNoeuds(supabase: Client, chemins: Chemin[]): Promise<Map<string, string>> {
	const { data, error } = await supabase
		.from('classification_nodes')
		.select('id, name, kind, parent_id')
		.is('archived_at', null);
	if (error) throw new Error(`Lecture de l'arbre impossible : ${error.message}`);
	const noeuds = data ?? [];
	const minuscule = (s: string) => s.trim().toLowerCase();
	const trouver = (kind: string, nom: string, parent: string | null): string => {
		const t = noeuds.filter(
			(n) => n.kind === kind && n.parent_id === parent && minuscule(n.name) === minuscule(nom)
		);
		if (t.length !== 1) throw new Error(`Arbre : ${kind} « ${nom} » : ${t.length} trouvé(e)(s)`);
		return t[0].id;
	};
	const resolus = new Map<string, string>();
	for (const c of chemins) {
		const cle = cleChemin(c);
		if (resolus.has(cle)) continue;
		try {
			const branche = trouver('branch', c.branch, null);
			const notion = trouver('notion', c.notion, branche);
			resolus.set(cle, c.subnotion === null ? notion : trouver('subnotion', c.subnotion, notion));
		} catch (err) {
			throw new Error(`chemin ${cle} : ${err instanceof Error ? err.message : String(err)}`);
		}
	}
	return resolus;
}

function cleChemin(c: Chemin): string {
	return [c.branch, c.notion, c.subnotion].filter((x) => x !== null).join(' > ');
}

type Auteur = { id: string; ecole: string };

/**
 * L'auteur de la fiche et son école, lue dans son profil comme le fait l'API (l'école est la
 * frontière de safeguarding) : David en prod, un prof (ou l'admin) en base locale.
 */
async function lireAuteur(supabase: Client): Promise<Auteur> {
	if (!BASE_LOCALE) {
		const { data, error } = await supabase
			.from('profiles')
			.select('school_id')
			.eq('id', DAVID)
			.maybeSingle();
		if (error || !data?.school_id)
			throw new Error(`Profil de David illisible ou sans école : ${error?.message ?? ''}`);
		return { id: DAVID, ecole: data.school_id };
	}
	// Base locale : ses profs n'ont pas toujours d'école ; à défaut, la première école
	const { data: prof, error: ep } = await supabase
		.from('profiles')
		.select('id, school_id')
		.in('role', ['teacher', 'admin'])
		.limit(1)
		.maybeSingle();
	if (ep || !prof) throw new Error(`Aucun prof dans la base locale : ${ep?.message ?? ''}`);
	if (prof.school_id) return { id: prof.id, ecole: prof.school_id };
	const { data: ecole, error: ee } = await supabase
		.from('schools')
		.select('id')
		.limit(1)
		.maybeSingle();
	if (ee || !ecole) throw new Error(`Aucune école dans la base locale : ${ee?.message ?? ''}`);
	return { id: prof.id, ecole: ecole.id };
}

// ============================================================================
// Rendu Typst
// ============================================================================

/** Typst de la fiche et du corrigé par le vrai générateur, type `homework` */
function rendreTypst(plan: Plan, exos: Exo[]): void {
	const template = {
		id: 't',
		name: 'Fiche élève',
		description: null,
		template_content: STUDENT_STYLE_TEMPLATE.template_content,
		placeholders: [],
		created_by: 'x',
		created_at: '',
		updated_at: ''
	} as WorksheetTemplateRow;
	const configRendu = {
		...CONFIG_FICHE,
		show_title: true,
		show_date: false,
		show_student_name: true,
		show_class: true,
		numbering_style: 'numeric',
		page_layout: 'A4'
	} as WorksheetConfig;
	const instance = {
		exercises: exos.map((e, i) => ({
			exercise_id: `e${i}`,
			title: e.title,
			position: i + 1,
			parameters: {},
			generic_functions: e.generic.length > 0 ? e.generic : null,
			statement: e.statement,
			solution: e.solution
		}))
	} as unknown as InstanceData;
	const worksheet = {
		id: 'w',
		title: plan.fiche.title,
		type: plan.fiche.type,
		config: configRendu,
		custom_title: true,
		category: null,
		grades: plan.fiche.grades,
		estimated_duration_minutes: null,
		total_points: null
	} as unknown as WorksheetRow;
	for (const [nom, mode] of [
		['fiche', 'worksheet'],
		['corrige', 'correction']
	] as const) {
		const typst = new WorksheetGenerator(configRendu, {}, { mode }).generate({
			worksheet,
			instance,
			template
		}).typstContent;
		const erreurs = typst.match(/Unexpected|Expected|Unknown command|Could not parse/g) ?? [];
		writeFileSync(join(DIR, `${nom}.typ`), typst);
		console.log(
			`     ${DIR}/${nom}.typ${erreurs.length ? ` — ⛔ ${erreurs.length} erreur(s) de formule` : ''}`
		);
	}
}

// ============================================================================
// Essai local : relire ce qui a été écrit
// ============================================================================

async function verifierEssai(
	supabase: Client,
	plan: Plan,
	exos: Exo[],
	idsExercices: string[],
	idFiche: string,
	noeuds: Map<string, string>,
	sourceTypeId: string
): Promise<void> {
	const { data: lus, error } = await supabase
		.from('exercises')
		.select('id, title, topic, category, source, source_type_id, is_public, grades')
		.in('id', idsExercices);
	if (error || lus?.length !== exos.length)
		throw new Error(
			`Essai : ${lus?.length ?? 0}/${exos.length} exercices relus — ${error?.message ?? ''}`
		);
	for (const [i, e] of exos.entries()) {
		const l = lus.find((x) => x.id === idsExercices[i]);
		if (
			!l ||
			l.title !== e.title ||
			l.topic !== e.topic ||
			l.category !== e.category ||
			l.source !== e.source ||
			l.source_type_id !== sourceTypeId ||
			l.is_public !== false ||
			l.grades?.join() !== GRADES.join()
		)
			throw new Error(`Essai : exercice « ${e.title} » relu différent de celui demandé`);
		const { data: rangs, error: er } = await supabase
			.from('exercise_classifications')
			.select('node_id, is_primary, position')
			.eq('exercise_id', l.id)
			.order('position');
		const voulus = e.classifications.map((c) => noeuds.get(cleChemin(c)));
		if (er || rangs?.length !== voulus.length || rangs.some((r, k) => r.node_id !== voulus[k]))
			throw new Error(`Essai : rangement de « ${e.title} » relu différent — ${er?.message ?? ''}`);
		if (!rangs[0].is_primary || rangs.slice(1).some((r) => r.is_primary))
			throw new Error(
				`Essai : « ${e.title} » : le rangement principal doit être le premier seulement`
			);
	}
	const { data: fiche, error: ef } = await supabase
		.from('worksheets')
		.select('title, type, status, category, custom_title, grades')
		.eq('id', idFiche)
		.single();
	if (
		ef ||
		!fiche ||
		fiche.title !== plan.fiche.title ||
		fiche.type !== 'homework' ||
		fiche.status !== 'draft' ||
		fiche.category !== null ||
		!fiche.custom_title
	)
		throw new Error(`Essai : fiche relue différente — ${ef?.message ?? JSON.stringify(fiche)}`);
	const { data: lignes, error: el } = await supabase
		.from('worksheet_exercises')
		.select('position, exercise_id, exercise_version_id, worksheet_version_id')
		.eq('worksheet_id', idFiche)
		.order('position');
	if (el || lignes?.length !== exos.length)
		throw new Error(`Essai : ${lignes?.length ?? 0} lignes de fiche relues — ${el?.message ?? ''}`);
	for (const [i, l] of lignes.entries()) {
		if (l.exercise_id !== idsExercices[i] || l.position !== i + 1 || !l.exercise_version_id)
			throw new Error(`Essai : ligne ${i + 1} de la fiche relue différente`);
	}
	console.log(
		`  🧪 Relu : ${lus.length} exercices (source, type de source, rangements), fiche homework, ${lignes.length} lignes dans l'ordre`
	);
}

// ============================================================================
// Principal
// ============================================================================

async function main() {
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	const hote = new URL(url).hostname;
	if (BASE_LOCALE ? hote !== '127.0.0.1' : hote !== `${PROJET_PROD}.supabase.co`)
		throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle);
	const mode = ESSAI_LOCAL ? '🧪 ESSAI LOCAL' : PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION';
	console.log(`${mode} — ${url}\n`);

	const plan = lirePlan();
	const exos = chargerExercices(plan);
	const { id: auteur, ecole } = await lireAuteur(supabase);

	// --- Phase 1a : type de source et nœuds de l'arbre -----------------------------
	const sourceTypeId = await lireTypeSource(supabase, plan.sourceType);
	console.log(`  ✓ type de source « ${plan.sourceType} » : ${sourceTypeId}`);
	const noeuds = await resoudreNoeuds(
		supabase,
		exos.flatMap((e) => e.classifications)
	);
	for (const [chemin, id] of noeuds) console.log(`  ✓ ${chemin} : ${id}`);

	// --- Phase 1b : exercices validés, collisions ------------------------------------
	for (const e of exos) {
		const v = createExerciseSchema.safeParse(donneesExercice(e, sourceTypeId));
		if (!v.success)
			throw new Error(
				`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
			);
	}
	const titres = exos.map((e) => e.title);
	if (new Set(titres).size !== titres.length)
		throw new Error('Deux exercices portent le même titre');
	for (const topic of new Set(exos.map((e) => e.topic))) {
		const { data: dejaLa, error } = await supabase
			.from('exercises')
			.select('title')
			.eq('topic', topic)
			.in('title', titres);
		if (error) throw new Error(`Lecture impossible : ${error.message}`);
		if (dejaLa && dejaLa.length > 0)
			throw new Error(
				`Déjà présents (thème « ${topic} ») : ${dejaLa.map((e) => e.title).join(', ')}`
			);
	}
	console.log(`  ✓ ${exos.length} exercices neufs validés`);

	// --- Phase 1c : fiche validée ------------------------------------------------------
	const { data: fichesExistantes, error: e2 } = await supabase
		.from('worksheets')
		.select('title')
		.eq('title', plan.fiche.title);
	if (e2) throw new Error(`Lecture des fiches impossible : ${e2.message}`);
	if (fichesExistantes && fichesExistantes.length > 0)
		throw new Error(`Fiche déjà présente : ${plan.fiche.title}`);
	const vf = validateCreateWorksheet({
		...donneesFiche(plan),
		total_points: null
	});
	if (!vf.success)
		throw new Error(
			`Fiche : Zod refuse — ${vf.error.issues[0].path.join('.')} ${vf.error.issues[0].message}`
		);
	console.log(`\n  📄 ${plan.fiche.title} — devoir maison (homework), titre libre, sans catégorie`);
	for (const e of exos) {
		console.log(
			`     - ${e.key} « ${e.title} » — thème ${e.topic}, source « ${e.source} »${e.generic.length ? `, fonctions ${e.generic}` : ''}`
		);
		for (const c of e.classifications) console.log(`         rangé : ${cleChemin(c)}`);
	}

	if (!PUBLIER) {
		console.log('\n  Rendu Typst :');
		rendreTypst(plan, exos);
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Phase 2 : exercices, rangements et fiche, en gardant trace pour tout défaire --
	const creesExercices: string[] = [];
	const creesFiches: string[] = [];
	try {
		const lignes: { exercise_id: string; exercise_version_id: string }[] = [];
		for (const e of exos) {
			const { data, error } = await createExercise(
				supabase,
				donneesExercice(e, sourceTypeId),
				auteur
			);
			if (error || !data)
				throw new Error(`« ${e.title} » : création refusée — ${error?.message ?? 'aucune ligne'}`);
			creesExercices.push(data.id);
			// `createExercise` insère l'identité telle quelle ; on vérifie que la source est bien partie
			if (data.source !== e.source || data.source_type_id !== sourceTypeId) {
				const { data: corrige, error: ec } = await supabase
					.from('exercises')
					.update({ source: e.source, source_type_id: sourceTypeId })
					.eq('id', data.id)
					.select('id');
				if (ec || corrige?.length !== 1)
					throw new Error(`« ${e.title} » : source refusée — ${ec?.message ?? 'aucune ligne'}`);
			}
			const version = await latestVersionId(supabase, data.id);
			if (!version) throw new Error(`« ${e.title} » : version 1 introuvable`);
			lignes.push({ exercise_id: data.id, exercise_version_id: version });

			const rangs = e.classifications.map((c, i) => ({
				exercise_id: data.id,
				node_id: noeuds.get(cleChemin(c)) ?? '',
				is_primary: i === 0,
				position: i
			}));
			if (rangs.some((r) => !r.node_id)) throw new Error(`« ${e.title} » : nœud introuvable`);
			const { data: ranges, error: er } = await supabase
				.from('exercise_classifications')
				.insert(rangs)
				.select('exercise_id, node_id');
			if (er || ranges?.length !== rangs.length)
				throw new Error(
					`« ${e.title} » : rangement refusé — ${er?.message ?? 'lignes manquantes'}`
				);
			console.log(`  ✍️  Exercice « ${e.title} » : ${data.id} (${rangs.length} rangement(s))`);
		}

		const { data: fiche, error: ef } = await supabase
			.from('worksheets')
			.insert({
				...donneesFiche(plan),
				status: 'draft',
				version: 1,
				total_points: null,
				created_by: auteur,
				school_id: ecole
			})
			.select('id')
			.single();
		if (ef || !fiche) throw new Error(`Fiche refusée : ${ef?.message ?? 'aucune ligne'}`);
		creesFiches.push(fiche.id);
		// La v1 prête est créée par le déclencheur `worksheets_first_version` (ADR 0050)
		const versionFiche = await editedWorksheetVersionId(supabase, fiche.id);
		if (!versionFiche) throw new Error('Fiche : version 1 introuvable');

		lignes.forEach((l, i) => {
			const v = validateCreateWorksheetExercise({
				exercise_id: l.exercise_id,
				position: i + 1,
				variant_mode: 'none',
				section_id: null,
				points: null
			});
			if (!v.success)
				throw new Error(`Exercice de fiche refusé par Zod : ${v.error.issues[0].message}`);
		});
		const { data: ajoutees, error: ea } = await supabase
			.from('worksheet_exercises')
			.insert(
				lignes.map((l, i) => {
					// Ligne neuve : sa référence fixe est son propre id (ADR 0050)
					const lineId = crypto.randomUUID();
					return {
						id: lineId,
						line_id: lineId,
						worksheet_id: fiche.id,
						worksheet_version_id: versionFiche,
						exercise_id: l.exercise_id,
						exercise_version_id: l.exercise_version_id,
						section_id: null,
						position: i + 1,
						points: null,
						variant_mode: 'none',
						variant_config: {},
						custom_instructions: null,
						translations: null
					};
				})
			)
			.select('id');
		if (ea || ajoutees?.length !== lignes.length)
			throw new Error(
				`Ajout d'exercices refusé (${ajoutees?.length ?? 0}/${lignes.length}) : ${ea?.message ?? ''}`
			);
		console.log(`  ✍️  Fiche « ${plan.fiche.title} » (${lignes.length} exercices) : ${fiche.id}`);

		if (ESSAI_LOCAL) {
			await verifierEssai(supabase, plan, exos, creesExercices, fiche.id, noeuds, sourceTypeId);
			// Fin de l'essai : tout effacer par le même chemin qu'un échec
			throw new Error('essai local réussi');
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Rien de partiel : fiche (lignes en cascade), puis exercices neufs (versions et
		// rangements en cascade).
		const restes: string[] = [];
		if (creesFiches.length) {
			const { data } = await supabase
				.from('worksheets')
				.delete()
				.in('id', creesFiches)
				.select('id');
			const supprimees = new Set((data ?? []).map((l) => l.id));
			for (const id of creesFiches) if (!supprimees.has(id)) restes.push(`fiche ${id}`);
		}
		if (creesExercices.length) {
			const { data } = await supabase
				.from('exercises')
				.delete()
				.in('id', creesExercices)
				.select('id');
			const supprimes = new Set((data ?? []).map((l) => l.id));
			for (const id of creesExercices) if (!supprimes.has(id)) restes.push(`exercice ${id}`);
		}
		const bilan = restes.length
			? `⚠️ NON défait, à supprimer à la main : ${restes.join(', ')}`
			: 'tout a été défait';
		throw new Error(`${err instanceof Error ? err.message : String(err)} — ${bilan}`);
	}
}

main().catch((e) => {
	const message = e instanceof Error ? e.message : String(e);
	if (ESSAI_LOCAL && message === 'essai local réussi — tout a été défait') {
		console.log(`\n✅ ${message}`);
		return;
	}
	console.error(`\n⛔ ${message}`);
	process.exit(1);
});
