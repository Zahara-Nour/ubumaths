/**
 * « À revérifier » sur la page Documentation (chantier accueil-doc, décision du 2026-12-20)
 * ======================================================================================
 *
 * La liste vient de `pnpm docs:a-reverifier` : les docs dont le code a changé après leur date
 * `verifie:`. Elle lit l'historique git, que le build de Vercel n'a pas en entier (clone
 * superficiel de 10 commits, cf. `scripts/vercel-ignore-build.sh`) : calculée là, elle serait
 * fausse sans le dire. Donc :
 * - historique complet (le Mac : serveur de dev, build local) → calculée sur place ;
 * - sinon (Vercel, CI) → lue dans `REVERIFY_FILE`, écrit par `pnpm release` (lancé par
 *   `pnpm deploy:prod` sur le Mac) dans le commit de version : la liste du jour de la mise en prod ;
 * - ni l'un ni l'autre, ou une erreur → `null` : la page dit « indisponible », sans casser.
 */

import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import type { DocReverifyLine, DocReverifyState } from '../../src/lib/server/doc-index.ts';
import { computeDocsToReverify, summarize } from '../docs-a-reverifier.ts';

// Types

/** Le contenu de `REVERIFY_FILE`. */
export interface ReverifySnapshot {
	/** AAAA-MM-JJ */
	calculeLe: string;
	docs: DocReverifyLine[];
}

/** Ce que `reverifyState` lit du monde (remplacé dans les tests). */
export interface ReverifySources {
	hasFullHistory: () => boolean;
	compute: () => DocReverifyLine[];
	readSnapshot: () => string | null;
	today: () => string;
}

// Constantes

/** Chemin, depuis la racine du dépôt, de la liste écrite au moment de la version. */
export const REVERIFY_FILE = 'scripts/docs-index/a-reverifier.json';

const DATE = /^\d{4}-\d{2}-\d{2}$/;

// Functions

const isRecord = (value: unknown): value is Record<string, unknown> =>
	typeof value === 'object' && value !== null && !Array.isArray(value);

const isLine = (value: unknown): value is DocReverifyLine =>
	isRecord(value) &&
	typeof value.doc === 'string' &&
	typeof value.verifie === 'string' &&
	DATE.test(value.verifie) &&
	typeof value.count === 'number' &&
	Number.isInteger(value.count) &&
	value.count > 0;

/** Le contenu de `REVERIFY_FILE` s'il a la bonne forme, sinon `null`. */
export function parseSnapshot(text: string): ReverifySnapshot | null {
	let value: unknown;
	try {
		value = JSON.parse(text);
	} catch {
		return null;
	}
	if (!isRecord(value) || typeof value.calculeLe !== 'string' || !DATE.test(value.calculeLe)) {
		return null;
	}
	const docs = value.docs;
	if (!Array.isArray(docs) || !docs.every(isLine)) return null;
	return { calculeLe: value.calculeLe, docs };
}

/** Les docs à revérifier, chemins sous `docs/` (comme l'index), la plus touchée d'abord. */
export function computeLines(root: string): DocReverifyLine[] {
	return computeDocsToReverify(root)
		.map(summarize)
		.map((line) => ({ ...line, doc: line.doc.replace(/^docs\//, '') }));
}

/** Ce que montre la page : calculé sur place, lu dans le fichier de la version, ou `null`. */
export function reverifyState(sources: ReverifySources): DocReverifyState | null {
	try {
		if (sources.hasFullHistory()) {
			return { source: 'historique', calculeLe: sources.today(), docs: sources.compute() };
		}
		const text = sources.readSnapshot();
		const snapshot = text === null ? null : parseSnapshot(text);
		if (text !== null && snapshot === null) {
			console.warn(`[docs-index] ${REVERIFY_FILE} illisible : « À revérifier » indisponible`);
		}
		return snapshot === null ? null : { source: 'version', ...snapshot };
	} catch (cause) {
		console.warn('[docs-index] « À revérifier » indisponible :', cause);
		return null;
	}
}

/** La date du jour, à l'heure du Mac (AAAA-MM-JJ) : pas celle de Greenwich, la veille avant 1 h. */
const today = (): string => {
	const now = new Date();
	const pad = (n: number) => String(n).padStart(2, '0');
	return `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
};

/** Les sources réelles, depuis la racine du dépôt `root`. */
export function realSources(root: string): ReverifySources {
	return {
		hasFullHistory: () => {
			try {
				const out = execFileSync('git', ['rev-parse', '--is-shallow-repository'], {
					cwd: root,
					encoding: 'utf-8',
					stdio: ['ignore', 'pipe', 'ignore']
				});
				return out.trim() === 'false';
			} catch {
				// Pas de dépôt git (archive) : pas d'historique
				return false;
			}
		},
		compute: () => computeLines(root),
		readSnapshot: () => {
			const path = join(root, REVERIFY_FILE);
			return existsSync(path) ? readFileSync(path, 'utf-8') : null;
		},
		today
	};
}

/** Écrit `REVERIFY_FILE` depuis l'historique de `root` (pour `pnpm release`) ; rend son chemin. */
export function writeSnapshot(root: string, date: string = today()): string {
	const snapshot: ReverifySnapshot = { calculeLe: date, docs: computeLines(root) };
	const path = join(root, REVERIFY_FILE);
	writeFileSync(path, `${JSON.stringify(snapshot, null, '\t')}\n`);
	return path;
}
