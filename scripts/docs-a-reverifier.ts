/**
 * Docs à revérifier
 * =================
 *
 * `verifie: AAAA-MM-JJ` (en-tête YAML) date la dernière revérification COMPLÈTE
 * d'une doc contre le code (docs/README.md § Doc revérifiée). Ensuite, la garde
 * `docs:check-a-jour` oblige chaque PR à toucher la doc dont elle change le
 * code ; elle ne dit pas que la doc est encore juste.
 *
 * Cette commande liste les docs dont le code (`couvre:`) a changé dans un commit
 * d'un jour APRÈS leur date `verifie:`, de la plus touchée à la moins touchée.
 * Elle signale seulement : rien n'est retiré de la prod, la sortie vaut toujours 0
 * (décision du 2026-12-13, chantier page-documentation : cinq jours après la
 * revérification, 48 docs sur 98 avaient déjà du code modifié). La tâche de nuit
 * met les premières dans son bilan ; David décide d'un lot de revérification.
 *
 * Un commit du jour même de `verifie:` ne compte pas : la revérification l'a vu.
 * Un fichier supprimé ou renommé depuis compte. Une PR compte à la date de son merge
 * (`readCommits`).
 *
 * Usage : pnpm docs:a-reverifier [--max N] [--json]
 */

import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { splitFrontmatter } from '../src/lib/server/doc-index.ts';
import { matches, parseCouvre } from './check-doc-a-jour';
import { formatReport, type ReverifyLine } from './docs-a-reverifier-ligne.ts';

export { formatReport, type ReverifyLine };

// ============================================================================
// TYPES
// ============================================================================

export interface VerifiedDoc {
	doc: string;
	/** AAAA-MM-JJ */
	verifie: string;
	couvre: string[];
}

export interface Commit {
	/** Jour du commit, AAAA-MM-JJ. */
	date: string;
	files: string[];
}

export interface DocToReverify {
	doc: string;
	verifie: string;
	/** Fichiers de son `couvre:` modifiés depuis, sans doublon, triés. */
	files: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const DOC_ROOTS = ['docs/systeme/', 'docs/pratiques/'];
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const COMMIT_MARK = '\0';
const USAGE = 'Usage : pnpm docs:a-reverifier [--max N] [--json]';

// ============================================================================
// FONCTIONS
// ============================================================================

const isRealDate = (s: string): boolean => {
	if (!DATE.test(s)) return false;
	const date = new Date(`${s}T00:00:00Z`);
	return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === s;
};

/**
 * La date `verifie:` de l'en-tête YAML, lue comme la page Documentation la lit
 * (`splitFrontmatter`), ou `null` (absente ou impossible).
 */
export function parseVerifie(markdown: string): string | null {
	const { verifie } = splitFrontmatter(markdown).frontmatter;
	return verifie !== null && isRealDate(verifie) ? verifie : null;
}

/** Sortie de `git log --format=%x00%cs --name-only` → un élément par commit. */
export function parseLog(output: string): Commit[] {
	return output
		.split(COMMIT_MARK)
		.slice(1)
		.map((chunk) => {
			const [date, ...rest] = chunk.split('\n');
			return { date: date.trim(), files: rest.map((l) => l.trim()).filter(Boolean) };
		});
}

/** Les docs dont le code a changé après leur date `verifie:`, la plus touchée d'abord. */
export function docsToReverify(docs: VerifiedDoc[], commits: Commit[]): DocToReverify[] {
	const result: DocToReverify[] = [];
	for (const { doc, verifie, couvre } of docs) {
		const files = new Set<string>();
		for (const commit of commits) {
			// Dates AAAA-MM-JJ : l'ordre des chaînes est celui des jours
			if (commit.date <= verifie) continue;
			for (const file of commit.files) {
				if (couvre.some((glob) => matches(file, glob))) files.add(file);
			}
		}
		if (files.size > 0) result.push({ doc, verifie, files: [...files].sort() });
	}
	return result.sort((a, b) => b.files.length - a.files.length || a.doc.localeCompare(b.doc));
}

/** Ce qu'on garde d'une doc à revérifier pour l'afficher (et pour le bilan de nuit). */
export const summarize = ({ doc, verifie, files }: DocToReverify): ReverifyLine => ({
	doc,
	verifie,
	count: files.length
});

/**
 * Les commits arrivés sur la branche courante depuis `since` (AAAA-MM-JJ), un par PR :
 * - `--first-parent --diff-merges=first-parent` : une PR mergée (`gh pr merge --merge`)
 *   compte à la date de son merge, avec tout ce qu'elle change (conflits résolus compris) ;
 *   la date de ses commits de branche n'est pas celle de son arrivée sur `main` (revue
 *   du 2026-12-13 : une PR écrite avant une revérification, mergée après, passait) ;
 * - `--no-renames` : un fichier renommé compte sous ses deux noms ;
 * - `core.quotePath=false` : un nom non ASCII reste lisible par les globs ;
 * - `since` à minuit : une date seule, git la lit à l'heure courante (`--since=2026-12-01`
 *   lancé à 13 h oubliait les commits du 1er avant 13 h ; test rouge l'après-midi).
 */
export function readCommits(root: string, since: string): Commit[] {
	return parseLog(
		git(root, [
			'-c',
			'core.quotePath=false',
			'log',
			'--first-parent',
			'--diff-merges=first-parent',
			'--no-renames',
			`--since=${since}T00:00:00`,
			'--format=%x00%cs',
			'--name-only',
			'HEAD'
		])
	);
}

function git(root: string, args: string[]): string {
	return execFileSync('git', args, { cwd: root, encoding: 'utf-8', maxBuffer: 256 * 1024 * 1024 });
}

function loadDocs(root: string): VerifiedDoc[] {
	return git(root, ['ls-files', '-z', '--', ...DOC_ROOTS])
		.split('\0')
		.filter((f) => f.endsWith('.md'))
		.flatMap((doc) => {
			const markdown = readFileSync(resolve(root, doc), 'utf-8');
			const verifie = parseVerifie(markdown);
			const couvre = parseCouvre(markdown);
			return verifie === null || couvre.length === 0 ? [] : [{ doc, verifie, couvre }];
		});
}

/** `--max N` et `--json`, ou `null` : on affiche l'usage. */
export function parseArgs(args: string[]): { max: number; json: boolean } | null {
	let max = Infinity;
	let json = false;
	for (let i = 0; i < args.length; i++) {
		if (args[i] === '--json') json = true;
		else if (args[i] === '--max') {
			const n = Number(args[++i]);
			if (!Number.isInteger(n) || n < 1) return null;
			max = n;
		} else return null;
	}
	return { max, json };
}

/**
 * Les docs à revérifier du dépôt `root`, d'après son historique git (complet : sur un clone
 * superficiel, la liste serait fausse ; cf. `scripts/docs-index/a-reverifier.ts`).
 */
export function computeDocsToReverify(root: string): DocToReverify[] {
	const docs = loadDocs(root);
	const oldest = docs.map((d) => d.verifie).sort()[0];
	const commits = oldest === undefined ? [] : readCommits(root, oldest);
	return docsToReverify(docs, commits);
}

function main(): void {
	const root = resolve(import.meta.dirname, '..');
	const options = parseArgs(process.argv.slice(2));
	if (options === null) {
		console.error(USAGE);
		process.exit(1);
	}
	const docs = loadDocs(root);
	const list = computeDocsToReverify(root);

	const top = list.slice(0, options.max).map(summarize);
	if (options.json) {
		// Pour la tâche de nuit : le total et les premières, sans la liste des fichiers
		console.log(JSON.stringify({ total: list.length, docs: top }));
		return;
	}
	console.log(
		`📅 Docs à revérifier : ${list.length} sur ${docs.length} (code modifié après leur date verifie:).`
	);
	for (const line of formatReport(top, list.length)) console.log(`   ${line}`);
}

if (process.argv[1] && resolve(process.argv[1]) === import.meta.filename) main();
