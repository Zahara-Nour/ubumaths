/** Série donnée à des élèves choisis (chantier `donner-serie`) : ce que lit la fenêtre du prof. */

/** Résultat d'un passage terminé. `total` : questions corrigées, sans les cartes de cours. */
export interface SeriesRunResult {
	correct: number;
	total: number;
}

export interface SeriesAssignmentView {
	id: string;
	studentId: string;
	studentName: string;
	/** AAAA-MM-JJ */
	dueDate: string | null;
	note: string | null;
	/** Passages terminés */
	runs: number;
	first: SeriesRunResult | null;
	best: SeriesRunResult | null;
	/** Premier passage terminé : la série est faite depuis cet instant */
	doneAt: string | null;
	/** Modèles ratés au dernier passage */
	missedTitles: string[];
}

export interface SeriesAssignmentsOverview {
	classes: { id: string; name: string; students: { id: string; name: string }[] }[];
	assignments: SeriesAssignmentView[];
}
