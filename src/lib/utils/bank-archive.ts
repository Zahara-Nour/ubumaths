/**
 * Archive d'une banque (exercices ou modèles de questions) : un `.zip` assemblé dans le
 * navigateur, avec les données et les images.
 *
 *   sauvegarde.json   la fiche : quelle banque, quand, combien
 *   donnees.json      les données, au format de la sauvegarde de cette banque
 *   images/<chemin>   les fichiers du compartiment d'images, à leur chemin
 *
 * Le serveur ne voit jamais l'archive : la page envoie les données par lots et les images une à
 * une (l'hébergeur refuse une requête de plus de 4,5 Mo).
 */

import JSZip from 'jszip';
import {
	questionTemplateRecordSchema,
	type QuestionBackup,
	type QuestionRestoreResult
} from '#lib/utils/question-backup-format.ts';

// ============================================================================
// TYPES
// ============================================================================

export type ArchiveBank = 'exercises' | 'questions';

export interface ArchiveImage {
	/** Chemin dans le compartiment */
	path: string;
	bytes: Uint8Array;
}

export interface ArchiveManifest {
	format: typeof ARCHIVE_FORMAT;
	version: typeof ARCHIVE_VERSION;
	bank: ArchiveBank;
	created_at: string;
	counts: { records: number; images: number };
}

export interface BankArchive {
	manifest: ArchiveManifest;
	data: unknown;
	images: ArchiveImage[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const ARCHIVE_FORMAT = 'chiphre-archive-banque' as const;
export const ARCHIVE_VERSION = '1.0' as const;

const MANIFEST_FILE = 'sauvegarde.json';
const DATA_FILE = 'donnees.json';
const IMAGES_FOLDER = 'images/';

/** Octets de modèles par envoi, avec de la marge sous les 4,5 Mo de l'hébergeur */
export const QUESTION_BATCH_BYTES = 3_000_000;

/** Modèles par envoi : chacun coûte plusieurs écritures, l'envoi doit finir à temps */
export const QUESTION_BATCH_RECORDS = 100;

/** Archive la plus lourde que la page accepte de lire (celle de la banque pèse ~15 Mo) */
export const MAX_ARCHIVE_BYTES = 500 * 1024 * 1024;

/** Fichiers au plus dans une archive : au-delà, ce n'est pas une sauvegarde de banque */
const MAX_ARCHIVE_ENTRIES = 100_000;

// ============================================================================
// FONCTIONS — archive
// ============================================================================

function isRecord(value: unknown): value is Record<string, unknown> {
	return typeof value === 'object' && value !== null && !Array.isArray(value);
}

/** Un chemin d'image de l'archive ne sort jamais de son dossier */
function isSafeImagePath(path: string): boolean {
	return (
		path.length > 0 &&
		path.length <= 500 &&
		!path.includes('\\') &&
		path.split('/').every((segment) => segment !== '' && segment !== '.' && segment !== '..')
	);
}

export async function buildBankArchive(
	bank: ArchiveBank,
	data: unknown,
	records: number,
	images: ArchiveImage[]
): Promise<Blob> {
	const manifest: ArchiveManifest = {
		format: ARCHIVE_FORMAT,
		version: ARCHIVE_VERSION,
		bank,
		created_at: new Date().toISOString(),
		counts: { records, images: images.length }
	};
	const zip = new JSZip();
	zip.file(MANIFEST_FILE, JSON.stringify(manifest, null, 2));
	zip.file(DATA_FILE, JSON.stringify(data));
	for (const image of images) zip.file(IMAGES_FOLDER + image.path, image.bytes);
	return zip.generateAsync({ type: 'blob', compression: 'DEFLATE' });
}

/**
 * Lit une archive et vérifie qu'elle est complète.
 *
 * @throws un message en français si le fichier n'est pas une archive de cette banque, ou s'il lui
 *         manque des images annoncées
 */
export async function readBankArchive(
	file: Blob | ArrayBuffer | Uint8Array,
	bank: ArchiveBank
): Promise<BankArchive> {
	const size = file instanceof Blob ? file.size : file.byteLength;
	if (size > MAX_ARCHIVE_BYTES) {
		throw new Error('Fichier trop volumineux pour une sauvegarde de banque (500 Mo au plus)');
	}
	let zip: JSZip;
	try {
		zip = await JSZip.loadAsync(file);
	} catch {
		throw new Error('Fichier illisible : ce n’est pas une archive de sauvegarde');
	}
	if (Object.keys(zip.files).length > MAX_ARCHIVE_ENTRIES) {
		throw new Error('Archive refusée : trop de fichiers pour une sauvegarde de banque');
	}
	const manifestText = await zip.file(MANIFEST_FILE)?.async('string');
	const dataText = await zip.file(DATA_FILE)?.async('string');
	if (manifestText === undefined || dataText === undefined) {
		throw new Error('Archive incomplète : la fiche ou les données manquent');
	}

	let manifest: unknown;
	let data: unknown;
	try {
		manifest = JSON.parse(manifestText);
		data = JSON.parse(dataText);
	} catch {
		throw new Error('Archive abîmée : son contenu ne se lit pas');
	}
	if (
		!isRecord(manifest) ||
		manifest.format !== ARCHIVE_FORMAT ||
		manifest.version !== ARCHIVE_VERSION ||
		!isRecord(manifest.counts) ||
		typeof manifest.counts.records !== 'number' ||
		typeof manifest.counts.images !== 'number'
	) {
		throw new Error('Ce fichier n’est pas une archive de sauvegarde reconnue');
	}
	if (manifest.bank !== bank) {
		throw new Error(
			bank === 'questions'
				? 'Cette archive n’est pas celle des modèles de questions'
				: 'Cette archive n’est pas celle des exercices'
		);
	}

	const images: ArchiveImage[] = [];
	for (const [name, entry] of Object.entries(zip.files)) {
		if (entry.dir || !name.startsWith(IMAGES_FOLDER)) continue;
		const path = name.slice(IMAGES_FOLDER.length);
		if (!isSafeImagePath(path)) throw new Error(`Archive refusée : chemin d’image suspect`);
		images.push({ path, bytes: await entry.async('uint8array') });
	}
	if (images.length !== manifest.counts.images) {
		throw new Error(
			`Archive incomplète : ${images.length} images sur les ${manifest.counts.images} annoncées`
		);
	}

	return {
		manifest: {
			format: ARCHIVE_FORMAT,
			version: ARCHIVE_VERSION,
			bank,
			created_at: typeof manifest.created_at === 'string' ? manifest.created_at : '',
			counts: { records: manifest.counts.records, images: manifest.counts.images }
		},
		data,
		images
	};
}

// ============================================================================
// FONCTIONS — lots de modèles
// ============================================================================

/** Les modèles d'un fichier de sauvegarde ; `null` si le fichier a une autre forme */
export function questionRecords(backup: unknown): Record<string, unknown>[] | null {
	if (!isRecord(backup) || !isRecord(backup.data)) return null;
	const records = backup.data.question_templates;
	if (!Array.isArray(records) || !records.every(isRecord)) return null;
	return records;
}

/**
 * Tout le fichier est-il lisible par la restauration ? À vérifier AVANT le premier envoi : un
 * modèle abîmé au milieu ne doit pas laisser le début restauré.
 *
 * @returns `null` si oui, sinon le premier défaut, en français
 */
export function questionBackupDefect(backup: unknown): string | null {
	const records = questionRecords(backup);
	if (!records || !isRecord(backup)) return 'les modèles ne s’y lisent pas';
	if (backup.format !== 'chiphre-backup-modeles' || backup.version !== '1.0') {
		return 'ce n’est pas une sauvegarde de modèles de questions';
	}
	const seen = new Set<unknown>();
	for (const [index, record] of records.entries()) {
		const parsed = questionTemplateRecordSchema.safeParse(record);
		if (!parsed.success) {
			const issue = parsed.error.issues[0];
			const title = typeof record.title === 'string' ? ` « ${record.title.slice(0, 60)} »` : '';
			return `modèle n° ${index + 1}${title} abîmé (${issue.path.join('.') || 'forme'} : ${issue.message})`;
		}
		if (seen.has(parsed.data.id)) return `modèle n° ${index + 1} en double (${parsed.data.id})`;
		seen.add(parsed.data.id);
	}
	return null;
}

/**
 * Le fichier en plusieurs sauvegardes complètes, chacune sous `maxBytes` et `maxRecords` (un
 * modèle plus gros part seul). Fichier d'une autre forme : rendu tel quel, le serveur le refuse.
 */
export function splitQuestionBackup(
	backup: unknown,
	maxBytes = QUESTION_BATCH_BYTES,
	maxRecords = QUESTION_BATCH_RECORDS
): unknown[] {
	const records = questionRecords(backup);
	if (!records || !isRecord(backup)) return [backup];

	const encoder = new TextEncoder();
	const batches: unknown[][] = [[]];
	let size = 0;
	for (const record of records) {
		const bytes = encoder.encode(JSON.stringify(record)).length;
		const current = batches[batches.length - 1];
		if (current.length > 0 && (size + bytes > maxBytes || current.length >= maxRecords)) {
			batches.push([]);
			size = 0;
		}
		batches[batches.length - 1].push(record);
		size += bytes;
	}
	return batches.map((question_templates) => ({ ...backup, data: { question_templates } }));
}

/** Un seul compte rendu pour tous les envois : réussi si tous le sont. */
export function mergeQuestionResults(results: QuestionRestoreResult[]): QuestionRestoreResult {
	const merged: QuestionRestoreResult = {
		success: results.every((result) => result.success),
		stats: {
			question_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
			points: { restored: 0, removed: 0, failed: 0 }
		},
		warnings: results.flatMap((result) => result.warnings),
		errors: results.flatMap((result) => result.errors)
	};
	for (const { stats } of results) {
		merged.stats.question_templates.imported += stats.question_templates.imported;
		merged.stats.question_templates.skipped += stats.question_templates.skipped;
		merged.stats.question_templates.replaced += stats.question_templates.replaced;
		merged.stats.question_templates.failed += stats.question_templates.failed;
		merged.stats.points.restored += stats.points.restored;
		merged.stats.points.removed += stats.points.removed;
		merged.stats.points.failed += stats.points.failed;
	}
	return merged;
}

/** Le fichier complet à partir des pages lues */
export function assembleQuestionBackup(
	pages: {
		format: QuestionBackup['format'];
		version: QuestionBackup['version'];
		records: unknown[];
	}[]
): {
	format: string;
	version: string;
	created_at: string;
	data: { question_templates: unknown[] };
} {
	const first = pages[0];
	return {
		format: first?.format ?? 'chiphre-backup-modeles',
		version: first?.version ?? '1.0',
		created_at: new Date().toISOString(),
		data: { question_templates: pages.flatMap((page) => page.records) }
	};
}
