import { createVerify, generateKeyPairSync } from 'node:crypto';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { privateKey, publicKey } = generateKeyPairSync('rsa', {
	modulusLength: 2048,
	publicKeyEncoding: { type: 'spki', format: 'pem' },
	privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
});
const KEY = JSON.stringify({
	client_email: 'robot@example.com',
	private_key: privateKey
});
const ROOT = 'dossierRacine1';
const NONE = new Set<string>();
const FOLDER = 'application/vnd.google-apps.folder';
const PDF = 'application/pdf';

vi.mock('#lib/server/env.ts', () => ({ getEnv: () => process.env }));

const {
	listFolderNotes,
	listSharedNoteFolders,
	notesRobotEmail,
	openNoteContent,
	resetNotesDriveToken
} = await import('../drive.ts');

type File = {
	id: string;
	name: string;
	mimeType: string;
	modifiedTime?: string;
	parents?: string[];
	trashed?: boolean;
};

/** Vérifie la demande de jeton comme Google : signature, destinataire, portée. */
function checkAssertion(body: URLSearchParams) {
	expect(body.get('grant_type')).toBe('urn:ietf:params:oauth:grant-type:jwt-bearer');
	const [header, claims, signature] = (body.get('assertion') ?? '').split('.');
	const verifier = createVerify('RSA-SHA256').update(`${header}.${claims}`);
	expect(verifier.verify(publicKey, signature, 'base64url')).toBe(true);
	const parsed = JSON.parse(Buffer.from(claims, 'base64url').toString());
	expect(parsed).toMatchObject({
		iss: 'robot@example.com',
		aud: 'https://oauth2.googleapis.com/token',
		scope: 'https://www.googleapis.com/auth/drive.readonly'
	});
	expect(parsed.exp - parsed.iat).toBe(3600);
}

/** Drive simulé : filtre VRAIMENT sur les parents demandés, comme l'API. */
function fakeDrive(files: File[], root: { status?: number; trashed?: boolean } = {}) {
	const queries: string[] = [];
	let tokens = 0;
	const fetchMock = vi.fn(async (input: string | URL, init?: RequestInit) => {
		const url = new URL(String(input));
		if (url.hostname === 'oauth2.googleapis.com') {
			tokens++;
			checkAssertion(init?.body as URLSearchParams);
			return Response.json({ access_token: 'jeton', expires_in: 3600 });
		}
		expect(new Headers(init?.headers).get('Authorization')).toBe('Bearer jeton');
		if (url.searchParams.get('alt') === 'media') return new Response('%PDF-contenu');
		const query = url.searchParams.get('q');
		if (query === null) {
			if (root.status) return new Response('', { status: root.status });
			return Response.json({ id: ROOT, name: '1re A', mimeType: FOLDER, trashed: !!root.trashed });
		}
		queries.push(query);
		const found = files.filter(
			(f) =>
				f.parents?.some((p) => query.includes(`'${p}' in parents`)) &&
				!(f.trashed && query.includes('trashed = false'))
		);
		// Pages de 40 : la pagination est toujours exercée au-delà.
		const start = Number(url.searchParams.get('pageToken') ?? 0);
		return Response.json({
			files: found.slice(start, start + 40),
			...(found.length > start + 40 ? { nextPageToken: String(start + 40) } : {})
		});
	});
	vi.stubGlobal('fetch', fetchMock);
	return { fetchMock, queries, tokens: () => tokens };
}

beforeEach(() => {
	resetNotesDriveToken();
	vi.stubEnv('GOOGLE_NOTES_SERVICE_ACCOUNT_KEY', KEY);
});
afterEach(() => {
	vi.unstubAllEnvs();
	vi.unstubAllGlobals();
});

describe('clé du compte robot', () => {
	it('se lit en JSON comme en base64', () => {
		expect(notesRobotEmail()).toBe('robot@example.com');
		vi.stubEnv('GOOGLE_NOTES_SERVICE_ACCOUNT_KEY', Buffer.from(KEY).toString('base64'));
		expect(notesRobotEmail()).toBe('robot@example.com');
	});

	it.each(['', 'pas une clé', '{"client_email":'])('absente ou illisible (%j) : null', (value) => {
		vi.stubEnv('GOOGLE_NOTES_SERVICE_ACCOUNT_KEY', value);
		expect(notesRobotEmail()).toBeNull();
	});
});

describe('notes d’un dossier', () => {
	const files: File[] = [
		{
			id: 'noteRacine01',
			name: 'Bilan.pdf',
			mimeType: PDF,
			modifiedTime: '2026-12-20T10:00:00Z',
			parents: [ROOT]
		},
		{ id: 'sousDossier1', name: 'Suites', mimeType: FOLDER, parents: [ROOT] },
		{ id: 'sousDossier2', name: 'Exercices', mimeType: FOLDER, parents: ['sousDossier1'] },
		{
			id: 'noteProfonde',
			name: 'Série 1.PDF',
			mimeType: PDF,
			modifiedTime: '2026-12-21T10:00:00Z',
			parents: ['sousDossier2']
		},
		{
			id: 'fichierTexte',
			name: 'brouillon.txt',
			mimeType: 'text/plain',
			modifiedTime: '2026-12-21T10:00:00Z',
			parents: [ROOT]
		},
		{
			id: 'noteAilleurs',
			name: 'Autre élève.pdf',
			mimeType: PDF,
			modifiedTime: '2026-12-21T10:00:00Z',
			parents: ['autreDossier']
		}
	];

	it('descend dans les sous-dossiers, ignore le reste', async () => {
		fakeDrive(files);
		expect(await listFolderNotes(ROOT, NONE)).toEqual([
			{ id: 'noteRacine01', title: 'Bilan', modifiedAt: '2026-12-20T10:00:00Z', section: '' },
			{
				id: 'noteProfonde',
				title: 'Série 1',
				modifiedAt: '2026-12-21T10:00:00Z',
				section: 'Suites / Exercices'
			}
		]);
	});

	it('n’ouvre jamais le dossier d’une autre classe, rangé dans celui-ci', async () => {
		fakeDrive(files);
		const notes = await listFolderNotes(ROOT, new Set(['sousDossier1']));
		expect(notes.map((n) => n.id)).toEqual(['noteRacine01']);
	});

	it('lit toutes les pages et tous les sous-dossiers, sans la corbeille', async () => {
		const many: File[] = Array.from({ length: 70 }, (_, i) => [
			{ id: `sousDossier${i + 100}`, name: `S${i}`, mimeType: FOLDER, parents: [ROOT] },
			{
				id: `noteNumero${i + 100}`,
				name: `N${i}.pdf`,
				mimeType: PDF,
				modifiedTime: '2026-12-20T10:00:00Z',
				parents: [`sousDossier${i + 100}`]
			}
		]).flat();
		fakeDrive([
			...many,
			{
				id: 'noteCorbeille',
				name: 'X.pdf',
				mimeType: PDF,
				modifiedTime: '2026-12-20T10:00:00Z',
				parents: [ROOT],
				trashed: true
			}
		]);
		const notes = await listFolderNotes(ROOT, NONE);
		expect(new Set(notes.map((n) => n.id)).size).toBe(70);
		expect(notes.map((n) => n.id)).not.toContain('noteCorbeille');
	});

	it('ne tourne pas en rond sur un dossier qui se contient', async () => {
		fakeDrive([
			{ id: 'boucleDossier', name: 'A', mimeType: FOLDER, parents: [ROOT, 'boucleDossier'] }
		]);
		expect(await listFolderNotes(ROOT, NONE)).toEqual([]);
	});

	it('partage retiré (404) ou dossier à la corbeille : une erreur, pas une liste vide', async () => {
		fakeDrive([], { status: 404 });
		await expect(listFolderNotes(ROOT, NONE)).rejects.toThrow('404');
		fakeDrive([], { trashed: true });
		await expect(listFolderNotes(ROOT, NONE)).rejects.toThrow('introuvable');
	});

	it('refuse un identifiant qui casserait la requête, sans appeler Google', async () => {
		const { fetchMock } = fakeDrive([]);
		await expect(listFolderNotes("x' or name contains 'a", NONE)).rejects.toThrow();
		await expect(openNoteContent('../secret')).rejects.toThrow();
		expect(fetchMock).not.toHaveBeenCalled();
	});

	it('garde le jeton d’un appel à l’autre', async () => {
		const drive = fakeDrive(files);
		await listFolderNotes(ROOT, NONE);
		await listFolderNotes(ROOT, NONE);
		expect(drive.tokens()).toBe(1);
	});
});

it('ne propose que les dossiers partagés avec le robot', async () => {
	const { queries } = fakeDrive([]);
	await listSharedNoteFolders();
	expect(queries[0]).toContain('sharedWithMe = true');
	expect(queries[0]).toContain(FOLDER);
});

it('rend le PDF au fil de l’eau', async () => {
	fakeDrive([]);
	expect(await new Response(await openNoteContent('noteRacine01')).text()).toBe('%PDF-contenu');
});

it('ne coupe pas un long téléchargement une fois les en-têtes reçus', async () => {
	vi.useFakeTimers();
	try {
		let signal: AbortSignal | null | undefined;
		fakeDrive([]);
		const drive = globalThis.fetch;
		vi.stubGlobal('fetch', (input: string | URL, init?: RequestInit) => {
			signal = init?.signal;
			return drive(input, init);
		});
		await openNoteContent('noteRacine01');
		await vi.advanceTimersByTimeAsync(10 * 60_000);
		expect(signal?.aborted).toBe(false);
	} finally {
		vi.useRealTimers();
	}
});
