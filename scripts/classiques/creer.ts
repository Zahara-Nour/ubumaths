#!/usr/bin/env tsx

/**
 * Créer les fiches « Grands classiques » et « Pour aller plus loin » d'un chapitre
 * ================================================================================
 *
 * Commun à tous les chapitres : ce qui leur est propre vit dans `data/fiches/classiques-<lot>/`
 * (format : `plan.ts`). Crée les exercices (privés, tag « grand classique », titre et contenu
 * anglais, nœuds, thèmes, points du programme ou case « Hors programme » avec sa note), puis une
 * fiche brouillon par dossier, au titre composé d'après ses notions ; pose enfin le tag sur les
 * exercices déjà en base que nomme `chapitre.json`.
 *
 * Tout est vérifié avant la première écriture (arbre, points, thèmes, niveaux, titres). En cas
 * d'échec, tout ce qui a été écrit est défait, et ce qui n'a pas pu l'être est nommé.
 *
 * Usage :
 *   pnpm classiques:creer <dossier>                 # simulation (prod, lecture)
 *   pnpm classiques:creer <dossier> --essai-local   # écrit en base LOCALE, relit, puis défait
 *   pnpm classiques:creer <dossier> --publier       # écrit en prod (David)
 */

import { randomUUID } from 'node:crypto';
import { resolve } from 'node:path';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	validateCreateWorksheet,
	validateCreateWorksheetSection
} from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import { listExerciseThemeIds, setExerciseThemes } from '#lib/server/exercise-themes.ts';
import { fetchResourceTagNames } from '#lib/server/resource-tags.ts';
import {
	applyClassification,
	prepareClassification
} from '#lib/server/worksheets/worksheet-classification.ts';
import type { Database } from '#lib/types/database.ts';
import {
	TAG,
	chargerChapitre,
	donneesExercice,
	niveauxDesPoints,
	refusDeNiveau,
	type Chapitre,
	type Exercice,
	type Fiche
} from './plan.ts';

// Types

type SB = SupabaseClient<Database>;
type Auteur = { id: string; ecole: string };
type Cree = { id: string; version: string };
type Traces = {
	exercices: string[];
	fiches: string[];
	/** Mentions posées sur des exercices qui étaient déjà en base */
	marques: { exercice: string; tag: string }[];
};

/** Ce que la base a appris de chaque exercice, avant d'écrire */
interface Resolu {
	niveaux: string[];
	points: string[];
	themes: string[];
}

// Constantes

const PROJET_PROD = 'cnevnzsvixxpnurautls.';
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const ECOLE = '05668b78-e4d2-4d85-85b6-183e75d24204';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const USAGE = 'Usage : pnpm classiques:creer <dossier> [--essai-local | --publier]';

const CONFIG_FICHE = {
	language: 'fr',
	show_date: false,
	show_class: false,
	show_title: true,
	page_layout: 'A4',
	show_points: false,
	numbering_style: 'numeric',
	show_student_name: false,
	shuffle_exercises: false,
	shuffle_within_sections: false
} as const;

const DESCRIPTIONS: Record<Fiche['categorie'], { fr: string; en: string }> = {
	classics: {
		fr: 'Des problèmes célèbres, plus longs que ceux de la fiche Applications. Les outils du programme suffisent.',
		en: 'Famous problems, longer than those on the Applications worksheet. The tools of the syllabus are enough.'
	},
	going_further: {
		fr: 'Des exercices pour les curieux : ils dépassent le programme de l’année. Chaque outil nouveau est expliqué dans l’énoncé.',
		en: 'Exercises for curious minds: they go beyond this year’s syllabus. Each new tool is explained in the question.'
	}
};

const args = process.argv.slice(2);
const ESSAI_LOCAL = args.includes('--essai-local');
const PUBLIER = args.includes('--publier');

// Functions

const exercicesDe = (chapitre: Chapitre) => chapitre.fiches.flatMap((f) => f.exercices);

/** Une écriture qui ne rend pas toutes ses lignes est un échec (la RLS échoue en silence) */
function verifier(
	quoi: string,
	attendu: number,
	r: { data: unknown[] | null; error: { message: string } | null }
): void {
	if (r.error || r.data?.length !== attendu)
		throw new Error(`${quoi} : ${r.error?.message ?? `${r.data?.length ?? 0}/${attendu} lignes`}`);
}

/** Les lignes lues, ou une erreur qui dit ce qui n'a pas pu l'être */
function lues<T>(quoi: string, r: { data: T[] | null; error: { message: string } | null }): T[] {
	if (r.error || !r.data) throw new Error(`Lecture ${quoi} impossible : ${r.error?.message ?? ''}`);
	return r.data;
}

const memeEnsemble = (a: readonly string[], b: readonly string[]) =>
	a.toSorted().join() === b.toSorted().join();

// --- Lecture ------------------------------------------------------------------

/** Nœuds, thèmes, points et niveaux : tout ce que la base peut refuser, dit avant d'écrire */
async function resoudre(supabase: SB, chapitre: Chapitre): Promise<Map<string, Resolu>> {
	const exercices = exercicesDe(chapitre);
	const noeuds = lues(
		"de l'arbre",
		await supabase
			.from('classification_nodes')
			.select('id, name, kind, parent_id')
			.in(
				'id',
				Object.values(chapitre.noeuds).map((n) => n.id)
			)
			.is('archived_at', null)
	);
	const parId = new Map(noeuds.map((n) => [n.id, n]));
	for (const { id, nom } of Object.values(chapitre.noeuds))
		if (parId.get(id)?.name !== nom)
			throw new Error(`Nœud ${id} : « ${nom} » attendu, « ${parId.get(id)?.name ?? 'absent'} » lu`);

	const nomsDeThemes = [...new Set(exercices.flatMap((e) => e.themes))];
	const themes = lues(
		'des thèmes',
		await supabase
			.from('exercise_themes')
			.select('id, name')
			.in('name', nomsDeThemes)
			.is('archived_at', null)
	);
	const idDuTheme = new Map(themes.map((t) => [t.name, t.id]));
	for (const nom of nomsDeThemes)
		if (!idDuTheme.has(nom)) throw new Error(`Thème « ${nom} » : introuvable ou archivé`);

	const codes = [
		...new Set(exercices.flatMap((e) => ('points' in e.placement ? e.placement.points : [])))
	];
	const points = lues(
		'des points',
		await supabase
			.from('curriculum_points')
			.select('id, code, node_id, grade')
			.in('code', codes)
			.is('archived_at', null)
	);
	for (const code of codes)
		if (points.filter((p) => p.code === code).length !== 1)
			throw new Error(`Point ${code} : introuvable, archivé ou en double`);
	const predecesseurs = lues(
		'des niveaux',
		await supabase.from('grade_predecessors').select('grade, previous_grade')
	);

	const resolus = new Map<string, Resolu>();
	for (const fiche of chapitre.fiches)
		for (const e of fiche.exercices) {
			const attendus = 'points' in e.placement ? e.placement.points : [];
			const siens = points.filter((p) => attendus.includes(p.code));
			// Règle du déclencheur : un point est posé sur un nœud de l'exercice ou sur sa notion
			const permis = new Set(
				e.noeuds.flatMap((cle) => {
					const n = parId.get(chapitre.noeuds[cle].id);
					return n?.kind === 'subnotion' ? [n.id, n.parent_id] : [n?.id];
				})
			);
			for (const p of siens)
				if (!permis.has(p.node_id))
					throw new Error(`${e.cle} : le point ${p.code} n'est sur aucun de ses nœuds`);
			const niveaux = siens.flatMap((p) => p.grade ?? []);
			if (niveaux.length !== siens.length) throw new Error(`${e.cle} : un point sans niveau`);
			if ('points' in e.placement) {
				const refus = refusDeNiveau(fiche.categorie, chapitre.grade, niveaux, predecesseurs);
				if (refus) throw new Error(`${e.cle} : ${refus}`);
			} else if (fiche.categorie === 'classics') {
				throw new Error(`${e.cle} : hors programme, à mettre dans « Pour aller plus loin »`);
			}
			resolus.set(e.cle, {
				niveaux: niveauxDesPoints(niveaux, predecesseurs),
				points: siens.map((p) => p.id),
				themes: e.themes.map((nom) => idDuTheme.get(nom) ?? '')
			});
		}
	return resolus;
}

/** Les schémas de l'application, comme si l'éditeur envoyait ces exercices et ces fiches */
function validerSchemas(chapitre: Chapitre, resolus: Map<string, Resolu>): void {
	for (const e of exercicesDe(chapitre)) {
		const v = createExerciseSchema.safeParse(
			donneesExercice(chapitre, e, resolus.get(e.cle)?.niveaux ?? [])
		);
		if (!v.success) {
			const i = v.error.issues[0];
			throw new Error(`${e.cle} « ${e.titre} » : Zod refuse — ${i.path.join('.')} ${i.message}`);
		}
	}
	for (const f of chapitre.fiches) {
		const v = validateCreateWorksheet(contenuFiche(chapitre, f));
		if (!v.success) throw new Error(`« ${f.titre} » refusée : ${v.error.issues[0].message}`);
		for (const s of f.sections) {
			const vs = validateCreateWorksheetSection({
				title: s.title,
				position: s.position,
				translations: { en: { title: s.en } }
			});
			if (!vs.success) throw new Error(`Section « ${s.title} » : ${vs.error.issues[0].message}`);
		}
	}
}

function contenuFiche(chapitre: Chapitre, f: Fiche) {
	const description = DESCRIPTIONS[f.categorie];
	return {
		title: f.titre,
		description: description.fr,
		type: 'worksheet' as const,
		config: CONFIG_FICHE,
		translations: { en: { title: f.titreEn, description: description.en } },
		grades: [chapitre.grade]
	};
}

const notionsDe = (chapitre: Chapitre) => chapitre.notions.map((cle) => chapitre.noeuds[cle].id);

function classer(supabase: SB, chapitre: Chapitre, f: Fiche, id: string) {
	return prepareClassification(
		supabase,
		{ id, type: 'worksheet', category: null, custom_title: false },
		{ category: f.categorie, custom_title: false, notions: notionsDe(chapitre) }
	);
}

/** Le titre écrit en base est composé d'après les notions : il doit être celui du plan */
async function verifierTitres(supabase: SB, chapitre: Chapitre): Promise<void> {
	for (const f of chapitre.fiches) {
		const plan = await classer(supabase, chapitre, f, randomUUID());
		if (!plan.ok) throw new Error(`« ${f.titre} » : classement refusé — ${plan.message}`);
		if (plan.update.title !== f.titre)
			throw new Error(`Titre du plan « ${f.titre} », titre composé « ${plan.update.title} »`);
	}
}

/** Un classique n'est écrit qu'une fois, tous chapitres et niveaux confondus (David, 2026-12-24) */
async function refuserDoublons(supabase: SB, chapitre: Chapitre): Promise<void> {
	const deja = lues(
		'des exercices',
		await supabase
			.from('exercises')
			.select('title, topic')
			.in(
				'title',
				exercicesDe(chapitre).map((e) => e.titre)
			)
	);
	if (deja.length)
		throw new Error(`Déjà en base : ${deja.map((e) => `${e.title} (${e.topic})`).join(', ')}`);
	// « Suites · Grands classiques » peut exister en 1re et en Terminale : même titre, autre niveau
	const fiches = lues(
		'des fiches',
		await supabase
			.from('worksheets')
			.select('title')
			.in(
				'title',
				chapitre.fiches.map((f) => f.titre)
			)
			.contains('grades', [chapitre.grade])
	);
	if (fiches.length)
		throw new Error(`Fiche déjà en base : ${fiches.map((f) => f.title).join(', ')}`);
}

async function verifierDejaEnBase(supabase: SB, chapitre: Chapitre): Promise<void> {
	if (!chapitre.deja_en_base.length) return;
	const lus = lues(
		'des exercices à marquer',
		await supabase
			.from('exercises')
			.select('id, title')
			.in(
				'id',
				chapitre.deja_en_base.map((e) => e.id)
			)
	);
	for (const { id, titre } of chapitre.deja_en_base)
		if (lus.find((e) => e.id === id)?.title !== titre)
			throw new Error(`Exercice à marquer « ${titre} » (${id}) : introuvable ou autre titre`);
}

async function lireAuteur(supabase: SB): Promise<Auteur> {
	if (!ESSAI_LOCAL) return { id: DAVID, ecole: ECOLE };
	// Base locale : ses profs n'ont pas toujours d'école ; à défaut, la première école
	const [prof] = lues(
		'des profs locaux',
		await supabase
			.from('profiles')
			.select('id, school_id')
			.in('role', ['teacher', 'admin'])
			.limit(1)
	);
	const [ecole] = lues('des écoles locales', await supabase.from('schools').select('id').limit(1));
	const ecoleId = prof?.school_id ?? ecole?.id;
	if (!prof || !ecoleId) throw new Error('Base locale sans prof ou sans école');
	return { id: prof.id, ecole: ecoleId };
}

// --- Écriture -----------------------------------------------------------------

/**
 * Ajoute le tag à un exercice déjà en base, sans toucher aux autres. Pas `syncResourceTags` : il
 * efface tous les liens avant de réécrire, et ne réécrit rien si la résolution des noms échoue.
 */
async function ajouterTag(supabase: SB, id: string, traces: Traces): Promise<void> {
	if ((await fetchResourceTagNames(supabase, 'exercise', id)).includes(TAG)) return;
	const tags = lues('du tag', await supabase.rpc('resolve_tag_ids', { p_names: [TAG] }));
	if (tags.length !== 1) throw new Error(`Tag « ${TAG} » introuvable`);
	// Noté avant l'insertion : une réponse perdue n'empêche pas de retirer le lien
	traces.marques.push({ exercice: id, tag: tags[0].id });
	verifier(
		`tag de ${id}`,
		1,
		await supabase
			.from('resource_tags')
			.insert({ resource_kind: 'exercise', resource_id: id, tag_id: tags[0].id })
			.select('tag_id')
	);
}

async function creerExercice(
	supabase: SB,
	auteur: Auteur,
	chapitre: Chapitre,
	e: Exercice,
	resolu: Resolu,
	traces: Traces
): Promise<Cree> {
	const { data, error } = await createExercise(
		supabase,
		donneesExercice(chapitre, e, resolu.niveaux) as never,
		auteur.id
	);
	if (error || !data)
		throw new Error(`« ${e.titre} » refusé : ${error?.message ?? 'aucune ligne'}`);
	traces.exercices.push(data.id);
	const version = await latestVersionId(supabase, data.id);
	if (!version) throw new Error(`« ${e.titre} » : version 1 introuvable`);
	verifier(
		`${e.cle}, nœuds`,
		e.noeuds.length,
		await supabase
			.from('exercise_classifications')
			.insert(
				e.noeuds.map((cle, i) => ({
					exercise_id: data.id,
					node_id: chapitre.noeuds[cle].id,
					is_primary: i === 0,
					position: i
				}))
			)
			.select('node_id')
	);
	const themes = await setExerciseThemes(supabase, data.id, resolu.themes);
	if (!themes.ok) throw new Error(`${e.cle}, thèmes : ${themes.message}`);
	if (resolu.points.length)
		verifier(
			`${e.cle}, points`,
			resolu.points.length,
			await supabase
				.from('exercise_curriculum_points')
				.insert(resolu.points.map((point_id) => ({ exercise_id: data.id, point_id })))
				.select('point_id')
		);
	return { id: data.id, version };
}

async function creerFiche(
	supabase: SB,
	auteur: Auteur,
	chapitre: Chapitre,
	f: Fiche,
	crees: Map<string, Cree>,
	traces: Traces
): Promise<string> {
	// Noté avant l'insertion : si la réponse se perd, le nettoyage atteint quand même la fiche
	const id = randomUUID();
	traces.fiches.push(id);
	verifier(
		`Fiche « ${f.titre} »`,
		1,
		await supabase
			.from('worksheets')
			.insert({
				...contenuFiche(chapitre, f),
				id,
				status: 'draft',
				version: 1,
				style_id: MODELE_FICHE_ELEVE,
				created_by: auteur.id,
				school_id: auteur.ecole
			})
			.select('id')
	);
	const plan = await classer(supabase, chapitre, f, id);
	if (!plan.ok) throw new Error(`Fiche « ${f.titre} » : classement refusé — ${plan.message}`);
	const apres = await applyClassification(supabase, id, plan, plan.update);
	if (apres.title !== f.titre || apres.category !== f.categorie)
		throw new Error(`Titre ou catégorie inattendus : « ${apres.title} », ${apres.category}`);

	for (const [i, s] of f.sections.entries()) {
		const { data: section, error } = await supabase
			.from('worksheet_sections')
			// `line_id` et la version sont posés par le déclencheur `worksheet_line_default_version`
			.insert({
				worksheet_id: id,
				title: s.title,
				instructions: null,
				translations: { en: { title: s.en } },
				position: i + 1
			} as never)
			.select('id')
			.single();
		if (error || !section) throw new Error(`Section « ${s.title} » refusée : ${error?.message}`);
		const lignes = f.exercices
			.filter((e) => e.section === s.id)
			.map((e, rang) => {
				const cree = crees.get(e.cle);
				if (!cree) throw new Error(`${e.cle} : identifiant introuvable`);
				return {
					worksheet_id: id,
					exercise_id: cree.id,
					exercise_version_id: cree.version,
					section_id: section.id,
					position: rang + 1,
					points: null,
					variant_mode: 'none',
					variant_config: {},
					custom_instructions: null,
					translations: null
				};
			});
		verifier(
			`Section « ${s.title} », exercices`,
			lignes.length,
			await supabase
				.from('worksheet_exercises')
				.insert(lignes as never)
				.select('id')
		);
	}
	return id;
}

/** Relit ce qui a été écrit : lignes des fiches, niveau calculé, thèmes et tag */
async function relire(
	supabase: SB,
	chapitre: Chapitre,
	resolus: Map<string, Resolu>,
	crees: Map<string, Cree>,
	fiches: string[]
): Promise<void> {
	for (const [i, f] of chapitre.fiches.entries()) {
		const lignes = lues(
			'des lignes de fiche',
			await supabase
				.from('worksheet_exercises')
				.select('exercise_id, section_id')
				.eq('worksheet_id', fiches[i])
		);
		const attendus = f.exercices.map((e) => crees.get(e.cle)?.id ?? '');
		if (
			!memeEnsemble(
				lignes.map((l) => l.exercise_id),
				attendus
			) ||
			lignes.some((l) => !l.section_id)
		)
			throw new Error(`« ${f.titre} » : ${lignes.length}/${attendus.length} exercices en section`);
	}
	const niveaux = lues(
		'des niveaux calculés',
		await supabase
			.from('exercise_levels')
			.select('exercise_id, computed_grades, extra_grades, off_programme')
			.in(
				'exercise_id',
				[...crees.values()].map((c) => c.id)
			)
	);
	for (const e of exercicesDe(chapitre)) {
		const id = crees.get(e.cle)?.id ?? '';
		const n = niveaux.find((x) => x.exercise_id === id);
		const hors = 'note' in e.placement;
		const voulu = hors ? [chapitre.grade] : (resolus.get(e.cle)?.niveaux ?? []);
		const lu = (hors ? n?.extra_grades : n?.computed_grades) ?? [];
		if (!n || n.off_programme !== hors || !memeEnsemble(lu, voulu))
			throw new Error(`${e.cle} : niveau « ${lu} » lu, « ${voulu} » attendu`);
		if (!memeEnsemble(await listExerciseThemeIds(supabase, id), resolus.get(e.cle)?.themes ?? []))
			throw new Error(`${e.cle} : thèmes absents ou en trop`);
		if (!(await fetchResourceTagNames(supabase, 'exercise', id)).includes(TAG))
			throw new Error(`${e.cle} : tag absent`);
	}
	console.log(`  ✓ relu : ${crees.size} exercices, niveaux, thèmes et tags conformes`);
}

/** Défait tout ce que le script a écrit ; rend ce qui n'a pas pu l'être */
async function defaire(
	supabase: SB,
	traces: Traces,
	auteur: Auteur,
	chapitre: Chapitre
): Promise<string[]> {
	const restes: string[] = [];
	// Une étape qui lève (réseau coupé) ne doit ni arrêter les suivantes ni cacher l'erreur d'origine
	const etape = async (nom: string, ids: string[], faire: () => Promise<string[]>) => {
		if (!ids.length) return;
		try {
			restes.push(...(await faire()));
		} catch (err) {
			restes.push(`${nom} ${ids.join(' ')} (${err instanceof Error ? err.message : String(err)})`);
		}
	};
	/** Compte ce qui reste, pas ce qui part : la fiche a pu ne jamais être créée */
	const retirer = (table: 'worksheets' | 'exercises', nom: string, ids: string[]) =>
		etape(nom, ids, async () => {
			const { error } = await supabase.from(table).delete().in('id', ids);
			if (error) throw new Error(error.message);
			const la = lues(
				`de contrôle (${nom})`,
				await supabase.from(table).select('id').in('id', ids)
			);
			return la.map((l) => `${nom} ${l.id}`);
		});
	await retirer('worksheets', 'fiche', traces.fiches);
	// Le seul lien ajouté, jamais les autres tags de l'exercice
	for (const m of traces.marques)
		await etape('mention « grand classique » de', [m.exercice], async () => {
			const { error } = await supabase
				.from('resource_tags')
				.delete()
				.eq('resource_kind', 'exercise')
				.eq('resource_id', m.exercice)
				.eq('tag_id', m.tag);
			if (error) throw new Error(error.message);
			return [];
		});
	// Les tags n'ont pas de clé étrangère vers l'exercice : sa suppression les laisserait
	await etape('tags des exercices', traces.exercices, async () => {
		const { error } = await supabase
			.from('resource_tags')
			.delete()
			.eq('resource_kind', 'exercise')
			.in('resource_id', traces.exercices);
		if (error) throw new Error(error.message);
		return [];
	});
	await retirer('exercises', 'exercice', traces.exercices);
	// `createExercise` qui échoue après son insertion peut laisser l'exercice sans rendre son id
	const titres = exercicesDe(chapitre).map((e) => e.titre);
	await etape('exercices à rechercher', titres, async () =>
		lues(
			'des exercices restés',
			await supabase
				.from('exercises')
				.select('id')
				.eq('topic', chapitre.topic)
				.eq('created_by', auteur.id)
				.in('title', titres)
		)
			.filter((e) => !traces.exercices.includes(e.id))
			.map((e) => `exercice resté en base ${e.id}`)
	);
	return restes;
}

// --- Programme ----------------------------------------------------------------

function connecter(): SB {
	config({ path: ESSAI_LOCAL ? '.env.local' : '.env', override: true, quiet: true });
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle) throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants');
	const hote = new URL(url).hostname;
	if (ESSAI_LOCAL ? hote !== '127.0.0.1' : !hote.startsWith(PROJET_PROD))
		throw new Error(`Base inattendue : ${url}`);
	console.log(
		`${PUBLIER ? '✍️  ÉCRITURE' : ESSAI_LOCAL ? '🧪 ESSAI LOCAL' : '🔍 SIMULATION'} — ${url}\n`
	);
	return createClient<Database>(url, cle, { auth: { persistSession: false } });
}

function afficher(chapitre: Chapitre, resolus: Map<string, Resolu>): void {
	for (const f of chapitre.fiches) {
		console.log(`  « ${f.titre} »  [${f.titreEn}]`);
		for (const s of f.sections) {
			console.log(`    ${s.title}  [${s.en}]`);
			for (const e of f.exercices.filter((x) => x.section === s.id)) {
				const variantes = e.variations.map((v) => v.label).join(', ');
				const place =
					'points' in e.placement
						? `${resolus.get(e.cle)?.niveaux.join(' ')} : ${e.placement.points.join(' ')}`
						: 'HORS PROGRAMME';
				console.log(`      ${e.cle} ${e.titre} (${variantes}) → ${place} · ${e.themes.join(', ')}`);
			}
		}
	}
	for (const e of chapitre.deja_en_base) console.log(`  tag « ${TAG} » : ${e.titre}`);
}

async function main(): Promise<void> {
	const dossiers = args.filter((a) => !a.startsWith('--'));
	const inconnue = args.find(
		(a) => a.startsWith('--') && !['--essai-local', '--publier'].includes(a)
	);
	if (dossiers.length !== 1 || inconnue || (ESSAI_LOCAL && PUBLIER)) throw new Error(USAGE);
	const chapitre = chargerChapitre(resolve(dossiers[0]));
	const supabase = connecter();

	const resolus = await resoudre(supabase, chapitre);
	validerSchemas(chapitre, resolus);
	await verifierTitres(supabase, chapitre);
	afficher(chapitre, resolus);
	await refuserDoublons(supabase, chapitre);
	// En local, les exercices de David n'existent pas toujours : leur tag ne s'y essaie pas
	if (!ESSAI_LOCAL) await verifierDejaEnBase(supabase, chapitre);
	console.log(
		`\n  ✓ ${exercicesDe(chapitre).length} exercices valides, rangement et titres vérifiés`
	);
	if (!PUBLIER && !ESSAI_LOCAL) {
		console.log('\nSimulation terminée, rien n’a été écrit.');
		return;
	}

	const auteur = await lireAuteur(supabase);
	// Essai local : les exercices de `deja_en_base` n'y sont pas toujours, deux autres les remplacent
	const temoins = ESSAI_LOCAL
		? lues(
				'des exercices témoins',
				await supabase.from('exercises').select('id').order('id').limit(2)
			).map((e) => e.id)
		: [];
	const tagsDesTemoins = async () =>
		JSON.stringify(
			await Promise.all(
				temoins.map(async (id) =>
					(await fetchResourceTagNames(supabase, 'exercise', id)).toSorted()
				)
			)
		);
	const avant = await tagsDesTemoins();
	const traces: Traces = { exercices: [], fiches: [], marques: [] };
	const bilanDuRetrait = async () => {
		const restes = await defaire(supabase, traces, auteur, chapitre);
		return restes.length
			? `⚠️ NON défait, à supprimer à la main : ${restes.join(', ')}`
			: 'tout a été défait';
	};
	try {
		const crees = new Map<string, Cree>();
		for (const e of exercicesDe(chapitre)) {
			const resolu = resolus.get(e.cle);
			if (!resolu) throw new Error(`${e.cle} : rangement introuvable`);
			crees.set(e.cle, await creerExercice(supabase, auteur, chapitre, e, resolu, traces));
		}
		const fiches: string[] = [];
		for (const f of chapitre.fiches)
			fiches.push(await creerFiche(supabase, auteur, chapitre, f, crees, traces));
		await relire(supabase, chapitre, resolus, crees, fiches);
		// En dernier : seul contenu déjà en base que le script touche
		const aMarquer = PUBLIER ? chapitre.deja_en_base.map((e) => e.id) : temoins;
		for (const id of aMarquer) await ajouterTag(supabase, id, traces);
		if (PUBLIER) {
			for (const [i, f] of chapitre.fiches.entries())
				console.log(`\n✅ Fiche « ${f.titre} » (brouillon) : ${fiches[i]}`);
			return;
		}
	} catch (err) {
		throw new Error(
			`${err instanceof Error ? err.message : String(err)} — ${await bilanDuRetrait()}`
		);
	}
	const bilan = await bilanDuRetrait();
	if (bilan.startsWith('⚠️')) throw new Error(`essai local réussi — ${bilan}`);
	if ((await tagsDesTemoins()) !== avant)
		throw new Error(`essai local : tags des témoins changés (${temoins.join(', ')})`);
	console.log(
		`  ✓ mention posée puis retirée : ${traces.marques.length}/${temoins.length} témoins`
	);
	console.log(`\n✅ essai local réussi — ${bilan}`);
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
