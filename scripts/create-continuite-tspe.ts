#!/usr/bin/env tsx

/**
 * Continuité, Terminale spécialité : 2 fiches neuves, brouillons (2026-12-02)
 * ===========================================================================
 *
 * Sur le modèle de create-fonctions-affines-2nde.ts (deux fiches lues depuis leur `plan.json`,
 * images envoyées au bucket `exercise-images`) et de create-evaluation-fonctions-affines-2nde.ts
 * (création par `createExercise`, lignes de fiche épinglées sur la dernière version) :
 *  - « Continuité · Entraînement technique » : exercices `automatisme`, variante `guided` ;
 *  - « Continuité · Applications » : exercices `application`, variantes `guided` et
 *    `autonomous` (quand le fichier `-autonomous.md` existe).
 * Aucun exercice existant n'est repris. Fiches en `draft`, créées par David, école de David.
 *
 * Classement des fiches (ADR 0041) : chaque fiche reçoit sa catégorie (`technical_practice` pour
 * la technique, `applications` pour les applications) et la notion « Continuité » de l'arbre
 * (id fixé ci-dessous, vérifié en base : kind `notion`). Après l'insertion, `prepareClassification`
 * puis `applyClassification` (RPC `save_worksheet_classification`, une transaction) écrivent
 * catégorie, notion et titre COMPOSÉ (`custom_title` false). Le titre rendu est relu et comparé
 * au titre composé calculé d'avance (`composedTitle`), affiché en simulation.
 *
 * Classement des exercices : le champ `subnotion` de chaque exercice du `plan.json`
 * (`continuite-point`, `valeurs-intermediaires`, `encadrement` ou null ; « lecture graphique »
 * est archivée depuis le 2026-10-10 : la base refuse d'y ranger un contenu)
 * est résolu en nœud : sous-notions de « Continuité » lues par leur `name`, null → la notion
 * « Continuité » elle-même. Chaque exercice reçoit une ligne `exercise_classifications`
 * (rangement principal, position 0). La FK `exercise_classifications.exercise_id` est
 * `on delete cascade` (migration 20261007120000_arbre_des_notions.sql) : supprimer les
 * exercices en cas d'échec emporte leurs rangements ; de même `worksheet_classifications`
 * pour les fiches.
 *
 * Contenu des exercices écrit dans leur version 1 (`createExercise`, ADR 0044) ; chaque ligne de
 * fiche pointe la dernière version (`latestVersionId`). La catégorie de chaque exercice vient du
 * champ `category` de son `plan.json`. Les images citées (`images/continuite-*.png`) sont
 * envoyées sous `<DAVID>/continuite-*.png`.
 *
 * Racine : `data/fiches/continuite-tspe/` (relative à la racine du dépôt, résolue depuis
 * l'emplacement du script), ou `--racine <dossier>` ; sous-dossiers `technique/` et
 * `applications/` (plan.json, md/, sol/, en/, sol-en/, generic.txt, images/).
 *
 * Garde-fous : base = prod ; tout validé (Zod) AVANT la moindre écriture ; dossier ou fichier
 * manquant → erreur nommant le fichier ; nœuds de l'arbre introuvables → arrêt (même en
 * simulation) ; toute image citée existe en local ; idempotent (titres d'exercices déjà présents
 * dans le thème, fiches de même titre, images déjà stockées → arrêt) ; chaque écriture doit
 * rendre ses lignes (`.select()`) ; en cas d'échec, exercices (rangements et versions en
 * cascade), fiches (sections, lignes et notions en cascade) et images envoyées sont supprimés,
 * et ce qui n'a pas pu l'être est nommé.
 *
 * Usage :
 *   pnpm tsx scripts/create-continuite-tspe.ts                      # simulation
 *   pnpm tsx scripts/create-continuite-tspe.ts --racine <dossier>   # autre racine
 *   pnpm tsx scripts/create-continuite-tspe.ts --publier            # écrit en prod
 */

import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { z } from 'zod';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	validateCreateWorksheet,
	validateCreateWorksheetExercise,
	validateCreateWorksheetSection
} from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import {
	applyClassification,
	prepareClassification
} from '#lib/server/worksheets/worksheet-classification.ts';
import { composedTitle, type WorksheetCategory } from '#lib/worksheets/worksheet-title.ts';
import type { Database } from '#lib/types/database.ts';

config({ path: '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const PUBLIER = process.argv.includes('--publier');
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const ECOLE = '05668b78-e4d2-4d85-85b6-183e75d24204';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const TOPIC = 'Continuité';
const GRADES = ['T_SPE'];
const NOEUD_CONTINUITE = '923c4069-8aaf-4b21-addf-74599b601bdc';
const BUCKET = 'exercise-images';
const PREFIXE_IMAGES = 'continuite-';

/** Racine par défaut : relative à la racine du dépôt, pas à l'emplacement des brouillons */
function racine(): string {
	const i = process.argv.indexOf('--racine');
	if (i !== -1) {
		const valeur = process.argv[i + 1];
		if (!valeur || valeur.startsWith('--')) throw new Error('--racine demande un dossier');
		return resolve(valeur);
	}
	return resolve(import.meta.dirname, '..', 'data', 'fiches', 'continuite-tspe');
}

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

const DESCRIPTION =
	'Rédiger les calculs et justifier les réponses sur une copie. Pour les lectures graphiques, expliquer ce que l’on lit.';
const DESCRIPTION_EN =
	'Show your working and justify your answers on paper. When reading a graph, explain what you read.';

type Categorie = 'automatisme' | 'application';
type FicheDef = {
	cle: 'technique' | 'applications';
	dossier: string;
	/** Catégorie des exercices de la fiche */
	category: Categorie;
	/** Catégorie de la fiche (ADR 0041) : elle compose son titre avec la notion */
	categorieFiche: WorksheetCategory;
};

const FICHES: FicheDef[] = [
	{
		cle: 'technique',
		dossier: 'technique',
		category: 'automatisme',
		categorieFiche: 'technical_practice'
	},
	{
		cle: 'applications',
		dossier: 'applications',
		category: 'application',
		categorieFiche: 'applications'
	}
];

/** Valeur de `subnotion` dans plan.json → `name` de la sous-notion de « Continuité » */
const SOUS_NOTIONS = {
	'continuite-point': 'continuité en un point',
	'valeurs-intermediaires': 'valeurs intermédiaires',
	encadrement: "encadrement d'une solution"
} as const;
type CleSousNotion = keyof typeof SOUS_NOTIONS;
const CLES_SOUS_NOTIONS = [
	'continuite-point',
	'valeurs-intermediaires',
	'encadrement'
] as const satisfies readonly CleSousNotion[];

const planSchema = z.object({
	fiche_en: z.string().min(1).max(200),
	sections: z
		.array(
			z.object({
				id: z.string().min(1).max(40),
				title: z.string().min(1).max(200),
				position: z.number().int().min(0).max(1000),
				en: z.string().min(1).max(200)
			})
		)
		.min(1)
		.max(50),
	exercises: z
		.array(
			z.object({
				key: z.string().min(1).max(40),
				section: z.string().min(1).max(40),
				title: z.string().min(1).max(200),
				en_title: z.string().min(1).max(200),
				category: z.enum(['automatisme', 'application']),
				subnotion: z.enum(CLES_SOUS_NOTIONS).nullable()
			})
		)
		.min(1)
		.max(200)
});

type Variation = {
	label: string;
	statement_md: string;
	solution_md: string;
	hints: [];
	translations: { en: { statement_md: string; solution_md: string } };
};
type Exo = {
	title: string;
	category: Categorie;
	subnotion: CleSousNotion | null;
	section: string;
	key: string;
	generic: string[];
	variations: Variation[];
};
type Plan = z.infer<typeof planSchema>;
type Image = { fichier: string; nom: string };
type Contenu = { def: FicheDef; plan: Plan; exos: Exo[]; base: string };

/** Lit un fichier texte ; un fichier absent est une erreur qui le nomme */
function lire(chemin: string): string {
	if (!existsSync(chemin)) throw new Error(`Fichier manquant : ${chemin}`);
	return readFileSync(chemin, 'utf8').trim();
}

function variation(base: string, fichier: string, label: string): Variation {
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

/** `generic.txt` (facultatif) : lignes « CLÉ: A,B » → lettres déclarées comme fonctions */
function lettresDeclarees(base: string): Map<string, string[]> {
	const fichier = join(base, 'generic.txt');
	const map = new Map<string, string[]>();
	if (!existsSync(fichier)) return map;
	for (const ligne of readFileSync(fichier, 'utf8').split('\n')) {
		const [cle, lettres] = ligne.split(':');
		if (!cle || !lettres) continue;
		map.set(
			cle.trim(),
			lettres
				.split(',')
				.map((l) => l.trim())
				.filter(Boolean)
		);
	}
	return map;
}

/** Lit un dossier de fiche : son plan et ses exercices (variante guidée, autonome si présente) */
function lireFiche(racineDossier: string, def: FicheDef): Contenu {
	const base = join(racineDossier, def.dossier);
	if (!existsSync(base) || !statSync(base).isDirectory())
		throw new Error(`Dossier manquant : ${base}`);
	const brut: unknown = JSON.parse(lire(join(base, 'plan.json')));
	const parse = planSchema.safeParse(brut);
	if (!parse.success) {
		const i = parse.error.issues[0];
		throw new Error(`${join(base, 'plan.json')} : ${i.path.join('.')} ${i.message}`);
	}
	const plan = parse.data;
	const sections = new Set(plan.sections.map((s) => s.id));
	if (sections.size !== plan.sections.length)
		throw new Error(`${def.cle} : deux sections portent le même id`);
	const lettres = lettresDeclarees(base);
	// Une clé de generic.txt absente du plan = lettres perdues sans alerte : refusé
	const clesDuPlan = new Set(plan.exercises.map((e) => e.key));
	for (const cle of lettres.keys())
		if (!clesDuPlan.has(cle))
			throw new Error(`${def.cle}/generic.txt : clé « ${cle} » absente du plan`);
	const exos: Exo[] = plan.exercises.map((e) => {
		if (e.category !== def.category)
			throw new Error(
				`${def.cle}/${e.key} : catégorie « ${e.category} », attendu « ${def.category} »`
			);
		if (!sections.has(e.section))
			throw new Error(`${def.cle}/${e.key} : section « ${e.section} » absente du plan`);
		const variations = [variation(base, `${e.key}-guided.md`, 'guided')];
		if (existsSync(join(base, 'md', `${e.key}-autonomous.md`)))
			variations.push(variation(base, `${e.key}-autonomous.md`, 'autonomous'));
		return {
			title: e.title,
			key: e.key,
			generic: lettres.get(e.key) ?? [],
			category: e.category,
			subnotion: e.subnotion,
			section: e.section,
			variations
		};
	});
	const cles = exos.map((e) => e.key);
	if (new Set(cles).size !== cles.length)
		throw new Error(`${def.cle} : deux exercices ont la même clé`);
	return { def, plan, exos, base };
}

/** Ce que `createExercise` reçoit : le contenu part dans la version 1 (ADR 0044) */
function donneesExercice(e: Exo) {
	return {
		title: e.title,
		topic: TOPIC,
		category: e.category,
		grades: GRADES,
		is_public: false,
		variations: e.variations,
		generic_functions: e.generic.length > 0 ? e.generic : null
	};
}

async function main() {
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	if (!url.includes(PROJET_PROD))
		throw new Error(`Base inattendue : ${url} (attendu : ${PROJET_PROD})`);
	const supabase = createClient<Database>(url, cle);
	const dossierRacine = racine();
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}`);
	console.log(`Racine : ${dossierRacine}\n`);
	if (!existsSync(dossierRacine)) throw new Error(`Dossier manquant : ${dossierRacine}`);

	const contenus = FICHES.map((d) => lireFiche(dossierRacine, d));
	const tous = contenus.flatMap((c) => c.exos);

	// --- Phase 0 : nœuds de l'arbre (notion Continuité et ses sous-notions) ----
	const { data: notion, error: en } = await supabase
		.from('classification_nodes')
		.select('id, name, kind')
		.eq('id', NOEUD_CONTINUITE)
		.is('archived_at', null);
	if (en) throw new Error(`Lecture de l'arbre impossible : ${en.message}`);
	if (notion?.length !== 1 || notion[0].kind !== 'notion')
		throw new Error(`Nœud ${NOEUD_CONTINUITE} introuvable, archivé, ou ce n'est pas une notion`);
	const nomNotion = notion[0].name;
	const { data: enfants, error: ee } = await supabase
		.from('classification_nodes')
		.select('id, name, kind')
		.eq('parent_id', NOEUD_CONTINUITE)
		.eq('kind', 'subnotion')
		// Un nœud archivé refuse tout rangement : il est arrêté dès la simulation
		.is('archived_at', null);
	if (ee) throw new Error(`Lecture des sous-notions impossible : ${ee.message}`);
	const noeudsSousNotions = new Map<CleSousNotion, string>();
	for (const cleSn of CLES_SOUS_NOTIONS) {
		const voulu = SOUS_NOTIONS[cleSn].trim().toLowerCase();
		const trouves = (enfants ?? []).filter((n) => n.name.trim().toLowerCase() === voulu);
		if (trouves.length !== 1)
			throw new Error(
				`Sous-notion « ${SOUS_NOTIONS[cleSn]} » de « ${nomNotion} » : ${trouves.length} trouvée(s)`
			);
		noeudsSousNotions.set(cleSn, trouves[0].id);
	}
	const noeudDe = (e: Exo): string =>
		e.subnotion === null ? NOEUD_CONTINUITE : (noeudsSousNotions.get(e.subnotion) ?? '');
	for (const e of tous)
		if (!noeudDe(e)) throw new Error(`« ${e.title} » : nœud de classement introuvable`);
	console.log(`  ✓ notion « ${nomNotion} » et ${noeudsSousNotions.size} sous-notions retrouvées`);

	// Titre composé de chaque fiche, calculé sans écrire (une seule notion : son nom, pas la branche)
	const titres = new Map(
		contenus.map((c) => [c.def.cle, composedTitle(c.def.categorieFiche, [{ name: nomNotion }])])
	);

	// --- Phase 1a : exercices neufs ------------------------------------------
	for (const e of tous) {
		const v = createExerciseSchema.safeParse(donneesExercice(e));
		if (!v.success)
			throw new Error(
				`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
			);
	}
	const titresExos = tous.map((e) => e.title);
	if (new Set(titresExos).size !== titresExos.length)
		throw new Error('Deux exercices portent le même titre');
	const { data: dejaLa, error: e0 } = await supabase
		.from('exercises')
		.select('title')
		.eq('topic', TOPIC)
		.in('title', titresExos);
	if (e0) throw new Error(`Lecture impossible : ${e0.message}`);
	if (dejaLa && dejaLa.length > 0)
		throw new Error(`Déjà présents : ${dejaLa.map((e) => e.title).join(', ')}`);
	console.log(`  ✓ ${tous.length} exercices neufs validés`);

	// --- Phase 1b : fiches et sections ---------------------------------------
	const titresFiches = [...titres.values()];
	if (new Set(titresFiches).size !== titresFiches.length)
		throw new Error('Deux fiches porteraient le même titre composé');
	const { data: fichesExistantes, error: e1 } = await supabase
		.from('worksheets')
		.select('id, title')
		.in('title', titresFiches);
	if (e1) throw new Error(`Lecture des fiches impossible : ${e1.message}`);
	if (fichesExistantes && fichesExistantes.length > 0)
		throw new Error(`Fiche déjà présente : ${fichesExistantes.map((f) => f.title).join(', ')}`);
	for (const c of contenus) {
		const titre = titres.get(c.def.cle) ?? '';
		const v = validateCreateWorksheet({
			title: titre,
			description: DESCRIPTION,
			translations: { en: { title: c.plan.fiche_en, description: DESCRIPTION_EN } },
			type: 'worksheet',
			config: CONFIG_FICHE,
			grades: GRADES
		});
		if (!v.success)
			throw new Error(`Fiche « ${titre} » : Zod refuse — ${v.error.issues[0].message}`);
	}
	for (const c of contenus)
		for (const s of c.plan.sections) {
			const v = validateCreateWorksheetSection({
				title: s.title,
				position: s.position,
				translations: { en: { title: s.en } }
			});
			if (!v.success)
				throw new Error(`Section « ${s.title} » : Zod refuse — ${v.error.issues[0].message}`);
		}
	console.log(
		`  ✓ ${FICHES.length} fiches et ${contenus.reduce((n, c) => n + c.plan.sections.length, 0)} sections validées`
	);

	// --- Phase 1c : images citées dans les textes ----------------------------
	// Chaque image citée existe en local (dossier images/ de sa fiche)
	const prefixeUrl = `${url}/storage/v1/object/public/${BUCKET}/${DAVID}/`;
	const images: Image[] = [];
	const imagesLocales = new Map<string, string[]>();
	for (const c of contenus) {
		const dossierImages = join(c.base, 'images');
		const locales = existsSync(dossierImages)
			? readdirSync(dossierImages).filter((f) => f.toLowerCase().endsWith('.png'))
			: [];
		imagesLocales.set(c.def.cle, locales);
		const cites = new Set<string>();
		for (const t of c.exos.flatMap((e) => e.variations).map((v) => JSON.stringify(v)))
			for (const m of t.matchAll(
				/storage\/v1\/object\/public\/exercise-images\/[0-9a-f-]+\/([\w.-]+)/g
			))
				cites.add(m[1]);
		for (const nom of cites) {
			const fichier = join(dossierImages, nom);
			if (!existsSync(fichier)) throw new Error(`Image citée absente en local : ${fichier}`);
			if (!nom.startsWith(PREFIXE_IMAGES))
				throw new Error(`Image « ${nom} » : préfixe ${PREFIXE_IMAGES} attendu`);
			if (!images.some((i) => i.nom === nom)) images.push({ nom, fichier });
		}
	}
	const { data: dejaStockees, error: es } = await supabase.storage
		.from(BUCKET)
		.list(DAVID, { search: PREFIXE_IMAGES, limit: 1000 });
	if (es) throw new Error(`Lecture du stockage impossible : ${es.message}`);
	const pris = images.filter((i) => dejaStockees?.some((o) => o.name === i.nom));
	if (pris.length > 0)
		throw new Error(`Images déjà stockées : ${pris.map((i) => i.nom).join(', ')}`);
	console.log(`  ✓ ${images.length} images citées, présentes en local, noms libres`);

	// --- Compte rendu de la simulation ---------------------------------------
	for (const c of contenus) {
		console.log(
			`\n  « ${titres.get(c.def.cle)} » [${c.plan.fiche_en}] — catégorie ${c.def.categorieFiche}, notion « ${nomNotion} » (titre composé par composedTitle) — ${c.plan.sections.length} sections, ${c.exos.length} exercices :`
		);
		for (const s of c.plan.sections) {
			console.log(`    ${s.position}. ${s.title}  [${s.en}]`);
			for (const e of c.exos.filter((x) => x.section === s.id)) {
				const longueurs = e.variations
					.map(
						(v) =>
							`${v.label} : FR ${v.statement_md.length}+${v.solution_md.length} / EN ${v.translations.en.statement_md.length}+${v.translations.en.solution_md.length}`
					)
					.join(' ; ');
				console.log(
					`       - ${e.key} « ${e.title} » (${e.variations.map((v) => v.label).join(', ')}) → ${e.subnotion === null ? nomNotion : SOUS_NOTIONS[e.subnotion]}${e.generic.length ? ` [fonctions : ${e.generic.join(',')}]` : ''}`
				);
				console.log(`           énoncé+corrigé, caractères — ${longueurs}`);
			}
		}
		const locales = imagesLocales.get(c.def.cle) ?? [];
		console.log(`    Images trouvées (${locales.length}) : ${locales.join(', ') || 'aucune'}`);
	}
	console.log(`\n  Images à envoyer (${images.length}) :`);
	for (const i of images) console.log(`    - ${i.nom}`);

	if (!PUBLIER) {
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Phase 2 : écrire, en gardant trace pour tout défaire ----------------
	const imagesEnvoyees: string[] = [];
	const creesExercices: string[] = [];
	const creesFiches: string[] = [];
	try {
		for (const i of images) {
			const { data: envoi, error } = await supabase.storage
				.from(BUCKET)
				.upload(`${DAVID}/${i.nom}`, readFileSync(i.fichier), {
					contentType: 'image/png',
					upsert: false
				});
			if (error || !envoi) throw new Error(`Image « ${i.nom} » refusée : ${error?.message ?? ''}`);
			imagesEnvoyees.push(`${DAVID}/${i.nom}`);
			const r = await fetch(prefixeUrl + i.nom, { method: 'HEAD' });
			if (!r.ok) throw new Error(`Image « ${i.nom} » envoyée mais illisible (${r.status})`);
		}
		console.log(`  ✍️  ${imagesEnvoyees.length} images envoyées et relues`);

		const ids = new Map<string, { id: string; version: string }>();
		for (const c of contenus) {
			for (const e of c.exos) {
				const { data, error } = await createExercise(supabase, donneesExercice(e) as never, DAVID);
				if (error || !data)
					throw new Error(
						`« ${e.title} » : création refusée — ${error?.message ?? 'aucune ligne'}`
					);
				creesExercices.push(data.id);
				const version = await latestVersionId(supabase, data.id);
				if (!version) throw new Error(`« ${e.title} » : version 1 introuvable`);
				ids.set(`${c.def.cle}/${e.key}`, { id: data.id, version });

				const { data: rangement, error: er } = await supabase
					.from('exercise_classifications')
					.insert({ exercise_id: data.id, node_id: noeudDe(e), is_primary: true, position: 0 })
					.select('exercise_id, node_id, is_primary');
				if (er || rangement?.length !== 1)
					throw new Error(`« ${e.title} » : rangement refusé — ${er?.message ?? 'aucune ligne'}`);
				if (rangement[0].node_id !== noeudDe(e) || !rangement[0].is_primary)
					throw new Error(`« ${e.title} » : rangement rendu différent de celui demandé`);
			}
		}
		console.log(`  ✍️  ${creesExercices.length} exercices créés et rangés`);

		// Une fiche = ses sections (dans l'ordre du plan), puis ses exercices rangés par section
		for (const c of contenus) {
			const titre = titres.get(c.def.cle) ?? '';
			const { data: fiche, error: ef } = await supabase
				.from('worksheets')
				.insert({
					title: titre,
					description: DESCRIPTION,
					type: 'worksheet',
					config: CONFIG_FICHE,
					translations: { en: { title: c.plan.fiche_en, description: DESCRIPTION_EN } },
					status: 'draft',
					version: 1,
					style_id: MODELE_FICHE_ELEVE,
					grades: GRADES,
					created_by: DAVID,
					school_id: ECOLE
				})
				.select('id, type, category, custom_title')
				.single();
			if (ef || !fiche)
				throw new Error(`Fiche « ${titre} » refusée : ${ef?.message ?? 'aucune ligne'}`);
			creesFiches.push(fiche.id);

			// Catégorie, notion et titre composé (ADR 0041), en une transaction
			const plan = await prepareClassification(supabase, fiche, {
				category: c.def.categorieFiche,
				custom_title: false,
				notions: [NOEUD_CONTINUITE]
			});
			if (!plan.ok) throw new Error(`Fiche « ${titre} » : classement refusé — ${plan.message}`);
			const apres = await applyClassification(supabase, fiche.id, plan, plan.update);
			if (apres.title !== titre || apres.category !== c.def.categorieFiche || apres.custom_title)
				throw new Error(
					`Fiche « ${titre} » : titre ou catégorie rendus inattendus (« ${apres.title} », ${apres.category}, titre libre ${apres.custom_title})`
				);
			const { data: notions, error: eno } = await supabase
				.from('worksheet_classifications')
				.select('node_id')
				.eq('worksheet_id', fiche.id);
			if (eno || notions?.length !== 1 || notions[0].node_id !== NOEUD_CONTINUITE)
				throw new Error(`Fiche « ${titre} » : notion non enregistrée — ${eno?.message ?? ''}`);
			console.log(`  ✍️  Fiche classée : titre rendu « ${apres.title} »`);

			const sectionIds = new Map<string, string>();
			for (const s of c.plan.sections) {
				const { data, error } = await supabase
					.from('worksheet_sections')
					.insert({
						worksheet_id: fiche.id,
						title: s.title,
						instructions: null,
						translations: { en: { title: s.en } },
						position: s.position
					})
					.select('id')
					.single();
				if (error || !data)
					throw new Error(`Section « ${s.title} » refusée : ${error?.message ?? 'aucune ligne'}`);
				sectionIds.set(s.id, data.id);
			}

			const lignes: {
				worksheet_id: string;
				exercise_id: string;
				exercise_version_id: string;
				section_id: string;
				position: number;
			}[] = [];
			const rang = new Map<string, number>();
			for (const s of c.plan.sections) {
				for (const e of c.exos.filter((x) => x.section === s.id)) {
					const cree = ids.get(`${c.def.cle}/${e.key}`);
					if (!cree) throw new Error(`« ${e.title} » : identifiant introuvable`);
					const sectionId = sectionIds.get(s.id);
					if (!sectionId) throw new Error(`Section « ${s.id} » sans identifiant`);
					const pos = (rang.get(s.id) ?? 0) + 1;
					rang.set(s.id, pos);
					lignes.push({
						worksheet_id: fiche.id,
						exercise_id: cree.id,
						exercise_version_id: cree.version,
						section_id: sectionId,
						position: pos
					});
				}
			}
			for (const l of lignes) {
				const v = validateCreateWorksheetExercise({
					exercise_id: l.exercise_id,
					position: l.position,
					variant_mode: 'none',
					section_id: l.section_id
				});
				if (!v.success)
					throw new Error(`Exercice de fiche refusé par Zod : ${v.error.issues[0].message}`);
			}
			const { data: ajoutees, error: ea } = await supabase
				.from('worksheet_exercises')
				.insert(
					lignes.map((l) => ({
						...l,
						points: null,
						variant_mode: 'none',
						variant_config: {},
						custom_instructions: null,
						translations: null
					}))
				)
				.select('id');
			if (ea || ajoutees?.length !== lignes.length)
				throw new Error(
					`Ajout d'exercices refusé (${ajoutees?.length ?? 0}/${lignes.length}) : ${ea?.message ?? ''}`
				);
			console.log(
				`  ✍️  Fiche « ${apres.title} » (${c.plan.sections.length} sections, ${lignes.length} exercices) : ${fiche.id}`
			);
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Rien de partiel : fiches (sections, lignes, notions en cascade), exercices (rangements et
		// versions en cascade), images. Chaque suppression rend ses lignes, sinon le reste est nommé.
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
		if (imagesEnvoyees.length > 0) {
			const { data } = await supabase.storage.from(BUCKET).remove(imagesEnvoyees);
			const retirees = new Set((data ?? []).map((o) => o.name));
			for (const chemin of imagesEnvoyees)
				if (!retirees.has(chemin)) restes.push(`image ${chemin}`);
		}
		// Un échec DANS createExercise (version 1 refusée) peut laisser une ligne `exercises` que
		// creesExercices ne connaît pas : le thème était vide avant le script, tout exercice qui
		// porte encore un de nos titres dans ce thème est un orphelin à nommer.
		const nosTitres = contenus.flatMap((c) => c.exos.map((e) => e.title));
		const { data: orphelins, error: errOrphelins } = await supabase
			.from('exercises')
			.select('id, title')
			.eq('topic', TOPIC)
			.in('title', nosTitres);
		if (errOrphelins) restes.push(`relecture des exercices impossible (${errOrphelins.message})`);
		for (const o of orphelins ?? []) restes.push(`exercice ${o.id} « ${o.title} »`);
		const bilan = restes.length
			? `⚠️ NON défait, à supprimer à la main : ${restes.join(', ')}`
			: 'tout a été défait';
		throw new Error(`${err instanceof Error ? err.message : String(err)} — ${bilan}`);
	}
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
