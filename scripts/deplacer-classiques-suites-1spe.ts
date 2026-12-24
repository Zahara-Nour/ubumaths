#!/usr/bin/env tsx
/**
 * Déplace les dix « Grands classiques » de Suites (1re spé) de la fiche « Suites · Applications »
 * vers une fiche à part, « Suites · Grands classiques » (David, 2026-12-24 : 5 pages de plus, la
 * fiche Applications devenait trop longue pour être distribuée sur papier).
 *
 * Aucun exercice n'est créé, modifié ni supprimé : seules leurs lignes de fiche changent de fiche,
 * avec leurs réglages. La nouvelle fiche est complète et relue AVANT que l'ancienne section soit
 * retirée ; un échec avant ce retrait supprime la nouvelle fiche.
 *
 * À lancer après la migration 20261224122645 et le déploiement du code qui connaît la catégorie.
 *
 * Usage :
 *   pnpm tsx scripts/deplacer-classiques-suites-1spe.ts                 # simulation (prod, lecture)
 *   pnpm tsx scripts/deplacer-classiques-suites-1spe.ts --essai-local   # décor et déplacement en LOCAL, puis défait
 *   pnpm tsx scripts/deplacer-classiques-suites-1spe.ts --publier       # écrit en prod (David)
 */

import { execFileSync } from 'node:child_process';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import {
	applyClassification,
	prepareClassification
} from '#lib/server/worksheets/worksheet-classification.ts';
import type { Database } from '#lib/types/database.ts';

type SB = SupabaseClient<Database>;
type Ligne = Database['public']['Tables']['worksheet_exercises']['Row'];
type Fiche = Database['public']['Tables']['worksheets']['Row'];

const PUBLIER = process.argv.includes('--publier');
const ESSAI_LOCAL = process.argv.includes('--essai-local');
if (ESSAI_LOCAL && PUBLIER) throw new Error('--essai-local ou --publier, pas les deux');
config({ path: ESSAI_LOCAL ? '.env.local' : '.env' });

const PROJET_PROD = 'cnevnzsvixxpnurautls.';
const FICHE_SOURCE = '2d043bf5-c148-4532-87b8-92ab1814b5bb';
const TITRE_SOURCE = 'Suites · Applications';
const SECTION_SOURCE = 'Grands classiques';
const TITRE_CIBLE = 'Suites · Grands classiques';
const TITRE_CIBLE_EN = 'Sequences · Great classics';
const DESCRIPTION =
	'Des problèmes célèbres, plus longs que ceux de la fiche Applications. Les outils du programme suffisent.';
const DESCRIPTION_EN =
	'Famous problems, longer than those on the Applications worksheet. The tools of the syllabus are enough.';

/** Sections de la nouvelle fiche, et leurs exercices dans l'ordre */
const SECTIONS = [
	{
		titre: 'Des figures qui se répètent',
		en: 'Repeating figures',
		exercices: ['Le flocon de Koch', 'Le triangle de Sierpiński', 'Des carrés emboîtés']
	},
	{
		titre: 'Compter et additionner',
		en: 'Counting and adding up',
		exercices: ['Les poignées de main', 'Les tours de Hanoï', 'Sommes des carrés et des cubes']
	},
	{
		titre: 'Modéliser une évolution',
		en: 'Modelling a change over time',
		exercices: ['Les lapins de Fibonacci', 'Rembourser un emprunt']
	},
	{
		titre: 'Paradoxe et énigme',
		en: 'A paradox and a puzzle',
		exercices: ['Achille et la tortue', 'La suite de Syracuse']
	}
];
const TITRES = SECTIONS.flatMap((s) => s.exercices);

// ============================================================================
// LECTURE
// ============================================================================

type Source = { fiche: Fiche; sectionId: string; lignes: Map<string, Ligne> };

/** La section à déplacer : fiche brouillon jamais donnée, exactement les dix exercices attendus */
async function lireSource(supabase: SB, id: string): Promise<Source> {
	const { data: fiche, error } = await supabase
		.from('worksheets')
		.select('*')
		.eq('id', id)
		.maybeSingle();
	if (error || !fiche) throw new Error(`Fiche source illisible : ${error?.message ?? 'absente'}`);
	if (fiche.title !== TITRE_SOURCE || fiche.status !== 'draft')
		throw new Error(`Fiche source inattendue : « ${fiche.title} », ${fiche.status}`);
	const { count, error: ea } = await supabase
		.from('worksheet_assignments')
		.select('id', { count: 'exact', head: true })
		.eq('worksheet_id', id);
	if (ea || count !== 0)
		throw new Error(`Fiche source déjà donnée (${count ?? '?'}) : ne pas la modifier`);
	const { data: sections, error: es } = await supabase
		.from('worksheet_sections')
		.select('id')
		.eq('worksheet_id', id)
		.eq('title', SECTION_SOURCE);
	if (es || sections.length !== 1)
		throw new Error(
			`Section « ${SECTION_SOURCE} » : ${es?.message ?? `${sections?.length} lue(s)`}`
		);
	const sectionId = sections[0].id;
	const { data: lignes, error: el } = await supabase
		.from('worksheet_exercises')
		.select('*, exercises!inner(title)')
		.eq('section_id', sectionId);
	if (el) throw new Error(`Lignes illisibles : ${el.message}`);
	const parTitre = new Map(
		lignes.map(({ exercises, ...ligne }) => [exercises.title ?? '', ligne as Ligne])
	);
	const manquants = TITRES.filter((t) => !parTitre.has(t));
	const enTrop = [...parTitre.keys()].filter((t) => !TITRES.includes(t));
	if (lignes.length !== TITRES.length || manquants.length || enTrop.length)
		throw new Error(
			`Section modifiée depuis sa création — absents : ${manquants.join(', ') || 'aucun'} ; en trop : ${enTrop.join(', ') || 'aucun'}`
		);
	// Retirer une ligne efface en cascade ses exclusions de déclinaison et ses signalements
	const { count: declinaisons, error: ed } = await supabase
		.from('worksheet_tracks')
		.select('id', { count: 'exact', head: true })
		.eq('worksheet_id', id);
	if (ed || declinaisons !== 1)
		throw new Error(`Fiche source à ${declinaisons ?? '?'} déclinaisons : ne pas la modifier`);
	const { count: signalements, error: er } = await supabase
		.from('worksheet_error_reports')
		.select('id', { count: 'exact', head: true })
		.in(
			'worksheet_exercise_id',
			lignes.map((l) => l.id)
		);
	if (er || signalements !== 0)
		throw new Error(`Exercices signalés par des élèves (${signalements ?? '?'}) : à traiter avant`);
	return { fiche, sectionId, lignes: parTitre };
}

/**
 * Le site en prod connaît-il la catégorie ? Sinon son schéma de réponse refuse la fiche, et toute la
 * liste des fiches du prof répond 500.
 */
function verifierDeploiement(): void {
	const git = (...args: string[]) =>
		execFileSync('git', args, { cwd: import.meta.dirname, encoding: 'utf8' });
	git('fetch', '--quiet', 'origin', 'production');
	const code = git('show', 'FETCH_HEAD:src/lib/worksheets/worksheet-title.ts');
	if (code.includes("'classics'")) return;
	const message =
		'Le code en prod ne connaît pas « Grands classiques » : faire `pnpm deploy:prod` avant';
	if (PUBLIER) throw new Error(message);
	console.warn(`  ⚠️ ${message}\n`);
}

/** La fiche cible n'existe pas encore */
async function verifierCible(supabase: SB): Promise<void> {
	const { data, error } = await supabase.from('worksheets').select('id').eq('title', TITRE_CIBLE);
	if (error) throw new Error(`Lecture des fiches impossible : ${error.message}`);
	if (data.length) throw new Error(`Fiche « ${TITRE_CIBLE} » déjà présente`);
}

async function lireNotions(supabase: SB, id: string): Promise<string[]> {
	const { data, error } = await supabase
		.from('worksheet_classifications')
		.select('node_id')
		.eq('worksheet_id', id)
		.order('position');
	if (error || !data.length)
		throw new Error(`Notions de la fiche source illisibles : ${error?.message ?? 'aucune'}`);
	return data.map((n) => n.node_id);
}

// ============================================================================
// ÉCRITURE
// ============================================================================

/** Crée la fiche cible ; `noter` reçoit son id, pour pouvoir défaire */
async function creerCible(
	supabase: SB,
	source: Source,
	notions: string[],
	noter: (id: string) => void
): Promise<string> {
	const f = source.fiche;
	// Noté avant l'insertion : si la réponse se perd, le nettoyage atteint quand même la fiche
	const id = crypto.randomUUID();
	noter(id);
	const { data: fiche, error } = await supabase
		.from('worksheets')
		.insert({
			id,
			title: TITRE_CIBLE,
			description: DESCRIPTION,
			type: 'worksheet',
			config: f.config,
			translations: { en: { title: TITRE_CIBLE_EN, description: DESCRIPTION_EN } },
			status: 'draft',
			version: 1,
			style_id: f.style_id,
			grades: f.grades,
			created_by: f.created_by,
			school_id: f.school_id
		})
		.select('id, type, category, custom_title')
		.single();
	if (error || !fiche) throw new Error(`Fiche « ${TITRE_CIBLE} » refusée : ${error?.message}`);
	const plan = await prepareClassification(supabase, fiche, {
		category: 'classics',
		custom_title: false,
		notions
	});
	if (!plan.ok) throw new Error(`Classement refusé : ${plan.message}`);
	const apres = await applyClassification(supabase, fiche.id, plan, plan.update);
	if (apres.title !== TITRE_CIBLE || apres.category !== 'classics')
		throw new Error(`Titre ou catégorie inattendus : « ${apres.title} », ${apres.category}`);

	for (const [i, s] of SECTIONS.entries()) {
		const { data: section, error: es } = await supabase
			.from('worksheet_sections')
			// `line_id` et la version sont posés par le déclencheur `worksheet_line_default_version`
			.insert({
				worksheet_id: fiche.id,
				title: s.titre,
				instructions: null,
				translations: { en: { title: s.en } },
				position: i + 1
			} as never)
			.select('id')
			.single();
		if (es || !section) throw new Error(`Section « ${s.titre} » refusée : ${es?.message}`);
		const lignes = s.exercices.map((titre, rang) => {
			const ancienne = source.lignes.get(titre);
			if (!ancienne) throw new Error(`« ${titre} » : ligne introuvable`);
			// Tous les réglages suivent ; identité, fiche, version et place sont neuves
			const {
				id: _id,
				line_id: _ligne,
				worksheet_version_id: _version,
				created_at: _cree,
				updated_at: _modifie,
				...reglages
			} = ancienne;
			return { ...reglages, worksheet_id: fiche.id, section_id: section.id, position: rang + 1 };
		});
		const { data: ecrites, error: el } = await supabase
			.from('worksheet_exercises')
			.insert(lignes as never)
			.select('id');
		if (el || ecrites.length !== lignes.length)
			throw new Error(`« ${s.titre} » : ${el?.message ?? `${ecrites?.length} ligne(s) écrite(s)`}`);
	}
	return fiche.id;
}

/** La nouvelle fiche contient les dix mêmes exercices, dans les mêmes versions */
async function relireCible(supabase: SB, id: string, source: Source): Promise<void> {
	const { data, error } = await supabase
		.from('worksheet_exercises')
		.select('exercise_id, exercise_version_id, section_id')
		.eq('worksheet_id', id);
	if (error) throw new Error(`Relecture impossible : ${error.message}`);
	const cle = (l: { exercise_id: string; exercise_version_id: string }) =>
		`${l.exercise_id}/${l.exercise_version_id}`;
	const lues = data.map(cle).toSorted().join();
	if (lues !== [...source.lignes.values()].map(cle).toSorted().join())
		throw new Error('La nouvelle fiche ne contient pas les mêmes exercices');
	if (data.some((l) => !l.section_id)) throw new Error('Exercice sans section');
}

/** Retire les dix lignes, puis leur section vide. Rend un avertissement si la section reste */
async function viderSource(supabase: SB, source: Source): Promise<string | null> {
	const ids = [...source.lignes.values()].map((l) => l.id);
	const { data, error } = await supabase
		.from('worksheet_exercises')
		.delete()
		.in('id', ids)
		.select('id');
	// Une seule requête, donc tout ou rien : zéro ligne retirée = la source est intacte
	if (error || data.length === 0)
		throw new Error(`Lignes de la fiche source non retirées : ${error?.message ?? 'aucune'}`);
	const restent = data.length === ids.length ? '' : `${ids.length - data.length} ligne(s), `;
	const { data: section, error: es } = await supabase
		.from('worksheet_sections')
		.delete()
		.eq('id', source.sectionId)
		.select('id');
	if (es || section.length !== 1 || restent)
		return `${restent}section « ${SECTION_SOURCE} » à vérifier dans « ${TITRE_SOURCE} » (${es?.message ?? `${section?.length ?? 0} retirée`})`;
	return null;
}

async function supprimer(supabase: SB, table: 'worksheets' | 'exercises', ids: string[]) {
	if (!ids.length) return;
	const { error } = await supabase.from(table).delete().in('id', ids);
	// Compter ce qui reste, pas ce qui part : la fiche a pu ne jamais être créée
	const { count, error: ec } = await supabase
		.from(table)
		.select('id', { count: 'exact', head: true })
		.in('id', ids);
	if (error || ec || count !== 0)
		throw new Error(
			`${table} à supprimer à la main : ${ids.join(' ')} (${(error ?? ec)?.message ?? `${count} reste(nt)`})`
		);
}

async function deplacer(supabase: SB, source: Source, notions: string[]): Promise<string> {
	let creee: string | null = null;
	let retraitTente = false;
	try {
		const id = await creerCible(supabase, source, notions, (n) => (creee = n));
		await relireCible(supabase, id, source);
		retraitTente = true;
		const reste = await viderSource(supabase, source);
		if (reste) console.warn(`  ⚠️ ${reste}`);
		return id;
	} catch (err) {
		const message = err instanceof Error ? err.message : String(err);
		if (!creee) throw new Error(`${message} — rien n'a été écrit`);
		// Réponse perdue pendant le retrait : ne supprimer la nouvelle fiche que si la source est intacte
		if (retraitTente) {
			const { count, error } = await supabase
				.from('worksheet_exercises')
				.select('id', { count: 'exact', head: true })
				.eq('section_id', source.sectionId);
			if (error || count !== TITRES.length)
				throw new Error(
					`${message} — nouvelle fiche GARDÉE (${creee}) : l'ancienne section a ${count ?? '?'} exercices`
				);
		}
		await supprimer(supabase, 'worksheets', [creee]).catch((e: unknown) => {
			throw new Error(`${message} — ${e instanceof Error ? e.message : String(e)}`);
		});
		throw new Error(`${message} — tout a été défait`);
	}
}

// ============================================================================
// ESSAI LOCAL
// ============================================================================

/** Décor : une fiche Applications d'essai, avec une section témoin et les dix exercices */
async function essaiLocal(supabase: SB): Promise<void> {
	const exercices: string[] = [];
	const fiches: string[] = [];
	try {
		const { data: prof } = await supabase
			.from('profiles')
			.select('id')
			.in('role', ['teacher', 'admin'])
			.limit(1)
			.single();
		const { data: notions } = await supabase
			.from('classification_nodes')
			.select('id, name')
			.in('name', ['Généralités sur les suites', 'Suites arithmétiques', 'Suites géométriques'])
			.is('archived_at', null);
		if (!prof || notions?.length !== 3) throw new Error('Décor local : prof ou notions absents');
		const { data: fiche, error } = await supabase
			.from('worksheets')
			.insert({ title: TITRE_SOURCE, type: 'worksheet', grades: ['1_SPE'], created_by: prof.id })
			.select('id')
			.single();
		if (error) throw new Error(`Décor local : ${error.message}`);
		fiches.push(fiche.id);
		const { error: en } = await supabase
			.from('worksheet_classifications')
			.insert(notions.map((n, position) => ({ worksheet_id: fiche.id, node_id: n.id, position })));
		if (en) throw new Error(`Décor local, notions : ${en.message}`);
		const { createExercise } = await import('#lib/server/exercises.ts');
		const { latestVersionId } = await import('#lib/server/exercise-versions.ts');
		for (const [position, titre] of ['Témoin', SECTION_SOURCE].entries()) {
			const { data: section, error: es } = await supabase
				.from('worksheet_sections')
				.insert({ worksheet_id: fiche.id, title: titre, position } as never)
				.select('id')
				.single();
			if (es) throw new Error(`Décor local, section : ${es.message}`);
			for (const [rang, t] of (position ? TITRES : ['Témoin']).entries()) {
				const { data: exo, error: ee } = await createExercise(
					supabase,
					{
						title: t,
						topic: 'Suites',
						category: 'application',
						grades: ['1_SPE'],
						tags: [],
						is_public: false,
						variations: [{ label: 'guided', statement_md: t, solution_md: t, hints: [] }]
					} as never,
					prof.id
				);
				if (ee || !exo) throw new Error(`Décor local, « ${t} » : ${ee?.message}`);
				exercices.push(exo.id);
				const { error: el } = await supabase.from('worksheet_exercises').insert({
					worksheet_id: fiche.id,
					exercise_id: exo.id,
					exercise_version_id: await latestVersionId(supabase, exo.id),
					section_id: section.id,
					position: rang,
					// Réglage non standard : il doit suivre l'exercice
					is_essential: t === TITRES[0]
				} as never);
				if (el) throw new Error(`Décor local, ligne : ${el.message}`);
			}
		}

		const source = await lireSource(supabase, fiche.id);
		fiches.push(await deplacer(supabase, source, await lireNotions(supabase, fiche.id)));
		const lignes = async (id: string) =>
			(await supabase.from('worksheet_exercises').select('is_essential').eq('worksheet_id', id))
				.data ?? [];
		const [avant, apres] = [await lignes(fiches[0]), await lignes(fiches[1])];
		if (
			avant.length !== 1 ||
			apres.length !== 10 ||
			apres.filter((l) => l.is_essential).length !== 1
		)
			throw new Error(`Essai raté : ${avant.length} et ${apres.length} lignes`);
		console.log('  ✓ source : le témoin seul ; nouvelle fiche : 10 exercices, réglage suivi');
	} finally {
		await supprimer(supabase, 'worksheets', fiches);
		await supprimer(supabase, 'exercises', exercices);
	}
	console.log('\n✅ essai local réussi — tout a été défait');
}

// ============================================================================
// PROGRAMME
// ============================================================================

async function main(): Promise<void> {
	const url = process.env.PUBLIC_SUPABASE_URL ?? '';
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY ?? '';
	if (!url || !cle) throw new Error('PUBLIC_SUPABASE_URL ou SUPABASE_SERVICE_ROLE_KEY absente');
	const hote = new URL(url).hostname;
	if (ESSAI_LOCAL ? hote !== '127.0.0.1' : !hote.startsWith(PROJET_PROD))
		throw new Error(`Base inattendue : ${hote}`);
	const mode = PUBLIER ? '✍️  ÉCRITURE' : ESSAI_LOCAL ? '🧪 ESSAI LOCAL' : '🔍 SIMULATION';
	console.log(`${mode} — ${url}\n`);
	const supabase = createClient<Database>(url, cle, { auth: { persistSession: false } });

	await verifierCible(supabase);
	if (ESSAI_LOCAL) return essaiLocal(supabase);
	verifierDeploiement();

	const source = await lireSource(supabase, FICHE_SOURCE);
	const notions = await lireNotions(supabase, FICHE_SOURCE);
	console.log(`  « ${TITRE_CIBLE} » (${notions.length} notions)`);
	for (const s of SECTIONS) console.log(`    ${s.titre} : ${s.exercices.join(' · ')}`);
	console.log(`  ✓ les ${TITRES.length} exercices sont bien dans « ${TITRE_SOURCE} »`);
	if (!PUBLIER) {
		console.log('\nSimulation terminée, rien n’a été écrit.');
		return;
	}
	const id = await deplacer(supabase, source, notions);
	console.log(`\n✅ Fiche « ${TITRE_CIBLE} » : ${id} ; section retirée de « ${TITRE_SOURCE} ».`);
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
