/**
 * Règles de la tâche de nuit (`pnpm nuit`), sans effet de bord
 * ============================================================
 *
 * Ce que la tâche lance et écrit : index.ts. Ici : lire le compte rendu de
 * Playwright, dire ce qui est rouge pour la PREMIÈRE fois, écrire le bilan.
 * Tests : scripts/__tests__/nuit.test.ts. Doc : docs/pratiques/tache-de-nuit.md.
 */

import { formatReport, type ReverifyLine } from '../docs-a-reverifier-ligne.ts';
import { commandeDeSessionClaude } from '../lots/commandes.ts';
import { estUnResultat } from '../sauvegarde/regles.ts';

// ============================================================================
// Types
// ============================================================================

/** `flaky` : rouge à la suite complète, vert au second essai (charge, pas un défaut prouvé). */
export type TestStatus = 'green' | 'red' | 'flaky' | 'skipped';

/** Une panne qui peut durer : une étape qui ne tourne pas, ou le registre barré pas poussé. */
export type OutageKey = 'proofs' | 'verifs' | 'guards' | 'push' | 'failles' | 'sauvegarde';

/** Une étape a tourné (`data`) ou non (`failure` : pourquoi). */
export type Step<T> = { ok: true; data: T } | { ok: false; failure: string };

export interface BrokenProof {
	id: string;
	detail: string;
}

export interface ProofsData {
	/** Écarts barrés cette nuit (preuve verte). */
	struck: string[];
	/** Lignes barrées mais pas parties sur `main` : la cause, sinon `null`. */
	pushFailure: string | null;
	broken: BrokenProof[];
	/** Tous les écarts ouverts au début du rejeu, « à la main » compris. */
	open: string[];
}

export interface VerifsData {
	/** « navigateur › fichier › titre » → verdict. */
	tests: Record<string, TestStatus>;
	/** Le second essai des rouges n'a pas pu tourner : pourquoi. */
	replay?: string;
	/** WebKit pas joué ou arrêté en route (WindowServer) : pourquoi. */
	webkit?: string;
}

export interface Guard {
	name: string;
	ok: boolean;
	/** Dernières lignes de la garde quand elle est rouge. */
	detail: string;
}

/**
 * Docs dont le code a changé après leur date `verifie:` (`pnpm docs:a-reverifier`) :
 * un signal pour décider d'un lot de revérification, jamais un rouge (2026-12-13).
 */
export interface ReverifyData {
	total: number;
	/** Les premières, la plus touchée d'abord. */
	docs: ReverifyLine[];
}

/** Une PR des failles ouverte (`chore/failles-*`) et l'état de sa CI. */
export type PrState = 'green' | 'red' | 'pending';

export interface FaillesPr {
	number: number;
	url: string;
	state: PrState;
}

/** Une PR de mise à jour ouverte : `conflict` l'emporte sur l'état de la CI. */
export type DependencyState = PrState | 'conflict';

/** Une PR de mise à jour ouverte depuis plus de `DEPENDENCY_WAIT_DAYS` jours. */
export interface WaitingPr {
	number: number;
	title: string;
	state: DependencyState;
	/** Jours depuis son ouverture. */
	days: number;
}

/** Les mises à jour de dépendances (David, 2026-12-26) : celles qui attendent, celles relancées. */
export interface DependenciesData {
	waiting: WaitingPr[];
	/** Numéros des PR de Dependabot relancées cette nuit (essai : qui le seraient). */
	relaunched: number[];
	/** Relance refusée par GitHub. */
	refused: number[];
	/** Relance écrite deux fois, jamais lue par Dependabot. Absent des bilans d'avant le 2026-12-27. */
	unread?: number[];
	/** Essai : rien n'a été écrit sur GitHub. */
	trial?: boolean;
}

export interface FaillesData {
	/** Alertes Dependabot ouvertes du dépôt. */
	open: number;
	/** Dont graves (`high`, `critical`). */
	severe: number;
	/** La PR des failles déjà ouverte, ou `null`. */
	pr: FaillesPr | null;
	/** PR ouverte cette nuit ; `review` : les montées majeures qui la privent de l'auto-merge. */
	opened?: { number: number; url: string; review: string[] };
	/** Essai : ce que `pnpm audit --fix` changerait (rien n'est commité). */
	preview?: string[];
	/** Le lundi : paquets épinglés exactement, touchés par une faille et laissés tels quels. */
	pinned?: string[];
	/** Absent des bilans d'avant le 2026-12-26. */
	dependencies?: DependenciesData;
}

/** Une faille lue dans `pnpm audit --json`. */
export interface Advisory {
	module: string;
	severity: string;
	/** Versions corrigées (`>=11.0.7`). */
	patched: string;
	ghsa: string;
	title: string;
	/** Versions installées touchées. */
	installed: string[];
}

/** La sauvegarde de la base (`pnpm sauvegarde --lancer`) : les lignes de son bilan, sans donnée. */
export interface SauvegardeData {
	lines: string[];
}

export interface Night {
	/** Jour du lancement, AAAA-MM-JJ. */
	date: string;
	/** Commit de `main` joué (court). */
	commit: string;
	proofs: Step<ProofsData>;
	verifs: Step<VerifsData>;
	guards: Step<Guard[]>;
	/** 4e étape (absente des bilans d'avant le 2026-12-05). */
	failles?: Step<FaillesData>;
	/**
	 * Sauvegarde de la base, jouée en premier (absente des bilans d'avant le 2026-12-31, des
	 * essais et des tests du script).
	 */
	sauvegarde?: Step<SauvegardeData>;
	/** 5e étape (absente des bilans d'avant le 2026-12-13). */
	reverifier?: Step<ReverifyData>;
	/** Rouges nouveaux dont la notification n'est pas partie : repris la nuit suivante. */
	pending?: string[];
	/** Pannes notifiées cette nuit (la première fois, ou en rappel). */
	outages?: OutageKey[];
	/** Nuit d'avant tuée en route (verrou laissé, aucun bilan), AAAA-MM-JJ. */
	died?: string;
	/** Nuit morte dont la notification n'est pas partie : reprise la nuit suivante. */
	diedPending?: string;
	/** Tri du matin : la ligne du bilan (absente sans rouge nouveau, et avant le 2026-12-06). */
	triage?: string;
}

/**
 * Tri du matin (David, 2026-12-06) : une session Claude ouverte en fin de nuit pour trier
 * les rouges nouveaux, ou la raison de ne pas l'ouvrir.
 */
export type TriageDecision =
	{ open: true; subject: string; branch: string } | { open: false; reason: string };

/** Ce que dit le fichier verrou d'une nuit lancée. */
export interface LockContent {
	pid: number;
	/** Jour du lancement, AAAA-MM-JJ. */
	date: string;
	trial: boolean;
}

export interface ReplayLine {
	id: string;
	outcome: 'green' | 'red' | 'broken' | 'manual';
	detail?: string;
}

export type Args = { command: 'show' } | { command: 'run'; trial: boolean };

// ============================================================================
// Constantes
// ============================================================================

const TRIAGE_PREFIX = 'trier-nuit-';
/** Les rouges que le tri du matin rejoue : tests à l'écran et preuves d'écarts. */
const TRIABLE = /^(test rouge|preuve cassée) : /;

const WORST_FIRST: TestStatus[] = ['red', 'flaky', 'skipped', 'green'];
const DAY_MS = 86_400_000;
/** Une panne qui dure renotifie tous les 7 jours (David, 2026-11-25). */
const REMINDER_DAYS = 7;
/** Une nuit dure moins que cela : un verrou plus vieux est celui d'une nuit morte. */
const LOCK_MAX_MS = 8 * 3_600_000;
const OUTAGE_KEYS: OutageKey[] = ['sauvegarde', 'proofs', 'verifs', 'guards', 'push', 'failles'];
const TEST_STATUSES: TestStatus[] = ['green', 'red', 'flaky', 'skipped'];
/** Préfixe d'un fichier de test qui ne se charge pas (rouge sans test à rejouer). */
export const LOAD_ERROR = 'erreur de chargement ›';
/**
 * WebKit et WindowServer (Playwright #43066, défaut de macOS). Écran en veille — le Mac
 * mini n'a qu'une télé, toujours endormie —, WindowServer garde chaque image capturée de
 * WebKit jusqu'au réveil de l'écran, puis abandonne et ferme la session graphique (nuits du
 * 2026-11-29 et du 2026-11-30). Les traces de WebKit n'ont plus de captures (`traceFor`) ;
 * par prudence, WebKit joue À PART et EN DERNIER : pas joué si WindowServer garde déjà
 * plus de `SURFACES_BEFORE_WEBKIT` images qu'au début de la nuit, arrêté s'il en garde
 * plus de `SURFACES_DURING_WEBKIT` pendant (David, 2026-12-05).
 */
export const SURFACES_BEFORE_WEBKIT = 5_000;
export const SURFACES_DURING_WEBKIT = 20_000;
const WEBKIT = 'webkit';

const STEP_NAMES = {
	proofs: 'preuves des écarts pas jouées',
	verifs: 'vérifications à l’écran pas jouées',
	guards: 'gardes de doc pas jouées',
	failles: 'failles pas relevées',
	sauvegarde: 'sauvegarde de la base en échec',
	reverifier: 'pas relevées'
} as const;

/** Les trois étapes toujours présentes (`failles` est facultative dans le bilan). */
type StepKey = 'proofs' | 'verifs' | 'guards';

// ============================================================================
// Fonctions : lecture
// ============================================================================

function isRecord(value: unknown): value is Record<string, unknown> {
	return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function isStringArray(value: unknown): value is string[] {
	return Array.isArray(value) && value.every((v) => typeof v === 'string');
}

function playwrightStatus(status: unknown): TestStatus | null {
	if (status === 'expected') return 'green';
	if (status === 'skipped') return 'skipped';
	// `flaky` : rouge puis vert au rejeu. La suite ne rejoue rien ; s'il arrive, c'est un rouge.
	if (status === 'unexpected' || status === 'flaky') return 'red';
	return null;
}

/** Lit une suite du compte rendu ; `false` dès qu'une forme est inattendue. */
function readSuite(suite: unknown, path: string[], into: Record<string, TestStatus>): boolean {
	if (!isRecord(suite)) return false;
	const specs = suite.specs ?? [];
	const suites = suite.suites ?? [];
	if (!Array.isArray(specs) || !Array.isArray(suites)) return false;

	for (const spec of specs) {
		if (!isRecord(spec) || typeof spec.title !== 'string' || typeof spec.file !== 'string') {
			return false;
		}
		if (!Array.isArray(spec.tests)) return false;
		for (const test of spec.tests) {
			if (!isRecord(test) || typeof test.projectName !== 'string') return false;
			const status = playwrightStatus(test.status);
			if (status === null) return false;
			const key = [test.projectName, spec.file, ...path, spec.title].join(' › ');
			// Deux tests de même nom : le pire verdict, un vert n'efface jamais un rouge.
			const known = into[key];
			if (known === undefined || WORST_FIRST.indexOf(status) < WORST_FIRST.indexOf(known)) {
				into[key] = status;
			}
		}
	}
	for (const child of suites) {
		if (!isRecord(child) || typeof child.title !== 'string') return false;
		if (!readSuite(child, [...path, child.title], into)) return false;
	}
	return true;
}

/**
 * Les verdicts du compte rendu JSON de Playwright, un par test et par navigateur.
 * `null` : compte rendu illisible, ou aucun test joué (une suite vide ne prouve rien).
 */
export function playwrightTests(report: unknown): Record<string, TestStatus> | null {
	if (!isRecord(report) || !Array.isArray(report.suites)) return null;
	const tests: Record<string, TestStatus> = {};
	// Le titre d'une suite de premier niveau est son fichier : il n'entre pas dans le chemin.
	for (const suite of report.suites) {
		if (!readSuite(suite, [], tests)) return null;
	}
	if (Object.keys(tests).length === 0) return null;
	// Un fichier qui ne se charge pas n'a aucune suite : sans cette ligne, il serait un silence.
	const errors = Array.isArray(report.errors) ? report.errors : [];
	for (const error of errors) {
		const message = isRecord(error) && typeof error.message === 'string' ? error.message : '';
		const first = message.split('\n')[0].trim().slice(0, 160) || 'sans message';
		tests[`${LOAD_ERROR} ${first}`] = 'red';
	}
	return tests;
}

/** Le bilan de `pnpm ecarts rejouer --json` ; `null` si un verdict est inconnu (jamais un vert par défaut). */
export function readReplay(value: unknown): ReplayLine[] | null {
	if (!Array.isArray(value)) return null;
	const lines: ReplayLine[] = [];
	for (const line of value) {
		if (!isRecord(line) || typeof line.id !== 'string' || typeof line.outcome !== 'string') {
			return null;
		}
		const outcome = line.outcome;
		if (outcome !== 'green' && outcome !== 'red' && outcome !== 'broken' && outcome !== 'manual') {
			return null;
		}
		lines.push({
			id: line.id,
			outcome,
			...(typeof line.detail === 'string' ? { detail: line.detail } : {})
		});
	}
	return lines;
}

function isStep(value: unknown, isData: (data: unknown) => boolean): boolean {
	if (!isRecord(value)) return false;
	if (value.ok === false) return typeof value.failure === 'string';
	return value.ok === true && isData(value.data);
}

function isProofsData(data: unknown): boolean {
	return (
		isRecord(data) &&
		isStringArray(data.struck) &&
		isStringArray(data.open) &&
		(data.pushFailure === null || typeof data.pushFailure === 'string') &&
		Array.isArray(data.broken) &&
		data.broken.every(
			(b) => isRecord(b) && typeof b.id === 'string' && typeof b.detail === 'string'
		)
	);
}

function isVerifsData(data: unknown): boolean {
	return (
		isRecord(data) &&
		isRecord(data.tests) &&
		Object.values(data.tests).every((s) => TEST_STATUSES.includes(s as TestStatus)) &&
		(data.replay === undefined || typeof data.replay === 'string') &&
		(data.webkit === undefined || typeof data.webkit === 'string')
	);
}

function isDependenciesData(data: unknown): boolean {
	const isNumbers = (value: unknown): boolean =>
		Array.isArray(value) && value.every((n) => typeof n === 'number');
	return (
		isRecord(data) &&
		Array.isArray(data.waiting) &&
		data.waiting.every(
			(pr) =>
				isRecord(pr) &&
				typeof pr.number === 'number' &&
				typeof pr.title === 'string' &&
				typeof pr.days === 'number' &&
				['green', 'red', 'pending', 'conflict'].includes(String(pr.state))
		) &&
		isNumbers(data.relaunched) &&
		isNumbers(data.refused) &&
		(data.unread === undefined || isNumbers(data.unread)) &&
		(data.trial === undefined || typeof data.trial === 'boolean')
	);
}

function isSauvegardeData(data: unknown): boolean {
	return isRecord(data) && isStringArray(data.lines);
}

function isFaillesData(data: unknown): boolean {
	if (!isRecord(data)) return false;
	const pr = data.pr;
	const opened = data.opened;
	return (
		typeof data.open === 'number' &&
		typeof data.severe === 'number' &&
		(pr === null ||
			(isRecord(pr) &&
				typeof pr.number === 'number' &&
				typeof pr.url === 'string' &&
				(pr.state === 'green' || pr.state === 'red' || pr.state === 'pending'))) &&
		(opened === undefined ||
			(isRecord(opened) &&
				typeof opened.number === 'number' &&
				typeof opened.url === 'string' &&
				isStringArray(opened.review))) &&
		(data.preview === undefined || isStringArray(data.preview)) &&
		(data.pinned === undefined || isStringArray(data.pinned)) &&
		(data.dependencies === undefined || isDependenciesData(data.dependencies))
	);
}

function isGuards(data: unknown): boolean {
	return (
		Array.isArray(data) &&
		data.every(
			(g) =>
				isRecord(g) &&
				typeof g.name === 'string' &&
				typeof g.ok === 'boolean' &&
				typeof g.detail === 'string'
		)
	);
}

function isReverifyData(data: unknown): boolean {
	return (
		isRecord(data) &&
		typeof data.total === 'number' &&
		Array.isArray(data.docs) &&
		data.docs.every(
			(d) =>
				isRecord(d) &&
				typeof d.doc === 'string' &&
				typeof d.verifie === 'string' &&
				typeof d.count === 'number'
		)
	);
}

/** La sortie de `pnpm docs:a-reverifier --json`, ou `null` si elle est illisible. */
export function parseReverify(output: string): ReverifyData | null {
	try {
		const data: unknown = JSON.parse(output.trim().split('\n').at(-1) ?? '');
		return isReverifyData(data) ? (data as ReverifyData) : null;
	} catch {
		return null;
	}
}

/** Une nuit relue du disque : un fichier abîmé ne sert pas de veille. */
export function isNight(value: unknown): value is Night {
	return (
		isRecord(value) &&
		typeof value.date === 'string' &&
		typeof value.commit === 'string' &&
		isStep(value.proofs, isProofsData) &&
		isStep(value.verifs, isVerifsData) &&
		isStep(value.guards, isGuards) &&
		(value.failles === undefined || isStep(value.failles, isFaillesData)) &&
		(value.sauvegarde === undefined || isStep(value.sauvegarde, isSauvegardeData)) &&
		(value.reverifier === undefined || isStep(value.reverifier, isReverifyData)) &&
		(value.pending === undefined || isStringArray(value.pending)) &&
		(value.died === undefined || typeof value.died === 'string') &&
		(value.diedPending === undefined || typeof value.diedPending === 'string') &&
		(value.triage === undefined || typeof value.triage === 'string') &&
		(value.outages === undefined ||
			(isStringArray(value.outages) &&
				value.outages.every((k) => OUTAGE_KEYS.includes(k as OutageKey))))
	);
}

// ============================================================================
// Fonctions : rouges nouveaux
// ============================================================================

/** La dernière nuit où l'étape a tourné : la veille en panne ne fait rien oublier. */
function lastData<K extends StepKey>(
	previous: Night[],
	key: K
): Extract<Night[K], { ok: true }>['data'] | null {
	for (const night of previous) {
		const step: Step<unknown> = night[key];
		if (step.ok) return step.data as Extract<Night[K], { ok: true }>['data'];
	}
	return null;
}

function redTests(data: VerifsData | null): string[] {
	if (data === null) return [];
	return Object.entries(data.tests)
		.filter(([, status]) => status === 'red')
		.map(([name]) => name);
}

/**
 * Ce qui est rouge cette nuit et ne l'était pas : seul motif d'une notification.
 * `previous` : les nuits passées, la plus récente d'abord.
 */
export function newReds(previous: Night[], current: Night): string[] {
	const reds = outageNotices(previous, current).map((notice) => notice.line);

	if (current.proofs.ok) {
		const before = lastData(previous, 'proofs');
		const { broken } = current.proofs.data;
		const known = new Set((before?.broken ?? []).map((b) => b.id));
		for (const proof of broken) {
			if (!known.has(proof.id)) reds.push(`preuve cassée : ${proof.id} (${proof.detail})`);
		}
	}

	if (current.verifs.ok) {
		const known = new Set(redTests(lastData(previous, 'verifs')));
		for (const name of redTests(current.verifs.data)) {
			if (!known.has(name)) reds.push(`test rouge : ${name}`);
		}
	}

	if (current.guards.ok) {
		const before = lastData(previous, 'guards') ?? [];
		const known = new Set(before.filter((g) => !g.ok).map((g) => g.name));
		for (const guard of current.guards.data) {
			if (!guard.ok && !known.has(guard.name)) reds.push(`garde de doc rouge : ${guard.name}`);
		}
	}

	return reds;
}

/**
 * La panne d'une nuit : vrai, faux, ou `null` quand la nuit ne permet pas de le
 * savoir (registre : preuves pas jouées, ou rien à pousser). Une nuit `null` ne
 * coupe pas une panne qui dure, elle est sautée.
 */
function outageIn(night: Night, key: OutageKey): boolean | null {
	if (key === 'failles' || key === 'sauvegarde') {
		const step = night[key];
		return step === undefined ? null : !step.ok;
	}
	if (key !== 'push') return !night[key].ok;
	if (!night.proofs.ok || night.proofs.data.struck.length === 0) return null;
	return night.proofs.data.pushFailure !== null;
}

function outageLine(current: Night, key: OutageKey): string {
	if (key === 'push' && current.proofs.ok) {
		const { pushFailure, struck } = current.proofs.data;
		return `lignes barrées mais pas poussées sur main (${pushFailure}) : ${struck.join(', ')}`;
	}
	const step = current[key as StepKey | 'failles' | 'sauvegarde'];
	return `${STEP_NAMES[key as StepKey | 'failles' | 'sauvegarde']} : ${step === undefined || step.ok ? '' : step.failure}`;
}

function daysBetween(from: string, to: string): number {
	return Math.round((Date.parse(to) - Date.parse(from)) / DAY_MS);
}

/**
 * Les pannes à notifier cette nuit : une panne neuve, ou une panne qui dure
 * depuis 7 jours au moins sans avoir été notifiée. Le début d'une panne compte
 * comme notifié (nuits écrites avant `outages`, notification pas partie : celle-ci
 * est reprise par `pending`).
 */
function outageNotices(previous: Night[], current: Night): Array<{ key: OutageKey; line: string }> {
	const notices: Array<{ key: OutageKey; line: string }> = [];
	for (const key of OUTAGE_KEYS) {
		if (outageIn(current, key) !== true) continue;
		let start: string | null = null;
		let lastNotified: string | null = null;
		for (const night of previous) {
			const down = outageIn(night, key);
			if (down === null) continue;
			if (!down) break;
			start = night.date;
			if (lastNotified === null && night.outages?.includes(key)) lastNotified = night.date;
		}
		const line = outageLine(current, key);
		if (start === null) {
			notices.push({ key, line });
		} else if (daysBetween(lastNotified ?? start, current.date) >= REMINDER_DAYS) {
			notices.push({ key, line: `rappel (panne depuis le ${start}) : ${line}` });
		}
	}
	return notices;
}

/** Les pannes notifiées cette nuit, à garder dans son bilan (`outages`). */
export function notifiedOutages(previous: Night[], current: Night): OutageKey[] {
	return outageNotices(previous, current).map((notice) => notice.key);
}

/**
 * Le second essai des rouges : un rouge vert au second essai devient instable.
 * Absent du second essai (il ne s'est pas chargé) : rouge, jamais un vert par défaut.
 */
export function mergeReplay(
	first: Record<string, TestStatus>,
	replay: Record<string, TestStatus>
): Record<string, TestStatus> {
	const merged: Record<string, TestStatus> = { ...first };
	for (const [name, status] of Object.entries(first)) {
		if (status === 'red' && replay[name] === 'green') merged[name] = 'flaky';
	}
	return merged;
}

/** Mois abrégés d'une notification (sans barre oblique ni point suivi d'une lettre) */
const MONTHS = [
	'janv.',
	'févr.',
	'mars',
	'avr.',
	'mai',
	'juin',
	'juil.',
	'août',
	'sept.',
	'oct.',
	'nov.',
	'déc.'
];

/** La phrase de la notification : un nombre, rien du contenu (ntfy est un service extérieur). */
export function notificationPhrase(reds: string[], died: string | null = null): string {
	const n = reds.length;
	const bilan = `bilan de la nuit à lire (${n} ${n > 1 ? 'rouges nouveaux' : 'rouge nouveau'})`;
	if (died === null) return bilan;
	// « 28 nov. », jamais « 28/11 » : `pnpm prevenir` refuse une barre oblique (un chemin)
	const [, month, day] = died.split('-');
	const dead = `nuit du ${Number(day)} ${MONTHS[Number(month) - 1] ?? month} morte en route`;
	return n === 0 ? `${dead}, sans bilan` : `${dead} ; ${bilan}`;
}

/**
 * `pnpm prevenir` sort en 0 même sans réseau : seule sa ligne « envoyé » fait foi.
 * (« déjà envoyé » : même message il y a moins de 10 minutes, David est prévenu.)
 */
export function deliveredNotice(status: number | null, lastLine: string): boolean {
	return status === 0 && /^(✅ envoyé|⏸ déjà envoyé)/.test(lastLine);
}

/** Les écarts que `pnpm ecarts rejouer --barrer` dit avoir barrés (sa sortie fait foi), ou `null`. */
export function struckIds(output: string): string[] | null {
	const struck = /^Barré dans le registre : (.+?)\. À commiter/m.exec(output);
	return struck === null ? null : struck[1].split(', ');
}

/** Un verrou dont le processus a disparu, ou plus vieux qu'une nuit, est périmé. */
export function lockIsStale(lock: { alive: boolean; ageMs: number }): boolean {
	return !lock.alive || lock.ageMs >= LOCK_MAX_MS;
}

/** Le verrou écrit au lancement : `<pid> <date>[ essai]`. */
export function lockText(pid: number, date: string, trial: boolean): string {
	return `${pid} ${date}${trial ? ' essai' : ''}\n`;
}

/**
 * Lit un verrou. Un verrou écrit avant le 2026-11-29 ne porte que le processus : sa
 * date est alors celle du fichier (`fileDate`, il est écrit au lancement).
 */
export function readLock(text: string, fileDate: string): LockContent {
	const [pid = '', date = fileDate, mode = ''] = text.trim().split(/\s+/);
	return { pid: Number(pid), date, trial: mode === 'essai' };
}

/**
 * La nuit tuée en route (machine, session graphique ou processus arrêtés avant
 * le bilan) : verrou périmé, pas un essai, aucun bilan à sa date. Sinon `null`.
 */
export function deadNight(
	lock: { alive: boolean; ageMs: number; date: string; trial: boolean } | null,
	nightDates: string[]
): string | null {
	if (lock === null || lock.trial || !lockIsStale(lock)) return null;
	return nightDates.includes(lock.date) ? null : lock.date;
}

/** Ce dont David doit être prévenu : les rouges nouveaux, et ceux de la veille restés sans notification. */
export function redsToNotify(previous: Night[], current: Night): string[] {
	const unsent = previous.at(0)?.pending ?? [];
	return [...new Set([...unsent, ...newReds(previous, current)])];
}

/** Nuits manquées entre le dernier bilan et aujourd'hui (0 : celui de ce matin ou d'hier). */
export function staleDays(lastDate: string, today: string): number {
	const days = Math.round((Date.parse(today) - Date.parse(lastDate)) / DAY_MS);
	return Number.isFinite(days) ? Math.max(0, days - 1) : 0;
}

/** Les écarts entrés au registre depuis la dernière nuit où les preuves ont tourné. */
export function newGaps(previous: Night[], current: Night): string[] {
	const before = lastData(previous, 'proofs');
	if (before === null || !current.proofs.ok) return [];
	// Un écart barré la veille n'est plus dans `open` : il ne peut pas revenir comme « nouveau ».
	const known = new Set([...before.open, ...before.struck]);
	return current.proofs.data.open.filter((id) => !known.has(id));
}

// ============================================================================
// Fonctions : tri du matin
// ============================================================================

/**
 * Ouvrir ou non la session du tri du matin. `null` : aucun test rouge ni preuve cassée nouveaux. Jamais deux tris
 * à la fois : celui d'une nuit d'avant encore ouvert (fenêtre tmux) l'empêche.
 */
export function triageDecision(
	reds: string[],
	windows: string[],
	date: string
): TriageDecision | null {
	// Une panne d'étape ou une garde de doc ne se trie pas en rejouant : la session n'y peut rien
	const triable = reds.filter((red) => TRIABLE.test(red));
	if (triable.length === 0) return null;
	// Aucun seuil (David, 2026-12-10) : un test cassé par un changement voulu rougit sur les cinq
	// navigateurs, 27 et 113 rouges les nuits du 9 et du 10 n'étaient pas une panne. Le tri rejoue et le dit.
	const running = windows.find((name) => name.startsWith(TRIAGE_PREFIX));
	if (running !== undefined) return { open: false, reason: `${running} encore ouvert` };
	return { open: true, subject: `${TRIAGE_PREFIX}${date}`, branch: `test/verifs-nuit-${date}` };
}

/** La commande de la fenêtre tmux du tri : `chemins` complète le PATH minimal de launchd. */
export function triageCommand(
	date: string,
	principal: string,
	worktree: string,
	chemins: string[]
): string {
	return commandeDeSessionClaude({
		worktree,
		principal,
		argument: `/trier-nuit ${date}`,
		nom: `${TRIAGE_PREFIX}${date}`,
		chemins
	});
}

/** La ligne du bilan : la décision, ou la panne à l'ouverture (texte). */
export function triageLine(outcome: TriageDecision | string): string {
	if (typeof outcome === 'string') return `⚠️ Tri du matin : pas ouvert, ${outcome}`;
	return outcome.open
		? `Tri du matin : session ${outcome.subject} ouverte (tmux, Remote Control)`
		: `Tri du matin : pas ouvert (${outcome.reason})`;
}

/** Les mots ajoutés à la notification : sans détail ni barre oblique (`pnpm prevenir`). */
export function triageNote(outcome: TriageDecision | string): string {
	if (typeof outcome === 'string') return 'tri du matin en panne';
	return outcome.open ? 'tri du matin ouvert' : 'pas de tri du matin';
}

// ============================================================================
// Fonctions : bilan
// ============================================================================

function plural(count: number, word: string): string {
	return `${count} ${word}${count > 1 ? 's' : ''}`;
}

function indent(text: string, prefix: string): string {
	return text
		.split('\n')
		.map((line) => `${prefix}${line}`)
		.join('\n');
}

function proofsBlock(current: Night, previous: Night[]): string {
	if (!current.proofs.ok) return `Écarts : ${STEP_NAMES.proofs} : ${current.proofs.failure}`;
	const { struck, pushFailure, broken, open } = current.proofs.data;
	const lines = [`Écarts : ${plural(open.length - struck.length, 'ouvert')}`];
	if (struck.length > 0) {
		const pushed = pushFailure === null ? '' : ` — ⚠️ pas poussés sur main : ${pushFailure}`;
		lines.push(`  clos cette nuit (${struck.length}) : ${struck.join(', ')}${pushed}`);
	}
	if (broken.length > 0) {
		const list = broken.map((b) => `${b.id} (${b.detail})`).join(' · ');
		lines.push(`  preuves cassées (${broken.length}) : ${list}`);
	}
	const gaps = newGaps(previous, current);
	if (gaps.length > 0) {
		lines.push(`  entrés au registre depuis la veille (${gaps.length}) : ${gaps.join(', ')}`);
	}
	return lines.join('\n');
}

function verifsBlock(current: Night): string {
	const title = 'Vérifications à l’écran';
	if (!current.verifs.ok) return `${title} : ${STEP_NAMES.verifs} : ${current.verifs.failure}`;
	const { tests, replay, webkit } = current.verifs.data;
	const statuses = Object.values(tests);
	const count = (status: TestStatus): number => statuses.filter((s) => s === status).length;
	const flaky = count('flaky') > 0 ? `, ${plural(count('flaky'), 'instable')}` : '';
	const lines = [
		`${title} : ${plural(count('green'), 'vert')}, ${plural(count('red'), 'rouge')}${flaky}, ${plural(count('skipped'), 'sauté')}`
	];
	if (replay !== undefined) lines.push(`  ⚠️ second essai pas joué : ${replay}`);
	if (webkit !== undefined) lines.push(`  ⚠️ WebKit : ${webkit}`);
	for (const name of redTests(current.verifs.data)) lines.push(`  rouge : ${name}`);
	for (const [name, status] of Object.entries(tests)) {
		if (status === 'flaky') lines.push(`  instable (vert au second essai) : ${name}`);
	}
	return lines.join('\n');
}

function guardsBlock(current: Night): string {
	if (!current.guards.ok) return `Gardes de doc : ${STEP_NAMES.guards} : ${current.guards.failure}`;
	const red = current.guards.data.filter((g) => !g.ok);
	if (red.length === 0) return `Gardes de doc : ${plural(current.guards.data.length, 'verte')}`;
	const lines = [`Gardes de doc : ${plural(red.length, 'rouge')}`];
	for (const guard of red) {
		lines.push(`  ${guard.name}`);
		if (guard.detail !== '') lines.push(indent(guard.detail, '      '));
	}
	return lines.join('\n');
}

const DEPENDENCY_STATES: Record<DependencyState, string> = {
	green: 'verte',
	red: 'rouge',
	pending: 'en cours',
	conflict: 'en conflit'
};

/** La ligne « Failles » du bilan (sans le bloc d'essai). */
export function faillesLine(data: FaillesData): string {
	const { open, severe, pr, opened } = data;
	const counts = `${plural(open, 'ouverte')} (${plural(severe, 'grave')})`;
	let state = 'aucune';
	if (opened !== undefined) {
		const how =
			opened.review.length === 0 ? 'auto-merge' : `à relire : ${opened.review.join(', ')}`;
		state = `#${opened.number} ouverte cette nuit (${how})`;
	} else if (pr !== null) {
		state = `#${pr.number} ${DEPENDENCY_STATES[pr.state]}`;
	}
	return `Failles : ${counts} · PR des failles : ${state}`;
}

function sauvegardeBlock(current: Night): string | null {
	const step = current.sauvegarde;
	if (step === undefined) return null;
	if (!step.ok) return `Sauvegarde de la base : ⚠️ ${STEP_NAMES.sauvegarde} : ${step.failure}`;
	const [first, ...others] = step.data.lines;
	return [`Sauvegarde de la base : ${first ?? 'faite'}`, ...others.map((l) => `  ${l}`)].join('\n');
}

/**
 * Le résultat de `pnpm sauvegarde --lancer --json=…`, relu par la nuit. `status` : le code de
 * sortie, `null` au délai. Sans résultat lisible et cohérent avec le code : une panne.
 */
export function readSauvegarde(value: unknown, status: number | null): Step<SauvegardeData> {
	if (estUnResultat(value) && value.ok === (status === 0)) {
		return value.ok
			? { ok: true, data: { lines: value.lignes } }
			: { ok: false, failure: value.echec ?? 'échec sans cause' };
	}
	return {
		ok: false,
		failure:
			status === null
				? 'aucun résultat (arrêtée au délai) ; si la répétition tournait, la pile de test contient peut-être les données restaurées : pnpm db:test:reset'
				: `aucun résultat (code ${status})`
	};
}

function faillesBlock(current: Night): string | null {
	const step = current.failles;
	if (step === undefined) return null;
	if (!step.ok) return `Failles : ${STEP_NAMES.failles} : ${step.failure}`;
	const lines = [faillesLine(step.data)];
	if (step.data.preview !== undefined) {
		const preview = step.data.preview;
		lines.push(
			preview.length === 0
				? '  audit --fix ne changerait rien'
				: `  audit --fix changerait : ${preview.join(' · ')}`
		);
	}
	for (const pin of step.data.pinned ?? []) lines.push(`  épinglé, à trier : ${pin}`);
	return lines.join('\n');
}

/** Les mises à jour qui attendent et celles relancées ; `null` s'il n'y a rien à dire. */
function dependenciesBlock(current: Night): string | null {
	const step = current.failles;
	if (step === undefined || !step.ok || step.data.dependencies === undefined) return null;
	const { waiting, relaunched, refused, unread = [], trial } = step.data.dependencies;
	if (waiting.length + relaunched.length + refused.length + unread.length === 0) return null;
	const numbers = (list: number[]): string => list.map((n) => `#${n}`).join(', ');
	const lines = [
		`Mises à jour ouvertes depuis plus de ${DEPENDENCY_WAIT_DAYS} jours : ${waiting.length}`
	];
	for (const pr of waiting) {
		lines.push(`  #${pr.number} ${pr.title} (${DEPENDENCY_STATES[pr.state]}, ${pr.days} jours)`);
	}
	if (relaunched.length > 0) {
		lines.push(`  ${trial ? 'à relancer (essai)' : 'relancées'} : ${numbers(relaunched)}`);
	}
	if (refused.length > 0) lines.push(`  ⚠️ relance refusée : ${numbers(refused)}`);
	if (unread.length > 0) {
		lines.push(`  ⚠️ relance pas lue par Dependabot : ${numbers(unread)}`);
	}
	return lines.join('\n');
}

function reverifierBlock(current: Night): string | null {
	const step = current.reverifier;
	if (step === undefined) return null;
	if (!step.ok) return `Docs à revérifier : ${STEP_NAMES.reverifier} : ${step.failure}`;
	const { total, docs } = step.data;
	if (total === 0) return 'Docs à revérifier : aucune';
	return [
		`Docs à revérifier : ${total} (code modifié après leur date verifie:)`,
		...formatReport(docs, total).map((line) => `  ${line}`)
	].join('\n');
}

/** La phrase du bilan et de `pnpm nuit` pour une nuit tuée en route. */
export function deadNightLine(date: string): string {
	return `⚠️ La nuit du ${date} est morte en route, sans bilan (cause : launchd.log, rapports de plantage de macOS).`;
}

/** Le bilan d'une nuit, tel que `pnpm nuit` l'affiche. `previous` : la plus récente d'abord. */
export function formatSummary(current: Night, previous: Night[]): string {
	const reds = newReds(previous, current);
	const list =
		reds.length === 0
			? 'Aucun rouge nouveau.'
			: `Rouges nouveaux (${reds.length})\n${reds.map((r) => `  ${r}`).join('\n')}`;
	const head =
		previous.length === 0 ? `Première nuit : tout rouge compte comme nouveau.\n${list}` : list;
	const died = current.died === undefined ? [] : [deadNightLine(current.died)];
	return [
		`Nuit du ${current.date} (main ${current.commit})`,
		...died,
		head,
		sauvegardeBlock(current),
		proofsBlock(current, previous),
		verifsBlock(current),
		guardsBlock(current),
		faillesBlock(current),
		dependenciesBlock(current),
		reverifierBlock(current),
		current.triage ?? null
	]
		.filter((block): block is string => block !== null)
		.join('\n\n');
}

/**
 * Un processus et tous ses descendants, d'après `ps -axo pid=,ppid=`. pnpm met
 * chaque script dans son propre groupe : arrêter un groupe ne suffit pas, il
 * faut suivre la parenté.
 */
export function processTree(psOutput: string, root: number): number[] {
	const children = new Map<number, number[]>();
	for (const line of psOutput.split('\n')) {
		const [pid, parent] = line.trim().split(/\s+/).map(Number);
		if (!Number.isInteger(pid) || !Number.isInteger(parent)) continue;
		children.set(parent, [...(children.get(parent) ?? []), pid]);
	}
	const tree = [root];
	for (let i = 0; i < tree.length; i++) {
		for (const child of children.get(tree[i]) ?? []) {
			if (!tree.includes(child)) tree.push(child);
		}
	}
	return tree;
}

/** Les arguments de `pnpm nuit`, ou `null` : on affiche l'usage. */
export function parseArgs(args: string[]): Args | null {
	if (args.length === 0) return { command: 'show' };
	if (!args.includes('--lancer')) return null;
	if (args.some((a) => a !== '--lancer' && a !== '--essai')) return null;
	return { command: 'run', trial: args.includes('--essai') };
}

/**
 * Arguments de Playwright d'une partie de la nuit : `main`, les projets dont le moteur
 * n'est pas WebKit ; `webkit`, les siens, joués après. `NUIT_VERIFS` passe devant les
 * deux ; s'il nomme ses projets (`--project`), il est joué tel quel dans `main` et
 * `webkit` n'a rien à jouer (`null`).
 */
export function nightVerifsArgs(
	filter: readonly string[],
	projects: readonly { name: string; engine: string }[],
	part: 'main' | 'webkit'
): string[] | null {
	if (filter.some((arg) => arg === '--project' || arg.startsWith('--project='))) {
		return part === 'main' ? [...filter] : null;
	}
	const played = projects.filter((project) => (project.engine === WEBKIT) === (part === WEBKIT));
	if (played.length === 0) return null;
	return [...played.map((project) => `--project=${project.name}`), ...filter];
}

/** Le nombre d'images que garde WindowServer, lu dans la sortie de `ioclasscount IOSurface`. */
export function surfaceCount(output: string): number | null {
	const found = /IOSurface = (\d+)/.exec(output);
	return found === null ? null : Number(found[1]);
}

/** Pourquoi WebKit ne joue pas cette nuit, ou `null` : il joue. */
export function webkitHold(start: number | null, now: number | null): string | null {
	if (start === null || now === null) return 'compteur des images de WindowServer illisible';
	const kept = now - start;
	if (kept <= SURFACES_BEFORE_WEBKIT) return null;
	return `WindowServer garde déjà ${kept} images de plus qu’au début de la nuit (au plus ${SURFACES_BEFORE_WEBKIT})`;
}

/** Pourquoi arrêter WebKit en route, ou `null` ; un compteur illisible ne l'arrête pas. */
export function webkitRunaway(start: number, now: number | null): string | null {
	if (now === null || now - start <= SURFACES_DURING_WEBKIT) return null;
	return `arrêté : WindowServer a gardé ${now - start} images pendant WebKit (au plus ${SURFACES_DURING_WEBKIT})`;
}

/**
 * La ligne qui dit pourquoi une commande a échoué : la dernière, hors pile d'appels et hors la
 * ligne que pnpm ajoute. Nuit du 2026-12-27 : le bilan disait « Command failed with exit code 1 »
 * pour un navigateur absent. Un `.lock` laissé par un git tué passe devant : git le dit d'abord,
 * puis finit par un conseil (« Another git process seems to be running… »).
 */
export function failureLine(output: string): string {
	const lines = output
		.split('\n')
		.map((line) => line.trimEnd())
		.filter((line) => line !== '');
	const telling = lines.filter((line) => !/^\s+at |^\s*\[?ELIFECYCLE\]?/.test(line));
	return telling.find(gitLockLeft) ?? telling.at(-1) ?? lines.at(-1) ?? '';
}

/**
 * Rejoue `attempt` jusqu'à ce qu'il réussisse (`null`), au plus `tries` fois, avec une pause
 * entre deux essais. Rend `null`, ou la dernière cause avec le nombre d'essais. Une cause
 * que `hopeless` reconnaît (attendre n'y changera rien) arrête tout de suite. Défaut 12
 * (2026-12-02) : internet coupé une heure à 2 h, le `git fetch` de la préparation tuait la nuit.
 */
export async function withPatience(
	attempt: () => Promise<string | null>,
	options: {
		tries: number;
		pauseMs: number;
		sleep: (ms: number) => Promise<void>;
		hopeless?: (failure: string) => boolean;
		onFailure?: (failure: string, rank: number) => void;
	}
): Promise<string | null> {
	if (options.tries < 1) throw new Error('withPatience : au moins un essai');
	let failure: string | null = null;
	let rank = 0;
	while (rank < options.tries) {
		rank++;
		failure = await attempt();
		if (failure === null) return null;
		options.onFailure?.(failure, rank);
		if (options.hopeless?.(failure) === true) break;
		if (rank < options.tries) await options.sleep(options.pauseMs);
	}
	return rank > 1 ? `${failure} (${rank} essais)` : failure;
}

/**
 * Un `.lock` laissé dans le dépôt (git tué en pleine écriture) : réessayer ne sert à rien, et
 * la tâche ne l'efface jamais à l'aveugle.
 */
export function gitLockLeft(failure: string): boolean {
	return /\.lock'?: File exists/.test(failure);
}

// ============================================================================
// Fonctions : failles (PR du lundi)
// ============================================================================

/** Le jour de la nuit (AAAA-MM-JJ) est un lundi. */
export function isMonday(date: string): boolean {
	return new Date(`${date}T12:00:00Z`).getUTCDay() === 1;
}

/** Alertes ouvertes et graves, d'après `gh api … --jq '.[].security_advisory.severity'` (une gravité par ligne). */
export function countAlerts(output: string): { open: number; severe: number } {
	const severities = output
		.split('\n')
		.map((line) => line.trim())
		.filter((line) => line !== '');
	return {
		open: severities.length,
		severe: severities.filter((s) => s === 'high' || s === 'critical').length
	};
}

/** L'état de la CI d'une PR, d'après `statusCheckRollup` de `gh pr list --json` (vide : en cours). */
export function prState(rollup: unknown): PrState {
	const items = Array.isArray(rollup) ? rollup : [];
	let pending = items.length === 0;
	for (const item of items) {
		if (!isRecord(item)) continue;
		if (typeof item.status === 'string') {
			if (item.status !== 'COMPLETED') {
				pending = true;
			} else if (!['SUCCESS', 'NEUTRAL', 'SKIPPED'].includes(String(item.conclusion))) {
				return 'red';
			}
		} else if (item.state === 'FAILURE' || item.state === 'ERROR') {
			return 'red';
		} else if (item.state !== 'SUCCESS') {
			pending = true;
		}
	}
	return pending ? 'pending' : 'green';
}

/** La PR des failles ouverte parmi `gh pr list --json number,url,headRefName,statusCheckRollup`, ou `null`. */
export function parseFaillesPr(list: unknown): FaillesPr | null {
	if (!Array.isArray(list)) throw new Error('liste des PR illisible');
	for (const pr of list) {
		if (
			isRecord(pr) &&
			typeof pr.number === 'number' &&
			typeof pr.url === 'string' &&
			typeof pr.headRefName === 'string' &&
			pr.headRefName.startsWith('chore/failles-')
		) {
			return { number: pr.number, url: pr.url, state: prState(pr.statusCheckRollup) };
		}
	}
	return null;
}

/** Au-delà, une PR de mise à jour est nommée au bilan, et une CI verte est dite périmée. */
export const DEPENDENCY_WAIT_DAYS = 7;

export interface DependencyPr extends WaitingPr {
	/** Ouverte par Dependabot : la seule sorte que `@dependabot rebase` relance. */
	dependabot: boolean;
	/** Jours depuis la fin du dernier contrôle ; `null` si aucun n'est daté. */
	checkedDays: number | null;
}

/** Jours entiers entre une date ISO et `now` ; `null` si elle est illisible. */
function daysSince(date: unknown, now: Date): number | null {
	const time = typeof date === 'string' ? Date.parse(date) : NaN;
	return Number.isNaN(time) ? null : Math.floor((now.getTime() - time) / 86_400_000);
}

/** Les PR de mise à jour (Dependabot, `chore/failles-*`) parmi celles de `gh pr list --json …`. */
export function parseDependencyPrs(list: unknown, now: Date): DependencyPr[] {
	if (!Array.isArray(list)) throw new Error('liste des PR illisible');
	return list.flatMap((pr: unknown): DependencyPr[] => {
		if (!isRecord(pr) || typeof pr.number !== 'number' || typeof pr.title !== 'string') return [];
		const dependabot = isRecord(pr.author) && pr.author.login === 'app/dependabot';
		const failles =
			typeof pr.headRefName === 'string' && pr.headRefName.startsWith('chore/failles-');
		if (!dependabot && !failles) return [];
		const checks = Array.isArray(pr.statusCheckRollup) ? pr.statusCheckRollup : [];
		const ages = checks.flatMap((c) => (isRecord(c) ? (daysSince(c.completedAt, now) ?? []) : []));
		return [
			{
				number: pr.number,
				title: pr.title,
				dependabot,
				state: pr.mergeable === 'CONFLICTING' ? 'conflict' : prState(checks),
				days: daysSince(pr.createdAt, now) ?? 0,
				checkedDays: ages.length === 0 ? null : Math.min(...ages)
			}
		];
	});
}

/**
 * Les PR de Dependabot à relancer : rouges ou en conflit (la cause est souvent sur `main`, corrigée
 * depuis : #4466, rouge d'une faille d'un autre paquet), ou vertes sur une CI périmée.
 */
export function toRelaunch(prs: DependencyPr[]): DependencyPr[] {
	return prs.filter(
		(pr) =>
			pr.dependabot &&
			(pr.state === 'red' ||
				pr.state === 'conflict' ||
				(pr.state === 'green' && (pr.checkedDays ?? 0) > DEPENDENCY_WAIT_DAYS))
	);
}

/** Regards sur le 👍 après chaque relance, et la pause avant chacun : une minute en tout. */
const RELAUNCH_CHECKS = 4;
const RELAUNCH_PAUSE_MS = 15_000;
const RELAUNCH_SENDS = 2;

/** Le numéro du commentaire dans la réponse de `gh pr comment` (son adresse), ou `null`. */
export function commentId(output: string): string | null {
	return /#issuecomment-(\d+)/.exec(output)?.[1] ?? null;
}

/**
 * Relance une PR de Dependabot et attend qu'il l'ait lue : il met un 👍 sur le commentaire en
 * quelques secondes. Pas lue en une minute, elle est renvoyée une fois. Nuit du 2026-12-27 : une
 * relance envoyée seule s'est perdue, et le bilan la disait faite.
 */
export async function relaunchUntilRead(effects: {
	/** Écrit la relance ; rend le numéro du commentaire, `null` si GitHub la refuse. */
	send: () => Promise<string | null>;
	isRead: (id: string) => Promise<boolean>;
	sleep: (ms: number) => Promise<void>;
}): Promise<'read' | 'unread' | 'refused'> {
	const sent: string[] = [];
	while (sent.length < RELAUNCH_SENDS) {
		const id = await effects.send();
		if (id === null) return sent.length === 0 ? 'refused' : 'unread';
		sent.push(id);
		for (let check = 0; check < RELAUNCH_CHECKS; check++) {
			await effects.sleep(RELAUNCH_PAUSE_MS);
			// La première peut être lue en retard, pendant l'attente de la seconde.
			for (const comment of sent) if (await effects.isRead(comment)) return 'read';
		}
	}
	return 'unread';
}

/** Les failles de `pnpm audit --json` ; `null` si la forme est inattendue. */
export function parseAudit(value: unknown): Advisory[] | null {
	if (!isRecord(value) || !isRecord(value.advisories)) return null;
	const advisories: Advisory[] = [];
	for (const entry of Object.values(value.advisories)) {
		if (
			!isRecord(entry) ||
			typeof entry.module_name !== 'string' ||
			typeof entry.severity !== 'string' ||
			typeof entry.github_advisory_id !== 'string'
		) {
			return null;
		}
		const findings = Array.isArray(entry.findings) ? entry.findings : [];
		advisories.push({
			module: entry.module_name,
			severity: entry.severity,
			patched: typeof entry.patched_versions === 'string' ? entry.patched_versions : '',
			ghsa: entry.github_advisory_id,
			title: typeof entry.title === 'string' ? entry.title : '',
			installed: findings.flatMap((f) =>
				isRecord(f) && typeof f.version === 'string' ? [f.version] : []
			)
		});
	}
	return advisories;
}

/** Les versions installées touchées, par paquet (pour juger une clé neuve de `overrides`). */
export function installedVersions(advisories: Advisory[]): Record<string, string[]> {
	const installed: Record<string, string[]> = {};
	for (const advisory of advisories) {
		const known = installed[advisory.module] ?? [];
		installed[advisory.module] = [...new Set([...known, ...advisory.installed])];
	}
	return installed;
}

/** Les planchers de la section `overrides:` de pnpm-workspace.yaml (clé → valeur, sans guillemets ni commentaire). */
export function parseOverrides(yaml: string): Record<string, string> {
	const overrides: Record<string, string> = {};
	let inside = false;
	for (const line of yaml.split('\n')) {
		if (/^overrides:\s*$/.test(line)) {
			inside = true;
			continue;
		}
		if (!inside) continue;
		// Une ligne sans retrait (ni commentaire ni vide) ferme la section.
		if (/^\S/.test(line) && !line.startsWith('#')) break;
		const found = /^\s+(['"]?)([^'":\s#][^'":]*?)\1:\s*(['"]?)(.+?)\3(?:\s+#.*)?\s*$/.exec(line);
		if (found !== null) overrides[found[2]] = found[4];
	}
	return overrides;
}

/** Le premier nombre d'une version ou d'un plancher (`>=7.5.21` → 7, `^3.4.12` → 3). */
function majorOf(spec: string): number | null {
	const found = /\d+/.exec(spec);
	return found === null ? null : Number(found[0]);
}

/** Le paquet d'une clé d'override (`@scope/nom@2` → `@scope/nom`, `cookie@<0.7.0` → `cookie`). */
function overridePackage(key: string): string {
	return /^@?[^@]+/.exec(key)?.[0] ?? key;
}

/**
 * Les planchers posés ou changés qui font passer à une majeure plus haute : ceux-là se relisent,
 * l'auto-merge est refusé. Une clé neuve se compare à la plus basse version installée (`installed`,
 * lue dans l'audit d'avant) parmi celles que son sélecteur prend : `semver@>=7.0.0 <7.8.6` ne relève
 * pas la 5.7.2 (fausse alerte « semver 5 → 7 », #4376). Aucune, ou sélecteur illisible : la plus
 * basse de toutes ; version inconnue : `?`, donc à relire.
 */
export function majorBumps(
	before: Record<string, string>,
	after: Record<string, string>,
	installed: Record<string, string[]>
): string[] {
	const bumps: string[] = [];
	for (const [key, value] of Object.entries(after)) {
		if (before[key] === value) continue;
		const next = majorOf(value);
		const name = overridePackage(key);
		let previous: number | null;
		if (before[key] !== undefined) {
			previous = majorOf(before[key]);
		} else {
			const all = installed[name] ?? [];
			const selector = selectorOf(key);
			const selected = all.filter((v) => {
				const version = parseVersion(v);
				if (selector === null || version === null) return false;
				return isSubset({ lo: version, loIncl: true, hi: version, hiIncl: true }, selector);
			});
			const majors = (selected.length > 0 ? selected : all).flatMap((v) => majorOf(v) ?? []);
			previous = majors.length === 0 ? null : Math.min(...majors);
		}
		// Ni numéro ni version (`workspace:*`, `latest`) : on ne sait pas où ça mène, à relire.
		if (next === null) {
			bumps.push(`${name} ${previous ?? '?'} → ?`);
			continue;
		}
		if (previous === null || next > previous) bumps.push(`${name} ${previous ?? '?'} → ${next}`);
	}
	return bumps;
}

/** Ce que les planchers ont changé, une ligne par clé (`tar : >=7.5.21 → >=8.0.2`), retraits compris. */
export function overrideChanges(
	before: Record<string, string>,
	after: Record<string, string>
): string[] {
	const changed = Object.entries(after)
		.filter(([key, value]) => before[key] !== value)
		.map(([key, value]) => `${key} : ${before[key] ?? '(aucun)'} → ${value}`);
	const removed = Object.entries(before)
		.filter(([key]) => after[key] === undefined)
		.map(([key, value]) => `${key} : ${value} → (retiré)`);
	return [...changed, ...removed];
}

// ----------------------------------------------------------------------------
// Planchers fusionnés : `pnpm audit --fix` en écrit un par avis (7 pour tar le
// 2026-12-07). Un plancher est retiré quand un autre du même paquet couvre les
// versions qu'il relève et mène au moins aussi haut. La nuit vérifie ensuite que
// pnpm-lock.yaml résout les mêmes versions (index.ts), sinon elle garde tout.
// ----------------------------------------------------------------------------

type Version = [number, number, number];

/** Un intervalle de versions ; borne `null` : pas de borne. */
interface Interval {
	lo: Version | null;
	loIncl: boolean;
	hi: Version | null;
	hiIncl: boolean;
}

const ALL_VERSIONS: Interval = { lo: null, loIncl: true, hi: null, hiIncl: true };

function parseVersion(text: string): Version | null {
	const found = /^v?(\d+)\.(\d+)\.(\d+)$/.exec(text);
	return found === null ? null : [Number(found[1]), Number(found[2]), Number(found[3])];
}

function compareVersions(a: Version, b: Version): number {
	return a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
}

/** Intersection de deux intervalles (vide possible : voir `isEmpty`). */
function intersect(a: Interval, b: Interval): Interval {
	const result = { ...a };
	if (b.lo !== null) {
		const c = result.lo === null ? -1 : compareVersions(result.lo, b.lo);
		if (c < 0 || (c === 0 && !b.loIncl)) Object.assign(result, { lo: b.lo, loIncl: b.loIncl });
	}
	if (b.hi !== null) {
		const c = result.hi === null ? 1 : compareVersions(result.hi, b.hi);
		if (c > 0 || (c === 0 && !b.hiIncl)) Object.assign(result, { hi: b.hi, hiIncl: b.hiIncl });
	}
	return result;
}

function isEmpty(r: Interval): boolean {
	if (r.lo === null || r.hi === null) return false;
	const c = compareVersions(r.lo, r.hi);
	return c > 0 || (c === 0 && !(r.loIncl && r.hiIncl));
}

/** `a` ⊆ `b`. */
function isSubset(a: Interval, b: Interval): boolean {
	if (isEmpty(a)) return true;
	if (b.lo !== null) {
		if (a.lo === null) return false;
		const c = compareVersions(a.lo, b.lo);
		if (c < 0 || (c === 0 && a.loIncl && !b.loIncl)) return false;
	}
	if (b.hi !== null) {
		if (a.hi === null) return false;
		const c = compareVersions(a.hi, b.hi);
		if (c > 0 || (c === 0 && a.hiIncl && !b.hiIncl)) return false;
	}
	return true;
}

/**
 * Le sélecteur d'une clé (`tar` : toutes ; `glob@13` : 13.x ; `tar@>=7.0.0 <8.0.0`) ;
 * `null` s'il n'est pas lisible ici (`||`, `1.2`, `x`…) : la clé n'est alors jamais touchée.
 */
function selectorOf(key: string): Interval | null {
	const spec = key.slice(overridePackage(key).length);
	if (spec === '') return ALL_VERSIONS;
	const range = spec.slice(1).trim();
	if (/^\d+$/.test(range)) {
		const major = Number(range);
		return { lo: [major, 0, 0], loIncl: true, hi: [major + 1, 0, 0], hiIncl: false };
	}
	let result = ALL_VERSIONS;
	for (const token of range.split(/\s+/)) {
		const found = /^(<=|>=|<|>|=)?(.+)$/.exec(token);
		const version = found === null ? null : parseVersion(found[2]);
		if (found === null || version === null) return null;
		const op = found[1] ?? '=';
		const bound: Interval =
			op === '<' || op === '<='
				? { lo: null, loIncl: true, hi: version, hiIncl: op === '<=' }
				: op === '>' || op === '>='
					? { lo: version, loIncl: op === '>=', hi: null, hiIncl: true }
					: { lo: version, loIncl: true, hi: version, hiIncl: true };
		result = intersect(result, bound);
	}
	return result;
}

/** Le plancher d'une valeur `^x.y.z` ou `>=x.y.z` ; `null` pour une version figée ou autre. */
function floorOf(value: string): Version | null {
	const found = /^(\^|>=)\s*(\S+)$/.exec(value.trim());
	return found === null ? null : parseVersion(found[2]);
}

/**
 * Les planchers devenus inutiles après `audit --fix`, parmi les paquets qu'il a touchés (anciens
 * planchers compris, décision du 2026-12-08) : A est retiré quand un autre plancher B gardé du
 * même paquet mène au moins aussi haut et que les versions qu'A relève (son sélecteur, sous son
 * plancher) sont toutes dans le sélecteur de B. Approximation : pnpm compare un sélecteur à
 * l'intervalle DEMANDÉ par le dépendant (`^7.0.0`), pas à une version ; c'est la garde du
 * lockfile (`lockRegressions`, index.ts) qui décide si la fusion est gardée.
 */
export function coveredOverrides(
	before: Record<string, string>,
	after: Record<string, string>
): string[] {
	const touched = new Set(
		Object.entries(after)
			.filter(([key, value]) => before[key] !== value)
			.map(([key]) => overridePackage(key))
	);
	const candidates = Object.entries(after).flatMap(([key, value]) => {
		const selector = selectorOf(key);
		const floor = floorOf(value);
		const name = overridePackage(key);
		if (!touched.has(name) || selector === null || floor === null) return [];
		const below: Interval = { lo: null, loIncl: true, hi: floor, hiIncl: false };
		return [{ key, name, selector, floor, raised: intersect(selector, below) }];
	});
	const removed = new Set<string>();
	for (const a of candidates) {
		const covered = candidates.some(
			(b) =>
				b.key !== a.key &&
				b.name === a.name &&
				!removed.has(b.key) &&
				compareVersions(b.floor, a.floor) >= 0 &&
				isSubset(a.raised, b.selector)
		);
		if (covered) removed.add(a.key);
	}
	return [...removed];
}

/**
 * pnpm-workspace.yaml sans les planchers `keys`, ni le commentaire juste au-dessus de chacun,
 * sauf si la ligne qui suit est un plancher gardé (le commentaire est alors aussi le sien).
 */
export function removeOverrides(yaml: string, keys: string[]): string {
	const lines = yaml.split('\n');
	const keyOf = (line: string): string | null =>
		/^\s+(['"]?)([^'":\s#][^'":]*?)\1:/.exec(line)?.[2] ?? null;
	const drop = new Set<number>();
	let inside = false;
	for (let i = 0; i < lines.length; i++) {
		const line = lines[i];
		if (/^overrides:\s*$/.test(line)) {
			inside = true;
			continue;
		}
		if (!inside) continue;
		if (/^\S/.test(line) && !line.startsWith('#')) break;
		const key = keyOf(line);
		if (key === null || !keys.includes(key)) continue;
		drop.add(i);
		const next = keyOf(lines[i + 1] ?? '');
		if (next !== null && !keys.includes(next)) continue;
		for (let j = i - 1; j >= 0 && /^\s+#/.test(lines[j]); j--) drop.add(j);
	}
	return lines.filter((_, i) => !drop.has(i)).join('\n');
}

// ----------------------------------------------------------------------------
// Épinglages exacts (`parse5: 7.2.1`) : posés à la main, avec leur raison en commentaire.
// `audit --fix` les annule par un plancher de plus (#4746, 2026-12-28 : parse5 8, qui n'existe
// qu'en ESM, alors que jsdom 26 le charge par `require`). La nuit les garde et le dit au bilan.
// ----------------------------------------------------------------------------

/** Un plancher posé par `audit --fix` qui annulerait l'épinglage `pin` du paquet `name`. */
export interface LiftedPin {
	key: string;
	name: string;
	pin: string;
}

/** Une version exacte (`7.2.1`, `=7.2.1`, `1.0.0-beta.1`), pas un plancher. */
function isExactVersion(value: string): boolean {
	return /^=?v?\d+\.\d+\.\d+(?:[-+]\S+)?$/.test(value.trim());
}

/**
 * Les clés posées ou changées qui annuleraient un épinglage exact d'avant : la clé épinglée
 * elle-même, ou une autre du même paquet dont le sélecteur recoupe le sien. Sélecteur illisible :
 * dans le doute, l'épinglage gagne.
 */
export function liftedPins(
	before: Record<string, string>,
	after: Record<string, string>
): LiftedPin[] {
	const pins = Object.entries(before).filter(([, value]) => isExactVersion(value));
	return Object.entries(after).flatMap(([key, value]) => {
		if (before[key] === value) return [];
		const name = overridePackage(key);
		const selector = selectorOf(key);
		const pin = pins.find(([pinKey]) => {
			if (overridePackage(pinKey) !== name) return false;
			const pinned = selectorOf(pinKey);
			return selector === null || pinned === null || !isEmpty(intersect(selector, pinned));
		});
		return pin === undefined ? [] : [{ key, name, pin: pin[1] }];
	});
}

/** pnpm-workspace.yaml sans les clés neuves `keys` ; une clé déjà là reprend sa ligne d'avant. */
export function restorePins(beforeYaml: string, yaml: string, keys: string[]): string {
	const before = parseOverrides(beforeYaml);
	const lineOf = (text: string, key: string): string | undefined =>
		text.split('\n').find((line) => parseOverrides(`overrides:\n${line}`)[key] !== undefined);
	let restored = removeOverrides(
		yaml,
		keys.filter((key) => before[key] === undefined)
	);
	for (const key of keys) {
		const original = lineOf(beforeYaml, key);
		const current = lineOf(restored, key);
		if (before[key] === undefined || original === undefined || current === undefined) continue;
		restored = restored
			.split('\n')
			.map((line) => (line === current ? original : line))
			.join('\n');
	}
	return restored;
}

/** Une ligne par paquet épinglé laissé tel quel : `parse5 7.2.1 (high, GHSA-…)`. */
export function pinnedLines(pins: LiftedPin[], advisories: Advisory[]): string[] {
	const lines = pins.map(({ name, pin }) => {
		const found = advisories
			.filter((a) => a.module === name)
			.map((a) => `${a.severity}, ${a.ghsa}`);
		return found.length === 0 ? `${name} ${pin}` : `${name} ${pin} (${found.join(' ; ')})`;
	});
	return [...new Set(lines)];
}

/**
 * Ce qui interdit la fusion des planchers, d'après les versions résolues avec la liste complète
 * (`full`) et avec la liste fusionnée (`compact`) : une version que la liste complète n'avait pas,
 * ou une version disparue sans version plus haute du même paquet. Vide : fusion gardée.
 * (2026-12-08 : la liste fusionnée retirait minimatch 11.0.5, touché, gardé par l'ancien plancher.)
 */
export function lockRegressions(full: string[], compact: string[]): string[] {
	const split = (v: string): [string, Version | null] => {
		const at = v.lastIndexOf('@');
		return [v.slice(0, at), parseVersion(v.slice(at + 1))];
	};
	const added = compact.filter((v) => !full.includes(v)).map((v) => `${v} apparue`);
	const lost = full
		.filter((v) => !compact.includes(v))
		.filter((v) => {
			const [name, version] = split(v);
			return !compact.some((w) => {
				const [other, kept] = split(w);
				return (
					other === name && version !== null && kept !== null && compareVersions(kept, version) > 0
				);
			});
		})
		.map((v) => `${v} disparue sans version plus haute`);
	return [...added, ...lost];
}

/** Les versions résolues de pnpm-lock.yaml (`nom@version`, section `packages:`), triées. */
export function lockVersions(lock: string): string[] {
	const found = new Set<string>();
	let inside = false;
	for (const line of lock.split('\n')) {
		if (/^\S/.test(line)) inside = line === 'packages:';
		if (!inside) continue;
		const key = /^ {2}'?(@?[^@'\s]+)@([^'(:\s]+)/.exec(line);
		if (key !== null) found.add(`${key[1]}@${key[2]}`);
	}
	return [...found].sort();
}

/** Le texte de la PR des failles. */
export function faillesPrBody(
	fixed: Advisory[],
	changes: string[],
	review: string[],
	notes: string[] = []
): string {
	const lines = ['## Failles corrigées', ''];
	if (fixed.length === 0) lines.push('(liste non relevée)');
	for (const a of fixed) {
		const version = a.patched === '' ? 'version corrigée inconnue' : `corrigée en ${a.patched}`;
		lines.push(`- \`${a.module}\` : ${a.severity}, ${version} (${a.ghsa}) ${a.title}`.trimEnd());
	}
	lines.push('', '## Planchers posés (`overrides`, pnpm-workspace.yaml)', '');
	for (const change of changes) lines.push(`- \`${change}\``);
	for (const note of notes) lines.push('', note);
	lines.push('');
	lines.push(
		review.length === 0
			? 'Aucune montée de version majeure : auto-merge au vert de la CI.'
			: `⚠️ à relire : ${review.join(', ')} (montée majeure, pas d'auto-merge).`
	);
	lines.push('', 'PR ouverte par la tâche de nuit (`pnpm nuit`, le lundi).', '');
	lines.push('Doc-inchangée: planchers de sécurité, aucun comportement décrit ne change');
	return lines.join('\n');
}

/** La majeure d'une version résolue ; `0.x` compte la mineure (`0.28.1` → `0.28`). */
function resolvedMajor(version: string): string {
	const [major = '', minor = ''] = version.split('.');
	return major === '0' ? `0.${minor}` : major;
}

/**
 * Les majeures résolues de chaque paquet dans pnpm-lock.yaml (clés `nom@version` de la section
 * `packages:`, sans les suffixes de pairs), triées. Seconde garde de `majorBumps` : un plancher
 * `>=` peut résoudre vers une majeure plus haute sans que sa valeur le dise.
 */
export function lockMajors(lock: string): Record<string, string[]> {
	const found: Record<string, Set<string>> = {};
	let inside = false;
	for (const line of lock.split('\n')) {
		if (/^\S/.test(line)) inside = line === 'packages:';
		if (!inside) continue;
		const key = /^ {2}'?(@?[^@'\s]+)@([^'(:\s]+)/.exec(line);
		if (key === null) continue;
		(found[key[1]] ??= new Set()).add(resolvedMajor(key[2]));
	}
	return Object.fromEntries(
		Object.entries(found).map(([name, majors]) => [
			name,
			[...majors].sort((a, b) => Number(a.split('.').join('')) - Number(b.split('.').join('')))
		])
	);
}

/** Les paquets déjà là dont une majeure résolue est apparue : `tar 7 → 8`. */
export function lockMajorBumps(
	before: Record<string, string[]>,
	after: Record<string, string[]>
): string[] {
	const bumps: string[] = [];
	for (const [name, majors] of Object.entries(after)) {
		const known = before[name];
		if (known === undefined) continue;
		const added = majors.filter((m) => !known.includes(m));
		if (added.length > 0) bumps.push(`${name} ${known.join('/')} → ${added.join('/')}`);
	}
	return bumps;
}

/**
 * `pnpm audit --fix` a échoué sans rien modifier alors que l'audit d'avant avait une faille
 * corrigeable : un échec réseau, pas « rien à faire ». (Il sort en 0 quand il corrige.)
 */
export function auditFixFailed(
	status: number | null,
	worktreeClean: boolean,
	found: Advisory[]
): boolean {
	return status !== 0 && worktreeClean && found.some((a) => a.patched !== '');
}
