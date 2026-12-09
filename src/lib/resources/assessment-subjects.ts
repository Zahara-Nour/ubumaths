/**
 * Sujets d'évaluation du cahier de texte
 * ======================================
 *
 * Une fiche citée dans un encadré Évaluation (`> [!évaluation]`) du texte
 * d'une séance est un SUJET : ni lien, ni nom pour l'élève et le lien public
 * avant la fin du cours de la dernière séance qui la cite ainsi (décisions de
 * David, 2026-12-08 et 2026-12-09 ; migration
 * `20261209000829_cahier_sujets_evaluation.sql`).
 *
 * Ce module dit QUELS sont les sujets d'un texte (à l'enregistrement) et
 * retire les références aux sujets encore cachés (avant l'envoi à l'élève).
 * L'heure, elle, se calcule en base.
 *
 * @module resources/assessment-subjects
 */

import { parseMarkdown } from '#lib/ubumark/parser/markdown-parser.ts';
import { REFERENCE_REGEX } from './references';

/** Même borne que la contrainte SQL `class_journal_entries_assessment_worksheet_ids_max`. */
export const MAX_ASSESSMENT_WORKSHEETS = 50;

/** Les sujets d'une séance dépassent la borne : refusé plutôt que tronqué. */
export class TooManyAssessmentWorksheetsError extends Error {
	constructor() {
		super(`Une séance cite ${MAX_ASSESSMENT_WORKSHEETS} sujets d'évaluation au plus`);
		this.name = 'TooManyAssessmentWorksheetsError';
	}
}

function isRecord(value: unknown): value is Record<string, unknown> {
	return typeof value === 'object' && value !== null;
}

/** Fiches citées (`internal-link` de type `worksheet`) sous un nœud, à toute profondeur. */
function collectWorksheetLinks(node: unknown, into: Set<string>): void {
	if (Array.isArray(node)) {
		for (const child of node) collectWorksheetLinks(child, into);
		return;
	}
	if (!isRecord(node)) return;
	if (
		node.type === 'internal-link' &&
		node.referenceType === 'worksheet' &&
		typeof node.uuid === 'string'
	) {
		into.add(node.uuid.toLowerCase());
	}
	for (const value of Object.values(node)) {
		if (typeof value === 'object' && value !== null) collectWorksheetLinks(value, into);
	}
}

/** Encadrés Évaluation sous un nœud, à toute profondeur (liste, citation…). */
function collectAssessmentCallouts(node: unknown, into: Set<string>): void {
	if (Array.isArray(node)) {
		for (const child of node) collectAssessmentCallouts(child, into);
		return;
	}
	if (!isRecord(node)) return;
	if (node.type === 'blockquote' && node.activity === 'assessment') {
		collectWorksheetLinks(node.children, into);
		return;
	}
	for (const value of Object.values(node)) {
		if (typeof value === 'object' && value !== null) collectAssessmentCallouts(value, into);
	}
}

/**
 * Fiches citées dans un encadré Évaluation du texte d'une séance (minuscules,
 * sans doublon). Même lecture que l'affichage : le parser du cahier fait foi.
 */
export function assessmentWorksheetIds(content: string | null | undefined): string[] {
	if (!content || !content.includes('[[')) return [];
	const document = parseMarkdown(content, { activityCallouts: true });
	const ids = new Set<string>();
	collectAssessmentCallouts(document, ids);
	return [...ids];
}

/** Fiches citées (`[[worksheet:<uuid>…]]`) dans des textes, en minuscules, sans doublon. */
export function citedWorksheetIds(...contents: (string | null | undefined)[]): string[] {
	const ids = new Set<string>();
	for (const content of contents) {
		if (!content) continue;
		for (const match of content.matchAll(REFERENCE_REGEX)) {
			if (match[1].toLowerCase() === 'worksheet') ids.add(match[2].toLowerCase());
		}
	}
	return [...ids];
}

/**
 * Référence à une fiche, sélection comprise, avec l'espace qui précède. Même
 * grammaire que `REFERENCE_REGEX` et que `strip_worksheet_references` en base.
 */
const WORKSHEET_REFERENCE_WITH_SPACE =
	/[ \t]?\[\[worksheet:([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(?:#[\d,-]{1,60})?\|[^\]]+\]\]/gi;

/**
 * Retire d'un texte les références aux fiches `hidden` (identifiants en
 * minuscules) : ni lien, ni nom. Le texte autour reste tel quel.
 */
export function stripWorksheetReferences(content: string, hidden: ReadonlySet<string>): string {
	if (hidden.size === 0) return content;
	return content.replace(WORKSHEET_REFERENCE_WITH_SPACE, (reference, id: string) =>
		hidden.has(id.toLowerCase()) ? '' : reference
	);
}

/** Retire TOUTES les références à des fiches : repli quand l'heure des sujets est illisible. */
export function stripAllWorksheetReferences(content: string): string {
	return content.replace(WORKSHEET_REFERENCE_WITH_SPACE, '');
}
