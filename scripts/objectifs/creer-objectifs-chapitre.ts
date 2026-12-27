/**
 * Écrire les objectifs d'un chapitre dans son MODÈLE de chapitre
 * ===============================================================
 *
 * Chantier `objectifs-chapitre`. Le fichier (`scripts/objectifs/chapitres/<nom>.json`, forme dans
 * `scripts/lib/objectifs-chapitre.ts`) donne les objectifs, leur groupe et leurs deux listes de
 * modèles, « M'entraîner » et « Me tester ».
 *
 * - Simulation par défaut : tous les contrôles sont joués, rien n'est écrit.
 * - `--publier` : écrit TOUS les objectifs par une seule insertion (tout ou rien), puis relit.
 * - Le modèle de chapitre a déjà des objectifs → rien n'est écrit : le script dit seulement ce qui
 *   diffère du fichier. Une relance ne fait donc jamais de doublon.
 * - La base diffuse les objectifs, NON publiés, dans les chapitres liés au modèle (ADR 0029).
 *
 *   pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/1_SPE-second-degre.json
 *   pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier … --publier
 *
 * Base visée : `.env` (la PROD) ; en prod, l'écriture est lancée par David (`!`).
 */

import { createScriptClient, hasFlag } from '../relecture/common';
import { valeurArgument } from '../lib/lot-questions';
import {
	controlerModelesObjectifs,
	ecartsObjectifs,
	lignesObjectifs,
	lireObjectifs
} from '../lib/objectifs-chapitre';

type Client = ReturnType<typeof createScriptClient>['supabase'];

/** Les tables qu'une section range (miroir de `CONTENT_TABLES`, `server/chapter-sections.ts`) */
const TABLES_DE_SECTION = [
	'chapter_documents',
	'chapter_exercises',
	'chapter_checklist_items',
	'chapter_worksheets',
	'chapter_series',
	'chapter_blockly_exercises'
] as const;

const COLONNES =
	'content, group_name, practice_template_ids, test_template_ids, display_order, section_id, retired_at';

async function lireObjectifsEnBase(supabase: Client, modeleId: string) {
	const { data, error } = await supabase
		.from('chapter_checklist_items')
		.select(COLONNES)
		.eq('template_id', modeleId);
	if (error) throw new Error(`lecture des objectifs impossible — ${error.message}`);
	return data ?? [];
}

/** `section_order` est partagé par tous les contenus : le dernier rang se cherche partout */
async function rangSuivant(supabase: Client, sectionId: string): Promise<number> {
	const rangs = await Promise.all(
		TABLES_DE_SECTION.map(async (table) => {
			const { data, error } = await supabase
				.from(table)
				.select('section_order')
				.eq('section_id', sectionId)
				.order('section_order', { ascending: false })
				.limit(1);
			if (error) throw new Error(`rang illisible (${table}) — ${error.message}`);
			return data?.[0]?.section_order ?? -1;
		})
	);
	return Math.max(...rangs) + 1;
}

async function main(): Promise<number> {
	const chemin = valeurArgument(process.argv, '--fichier');
	const publier = hasFlag('--publier');
	if (!chemin) {
		console.error(
			'Usage : pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier <fichier.json> [--publier]'
		);
		return 2;
	}
	const fichier = lireObjectifs(chemin);
	const { supabase, target } = createScriptClient(publier);
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — base ${target}\n`);

	const ids = [
		...new Set(
			fichier.objectifs.flatMap((o) => [...o.entrainer, ...o.tester].map((m) => m.templateId))
		)
	];
	const modeleId = fichier.modeleDeChapitre.id;
	const [modele, sections, modeles, enBase] = await Promise.all([
		supabase.from('chapter_templates').select('title').eq('id', modeleId).maybeSingle(),
		supabase.from('chapter_sections').select('id, title').eq('template_id', modeleId),
		supabase.from('question_templates').select('id, title, status').in('id', ids),
		lireObjectifsEnBase(supabase, modeleId)
	]);
	for (const r of [modele, sections, modeles]) {
		if (r.error) throw new Error(`lecture impossible — ${r.error.message}`);
	}

	const refus = controlerModelesObjectifs(fichier.objectifs, modeles.data ?? []);
	if (modele.data?.title !== fichier.modeleDeChapitre.titre) {
		refus.push(`modèle de chapitre : la base dit « ${modele.data?.title ?? 'introuvable'} »`);
	}
	const trouvees = (sections.data ?? []).filter((s) => s.title === fichier.section);
	if (!fichier.section) refus.push('section à choisir dans le fichier (champ « section »)');
	else if (trouvees.length !== 1) {
		refus.push(`section « ${fichier.section} » : ${trouvees.length} trouvée(s), 1 attendue`);
	}

	let groupe = '';
	for (const [i, o] of fichier.objectifs.entries()) {
		if (o.group_name !== groupe) console.log(`\n${(groupe = o.group_name)}`);
		console.log(
			`  ${String(i + 1).padStart(2)}. ${o.content} — ${o.entrainer.length} / ${o.tester.length}`
		);
	}
	console.log(`\n${fichier.objectifs.length} objectifs, ${ids.length} modèles de questions\n`);

	if (refus.length > 0) {
		for (const r of refus) console.error(`⛔ ${r}`);
		console.error(`\n⛔ ${refus.length} refus, rien n'est écrit`);
		return 1;
	}
	const sectionId = trouvees[0].id;
	if (enBase.length > 0) {
		const ecarts = ecartsObjectifs(fichier, sectionId, enBase);
		for (const e of ecarts) console.warn(`⚠️  ${e}`);
		console.log(
			ecarts.length === 0
				? '✅ les objectifs sont déjà en base, conformes au fichier'
				: `⛔ le modèle a déjà ${enBase.length} objectif(s) : rien n'est écrit, à corriger dans l'appli`
		);
		return ecarts.length === 0 ? 0 : 1;
	}
	if (!publier) {
		console.log('✅ simulation : prêt à écrire (--publier)');
		return 0;
	}

	const lignes = lignesObjectifs(fichier, sectionId, await rangSuivant(supabase, sectionId));
	const { data, error } = await supabase
		.from('chapter_checklist_items')
		.insert(lignes)
		.select('id');
	if (error) {
		// Une coupure après la validation rend aussi une erreur : ne pas affirmer que rien n'est écrit
		throw new Error(
			`écriture en échec, relancer sans --publier pour voir l'état de la base — ${error.message}`
		);
	}
	console.log(`${data.length} ligne(s) insérée(s), relecture…`);
	const ecarts = ecartsObjectifs(fichier, sectionId, await lireObjectifsEnBase(supabase, modeleId));
	if (data.length !== lignes.length || ecarts.length > 0) {
		for (const e of ecarts) console.error(`⛔ ${e}`);
		throw new Error(`${data.length} ligne(s) écrite(s) sur ${lignes.length}, relecture à voir`);
	}
	console.log(`✅ ${data.length} objectifs écrits et relus`);
	return 0;
}

main().then(
	(code) => process.exit(code),
	(e: unknown) => {
		console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
		process.exit(1);
	}
);
