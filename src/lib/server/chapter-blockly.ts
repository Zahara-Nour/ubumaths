/**
 * Exercices Blocs d'un chapitre — opérations serveur
 * ==================================================
 *
 * Un exercice Blocs se range dans un chapitre de « Mon cours » (ou un modèle de
 * chapitre) comme une fiche (`chapter_blockly_exercises`, chantier `mon-travail`,
 * PR 5). Publier l'OUVRE à la classe du chapitre : affectation à la classe, sans
 * date ni nombre d'essais, comme « L'ouvrir à la classe » du cahier de texte ; rien
 * n'arrive dans « Mon travail » (ADR 0053). Dépublier ne ferme rien (Q24) : pour
 * fermer, « Retirer » sur la page de l'exercice.
 *
 * Le prof ne range que SES exercices non archivés ; l'élève voit, dans un chapitre
 * visible, les exercices publiés qu'il peut ouvrir, avec « Réussi ».
 *
 * ⚠️ Tout passe par le client de la requête, donc SOUS RLS. La RLS échoue en
 * silence (docs/pratiques/rls-echecs-silencieux.md) : chaque écriture relit ses
 * lignes par `.select()`.
 *
 * @module server/chapter-blockly
 */

import { resolve } from '$app/paths';
import { createServerLogger } from '#lib/utils/logger.ts';
import { openBlocklyToClass } from './journal-homework-blockly';
import { ownerColumn, ownerInsert, toOwner, type ContentOwner } from './content-owner';
import { placementColumns, type SectionPlacement } from './chapters';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/**
 * Pourquoi une opération n'a pas abouti — c'est ce qui choisit le code HTTP :
 * `not_found` → 404 ; `duplicate` (déjà dans le chapitre) → 409 ; `archived` → 409 ;
 * `linked` (élément du modèle : il se masque) → 409 ; `db` → 500.
 */
export type ChapterBlocklyErrorKind = 'not_found' | 'duplicate' | 'archived' | 'linked' | 'db';

export class ChapterBlocklyError extends Error {
	readonly kind: ChapterBlocklyErrorKind;

	constructor(kind: ChapterBlocklyErrorKind, message: string) {
		super(message);
		this.name = 'ChapterBlocklyError';
		this.kind = kind;
	}
}

/** Un exercice du prof, tel que le sélecteur « Ajouter » le montre. */
export type AvailableBlocklyExercise = { id: string; title: string };

/** Une ligne du plan, côté prof (chapitre ou modèle). */
export interface TeacherChapterBlockly {
	id: string;
	blocklyExerciseId: string;
	title: string | null;
	/** Exercice archivé : il ne se publie plus (point 5). */
	archived: boolean;
	displayOrder: number;
	sectionId: string | null;
	sectionOrder: number;
	publishedAt: string | null;
	sourceId: string | null;
	hidden: boolean;
}

/** Un exercice du chapitre, côté élève. */
export interface StudentChapterBlockly {
	exerciseId: string;
	title: string;
	href: string;
	solved: boolean;
	sectionId: string | null;
	sectionOrder: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Plafond d'exercices proposés au rangement (même plafond que les fiches). */
const AVAILABLE_LIMIT = 100;

/** Message de l'échec d'ouverture à la publication (point 6). */
export const OPEN_ON_PUBLISH_ERROR = 'L’exercice n’a pas pu être ouvert à la classe.';

/** Exercice archivé : il ne se publie plus (point 5). */
export const ARCHIVED_ON_PUBLISH_ERROR = 'Cet exercice est archivé : il ne peut plus être publié.';

/** Ligne masquée (élément du modèle) : la démasquer d'abord. */
export const HIDDEN_ON_PUBLISH_ERROR = 'Cet élément est masqué : démasquez-le pour le publier.';

/** Publication refusée par la base après l'ouverture (rare) : message générique. */
export const PUBLISH_FAILED_ERROR = "Impossible de changer l'état de publication";

const logger = createServerLogger('server/chapter-blockly');

// ============================================================================
// FONCTIONS — PROF
// ============================================================================

/**
 * Les exercices du prof qu'il peut ranger : les siens, non archivés, par titre.
 * Une panne rend une erreur, jamais `[]` : « Aucun exercice à ajouter » mentirait.
 */
export async function listAvailableBlocklyExercises(
	supabase: Sb,
	teacherId: string
): Promise<{ data: AvailableBlocklyExercise[]; error: Error | null }> {
	const { data, error } = await supabase
		.from('blockly_exercises')
		.select('id, title')
		.eq('author_id', teacherId)
		.is('archived_at', null)
		.order('title')
		.limit(AVAILABLE_LIMIT);
	if (error) {
		logger.error('[listAvailableBlocklyExercises] Lecture impossible :', error);
		return { data: [], error: new Error(error.message) };
	}
	return { data: (data ?? []).map((e) => ({ id: e.id, title: e.title })), error: null };
}

/**
 * Range un exercice Blocs dans le chapitre ou le modèle. La ligne naît PRÉPARÉE
 * (`published_at` NULL) : rien n'est ouvert avant la publication.
 */
export async function linkBlocklyExercise(
	owner: ContentOwner | string,
	exerciseId: string,
	teacherId: string,
	supabase: Sb,
	placement?: SectionPlacement
): Promise<{ data: { id: string } | null; error: ChapterBlocklyError | null }> {
	const proprietaire = toOwner(owner);

	// La policy l'exige déjà (WITH CHECK) ; le vérifier ici rend un message lisible.
	const { data: exercice, error: exerciceError } = await supabase
		.from('blockly_exercises')
		.select('id, author_id, archived_at')
		.eq('id', exerciseId)
		.maybeSingle();
	if (exerciceError) {
		logger.error('[linkBlocklyExercise] Exercice illisible :', exerciceError);
		return { data: null, error: new ChapterBlocklyError('db', exerciceError.message) };
	}
	if (!exercice || exercice.author_id !== teacherId) {
		return { data: null, error: new ChapterBlocklyError('not_found', 'Exercice introuvable') };
	}
	if (exercice.archived_at !== null) {
		return {
			data: null,
			error: new ChapterBlocklyError('archived', 'Cet exercice est archivé.')
		};
	}

	const { data: dernier, error: ordreError } = await supabase
		.from('chapter_blockly_exercises')
		.select('display_order')
		.eq(ownerColumn(proprietaire), proprietaire.id)
		.order('display_order', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (ordreError) {
		logger.error('[linkBlocklyExercise] Rang suivant illisible :', ordreError);
		return { data: null, error: new ChapterBlocklyError('db', ordreError.message) };
	}

	const { data, error } = await supabase
		.from('chapter_blockly_exercises')
		.insert({
			...ownerInsert(proprietaire),
			blockly_exercise_id: exerciseId,
			display_order: (dernier?.display_order ?? -1) + 1,
			...placementColumns(placement)
		})
		.select('id');
	if (error) {
		if (error.code === '23505') {
			return {
				data: null,
				error: new ChapterBlocklyError('duplicate', 'Cet exercice est déjà dans le chapitre.')
			};
		}
		logger.error('[linkBlocklyExercise] Rangement impossible :', error);
		return { data: null, error: new ChapterBlocklyError('db', error.message) };
	}
	if (!data || data.length !== 1) {
		return { data: null, error: new ChapterBlocklyError('not_found', 'Rangement refusé') };
	}
	return { data: { id: data[0].id }, error: null };
}

/**
 * Retire l'exercice du chapitre ou du modèle. L'exercice, son affectation et les essais
 * restent. Une ligne de lien (élément du modèle) ne se retire pas : elle se masque.
 */
export async function unlinkBlocklyExercise(
	owner: ContentOwner | string,
	rowId: string,
	supabase: Sb
): Promise<{ error: ChapterBlocklyError | null }> {
	const proprietaire = toOwner(owner);
	const { data, error } = await supabase
		.from('chapter_blockly_exercises')
		.delete()
		.eq('id', rowId)
		.eq(ownerColumn(proprietaire), proprietaire.id)
		.is('source_id', null)
		.select('id');
	if (error) {
		logger.error('[unlinkBlocklyExercise] Suppression impossible :', error);
		return { error: new ChapterBlocklyError('db', error.message) };
	}
	if (data && data.length === 1) return { error: null };

	const { data: lien, error: lienError } = await supabase
		.from('chapter_blockly_exercises')
		.select('source_id')
		.eq('id', rowId)
		.maybeSingle();
	if (lienError) logger.error('[unlinkBlocklyExercise] Relecture impossible :', lienError);
	if (lien && lien.source_id !== null) {
		return { error: new ChapterBlocklyError('linked', 'Élément du modèle : masquez-le') };
	}
	return { error: new ChapterBlocklyError('not_found', 'Exercice introuvable dans ce chapitre') };
}

/**
 * Publier = ouvrir : donne l'exercice de cette ligne à la classe du chapitre, s'il ne
 * l'est pas déjà. Appelé AVANT d'écrire `published_at` : un échec ne publie rien.
 *
 * Refuse AVANT d'ouvrir, pour ne jamais laisser un exercice ouvert sans ligne publiée :
 * - exercice archivé (point 5) — `openBlocklyToClass` ne le voit pas quand une
 *   affectation existe déjà (revue R1) ;
 * - ligne masquée : la contrainte `masque_non_publie` refuserait `published_at`
 *   après coup (audit N1).
 *
 * L'erreur rendue est toujours une `ChapterBlocklyError` : son message se montre tel quel.
 */
export async function openChapterBlocklyRow(
	supabase: Sb,
	teacherId: string,
	rowId: string
): Promise<{ error: ChapterBlocklyError | null }> {
	const { data: ligne, error } = await supabase
		.from('chapter_blockly_exercises')
		.select(
			'blockly_exercise_id, hidden, chapter:class_chapters!inner(class_id), exercise:blockly_exercises(archived_at)'
		)
		.eq('id', rowId)
		.maybeSingle();
	if (error) {
		logger.error('[openChapterBlocklyRow] Ligne illisible :', error);
		return { error: new ChapterBlocklyError('db', OPEN_ON_PUBLISH_ERROR) };
	}
	if (!ligne) return { error: new ChapterBlocklyError('not_found', 'Contenu introuvable') };

	const chapitre = Array.isArray(ligne.chapter) ? ligne.chapter[0] : ligne.chapter;
	const exercice = Array.isArray(ligne.exercise) ? ligne.exercise[0] : ligne.exercise;
	if (!chapitre || !exercice) {
		return { error: new ChapterBlocklyError('not_found', 'Contenu introuvable') };
	}
	if (exercice.archived_at !== null) {
		return { error: new ChapterBlocklyError('archived', ARCHIVED_ON_PUBLISH_ERROR) };
	}
	if (ligne.hidden) {
		return { error: new ChapterBlocklyError('linked', HIDDEN_ON_PUBLISH_ERROR) };
	}

	const result = await openBlocklyToClass(
		supabase,
		teacherId,
		chapitre.class_id,
		ligne.blockly_exercise_id
	);
	if (result.ok) return { error: null };
	// Archivé entre-temps : le message dit pourquoi ; le reste se dit d'un mot (point 6).
	return {
		error:
			result.status === 409
				? new ChapterBlocklyError('archived', result.error)
				: new ChapterBlocklyError('db', OPEN_ON_PUBLISH_ERROR)
	};
}

/**
 * Les lignes Blocs d'un chapitre ou d'un modèle, avec le titre et l'état archivé de
 * l'exercice. Un exercice illisible (supprimé entre-temps) garde sa ligne, sans titre.
 */
export async function listTeacherChapterBlockly(
	owner: ContentOwner | string,
	supabase: Sb
): Promise<{ data: TeacherChapterBlockly[]; error: Error | null }> {
	const proprietaire = toOwner(owner);
	const { data, error } = await supabase
		.from('chapter_blockly_exercises')
		.select('*, exercise:blockly_exercises(title, archived_at)')
		.eq(ownerColumn(proprietaire), proprietaire.id)
		// Un élément retiré du modèle (encore publié dans un chapitre) ne s'y montre plus
		.is('retired_at', null)
		.order('display_order');
	if (error) {
		logger.error('[listTeacherChapterBlockly] Lecture impossible :', error);
		return { data: [], error: new Error(error.message) };
	}
	return {
		data: (data ?? []).map((r) => {
			const exercice = Array.isArray(r.exercise) ? r.exercise[0] : r.exercise;
			return {
				id: r.id,
				blocklyExerciseId: r.blockly_exercise_id,
				title: exercice?.title ?? null,
				archived: exercice?.archived_at != null,
				displayOrder: r.display_order,
				sectionId: r.section_id,
				sectionOrder: r.section_order,
				publishedAt: r.published_at,
				sourceId: r.source_id,
				hidden: r.hidden
			};
		}),
		error: null
	};
}

// ============================================================================
// FONCTIONS — ÉLÈVE
// ============================================================================

/**
 * Pour l'élève connecté : les exercices Blocs publiés de ce chapitre qu'il peut ouvrir,
 * avec « Réussi ». Un exercice qu'il ne peut plus lire (affectation retirée) n'apparaît pas.
 */
export async function listStudentChapterBlockly(
	supabase: Sb,
	chapterId: string,
	studentId: string
): Promise<{ data: StudentChapterBlockly[]; error: Error | null }> {
	const { data: lignes, error } = await supabase
		.from('chapter_blockly_exercises')
		.select('blockly_exercise_id, section_id, section_order')
		.eq('chapter_id', chapterId)
		.order('display_order');
	if (error) {
		logger.error('[listStudentChapterBlockly] Lignes illisibles :', error);
		return { data: [], error: new Error(error.message) };
	}
	if (!lignes || lignes.length === 0) return { data: [], error: null };

	const ids = [...new Set(lignes.map((l) => l.blockly_exercise_id))];
	const [exercices, reussis] = await Promise.all([
		supabase.from('blockly_exercises').select('id, title').in('id', ids),
		supabase
			.from('blockly_exercise_attempts')
			.select('exercise_id')
			.eq('student_id', studentId)
			.eq('is_correct', true)
			.in('exercise_id', ids)
	]);
	if (exercices.error) {
		logger.error('[listStudentChapterBlockly] Exercices illisibles :', exercices.error);
		return { data: [], error: new Error(exercices.error.message) };
	}
	// Essais illisibles : les cartes restent, sans « Réussi ».
	if (reussis.error) {
		logger.error('[listStudentChapterBlockly] Essais illisibles :', reussis.error);
	}

	const titres = new Map((exercices.data ?? []).map((e) => [e.id, e.title]));
	const faits = new Set((reussis.data ?? []).map((r) => r.exercise_id));
	const out: StudentChapterBlockly[] = [];
	for (const l of lignes) {
		const titre = titres.get(l.blockly_exercise_id);
		if (titre === undefined) continue;
		out.push({
			exerciseId: l.blockly_exercise_id,
			title: titre,
			href: resolve('/(public)/blocs/exercices/[id]', { id: l.blockly_exercise_id }),
			solved: faits.has(l.blockly_exercise_id),
			sectionId: l.section_id,
			sectionOrder: l.section_order
		});
	}
	return { data: out, error: null };
}
