/**
 * Ce que vise une distribution de fiche (ADR 0054, points 4 et 5)
 * ================================================================
 *
 * Une distribution vise UNE classe, ou des élèves choisis, jamais les deux. Le formulaire coche
 * plusieurs classes : la route crée une distribution par classe. La base refuse le reste
 * (migration `20261211111719_distribution_une_classe_ou_des_eleves.sql`) : index unique sur la
 * classe (23505), déclencheur DG001 pour une classe plus des élèves.
 *
 * @module server/worksheets/assignment-target
 */

/** Code levé par la base quand une distribution mêlerait une classe et des élèves choisis */
export const CLASS_OR_STUDENTS_CODE = 'DG001';

/** Nom de l'index unique « une classe par distribution » */
const ONE_CLASS_INDEX = 'worksheet_assignment_classes_une_classe';

export const CLASS_OR_STUDENTS_MESSAGE =
	'Une distribution vise une classe ou des élèves choisis, pas les deux';

export const ONE_CLASS_MESSAGE = 'Une distribution vise une seule classe';

export const CLASS_ASSIGNMENT_STUDENTS_MESSAGE =
	'Cette distribution vise une classe : on n’y ajoute pas d’élèves';

interface DbError {
	code?: string;
	message?: string;
}

/** L'écriture a-t-elle été refusée parce qu'elle mêlait une classe et des élèves ? */
export function isClassOrStudentsViolation(err: DbError | null | undefined): boolean {
	return err?.code === CLASS_OR_STUDENTS_CODE;
}

/** L'écriture a-t-elle été refusée parce qu'elle donnait une seconde classe à la distribution ? */
export function isOneClassViolation(err: DbError | null | undefined): boolean {
	return err?.code === '23505' && (err.message ?? '').includes(ONE_CLASS_INDEX);
}

/** Les destinataires demandés sont-ils valides : une classe au plus, et pas de classe avec des élèves ? */
export function targetError(
	classIds: readonly string[],
	studentIds: readonly string[]
): string | null {
	if (classIds.length > 1) return ONE_CLASS_MESSAGE;
	if (classIds.length > 0 && studentIds.length > 0) return CLASS_OR_STUDENTS_MESSAGE;
	return null;
}
