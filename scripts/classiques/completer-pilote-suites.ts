#!/usr/bin/env tsx

/**
 * Complète les 17 exercices du pilote « Suites » (1re spé), créés sans thème ni titre anglais
 * ============================================================================================
 *
 * Le script du pilote (2026-12-24) ne posait ni les thèmes (ADR 0058 : sans eux, le filtre Thèmes
 * ne trouve pas l'exercice) ni le titre anglais. Les valeurs sont celles du dossier
 * `data/fiches/classiques-1spe-suites/`, que `pnpm classiques:creer` pose désormais lui-même.
 *
 * Un exercice qui n'a aucun thème, ou seulement « Suites » (posé par la migration d'annales-bac),
 * reçoit ceux du dossier en plus. Tout autre choix de thèmes, ou un titre anglais déjà saisi, reste.
 * Rejouable : un second passage ne trouve plus rien à faire.
 *
 * Usage :
 *   pnpm tsx scripts/classiques/completer-pilote-suites.ts             # simulation (prod, lecture)
 *   pnpm tsx scripts/classiques/completer-pilote-suites.ts --publier   # écrit en prod (David)
 */

import { join } from 'node:path';
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { listExerciseThemeIds, setExerciseThemes } from '#lib/server/exercise-themes.ts';
import type { Database } from '#lib/types/database.ts';
import { chargerChapitre } from './plan.ts';

const PUBLIER = process.argv.includes('--publier');
const PROJET_PROD = 'cnevnzsvixxpnurautls.';
const DOSSIER = join(import.meta.dirname, '../../data/fiches/classiques-1spe-suites');

const estObjet = (x: unknown): x is Record<string, unknown> =>
	typeof x === 'object' && x !== null && !Array.isArray(x);

async function main(): Promise<void> {
	config({ path: '.env', override: true, quiet: true });
	const url = process.env.PUBLIC_SUPABASE_URL ?? '';
	const cle = process.env.SUPABASE_SERVICE_ROLE_KEY ?? '';
	if (!url || !cle || !new URL(url).hostname.startsWith(PROJET_PROD))
		throw new Error(`Base inattendue : ${url}`);
	const supabase = createClient<Database>(url, cle, { auth: { persistSession: false } });
	console.log(`${PUBLIER ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — ${url}\n`);

	const chapitre = chargerChapitre(DOSSIER);
	const attendus = chapitre.fiches.flatMap((f) => f.exercices);
	const { data: exercices, error } = await supabase
		.from('exercises')
		.select('id, title, translations')
		.in(
			'title',
			attendus.map((e) => e.titre)
		);
	if (error) throw new Error(`Lecture des exercices impossible : ${error.message}`);
	const { data: themes, error: et } = await supabase
		.from('exercise_themes')
		.select('id, name')
		.is('archived_at', null);
	if (et) throw new Error(`Lecture des thèmes impossible : ${et.message}`);

	const suites = themes.find((t) => t.name === 'Suites');
	if (!suites) throw new Error('Thème « Suites » introuvable');

	// Tout retrouver avant la première écriture
	const prevus = await Promise.all(
		attendus.map(async (e) => {
			const trouves = exercices.filter((x) => x.title === e.titre);
			if (trouves.length !== 1) throw new Error(`« ${e.titre} » : ${trouves.length} trouvé(s)`);
			const ids = e.themes.map((nom) => {
				const theme = themes.find((t) => t.name === nom);
				if (!theme) throw new Error(`Thème « ${nom} » introuvable`);
				return theme.id;
			});
			const poses = await listExerciseThemeIds(supabase, trouves[0].id);
			const aCompleter = poses.every((id) => id === suites.id);
			const voulus = [...new Set([...poses, ...ids])];
			const actuelles = estObjet(trouves[0].translations) ? trouves[0].translations : {};
			const en = estObjet(actuelles.en) ? actuelles.en : {};
			return {
				id: trouves[0].id,
				titre: e.titre,
				noms: e.themes.join(', '),
				titreEn: e.titreEn,
				themes: aCompleter && voulus.length > poses.length ? voulus : null,
				translations: en.title ? null : { ...actuelles, en: { ...en, title: e.titreEn } }
			};
		})
	);

	for (const p of prevus) {
		const quoi = [p.themes && p.noms, p.translations && `[${p.titreEn}]`].filter(Boolean);
		console.log(`  ${p.titre} → ${quoi.join(' · ') || 'rien à faire'}`);
		if (!PUBLIER) continue;
		if (p.themes) {
			const change = await setExerciseThemes(supabase, p.id, p.themes);
			if (!change.ok) throw new Error(`${p.titre}, thèmes : ${change.message}`);
		}
		if (p.translations) {
			const { data, error: eu } = await supabase
				.from('exercises')
				.update({ translations: p.translations })
				.eq('id', p.id)
				.select('id');
			if (eu || data.length !== 1)
				throw new Error(`${p.titre}, titre anglais : ${eu?.message ?? 'aucune ligne'}`);
		}
	}
	console.log(PUBLIER ? '\n✅ Terminé.' : '\nSimulation terminée, rien n’a été écrit.');
}

main().catch((e) => {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
});
