/**
 * Retirer d'un MODÈLE de chapitre les séries que ses objectifs remplacent
 * ========================================================================
 *
 * Chantier `objectifs-chapitre`. Les séries sont nommées dans le fichier des objectifs
 * (`seriesRemplacees`). Le retrait passe par `retireTemplateElement`, la fonction de l'appli.
 * Les séries elles-mêmes ne sont PAS supprimées : seul leur rattachement au modèle s'en va.
 *
 * - Simulation par défaut ; `--publier` écrit. Relancer reprend ce qui reste.
 * - Refus si le modèle n'a pas encore ses objectifs, ou si un titre diffère du fichier.
 *
 *   pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/1_SPE-second-degre.json
 *
 * Base visée : `.env` (la PROD) ; en prod, l'écriture est lancée par David (`!`).
 */

import { createScriptClient, hasFlag } from '../relecture/common';
import { valeurArgument } from '../lib/lot-questions';
import { lireObjectifs, planRetrait } from '../lib/objectifs-chapitre';
import { retireTemplateElement } from '../../src/lib/server/template-content';

type Client = ReturnType<typeof createScriptClient>['supabase'];

async function lireRattachees(supabase: Client, modeleId: string) {
	const { data, error } = await supabase
		.from('chapter_series')
		.select('id, series_id, retired_at, series(title)')
		.eq('template_id', modeleId);
	if (error) throw new Error(`lecture des séries impossible — ${error.message}`);
	return (data ?? []).map((l) => ({
		id: l.id,
		series_id: l.series_id,
		retired_at: l.retired_at,
		title: l.series?.title ?? 'illisible'
	}));
}

async function main(): Promise<number> {
	const chemin = valeurArgument(process.argv, '--fichier');
	const publier = hasFlag('--publier');
	if (!chemin) {
		console.error(
			'Usage : pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier <fichier.json> [--publier]'
		);
		return 2;
	}
	const fichier = lireObjectifs(chemin);
	const modeleId = fichier.modeleDeChapitre.id;
	const { supabase, target } = createScriptClient(publier);
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — base ${target}\n`);

	const [modele, objectifs, series, rattachees] = await Promise.all([
		supabase.from('chapter_templates').select('title').eq('id', modeleId).maybeSingle(),
		supabase
			.from('chapter_checklist_items')
			.select('id')
			.eq('template_id', modeleId)
			.is('retired_at', null),
		supabase
			.from('series')
			.select('id, title')
			.in(
				'id',
				fichier.seriesRemplacees.map((s) => s.id)
			),
		lireRattachees(supabase, modeleId)
	]);
	for (const r of [modele, objectifs, series]) {
		if (r.error) throw new Error(`lecture impossible — ${r.error.message}`);
	}
	const { aRetirer, deja, refus } = planRetrait(
		fichier.seriesRemplacees,
		series.data ?? [],
		rattachees
	);
	if (modele.data?.title !== fichier.modeleDeChapitre.titre) {
		refus.push(`modèle de chapitre : la base dit « ${modele.data?.title ?? 'introuvable'} »`);
	}
	const nbObjectifs = objectifs.data?.length ?? 0;
	if (nbObjectifs < fichier.objectifs.length) {
		refus.push(
			`${nbObjectifs} objectif(s) en base sur ${fichier.objectifs.length} : les écrire avant`
		);
	}

	const partent = new Set(aRetirer.map((l) => l.id));
	const restent = rattachees.filter((l) => !l.retired_at && !partent.has(l.id));
	console.log(`Modèle de chapitre « ${fichier.modeleDeChapitre.titre} »\n\nÀ retirer :`);
	for (const l of aRetirer) console.log(`  - ${l.title}`);
	for (const t of deja) console.log(`  · ${t} (déjà retirée)`);
	console.log(`\nRestent (${restent.length}) :`);
	for (const l of restent) console.log(`  - ${l.title}`);
	console.log('');

	if (refus.length > 0) {
		for (const r of refus) console.error(`⛔ ${r}`);
		return 1;
	}
	if (!publier) {
		console.log(`✅ simulation : ${aRetirer.length} série(s) à retirer (--publier)`);
		return 0;
	}
	for (const l of aRetirer) {
		const { data, error } = await retireTemplateElement(modeleId, 'series', l.id, supabase);
		if (error) throw new Error(`« ${l.title} » : retrait impossible — ${error.message}`);
		console.log(
			data?.deleted
				? `✅ ${l.title}`
				: `⚠️  ${l.title} : retirée du modèle, encore publiée dans un chapitre de classe`
		);
	}
	const apres = planRetrait(
		fichier.seriesRemplacees,
		series.data ?? [],
		await lireRattachees(supabase, modeleId)
	);
	if (apres.aRetirer.length > 0) {
		throw new Error(`${apres.aRetirer.length} série(s) encore rattachée(s)`);
	}
	console.log(`\n✅ ${aRetirer.length} série(s) retirée(s), relues en base`);
	return 0;
}

main().then(
	(code) => process.exit(code),
	(e: unknown) => {
		console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
		process.exit(1);
	}
);
