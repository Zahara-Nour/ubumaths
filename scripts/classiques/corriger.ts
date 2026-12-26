#!/usr/bin/env tsx

/**
 * Reporter en base les textes corrigés d'un chapitre déjà créé
 * ============================================================
 *
 * Après `pnpm classiques:creer --publier`, une correction se fait dans `data/fiches/classiques-<lot>/`,
 * puis ce script la reporte dans les exercices en base : énoncés et corrigés, deux langues. Rien
 * d'autre n'est écrit (ni titre, ni points, ni thèmes, ni fiche).
 *
 * Garde : le texte en base doit être celui du dossier au commit `--avant` (l'état créé). Un exercice
 * retouché depuis dans l'application, ou qui a plusieurs versions, arrête tout avant la première
 * écriture. Rejouable : un exercice déjà à jour est passé.
 *
 * Usage :
 *   pnpm tsx scripts/classiques/corriger.ts --avant <commit> <dossier>...               # simulation (prod)
 *   pnpm tsx scripts/classiques/corriger.ts --avant <commit> <dossier>... --local       # écrit en LOCAL
 *   pnpm tsx scripts/classiques/corriger.ts --avant <commit> <dossier>... --publier     # écrit en prod (David)
 */

import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, join, resolve } from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { saveExerciseWithVersion } from '#lib/server/exercise-versions.ts';
import type { Database } from '#lib/types/database.ts';
import { chargerChapitre, type Exercice, type Variation } from './plan.ts';

// Constantes

const PROJET_PROD = 'cnevnzsvixxpnurautls.';
const USAGE =
	'Usage : pnpm tsx scripts/classiques/corriger.ts --avant <commit> <dossier>... [--local | --publier]';

const args = process.argv.slice(2);
const LOCAL = args.includes('--local');
const PUBLIER = args.includes('--publier');
const iAvant = args.indexOf('--avant');
const AVANT = iAvant === -1 ? undefined : args[iAvant + 1];
const DOSSIERS = args.filter((a, i) => !a.startsWith('--') && (iAvant === -1 || i !== iAvant + 1));

// Functions

const exercicesDe = (dossier: string): Exercice[] =>
	chargerChapitre(dossier).fiches.flatMap((f) => f.exercices);

/** Les exercices du dossier tels qu'ils étaient au commit donné */
function exercicesAvant(dossier: string, commit: string): Exercice[] {
	const tmp = mkdtempSync(join(tmpdir(), 'classiques-'));
	try {
		const archive = execFileSync('git', ['archive', commit, `data/fiches/${basename(dossier)}`], {
			maxBuffer: 256 * 1024 * 1024
		});
		execFileSync('tar', ['-x', '-C', tmp], { input: archive });
		return exercicesDe(join(tmp, 'data/fiches', basename(dossier)));
	} finally {
		rmSync(tmp, { recursive: true, force: true });
	}
}

/** Les textes seuls : jsonb ne garde pas l'ordre des clés, isDeepStrictEqual l'ignore */
const pareilles = (a: unknown, b: Variation[]) =>
	isDeepStrictEqual(a, JSON.parse(JSON.stringify(b)));

async function main(): Promise<void> {
	if (!AVANT || DOSSIERS.length === 0 || (LOCAL && PUBLIER)) throw new Error(USAGE);
	config({ path: LOCAL ? '.env.local' : '.env', override: true, quiet: true });
	const url = process.env.PUBLIC_SUPABASE_URL ?? '';
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY ?? '';
	const hote = url ? new URL(url).hostname : '';
	const bonneBase = LOCAL
		? ['127.0.0.1', 'localhost'].includes(hote)
		: hote.startsWith(PROJET_PROD);
	if (!bonneBase || !cle) throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle, { auth: { persistSession: false } });
	console.log(`${PUBLIER || LOCAL ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	// Tout vérifier avant la première écriture
	const aEcrire: { id: string; version: string; titre: string; variations: Variation[] }[] = [];
	const refus: string[] = [];
	let dejaFaits = 0;
	for (const dossier of DOSSIERS.map((d) => resolve(d))) {
		const avant = new Map(exercicesAvant(dossier, AVANT).map((e) => [e.titre, e]));
		const changes = exercicesDe(dossier).filter(
			(e) => !isDeepStrictEqual(e.variations, avant.get(e.titre)?.variations)
		);
		console.log(`${basename(dossier)} : ${changes.length} exercice(s) corrigé(s)`);
		for (const e of changes) {
			const { data, error } = await supabase
				.from('exercises')
				.select('id, exercise_versions(id, variations)')
				.eq('title', e.titre);
			if (error) throw new Error(`Lecture de « ${e.titre} » : ${error.message}`);
			const ancien = avant.get(e.titre);
			const versions = data[0]?.exercise_versions ?? [];
			if (!ancien) refus.push(`« ${e.titre} » n'existait pas au commit ${AVANT}`);
			else if (data.length !== 1) refus.push(`« ${e.titre} » : ${data.length} exercice(s) en base`);
			else if (versions.length !== 1)
				refus.push(`« ${e.titre} » : ${versions.length} versions, à corriger à la main`);
			else if (pareilles(versions[0].variations, e.variations)) dejaFaits++;
			else if (!pareilles(versions[0].variations, ancien.variations))
				refus.push(`« ${e.titre} » a été retouché en base depuis sa création`);
			else
				aEcrire.push({
					id: data[0].id,
					version: versions[0].id,
					titre: e.titre,
					variations: e.variations
				});
		}
	}
	if (refus.length > 0) throw new Error(`Rien n'est écrit :\n  - ${refus.join('\n  - ')}`);

	console.log(`\n${aEcrire.length} à écrire, ${dejaFaits} déjà à jour`);
	for (const e of aEcrire) {
		console.log(`  ${e.titre}`);
		if (!PUBLIER && !LOCAL) continue;
		const ecrite = await saveExerciseWithVersion(
			supabase,
			e.id,
			{},
			{ variations: JSON.parse(JSON.stringify(e.variations)) },
			e.version
		);
		if (!pareilles(ecrite.variations, e.variations))
			throw new Error(`« ${e.titre} » : le texte relu n'est pas celui qui a été écrit`);
	}
	console.log(PUBLIER || LOCAL ? '\n✅ Terminé.' : '\nSimulation terminée, rien n’a été écrit.');
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
