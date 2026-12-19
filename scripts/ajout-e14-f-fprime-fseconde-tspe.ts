#!/usr/bin/env tsx

/**
 * Convexité, Terminale spécialité : AJOUT de l'exercice E14 « Un zéro ne suffit pas » à la fiche
 * « Fonction, dérivée, dérivée seconde : qui dit quoi ? » déjà en base (brouillon)
 * ===========================================================================
 *
 * Complète create-f-fprime-fseconde-tspe.ts (mêmes sources `data/fiches/f-fprime-fseconde-tspe/fiche/`,
 * même lecture de plan.json / md / sol / en / sol-en / generic.txt, mêmes validations Zod, même
 * création par `createExercise` — version 1, ADR 0044 —, même rangement `exercise_classifications`).
 * Ne traite que la clé `E14` du plan (section S5, sous-notion `inflexion`).
 *
 * Numérotation des positions : PAR SECTION (le script de création compte 1, 2, 3… dans chaque
 * section). La ligne de fiche est donc ajoutée à la fin de la section « Des tableaux à l'allure de
 * la courbe » : position = max des positions de cette section + 1. Aucune autre ligne ne bouge.
 *
 * Garde-fous : base = prod ; fiche retrouvée par son id complet et son titre vérifié ; arrêt si
 * un fichier source de E14 manque (avant toute écriture) ; arrêt si un exercice de même titre
 * existe déjà dans le thème, ou si la fiche contient déjà 14 lignes ou plus, ou 0 section au
 * titre voulu ; images citées présentes en local et noms libres ; chaque écriture doit rendre ses
 * lignes (`.select()`) ; en cas d'échec, la ligne de fiche et l'exercice créés (rangement et
 * versions en cascade) et les images envoyées sont supprimés, et ce qui n'a pas pu l'être est nommé.
 *
 * Usage :
 *   pnpm tsx scripts/ajout-e14-f-fprime-fseconde-tspe.ts             # simulation
 *   pnpm tsx scripts/ajout-e14-f-fprime-fseconde-tspe.ts --racine <dossier>
 *   pnpm tsx scripts/ajout-e14-f-fprime-fseconde-tspe.ts --publier   # écrit en prod
 */

import { readFileSync, existsSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { z } from 'zod';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import { validateCreateWorksheetExercise } from '#lib/server/validation/worksheets.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import type { Database } from '#lib/types/database.ts';

config({ path: '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const PUBLIER = process.argv.includes('--publier');
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const TOPIC = 'Convexité';
const GRADES = ['T_SPE'];
const NOEUD_CONVEXITE = '64989d55-dbb7-49e7-ba4a-38211c6395f0';
const BUCKET = 'exercise-images';
const PREFIXE_IMAGES = 'convexite-';

const FICHE_ID = '1ee7fc4e-f55f-4f98-af98-94a8bb4f7e38';
const FICHE_TITRE = 'Fonction, dérivée, dérivée seconde : qui dit quoi ?';
const SECTION_TITRE = "Des tableaux à l'allure de la courbe";
const CLE = 'E14';
const SOUS_NOTION = "point d'inflexion";
const LIGNES_AVANT = 13;

function racine(): string {
	const i = process.argv.indexOf('--racine');
	if (i !== -1) {
		const valeur = process.argv[i + 1];
		if (!valeur || valeur.startsWith('--')) throw new Error('--racine demande un dossier');
		return resolve(valeur);
	}
	return resolve(import.meta.dirname, '..', 'data', 'fiches', 'f-fprime-fseconde-tspe');
}

const planSchema = z.object({
	fiche: z.string().min(1).max(200),
	sections: z
		.array(
			z.object({
				id: z.string().min(1).max(40),
				title: z.string().min(1).max(200),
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
				subnotion: z.enum(['derivee-seconde', 'inflexion']).nullable()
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
function lettresDeclarees(base: string, cle: string): string[] {
	const fichier = join(base, 'generic.txt');
	if (!existsSync(fichier)) return [];
	for (const ligne of readFileSync(fichier, 'utf8').split('\n')) {
		const [k, lettres] = ligne.split(':');
		if (!k || !lettres || k.trim() !== cle) continue;
		return lettres
			.split(',')
			.map((l) => l.trim())
			.filter(Boolean);
	}
	return [];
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

	// --- Lecture des sources (E14 seulement) ---------------------------------
	const base = join(dossierRacine, 'fiche');
	if (!existsSync(base) || !statSync(base).isDirectory())
		throw new Error(`Dossier manquant : ${base}`);
	const brut: unknown = JSON.parse(lire(join(base, 'plan.json')));
	const parse = planSchema.safeParse(brut);
	if (!parse.success) {
		const i = parse.error.issues[0];
		throw new Error(`${join(base, 'plan.json')} : ${i.path.join('.')} ${i.message}`);
	}
	const plan = parse.data;
	const defE = plan.exercises.filter((e) => e.key === CLE);
	if (defE.length !== 1) throw new Error(`plan.json : ${defE.length} exercice(s) de clé ${CLE}`);
	const def = defE[0];
	if (def.subnotion !== 'inflexion')
		throw new Error(`${CLE} : sous-notion « ${def.subnotion} » (attendu : inflexion)`);
	const sectionPlan = plan.sections.find((s) => s.id === def.section);
	if (!sectionPlan) throw new Error(`${CLE} : section « ${def.section} » absente du plan`);
	if (sectionPlan.title !== SECTION_TITRE)
		throw new Error(`Section du plan « ${sectionPlan.title} » (attendu : « ${SECTION_TITRE} »)`);
	if (plan.fiche !== FICHE_TITRE) throw new Error(`Titre du plan « ${plan.fiche} » inattendu`);

	const variations = [variation(base, `${CLE}-guided.md`, 'guided')];
	if (existsSync(join(base, 'md', `${CLE}-autonomous.md`)))
		variations.push(variation(base, `${CLE}-autonomous.md`, 'autonomous'));
	const generic = lettresDeclarees(base, CLE);
	const donnees = {
		title: def.title,
		topic: TOPIC,
		category: def.category,
		grades: GRADES,
		is_public: false,
		variations,
		generic_functions: generic.length > 0 ? generic : null
	};
	const v = createExerciseSchema.safeParse(donnees);
	if (!v.success)
		throw new Error(
			`« ${def.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
		);
	console.log(
		`  ✓ ${CLE} « ${def.title} » lu et validé (${variations.map((x) => x.label).join(', ')})`
	);

	// --- Nœud de classement : « point d'inflexion » sous Convexité -----------
	const { data: enfants, error: ee } = await supabase
		.from('classification_nodes')
		.select('id, name, kind')
		.eq('parent_id', NOEUD_CONVEXITE)
		.eq('kind', 'subnotion')
		.is('archived_at', null);
	if (ee) throw new Error(`Lecture des sous-notions impossible : ${ee.message}`);
	const voulu = SOUS_NOTION.trim().toLowerCase();
	const trouves = (enfants ?? []).filter((n) => n.name.trim().toLowerCase() === voulu);
	if (trouves.length !== 1)
		throw new Error(`Sous-notion « ${SOUS_NOTION} » : ${trouves.length} trouvée(s)`);
	const noeud = trouves[0].id;
	console.log(`  ✓ sous-notion « ${SOUS_NOTION} » retrouvée (${noeud})`);

	// --- Fiche, section, lignes ----------------------------------------------
	const { data: fiche, error: ef } = await supabase
		.from('worksheets')
		.select('id, title, status')
		.eq('id', FICHE_ID);
	if (ef) throw new Error(`Lecture de la fiche impossible : ${ef.message}`);
	if (fiche?.length !== 1) throw new Error(`Fiche ${FICHE_ID} introuvable`);
	if (fiche[0].title !== FICHE_TITRE)
		throw new Error(`Fiche ${FICHE_ID} : titre « ${fiche[0].title} » inattendu`);
	const { data: sections, error: es } = await supabase
		.from('worksheet_sections')
		.select('id, title, position')
		.eq('worksheet_id', FICHE_ID);
	if (es) throw new Error(`Lecture des sections impossible : ${es.message}`);
	const cibles = (sections ?? []).filter((s) => s.title === SECTION_TITRE);
	if (cibles.length !== 1)
		throw new Error(`Section « ${SECTION_TITRE} » : ${cibles.length} trouvée(s)`);
	const section = cibles[0];
	const { data: lignes, error: el } = await supabase
		.from('worksheet_exercises')
		.select('id, section_id, position')
		.eq('worksheet_id', FICHE_ID);
	if (el) throw new Error(`Lecture des lignes de la fiche impossible : ${el.message}`);
	const toutes = lignes ?? [];
	if (toutes.length >= LIGNES_AVANT + 1)
		throw new Error(`La fiche contient déjà ${toutes.length} lignes (attendu : ${LIGNES_AVANT})`);
	if (toutes.length !== LIGNES_AVANT)
		throw new Error(`La fiche contient ${toutes.length} lignes (attendu : ${LIGNES_AVANT})`);
	const dansSection = toutes.filter((l) => l.section_id === section.id);
	const position = Math.max(0, ...dansSection.map((l) => l.position)) + 1;
	console.log(
		`  ✓ fiche « ${fiche[0].title} » (${fiche[0].status}, ${sections?.length} sections, ${toutes.length} lignes)`
	);
	console.log(
		`  ✓ section « ${section.title} » (${section.id}) : ${dansSection.length} lignes, positions ${dansSection
			.map((l) => l.position)
			.sort((a, b) => a - b)
			.join(', ')}`
	);

	const vl = validateCreateWorksheetExercise({
		exercise_id: '00000000-0000-4000-8000-000000000001',
		position,
		variant_mode: 'none',
		section_id: section.id
	});
	if (!vl.success)
		throw new Error(`Ligne de fiche refusée par Zod : ${vl.error.issues[0].message}`);

	// --- Idempotence : titre déjà présent dans le thème ----------------------
	const { data: dejaLa, error: e0 } = await supabase
		.from('exercises')
		.select('id, title')
		.eq('topic', TOPIC)
		.eq('title', def.title);
	if (e0) throw new Error(`Lecture impossible : ${e0.message}`);
	if (dejaLa && dejaLa.length > 0)
		throw new Error(`Déjà présent dans « ${TOPIC} » : ${dejaLa.map((e) => e.title).join(', ')}`);

	// --- Images citées -------------------------------------------------------
	const prefixeUrl = `${url}/storage/v1/object/public/${BUCKET}/${DAVID}/`;
	const dossierImages = join(base, 'images');
	const cites = new Set<string>();
	for (const m of JSON.stringify(variations).matchAll(
		/storage\/v1\/object\/public\/exercise-images\/[0-9a-f-]+\/([\w.-]+)/g
	))
		cites.add(m[1]);
	const images: { nom: string; fichier: string }[] = [];
	for (const nom of cites) {
		const fichier = join(dossierImages, nom);
		if (!existsSync(fichier)) throw new Error(`Image citée absente en local : ${fichier}`);
		if (!nom.startsWith(PREFIXE_IMAGES))
			throw new Error(`Image « ${nom} » : préfixe ${PREFIXE_IMAGES} attendu`);
		images.push({ nom, fichier });
	}
	if (images.length > 0) {
		const { data: dejaStockees, error: eso } = await supabase.storage
			.from(BUCKET)
			.list(DAVID, { search: PREFIXE_IMAGES, limit: 1000 });
		if (eso) throw new Error(`Lecture du stockage impossible : ${eso.message}`);
		const pris = images.filter((i) => dejaStockees?.some((o) => o.name === i.nom));
		if (pris.length > 0)
			throw new Error(`Images déjà stockées : ${pris.map((i) => i.nom).join(', ')}`);
	}

	// --- Compte rendu --------------------------------------------------------
	console.log(`\n  À faire :`);
	console.log(
		`    - créer l'exercice « ${def.title} » [${def.en_title}] (${def.category}), thème « ${TOPIC} »`
	);
	console.log(`    - le ranger sous « ${SOUS_NOTION} » (principal, position 0)`);
	console.log(
		`    - l'ajouter à la fiche ${FICHE_ID}, section « ${section.title} », position ${position} (fin de section ; positions par section, aucune ligne décalée)`
	);
	console.log(
		`    - images à envoyer (${images.length}) : ${images.map((i) => i.nom).join(', ') || 'aucune'}`
	);

	if (!PUBLIER) {
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Écriture, en gardant trace pour tout défaire ------------------------
	const imagesEnvoyees: string[] = [];
	let exerciceId: string | null = null;
	let ligneId: string | null = null;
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

		const { data, error } = await createExercise(supabase, donnees as never, DAVID);
		if (error || !data)
			throw new Error(`« ${def.title} » : création refusée — ${error?.message ?? 'aucune ligne'}`);
		exerciceId = data.id;
		const version = await latestVersionId(supabase, data.id);
		if (!version) throw new Error(`« ${def.title} » : version 1 introuvable`);

		const { data: rangement, error: er } = await supabase
			.from('exercise_classifications')
			.insert({ exercise_id: data.id, node_id: noeud, is_primary: true, position: 0 })
			.select('exercise_id, node_id, is_primary');
		if (er || rangement?.length !== 1)
			throw new Error(`« ${def.title} » : rangement refusé — ${er?.message ?? 'aucune ligne'}`);
		if (rangement[0].node_id !== noeud || !rangement[0].is_primary)
			throw new Error(`« ${def.title} » : rangement rendu différent de celui demandé`);

		// Relecture juste avant d'écrire : la section n'a pas dû changer depuis la simulation
		const { data: relues, error: err2 } = await supabase
			.from('worksheet_exercises')
			.select('position')
			.eq('worksheet_id', FICHE_ID)
			.eq('section_id', section.id);
		if (err2) throw new Error(`Relecture de la section impossible : ${err2.message}`);
		const positionFinale = Math.max(0, ...(relues ?? []).map((l) => l.position)) + 1;
		if (positionFinale !== position)
			throw new Error(
				`La section a changé (position ${position} → ${positionFinale}) : à relancer`
			);

		const { data: ajoutee, error: ea } = await supabase
			.from('worksheet_exercises')
			.insert({
				worksheet_id: FICHE_ID,
				exercise_id: data.id,
				exercise_version_id: version,
				section_id: section.id,
				position,
				points: null,
				variant_mode: 'none',
				variant_config: {},
				custom_instructions: null,
				translations: null
			})
			.select('id');
		if (ea || ajoutee?.length !== 1)
			throw new Error(`Ajout à la fiche refusé (${ajoutee?.length ?? 0}/1) : ${ea?.message ?? ''}`);
		ligneId = ajoutee[0].id;

		const { data: apres, error: eap } = await supabase
			.from('worksheet_exercises')
			.select('id')
			.eq('worksheet_id', FICHE_ID);
		if (eap || apres?.length !== LIGNES_AVANT + 1)
			throw new Error(
				`La fiche contient ${apres?.length ?? '?'} lignes (attendu ${LIGNES_AVANT + 1})`
			);
		console.log(
			`  ✍️  « ${def.title} » (${data.id}) ajouté à la fiche, section « ${section.title} », position ${position}`
		);
		console.log('\n✅ Terminé.');
	} catch (err) {
		const restes: string[] = [];
		if (ligneId) {
			const { data } = await supabase
				.from('worksheet_exercises')
				.delete()
				.eq('id', ligneId)
				.select('id');
			if (data?.length !== 1) restes.push(`ligne de fiche ${ligneId}`);
		}
		if (exerciceId) {
			const { data } = await supabase.from('exercises').delete().eq('id', exerciceId).select('id');
			if (data?.length !== 1) restes.push(`exercice ${exerciceId}`);
		}
		if (imagesEnvoyees.length > 0) {
			const { data } = await supabase.storage.from(BUCKET).remove(imagesEnvoyees);
			const retirees = new Set((data ?? []).map((o) => o.name));
			for (const chemin of imagesEnvoyees)
				if (!retirees.has(chemin)) restes.push(`image ${chemin}`);
		}
		// Un échec DANS createExercise peut laisser une ligne `exercises` inconnue de exerciceId :
		// le titre n'existait pas dans le thème avant le script (vérifié plus haut).
		const { data: orphelins, error: errO } = await supabase
			.from('exercises')
			.select('id, title')
			.eq('topic', TOPIC)
			.eq('title', def.title);
		if (errO) restes.push(`relecture des exercices impossible (${errO.message})`);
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
