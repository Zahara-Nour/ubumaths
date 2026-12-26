/**
 * `pnpm doc:captures` : ce qui se décide sans navigateur
 * ======================================================
 *
 * Lecture des captures déclarées dans les docs, choix des docs demandées,
 * options. Une capture se déclare par un commentaire HTML (invisible sur GitHub
 * et sur la page Documentation) juste au-dessus de son image :
 *
 *   <!-- capture: /prof/carnet compte=prof zone="main .carnet" format=ordi -->
 *   ![Le carnet, côté prof](images/carnet-prof.webp)
 *
 * Le pilotage du navigateur est dans `index.ts`. Tests :
 * `scripts/__tests__/doc-captures.test.ts`. Doc : docs/pratiques/captures-de-la-doc.md.
 */

import { resolveDocImageKey } from '../../src/lib/server/doc-index.ts';
import { ACCOUNTS, type AccountName } from '../voir/logique.ts';

// Types

export type CaptureFormat = 'ordi' | 'telephone';

export interface CaptureSpec {
	/** Doc qui déclare la capture, chemin sous `docs/` */
	doc: string;
	/** Ligne de la déclaration dans le fichier (en-tête compris), à partir de 1 */
	line: number;
	/** Chemin de la page sur le site (`/prof/carnet`) */
	page: string;
	account: AccountName | null;
	format: CaptureFormat;
	/** Sélecteur CSS de la partie de la page à photographier ; `null` = l'écran entier */
	zone: string | null;
	/** Code d'erreur que la page doit répondre (page d'erreur photographiée) ; `null` = moins de 400 */
	status: number | null;
	/** Image à écrire, chemin sous `docs/` */
	image: string;
	alt: string;
}

export interface CapturesOptions {
	/** Docs demandées (nom court ou chemin) ; vide = toutes */
	docs: string[];
	/** `--essai` : lister sans rien photographier */
	dryRun: boolean;
	port: number | null;
}

// Constantes

const DECLARATION = /^\s*<!--\s*capture:\s*(.*?)\s*-->\s*$/;
const IMAGE_LINE = /^\s*!\[([^\]]*)\]\(([^)\s]+)\)/;
const FENCE = /^\s*(`{3,}|~{3,})/;
/** `cle=valeur`, `cle="valeur avec espaces"`, ou un mot seul */
const TOKEN = /(\w+)=(?:"([^"]*)"|(\S*))|(\S+)/g;
const OPTIONS = new Set(['compte', 'format', 'zone', 'statut']);
const FORMATS: readonly CaptureFormat[] = ['ordi', 'telephone'];
const USAGE = 'Usage : pnpm doc:captures [<doc>…] [--essai] [--port <n>]';

// Functions

/** Erreur attendue : son message s'affiche tel quel, sans pile d'appels. */
export class CapturesError extends Error {}

function isAccountName(value: string): value is AccountName {
	return Object.hasOwn(ACCOUNTS, value);
}

function isFormat(value: string): value is CaptureFormat {
	return (FORMATS as readonly string[]).includes(value);
}

/** Une page du site : un chemin qui commence par un seul `/`. */
function isSitePage(value: string): boolean {
	return value.startsWith('/') && !value.startsWith('//') && !value.includes('\\');
}

/**
 * Lit une déclaration (le texte après `capture:`) ; rend la capture sans son
 * image, ou le message d'erreur.
 */
function parseDeclaration(text: string):
	| {
			page: string;
			account: AccountName | null;
			format: CaptureFormat | null;
			zone: string | null;
			status: number | null;
	  }
	| string {
	let page: string | null = null;
	let account: AccountName | null = null;
	let format: CaptureFormat | null = null;
	let zone: string | null = null;
	let status: number | null = null;
	const seen = new Set<string>();
	for (const match of text.matchAll(TOKEN)) {
		const [, key, quoted, bare, word] = match;
		if (word !== undefined || page === null) {
			// Le premier élément est la page, quel qu'il soit
			const value = word ?? match[0];
			if (page !== null) return `élément en trop « ${value} »`;
			if (!isSitePage(value)) return `« ${value} » n’est pas une page du site (commencer par /)`;
			page = value;
			continue;
		}
		const value = quoted ?? bare ?? '';
		if (!OPTIONS.has(key as string)) return `option inconnue « ${key} »`;
		if (seen.has(key as string)) return `option répétée « ${key} »`;
		seen.add(key as string);
		if (key === 'compte') {
			if (!isAccountName(value)) return `compte= attend prof, eleve ou admin (reçu : « ${value} »)`;
			account = value;
		} else if (key === 'format') {
			if (!isFormat(value)) return `format= attend ordi ou telephone (reçu : « ${value} »)`;
			format = value;
		} else if (key === 'statut') {
			const code = /^\d{3}$/.test(value) ? Number(value) : NaN;
			if (!(code >= 400 && code <= 599))
				return `statut= attend un code d’erreur de 400 à 599 (reçu : « ${value} »)`;
			status = code;
		} else {
			if (value.trim() === '') return 'zone= vide';
			zone = value;
		}
	}
	if (page === null) return 'page manquante';
	return { page, account, format, zone, status };
}

/**
 * Captures déclarées dans une doc (`content` : le fichier entier, en-tête
 * compris, pour que les numéros de ligne soient ceux de l'éditeur). Une
 * déclaration fautive est écartée et dite dans `errors`.
 */
export function parseDocCaptures(
	docKey: string,
	content: string
): { captures: CaptureSpec[]; errors: string[] } {
	const lines = content.split('\n');
	const captures: CaptureSpec[] = [];
	const errors: string[] = [];
	/** Clôture du bloc de code ouvert (même caractère, au moins aussi longue), `null` hors bloc */
	let fence: string | null = null;
	for (let i = 0; i < lines.length; i++) {
		const line = lines[i] as string;
		const marker = line.match(FENCE)?.[1];
		if (marker !== undefined) {
			if (fence === null) fence = marker;
			else if (marker[0] === fence[0] && marker.length >= fence.length) fence = null;
			continue;
		}
		if (fence !== null) continue;
		const declaration = line.match(DECLARATION);
		if (!declaration) continue;
		const where = `${docKey}:${i + 1}`;
		const parsed = parseDeclaration(declaration[1] as string);
		if (typeof parsed === 'string') {
			errors.push(`${where} : ${parsed}`);
			continue;
		}
		let next = i + 1;
		while (next < lines.length && (lines[next] as string).trim() === '') next++;
		const image = (lines[next] ?? '').match(IMAGE_LINE);
		if (!image) {
			errors.push(`${where} : la déclaration n’est pas suivie d’une image`);
			continue;
		}
		const [, alt, href] = image as unknown as [string, string, string];
		const key = resolveDocImageKey(href, docKey);
		if (key === null || !key.toLowerCase().endsWith('.webp')) {
			errors.push(`${where} : l’image doit être un .webp sous docs/ (reçu : « ${href} »)`);
			continue;
		}
		captures.push({
			doc: docKey,
			line: i + 1,
			page: parsed.page,
			account: parsed.account,
			// Le prof travaille sur ordinateur, l'élève sur téléphone
			format:
				parsed.format ??
				(parsed.account === 'prof' || parsed.account === 'admin' ? 'ordi' : 'telephone'),
			zone: parsed.zone,
			status: parsed.status,
			image: key,
			alt
		});
	}
	return { captures, errors };
}

/**
 * Motif du refus si la page ne répond pas comme prévu, sinon `null` : sans
 * `statut=`, une erreur (400 et plus) est refusée ; avec, ce code exactement.
 */
export function statusProblem(actual: number | null, expected: number | null): string | null {
	// Aucune réponse (ancre, about:blank) : rien à contrôler, sauf si un code est attendu
	if (actual === null)
		return expected === null ? null : `la page ne répond pas (${expected} attendu)`;
	if (expected === null) return actual >= 400 ? `la page répond ${actual}` : null;
	return actual === expected ? null : `la page répond ${actual} au lieu de ${expected}`;
}

/** Images déclarées plus d'une fois : une seule déclaration doit dire ce qu'elles montrent. */
export function duplicateImages(captures: CaptureSpec[]): string[] {
	const byImage = new Map<string, CaptureSpec[]>();
	for (const capture of captures) {
		// macOS ne distingue pas `A.webp` de `a.webp` : même fichier
		const key = capture.image.toLowerCase();
		byImage.set(key, [...(byImage.get(key) ?? []), capture]);
	}
	return [...byImage]
		.filter(([, list]) => list.length > 1)
		.map(
			([, list]) =>
				`docs/${(list[0] as CaptureSpec).image} est déclarée deux fois : ${list.map((c) => `${c.doc}:${c.line}`).join(', ')}`
		);
}

/** Docs demandées, parmi `all` (chemins sous `docs/`) ; aucune demande = toutes. */
export function selectDocs(all: string[], wanted: string[]): string[] {
	if (wanted.length === 0) return all;
	return wanted.map((name) => {
		const path = name.replace(/^docs\//, '');
		const found = all.find(
			(key) => key === path || key === `${path}.md` || key.split('/').at(-1) === `${path}.md`
		);
		if (found === undefined)
			throw new CapturesError(`Doc introuvable : « ${name} » (nom court, ou chemin sous docs/).`);
		return found;
	});
}

export function parseArgs(argv: string[]): CapturesOptions {
	const options: CapturesOptions = { docs: [], dryRun: false, port: null };
	for (let i = 0; i < argv.length; i++) {
		const arg = argv[i] as string;
		if (arg === '--essai') options.dryRun = true;
		else if (arg === '--port') {
			const value = Number(argv[++i]);
			if (!Number.isInteger(value) || value < 1 || value > 65535)
				throw new CapturesError('--port attend un numéro de port.');
			options.port = value;
		} else if (arg.startsWith('--')) throw new CapturesError(`Option inconnue : ${arg}\n${USAGE}`);
		else options.docs.push(arg);
	}
	return options;
}
