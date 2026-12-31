/**
 * `pnpm nuit` : la tâche de nuit unique
 * =====================================
 *
 *   pnpm nuit                    le bilan de la dernière nuit
 *   pnpm nuit --lancer           joue la nuit (launchd, 2 h, installé par
 *                                `pnpm surveillance:installer`)
 *   pnpm nuit --lancer --essai   joue tout sans rien barrer, commiter, garder
 *                                comme veille ni notifier
 *
 * Quatre étapes, dans un worktree à elle (`../ubumaths-wt-nuit`, détaché sur
 * `origin/main`, remis à jour chaque nuit ; jamais le dépôt principal) :
 *
 *   1. preuves des écarts : `pnpm ecarts rejouer --barrer` ; les lignes à preuve
 *      verte sont barrées et poussées sur `main` (commit de doc, seul commit de la
 *      tâche sur `main` : elle ne merge rien) ;
 *   2. vérifications à l'écran : `pnpm test:verifs:tout` (six navigateurs, serveur
 *      de dev du worktree lancé par la tâche, base locale), puis un second essai
 *      des seuls rouges, deux à la fois : un vert au second essai est « instable » ;
 *      WebKit (iPhone, Safari) joue à part et en dernier, sous la garde du compteur
 *      d'images de WindowServer (`webkitHold`, `webkitRunaway`) ;
 *   3. gardes de doc : liens, renvois vers le code, couverture ;
 *   4. failles : relevé des alertes Dependabot ouvertes et de la PR des failles ; le
 *      LUNDI, si aucune PR des failles n'est ouverte, `pnpm audit --fix` puis une PR
 *      `chore/failles-<date>` (auto-merge sauf montée de version majeure) : seule PR que
 *      la tâche ouvre (décision de David du 2026-12-05, chantier failles-auto). Avec
 *      `--essai` : montre ce que `audit --fix` changerait, remet le worktree propre.
 *      Chaque nuit aussi : `@dependabot rebase` sur les PR de Dependabot rouges, en conflit
 *      ou à la CI vieille de plus de 7 jours (David, 2026-12-26 ; jamais en essai).
 *
 * Bilan : un fichier par nuit, hors dépôt (`~/.local/state/nuit/AAAA-MM-JJ.json`).
 * David n'est prévenu (`pnpm prevenir`) que d'un rouge NOUVEAU par rapport aux
 * nuits d'avant ; une étape qui n'a pas pu tourner en est un, rappelé tous les
 * 7 jours tant qu'elle dure. Un second `--lancer` le même jour est refusé.
 * Une nuit tuée en route (verrou laissé, aucun bilan) est dite par `pnpm nuit`,
 * puis par le bilan et la notification de la nuit suivante.
 *
 * Variables : `NUIT_ETAT` (dossier des bilans), `NUIT_WORKTREE`, `NUIT_PORT`
 * (5190), `NUIT_REF` (`origin/main` ; une branche pour essayer avant un merge),
 * `NUIT_FAILLES_FORCER=1` (la PR des failles un autre jour que le lundi, pour essayer),
 * `NUIT_SEULEMENT=failles` (avec `--essai` : la seule étape des failles),
 * `NUIT_SAUVEGARDE=non` (pas de sauvegarde de la base ; elle n'est jamais jouée non plus en
 * essai ni quand `NUIT_ETAT` est posé : seule la vraie nuit lit la prod),
 * `NUIT_VERIFS` (arguments de Playwright en plus : un fichier, pour un essai court ; ses
 * `--project` remplacent les navigateurs de la nuit, joués en une fois, sans garde).
 * Sorties : 0 fait (même avec des rouges : c'est le bilan qui le dit) · 1 une
 * autre nuit tourne déjà, ou celle du jour est déjà jouée · 2 usage.
 * Règles et tests : logique.ts, scripts/__tests__/nuit.test.ts.
 * Doc : docs/pratiques/tache-de-nuit.md.
 */

import { spawn, spawnSync } from 'node:child_process';
import {
	copyFileSync,
	existsSync,
	mkdirSync,
	openSync,
	readFileSync,
	readdirSync,
	rmSync,
	statSync,
	writeFileSync
} from 'node:fs';
import { createConnection } from 'node:net';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
	LOAD_ERROR,
	deadNight,
	deadNightLine,
	commentId,
	countAlerts,
	deliveredNotice,
	failureLine,
	formatSummary,
	DEPENDENCY_WAIT_DAYS,
	faillesPrBody,
	parseDependencyPrs,
	relaunchUntilRead,
	toRelaunch,
	type DependenciesData,
	type DependencyPr,
	installedVersions,
	isMonday,
	majorBumps,
	lockMajorBumps,
	lockMajors,
	auditFixFailed,
	overrideChanges,
	coveredOverrides,
	liftedPins,
	pinnedLines,
	restorePins,
	removeOverrides,
	lockVersions,
	lockRegressions,
	parseAudit,
	parseFaillesPr,
	parseOverrides,
	gitLockLeft,
	nightVerifsArgs,
	surfaceCount,
	webkitHold,
	webkitRunaway,
	isNight,
	lockIsStale,
	lockText,
	mergeReplay,
	newReds,
	notificationPhrase,
	notifiedOutages,
	parseArgs,
	parseReverify,
	playwrightTests,
	processTree,
	readLock,
	readReplay,
	readSauvegarde,
	redsToNotify,
	staleDays,
	struckIds,
	withPatience,
	triageCommand,
	triageDecision,
	triageLine,
	triageNote,
	type Advisory,
	type BrokenProof,
	type FaillesData,
	type Guard,
	type Night,
	type SauvegardeData,
	type ReverifyData,
	type ProofsData,
	type Step,
	type TestStatus,
	type TriageDecision,
	type VerifsData
} from './logique.ts';
import { ouvrirFenetre, preparerWorktree } from '../lots/effets.ts';
import { VERIFS_PROJECTS } from '../../e2e/verifs/projets.ts';

// ============================================================================
// Types
// ============================================================================

interface Run {
	/** `null` : arrêtée au délai, ou par `watch`. */
	status: number | null;
	output: string;
	/** Arrêtée par `watch` : pourquoi. */
	stopped?: string;
}

// ============================================================================
// Constantes
// ============================================================================

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const STATE = process.env.NUIT_ETAT ?? join(homedir(), '.local/state/nuit');
const LOCK = join(STATE, 'verrou');
const OUTPUTS = join(STATE, 'sorties');
/** Les rouges de la suite, pour son second essai (`--last-failed`). */
const LAST_RUN = join(OUTPUTS, 'dernier-passage.json');
const LAST_RUN_WEBKIT = join(OUTPUTS, 'dernier-passage-webkit.json');
/** Toutes les 30 s, le compteur de WindowServer pendant WebKit. */
const WATCH_MS = 30_000;
const PORT = Number(process.env.NUIT_PORT ?? 5190);
const REF = process.env.NUIT_REF ?? 'origin/main';
/** Session tmux du tri du matin (celle de `pnpm ecarts lancer`). */
const TRIAGE_TMUX = process.env.NUIT_TMUX ?? 'main';
/** Pour essayer sans jouer toute la suite : `NUIT_VERIFS="carnet.spec.ts"` (arguments de Playwright). */
const VERIFS_FILTER = (process.env.NUIT_VERIFS ?? '').split(' ').filter((a) => a !== '');
const REGISTRY = 'docs/ecarts/registre.md';
const NIGHT_FILE = /^\d{4}-\d{2}-\d{2}\.json$/;
const NIGHTS_KEPT = 60;
const MINUTE = 60_000;
/**
 * `git fetch` de la préparation : un essai de 2 minutes au plus, puis 3 minutes de pause,
 * 18 fois (1 h 27 au plus) avant de dire la nuit en panne (défaut 12, David, 2026-12-02).
 */
const FETCH_TRY_MINUTES = 2;
const FETCH_PAUSE_MINUTES = 3;
const FETCH_TRIES = 18;
/** Ce qui est gardé de la sortie d'une commande : la fin suffit à dire la cause. */
const OUTPUT_KEPT = 200_000;
/** Démarrage à froid du serveur de dev (migrations locales comprises). */
const SERVER_START_MS = 5 * MINUTE;
const GUARDS: Array<[string, string[]]> = [
	['docs:check-links', ['docs:check-links']],
	['docs:check-refs', ['docs:check-refs', '--strict']],
	['docs:check-a-jour', ['docs:check-a-jour', '--couverture']]
];
/** Docs à revérifier montrées au bilan (les plus touchées) ; le total est toujours dit. */
const REVERIFY_SHOWN = 10;
/** Le plus de temps que prend un audit ou une installation (réseau compris). */
const FAILLES_MINUTES = 20;
const FAILLES_BRANCH = 'chore/failles-';
/** Téléchargement de navigateurs après une montée de Playwright (~100 Mo chacun). */
const BROWSERS_MINUTES = 15;
/** Sauvegarde de la base, et sa répétition de restauration une fois par semaine. */
const SAUVEGARDE_MINUTES = 150;
const USAGE = 'Usage : pnpm nuit [--lancer [--essai]]';

// ============================================================================
// Fonctions : outils
// ============================================================================

/**
 * Arrête des processus et toute leur descendance. Arrêter un groupe ne suffit
 * pas : pnpm met chaque script dans le sien (vu à l'essai du 2026-11-25, le
 * serveur de dev survivait à Playwright).
 */
function stopTrees(roots: number[]): void {
	const ps = spawnSync('ps', ['-axo', 'pid=,ppid='], { encoding: 'utf8' }).stdout ?? '';
	const pids = [...new Set(roots.flatMap((root) => processTree(ps, root)))];
	const signalAll = (signal: NodeJS.Signals): void => {
		for (const pid of pids) {
			try {
				process.kill(pid, signal);
			} catch {
				// Déjà parti.
			}
		}
	};
	signalAll('SIGTERM');
	setTimeout(() => signalAll('SIGKILL'), 5_000).unref();
}

/**
 * Lance une commande ; au délai, elle et toute sa descendance sont arrêtées
 * (pnpm, Playwright, navigateurs).
 */
function run(
	command: string,
	args: string[],
	cwd: string,
	options: {
		minutes: number;
		env?: NodeJS.ProcessEnv;
		/** Relu toutes les 30 s : une raison arrête la commande. */
		watch?: () => string | null;
	}
): Promise<Run> {
	return new Promise((done) => {
		let output = '';
		let timedOut = false;
		let stopped: string | undefined;
		const child = spawn(command, args, {
			cwd,
			detached: true,
			stdio: ['ignore', 'pipe', 'pipe'],
			env: { ...process.env, ...options.env }
		});
		const keep = (chunk: Buffer): void => {
			output = `${output}${chunk.toString('utf8')}`.slice(-OUTPUT_KEPT);
		};
		child.stdout.on('data', keep);
		child.stderr.on('data', keep);

		const timer = setTimeout(() => {
			timedOut = true;
			if (child.pid !== undefined) stopTrees([child.pid]);
		}, options.minutes * MINUTE);
		const watch = options.watch;
		const watcher =
			watch === undefined
				? undefined
				: setInterval(() => {
						let why: string | null = null;
						try {
							why = watch();
						} catch {
							// Une garde qui lève n'arrête pas la commande : la nuit continue.
						}
						if (why === null || stopped !== undefined) return;
						stopped = why;
						if (child.pid !== undefined) stopTrees([child.pid]);
					}, WATCH_MS);

		child.once('error', (error) => {
			clearTimeout(timer);
			clearInterval(watcher);
			done({ status: 127, output: `${output}${error.message}` });
		});
		// `exit` et non `close` : un petit-enfant resté en vie garde les tuyaux ouverts, et
		// `close` n'arriverait jamais. Un court délai laisse arriver la fin de la sortie.
		child.once('exit', (status) => {
			clearTimeout(timer);
			clearInterval(watcher);
			setTimeout(
				() =>
					done({
						status: timedOut || stopped !== undefined ? null : (status ?? 1),
						output,
						...(stopped === undefined ? {} : { stopped })
					}),
				300
			);
		});
	});
}

function lastLines(text: string, count: number): string {
	return text
		.split('\n')
		.map((line) => line.trimEnd())
		.filter((line) => line !== '')
		.slice(-count)
		.join('\n');
}

/** La cause d'un échec, en une ligne : délai dépassé, ou la ligne qui le dit. */
function cause(result: Run): string {
	if (result.status === null) return 'arrêtée (délai dépassé)';
	return failureLine(result.output) || `sortie ${result.status}`;
}

function portBusy(port: number): Promise<boolean> {
	return new Promise((done) => {
		const socket = createConnection({ port, host: 'localhost' });
		socket.once('connect', () => {
			socket.destroy();
			done(true);
		});
		socket.once('error', () => done(false));
	});
}

/** Le dépôt principal, même lancé depuis un worktree. */
async function mainRepository(): Promise<string> {
	const common = await run(
		'git',
		['rev-parse', '--path-format=absolute', '--git-common-dir'],
		ROOT,
		{ minutes: 1 }
	);
	if (common.status !== 0) throw new Error(`dépôt principal introuvable : ${cause(common)}`);
	return dirname(common.output.trim());
}

function readNight(file: string): Night | null {
	try {
		const value: unknown = JSON.parse(readFileSync(file, 'utf8'));
		return isNight(value) ? value : null;
	} catch {
		return null;
	}
}

/** Les nuits gardées, la plus récente d'abord ; un fichier abîmé est ignoré. */
function pastNights(before?: string): Night[] {
	if (!existsSync(STATE)) return [];
	return readdirSync(STATE)
		.filter((name) => NIGHT_FILE.test(name) && (before === undefined || name < `${before}.json`))
		.sort()
		.reverse()
		.map((name) => readNight(join(STATE, name)))
		.filter((night): night is Night => night !== null);
}

function today(): string {
	return new Date().toLocaleDateString('sv-SE');
}

// ============================================================================
// Fonctions : étapes
// ============================================================================

/**
 * La sauvegarde de la base (docs/pratiques/sauvegarde-de-nuit.md), jouée en premier : une nuit
 * qui meurt ensuite a quand même la sienne. Elle part du dépôt principal, qui porte le lien vers
 * le projet Supabase ; c'est la seule étape qui lit la prod, et elle ne fait que lire.
 * `undefined` : pas jouée (essai, tests du script, `NUIT_SAUVEGARDE=non`).
 */
async function sauvegardeStep(trial: boolean): Promise<Step<SauvegardeData> | undefined> {
	if (trial || process.env.NUIT_ETAT !== undefined) return undefined;
	if (process.env.NUIT_SAUVEGARDE === 'non') {
		// Sauvegarde coupée, mais pas le ménage : les 30 jours publiés tiennent quand même.
		await run('pnpm', ['--silent', 'sauvegarde', '--menage'], ROOT, { minutes: 5 }).catch(() => {});
		return undefined;
	}
	try {
		mkdirSync(OUTPUTS, { recursive: true });
		const file = join(OUTPUTS, 'sauvegarde.json');
		rmSync(file, { force: true });
		const played = await run(
			'pnpm',
			['--silent', 'sauvegarde', '--lancer', `--json=${file}`],
			ROOT,
			{
				minutes: SAUVEGARDE_MINUTES
			}
		);
		let result: unknown = null;
		try {
			result = JSON.parse(readFileSync(file, 'utf8'));
		} catch {
			// Pas de fichier, ou illisible : `readSauvegarde` en fait une panne.
		}
		return readSauvegarde(result, played.status);
	} catch (error) {
		const detail = error instanceof Error ? error.message.split('\n')[0] : String(error);
		return { ok: false, failure: `erreur imprévue : ${detail}` };
	}
}

/** Met le worktree de la nuit sur `REF`, à neuf. Rend la cause d'un échec, ou `null`. */
async function prepare(depot: string, worktree: string): Promise<string | null> {
	// Sans `.env.local`, le serveur de dev parlerait à la base DISTANTE : on n'y va pas.
	if (!existsSync(join(depot, '.env.local'))) return '.env.local absent du dépôt principal';

	// Internet coupé à 2 h (nuit du 2026-12-02) : on attend qu'il revienne, 1 h 30 au plus.
	const fetchFailure = await withPatience(
		async () => {
			const fetched = await run('git', ['fetch', '--quiet', 'origin', 'main'], depot, {
				minutes: FETCH_TRY_MINUTES
			});
			return fetched.status === 0 ? null : cause(fetched);
		},
		{
			tries: FETCH_TRIES,
			pauseMs: FETCH_PAUSE_MINUTES * MINUTE,
			sleep: (ms) => new Promise((done) => setTimeout(done, ms)),
			hopeless: gitLockLeft,
			onFailure: (failure, rank) =>
				console.log(`git fetch : essai ${rank}/${FETCH_TRIES} : ${failure}`)
		}
	);
	if (fetchFailure !== null) return `git fetch : ${fetchFailure}`;

	if (!existsSync(worktree)) {
		const added = await run('git', ['worktree', 'add', '--detach', worktree, REF], depot, {
			minutes: 5
		});
		if (added.status !== 0) return `git worktree add : ${cause(added)}`;
	} else {
		const dirty = await run('git', ['status', '--porcelain'], worktree, { minutes: 1 });
		if (dirty.status !== 0) return `git status : ${cause(dirty)}`;
		// Jamais de ménage à l'aveugle : ce qui traîne là se regarde à la main.
		if (dirty.output.trim() !== '') return `${worktree} n'est pas propre (git status)`;
		const moved = await run('git', ['checkout', '--quiet', '--detach', REF], worktree, {
			minutes: 5
		});
		if (moved.status !== 0) return `git checkout : ${cause(moved)}`;
	}

	for (const name of ['.env', '.env.local']) {
		if (existsSync(join(depot, name))) copyFileSync(join(depot, name), join(worktree, name));
	}
	const installed = await run(
		'pnpm',
		['install', '--prefer-offline', '--frozen-lockfile'],
		worktree,
		{ minutes: 20 }
	);
	return installed.status === 0 ? null : `pnpm install : ${cause(installed)}`;
}

/** Pousse le commit du registre sur `main` ; une seule reprise si `main` a bougé entre-temps. */
async function pushRegistry(worktree: string): Promise<string | null> {
	const push = (): Promise<Run> =>
		run('git', ['push', 'origin', 'HEAD:main'], worktree, { minutes: 15 });
	const first = await push();
	if (first.status === 0) return null;
	const fetched = await run('git', ['fetch', '--quiet', 'origin', 'main'], worktree, {
		minutes: 5
	});
	if (fetched.status !== 0) return cause(first);
	const rebased = await run('git', ['rebase', 'origin/main'], worktree, { minutes: 5 });
	if (rebased.status !== 0) {
		await run('git', ['rebase', '--abort'], worktree, { minutes: 1 });
		return cause(first);
	}
	const second = await push();
	return second.status === 0 ? null : cause(second);
}

async function proofsStep(worktree: string, trial: boolean): Promise<Step<ProofsData>> {
	const file = join(OUTPUTS, 'ecarts.json');
	rmSync(file, { force: true });
	const args = ['--silent', 'ecarts', 'rejouer', `--json=${file}`, ...(trial ? [] : ['--barrer'])];
	const replay = await run('pnpm', args, worktree, { minutes: 30 });
	if (replay.status !== 0 || !existsSync(file)) return { ok: false, failure: cause(replay) };

	let lines: ReturnType<typeof readReplay> = null;
	try {
		lines = readReplay(JSON.parse(readFileSync(file, 'utf8')));
	} catch {
		// Fichier illisible : dit juste en dessous.
	}
	if (lines === null) return { ok: false, failure: 'bilan du rejeu illisible' };

	const broken: BrokenProof[] = lines
		.filter((line) => line.outcome === 'broken')
		.map((line) => ({ id: line.id, detail: line.detail ?? 'preuve cassée' }));
	const data: ProofsData = {
		struck: [],
		pushFailure: null,
		broken,
		open: lines.map((line) => line.id)
	};

	// Ce que la commande dit avoir barré fait foi (elle relit le registre avant d'écrire).
	const struck = struckIds(replay.output);
	if (struck === null) return { ok: true, data };
	data.struck = struck;

	const message = `docs(ecarts): preuves vertes de la nuit, ${data.struck.length} écart(s) barré(s)`;
	const commit = await run('git', ['commit', '-m', message, '--', REGISTRY], worktree, {
		minutes: 10
	});
	if (commit.status === 0) {
		data.pushFailure = await pushRegistry(worktree);
	} else {
		data.pushFailure = `commit refusé : ${cause(commit)}`;
		// Le registre barré ne reste pas modifié : le worktree sale bloquerait toutes les nuits
		// suivantes. Les lignes seront barrées de nouveau au prochain rejeu.
		await run('git', ['restore', '--staged', '--worktree', '--', REGISTRY], worktree, {
			minutes: 1
		});
	}
	return { ok: true, data };
}

/**
 * Lance le serveur de dev du worktree et attend qu'il réponde. Rend de quoi
 * l'arrêter, ou la cause de l'échec. La tâche le lance elle-même : Playwright
 * ne sait pas arrêter celui qu'il lance par pnpm (il attend sans fin).
 */
async function startServer(worktree: string): Promise<{ stop: () => void } | string> {
	const logFile = join(OUTPUTS, 'serveur.log');
	const log = openSync(logFile, 'w');
	const child = spawn('pnpm', ['dev', '--port', String(PORT), '--strictPort'], {
		cwd: worktree,
		detached: true,
		// Un fichier, pas un tuyau : rien ne retient la tâche quand elle s'arrête.
		stdio: ['ignore', log, log]
	});
	child.unref();
	let exited = false;
	child.once('exit', () => {
		exited = true;
	});
	child.once('error', () => {
		exited = true;
	});

	const stop = (): void => {
		// Ce qui écoute encore sur le port est le nôtre : il était libre avant le lancement.
		const listening = spawnSync('lsof', ['-ti', `tcp:${PORT}`, '-sTCP:LISTEN'], {
			encoding: 'utf8'
		});
		const listeners = (listening.stdout ?? '')
			.split('\n')
			.map(Number)
			.filter((pid) => Number.isInteger(pid) && pid > 0);
		stopTrees([...(child.pid === undefined ? [] : [child.pid]), ...listeners]);
	};

	const deadline = Date.now() + SERVER_START_MS;
	while (Date.now() < deadline) {
		if (await portBusy(PORT)) return { stop };
		if (exited) break;
		await new Promise((resolve) => setTimeout(resolve, 1_000));
	}
	stop();
	const said = existsSync(logFile) ? failureLine(readFileSync(logFile, 'utf8')) : '';
	return `le serveur de dev ne démarre pas${said === '' ? '' : ` (${said})`}`;
}

/**
 * Installe les navigateurs de la version de Playwright de `main` ; déjà là, rien n'est téléchargé.
 * Nuit du 2026-12-27 : Playwright monté la veille (#4670), son Firefox absent, aucune vérification
 * jouée. Ceux des autres versions restent (`PLAYWRIGHT_SKIP_BROWSER_GC`) : des worktrees s'en
 * servent. Rend la cause d'un échec, ou `null`.
 */
async function installBrowsers(worktree: string): Promise<string | null> {
	const engines = [...new Set(VERIFS_PROJECTS.map((project) => project.engine))];
	const installed = await run('pnpm', ['exec', 'playwright', 'install', ...engines], worktree, {
		minutes: BROWSERS_MINUTES,
		env: { PLAYWRIGHT_SKIP_BROWSER_GC: '1' }
	});
	return installed.status === 0 ? null : cause(installed);
}

async function verifsStep(worktree: string): Promise<Step<VerifsData>> {
	// Un serveur déjà là ne serait pas le code de `main`.
	if (await portBusy(PORT)) return { ok: false, failure: `le port ${PORT} est déjà pris` };
	// Un échec n'arrête rien : si un navigateur manque vraiment, la suite refuse et le nomme.
	const notInstalled = await installBrowsers(worktree);
	const server = await startServer(worktree);
	if (typeof server === 'string') return { ok: false, failure: server };
	try {
		const played = await playVerifs(worktree);
		if (played.ok || notInstalled === null) return played;
		return {
			ok: false,
			failure: `${played.failure} (installation des navigateurs : ${notInstalled})`
		};
	} finally {
		server.stop();
		// Le temps que le port se libère avant la fin de la tâche (SIGKILL à 5 s).
		await new Promise((resolve) => setTimeout(resolve, 6_000));
	}
}

/** Le nombre d'images que garde WindowServer (`ioclasscount`), ou `null`. */
function readSurfaces(): number | null {
	const counted = spawnSync('ioclasscount', ['IOSurface'], { encoding: 'utf8', timeout: 10_000 });
	return counted.status === 0 ? surfaceCount(counted.stdout) : null;
}

/**
 * Joue une partie de la suite (ou, `again`, ses seuls rouges de la fois d'avant, deux à la
 * fois) et lit son compte rendu. Chaque passage a son dossier : `--output` efface celui
 * qu'il reçoit, le second essai garderait sinon les traces des seuls rouges.
 */
async function playSuite(
	worktree: string,
	args: string[],
	part: 'main' | 'webkit',
	again: boolean,
	watch?: () => string | null
): Promise<Step<Record<string, TestStatus>>> {
	const name = `verifs${part === 'webkit' ? '-webkit' : ''}${again ? '-second-essai' : ''}`;
	const file = join(OUTPUTS, `${name}.json`);
	rmSync(file, { force: true });
	const played = await run(
		'pnpm',
		[
			'--silent',
			'test:verifs:tout',
			'--reporter=json',
			`--output=${join(OUTPUTS, name)}`,
			...(again ? ['--last-failed', '--workers=2'] : []),
			...args
		],
		worktree,
		{
			minutes: again ? 120 : 240,
			watch,
			env: {
				VERIFS_PORT: String(PORT),
				PLAYWRIGHT_JSON_OUTPUT_NAME: file,
				// Les rouges du premier passage, relus par `--last-failed` au second.
				PLAYWRIGHT_LAST_RUN_OUTPUT_FILE: part === 'webkit' ? LAST_RUN_WEBKIT : LAST_RUN
			}
		}
	);
	if (played.stopped !== undefined) return { ok: false, failure: played.stopped };
	if (played.status === null) return { ok: false, failure: 'arrêtées (délai dépassé)' };
	// Sortie non nulle = des tests rouges, ou rien de joué : c'est le compte rendu qui tranche.
	if (!existsSync(file)) return { ok: false, failure: cause(played) };
	let report: unknown;
	try {
		report = JSON.parse(readFileSync(file, 'utf8'));
	} catch {
		return { ok: false, failure: 'compte rendu de Playwright illisible' };
	}
	const tests = playwrightTests(report);
	if (tests === null) return { ok: false, failure: `aucun test joué (${cause(played)})` };
	return { ok: true, data: tests };
}

/** Une partie, puis un second essai de ses rouges : un vert au second essai est « instable ». */
async function playPart(
	worktree: string,
	args: string[],
	part: 'main' | 'webkit',
	watch?: () => string | null
): Promise<Step<VerifsData>> {
	rmSync(part === 'webkit' ? LAST_RUN_WEBKIT : LAST_RUN, { force: true });
	const first = await playSuite(worktree, args, part, false, watch);
	if (!first.ok) return first;
	const tests = first.data;
	// Un fichier qui ne se charge pas n'a aucun test à rejouer : seuls les vrais rouges comptent.
	const replayable = Object.entries(tests).some(
		([name, status]) => status === 'red' && !name.startsWith(LOAD_ERROR)
	);
	if (!replayable) return { ok: true, data: { tests } };
	const again = await playSuite(worktree, args, part, true, watch);
	if (!again.ok) return { ok: true, data: { tests, replay: again.failure } };
	return { ok: true, data: { tests: mergeReplay(tests, again.data) } };
}

/**
 * La suite sans WebKit, puis WebKit à part, en dernier, sous la garde de WindowServer
 * (`webkitHold` avant, `webkitRunaway` pendant) : WebKit pas joué ou arrêté, la nuit
 * garde le reste et le bilan dit pourquoi.
 */
async function playVerifs(worktree: string): Promise<Step<VerifsData>> {
	const start = readSurfaces();
	const main = await playPart(
		worktree,
		nightVerifsArgs(VERIFS_FILTER, VERIFS_PROJECTS, 'main') ?? [],
		'main'
	);
	if (!main.ok) return main;
	const webkitArgs = nightVerifsArgs(VERIFS_FILTER, VERIFS_PROJECTS, 'webkit');
	if (webkitArgs === null) return main;
	const before = readSurfaces();
	const hold = webkitHold(start, before);
	if (hold !== null || before === null) {
		return {
			ok: true,
			data: { ...main.data, webkit: `pas joué : ${hold ?? 'compteur illisible'}` }
		};
	}
	// Arrêté par la garde, WebKit n'a pas de résultats (le compte rendu JSON s'écrit à la
	// fin) : le bilan dit « ⚠️ WebKit : arrêté… », le reste de la nuit est gardé.
	const webkit = await playPart(worktree, webkitArgs, 'webkit', () =>
		webkitRunaway(before, readSurfaces())
	);
	if (!webkit.ok) return { ok: true, data: { ...main.data, webkit: webkit.failure } };
	// Les deux seconds essais peuvent manquer : chacun dit sa cause, celui de WebKit nommé.
	const replays = [
		main.data.replay,
		webkit.data.replay === undefined ? undefined : `WebKit : ${webkit.data.replay}`
	].filter((cause) => cause !== undefined);
	const replay = replays.length === 0 ? undefined : replays.join(' ; ');
	return {
		ok: true,
		data: {
			tests: { ...main.data.tests, ...webkit.data.tests },
			...(replay === undefined ? {} : { replay })
		}
	};
}

async function guardsStep(worktree: string): Promise<Step<Guard[]>> {
	const guards: Guard[] = [];
	for (const [name, args] of GUARDS) {
		const result = await run('pnpm', ['--silent', ...args], worktree, { minutes: 10 });
		const ok = result.status === 0;
		guards.push({ name, ok, detail: ok ? '' : lastLines(result.output, 8) || cause(result) });
	}
	return { ok: true, data: guards };
}

/** Docs dont le code a changé depuis `verifie:` : un signal, jamais un rouge (2026-12-13). */
async function reverifierStep(worktree: string): Promise<Step<ReverifyData>> {
	const result = await run(
		'pnpm',
		['--silent', 'docs:a-reverifier', '--json', '--max', String(REVERIFY_SHOWN)],
		worktree,
		{ minutes: 5 }
	);
	if (result.status !== 0)
		return { ok: false, failure: lastLines(result.output, 3) || cause(result) };
	const data = parseReverify(result.output);
	return data === null ? { ok: false, failure: 'sortie illisible' } : { ok: true, data };
}

/** Remet le worktree sur `REF`, propre, sans la branche des failles. Rend la cause d'un échec, ou `null`. */
async function resetWorktree(worktree: string, branch: string | null): Promise<string | null> {
	// Worktree dédié : `reset --hard` désindexe aussi (un `git add` suivi d'un commit refusé).
	await run('git', ['reset', '--quiet', '--hard'], worktree, { minutes: 2 });
	const back = await run('git', ['checkout', '--quiet', '--detach', REF], worktree, { minutes: 5 });
	if (back.status !== 0) return `retour sur ${REF} : ${cause(back)}`;
	if (branch !== null) await run('git', ['branch', '-D', branch], worktree, { minutes: 1 });
	const dirty = await run('git', ['status', '--porcelain'], worktree, { minutes: 1 });
	return dirty.output.trim() === '' ? null : 'worktree de la nuit pas propre après les failles';
}

/** `pnpm audit --json` : sa sortie est lue même quand il sort en 1 (des failles). */
async function readAudit(worktree: string): Promise<Advisory[]> {
	const audited = await run('pnpm', ['--silent', 'audit', '--json'], worktree, {
		minutes: FAILLES_MINUTES
	});
	if (audited.status === null || audited.status === 127)
		throw new Error(`audit : ${cause(audited)}`);
	let advisories: Advisory[] | null = null;
	try {
		advisories = parseAudit(JSON.parse(audited.output));
	} catch {
		// Illisible : dit juste en dessous.
	}
	if (advisories === null) throw new Error(`audit illisible : ${cause(audited)}`);
	return advisories;
}

/** Une commande qui doit réussir, sinon l'étape échoue avec la cause. */
async function mustRun(
	label: string,
	command: string,
	args: string[],
	cwd: string,
	minutes = 10
): Promise<Run> {
	const result = await run(command, args, cwd, { minutes });
	if (result.status !== 0) throw new Error(`${label} : ${cause(result)}`);
	return result;
}

/**
 * `pnpm audit --fix`, puis la PR des failles. Rend `preview` (essai) ou `opened`, ou rien si
 * `audit --fix` ne change rien. Un épinglage exact n'est jamais relevé : `pinned` le nomme.
 * Le worktree est remis propre par l'appelant.
 */
async function proposeFailles(
	worktree: string,
	date: string,
	trial: boolean
): Promise<Pick<FaillesData, 'opened' | 'preview' | 'pinned'>> {
	const workspace = join(worktree, 'pnpm-workspace.yaml');
	const lockFile = join(worktree, 'pnpm-lock.yaml');
	const lockBefore = lockMajors(readFileSync(lockFile, 'utf8'));
	const beforeYaml = readFileSync(workspace, 'utf8');
	const before = parseOverrides(beforeYaml);
	const found = await readAudit(worktree);

	const fix = await run('pnpm', ['--silent', 'audit', '--fix'], worktree, {
		minutes: FAILLES_MINUTES
	});
	if (fix.status === null || fix.status === 127) throw new Error(`audit --fix : ${cause(fix)}`);
	const status = await mustRun('git status', 'git', ['status', '--porcelain'], worktree, 1);
	if (auditFixFailed(fix.status, status.output.trim() === '', found)) {
		throw new Error(`audit --fix a échoué sans rien changer : ${cause(fix)}`);
	}
	if (status.output.trim() === '') return trial ? { preview: [] } : {};

	const fixedYaml = readFileSync(workspace, 'utf8');
	const pins = liftedPins(before, parseOverrides(fixedYaml));
	const fullYaml = restorePins(
		beforeYaml,
		fixedYaml,
		pins.map((pin) => pin.key)
	);
	const full = parseOverrides(fullYaml);
	if (liftedPins(before, full).length > 0) throw new Error('épinglages mal remis');
	const pinned = pins.length === 0 ? {} : { pinned: pinnedLines(pins, found) };
	// Seuls des épinglages étaient touchés : rien à proposer, le bilan les nomme.
	if (pins.length > 0 && overrideChanges(before, full).length === 0) {
		return trial ? { preview: [], ...pinned } : pinned;
	}
	writeFileSync(workspace, fullYaml);
	// `audit --fix` écrit un plancher par avis : ceux qu'un autre couvre sont retirés.
	const covered = coveredOverrides(before, full);
	const compactYaml = removeOverrides(fullYaml, covered);
	if (trial) return { preview: overrideChanges(before, parseOverrides(compactYaml)), ...pinned };

	const install = (): Promise<unknown> =>
		mustRun(
			'pnpm install',
			'pnpm',
			['install', '--no-frozen-lockfile', '--prefer-offline'],
			worktree,
			FAILLES_MINUTES
		);
	await install();
	const notes = (pinned.pinned ?? []).map((pin) => `Épinglé, laissé tel quel, à trier : ${pin}.`);
	if (covered.length > 0) {
		// Fusion gardée si elle n'apporte aucune version et ne fait que relever (lockRegressions).
		// Refusée ou en échec : les deux fichiers de la liste complète, tels quels.
		const fullLock = readFileSync(lockFile, 'utf8');
		let refused: string;
		try {
			const kept = parseOverrides(compactYaml);
			if (covered.some((key) => kept[key] !== undefined)) {
				refused = 'pnpm-workspace.yaml mal relu';
			} else {
				writeFileSync(workspace, compactYaml);
				await install();
				const regressions = lockRegressions(
					lockVersions(fullLock),
					lockVersions(readFileSync(lockFile, 'utf8'))
				);
				refused = regressions.join(', ');
			}
		} catch (error) {
			refused = `installation en échec (${error instanceof Error ? error.message : String(error)})`;
		}
		if (refused !== '') {
			writeFileSync(workspace, fullYaml);
			writeFileSync(lockFile, fullLock);
			notes.push(`Planchers non fusionnés : ${refused}.`);
		}
	}
	const after = parseOverrides(readFileSync(workspace, 'utf8'));
	const changes = overrideChanges(before, after);
	const review = [
		...new Set([
			...majorBumps(before, after, installedVersions(found)),
			...lockMajorBumps(lockBefore, lockMajors(readFileSync(lockFile, 'utf8')))
		])
	];
	// Les failles corrigées : celles d'avant qui ne sont plus là ; audit illisible : toutes.
	let fixed = found;
	try {
		const still = new Set((await readAudit(worktree)).map((a) => a.ghsa));
		fixed = found.filter((a) => !still.has(a.ghsa));
	} catch {
		// Texte de la PR moins précis, la PR s'ouvre quand même.
	}

	const branch = `${FAILLES_BRANCH}${date}`;
	const title = `chore(deps): failles du ${date}`;
	const files = ['pnpm-workspace.yaml', 'pnpm-lock.yaml'];
	await mustRun('git checkout -b', 'git', ['checkout', '-b', branch], worktree, 1);
	await mustRun('git add', 'git', ['add', ...files], worktree, 1);
	await mustRun('git commit', 'git', ['commit', '-m', title, '--', ...files], worktree, 10);
	await mustRun('git push', 'git', ['push', '-u', 'origin', branch], worktree, 15);
	// `gh pr create` refusé après le push : la branche distante ne reste pas orpheline.
	const created = await run(
		'gh',
		[
			'pr',
			'create',
			'--base',
			'main',
			'--head',
			branch,
			'--title',
			title,
			'--body',
			faillesPrBody(fixed, changes, review, notes)
		],
		worktree,
		{ minutes: 5 }
	);
	if (created.status !== 0) {
		await run('git', ['push', 'origin', '--delete', branch], worktree, { minutes: 5 });
		throw new Error(`gh pr create : ${cause(created)}`);
	}
	const url = lastLines(created.output, 1);
	const number = Number(/\/pull\/(\d+)/.exec(url)?.[1]);
	if (!Number.isInteger(number)) throw new Error(`gh pr create : adresse de PR illisible (${url})`);

	if (review.length > 0) return { opened: { number, url, review }, ...pinned };
	const merge = await run('gh', ['pr', 'merge', '--auto', '--merge', url], worktree, {
		minutes: 2
	});
	// Auto-merge refusé : la PR reste ouverte, à relire, et le bilan le dit.
	return {
		opened: {
			number,
			url,
			review: merge.status === 0 ? [] : [`auto-merge refusé (${cause(merge)})`]
		},
		...pinned
	};
}

/** Le commentaire a-t-il son 👍 ? Numéro inconnu ou GitHub muet : non. */
async function commentRead(id: string, worktree: string): Promise<boolean> {
	if (id === '') return false;
	const thumbs = await run(
		'gh',
		['api', `repos/{owner}/{repo}/issues/comments/${id}`, '--jq', '.reactions."+1"'],
		worktree,
		{ minutes: 1 }
	);
	return thumbs.status === 0 && Number(thumbs.output.trim()) > 0;
}

/**
 * Relance les PR de Dependabot rouges, en conflit ou périmées (David, 2026-12-26) : le commentaire
 * `@dependabot rebase` les remet sur `main`, ce qui rejoue leur CI ; l'auto-merge des patch et
 * mineures fait le reste. Essai : rien n'est écrit. Un refus, ou une relance que Dependabot n'a
 * pas lue (`relaunchUntilRead`), se dit au bilan, sans panne.
 */
async function relaunchDependencies(
	prs: DependencyPr[],
	worktree: string,
	trial: boolean
): Promise<DependenciesData> {
	const relaunched: number[] = [];
	const refused: number[] = [];
	const unread: number[] = [];
	const lists = { read: relaunched, refused, unread };
	// Une par une, chacune attendue : à la même seconde, Dependabot n'en lit qu'une (2026-12-26).
	for (const { number } of toRelaunch(prs)) {
		const outcome = trial
			? 'read'
			: await relaunchUntilRead({
					send: async () => {
						const sent = await run(
							'gh',
							['pr', 'comment', String(number), '--body', '@dependabot rebase'],
							worktree,
							{ minutes: 2 }
						);
						return sent.status === 0 ? (commentId(sent.output) ?? '') : null;
					},
					isRead: (id) => commentRead(id, worktree),
					sleep: (ms) => new Promise((done) => setTimeout(done, ms))
				});
		lists[outcome].push(number);
	}
	const waiting = prs
		.filter((pr) => pr.days > DEPENDENCY_WAIT_DAYS)
		.map(({ number, title, state, days }) => ({ number, title, state, days }));
	return { waiting, relaunched, refused, unread, ...(trial ? { trial } : {}) };
}

/**
 * Relevé des alertes Dependabot et de la PR des failles ; le lundi (ou `NUIT_FAILLES_FORCER=1`),
 * sans PR des failles ouverte, `proposeFailles`. Toujours : worktree remis propre sur `REF`.
 */
async function faillesStep(
	worktree: string,
	trial: boolean,
	date: string
): Promise<Step<FaillesData>> {
	let branch: string | null = null;
	let result: Step<FaillesData>;
	try {
		const repo = await mustRun(
			'gh repo view',
			'gh',
			['repo', 'view', '--json', 'nameWithOwner', '--jq', '.nameWithOwner'],
			worktree,
			2
		);
		const alerts = await mustRun(
			'gh api alertes',
			'gh',
			[
				'api',
				`repos/${repo.output.trim()}/dependabot/alerts?state=open&per_page=100`,
				'--paginate',
				'--jq',
				'.[].security_advisory.severity'
			],
			worktree,
			5
		);
		const listed = await mustRun(
			'gh pr list',
			'gh',
			[
				'pr',
				'list',
				'--state',
				'open',
				// Pas de `--search head:` : le préfixe de branche est filtré par `parseFaillesPr`.
				'--limit',
				'200',
				'--json',
				'number,title,url,headRefName,author,createdAt,mergeable,statusCheckRollup',
				// 6 ko de contrôles par PR : sans ce tri, 30 PR dépassent `OUTPUT_KEPT`, JSON coupé.
				'--jq',
				`[.[] | select(.author.login == "app/dependabot" or (.headRefName | startswith("${FAILLES_BRANCH}")))]`
			],
			worktree,
			2
		);
		const prs: unknown = JSON.parse(listed.output);
		const data: FaillesData = {
			...countAlerts(alerts.output),
			pr: parseFaillesPr(prs)
		};
		const monday = isMonday(date) || process.env.NUIT_FAILLES_FORCER === '1';
		if (monday && data.pr === null) {
			branch = `${FAILLES_BRANCH}${date}`;
			Object.assign(data, await proposeFailles(worktree, date, trial));
		}
		// En dernier : une panne plus haut perdrait la trace de relances déjà écrites sur GitHub.
		const open = parseDependencyPrs(prs, new Date());
		data.dependencies = await relaunchDependencies(open, worktree, trial);
		result = { ok: true, data };
	} catch (error) {
		const detail = error instanceof Error ? error.message.split('\n')[0] : String(error);
		result = { ok: false, failure: detail };
	}
	// Un worktree sale bloquerait toutes les nuits suivantes : retour sur REF quoi qu'il arrive,
	// et s'il reste sale, l'étape est en panne (notifiée).
	const left = await resetWorktree(worktree, branch);
	if (left === null) return result;
	return { ok: false, failure: result.ok ? left : `${left} (avant : ${result.failure})` };
}

// ============================================================================
// Fonctions : commandes
// ============================================================================

/** Le verrou laissé par un lancement, ou `null`. */
function inspectLock(): {
	pid: number;
	alive: boolean;
	ageMs: number;
	date: string;
	trial: boolean;
} | null {
	if (!existsSync(LOCK)) return null;
	const mtime = statSync(LOCK).mtime;
	const lock = readLock(readFileSync(LOCK, 'utf8'), mtime.toLocaleDateString('sv-SE'));
	let alive = false;
	try {
		if (Number.isInteger(lock.pid) && lock.pid > 0) {
			process.kill(lock.pid, 0);
			alive = true;
		}
	} catch {
		// Processus disparu.
	}
	return {
		pid: lock.pid,
		alive,
		ageMs: Date.now() - mtime.getTime(),
		date: lock.date,
		trial: lock.trial
	};
}

/** Les fenêtres tmux de toutes les sessions (aucune si tmux ne tourne pas). */
function tmuxWindows(): string[] {
	const r = spawnSync('tmux', ['list-windows', '-a', '-F', '#{window_name}'], { encoding: 'utf8' });
	return r.status === 0 ? r.stdout.split('\n').filter((name) => name !== '') : [];
}

/**
 * Tri du matin (David, 2026-12-06) : s'il y a des rouges nouveaux, une session Claude
 * `/trier-nuit <date>` dans un worktree à elle, fenêtre tmux, Remote Control. Elle ne merge
 * jamais. `null` : rien à trier. Avec `--essai`, dit ce qu'elle ferait sans rien ouvrir.
 */
async function openTriage(
	date: string,
	reds: string[],
	trial: boolean
): Promise<TriageDecision | string | null> {
	if (process.env.NUIT_TRI === 'non') return null;
	const decision = triageDecision(reds, tmuxWindows(), date);
	if (decision === null || !decision.open) return decision;
	let depot: string;
	try {
		depot = await mainRepository();
	} catch (error) {
		return error instanceof Error ? error.message : String(error);
	}
	const worktree = join(dirname(depot), `ubumaths-wt-${decision.subject}`);
	// PATH minimal sous launchd : claude (~/.local/bin) et pnpm (PATH de la tâche)
	const paths = [join(homedir(), '.local/bin'), ...(process.env.PATH ?? '').split(':')].filter(
		(dir) => dir !== ''
	);
	const command = triageCommand(date, depot, worktree, paths);
	if (trial) {
		console.log(`\n(essai) tri du matin : ${worktree}, tmux ${TRIAGE_TMUX}:${decision.subject}`);
		console.log(`  ${command}`);
		return decision;
	}
	// Le bilan s'écrit toujours : une exception ici (`.env` illisible…) devient une ligne du bilan
	try {
		const failure = preparerWorktree(depot, worktree, decision.branch);
		if (failure !== null) return failure.split('\n')[0];
		if (!ouvrirFenetre(TRIAGE_TMUX, decision.subject, depot, command)) {
			return `tmux refusé (${worktree} et ${decision.branch} à retirer)`;
		}
	} catch (error) {
		return (error instanceof Error ? error.message : String(error)).split('\n')[0];
	}
	return decision;
}

/** Envoie la notification ; `true` si `pnpm prevenir` dit l'avoir envoyée. */
async function notify(phrase: string): Promise<boolean> {
	const sent = await run(
		'pnpm',
		['--silent', 'prevenir', 'geste', phrase, '--session', 'tache-de-nuit'],
		ROOT,
		{ minutes: 2 }
	);
	const line = lastLines(sent.output, 1);
	console.log(line);
	return deliveredNotice(sent.status, line);
}

/** Les jours qui ont un bilan. */
function nightDates(): string[] {
	if (!existsSync(STATE)) return [];
	return readdirSync(STATE)
		.filter((name) => NIGHT_FILE.test(name))
		.map((name) => name.replace(/\.json$/, ''));
}

/**
 * `null` si une autre nuit tourne. Un verrou dont le processus a disparu, ou
 * plus vieux qu'une nuit (machine éteinte en route, PID repris par un autre
 * processus), est périmé : il est repris, et la nuit qu'il gardait, si elle n'a
 * laissé aucun bilan, est rendue comme morte en route. Un essai ne la prend pas :
 * il rend le verrou à remettre en partant (`release`), pour la nuit suivante.
 */
function takeLock(
	date: string,
	trial: boolean
): { died: string | null; release: string | null } | null {
	mkdirSync(OUTPUTS, { recursive: true });
	const lock = inspectLock();
	if (lock !== null && !lockIsStale(lock)) return null;
	const dead = deadNight(lock, nightDates());
	if (lock !== null) rmSync(LOCK, { force: true });
	try {
		// `wx` : deux lancements au même instant, un seul écrit le verrou.
		writeFileSync(LOCK, lockText(process.pid, date, trial), { flag: 'wx' });
	} catch {
		return null;
	}
	if (!trial || lock === null || dead === null) return { died: dead, release: null };
	// Écrit daté : un ancien verrou (le processus seul) perdrait sa date en changeant de fichier.
	return { died: null, release: lockText(lock.pid, dead, false) };
}

function forget(): void {
	const files = readdirSync(STATE)
		.filter((name) => NIGHT_FILE.test(name))
		.sort()
		.reverse();
	for (const name of files.slice(NIGHTS_KEPT)) rmSync(join(STATE, name), { force: true });
}

/** Joue les quatre étapes. Une erreur imprévue donne une nuit « tout en panne », jamais un silence. */
async function play(date: string, trial: boolean): Promise<Night> {
	const sauvegarde = await sauvegardeStep(trial);
	const night = await playSteps(date, trial);
	return sauvegarde === undefined ? night : { ...night, sauvegarde };
}

async function playSteps(date: string, trial: boolean): Promise<Night> {
	try {
		const depot = await mainRepository();
		const worktree = process.env.NUIT_WORKTREE ?? join(dirname(depot), 'ubumaths-wt-nuit');
		const failure = await prepare(depot, worktree);
		if (failure !== null) {
			const down = { ok: false, failure: `préparation : ${failure}` } as const;
			return { date, commit: 'inconnu', proofs: down, verifs: down, guards: down, failles: down };
		}
		const head = await run('git', ['rev-parse', '--short', 'HEAD'], worktree, { minutes: 1 });
		// Essai de la seule étape des failles (une nuit complète dure des heures) : `--essai` seulement.
		if (trial && process.env.NUIT_SEULEMENT === 'failles') {
			const skipped = { ok: false, failure: 'sautée (NUIT_SEULEMENT=failles)' } as const;
			return {
				date,
				commit: head.output.trim() || 'inconnu',
				proofs: skipped,
				verifs: skipped,
				guards: skipped,
				failles: await faillesStep(worktree, trial, date)
			};
		}
		return {
			date,
			commit: head.output.trim() || 'inconnu',
			proofs: await proofsStep(worktree, trial),
			verifs: await verifsStep(worktree),
			guards: await guardsStep(worktree),
			failles: await faillesStep(worktree, trial, date),
			reverifier: await reverifierStep(worktree)
		};
	} catch (error) {
		const detail = error instanceof Error ? error.message.split('\n')[0] : String(error);
		const down = { ok: false, failure: `erreur imprévue : ${detail}` } as const;
		return { date, commit: 'inconnu', proofs: down, verifs: down, guards: down, failles: down };
	}
}

async function launch(trial: boolean): Promise<void> {
	// Le bilan de 2 h ne s'écrase pas : il sert de veille à la nuit suivante.
	if (!trial && existsSync(join(STATE, `${today()}.json`))) {
		console.error(
			`⛔ La nuit du ${today()} est déjà jouée (pnpm nuit pour la lire). Pour rejouer sans rien effacer : pnpm nuit --lancer --essai`
		);
		process.exit(1);
	}
	const date = today();
	const lock = takeLock(date, trial);
	if (lock === null) {
		console.error('⛔ Une nuit tourne déjà.');
		process.exit(1);
	}
	try {
		// La nuit morte, dite dès le départ : si celle-ci meurt aussi, David le sait déjà
		// (avant, seule la fin de la nuit suivante le disait : deux morts de suite, aucun message).
		const diedNotified =
			!trial && lock.died !== null && (await notify(notificationPhrase([], lock.died)));
		const night = await play(date, trial);
		const previous = pastNights(date);
		// La nuit morte d'avant, ou celle dont la notification n'était pas partie.
		const died = lock.died ?? previous.at(0)?.diedPending ?? null;
		if (died !== null) night.died = died;
		// Les rouges de cette nuit seuls : ceux dont la notification d'hier n'était pas partie
		// (`pending`) ont pu être triés depuis
		const triage = await openTriage(date, newReds(previous, night), trial);
		if (triage !== null) night.triage = triageLine(triage);
		console.log(formatSummary(night, previous));
		if (trial) {
			writeFileSync(join(STATE, 'essai.json'), `${JSON.stringify(night, null, '\t')}\n`);
			console.log('\n(essai : rien de barré, rien de commité, aucune PR, pas de notification)');
			return;
		}

		const reds = redsToNotify(previous, night);
		const outages = notifiedOutages(previous, night);
		if (outages.length > 0) night.outages = outages;
		// Déjà dite au départ : la fin ne la redit pas.
		const diedToNotify = diedNotified ? null : died;
		if (reds.length > 0 || diedToNotify !== null) {
			// Le message dit combien, rien du contenu : David lit le bilan par `pnpm nuit`.
			const phrase = notificationPhrase(reds, diedToNotify);
			const withTriage = triage === null ? phrase : `${phrase} ; ${triageNote(triage)}`;
			if (!(await notify(withTriage))) {
				if (reds.length > 0) night.pending = reds;
				if (diedToNotify !== null) night.diedPending = diedToNotify;
			}
		}
		writeFileSync(join(STATE, `${date}.json`), `${JSON.stringify(night, null, '\t')}\n`);
		forget();
	} finally {
		if (lock.release === null) rmSync(LOCK, { force: true });
		else writeFileSync(LOCK, lock.release);
	}
}

function show(): void {
	// Dit dès le matin, avant la nuit suivante : une nuit tuée n'a rien notifié.
	const died = deadNight(inspectLock(), nightDates());
	if (died !== null) console.log(`${deadNightLine(died)}\n`);
	const [latest, ...previous] = pastNights();
	if (latest === undefined) {
		console.log(`Aucune nuit jouée (${STATE}). Installation : pnpm surveillance:installer`);
		return;
	}
	const missed = staleDays(latest.date, today());
	if (missed > 0) {
		console.log(
			`⚠️ Aucune nuit jouée depuis le ${latest.date} (${missed} manquée${missed > 1 ? 's' : ''}) : voir ${join(STATE, 'launchd.log')}\n`
		);
	}
	console.log(formatSummary(latest, previous));
	if (latest.pending !== undefined && latest.pending.length > 0) {
		console.log('\n⚠️ La notification de cette nuit n’est pas partie.');
	}
}

async function main(): Promise<void> {
	const args = parseArgs(process.argv.slice(2));
	if (args === null) {
		console.error(USAGE);
		process.exit(2);
	}
	if (args.command === 'show') show();
	else await launch(args.trial);
}

await main();
