/**
 * `pnpm ecarts` : le registre unique des écarts
 * =============================================
 *
 * Un écart = une ligne de docs/ecarts/registre.md, avec sa preuve rejouable.
 *
 *   pnpm ecarts                       les écarts ouverts, par type
 *   pnpm ecarts rejouer [<id>…]       rejoue la preuve des écarts ouverts (ou de
 *                                     ceux nommés) et affiche le bilan : preuves
 *                                     vertes, cassées, toujours ouverts, à la main
 *   pnpm ecarts rejouer --barrer      en plus, barre dans le registre les lignes à
 *                                     preuve verte (à commiter : doc, direct sur main)
 *   pnpm ecarts rejouer --json=<f>    en plus, écrit le bilan dans <f> (identifiant,
 *                                     verdict, détail) : lu par la tâche de nuit
 *   pnpm ecarts ajouter <lettre> --domaine <d> --constat <c> --preuve <p> [--etat <e>]
 *                                     ajoute un écart, donne son numéro
 *   pnpm ecarts lancer [<lot>…] [--essai]
 *                                     range les écarts neufs, réserve des lots et
 *                                     ouvre une session par lot (lancer/index.ts)
 *
 * Preuves : `à la main` (jamais rejouée) · `test tests/ecarts/<f>.test.ts [› nom]`
 * (test rouge tant que l'écart est vrai, joué par le projet vitest `ecarts`, hors
 * CI) · `commande \`…\`` (sortie 0 = l'écart n'est plus vrai). Chaque preuve est jouée
 * seule, 2 min au plus ; au-delà elle est tuée et dite cassée, les autres continuent.
 *
 * Sorties : 0 fait (même avec des preuves rouges ou cassées : c'est le bilan qui le
 * dit) · 1 registre absent ou mal formé, ajout refusé, identifiant inconnu ou déjà
 * clos · 2 usage.
 * Règles et tests : logique.ts, scripts/__tests__/ecarts.test.ts.
 * Doc : docs/pratiques/registre-des-ecarts.md.
 */

import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
	TYPES,
	addEntry,
	commandOutcome,
	formatEntry,
	formatReport,
	idsToStrike,
	isVitestReport,
	parseArgs,
	parseRegistry,
	resultsToJson,
	strikeEntries,
	testNamePattern,
	testResult,
	timeoutDetail,
	type Entry,
	type EntryInput,
	type Proof,
	type Registry,
	type ReplayResult,
	type VitestReport
} from './logique.ts';
import { runBounded } from './lancement.ts';
import { lancer } from './lancer/index.ts';

// ============================================================================
// Constantes
// ============================================================================

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const REGISTRY_FILE = process.env.ECARTS_REGISTRE ?? join(ROOT, 'docs/ecarts/registre.md');
/** Le plus de temps que prend une preuve, test ou commande. */
const PROOF_TIMEOUT_MS = 120_000;
const USAGE = `Usage : pnpm ecarts
        pnpm ecarts rejouer [<id>…] [--barrer] [--json=<fichier>]
        pnpm ecarts ajouter <${Object.keys(TYPES).join('|')}> --domaine <d> --constat <c> --preuve <p> [--etat <e>]
        pnpm ecarts lancer [<lot>…] [--essai]`;

// ============================================================================
// Fonctions
// ============================================================================

function stop(...lines: string[]): never {
	for (const line of lines) console.error(line);
	process.exit(1);
}

function readRegistry(): { text: string; registry: Registry } {
	if (!existsSync(REGISTRY_FILE)) stop(`⛔ Registre absent : ${REGISTRY_FILE}`);
	const text = readFileSync(REGISTRY_FILE, 'utf8');
	const registry = parseRegistry(text);
	if (registry.errors.length > 0) {
		stop(`⛔ Registre mal formé (${REGISTRY_FILE}) :`, ...registry.errors.map((e) => `   ${e}`));
	}
	return { text, registry };
}

function list(): void {
	const open = readRegistry().registry.entries.filter((e) => !e.closed);
	if (open.length === 0) {
		console.log('Aucun écart ouvert.');
		return;
	}
	for (const [letter, type] of Object.entries(TYPES)) {
		const group = open.filter((e) => e.letter === letter);
		if (group.length === 0) continue;
		console.log(`\n${type} (${group.length})`);
		for (const entry of group) console.log(`  ${formatEntry(entry)}`);
	}
	const manual = open.filter((e) => e.proof.kind === 'manual').length;
	console.log(`\n${open.length} écarts ouverts, dont ${manual} à preuve « à la main ».`);
}

/** Le compte rendu écrit par vitest ; `null` s'il est absent ou illisible. */
function readReport(file: string): VitestReport | null {
	if (!existsSync(file)) return null;
	try {
		const report: unknown = JSON.parse(readFileSync(file, 'utf8'));
		return isVitestReport(report) ? report : null;
	} catch {
		return null;
	}
}

/** Joue une preuve seule dans son vitest : si elle boucle, les autres gardent leur verdict. */
async function replayTest(
	entry: Entry,
	proof: Extract<Proof, { kind: 'test' }>
): Promise<ReplayResult> {
	if (!existsSync(join(ROOT, proof.file))) {
		return { entry, outcome: 'broken', detail: `fichier absent : ${proof.file}` };
	}
	const dir = mkdtempSync(join(tmpdir(), 'ecarts-'));
	const output = join(dir, 'vitest.json');
	try {
		const run = await runBounded(
			'pnpm',
			[
				'exec',
				'vitest',
				'run',
				'--project=ecarts',
				'--reporter=json',
				`--outputFile=${output}`,
				...(proof.name === undefined ? [] : [`--testNamePattern=${testNamePattern(proof.name)}`]),
				proof.file
			],
			{ cwd: ROOT, timeoutMs: PROOF_TIMEOUT_MS, env: { ECARTS_PREUVES: '1' } }
		);
		// Vitest tué : un compte rendu partiel ne prouve rien.
		const report = run.status === null ? null : readReport(output);
		return testResult(entry, proof, { timedOut: run.timedOut, report }, ROOT, PROOF_TIMEOUT_MS);
	} finally {
		rmSync(dir, { recursive: true, force: true });
	}
}

async function replayCommand(
	entry: Entry,
	proof: Extract<Proof, { kind: 'command' }>
): Promise<ReplayResult> {
	const run = await runBounded('sh', ['-c', proof.command], {
		cwd: ROOT,
		timeoutMs: PROOF_TIMEOUT_MS
	});
	if (run.timedOut) {
		return { entry, outcome: 'broken', detail: timeoutDetail(PROOF_TIMEOUT_MS) };
	}
	const outcome = commandOutcome(run.status, run.signal);
	if (outcome !== 'broken') return { entry, outcome };
	const cause = run.signal ? `arrêtée (${run.signal})` : `sortie ${run.status ?? 'inconnue'}`;
	return { entry, outcome, detail: `la commande n'a pas pu tourner : ${cause}` };
}

function replayProof(entry: Entry): Promise<ReplayResult> | ReplayResult {
	const proof = entry.proof;
	if (proof.kind === 'manual') return { entry, outcome: 'manual' };
	return proof.kind === 'command' ? replayCommand(entry, proof) : replayTest(entry, proof);
}

async function replay(ids: string[], strike: boolean, jsonFile: string | undefined): Promise<void> {
	const { registry } = readRegistry();
	const unknown = ids.filter((id) => !registry.entries.some((e) => e.id === id && !e.closed));
	if (unknown.length > 0) stop(`⛔ Pas d'écart ouvert de ce nom : ${unknown.join(', ')}`);

	const open = registry.entries.filter(
		(e) => !e.closed && (ids.length === 0 || ids.includes(e.id))
	);

	// L'une après l'autre : le Mac mini joue aussi le travail des autres sessions.
	const results: ReplayResult[] = [];
	for (const entry of open) results.push(await replayProof(entry));

	console.log(formatReport(results));
	if (jsonFile !== undefined) writeFileSync(jsonFile, resultsToJson(results));

	if (!strike) return;
	// Le rejeu a pu durer : le registre est relu, une ligne ajoutée entre-temps n'est pas perdue.
	const fresh = readRegistry();
	const green = idsToStrike(results, fresh.registry);
	if (green.length === 0) return;
	const today = new Date().toLocaleDateString('sv-SE');
	writeFileSync(REGISTRY_FILE, strikeEntries(fresh.text, green, today, 'preuve verte'));
	console.log(`\nBarré dans le registre : ${green.join(', ')}. À commiter (doc, direct sur main).`);
}

function add(input: EntryInput): void {
	const { text } = readRegistry();
	const added = addEntry(text, input);
	if (!added.ok) stop(`⛔ Écart refusé : ${added.error}`);
	writeFileSync(REGISTRY_FILE, added.text);
	console.log(`${added.id} ajouté au registre. À commiter (doc, direct sur main).`);
}

async function main(): Promise<void> {
	if (process.argv[2] === 'lancer') {
		lancer(process.argv.slice(2));
		return;
	}
	const args = parseArgs(process.argv.slice(2));
	if (args === null) {
		console.error(USAGE);
		process.exit(2);
	}
	if (args.command === 'list') list();
	else if (args.command === 'replay') await replay(args.ids, args.strike, args.json);
	else add(args.input);
}

await main();
