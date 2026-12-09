/**
 * Bibliothèque de constructions (`/constructions`) : filtre par niveau et
 * regroupement des manières d'une même construction.
 *
 * Chantier constructions-bibliotheque, phase 0 validée par David le 2026-12-09 :
 * - l'ordre est celui du rang (simple → complexe), déjà donné par la base ;
 * - le filtre garde le niveau choisi seul, pas les niveaux d'avant ;
 * - « Pour aller plus loin » = les constructions sans niveau ;
 * - les manières d'un même groupe sont côte à côte, à la place de la première ;
 *   un groupe réduit à une carte s'affiche sans titre.
 */

import { z } from 'zod';

// ===== Types =====

/** Codes de niveau acceptés par la base (contrainte `constructions_grade_check`). */
export const LIBRARY_GRADES = ['CP', 'CE1', 'CE2', 'CM1', 'CM2', '6', '5', '4', '3', '2'] as const;

export type LibraryGrade = (typeof LIBRARY_GRADES)[number];

/** Ce que le rangement lit d'une construction. */
export interface LibraryItem {
	id: string;
	grade: string | null;
	group_label: string | null;
	rank: number | null;
}

export type LevelFilterValue = 'all' | 'ecole' | '6' | '5' | '4' | '3' | '2' | 'plus-loin';

export interface LevelFilter {
	value: LevelFilterValue;
	label: string;
}

/** Un bloc de la liste : un groupe de manières (label) ou une carte seule (null). */
export interface MannerGroup<T extends LibraryItem> {
	label: string | null;
	items: T[];
}

// ===== Constantes =====

export const LEVEL_FILTERS: readonly LevelFilter[] = [
	{ value: 'all', label: 'Tous' },
	{ value: 'ecole', label: 'CE–CM' },
	{ value: '6', label: '6e' },
	{ value: '5', label: '5e' },
	{ value: '4', label: '4e' },
	{ value: '3', label: '3e' },
	{ value: '2', label: '2de' },
	{ value: 'plus-loin', label: 'Pour aller plus loin' }
];

const SCHOOL_GRADES: readonly string[] = ['CP', 'CE1', 'CE2', 'CM1', 'CM2'];

/** Libellés des niveaux, pour l'éditeur et les cartes. */
export const GRADE_LABELS: Record<LibraryGrade, string> = {
	CP: 'CP',
	CE1: 'CE1',
	CE2: 'CE2',
	CM1: 'CM1',
	CM2: 'CM2',
	'6': '6e',
	'5': '5e',
	'4': '4e',
	'3': '3e',
	'2': '2de'
};

/** Champs de rangement acceptés par l'API (création et modification). */
export const librarySchema = {
	grade: z.enum(LIBRARY_GRADES).nullable().optional(),
	group_label: z
		.string()
		.trim()
		.max(80, 'Le groupe ne doit pas dépasser 80 caractères')
		.transform((v) => (v === '' ? null : v))
		.nullable()
		.optional(),
	rank: z.number().int().min(0).max(100000).nullable().optional()
};

// ===== Functions =====

export function isLibraryGrade(value: string | null): value is LibraryGrade {
	return value !== null && (LIBRARY_GRADES as readonly string[]).includes(value);
}

function matches(item: LibraryItem, filter: LevelFilterValue): boolean {
	switch (filter) {
		case 'all':
			return true;
		case 'ecole':
			return item.grade !== null && SCHOOL_GRADES.includes(item.grade);
		case 'plus-loin':
			return item.grade === null;
		default:
			return item.grade === filter;
	}
}

/** Garde les constructions du filtre choisi, dans l'ordre reçu. */
export function filterByLevel<T extends LibraryItem>(
	items: readonly T[],
	filter: LevelFilterValue
): T[] {
	return items.filter((item) => matches(item, filter));
}

/**
 * Range les manières d'un même groupe côte à côte, à la place de la première
 * (l'ordre reçu est celui du rang). Un groupe d'une seule carte perd son titre.
 */
export function groupByManner<T extends LibraryItem>(items: readonly T[]): MannerGroup<T>[] {
	const blocks: MannerGroup<T>[] = [];
	const byLabel = new Map<string, MannerGroup<T>>();
	for (const item of items) {
		const label = item.group_label;
		if (label === null) {
			blocks.push({ label: null, items: [item] });
			continue;
		}
		const existing = byLabel.get(label);
		if (existing) {
			existing.items.push(item);
		} else {
			const block: MannerGroup<T> = { label, items: [item] };
			byLabel.set(label, block);
			blocks.push(block);
		}
	}
	return blocks.map((b) => (b.items.length === 1 ? { label: null, items: b.items } : b));
}

/**
 * Champs de rangement du formulaire de l'éditeur → corps de requête de l'API.
 * Niveau vide = hors programme (null) ; rang vide ou illisible = aucun (null) ; un rang
 * décimal part tel quel pour que l'API le refuse.
 */
export function libraryFieldsToBody(fields: {
	grade: string;
	groupLabel: string;
	/** Un champ `type="number"` lié rend un nombre, ou null / undefined s'il est vide. */
	rank: string | number | null | undefined;
}): {
	grade: LibraryGrade | null;
	group_label: string | null;
	rank: number | null;
} {
	const rankText =
		fields.rank === null || fields.rank === undefined ? '' : String(fields.rank).trim();
	const rank = rankText === '' ? null : Number(rankText);
	return {
		grade: isLibraryGrade(fields.grade) ? fields.grade : null,
		group_label: fields.groupLabel.trim() === '' ? null : fields.groupLabel.trim(),
		// Rang décimal ou hors bornes : envoyé tel quel, l'API répond 400 (rien d'effacé en silence).
		rank: rank !== null && Number.isFinite(rank) ? rank : null
	};
}
