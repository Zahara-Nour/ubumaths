import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { ClassNote } from '#lib/types/class-notes.ts';

const CLASS_A = 'classe-a';
const CLASS_B = 'classe-b';
const listFolderNotes =
	vi.fn<(folderId: string, others: ReadonlySet<string>) => Promise<ClassNote[]>>();

type Row = Record<string, string>;
let tables: Record<string, Row[]>;
let failing: string | null;

/** Client simulé qui FILTRE vraiment : un filtre oublié dans le code se voit. */
function fakeClient() {
	return {
		from(table: string) {
			let rows = tables[table] ?? [];
			const result = () =>
				failing === table
					? { data: null, error: { message: 'panne' } }
					: { data: rows, error: null };
			const query = {
				select: () => query,
				eq(column: string, value: string) {
					rows = rows.filter((row) => row[column] === value);
					return query;
				},
				in(column: string, values: string[]) {
					rows = rows.filter((row) => values.includes(row[column]));
					return query;
				},
				maybeSingle: async () => {
					const { data, error } = result();
					return { data: data?.[0] ?? null, error };
				},
				then: (resolve: (value: unknown) => unknown) => Promise.resolve(result()).then(resolve)
			};
			return query;
		}
	};
}

vi.mock('../drive.ts', () => ({
	listFolderNotes: (id: string, others: ReadonlySet<string>) => listFolderNotes(id, others)
}));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => fakeClient()
}));

const { findReadableNote, studentNoteRubrics } = await import('../notes.ts');

const note = (id: string): ClassNote => ({
	id,
	title: id,
	modifiedAt: '2026-12-20T10:00:00Z',
	section: ''
});

beforeEach(() => {
	failing = null;
	tables = {
		class_members: [
			{ id: 'm1', class_id: CLASS_A, student_id: 'eleve-a', status: 'active' },
			{ id: 'm2', class_id: CLASS_B, student_id: 'eleve-b', status: 'active' },
			{ id: 'm3', class_id: CLASS_A, student_id: 'ancien', status: 'archived' }
		],
		class_note_folders: [
			{ class_id: CLASS_A, drive_folder_id: 'dossier-a' },
			{ class_id: CLASS_B, drive_folder_id: 'dossier-b' }
		],
		class_note_hidden_files: [
			{ class_id: CLASS_A, drive_file_id: 'a-masquee' },
			// Masquée en B seulement : ne doit rien changer en A.
			{ class_id: CLASS_B, drive_file_id: 'a-visible' }
		]
	};
	listFolderNotes.mockImplementation(async (id) =>
		id === 'dossier-a' ? [note('a-visible'), note('a-masquee')] : [note('b-visible')]
	);
});

function open(id: string, role: string, fileId: string, classId = CLASS_A) {
	return findReadableNote({
		client: fakeClient() as never,
		profile: { id, role },
		classId,
		fileId
	});
}

describe('ouvrir une note', () => {
	it('l’élève actif ouvre une note de sa classe', async () => {
		expect((await open('eleve-a', 'student', 'a-visible'))?.id).toBe('a-visible');
	});

	it.each([
		['élève d’une autre classe', 'eleve-b', 'student', 'a-visible', CLASS_A],
		['élève retiré de la classe', 'ancien', 'student', 'a-visible', CLASS_A],
		['note masquée', 'eleve-a', 'student', 'a-masquee', CLASS_A],
		['note d’un autre dossier, par sa classe', 'eleve-a', 'student', 'b-visible', CLASS_A],
		['rôle inconnu', 'eleve-a', 'visiteur', 'a-visible', CLASS_A]
	])('refuse : %s', async (_cas, id, role, fileId, classId) => {
		expect(await open(id, role, fileId, classId)).toBeNull();
	});

	it('écarte les dossiers des autres classes, jamais le sien', async () => {
		listFolderNotes.mockClear();
		await open('eleve-a', 'student', 'a-visible');
		expect(listFolderNotes).toHaveBeenCalledWith('dossier-a', new Set(['dossier-b']));
	});

	it('ne lit pas Drive pour qui n’est pas inscrit', async () => {
		listFolderNotes.mockClear();
		await open('eleve-b', 'student', 'a-visible');
		expect(listFolderNotes).not.toHaveBeenCalled();
	});

	it('le professeur ouvre aussi une note masquée', async () => {
		expect((await open('prof', 'teacher', 'a-masquee'))?.id).toBe('a-masquee');
	});
});

describe('rubriques de l’élève', () => {
	it('sans les notes masquées, et seulement pour ses classes', async () => {
		const rubrics = await studentNoteRubrics([CLASS_A]);
		expect(rubrics.map((r) => r.classId)).toEqual([CLASS_A]);
		expect(await rubrics[0].notes).toEqual({ status: 'ok', notes: [note('a-visible')] });
	});

	it('aucun dossier associé : aucune rubrique', async () => {
		tables.class_note_folders = [];
		expect(await studentNoteRubrics([CLASS_A])).toEqual([]);
	});

	it('Google en panne : indisponible, sans rejeter', async () => {
		listFolderNotes.mockRejectedValue(new Error('503'));
		const [rubric] = await studentNoteRubrics([CLASS_A]);
		expect(await rubric.notes).toEqual({ status: 'unavailable' });
	});

	it('masquages illisibles : indisponible, plutôt que montrer une note masquée', async () => {
		failing = 'class_note_hidden_files';
		const [rubric] = await studentNoteRubrics([CLASS_A]);
		expect(await rubric.notes).toEqual({ status: 'unavailable' });
	});
});
