#!/usr/bin/env tsx

/**
 * Grands classiques de « Suites », 1re spécialité (chantier aller-plus-loin, 2026-12-24)
 * =====================================================================================
 *
 *  - 10 exercices neufs dans une section « Grands classiques » ajoutée à la fiche existante
 *    « Suites · Applications » (`2d043bf5`, brouillon) ;
 *  - une fiche neuve « Suites · Pour aller plus loin » (catégorie `going_further`, brouillon) :
 *    « Vers la Terminale » (4), « Au-delà du programme » (3) ;
 *  - le tag « grand classique » sur ces 17 exercices et sur « La légende de l'échiquier ».
 *
 * « Vers la Terminale » : points de Terminale, le niveau se calcule tout seul. « Au-delà du
 * programme » : case « Hors programme », niveau 1re spé choisi à la main, note du prof, aucun point
 * (la base refuse les deux ensemble).
 *
 * Sources : `data/fiches/suites-classiques-1spe/{applications,plus-loin}/`. Placement (nœuds, points)
 * dans `PLACEMENT` ci-dessous. La règle « un point est posé sur un nœud de l'exercice ou sur sa
 * notion » est vérifiée dès la simulation.
 *
 * Tout est validé avant la première écriture ; en cas d'échec, tout ce qui a été écrit est défait et
 * ce qui n'a pas pu l'être est nommé.
 *
 * Usage :
 *   pnpm tsx scripts/create-suites-classiques-1spe.ts                 # simulation (prod, lecture)
 *   pnpm tsx scripts/create-suites-classiques-1spe.ts --essai-local   # écrit en base LOCALE, puis défait
 *   pnpm tsx scripts/create-suites-classiques-1spe.ts --publier       # écrit en prod (David)
 */

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { z } from 'zod';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	validateCreateWorksheet,
	validateCreateWorksheetSection
} from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import { fetchResourceTagNames } from '#lib/server/resource-tags.ts';
import {
	applyClassification,
	prepareClassification
} from '#lib/server/worksheets/worksheet-classification.ts';
import type { Database } from '#lib/types/database.ts';

const ESSAI_LOCAL = process.argv.includes('--essai-local');
const PUBLIER = process.argv.includes('--publier');
if (ESSAI_LOCAL && PUBLIER) throw new Error('--essai-local ou --publier, pas les deux');
config({ path: ESSAI_LOCAL ? '.env.local' : '.env' });

type SB = SupabaseClient<Database>;

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const ECOLE = '05668b78-e4d2-4d85-85b6-183e75d24204';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const FICHE_APPLICATIONS = '2d043bf5-c148-4532-87b8-92ab1814b5bb';
const TITRE_APPLICATIONS = 'Suites · Applications';
const TITRE_PLUS_LOIN = 'Suites · Pour aller plus loin';
const ECHIQUIER = { prefixe: 'dceb1b40', titre: "La légende de l'échiquier" };
const TOPIC = 'Suites';
const TAG = 'grand classique';
const RACINE = join(import.meta.dirname, '..', 'data', 'fiches', 'suites-classiques-1spe');
const ESSAI_REUSSI = 'essai local réussi';

/** Nœuds de l'arbre, sous la branche « Suites » : id, nom attendu */
const NOEUDS = {
	generalites: ['4c4951c2-b67d-433e-980e-cba64674d5df', 'Généralités sur les suites'],
	recurrence: ['449e0fb8-72d2-4db3-a686-341c2282e011', 'explicite ou par récurrence'],
	sommes: ['079e789c-e1a3-4431-bd59-90452a11c739', 'sommes de termes'],
	arithmetiques: ['7ed1251c-fd0a-4319-8715-aeac8e2dee22', 'Suites arithmétiques'],
	ariSomme: ['3890b49e-ea75-49dd-8ecf-8a82671a79f1', 'somme des termes'],
	geometriques: ['c90700c5-6111-437b-b66f-fdc76f3b1720', 'Suites géométriques'],
	geoTerme: ['c89e6615-e4f2-447e-baba-ac49c14dee5a', 'terme général'],
	geoSomme: ['2adca282-538d-4779-81aa-84b368d1765f', 'somme des termes'],
	modeles: ['2e8fffa8-99c2-4048-a96a-a3311925645f', "Modèles d'évolution"],
	limite: ['2ba0557b-7f27-484b-b83a-d1a9f5152000', 'définition'],
	comparaison: ['ba3205ae-97dc-4c6c-abef-189e283a124a', 'comparaison et encadrement'],
	monotone: ['d86c81aa-42e8-40a7-9e89-1de80aff78a9', 'convergence monotone'],
	raisonnement: ['008029cb-f064-42a3-b10e-6d3f9f05f000', "structure d'une récurrence"],
	pointFixe: ['ea5971b4-0faa-43ba-9275-762abc484fc8', 'point fixe'],
	ordre2: ['10d66144-db57-4b7b-a42b-42bded4cc40f', "récurrence linéaire d'ordre 2"]
} as const;
type CleNoeud = keyof typeof NOEUDS;

const NOTIONS_FICHE = [
	NOEUDS.generalites[0],
	NOEUDS.arithmetiques[0],
	NOEUDS.geometriques[0]
] as string[];

/** Nœuds (le premier est le principal), puis points du programme OU note du prof (hors programme) */
type Placement = { noeuds: CleNoeud[] } & ({ points: string[] } | { note: string });
const PLACEMENT: Record<string, Placement> = {
	C01: {
		noeuds: ['geoSomme', 'geoTerme', 'recurrence', 'limite'],
		points: ['1SPE-227', '1SPE-225', '1SPE-376', '1SPE-231']
	},
	C02: { noeuds: ['recurrence', 'geoTerme'], points: ['1SPE-240', '1SPE-376', '1SPE-225'] },
	C03: { noeuds: ['recurrence', 'limite'], points: ['1SPE-239', '1SPE-377', '1SPE-231'] },
	C04: { noeuds: ['recurrence', 'limite'], points: ['1SPE-239', '1SPE-378', '1SPE-220'] },
	C05: { noeuds: ['sommes'], points: ['1SPE-241', '1SPE-381'] },
	C06: { noeuds: ['modeles', 'geoTerme'], points: ['1SPE-242', '1SPE-225'] },
	C07: { noeuds: ['geoSomme', 'limite'], points: ['1SPE-227', '1SPE-220'] },
	C08: {
		noeuds: ['geoTerme', 'geoSomme', 'recurrence'],
		points: ['1SPE-225', '1SPE-227', '1SPE-376']
	},
	C09: { noeuds: ['geoSomme', 'recurrence'], points: ['1SPE-227', '1SPE-376'] },
	C10: { noeuds: ['recurrence', 'ariSomme'], points: ['1SPE-376', '1SPE-234'] },
	P01: { noeuds: ['raisonnement'], points: ['TSPE-304', 'TSPE-386'] },
	P02: { noeuds: ['pointFixe', 'monotone'], points: ['TSPE-571', 'TSPE-384'] },
	P03: { noeuds: ['comparaison'], points: ['TSPE-390'] },
	P04: { noeuds: ['monotone'], points: ['TSPE-394', 'TSPE-393'] },
	P05: {
		noeuds: ['ordre2'],
		note: 'Formule de Binet : hors programme en 1re. En Terminale spé, les récurrences linéaires d’ordre 2 sont un approfondissement possible.'
	},
	P06: {
		noeuds: ['ordre2'],
		note: 'Équation caractéristique : hors programme en 1re. En Terminale spé, « exemples » en approfondissement possible seulement.'
	},
	P07: {
		noeuds: ['pointFixe'],
		note: 'Suites homographiques : hors programme du lycée, classique des anciens sujets de bac avec suite auxiliaire donnée.'
	}
};

const DESCRIPTION =
	'Des exercices pour les curieux : ils dépassent le programme de l’année. Chaque outil nouveau est expliqué dans l’énoncé.';
const DESCRIPTION_EN =
	'Exercises for curious minds: they go beyond this year’s syllabus. Each new tool is explained in the question.';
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
};

const planSchema = z.object({
	fiche_en: z.string().min(1).max(200),
	sections: z
		.array(
			z.object({
				id: z.string().min(1).max(40),
				title: z.string().min(1).max(200),
				position: z.number().int().min(1).max(50),
				en: z.string().min(1).max(200)
			})
		)
		.min(1)
		.max(10),
	exercises: z
		.array(
			z.object({
				key: z.string().min(1).max(40),
				section: z.string().min(1).max(40),
				title: z.string().min(1).max(200),
				category: z.enum(['application', 'recherche'])
			})
		)
		.min(1)
		.max(50)
});
type Plan = z.infer<typeof planSchema>;
type Exo = Plan['exercises'][number] & { donnees: Record<string, unknown>; placement: Placement };

// ============================================================================
// LECTURE DES SOURCES
// ============================================================================

function lire(chemin: string): string {
	if (!existsSync(chemin)) throw new Error(`Fichier manquant : ${chemin}`);
	const texte = readFileSync(chemin, 'utf8').trim();
	if (!texte) throw new Error(`Fichier vide : ${chemin}`);
	return texte;
}

function variation(base: string, fichier: string, label: string) {
	return {
		label,
		statement_md: lire(join(base, 'md', fichier)),
		solution_md: lire(join(base, 'sol', fichier)),
		hints: [],
		translations: {
			en: {
				statement_md: lire(join(base, 'en', fichier)),
				solution_md: lire(join(base, 'sol-en', fichier))
			}
		}
	};
}

/** `generic.txt` : « CLÉ: A,B » → lettres déclarées comme fonctions */
function lettresDeclarees(base: string, cles: Set<string>): Map<string, string[]> {
	const lettres = new Map<string, string[]>();
	const fichier = join(base, 'generic.txt');
	if (!existsSync(fichier)) return lettres;
	for (const ligne of readFileSync(fichier, 'utf8').split('\n')) {
		const [cle, liste] = ligne.split(':').map((m) => m.trim());
		if (!cle || !liste) continue;
		if (!cles.has(cle)) throw new Error(`generic.txt : clé « ${cle} » absente du plan`);
		lettres.set(
			cle,
			liste
				.split(',')
				.map((l) => l.trim())
				.filter(Boolean)
		);
	}
	return lettres;
}

function niveaux(p: Placement): { grades: string[]; extra: string[]; hors: boolean } {
	if ('note' in p) return { grades: ['1_SPE'], extra: ['1_SPE'], hors: true };
	const terminale = p.points.some((code) => code.startsWith('TSPE-'));
	return { grades: [terminale ? 'T_SPE' : '1_SPE'], extra: [], hors: false };
}

function lireDossier(dossier: string): { plan: Plan; exos: Exo[] } {
	const base = join(RACINE, dossier);
	const lu = planSchema.safeParse(JSON.parse(lire(join(base, 'plan.json'))));
	if (!lu.success) {
		const i = lu.error.issues[0];
		throw new Error(`${dossier}/plan.json : ${i.path.join('.')} ${i.message}`);
	}
	const plan = lu.data;
	const cles = new Set(plan.exercises.map((e) => e.key));
	if (cles.size !== plan.exercises.length) throw new Error(`${dossier} : deux clés identiques`);
	const lettres = lettresDeclarees(base, cles);
	const exos = plan.exercises.map((e): Exo => {
		const placement = PLACEMENT[e.key];
		if (!placement) throw new Error(`${e.key} : aucun placement prévu`);
		if (!plan.sections.some((s) => s.id === e.section))
			throw new Error(`${e.key} : section « ${e.section} » absente du plan`);
		const { grades, extra, hors } = niveaux(placement);
		const variations = [variation(base, `${e.key}-guided.md`, 'guided')];
		if (existsSync(join(base, 'md', `${e.key}-autonomous.md`)))
			variations.push(variation(base, `${e.key}-autonomous.md`, 'autonomous'));
		const donnees = {
			title: e.title,
			topic: TOPIC,
			category: e.category,
			grades,
			extra_grades: extra,
			off_programme: hors,
			off_programme_note: 'note' in placement ? placement.note : null,
			tags: [TAG],
			is_public: false,
			variations,
			generic_functions: lettres.get(e.key) ?? null
		};
		const v = createExerciseSchema.safeParse(donnees);
		if (!v.success) {
			const i = v.error.issues[0];
			throw new Error(`${e.key} « ${e.title} » : Zod refuse — ${i.path.join('.')} ${i.message}`);
		}
		return { ...e, donnees, placement };
	});
	return { plan, exos };
}

// ============================================================================
// VÉRIFICATIONS EN BASE (lecture)
// ============================================================================

/** Vérifie nœuds et points, et la règle du déclencheur ; rend code du point → id */
async function verifierPlacement(supabase: SB, exos: Exo[]): Promise<Map<string, string>> {
	const { data: noeuds, error: en } = await supabase
		.from('classification_nodes')
		.select('id, name, kind, parent_id')
		.in(
			'id',
			Object.values(NOEUDS).map(([id]) => id)
		)
		.is('archived_at', null);
	if (en) throw new Error(`Lecture de l'arbre impossible : ${en.message}`);
	const parId = new Map(noeuds.map((n) => [n.id, n]));
	for (const [id, nom] of Object.values(NOEUDS))
		if (parId.get(id)?.name !== nom)
			throw new Error(`Nœud ${id} : « ${nom} » attendu, « ${parId.get(id)?.name ?? 'absent'} » lu`);

	const codes = [
		...new Set(exos.flatMap((e) => ('points' in e.placement ? e.placement.points : [])))
	];
	const { data: points, error: ep } = await supabase
		.from('curriculum_points')
		.select('id, code, node_id')
		.in('code', codes)
		.is('archived_at', null);
	if (ep) throw new Error(`Lecture des points impossible : ${ep.message}`);
	for (const code of codes)
		if (points.filter((p) => p.code === code).length !== 1)
			throw new Error(`Point ${code} : introuvable, archivé ou en double`);
	for (const e of exos) {
		if (!('points' in e.placement)) continue;
		const permis = new Set(
			e.placement.noeuds.flatMap((cle) => {
				const n = parId.get(NOEUDS[cle][0]);
				return n?.kind === 'subnotion' ? [n.id, n.parent_id] : [n?.id];
			})
		);
		for (const code of e.placement.points)
			if (!permis.has(points.find((p) => p.code === code)?.node_id ?? undefined))
				throw new Error(`${e.key} : le point ${code} n'est sur aucun de ses nœuds`);
	}
	return new Map(points.map((p) => [p.code ?? '', p.id]));
}

type Cible = { id: string; versionId: string; position: number };

/** La fiche Applications : brouillon, jamais donnée, sans section « Grands classiques » */
async function lireFicheApplications(supabase: SB, id: string, titres: string[]): Promise<Cible> {
	const { data: fiche, error } = await supabase
		.from('worksheets')
		.select(
			'id, title, status, worksheet_versions!worksheet_versions_worksheet_id_fkey(id, number), worksheet_sections!worksheet_sections_worksheet_id_fkey(title, position, worksheet_version_id)'
		)
		.eq('id', id)
		.maybeSingle();
	if (error || !fiche)
		throw new Error(`Fiche Applications illisible : ${error?.message ?? 'absente'}`);
	if (fiche.title !== TITRE_APPLICATIONS || fiche.status !== 'draft')
		throw new Error(`Fiche Applications inattendue : « ${fiche.title} », ${fiche.status}`);
	const { count, error: ec } = await supabase
		.from('worksheet_assignments')
		.select('id', { count: 'exact', head: true })
		.eq('worksheet_id', id);
	if (ec || count !== 0)
		throw new Error(`Fiche Applications déjà donnée (${count ?? '?'}) : ne pas la modifier`);
	const derniere = fiche.worksheet_versions.toSorted((a, b) => b.number - a.number)[0];
	if (!derniere) throw new Error('Fiche Applications sans version');
	const sections = fiche.worksheet_sections.filter((s) => s.worksheet_version_id === derniere.id);
	const doublon = sections.find((s) => titres.includes(s.title));
	if (doublon) throw new Error(`Section « ${doublon.title} » déjà présente`);
	return {
		id,
		versionId: derniere.id,
		position: Math.max(0, ...sections.map((s) => s.position)) + 1
	};
}

async function refuserDoublons(supabase: SB, exos: Exo[]): Promise<void> {
	const titres = exos.map((e) => e.title);
	if (new Set(titres).size !== titres.length) throw new Error('Deux exercices de même titre');
	const { data: deja, error } = await supabase
		.from('exercises')
		.select('title')
		.eq('topic', TOPIC)
		.in('title', titres);
	if (error) throw new Error(`Lecture des exercices impossible : ${error.message}`);
	if (deja.length) throw new Error(`Déjà présents : ${deja.map((e) => e.title).join(', ')}`);
	const { data: fiches, error: ef } = await supabase
		.from('worksheets')
		.select('id')
		.eq('title', TITRE_PLUS_LOIN);
	if (ef) throw new Error(`Lecture des fiches impossible : ${ef.message}`);
	if (fiches.length) throw new Error(`Fiche « ${TITRE_PLUS_LOIN} » déjà présente`);
}

async function lireEchiquier(supabase: SB): Promise<string> {
	const { data, error } = await supabase
		.from('exercises')
		.select('id')
		.eq('topic', TOPIC)
		.eq('title', ECHIQUIER.titre);
	if (error || data.length !== 1 || !data[0].id.startsWith(ECHIQUIER.prefixe))
		throw new Error(`« ${ECHIQUIER.titre} » introuvable : ${error?.message ?? data?.length}`);
	return data[0].id;
}

// ============================================================================
// ÉCRITURE
// ============================================================================

type Auteur = { id: string; ecole: string };
type Traces = { exercices: string[]; fiches: string[]; sections: string[] };

/** Une écriture qui ne rend pas toutes ses lignes est un échec (la RLS échoue en silence) */
function verifier(
	quoi: string,
	attendu: number,
	r: { data: unknown[] | null; error: { message: string } | null }
): void {
	if (r.error || r.data?.length !== attendu)
		throw new Error(`${quoi} : ${r.error?.message ?? `${r.data?.length ?? 0}/${attendu} lignes`}`);
}

/**
 * Ajoute le tag à un exercice déjà en base, sans toucher aux autres. Pas `syncResourceTags` : il
 * efface tous les liens avant de réécrire, et ne réécrit rien si la résolution des noms échoue.
 */
async function ajouterTag(supabase: SB, id: string): Promise<void> {
	const avant = await fetchResourceTagNames(supabase, 'exercise', id);
	if (avant.includes(TAG)) return;
	const { data: tags, error } = await supabase.rpc('resolve_tag_ids', { p_names: [TAG] });
	if (error || tags.length !== 1)
		throw new Error(`Tag « ${TAG} » introuvable : ${error?.message ?? tags?.length}`);
	verifier(
		`tag de ${id}`,
		1,
		await supabase
			.from('resource_tags')
			.insert({ resource_kind: 'exercise', resource_id: id, tag_id: tags[0].id })
			.select('tag_id')
	);
}

async function creerExercices(
	supabase: SB,
	auteur: Auteur,
	exos: Exo[],
	points: Map<string, string>,
	traces: Traces
): Promise<Map<string, { id: string; version: string }>> {
	const crees = new Map<string, { id: string; version: string }>();
	for (const e of exos) {
		const { data, error } = await createExercise(supabase, e.donnees as never, auteur.id);
		if (error || !data)
			throw new Error(`« ${e.title} » refusé : ${error?.message ?? 'aucune ligne'}`);
		traces.exercices.push(data.id);
		const version = await latestVersionId(supabase, data.id);
		if (!version) throw new Error(`« ${e.title} » : version 1 introuvable`);
		crees.set(e.key, { id: data.id, version });

		verifier(
			`${e.key}, nœuds`,
			e.placement.noeuds.length,
			await supabase
				.from('exercise_classifications')
				.insert(
					e.placement.noeuds.map((cle, i) => ({
						exercise_id: data.id,
						node_id: NOEUDS[cle][0],
						is_primary: i === 0,
						position: i
					}))
				)
				.select('node_id')
		);
		if ('points' in e.placement)
			verifier(
				`${e.key}, points`,
				e.placement.points.length,
				await supabase
					.from('exercise_curriculum_points')
					.insert(
						e.placement.points.map((code) => ({
							exercise_id: data.id,
							point_id: points.get(code) ?? ''
						}))
					)
					.select('point_id')
			);
	}
	return crees;
}

async function creerFiche(
	supabase: SB,
	auteur: Auteur,
	titre: string,
	categorie: 'applications' | 'going_further',
	titreEn: string,
	traces: Traces
): Promise<string> {
	const { data: fiche, error } = await supabase
		.from('worksheets')
		.insert({
			title: titre,
			description: DESCRIPTION,
			type: 'worksheet',
			config: CONFIG_FICHE,
			translations: { en: { title: titreEn, description: DESCRIPTION_EN } },
			status: 'draft',
			version: 1,
			style_id: MODELE_FICHE_ELEVE,
			grades: ['1_SPE'],
			created_by: auteur.id,
			school_id: auteur.ecole
		})
		.select('id, type, category, custom_title')
		.single();
	if (error || !fiche) throw new Error(`Fiche « ${titre} » refusée : ${error?.message}`);
	traces.fiches.push(fiche.id);
	const plan = await prepareClassification(supabase, fiche, {
		category: categorie,
		custom_title: false,
		notions: NOTIONS_FICHE
	});
	if (!plan.ok) throw new Error(`Fiche « ${titre} » : classement refusé — ${plan.message}`);
	const apres = await applyClassification(supabase, fiche.id, plan, plan.update);
	if (apres.title !== titre || apres.category !== categorie)
		throw new Error(`Titre ou catégorie inattendus : « ${apres.title} », ${apres.category}`);
	return fiche.id;
}

/** Ajoute les sections du plan et leurs exercices, à partir de la position donnée */
async function remplirFiche(
	supabase: SB,
	cible: { id: string; versionId?: string; position: number },
	contenu: { plan: Plan; exos: Exo[] },
	crees: Map<string, { id: string; version: string }>,
	traces: Traces
): Promise<void> {
	const version = cible.versionId ? { worksheet_version_id: cible.versionId } : {};
	const sections = contenu.plan.sections.toSorted((a, b) => a.position - b.position);
	for (const [i, s] of sections.entries()) {
		const { data, error } = await supabase
			.from('worksheet_sections')
			// `line_id` et la version, à défaut, sont posés par le déclencheur `worksheet_line_default_version`
			.insert({
				worksheet_id: cible.id,
				...version,
				title: s.title,
				instructions: null,
				translations: { en: { title: s.en } },
				position: cible.position + i
			} as never)
			.select('id')
			.single();
		if (error || !data) throw new Error(`Section « ${s.title} » refusée : ${error?.message}`);
		traces.sections.push(data.id);
		const lignes = contenu.exos
			.filter((e) => e.section === s.id)
			.map((e, rang) => {
				const cree = crees.get(e.key);
				if (!cree) throw new Error(`${e.key} : identifiant introuvable`);
				return {
					worksheet_id: cible.id,
					exercise_id: cree.id,
					exercise_version_id: cree.version,
					section_id: data.id,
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
}

/** Relit ce qui a été écrit : lignes par fiche, niveau calculé, note et tag */
async function relire(supabase: SB, exos: Exo[], traces: Traces, attendu: Map<string, number>) {
	for (const [fiche, n] of attendu) {
		const { data, error } = await supabase
			.from('worksheet_exercises')
			.select('id')
			.eq('worksheet_id', fiche)
			.in('section_id', traces.sections);
		if (error || data.length !== n)
			throw new Error(`Fiche ${fiche} : ${data?.length}/${n} exercices`);
	}
	const { data: niveaux, error } = await supabase
		.from('exercise_levels')
		.select('exercise_id, computed_grades, extra_grades, off_programme')
		.in('exercise_id', traces.exercices);
	if (error) throw new Error(`Relecture des niveaux impossible : ${error.message}`);
	for (const [i, e] of exos.entries()) {
		const id = traces.exercices[i];
		const n = niveaux.find((x) => x.exercise_id === id);
		const hors = 'note' in e.placement;
		const lu = hors ? n?.extra_grades : n?.computed_grades;
		const voulu = String(e.donnees.grades);
		if (!n || n.off_programme !== hors || String(lu) !== voulu)
			throw new Error(`${e.key} : niveau « ${lu} » lu, « ${voulu} » attendu`);
		if (!(await fetchResourceTagNames(supabase, 'exercise', id)).includes(TAG))
			throw new Error(`${e.key} : tag absent`);
	}
	console.log(`  ✓ relu : ${exos.length} exercices, niveaux et tags conformes`);
}

/** Défait tout ce que le script a écrit ; rend ce qui n'a pas pu l'être */
async function defaire(
	supabase: SB,
	traces: Traces,
	auteur: Auteur,
	exos: Exo[]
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
	const retirer = (
		table: 'worksheets' | 'worksheet_sections' | 'exercises',
		nom: string,
		ids: string[]
	) =>
		etape(nom, ids, async () => {
			const { data, error } = await supabase.from(table).delete().in('id', ids).select('id');
			if (error) throw new Error(error.message);
			const faits = new Set(data.map((l) => l.id));
			return ids.filter((id) => !faits.has(id)).map((id) => `${nom} ${id}`);
		});
	// Lignes d'abord : retirer une section laisse ses exercices dans la fiche, sans section
	await etape('lignes des sections', traces.sections, async () => {
		const { error } = await supabase
			.from('worksheet_exercises')
			.delete()
			.in('section_id', traces.sections)
			.select('id');
		if (error) throw new Error(error.message);
		return [];
	});
	await retirer('worksheet_sections', 'section', traces.sections);
	await retirer('worksheets', 'fiche', traces.fiches);
	// Les tags n'ont pas de clé étrangère vers l'exercice : sa suppression les laisserait
	await etape('tags des exercices', traces.exercices, async () => {
		const { error } = await supabase
			.from('resource_tags')
			.delete()
			.eq('resource_kind', 'exercise')
			.in('resource_id', traces.exercices)
			.select('resource_id');
		if (error) throw new Error(error.message);
		return [];
	});
	await retirer('exercises', 'exercice', traces.exercices);
	// `createExercise` qui échoue après son insertion peut laisser l'exercice sans rendre son id
	const titres = exos.map((e) => e.title);
	await etape('exercices à rechercher', titres, async () => {
		const { data, error } = await supabase
			.from('exercises')
			.select('id')
			.eq('topic', TOPIC)
			.eq('created_by', auteur.id)
			.in('title', titres);
		if (error) throw new Error(error.message);
		return data
			.filter((e) => !traces.exercices.includes(e.id))
			.map((e) => `exercice resté en base ${e.id}`);
	});
	return restes;
}

// ============================================================================
// PROGRAMME
// ============================================================================

async function lireAuteur(supabase: SB): Promise<Auteur> {
	if (!ESSAI_LOCAL) return { id: DAVID, ecole: ECOLE };
	// Base locale : ses profs n'ont pas toujours d'école ; à défaut, la première école
	const { data: prof, error } = await supabase
		.from('profiles')
		.select('id, school_id')
		.in('role', ['teacher', 'admin'])
		.limit(1)
		.maybeSingle();
	if (error || !prof) throw new Error(`Aucun prof dans la base locale : ${error?.message ?? ''}`);
	if (prof.school_id) return { id: prof.id, ecole: prof.school_id };
	const { data: ecole, error: ee } = await supabase
		.from('schools')
		.select('id')
		.limit(1)
		.maybeSingle();
	if (ee || !ecole) throw new Error(`Aucune école dans la base locale : ${ee?.message ?? ''}`);
	return { id: prof.id, ecole: ecole.id };
}

async function main() {
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle) throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants');
	const hote = new URL(url).hostname;
	if (ESSAI_LOCAL ? hote !== '127.0.0.1' : !hote.startsWith(PROJET_PROD))
		throw new Error(`Base inattendue : ${url}`);
	const supabase: SB = createClient<Database>(url, cle);
	console.log(
		`${PUBLIER ? '✍️  ÉCRITURE' : ESSAI_LOCAL ? '🧪 ESSAI LOCAL' : '🔍 SIMULATION'} — ${url}\n`
	);

	// --- Tout vérifier avant d'écrire ----------------------------------------
	const applications = lireDossier('applications');
	const plusLoin = lireDossier('plus-loin');
	const tous = [...applications.exos, ...plusLoin.exos];
	const manquants = Object.keys(PLACEMENT).filter((k) => !tous.some((e) => e.key === k));
	if (manquants.length) throw new Error(`Exercices manquants : ${manquants.join(', ')}`);
	const vf = validateCreateWorksheet({
		title: TITRE_PLUS_LOIN,
		description: DESCRIPTION,
		translations: { en: { title: plusLoin.plan.fiche_en, description: DESCRIPTION_EN } },
		type: 'worksheet',
		config: CONFIG_FICHE,
		grades: ['1_SPE']
	});
	if (!vf.success) throw new Error(`Fiche refusée par Zod : ${vf.error.issues[0].message}`);
	for (const s of [...applications.plan.sections, ...plusLoin.plan.sections]) {
		const v = validateCreateWorksheetSection({
			title: s.title,
			position: s.position,
			translations: { en: { title: s.en } }
		});
		if (!v.success) throw new Error(`Section « ${s.title} » : ${v.error.issues[0].message}`);
	}
	const points = await verifierPlacement(supabase, tous);
	await refuserDoublons(supabase, tous);
	const titresSections = applications.plan.sections.map((s) => s.title);
	const cibleProd = ESSAI_LOCAL
		? null
		: await lireFicheApplications(supabase, FICHE_APPLICATIONS, titresSections);
	const echiquier = ESSAI_LOCAL ? null : await lireEchiquier(supabase);

	for (const [titre, c] of [
		[TITRE_APPLICATIONS, applications],
		[TITRE_PLUS_LOIN, plusLoin]
	] as const) {
		console.log(`  « ${titre} »`);
		for (const s of c.plan.sections) {
			console.log(`    ${s.title}  [${s.en}]`);
			for (const e of c.exos.filter((x) => x.section === s.id)) {
				const variantes = (e.donnees.variations as { label: string }[]).map((v) => v.label);
				const place = 'points' in e.placement ? e.placement.points.join(' ') : 'HORS PROGRAMME';
				console.log(`      ${e.key} ${e.title} (${variantes.join(', ')}) → ${place}`);
			}
		}
	}
	console.log(`\n  ✓ ${tous.length} exercices valides, nœuds, points et titres vérifiés`);
	if (!PUBLIER && !ESSAI_LOCAL) {
		console.log('\nSimulation terminée, rien n’a été écrit.');
		return;
	}

	// --- Écrire, en gardant trace pour tout défaire --------------------------
	const auteur = await lireAuteur(supabase);
	const traces: Traces = { exercices: [], fiches: [], sections: [] };
	try {
		const crees = await creerExercices(supabase, auteur, tous, points, traces);
		// En local, la fiche Applications de David n'existe pas : une fiche d'essai la remplace
		const cible = cibleProd ?? {
			id: await creerFiche(supabase, auteur, TITRE_APPLICATIONS, 'applications', 'Essai', traces),
			position: 1
		};
		await remplirFiche(supabase, cible, applications, crees, traces);
		const fiche = await creerFiche(
			supabase,
			auteur,
			TITRE_PLUS_LOIN,
			'going_further',
			plusLoin.plan.fiche_en,
			traces
		);
		await remplirFiche(supabase, { id: fiche, position: 1 }, plusLoin, crees, traces);
		await relire(
			supabase,
			tous,
			traces,
			new Map([
				[cible.id, applications.exos.length],
				[fiche, plusLoin.exos.length]
			])
		);
		if (ESSAI_LOCAL) throw new Error(ESSAI_REUSSI);
		// En dernier : seul contenu déjà en base que le script touche. Un échec défait tout le reste
		if (echiquier) {
			await ajouterTag(supabase, echiquier);
			console.log(`  ✓ « ${ECHIQUIER.titre} » : tag « ${TAG} »`);
		}
		console.log(
			`\n✅ Fiche « ${TITRE_PLUS_LOIN} » : ${fiche} ; « ${TITRE_APPLICATIONS} » complétée.`
		);
	} catch (err) {
		const restes = await defaire(supabase, traces, auteur, tous);
		const bilan = restes.length
			? `⚠️ NON défait, à supprimer à la main : ${restes.join(', ')}`
			: 'tout a été défait';
		throw new Error(`${err instanceof Error ? err.message : String(err)} — ${bilan}`);
	}
}

main().catch((e) => {
	const message = e instanceof Error ? e.message : String(e);
	if (ESSAI_LOCAL && message === `${ESSAI_REUSSI} — tout a été défait`) {
		console.log(`\n✅ ${message}`);
		return;
	}
	console.error(`\n⛔ ${message}`);
	process.exit(1);
});
