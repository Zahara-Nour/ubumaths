import type { ClassNote, ClassNoteSection } from '#lib/types/class-notes.ts';

/**
 * Range les notes par sous-dossier : la plus récente en haut, dans chaque
 * section comme entre les sections. Les notes sans sous-dossier passent d'abord.
 */
export function groupClassNotes<T extends ClassNote>(notes: readonly T[]): ClassNoteSection<T>[] {
	const recentFirst = [...notes].sort(
		(a, b) => Date.parse(b.modifiedAt) - Date.parse(a.modifiedAt) || a.title.localeCompare(b.title)
	);
	const sections = new Map<string, T[]>();
	for (const note of recentFirst) {
		const section = sections.get(note.section);
		if (section) section.push(note);
		else sections.set(note.section, [note]);
	}
	return [...sections]
		.map(([title, sectionNotes]) => ({ title, notes: sectionNotes }))
		.sort((a, b) => Number(a.title !== '') - Number(b.title !== ''));
}
