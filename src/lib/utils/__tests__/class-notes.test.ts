import { expect, it } from 'vitest';
import { groupClassNotes } from '#lib/utils/class-notes.ts';

const note = (title: string, modifiedAt: string, section = '') => ({
	id: title,
	title,
	modifiedAt,
	section
});

it('met la plus récente en haut, la racine d’abord, puis la section la plus récente', () => {
	const sections = groupClassNotes([
		note('Suites 1', '2026-12-01T10:00:00Z', 'Suites'),
		note('Bilan', '2026-11-01T10:00:00Z'),
		note('Dérivée 1', '2026-12-10T10:00:00Z', 'Dérivation'),
		note('Suites 2', '2026-12-05T10:00:00Z', 'Suites')
	]);
	expect(sections.map((s) => [s.title, s.notes.map((n) => n.title)])).toEqual([
		['', ['Bilan']],
		['Dérivation', ['Dérivée 1']],
		['Suites', ['Suites 2', 'Suites 1']]
	]);
});

it('rend une liste vide pour un dossier vide', () => {
	expect(groupClassNotes([])).toEqual([]);
});
