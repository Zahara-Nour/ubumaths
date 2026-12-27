/**
 * Trace d'une révision SRS dans `skill_attempts`
 * ==============================================
 *
 * Une révision d'un modèle (Programme, paquet calculé d'un chapitre) laisse la
 * même trace : lieu `review`, origine « corrigé » (`auto`) si l'application a
 * corrigé la réponse (séance en saisie ou en QCM ; David, 2026-12-27), sinon
 * « déclaré » (`student_self` : flash-cards, cartes de cours), note FSRS conservée, réussite = note ≥ 2. Depuis les deux boutons « Pas réussi /
 * Réussi » (ADR 0038, chantier `formes-de-serie`), la note vaut 1 (Again) ou
 * 3 (Good) ; `srs` n'est plus écrit, les anciennes traces `srs` se lisent
 * « déclaré ». Le trigger de `skill_attempts` recalcule ensuite le suivi
 * des points du programme liés au modèle (ADR 0060 : les traces auto-évaluées
 * alimentent le référentiel ; Q169 a pour le chapitre).
 *
 * Coup de pouce ouvert (idée 5 du chantier `idees-format`) : la note reçue est
 * déjà ramenée à « Difficile » par l'appelant (`helpedGrade`) ; la trace dit
 * « avec indice » (`with_help`). Question répondue en QCM (chantier `revision-qcm`) :
 * note ramenée de même, trace « répondu en QCM » (`answered_as_choice`).
 *
 * Toutes les traces sont gardées, et chaque réponse replanifie la question (ADR 0060).
 *
 * Non bloquant : la révision FSRS est déjà enregistrée ; l'échec est tracé et
 * rendu à l'appelant (le Programme n'ajoute alors pas la carte à son paquet).
 * Un INSERT refusé par la RLS lève une erreur (42501), il ne rend pas zéro ligne.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { Grade } from '#lib/srs/types.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/srs/srs-attempt');

// Types
export interface ReviewAttemptOptions {
	/** Coup de pouce ouvert */
	withHelp?: boolean;
	answeredAsChoice?: boolean;
	/** Réponse corrigée par l'application, et non jugée par l'élève */
	corrected?: boolean;
}

// Functions
/** Insère la trace ; `false` si l'écriture a échoué (déjà tracé). */
export async function recordSrsReviewAttempt(
	supabase: SupabaseClient<Database>,
	studentId: string,
	templateId: string,
	grade: Grade,
	{ withHelp = false, answeredAsChoice = false, corrected = false }: ReviewAttemptOptions = {}
): Promise<boolean> {
	const { error } = await supabase.from('skill_attempts').insert({
		student_id: studentId,
		template_id: templateId,
		success: grade >= 2,
		grade,
		source: corrected ? 'auto' : 'student_self',
		place: 'review',
		with_help: withHelp,
		answered_as_choice: answeredAsChoice
	});
	if (error) {
		logger.error('[srs] skill_attempts INSERT failed:', error);
		return false;
	}
	return true;
}
