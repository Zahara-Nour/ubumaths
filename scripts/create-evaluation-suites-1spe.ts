#!/usr/bin/env tsx

/**
 * Évaluation « suites », 1re spécialité — deux sujets (2026-12-16)
 * =================================================================
 *
 * À la demande de David : une évaluation d'une heure, sans calculatrice, en deux sujets,
 * avec un cadre de réponse sous chaque question (« réponses sur le sujet », ADR 0030).
 * Les questions sont tirées des modèles de la série de révision donnée aux élèves
 * (47 modèles, cartes de cours exclues) : 20 modèles, chacun une fois par sujet.
 * Les deux sujets posent les mêmes modèles, dans le même ordre, avec des graines
 * différentes : mêmes questions, autres nombres.
 *
 * Chaque sujet : 4 exercices (séries figées par graine, ADR 0011, `buildSerie`) —
 * généralités (4), suites arithmétiques (7), suites géométriques (6), sens de
 * variation (3). Un cadre après chaque question numérotée, hauteur estimée d'après le
 * corrigé (`estimateAnswerFrames`), réglable ensuite question par question dans la fiche.
 *
 * Écrit : 8 exercices neufs (brouillons, topic « Suites ») et 2 fiches de type
 * `assessment`, brouillons, 60 min, sans barème. Un exercice figé ne suit plus son modèle.
 *
 * Garde-fous : base = prod (lecture seule en simulation) ; tout validé (Zod) AVANT la
 * moindre écriture ; arrêt si un titre existe déjà dans le thème ou si une fiche de même
 * titre existe ; chaque écriture doit rendre sa ligne ; en cas d'échec, tout est défait.
 *
 * Usage :
 *   pnpm tsx scripts/create-evaluation-suites-1spe.ts               # simulation + rendu Typst
 *   pnpm tsx scripts/create-evaluation-suites-1spe.ts --essai-local # écrit en base LOCALE, puis efface
 *   pnpm tsx scripts/create-evaluation-suites-1spe.ts --publier     # écrit en prod
 *   pnpm tsx scripts/create-evaluation-suites-1spe.ts --retirer     # liste ce que --confirmer supprimerait
 *   pnpm tsx scripts/create-evaluation-suites-1spe.ts --retirer --confirmer  # supprime les 2 fiches et leurs exercices
 *   (`--local` : la base LOCALE au lieu de la prod, pour --publier comme pour --retirer)
 *
 * `--retirer` : refaire l'évaluation (créée le 2026-12-17 avant les cases à cocher). Ne retire
 * que les fiches de ce titre, brouillons de David, jamais distribuées, et leurs exercices s'ils
 * ne servent dans aucune autre fiche ; sinon refuse sans rien toucher.
 *
 * La simulation écrit, pour chaque sujet, `fiche.typ` et `corrige.typ` dans
 * `data/fiches/eval-suites-1spe/sujet-<X>/` (vrai générateur, cadres compris) ; compiler
 * avec `node scripts/fiches/compile-prod.mjs` (`--polices-corrige` pour le corrigé).
 */

import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { createExerciseSchema } from '#lib/server/validation/exercises.ts';
import {
	answerFrameLinesSchema,
	validateCreateWorksheet,
	validateCreateWorksheetExercise
} from '#lib/server/validation/worksheets.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { createExercise } from '#lib/server/exercises.ts';
import { latestVersionId } from '#lib/server/exercise-versions.ts';
import { editedWorksheetVersionId } from '#lib/server/worksheets/worksheet-version.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { buildSerie, type SerieItem } from '#lib/worksheets/serie-automatismes.ts';
import { estimateAnswerFrames } from '#lib/worksheets/document/answer-frames.ts';
import { WorksheetGenerator } from '#lib/typst/generators/worksheet-generator.ts';
import { STUDENT_STYLE_TEMPLATE } from '#lib/typst/templates/default-templates.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import type { Database } from '#lib/types/database.ts';
import type {
	AnswerFrameLines,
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
const RETIRER = process.argv.includes('--retirer');
const CONFIRMER = process.argv.includes('--confirmer');

const PROJET_PROD = 'cnevnzsvixxpnurautls';
const PUBLIER = process.argv.includes('--publier') || ESSAI_LOCAL;
const DAVID = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';
const MODELE_FICHE_ELEVE = '00000000-0000-4000-8000-000000000012';
const TOPIC = 'Suites';
const GRADES = ['1_SPE'];
const CATEGORIE = 'automatisme';
const DUREE_MIN = 60;
/**
 * Cadre d'une question à rédiger, en lignes de 0,8 cm : 5 (4 cm) pour toutes — des calculs
 * courts ; l'estimation donnait 5 ou 8 selon la longueur du corrigé, sans cohérence (raison
 * arithmétique 5, géométrique 8) et faisait passer un sujet sur 4 pages
 */
const LIGNES_REPONSE = 5;
const TITRE = 'Évaluation sur les suites';
const DIR = join(import.meta.dirname, '..', 'data', 'fiches', 'eval-suites-1spe');
const DESCRIPTION =
	'Calculatrice interdite. Questions à choix : cocher la bonne case. Autres questions : répondre dans le cadre.';
const CONFIG_FICHE = {
	language: 'fr',
	show_points: false,
	calculator: 'forbidden',
	answers_on_sheet: true,
	answer_frames: 'question',
	shuffle_exercises: false
} as const;

/** Modèles en base, tous publiés, 1re spé (série de révision donnée par David) */
const MODELES = {
	// Généralités
	termeSuivant: '158ecaa4-7fa7-4313-a6be-bf60fc538ab6',
	termeEloigne: '9e029e35-4f9a-4f0d-99a3-9c64839a749f',
	motifExplicite: '05edc72b-5253-454c-91d6-b001fa50e12c',
	nombreTermes: '252e85d9-3493-49b4-bc3b-6ca1462077e3',
	// Suites arithmétiques
	ariPremiersTermes: '61e2ac1f-c21d-46ce-b5e2-57a72b9680af',
	ariRecurrence: 'f63408c5-ec96-4a17-92bc-15796e0b9a61',
	ariRaison: '1315d326-1a4b-4abc-af93-f8ab9aeecc66',
	ariTerme: '7247dbb0-eeb4-49f0-9c54-4b6ce26f2db8',
	ariPasArithmetique: '2e6b5733-11ef-4cc8-bb4e-576e1c29bf17',
	ariAccroissement: '98c3f740-1fae-440f-a5d1-142a85029a36',
	ariVariation: '5cb7f6ce-8c71-4874-9b42-cd9afd4a1c29',
	// Suites géométriques
	geoPremiersTermes: 'fcf1057e-da6f-40ce-b40d-5a66830d44b9',
	geoRecurrence: 'cea65372-59a4-48b7-adeb-ffd56d6cf8d1',
	geoRaison: '85afd455-84a0-4caa-82c0-36840b19a219',
	geoTerme: 'ab4d55f7-d89d-4629-a60e-4ab880ff155c',
	geoCoefficient: 'cd8ec0e7-d454-44ce-9139-9c4e0a7e9252',
	geoVariation: '2938b16b-952e-4700-95eb-628bf1260c64',
	// Sens de variation
	difference: '1bbfa5f2-1c32-4a81-92cf-b9e7c5996977',
	signeDifference: 'ecba8a9e-bedb-478d-a324-a4f3fbdb3967',
	nuage: 'bf3e3211-3dc9-4a91-964a-eb8a68350903'
};

type Cle = keyof typeof MODELES;

/** Les 4 exercices d'un sujet : titre et modèles, dans l'ordre */
const EXERCICES: { titre: string; cles: Cle[] }[] = [
	{
		titre: 'Généralités sur les suites',
		cles: ['termeSuivant', 'termeEloigne', 'motifExplicite', 'nombreTermes']
	},
	{
		titre: 'Suites arithmétiques',
		cles: [
			'ariPremiersTermes',
			'ariRecurrence',
			'ariRaison',
			'ariTerme',
			'ariPasArithmetique',
			'ariAccroissement',
			'ariVariation'
		]
	},
	{
		titre: 'Suites géométriques',
		cles: [
			'geoPremiersTermes',
			'geoRecurrence',
			'geoRaison',
			'geoTerme',
			'geoCoefficient',
			'geoVariation'
		]
	},
	{ titre: 'Sens de variation', cles: ['difference', 'signeDifference', 'nuage'] }
];

/**
 * Graines par sujet et par modèle. Changer une graine change la copie : les graines
 * sont la fiche. Graines distinctes d'un modèle à l'autre (deux modèles d'une même
 * famille tirent les mêmes données à graine égale, pratiques § 2 bis).
 */
const GRAINES: Record<'A' | 'B', Record<Cle, number>> = {
	A: {
		termeSuivant: 101,
		termeEloigne: 102,
		motifExplicite: 103,
		nombreTermes: 104,
		ariPremiersTermes: 105,
		ariRecurrence: 106,
		ariRaison: 107,
		ariTerme: 108,
		ariPasArithmetique: 109,
		ariAccroissement: 110,
		ariVariation: 111,
		geoPremiersTermes: 112,
		geoRecurrence: 113,
		geoRaison: 114,
		geoTerme: 115,
		geoCoefficient: 116,
		geoVariation: 117,
		difference: 118,
		signeDifference: 119,
		nuage: 120
	},
	B: {
		termeSuivant: 201,
		termeEloigne: 202,
		motifExplicite: 203,
		nombreTermes: 204,
		// 228 : 8 ; 5 ; 2 ; 1 ; −2 (205 donnait 5 ; 10 ; 20 ; 40 ; 80, trop proche de geoPremiersTermes)
		ariPremiersTermes: 228,
		ariRecurrence: 206,
		ariRaison: 207,
		ariTerme: 208,
		ariPasArithmetique: 209,
		ariAccroissement: 210,
		ariVariation: 211,
		geoPremiersTermes: 212,
		geoRecurrence: 213,
		geoRaison: 214,
		geoTerme: 215,
		geoCoefficient: 216,
		geoVariation: 217,
		difference: 218,
		signeDifference: 219,
		nuage: 220
	}
};

const SUJETS = ['A', 'B'] as const;
type Sujet = (typeof SUJETS)[number];

/** `cadres` : lignes du cadre de chaque question (0 = aucun pour un QCM, `LIGNES_REPONSE` sinon) */
type Exo = { title: string; statement: string; solution: string; cadres: AnswerFrameLines };
type Fiche = { sujet: Sujet; title: string; exos: Exo[] };

function donneesExercice(e: Exo) {
	return {
		title: e.title,
		topic: TOPIC,
		category: CATEGORIE,
		grades: GRADES,
		is_public: false,
		variations: [{ label: 'guided', statement_md: e.statement, solution_md: e.solution, hints: [] }]
	};
}

/** Une question figée à choix porte ses cases à cocher « ☐ … » (`buildSerie`, choix en cases) */
function estQcm(statement: string): boolean {
	return (statement.match(/☐/g) ?? []).length >= 2;
}

function construireFiches(modeles: Map<string, QuestionTemplate>): Fiche[] {
	return SUJETS.map((sujet) => ({
		sujet,
		title: `${TITRE} — sujet ${sujet}`,
		exos: EXERCICES.map(({ titre, cles }) => {
			const items: SerieItem[] = cles.map((cle) => ({
				templateId: MODELES[cle],
				seed: GRAINES[sujet][cle]
			}));
			try {
				const { statement, solution } = buildSerie(modeles, items, { choix: 'cases' });
				// Question à choix : l'élève coche une case, pas de cadre (décision de David)
				const qcm = items.map((item) =>
					estQcm(buildSerie(modeles, [item], { choix: 'cases' }).statement)
				);
				// Un cadre par question : la fiche doit compter autant de questions que de modèles,
				// sinon le réglage repasserait en « auto » (`resolveAnswerFrames`)
				const comptees = estimateAnswerFrames(statement, solution).questions?.length ?? 0;
				if (comptees !== items.length)
					throw new Error(`${comptees} questions comptées pour ${items.length} modèles`);
				const cadres = { questions: qcm.map((oui) => (oui ? 0 : LIGNES_REPONSE)) };
				// Titre imprimé tel quel (« Exercice 1 : Généralités sur les suites ») : court, le même
				// dans les deux sujets ; le sujet est dans le titre de la fiche
				return { title: titre, statement, solution, cadres };
			} catch (err) {
				throw new Error(
					`sujet ${sujet}, « ${titre} » : ${err instanceof Error ? err.message : String(err)}`
				);
			}
		})
	}));
}

/** Typst de la fiche et du corrigé par le vrai générateur, cadres de réponse compris */
function rendreTypst(f: Fiche): void {
	const dossier = join(DIR, `sujet-${f.sujet}`);
	mkdirSync(dossier, { recursive: true });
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
	const config = {
		...CONFIG_FICHE,
		show_title: true,
		show_date: false,
		show_student_name: true,
		show_class: true,
		numbering_style: 'numeric',
		page_layout: 'A4'
	} as WorksheetConfig;
	const instance = {
		exercises: f.exos.map((e, i) => ({
			exercise_id: `e${i}`,
			title: e.title,
			position: i + 1,
			parameters: {},
			generic_functions: null,
			answer_frame_lines: e.cadres,
			statement: e.statement,
			solution: e.solution
		}))
	} as unknown as InstanceData;
	const worksheet = {
		id: 'w',
		title: f.title,
		type: 'assessment',
		config,
		estimated_duration_minutes: DUREE_MIN,
		total_points: null
	} as unknown as WorksheetRow;
	for (const [nom, mode] of [
		['fiche', 'worksheet'],
		['corrige', 'correction']
	] as const) {
		const typst = new WorksheetGenerator(config, {}, { mode }).generate({
			worksheet,
			instance,
			template
		}).typstContent;
		const erreurs = typst.match(/Unexpected|Expected|Unknown command|Could not parse/g) ?? [];
		writeFileSync(join(dossier, `${nom}.typ`), typst);
		console.log(
			`     ${dossier}/${nom}.typ${erreurs.length ? ` — ⛔ ${erreurs.length} erreur(s) de formule` : ''}`
		);
	}
	for (const [i, e] of f.exos.entries()) {
		writeFileSync(join(dossier, `${i + 1}-enonce.md`), e.statement);
		writeFileSync(join(dossier, `${i + 1}-corrige.md`), e.solution);
	}
}

type Auteur = { id: string; ecole: string };

/**
 * L'auteur des fiches et son école, lue dans son profil comme le fait l'API (l'école est la
 * frontière de safeguarding) : David en prod, un prof (ou l'admin) en base locale.
 */
async function lireAuteur(supabase: ReturnType<typeof createClient<Database>>): Promise<Auteur> {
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

/** Essai local : relire ce qui a été écrit (4 lignes par fiche, dans sa version 1) */
async function verifierEssai(
	supabase: ReturnType<typeof createClient<Database>>,
	fiches: string[]
): Promise<void> {
	for (const id of fiches) {
		const { data, error } = await supabase
			.from('worksheet_exercises')
			.select('position, worksheet_version_id, exercise_version_id')
			.eq('worksheet_id', id);
		if (error || data?.length !== EXERCICES.length)
			throw new Error(`Essai : fiche ${id}, ${data?.length ?? 0} lignes relues`);
		console.log(
			`  🧪 Fiche ${id} : ${data.length} lignes relues, version ${data[0].worksheet_version_id}`
		);
	}
}

/**
 * Retirer l'évaluation pour la refaire : les fiches de ses deux titres, puis leurs exercices.
 * Tout est vérifié AVANT la première suppression ; chaque suppression est recomptée.
 */
async function retirer(
	supabase: ReturnType<typeof createClient<Database>>,
	auteur: string
): Promise<void> {
	const titres = SUJETS.map((s) => `${TITRE} — sujet ${s}`);
	const { data: fiches, error: e0 } = await supabase
		.from('worksheets')
		.select('id, title, status, created_by')
		.in('title', titres);
	if (e0) throw new Error(`Lecture des fiches impossible : ${e0.message}`);
	if (!fiches?.length) {
		console.log('Aucune fiche à retirer.');
		return;
	}
	for (const f of fiches) {
		if (f.status !== 'draft' || f.created_by !== auteur)
			throw new Error(`« ${f.title} » n'est pas un brouillon de l'auteur : rien retiré`);
	}
	const ficheIds = fiches.map((f) => f.id);
	const { count: affectations, error: e1 } = await supabase
		.from('worksheet_assignments')
		.select('id', { count: 'exact', head: true })
		.in('worksheet_id', ficheIds);
	if (e1 || affectations === null)
		throw new Error(`Affectations illisibles : ${e1?.message ?? ''}`);
	if (affectations > 0) throw new Error(`${affectations} distribution(s) : rien retiré`);
	const { data: lignes, error: e2 } = await supabase
		.from('worksheet_exercises')
		.select('exercise_id')
		.in('worksheet_id', ficheIds);
	if (e2 || !lignes) throw new Error(`Lignes des fiches illisibles : ${e2?.message ?? ''}`);
	const exoIds = [...new Set(lignes.map((l) => l.exercise_id))];
	const { data: exos, error: e3 } = await supabase
		.from('exercises')
		.select('id, title, topic, created_by')
		.in('id', exoIds);
	if (e3 || exos?.length !== exoIds.length)
		throw new Error(`Exercices illisibles : ${e3?.message ?? `${exos?.length}/${exoIds.length}`}`);
	const titresExos = new Set(EXERCICES.map((e) => e.titre));
	for (const e of exos) {
		if (e.created_by !== auteur || e.topic !== TOPIC || !titresExos.has(e.title ?? ''))
			throw new Error(`Exercice ${e.id} « ${e.title} » inattendu : rien retiré`);
	}
	const { count: ailleurs, error: e4 } = await supabase
		.from('worksheet_exercises')
		.select('id', { count: 'exact', head: true })
		.in('exercise_id', exoIds)
		.not('worksheet_id', 'in', `(${ficheIds.join(',')})`);
	if (e4 || ailleurs === null) throw new Error(`Usages illisibles : ${e4?.message ?? ''}`);
	if (ailleurs > 0)
		throw new Error(`Exercices utilisés dans ${ailleurs} autre(s) ligne(s) : rien retiré`);

	// Liens que la suppression effacerait en cascade sans le dire (chapitre, cahier de texte,
	// travail d'élève) : il ne doit y en avoir aucun
	const liens = [
		['chapter_worksheets', 'worksheet_id', ficheIds],
		['journal_homework_worksheets', 'worksheet_id', ficheIds],
		['chapter_exercises', 'exercise_id', exoIds],
		['exercise_assignments', 'exercise_id', exoIds],
		['exercise_completions', 'exercise_id', exoIds],
		['student_exercise_mastery', 'exercise_id', exoIds]
	] as const;
	for (const [table, colonne, valeurs] of liens) {
		if (valeurs.length === 0) continue;
		const { count, error } = await supabase
			.from(table)
			.select(colonne, { count: 'exact', head: true })
			.in(colonne, valeurs);
		if (error || count === null) throw new Error(`${table} illisible : ${error?.message ?? ''}`);
		if (count > 0) throw new Error(`${count} ligne(s) dans ${table} : rien retiré`);
	}

	console.log(`${CONFIRMER ? '🗑️  RETRAIT' : '🔍 À RETIRER (relancer avec --confirmer)'}`);
	for (const f of fiches) console.log(`  Fiche « ${f.title} » : ${f.id}`);
	for (const e of exos) console.log(`  Exercice « ${e.title} » : ${e.id}`);
	if (!CONFIRMER) return;

	// Fiches d'abord (lignes et versions en cascade), puis les exercices (versions en cascade)
	const { data: sf, error: ef } = await supabase
		.from('worksheets')
		.delete()
		.in('id', ficheIds)
		.select('id');
	if (ef || sf?.length !== ficheIds.length)
		throw new Error(
			`Fiches : ${sf?.length ?? 0}/${ficheIds.length} supprimées — ${ef?.message ?? ''}`
		);
	const { data: se, error: ee } = await supabase
		.from('exercises')
		.delete()
		.in('id', exoIds)
		.select('id');
	if (ee || se?.length !== exoIds.length)
		throw new Error(
			`Fiches supprimées, exercices : ${se?.length ?? 0}/${exoIds.length} — ${ee?.message ?? ''}`
		);
	console.log(`\n✅ ${sf.length} fiches et ${se.length} exercices retirés.`);
}

async function main() {
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle)
		throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants dans .env');
	const hote = new URL(url).hostname;
	if (BASE_LOCALE ? hote !== '127.0.0.1' : hote !== `${PROJET_PROD}.supabase.co`)
		throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle);
	const { id: auteur, ecole } = await lireAuteur(supabase);
	if (RETIRER) {
		if (PUBLIER) throw new Error('--retirer et --publier : une chose à la fois');
		await retirer(supabase, auteur);
		return;
	}
	const mode = ESSAI_LOCAL ? '🧪 ESSAI LOCAL' : PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION';
	console.log(`${mode} — ${url}\n`);

	// --- Phase 1a : retrouver les modèles --------------------------------------
	const ids = Object.values(MODELES);
	if (new Set(ids).size !== ids.length) throw new Error('Un modèle est cité deux fois');
	const { data: lignes, error: e0 } = await supabase
		.from('question_templates')
		.select('*')
		.in('id', ids);
	if (e0) throw new Error(`Lecture des modèles impossible : ${e0.message}`);
	if (lignes?.length !== ids.length)
		throw new Error(`Modèles : ${lignes?.length ?? 0}/${ids.length}`);
	const modeles = new Map<string, QuestionTemplate>();
	for (const row of lignes) {
		if (row.status !== 'published') throw new Error(`Modèle non publié : ${row.id}`);
		modeles.set(row.id, toQuestionTemplate(row));
	}
	console.log(`  ✓ ${modeles.size} modèles retrouvés, tous publiés`);

	// --- Phase 1b : séries, exercices, fiches validés --------------------------
	const fiches = construireFiches(modeles);
	const exos = fiches.flatMap((f) => f.exos);
	for (const e of exos) {
		const v = createExerciseSchema.safeParse(donneesExercice(e));
		if (!v.success)
			throw new Error(
				`« ${e.title} » : Zod refuse — ${v.error.issues[0].path.join('.')} ${v.error.issues[0].message}`
			);
	}
	// Pas de garde sur les titres d'exercice (courts, partagés par A et B) : une seconde
	// exécution est arrêtée par la garde sur le titre des fiches, avant toute écriture.
	const { data: fichesExistantes, error: e2 } = await supabase
		.from('worksheets')
		.select('title')
		.in(
			'title',
			fiches.map((f) => f.title)
		);
	if (e2) throw new Error(`Lecture des fiches impossible : ${e2.message}`);
	if (fichesExistantes && fichesExistantes.length > 0)
		throw new Error(`Fiche déjà présente : ${fichesExistantes.map((f) => f.title).join(', ')}`);
	for (const f of fiches) {
		const vf = validateCreateWorksheet({
			title: f.title,
			description: DESCRIPTION,
			type: 'assessment',
			config: CONFIG_FICHE,
			style_id: MODELE_FICHE_ELEVE,
			estimated_duration_minutes: DUREE_MIN,
			total_points: null,
			grades: GRADES
		});
		if (!vf.success)
			throw new Error(
				`Fiche ${f.sujet} : Zod refuse — ${vf.error.issues[0].path.join('.')} ${vf.error.issues[0].message}`
			);
		console.log(`\n  📄 ${f.title} — ${DUREE_MIN} min, sans calculatrice, sans barème`);
		for (const e of f.exos) {
			const sans = e.cadres.questions?.filter((l) => l === 0).length ?? 0;
			console.log(`     - ${e.title} (${sans} QCM sans cadre)`);
		}
	}

	if (!PUBLIER) {
		console.log('\n  Rendu Typst :');
		for (const f of fiches) rendreTypst(f);
		console.log('\nSimulation terminée — relancer avec --publier pour écrire.');
		return;
	}

	// --- Phase 2 : exercices et fiches, en gardant trace pour tout défaire -------
	const creesExercices: string[] = [];
	const creesFiches: string[] = [];
	try {
		for (const f of fiches) {
			const lignesFiche: { exercise_id: string; exercise_version_id: string }[] = [];
			for (const e of f.exos) {
				const { data, error } = await createExercise(supabase, donneesExercice(e) as never, auteur);
				if (error || !data)
					throw new Error(
						`« ${e.title} » : création refusée — ${error?.message ?? 'aucune ligne'}`
					);
				creesExercices.push(data.id);
				const version = await latestVersionId(supabase, data.id);
				if (!version) throw new Error(`« ${e.title} » : version 1 introuvable`);
				lignesFiche.push({ exercise_id: data.id, exercise_version_id: version });
				console.log(`  ✍️  Exercice « ${e.title} » : ${data.id}`);
			}

			const { data: fiche, error: ef } = await supabase
				.from('worksheets')
				.insert({
					title: f.title,
					description: DESCRIPTION,
					type: 'assessment',
					config: CONFIG_FICHE,
					status: 'draft',
					version: 1,
					style_id: MODELE_FICHE_ELEVE,
					estimated_duration_minutes: DUREE_MIN,
					total_points: null,
					grades: GRADES,
					created_by: auteur,
					school_id: ecole
				})
				.select('id')
				.single();
			if (ef || !fiche)
				throw new Error(`Fiche ${f.sujet} refusée : ${ef?.message ?? 'aucune ligne'}`);
			creesFiches.push(fiche.id);
			// La v1 prête est créée par le déclencheur `worksheets_first_version` (ADR 0050)
			const versionFiche = await editedWorksheetVersionId(supabase, fiche.id);
			if (!versionFiche) throw new Error(`Fiche ${f.sujet} : version 1 introuvable`);

			lignesFiche.forEach((l, i) => {
				const v = validateCreateWorksheetExercise({
					exercise_id: l.exercise_id,
					position: i + 1,
					variant_mode: 'none',
					section_id: null,
					points: null
				});
				if (!v.success)
					throw new Error(`Exercice de fiche refusé par Zod : ${v.error.issues[0].message}`);
				const c = answerFrameLinesSchema.safeParse(f.exos[i].cadres);
				if (!c.success) throw new Error(`Cadres refusés par Zod : ${c.error.issues[0].message}`);
			});
			const { data: ajoutees, error: ea } = await supabase
				.from('worksheet_exercises')
				.insert(
					lignesFiche.map((l, i) => {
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
							answer_frame_lines: toJson(f.exos[i].cadres),
							variant_mode: 'none',
							variant_config: {},
							custom_instructions: null,
							translations: null
						};
					})
				)
				.select('id');
			if (ea || ajoutees?.length !== lignesFiche.length)
				throw new Error(
					`Ajout d'exercices refusé (${ajoutees?.length ?? 0}/${lignesFiche.length}) : ${ea?.message ?? ''}`
				);
			console.log(`  ✍️  Fiche « ${f.title} » (${lignesFiche.length} exercices) : ${fiche.id}`);
		}
		if (ESSAI_LOCAL) {
			await verifierEssai(supabase, creesFiches);
			// Fin de l'essai : tout effacer par le même chemin qu'un échec
			throw new Error('essai local réussi');
		}
		console.log('\n✅ Terminé.');
	} catch (err) {
		// Rien de partiel : fiches (lignes en cascade), puis exercices neufs (versions en cascade).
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
