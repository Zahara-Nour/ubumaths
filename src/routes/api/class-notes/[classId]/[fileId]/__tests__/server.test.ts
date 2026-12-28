import { beforeEach, describe, expect, it, vi } from 'vitest';

const CLASS_ID = '22222222-2222-4222-8222-222222222222';
const findReadableNote = vi.fn();
const openNoteContent = vi.fn();
const rateLimit = vi.fn();

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: vi.fn(async () => ({ profile: { id: 'eleve', role: 'student' } }))
}));
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit }));
vi.mock('#lib/server/class-notes/notes.ts', () => ({ findReadableNote }));
vi.mock('#lib/server/class-notes/drive.ts', async () => {
	const { z } = await import('zod');
	return { driveIdSchema: z.string().regex(/^[A-Za-z0-9_-]{10,200}$/), openNoteContent };
});

const { GET } = await import('../+server.ts');

const call = (params = { classId: CLASS_ID, fileId: 'noteFictive1' }, query = '') =>
	GET({
		params,
		url: new URL(`http://localhost/api/class-notes/x/y${query}`),
		locals: { supabase: {} }
	} as never) as Promise<Response>;

beforeEach(() => {
	vi.clearAllMocks();
	findReadableNote.mockResolvedValue({ id: 'noteFictive1', title: 'Dérivée "n°1"' });
	openNoteContent.mockImplementation(async () => new Response('%PDF').body);
});

describe('GET une note de cours', () => {
	it('sert le PDF, sans cache, avec un nom de fichier sûr', async () => {
		const response = await call();
		expect(await response.text()).toBe('%PDF');
		expect(response.headers.get('Content-Type')).toBe('application/pdf');
		expect(response.headers.get('Cache-Control')).toBe('private, no-store');
		expect(response.headers.get('Content-Disposition')).toBe(
			`inline; filename="note.pdf"; filename*=UTF-8''D%C3%A9riv%C3%A9e%20%22n%C2%B01%22.pdf`
		);
	});

	it('?download la télécharge', async () => {
		const response = await call(undefined, '?download');
		expect(response.headers.get('Content-Disposition')).toMatch(/^attachment;/);
	});

	it('note refusée : 404, et Drive n’est pas ouvert', async () => {
		findReadableNote.mockResolvedValue(null);
		await expect(call()).rejects.toMatchObject({ status: 404 });
		expect(openNoteContent).not.toHaveBeenCalled();
	});

	it('trop d’ouvertures : 429 rendu tel quel, Drive n’est pas lu', async () => {
		rateLimit.mockRejectedValueOnce({ status: 429 });
		await expect(call()).rejects.toMatchObject({ status: 429 });
		expect(findReadableNote).not.toHaveBeenCalled();
	});

	it('Google en panne : 503', async () => {
		openNoteContent.mockRejectedValue(new Error('500'));
		await expect(call()).rejects.toMatchObject({ status: 503 });
	});

	it('identifiants mal formés : 400, rien n’est lu', async () => {
		await expect(call({ classId: 'x', fileId: 'noteFictive1' })).rejects.toMatchObject({
			status: 400
		});
		await expect(call({ classId: CLASS_ID, fileId: '../x' })).rejects.toMatchObject({
			status: 400
		});
		expect(findReadableNote).not.toHaveBeenCalled();
	});
});
