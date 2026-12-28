/** Actions « Notes de cours » du professeur : associer, dissocier, masquer. */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const CLASS_ID = '22222222-2222-4222-8222-222222222222';
const requireRole = vi.fn(async () => ({ user: { id: 'prof' } }));
const getNoteFolder = vi.fn();

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRole }));
vi.mock('#lib/server/class-notes/drive.ts', async () => {
	const { z } = await import('zod');
	return { driveIdSchema: z.string().regex(/^[A-Za-z0-9_-]{10,200}$/), getNoteFolder };
});
vi.mock('#lib/server/class-notes/notes.ts', () => ({ teacherClassNotes: vi.fn() }));

const { actions } = await import('../+page.server');

type Write = { table: string; kind: string; value: unknown };
let writes: Write[];
let result: { data: unknown[] | null; error: { code: string; message: string } | null };

const supabase = {
	from(table: string) {
		const chain = (kind: string, value: unknown) => {
			const write = { table, kind, value };
			writes.push(write);
			const query = {
				eq: (column: string, v: unknown) => ((write.value = { [column]: v }), query),
				match: (v: unknown) => ((write.value = v), query),
				select: () => query,
				then: (resolve: (value: unknown) => unknown) => Promise.resolve(result).then(resolve)
			};
			return query;
		};
		return { insert: (v: unknown) => chain('insert', v), delete: () => chain('delete', null) };
	}
};

function run(name: 'linkNotesFolder' | 'unlinkNotesFolder' | 'setNoteHidden', fields = {}) {
	const body = new FormData();
	for (const [key, value] of Object.entries(fields)) body.set(key, String(value));
	return actions[name]({
		request: new Request('http://localhost/', { method: 'POST', body }),
		locals: { supabase },
		params: { classId: CLASS_ID }
	} as never);
}

beforeEach(() => {
	vi.clearAllMocks();
	writes = [];
	result = { data: [{}], error: null };
	getNoteFolder.mockResolvedValue({ id: 'dossierFictif', name: '1re A' });
});

describe('associer un dossier', () => {
	it('enregistre le nom lu dans Drive, pas celui du navigateur', async () => {
		const response = await run('linkNotesFolder', { folderId: 'dossierFictif', name: 'faux' });
		expect(response).toMatchObject({ success: true });
		expect(writes).toEqual([
			{
				table: 'class_note_folders',
				kind: 'insert',
				value: { class_id: CLASS_ID, drive_folder_id: 'dossierFictif', folder_name: '1re A' }
			}
		]);
	});

	it('dossier illisible : 503, rien n’est écrit', async () => {
		getNoteFolder.mockRejectedValue(new Error('404'));
		expect(await run('linkNotesFolder', { folderId: 'dossierFictif' })).toMatchObject({
			status: 503
		});
		expect(writes).toEqual([]);
	});

	it('déjà associé : 409 ; identifiant mal formé : 400', async () => {
		result = { data: null, error: { code: '23505', message: 'doublon' } };
		expect(await run('linkNotesFolder', { folderId: 'dossierFictif' })).toMatchObject({
			status: 409
		});
		expect(await run('linkNotesFolder', { folderId: '../x' })).toMatchObject({ status: 400 });
	});
});

it('dissocier zéro ligne n’est pas un succès', async () => {
	expect(await run('unlinkNotesFolder')).toMatchObject({ success: true });
	expect(writes[0]).toMatchObject({ kind: 'delete', value: { class_id: CLASS_ID } });
	result = { data: [], error: null };
	expect(await run('unlinkNotesFolder')).toMatchObject({ status: 404 });
});

describe('masquer une note', () => {
	const row = { class_id: CLASS_ID, drive_file_id: 'noteFictive1' };

	it('masque et réaffiche la bonne note de la bonne classe', async () => {
		await run('setNoteHidden', { fileId: 'noteFictive1', hidden: true });
		await run('setNoteHidden', { fileId: 'noteFictive1', hidden: false });
		expect(writes).toEqual([
			{ table: 'class_note_hidden_files', kind: 'insert', value: row },
			{ table: 'class_note_hidden_files', kind: 'delete', value: row }
		]);
	});

	it('refus silencieux de la base : jamais annoncé comme un succès', async () => {
		result = { data: [], error: null };
		expect(await run('setNoteHidden', { fileId: 'noteFictive1', hidden: true })).toMatchObject({
			status: 500
		});
	});

	it('déjà masquée : succès ; valeur inconnue : 400', async () => {
		result = { data: null, error: { code: '23505', message: 'doublon' } };
		expect(await run('setNoteHidden', { fileId: 'noteFictive1', hidden: true })).toMatchObject({
			success: true
		});
		expect(
			await run('setNoteHidden', { fileId: 'noteFictive1', hidden: 'peut-être' })
		).toMatchObject({ status: 400 });
	});
});

it('chaque action exige le rôle professeur', async () => {
	requireRole.mockRejectedValue({ status: 403 });
	for (const name of ['linkNotesFolder', 'unlinkNotesFolder', 'setNoteHidden'] as const) {
		await expect(run(name)).rejects.toMatchObject({ status: 403 });
	}
	expect(writes).toEqual([]);
});
