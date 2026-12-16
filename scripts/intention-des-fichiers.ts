/**
 * Recaler l'intention des fichiers de modèles sur la base (chantier `intention-modele`, PR 3, R3)
 * ===============================================================================================
 *
 * ⚠️ SIMULATION PAR DÉFAUT : aucun fichier n'est écrit sans `--ecrire`. La base n'est que LUE.
 *
 * À lancer APRÈS le `db:migrate` qui remplit `options.intent` en prod, contre la base de
 * `.env` (prod). Pour chaque fichier de `scripts/questions/**` et des modèles réels de
 * `/dev/carte-question` : intention de la base recopiée, ancien marqueur `courseQuestion`
 * retiré (règle : `scripts/lib/intention-fichier.ts`).
 *
 * Usage :
 *   pnpm tsx scripts/intention-des-fichiers.ts            (simulation : compte et liste)
 *   pnpm tsx scripts/intention-des-fichiers.ts --ecrire   (écrit, puis `pnpm format` des fichiers listés)
 *
 * Les fichiers écrits sont listés dans `data/intention-modele/fichiers-ecrits.txt`.
 */

import { globSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { isTemplateIntent } from '../src/lib/questions/template-intent.ts';
import { syncIntentFile, type BaseIntent } from './lib/intention-fichier.ts';
import { createScriptClient, hasFlag } from './relecture/common.ts';

// Constantes

const PATTERNS = [
	'scripts/questions/**/*.json',
	'src/routes/(protected)/dev/carte-question/modeles-reels/*.json'
];
const WRITTEN_LIST = 'data/intention-modele/fichiers-ecrits.txt';
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
/** 100 UUID par `.in(…)` : l'adresse reste loin des limites des passerelles */
const CHUNK = 100;

// Fonctions

function fileId(text: string): string | null {
	try {
		const id = (JSON.parse(text) as { id?: unknown }).id;
		return typeof id === 'string' && UUID.test(id) ? id : null;
	} catch {
		return null;
	}
}

async function main(): Promise<void> {
	const write = hasFlag('--ecrire');
	const { supabase, target } = createScriptClient(false);
	console.log(`Base lue : ${target}${write ? '' : ' — SIMULATION (rien écrit)'}`);

	const files = PATTERNS.flatMap((p) => globSync(p)).sort();
	const texts = new Map(files.map((f) => [f, readFileSync(f, 'utf8')]));
	const ids = [
		...new Set(files.map((f) => fileId(texts.get(f) ?? '')).filter((id) => id !== null))
	];

	const intents = new Map<string, BaseIntent>();
	for (let i = 0; i < ids.length; i += CHUNK) {
		const { data, error } = await supabase
			.from('question_templates')
			.select('id, options')
			.in('id', ids.slice(i, i + CHUNK));
		if (error) throw new Error(`lecture de la base : ${error.message}`);
		for (const row of data ?? []) {
			const intent = (row.options as { intent?: unknown } | null)?.intent;
			intents.set(row.id, isTemplateIntent(intent) ? intent : null);
		}
	}
	console.log(`${files.length} fichiers, ${ids.length} identifiants, ${intents.size} en base`);
	const withIntent = [...intents.values()].filter((intent) => intent).length;
	console.log(`${withIntent} modèles lus avec une intention`);
	// Garde : base où le remplissage n'est pas passé → tout serait « application »
	if (write && withIntent === 0) {
		throw new Error(
			'aucun modèle lu n’a d’intention : migration de remplissage pas passée sur cette base, rien écrit'
		);
	}

	const counts = new Map<string, number>();
	const written: string[] = [];
	const absent: string[] = [];
	const lostCourse: string[] = [];
	const errors: string[] = [];
	for (const f of files) {
		const text = texts.get(f) ?? '';
		const id = fileId(text);
		const base = id ? intents.get(id) : undefined;
		const result = syncIntentFile(text, base);
		if (result.kind === 'error') {
			errors.push(`${f} : ${result.error}`);
			continue;
		}
		if (result.kind === 'unchanged') continue;
		if (base === undefined) absent.push(`${f} → ${result.to ?? 'application'}`);
		if (result.to === null && /"courseQuestion": true/.test(text)) lostCourse.push(f);
		const key = `${result.from ?? 'application'} → ${result.to ?? 'application'}`;
		counts.set(key, (counts.get(key) ?? 0) + 1);
		written.push(f);
		if (write) writeFileSync(f, result.text);
	}

	console.log(`\n${written.length} fichiers ${write ? 'écrits' : 'à écrire'} :`);
	for (const [key, n] of [...counts].sort()) console.log(`  ${key} : ${n}`);
	if (absent.length) {
		console.log(`\nModèle absent de la base (intention déduite du fichier) : ${absent.length}`);
		for (const line of absent) console.log(`  ${line}`);
	}
	if (lostCourse.length) {
		console.log(
			`\nAncien marqueur de cours, application en base (à vérifier) : ${lostCourse.length}`
		);
		for (const line of lostCourse) console.log(`  ${line}`);
	}
	if (errors.length) {
		console.log(`\nErreurs (fichiers non touchés) : ${errors.length}`);
		for (const line of errors) console.log(`  ${line}`);
	}
	if (write && written.length) {
		mkdirSync(dirname(WRITTEN_LIST), { recursive: true });
		writeFileSync(WRITTEN_LIST, written.join('\n') + '\n');
		console.log(`\nListe : ${WRITTEN_LIST} → pnpm format $(cat ${WRITTEN_LIST})`);
	}
}

main().catch((err: unknown) => {
	console.error(err instanceof Error ? err.message : err);
	process.exit(1);
});
