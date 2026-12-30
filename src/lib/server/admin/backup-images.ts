/**
 * Images des deux banques (exercices, modèles de questions) dans la sauvegarde admin.
 *
 * Lister, lire et remettre les fichiers des compartiments `exercise-images` et `question-images`.
 * Une image déjà présente n'est jamais écrasée ni supprimée. Client service, rendu par
 * `requireBackupAdmin`.
 *
 * @module server/admin/backup-images
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

export type ImageBank = keyof typeof IMAGE_BANK_BUCKETS;

export interface BankImage {
	path: string;
	size: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Les seuls compartiments que la sauvegarde lit et écrit */
export const IMAGE_BANK_BUCKETS = {
	exercises: 'exercise-images',
	questions: 'question-images'
} as const;

/** Sous la limite d'envoi de l'hébergeur (4,5 Mo) */
export const MAX_RESTORE_IMAGE_BYTES = 4 * 1024 * 1024;

/** Garde-fous d'un parcours de compartiment */
const MAX_DEPTH = 8;
const MAX_FILES = 50_000;
const LIST_PAGE = 1000;

/** Type servi selon l'extension ; les mêmes formats que le dépôt d'image d'un exercice */
const CONTENT_TYPES: Record<string, string> = {
	png: 'image/png',
	jpg: 'image/jpeg',
	jpeg: 'image/jpeg',
	gif: 'image/gif',
	webp: 'image/webp',
	svg: 'image/svg+xml'
};

export const imageBankSchema = z.enum(['exercises', 'questions']);

/** Marqueur de dossier vide du stockage : ce n'est pas un fichier de la banque */
const FOLDER_PLACEHOLDER = '.emptyFolderPlaceholder';

/**
 * Chemin d'un fichier À LIRE : tout ce que le compartiment contient se sauvegarde, pourvu que le
 * chemin n'en sorte pas (ni `..`, ni `.`, ni segment vide, ni barre inverse, ni caractère de
 * contrôle).
 */
export const storedPathSchema = z
	.string()
	.min(1)
	.max(1000)
	.refine(
		(path) =>
			!hasForbiddenCharacter(path) &&
			path.split('/').every((segment) => segment !== '' && segment !== '.' && segment !== '..'),
		'Chemin de fichier invalide'
	);

/**
 * Chemin d'une image À REMETTRE, plus strict : segments simples, extension d'image connue.
 */
export const imagePathSchema = z
	.string()
	.min(1)
	.max(500)
	.refine(
		(path) =>
			path.split('/').every((segment) => /^[A-Za-z0-9_][A-Za-z0-9._ ()-]{0,199}$/.test(segment)),
		'Chemin d’image invalide'
	)
	.refine(
		(path) => extensionOf(path) in CONTENT_TYPES,
		'Ce fichier n’est pas une image connue : il ne peut pas être remis par cette page'
	);

/** Une image que la page refuse de remettre ; son message se montre à l'admin */
export class ImageRefusal extends Error {}

// ============================================================================
// FONCTIONS
// ============================================================================

/** Barre inverse ou caractère de contrôle */
function hasForbiddenCharacter(path: string): boolean {
	for (const char of path) {
		const code = char.charCodeAt(0);
		if (char === '\\' || code < 0x20 || code === 0x7f) return true;
	}
	return false;
}

function extensionOf(path: string): string {
	const dot = path.lastIndexOf('.');
	return dot === -1 ? '' : path.slice(dot + 1).toLowerCase();
}

function startsWith(bytes: Uint8Array, signature: number[], offset = 0): boolean {
	return signature.every((byte, i) => bytes[offset + i] === byte);
}

/** Le contenu est-il bien du format que son extension annonce ? */
export function contentMatchesExtension(path: string, bytes: Uint8Array): boolean {
	switch (extensionOf(path)) {
		case 'png':
			return startsWith(bytes, [0x89, 0x50, 0x4e, 0x47]);
		case 'jpg':
		case 'jpeg':
			return startsWith(bytes, [0xff, 0xd8, 0xff]);
		case 'gif':
			return startsWith(bytes, [0x47, 0x49, 0x46, 0x38]);
		case 'webp':
			return (
				startsWith(bytes, [0x52, 0x49, 0x46, 0x46]) &&
				startsWith(bytes, [0x57, 0x45, 0x42, 0x50], 8)
			);
		case 'svg': {
			const head = new TextDecoder().decode(bytes.slice(0, 2048)).toLowerCase();
			return head.includes('<svg');
		}
		default:
			return false;
	}
}

/** Tous les fichiers d'un compartiment, dossiers parcourus, triés par chemin. */
export async function listBankImages(supabase: Client, bank: ImageBank): Promise<BankImage[]> {
	const bucket = supabase.storage.from(IMAGE_BANK_BUCKETS[bank]);
	const files: BankImage[] = [];

	async function walk(prefix: string, depth: number): Promise<void> {
		if (depth > MAX_DEPTH) throw new Error(`Dossiers trop profonds sous « ${prefix} »`);
		for (let offset = 0; ; offset += LIST_PAGE) {
			const { data, error } = await bucket.list(prefix, {
				limit: LIST_PAGE,
				offset,
				sortBy: { column: 'name', order: 'asc' }
			});
			if (error) throw new Error(`Images illisibles (${prefix || 'racine'}) : ${error.message}`);
			const entries = data ?? [];
			for (const entry of entries) {
				const path = prefix ? `${prefix}/${entry.name}` : entry.name;
				if (entry.name === FOLDER_PLACEHOLDER) continue;
				// Un dossier n'a pas d'identifiant
				if (entry.id === null) {
					await walk(path, depth + 1);
					continue;
				}
				const size = Number((entry.metadata as { size?: unknown } | null)?.size ?? 0);
				files.push({ path, size: Number.isFinite(size) ? size : 0 });
				if (files.length > MAX_FILES) throw new Error('Trop de fichiers dans le compartiment');
			}
			if (entries.length < LIST_PAGE) return;
		}
	}

	await walk('', 0);
	return files.sort((a, b) => (a.path < b.path ? -1 : a.path > b.path ? 1 : 0));
}

/** Le contenu d'une image, avec le type à servir. */
export async function downloadBankImage(
	supabase: Client,
	bank: ImageBank,
	path: string
): Promise<{ blob: Blob; contentType: string } | null> {
	const { data, error } = await supabase.storage.from(IMAGE_BANK_BUCKETS[bank]).download(path);
	if (error || !data) return null;
	return {
		blob: data,
		contentType: CONTENT_TYPES[extensionOf(path)] ?? 'application/octet-stream'
	};
}

async function imageExists(supabase: Client, bank: ImageBank, path: string): Promise<boolean> {
	const slash = path.lastIndexOf('/');
	const folder = slash === -1 ? '' : path.slice(0, slash);
	const name = slash === -1 ? path : path.slice(slash + 1);
	const { data, error } = await supabase.storage
		.from(IMAGE_BANK_BUCKETS[bank])
		.list(folder, { limit: LIST_PAGE, search: name });
	if (error) throw new Error(`Images illisibles : ${error.message}`);
	return (data ?? []).some((entry) => entry.name === name && entry.id !== null);
}

/**
 * Remet une image à sa place si elle n'y est plus.
 *
 * @returns `restored` si elle a été écrite, `kept` si une image occupait déjà ce chemin
 * @throws `ImageRefusal` si le contenu n'est pas l'image annoncée ; une autre erreur si l'écriture échoue
 */
export async function restoreBankImage(
	supabase: Client,
	bank: ImageBank,
	path: string,
	bytes: Uint8Array
): Promise<'restored' | 'kept'> {
	if (bytes.length === 0) throw new ImageRefusal('Image vide');
	if (bytes.length > MAX_RESTORE_IMAGE_BYTES) {
		throw new ImageRefusal(
			'Image de plus de 4 Mo : cette page ne peut pas la remettre, à déposer à la main'
		);
	}
	// Un SVG peut porter du script : seule la banque qui en accepte déjà au dépôt en reprend
	if (extensionOf(path) === 'svg' && bank !== 'exercises') {
		throw new ImageRefusal('Les images SVG ne sont pas remises dans cette banque');
	}
	if (!contentMatchesExtension(path, bytes)) {
		throw new ImageRefusal('Le contenu ne correspond pas à l’extension du fichier');
	}
	if (await imageExists(supabase, bank, path)) return 'kept';

	const { error } = await supabase.storage
		.from(IMAGE_BANK_BUCKETS[bank])
		.upload(path, bytes, { upsert: false, contentType: CONTENT_TYPES[extensionOf(path)] });
	if (error) {
		// Écrite entre la vérification et l'envoi : elle est là, rien n'est perdu
		if (await imageExists(supabase, bank, path)) return 'kept';
		throw new Error(error.message);
	}
	return 'restored';
}
