import { generateKeyPairSync } from 'node:crypto';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { privateKey } = generateKeyPairSync('rsa', {
	modulusLength: 2048,
	publicKeyEncoding: { type: 'spki', format: 'pem' },
	privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
});
const KEY = JSON.stringify({
	client_email: 'robot@example.com',
	private_key: privateKey
});
const ROOT = 'dossierRacine1';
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
};

/** Drive simulé : filtre VRAIMENT sur les parents demandés, comme l'API. */
function fakeDrive(files: File[], root: { status?: number; trashed?: boolean } = {}) {
	const queries: string[] = [];
	let tokens = 0;
	const fetchMock = vi.fn(async (input: string | URL, init?: RequestInit) => {
		const url = new URL(String(input));
		if (url.hostname === 'oauth2.googleapis.com') {
			tokens++;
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
		return Response.json({
			files: files.filter((f) => f.parents?.some((p) => query.includes(`'${p}' in parents`)))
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
		expect(await listFolderNotes(ROOT)).toEqual([
			{ id: 'noteRacine01', title: 'Bilan', modifiedAt: '2026-12-20T10:00:00Z', section: '' },
			{
				id: 'noteProfonde',
				title: 'Série 1',
				modifiedAt: '2026-12-21T10:00:00Z',
				section: 'Suites / Exercices'
			}
		]);
	});

	it('ne tourne pas en rond sur un dossier qui se contient', async () => {
		fakeDrive([
			{ id: 'boucleDossier', name: 'A', mimeType: FOLDER, parents: [ROOT, 'boucleDossier'] }
		]);
		expect(await listFolderNotes(ROOT)).toEqual([]);
	});

	it('partage retiré (404) ou dossier à la corbeille : une erreur, pas une liste vide', async () => {
		fakeDrive([], { status: 404 });
		await expect(listFolderNotes(ROOT)).rejects.toThrow('404');
		fakeDrive([], { trashed: true });
		await expect(listFolderNotes(ROOT)).rejects.toThrow('introuvable');
	});

	it('refuse un identifiant qui casserait la requête, sans appeler Google', async () => {
		const { fetchMock } = fakeDrive([]);
		await expect(listFolderNotes("x' or name contains 'a")).rejects.toThrow();
		await expect(openNoteContent('../secret')).rejects.toThrow();
		expect(fetchMock).not.toHaveBeenCalled();
	});

	it('garde le jeton d’un appel à l’autre', async () => {
		const drive = fakeDrive(files);
		await listFolderNotes(ROOT);
		await listFolderNotes(ROOT);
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
