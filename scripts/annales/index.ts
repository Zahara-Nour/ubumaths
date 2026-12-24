#!/usr/bin/env tsx
/**
 * Importe les annales du bac d'une année (`data/annales-bac/<année>/`) en exercices PRIVÉS
 * ========================================================================================
 *
 *   pnpm annales 2025                       # simulation sur la prod : lit, vérifie, n'écrit rien
 *   pnpm annales 2025 --publier             # écrit en prod (David seul)
 *   pnpm annales 2025 --locale [--publier]  # la même chose sur la base locale
 *
 * Relançable : une annale déjà en base (même sujet, même numéro) est sautée, jamais mise à jour.
 */
import { resolve } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import type { Database } from '#lib/types/database.ts';
import { importerAnnales, preparerImport } from './import';
import { lireAnnales } from './lecture';

const PROJET_PROD = 'cnevnzsvixxpnurautls';
/** Compte professeur qui possède les exercices, en prod */
const AUTEUR_PROD = '97c1d5e4-5fa0-44ce-be83-ed5467f3a424';

async function main() {
	const args = process.argv.slice(2);
	const options = args.filter((a) => a.startsWith('--'));
	const annee = args.find((a) => /^20\d{2}$/.test(a));
	const inconnue = options.find((o) => o !== '--publier' && o !== '--locale');
	if (!annee || inconnue || args.length !== options.length + 1)
		throw new Error('Usage : pnpm annales <année> [--locale] [--publier]');
	const publier = options.includes('--publier');
	const locale = options.includes('--locale');

	config({ path: locale ? '.env.local' : '.env', override: true, quiet: true });
	const url = process.env.PUBLIC_SUPABASE_URL;
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
	if (!url || !cle) throw new Error('PUBLIC_SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY manquants');
	const attendue = locale ? /^http:\/\/(127\.0\.0\.1|localhost):/ : new RegExp(PROJET_PROD);
	if (!attendue.test(url)) throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle, { auth: { persistSession: false } });

	const dossier = resolve(import.meta.dirname, '../../data/annales-bac', annee);
	const annales = lireAnnales(dossier);
	const plan = await preparerImport(supabase, annales);
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}`);
	console.log(`${annales.length} annales lues dans ${dossier}`);
	console.log(`  à créer : ${plan.aCreer.length} (privées)`);
	console.log(`  déjà en base, sautées : ${plan.dejaLa.length}`);
	if (plan.incompletes.length > 0)
		console.log(
			`  ⚠️  dont sans classement (import coupé ?) : ${plan.incompletes.join(', ')}\n      → supprimer ces exercices dans l'éditeur, puis relancer`
		);
	console.log(`  sujets d'examen à créer : ${plan.sujetsACreer.length}`);
	const sansPdf = plan.aCreer.filter((p) => p.annale.official === null).length;
	console.log(`  énoncés non comparés au sujet officiel : ${sansPdf}`);
	if (!publier) {
		console.log('\nRien écrit. Relancer avec --publier pour écrire.');
		return;
	}

	let auteur = AUTEUR_PROD;
	if (locale) {
		const { data, error } = await supabase
			.from('profiles')
			.select('id')
			.eq('role', 'teacher')
			.order('created_at')
			.limit(1);
		if (error || data.length !== 1) throw new Error('Aucun professeur dans la base locale');
		auteur = data[0].id;
	}
	const ids = await importerAnnales(supabase, plan, auteur, (base, id) =>
		console.log(`  ✓ ${base} (${id})`)
	);
	console.log(`\n${ids.length} annale(s) créée(s).`);
}

main().catch((e: unknown) => {
	console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exitCode = 1;
});
