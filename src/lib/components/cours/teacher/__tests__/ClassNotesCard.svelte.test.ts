/**
 * Carte « Notes de cours » du professeur : aperçu avant association, choix oublié après,
 * liste gardée à l'écran pendant une relecture.
 */
import { afterEach, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { ClassNotesResult, TeacherClassNote } from '#lib/types/class-notes.ts';
import ClassNotesCard from '../ClassNotesCard.svelte';

const CLASS_ID = '22222222-2222-4222-8222-222222222222';
const note = (title: string, hidden = false): TeacherClassNote => ({
	id: `note-${title}`,
	title,
	modifiedAt: '2026-12-20T10:00:00Z',
	section: '',
	hidden
});
const ok = (...notes: TeacherClassNote[]): ClassNotesResult<TeacherClassNote> => ({
	status: 'ok',
	notes
});

afterEach(() => vi.unstubAllGlobals());

it('montre le contenu avant d’associer, et oublie ce choix ensuite', async () => {
	vi.stubGlobal('fetch', async (url: string) =>
		Response.json(
			url.includes('folderId=')
				? { notes: [note('Tangentes')] }
				: { robotEmail: 'robot@example.com', folders: [{ id: 'dossierFictif', name: '1re A' }] }
		)
	);
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 1,
		folderName: null,
		notes: null
	});
	await screen.getByRole('button', { name: 'Associer un dossier' }).click();
	await expect.element(screen.getByText('Choisir un dossier')).toBeVisible();
	expect(screen.getByRole('button', { name: 'Associer ce dossier' }).query()).toBeNull();
	await expect.element(screen.getByText('robot@example.com')).toBeVisible();
	await screen.getByText('Choisir un dossier').click();
	await screen.getByRole('option', { name: '1re A' }).click();
	await expect.element(screen.getByText('Tangentes')).toBeVisible();
	await expect.element(screen.getByText('1 élève verra ces notes :')).toBeVisible();
	await expect.element(screen.getByRole('button', { name: 'Associer ce dossier' })).toBeVisible();

	await screen.rerender({ folderName: '1re A', notes: Promise.resolve(ok(note('Tangentes'))) });
	await expect.element(screen.getByRole('button', { name: 'Masquer Tangentes' })).toBeVisible();
	await screen.rerender({ folderName: null, notes: null });
	await expect.element(screen.getByRole('button', { name: 'Associer un dossier' })).toBeVisible();
	expect(screen.getByText('Tangentes').query()).toBeNull();
});

it('garde la liste à l’écran pendant la relecture, puis montre la nouvelle', async () => {
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 1,
		folderName: '1re A',
		notes: Promise.resolve(ok(note('Suites')))
	});
	await expect.element(screen.getByRole('button', { name: 'Masquer Suites' })).toBeVisible();

	let finish: (value: ClassNotesResult<TeacherClassNote>) => void = () => {};
	await screen.rerender({ notes: new Promise((resolve) => (finish = resolve)) });
	await expect.element(screen.getByText('Suites')).toBeVisible();
	expect(screen.getByText('Chargement des notes…').query()).toBeNull();

	finish(ok(note('Suites', true)));
	await expect.element(screen.getByText('Masquée')).toBeVisible();
	await expect.element(screen.getByRole('button', { name: 'Réafficher Suites' })).toBeVisible();
});

it('dit que les notes sont indisponibles', async () => {
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 1,
		folderName: '1re A',
		notes: Promise.resolve({ status: 'unavailable' as const })
	});
	await expect.element(screen.getByText(/Notes indisponibles/)).toBeVisible();
});

it('« Actualiser la liste » fait apparaître un dossier partagé entre-temps', async () => {
	let folders: { id: string; name: string }[] = [];
	vi.stubGlobal('fetch', async () => Response.json({ robotEmail: 'robot@example.com', folders }));
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 28,
		folderName: null,
		notes: null
	});
	await screen.getByRole('button', { name: 'Associer un dossier' }).click();
	await expect.element(screen.getByText('Aucun dossier disponible.')).toBeVisible();
	folders = [{ id: 'dossierFictif', name: '1re A' }];
	await screen.getByRole('button', { name: 'Actualiser la liste' }).click();
	await expect.element(screen.getByText('Choisir un dossier')).toBeVisible();
});

it('garde les étapes et l’adresse du robot quand l’actualisation échoue', async () => {
	let down = false;
	vi.stubGlobal('fetch', async () =>
		down
			? new Response(null, { status: 503 })
			: Response.json({ robotEmail: 'robot@example.com', folders: [] })
	);
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 1,
		folderName: null,
		notes: null
	});
	await screen.getByRole('button', { name: 'Associer un dossier' }).click();
	await expect.element(screen.getByText('robot@example.com')).toBeVisible();
	down = true;
	await screen.getByRole('button', { name: 'Actualiser la liste' }).click();
	await expect.element(screen.getByText(/Google Drive ne répond pas/)).toBeVisible();
	await expect.element(screen.getByText('robot@example.com')).toBeVisible();
});

it('« Annuler » pendant l’actualisation : la réponse tardive ne rouvre pas le choix', async () => {
	const reply = () => Response.json({ robotEmail: 'robot@example.com', folders: [] });
	let finish: (value: Response) => void = () => {};
	let slow = false;
	vi.stubGlobal('fetch', () =>
		slow ? new Promise<Response>((resolve) => (finish = resolve)) : Promise.resolve(reply())
	);
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount: 1,
		folderName: null,
		notes: null
	});
	await screen.getByRole('button', { name: 'Associer un dossier' }).click();
	slow = true;
	await screen.getByRole('button', { name: 'Actualiser la liste' }).click();
	await screen.getByRole('button', { name: 'Annuler' }).click();
	finish(reply());
	await expect.element(screen.getByRole('button', { name: 'Associer un dossier' })).toBeEnabled();
	expect(screen.getByText('robot@example.com').query()).toBeNull();
});

it.each([
	[0, /Aucun élève dans cette classe/],
	[28, '28 élèves verront ces notes :']
])('annonce qui verra les notes : %i élève(s)', async (studentCount, sentence) => {
	vi.stubGlobal('fetch', async (url: string) =>
		Response.json(
			url.includes('folderId=')
				? { notes: [note('Tangentes')] }
				: { robotEmail: 'robot@example.com', folders: [{ id: 'dossierFictif', name: '1re A' }] }
		)
	);
	const screen = await render(ClassNotesCard, {
		classId: CLASS_ID,
		studentCount,
		folderName: null,
		notes: null
	});
	await screen.getByRole('button', { name: 'Associer un dossier' }).click();
	await screen.getByText('Choisir un dossier').click();
	await screen.getByRole('option', { name: '1re A' }).click();
	await expect.element(screen.getByText(sentence)).toBeVisible();
});
