/**
 * Intention d'un fichier de modèle (`scripts/questions/**`) recalée sur la base
 * =============================================================================
 *
 * Chantier `intention-modele`, PR 3 (R3, docs/archive/wip/intention-modele-progress.md § 8) :
 * l'ancien marqueur `options.courseQuestion` n'est plus lu. Un fichier qui le porte encore,
 * ou dont l'intention diffère de la base, effacerait l'intention du modèle si un lot était
 * relancé (`update-published-questions.ts` réécrit `options` depuis le fichier).
 *
 * Règle : l'intention du fichier devient celle de la base (`options.intent`, absente =
 * application) ; l'ancien marqueur est retiré. Un fichier dont le modèle n'est pas en base
 * garde son intention, sinon la reçoit de l'ancien marqueur comme la migration de remplissage
 * (titre « Méthode : » → Méthode, sinon Cours).
 *
 * Seul le bloc `options` du texte est réécrit (le reste du fichier ne bouge pas) ; le
 * résultat est relu et comparé à l'objet attendu. Logique pure, testée dans
 * `scripts/__tests__/intention-fichier.test.ts`.
 */

import { isDeepStrictEqual } from 'node:util';
import { isTemplateIntent, type TemplateIntent } from '../../src/lib/questions/template-intent.ts';

// Types

/** Intention lue en base : `null` = application ; `undefined` = modèle absent de la base */
export type BaseIntent = TemplateIntent | null | undefined;

export type IntentFileResult =
	| { kind: 'unchanged' }
	| { kind: 'changed'; text: string; from: TemplateIntent | null; to: TemplateIntent | null }
	| { kind: 'error'; error: string };

// Constantes

/** Titre d'une méthode (règle de la migration de remplissage, ADR 0057) */
const METHOD_TITLE = /^Méthode\s*:/;

// Fonctions

function asRecord(value: unknown): Record<string, unknown> | null {
	return typeof value === 'object' && value !== null && !Array.isArray(value)
		? (value as Record<string, unknown>)
		: null;
}

/** Intention que le fichier doit porter */
function targetIntent(
	template: Record<string, unknown>,
	options: Record<string, unknown>,
	base: BaseIntent
): TemplateIntent | null {
	if (base !== undefined) return base;
	if (isTemplateIntent(options.intent)) return options.intent;
	if (options.courseQuestion !== true) return null;
	return typeof template.title === 'string' && METHOD_TITLE.test(template.title)
		? 'method'
		: 'course';
}

/**
 * Fin (exclue) de l'objet JSON qui commence à `start` (un `{`), chaînes comprises ;
 * `-1` si l'objet n'est pas fermé.
 */
function objectEnd(text: string, start: number): number {
	let depth = 0;
	let inString = false;
	for (let i = start; i < text.length; i++) {
		const c = text[i];
		if (inString) {
			if (c === '\\') i++;
			else if (c === '"') inString = false;
		} else if (c === '"') inString = true;
		else if (c === '{') depth++;
		else if (c === '}') {
			depth--;
			if (depth === 0) return i + 1;
		}
	}
	return -1;
}

/** Bloc `options` sérialisé au niveau d'un champ de premier niveau (une tabulation) */
function serializeOptions(options: Record<string, unknown>): string {
	return JSON.stringify(options, null, '\t').replace(/\n/g, '\n\t');
}

/** Remplace (ou ajoute) le bloc `options` de premier niveau dans le texte */
function replaceOptionsBlock(text: string, options: Record<string, unknown>): string | null {
	const key = '\n\t"options": ';
	const at = text.indexOf(key);
	const empty = Object.keys(options).length === 0;
	if (at !== -1) {
		const start = at + key.length;
		const end = text.startsWith('null', start) ? start + 4 : objectEnd(text, start);
		if ((text[start] !== '{' && end !== start + 4) || end === -1) return null;
		if (empty) {
			// Retire la ligne `"options": {…}` et sa virgule
			const after = text.slice(end);
			if (after.startsWith(',')) return text.slice(0, at) + after.slice(1);
			const before = text.slice(0, at);
			return before.endsWith(',') ? before.slice(0, -1) + after : null;
		}
		return text.slice(0, start) + serializeOptions(options) + text.slice(end);
	}
	if (empty) return text;
	// Pas de bloc : ajouté juste avant la dernière accolade
	const close = text.lastIndexOf('}');
	if (close === -1) return null;
	const body = text.slice(0, close).replace(/\s*$/, '');
	return `${body},\n\t"options": ${serializeOptions(options)}\n${text.slice(close)}`;
}

/** Recale l'intention d'un fichier de modèle sur la base, ancien marqueur retiré */
export function syncIntentFile(text: string, base: BaseIntent): IntentFileResult {
	let parsed: unknown;
	try {
		parsed = JSON.parse(text);
	} catch {
		return { kind: 'error', error: 'JSON illisible' };
	}
	const template = asRecord(parsed);
	if (!template) return { kind: 'error', error: 'pas un objet JSON' };
	if (template.options != null && !asRecord(template.options)) {
		return { kind: 'error', error: '« options » n’est pas un objet' };
	}
	const options = asRecord(template.options) ?? {};
	const from = isTemplateIntent(options.intent) ? options.intent : null;
	const to = targetIntent(template, options, base);

	const next: Record<string, unknown> = {};
	if (to) next.intent = to;
	for (const [k, v] of Object.entries(options)) {
		if (k !== 'intent' && k !== 'courseQuestion') next[k] = v;
	}
	// Même contenu (l'ordre des clés ne compte pas) : rien à réécrire
	if (isDeepStrictEqual(next, options)) return { kind: 'unchanged' };

	const rewritten = replaceOptionsBlock(text, next);
	if (rewritten === null) return { kind: 'error', error: 'bloc « options » introuvable' };

	const expected: Record<string, unknown> = { ...template };
	if (Object.keys(next).length > 0) expected.options = next;
	else delete expected.options;
	let reread: unknown;
	try {
		reread = JSON.parse(rewritten);
	} catch {
		return { kind: 'error', error: 'réécriture illisible' };
	}
	if (!isDeepStrictEqual(reread, expected)) {
		return { kind: 'error', error: 'réécriture différente de l’attendu' };
	}
	return { kind: 'changed', text: rewritten, from, to };
}
