/**
 * Lecture des notes de cours dans Google Drive, par le compte robot
 * =================================================================
 *
 * Le professeur partage chaque dossier d'élève, en « Lecteur », avec un compte de
 * service Google. Ce module ne fait que LIRE, et ne voit que ces dossiers.
 *
 * Distinct de `server/google/` : là-bas, c'est le compte du professeur (OAuth), limité
 * aux fichiers créés par l'appli.
 */

import { createSign } from 'node:crypto';
import { z } from 'zod';
import { getEnv } from '#lib/server/env.ts';
import type { ClassNote, SharedNoteFolder } from '#lib/types/class-notes.ts';

const TOKEN_URL = 'https://oauth2.googleapis.com/token';
const FILES_URL = 'https://www.googleapis.com/drive/v3/files';
const SCOPE = 'https://www.googleapis.com/auth/drive.readonly';
const FOLDER_MIME = 'application/vnd.google-apps.folder';
const PDF_MIME = 'application/pdf';

const METADATA_TIMEOUT_MS = 8_000;
/** Un jeton Google vaut une heure ; on le renouvelle une minute avant. */
const TOKEN_MARGIN_MS = 60_000;
/** Profondeur de sous-dossiers lue : au-delà, un rangement d'élève n'a plus de sens. */
const MAX_DEPTH = 4;
/** Dossiers par requête, pour borner la longueur de l'adresse. */
const PARENTS_PER_QUERY = 30;
const MAX_PAGES = 20;

/** Forme d'un identifiant Drive : la seule valeur qui entre dans une requête. */
export const driveIdSchema = z.string().regex(/^[A-Za-z0-9_-]{10,200}$/, 'Identifiant invalide');

export class ClassNotesDriveError extends Error {
	override name = 'ClassNotesDriveError';
}

const serviceAccountSchema = z.object({
	client_email: z.string().min(3),
	private_key: z.string().min(1)
});
const tokenSchema = z.object({ access_token: z.string().min(1), expires_in: z.number() });
const fileSchema = z.object({
	id: driveIdSchema,
	name: z.string(),
	mimeType: z.string(),
	modifiedTime: z.string().optional(),
	parents: z.array(z.string()).optional(),
	trashed: z.boolean().optional()
});
const listSchema = z.object({
	files: z.array(fileSchema),
	nextPageToken: z.string().optional()
});
type DriveFile = z.infer<typeof fileSchema>;

/** La clé, collée telle quelle (JSON) ou en base64. `null` : non réglée ou illisible. */
function readServiceAccount(): z.infer<typeof serviceAccountSchema> | null {
	const raw = getEnv().GOOGLE_NOTES_SERVICE_ACCOUNT_KEY?.trim();
	if (!raw) return null;
	try {
		const json = raw.startsWith('{') ? raw : Buffer.from(raw, 'base64').toString('utf8');
		const parsed = serviceAccountSchema.safeParse(JSON.parse(json));
		return parsed.success ? parsed.data : null;
	} catch {
		return null;
	}
}

/** Adresse à laquelle le professeur partage ses dossiers ; `null` si rien n'est réglé. */
export function notesRobotEmail(): string | null {
	return readServiceAccount()?.client_email ?? null;
}

let cachedToken: { email: string; value: string; expiresAt: number } | null = null;

/** Pour les tests : oublie le jeton gardé en mémoire. */
export function resetNotesDriveToken(): void {
	cachedToken = null;
}

async function accessToken(): Promise<string> {
	const account = readServiceAccount();
	if (!account) throw new ClassNotesDriveError('Compte robot non réglé');
	const now = Date.now();
	if (cachedToken?.email === account.client_email && cachedToken.expiresAt > now) {
		return cachedToken.value;
	}

	const encode = (value: object) => Buffer.from(JSON.stringify(value)).toString('base64url');
	const issuedAt = Math.floor(now / 1000);
	const unsigned = `${encode({ alg: 'RS256', typ: 'JWT' })}.${encode({
		iss: account.client_email,
		scope: SCOPE,
		aud: TOKEN_URL,
		iat: issuedAt,
		exp: issuedAt + 3600
	})}`;
	const signature = createSign('RSA-SHA256')
		.update(unsigned)
		.sign(account.private_key, 'base64url');

	const response = await fetch(TOKEN_URL, {
		method: 'POST',
		body: new URLSearchParams({
			grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
			assertion: `${unsigned}.${signature}`
		}),
		signal: AbortSignal.timeout(METADATA_TIMEOUT_MS)
	});
	if (!response.ok) throw new ClassNotesDriveError(`Jeton refusé (${response.status})`);
	const token = tokenSchema.parse(await response.json());
	cachedToken = {
		email: account.client_email,
		value: token.access_token,
		expiresAt: now + token.expires_in * 1000 - TOKEN_MARGIN_MS
	};
	return token.access_token;
}

async function driveGet(url: string): Promise<Response> {
	const response = await fetch(url, {
		headers: { Authorization: `Bearer ${await accessToken()}` },
		signal: AbortSignal.timeout(METADATA_TIMEOUT_MS)
	});
	if (!response.ok) throw new ClassNotesDriveError(`Drive a répondu ${response.status}`);
	return response;
}

async function listFiles(query: string): Promise<DriveFile[]> {
	const files: DriveFile[] = [];
	let pageToken: string | undefined;
	for (let page = 0; page < MAX_PAGES; page++) {
		const params = new URLSearchParams({
			q: query,
			pageSize: '1000',
			fields: 'nextPageToken,files(id,name,mimeType,modifiedTime,parents)'
		});
		if (pageToken) params.set('pageToken', pageToken);
		const list = listSchema.parse(await (await driveGet(`${FILES_URL}?${params}`)).json());
		files.push(...list.files);
		pageToken = list.nextPageToken;
		if (!pageToken) return files;
	}
	// Une liste tronquée ferait disparaître des notes sans rien dire.
	throw new ClassNotesDriveError('Trop de fichiers dans le dossier');
}

/** Les dossiers que le professeur a partagés avec le compte robot. */
export async function listSharedNoteFolders(): Promise<SharedNoteFolder[]> {
	const folders = await listFiles(
		`mimeType = '${FOLDER_MIME}' and sharedWithMe = true and trashed = false`
	);
	return folders
		.map(({ id, name }) => ({ id, name }))
		.sort((a, b) => a.name.localeCompare(b.name, 'fr', { numeric: true }));
}

/**
 * Le dossier lui-même. Échoue s'il n'est plus partagé, supprimé, ou à la corbeille :
 * sans cette lecture, un partage retiré pourrait passer pour un dossier vide.
 */
export async function getNoteFolder(folderId: string): Promise<SharedNoteFolder> {
	const id = driveIdSchema.parse(folderId);
	const params = new URLSearchParams({ fields: 'id,name,mimeType,trashed' });
	const folder = fileSchema.parse(await (await driveGet(`${FILES_URL}/${id}?${params}`)).json());
	if (folder.mimeType !== FOLDER_MIME || folder.trashed) {
		throw new ClassNotesDriveError('Dossier introuvable');
	}
	return { id: folder.id, name: folder.name };
}

/**
 * Tous les PDF du dossier et de ses sous-dossiers. Tout autre fichier est ignoré.
 *
 * @param otherClassFolders dossiers associés à d'AUTRES classes : jamais ouverts, même rangés
 * dans celui-ci. Sans cela, un élève lirait les notes d'un camarade.
 */
export async function listFolderNotes(
	folderId: string,
	otherClassFolders: ReadonlySet<string>
): Promise<ClassNote[]> {
	const root = driveIdSchema.parse(folderId);
	await getNoteFolder(root);

	const notes: ClassNote[] = [];
	const sectionByFolder = new Map<string, string>([[root, '']]);
	let level = [root];
	for (let depth = 0; depth <= MAX_DEPTH && level.length > 0; depth++) {
		const batches: string[][] = [];
		for (let i = 0; i < level.length; i += PARENTS_PER_QUERY) {
			batches.push(level.slice(i, i + PARENTS_PER_QUERY));
		}
		const children = (
			await Promise.all(
				batches.map((parents) =>
					listFiles(
						`(${parents.map((id) => `'${id}' in parents`).join(' or ')}) and trashed = false` +
							` and (mimeType = '${FOLDER_MIME}' or mimeType = '${PDF_MIME}')`
					)
				)
			)
		).flat();

		const nextLevel: string[] = [];
		for (const file of children) {
			const parent = file.parents?.find((id) => sectionByFolder.has(id));
			if (parent === undefined) continue;
			const section = sectionByFolder.get(parent) ?? '';
			if (file.mimeType === FOLDER_MIME) {
				if (sectionByFolder.has(file.id) || otherClassFolders.has(file.id)) continue;
				sectionByFolder.set(file.id, section ? `${section} / ${file.name}` : file.name);
				nextLevel.push(file.id);
			} else if (file.mimeType === PDF_MIME && file.modifiedTime) {
				notes.push({
					id: file.id,
					title: file.name.replace(/\.pdf$/i, ''),
					modifiedAt: file.modifiedTime,
					section
				});
			}
		}
		level = nextLevel;
	}
	return notes;
}

/** Le contenu d'un PDF, au fil de l'eau : jamais gardé en mémoire ni recopié. */
export async function openNoteContent(fileId: string): Promise<ReadableStream<Uint8Array>> {
	const id = driveIdSchema.parse(fileId);
	const token = await accessToken();
	// Le délai ne vaut que jusqu'aux en-têtes : gardé pendant la lecture du corps, il
	// couperait un gros PDF sur un réseau lent, après un 200 déjà parti.
	const controller = new AbortController();
	const timer = setTimeout(() => controller.abort(), METADATA_TIMEOUT_MS);
	try {
		const response = await fetch(`${FILES_URL}/${id}?alt=media`, {
			headers: { Authorization: `Bearer ${token}` },
			signal: controller.signal
		});
		if (!response.ok) throw new ClassNotesDriveError(`Drive a répondu ${response.status}`);
		if (!response.body) throw new ClassNotesDriveError('Contenu vide');
		return response.body;
	} finally {
		clearTimeout(timer);
	}
}
