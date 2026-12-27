/**
 * Nom de la classe neuve d'un élève de cours particulier (chantier `parcours-inscription`, S5) :
 * prénom et niveau (« Jade 4e »), que l'admin peut changer. Un repère pour lui, à la place de
 * l'identifiant de connexion (qu'un futur camarade lirait) et du nom de famille (pas demandé).
 */
import type { GradeCode } from '#lib/types/grades.ts';
import { formatGradeShort } from '#lib/utils/grades.ts';

/** Même borne que la contrainte `private_lesson_invitations_class_name`. */
export const CLASS_NAME_MAX = 80;

/** « jade », 4e → « Jade 4e » ; niveau pas encore choisi → « Jade ». Prénom vide → vide. */
export function defaultClassName(firstname: string, grade: GradeCode | null): string {
	const name = firstname.trim();
	if (name === '') return '';
	const capitalized = name.charAt(0).toUpperCase() + name.slice(1);
	return grade ? `${capitalized} ${formatGradeShort(grade)}` : capitalized;
}
