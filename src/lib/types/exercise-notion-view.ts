/**
 * Une notion d'un exercice telle que l'écran l'affiche (écart D41).
 */
export interface ExerciseNotionView {
	node_id: string;
	is_primary: boolean;
	/** « Notion » ou « Notion › Sous-notion » */
	label: string;
}
