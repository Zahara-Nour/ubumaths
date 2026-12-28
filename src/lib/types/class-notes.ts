/** Une note de cours : un PDF du dossier Drive associé à une classe. */
export interface ClassNote {
	id: string;
	/** Nom du fichier, sans l'extension `.pdf`. */
	title: string;
	/** Date ISO de dernière modification dans Drive. */
	modifiedAt: string;
	/** Sous-dossier, « Suites / Exercices » ; vide à la racine. */
	section: string;
}

/** Note vue par le professeur, qui voit aussi celles qu'il a masquées. */
export interface TeacherClassNote extends ClassNote {
	hidden: boolean;
}

export interface ClassNoteSection<T extends ClassNote = ClassNote> {
	title: string;
	notes: T[];
}

/** Lecture de Drive : une panne est un état affichable, jamais une page cassée. */
export type ClassNotesResult<T extends ClassNote = ClassNote> =
	{ status: 'ok'; notes: T[] } | { status: 'unavailable' };

/** Dossier partagé avec le compte robot, proposé au professeur. */
export interface SharedNoteFolder {
	id: string;
	name: string;
}
