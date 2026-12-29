/**
 * Publier et dépublier les contenus d'un chapitre.
 * ================================================
 *
 * `class_chapters.is_visible` ouvre le chapitre ; `published_at` décide, contenu
 * par contenu, de ce que l'élève y trouve. Le professeur prépare tout, puis
 * libère au rythme du cours.
 *
 * ⚠️ « Publier » a trois sens dans ce dépôt. Celui-ci — `published_at` — veut
 * dire « mis à disposition des élèves de cette classe, dans ce chapitre ». Les
 * deux autres sont `worksheets.status` (la fiche est terminée) et
 * `chapter_templates.status` (le modèle est diffusable).
 *
 * Le garde de visibilité vit dans la **policy**, pas ici : ce module ne fait
 * qu'écrire la date. Un appelant qui l'oublierait ne pourrait donc pas exposer
 * un contenu par erreur.
 *
 * @module server/chapters-publication
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { latestReadyWorksheetVersionId } from './worksheets/worksheet-version.ts';
import { mainWorksheetTrackId } from './worksheets/worksheet-track.ts';
import { openChapterBlocklyRow, HIDDEN_ON_PUBLISH_ERROR } from './chapter-blockly.ts';
import { openExerciseToClass } from './journal-homework-exercises.ts';
import {
	isUnreleasedAssessmentWorksheet,
	UnreleasedAssessmentError
} from './journal-assessments.ts';
import type { Database } from '#lib/types/database.ts';
import { chapterIdOf, type ChapterContentType } from '#lib/types/chapters.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/chapters-publication');

/**
 * Correspondance FERMÉE entre ce qu'un formulaire envoie et la table visée.
 *
 * Le type de contenu vient du client. Le passer à `supabase.from()` reviendrait
 * à lui laisser choisir la table à écrire : on cherche donc une clé dans cette
 * table de correspondance, et un type inconnu ne produit aucune requête.
 */
// `as const satisfies` et non `Record<…, string>` : le `satisfies` exige que les
// six types soient couverts (un septième ajouté au type casse ici), et le
// `as const` conserve les noms de tables comme types littéraux — sans quoi le
// client Supabase typé n'accepterait plus `from()`.
export const CHAPTER_CONTENT_TABLES = {
	document: 'chapter_documents',
	exercise: 'chapter_exercises',
	checklist: 'chapter_checklist_items',
	worksheet: 'chapter_worksheets',
	series: 'chapter_series',
	blockly: 'chapter_blockly_exercises'
} as const satisfies Record<ChapterContentType, string>;

/** Les types acceptés, pour construire le schéma Zod de l'appelant. */
export const CHAPTER_CONTENT_TYPES = Object.keys(CHAPTER_CONTENT_TABLES) as [
	ChapterContentType,
	...ChapterContentType[]
];

export type { ChapterContentType };

export interface SetContentPublicationInput {
	contentType: ChapterContentType;
	itemId: string;
	/** `true` met à disposition, `false` retire. */
	published: boolean;
	/** Auteur de l'affectation créée en distribuant une fiche ou en ouvrant un exercice (Blocs ou non). */
	teacherId: string;
}

export interface PublicationResult {
	itemId: string;
	chapterId: string;
	publishedAt: string | null;
}

/**
 * Un refus d'ouvrir l'exercice d'une ligne qu'on publie : son message se montre au prof
 * (jamais le message brut de Postgres).
 */
export class ChapterExerciseOpenError extends Error {
	constructor(message: string) {
		super(message);
		this.name = 'ChapterExerciseOpenError';
	}
}

/** L'ouverture à la classe a échoué : rien n'est publié (même message que les Blocs). */
const EXERCISE_OPEN_ON_PUBLISH_ERROR = 'L’exercice n’a pas pu être ouvert à la classe.';

/**
 * Ouvre à la classe du chapitre l'exercice d'une ligne qu'on publie (mon-travail PR 8, Q37).
 *
 * Ligne masquée → refus AVANT d'ouvrir (la publication échouerait après, exercice ouvert sans
 * être publié). Exercice public d'un autre : rien à ouvrir. Exercice privé d'un autre ou
 * illisible : refus.
 */
async function openChapterExerciseRow(
	supabase: SupabaseClient<Database>,
	teacherId: string,
	rowId: string
): Promise<{ error: Error | null }> {
	const { data: ligne, error } = await supabase
		.from('chapter_exercises')
		.select('exercise_id, hidden, chapter:class_chapters!inner(class_id)')
		.eq('id', rowId)
		.maybeSingle();
	if (error) {
		logger.error('[openChapterExerciseRow] Ligne illisible :', error);
		return { error: new ChapterExerciseOpenError(EXERCISE_OPEN_ON_PUBLISH_ERROR) };
	}
	if (!ligne) return { error: new Error('Contenu introuvable') };
	if (ligne.hidden) return { error: new ChapterExerciseOpenError(HIDDEN_ON_PUBLISH_ERROR) };

	const chapitre = Array.isArray(ligne.chapter) ? ligne.chapter[0] : ligne.chapter;
	if (!chapitre) return { error: new Error('Contenu introuvable') };

	const result = await openExerciseToClass(
		supabase,
		teacherId,
		chapitre.class_id,
		ligne.exercise_id
	);
	if (result.ok) return { error: null };
	// Exercice privé d'un autre, classe inactive : le motif ; une panne : un mot (revue PR 8)
	return {
		error: new ChapterExerciseOpenError(
			result.status === 404 ? result.error : EXERCISE_OPEN_ON_PUBLISH_ERROR
		)
	};
}

/**
 * Met un contenu de chapitre à disposition des élèves, ou l'en retire.
 *
 * @param input - Type de contenu, élément visé, et sens de l'opération
 * @param supabase - Client **aux droits du professeur** : c'est la policy qui
 *   vérifie que l'élément lui appartient, pas ce module
 */
export async function setContentPublication(
	input: SetContentPublicationInput,
	supabase: SupabaseClient<Database>
): Promise<{ data: PublicationResult | null; error: Error | null }> {
	const table = Object.prototype.hasOwnProperty.call(CHAPTER_CONTENT_TABLES, input.contentType)
		? CHAPTER_CONTENT_TABLES[input.contentType]
		: undefined;

	if (!table) {
		logger.error(`[setContentPublication] Type de contenu inconnu : ${input.contentType}`);
		return { data: null, error: new Error('Type de contenu inconnu') };
	}

	// Publier une fiche, c'est la DONNER.
	//
	// Tranché par David le 2026-09-13 : un clic, la fiche part à la classe du
	// chapitre, ouverte tout de suite, sans échéance ni consigne. La
	// distribution passe AVANT l'écriture de `published_at` — si elle échoue, la
	// fiche ne doit pas se retrouver marquée « publiée » alors que personne ne
	// l'a reçue.
	//
	// Dépublier, en revanche, ne touche pas à l'affectation : l'élève garde la
	// fiche dans « Mon travail », on n'interrompt pas un travail en cours.
	if (input.contentType === 'worksheet' && input.published) {
		const distribution = await ensureWorksheetDistributed(input.itemId, input.teacherId, supabase);
		if (distribution.error) {
			return { data: null, error: distribution.error };
		}
	}

	// Publier un exercice Blocs, c'est l'OUVRIR à la classe (ADR 0053 ; mon-travail
	// PR 5) : affectation à la classe sans date ni nombre d'essais, rien dans « Mon
	// travail ». Avant `published_at`, pour la même raison que la fiche. Dépublier
	// ne ferme rien (Q24).
	if (input.contentType === 'blockly' && input.published) {
		const ouverture = await openChapterBlocklyRow(supabase, input.teacherId, input.itemId);
		if (ouverture.error) {
			return { data: null, error: ouverture.error };
		}
	}

	// Publier un exercice, c'est l'OUVRIR à la classe (ADR 0053 ; mon-travail PR 8, Q37) :
	// affectation à la classe sans date, rien dans « Mon travail ». Avant `published_at`, pour
	// la même raison que la fiche. Dépublier ne ferme rien.
	if (input.contentType === 'exercise' && input.published) {
		const ouverture = await openChapterExerciseRow(supabase, input.teacherId, input.itemId);
		if (ouverture.error) {
			return { data: null, error: ouverture.error };
		}
	}

	// `now()` et non une date choisie : la policy compare `published_at <= now()`,
	// donc une date future ne publierait rien — et le professeur croirait avoir
	// publié. Programmer une publication est un autre geste, qui n'existe pas
	// encore.
	//
	// ⚠️ La date envoyée ici n'est qu'une intention : le trigger
	// `published_at_horloge_base` la remplace par le `now()` de la BASE. La
	// policy compare avec l'horloge de Postgres ; une date de Node en avance de
	// quelques dizaines de ms laissait le contenu invisible tant que durait
	// l'avance. La date renvoyée est donc celle relue en base.
	const publishedAt = input.published ? new Date().toISOString() : null;

	const { data, error } = await supabase
		.from(table)
		.update({ published_at: publishedAt })
		.eq('id', input.itemId)
		.select('id, chapter_id, published_at')
		.single();

	// PGRST116 = aucune ligne rendue. Ce n'est pas une panne : soit l'élément
	// n'existe plus, soit la policy ne le donne pas à ce professeur. Dans les
	// deux cas il n'a pas été publié, et il faut le dire.
	if (error?.code === 'PGRST116' || (!error && !data)) {
		return { data: null, error: new Error('Contenu introuvable') };
	}

	if (error) {
		logger.error('[setContentPublication] Écriture impossible :', error);
		// Une fiche déjà distribuée dont le chapitre n'a pas pu être mis à jour :
		// la classe l'a reçue, l'écran dira « Préparé ». Le dire, plutôt que de
		// laisser le professeur croire que rien n'est parti.
		if (input.contentType === 'worksheet' && input.published) {
			return {
				data: null,
				error: new Error(
					"La fiche a été distribuée à la classe, mais le chapitre n'a pas pu être mis à jour."
				)
			};
		}
		return { data: null, error: new Error(error.message) };
	}

	return {
		data: { itemId: data.id, chapterId: chapterIdOf(data), publishedAt: data.published_at ?? null },
		error: null
	};
}

/**
 * S'assure que la fiche d'un chapitre est bien distribuée à la classe de ce
 * chapitre — en créant l'affectation si elle manque.
 *
 * Idempotent : une classe qui a déjà une affectation active n'en reçoit pas une
 * seconde. Sans ce garde, republier une fiche empilerait les affectations, et
 * l'élève verrait la même fiche plusieurs fois dans « Mon travail ».
 */
/**
 * Parmi ces fiches, lesquelles sont réellement distribuées à cette classe ?
 *
 * ⚠️ **Une seule définition de « distribuée », et c'est le point.** Ce critère
 * doit rester identique à celui de `student_has_worksheet_access` : statut
 * actif, ouverture déjà échue, et un lien vers la classe. Deux endroits le
 * consultent — le garde d'idempotence ci-dessous et l'écran du professeur — et
 * s'ils divergeaient, le badge afficherait « visible par les élèves » pour une
 * fiche programmée pour lundi prochain.
 *
 * `available_from` était justement l'oubli : la colonne a pour défaut `now()`,
 * mais l'écran de distribution permet de la fixer dans le futur.
 *
 * Pas de `maybeSingle()` ici : rien n'interdit deux affectations actives de la
 * même fiche à la même classe, et `maybeSingle()` lève `PGRST116` dès la
 * deuxième ligne — ce qui rendait la fiche DÉFINITIVEMENT impubliable.
 */
export async function listDistributedWorksheetIds(
	worksheetIds: string[],
	classId: string,
	supabase: SupabaseClient<Database>
): Promise<{ data: Set<string> | null; error: Error | null }> {
	if (worksheetIds.length === 0) {
		return { data: new Set(), error: null };
	}

	const { data, error } = await supabase
		.from('worksheet_assignments')
		.select('worksheet_id, worksheet_assignment_classes!inner(class_id)')
		.in('worksheet_id', worksheetIds)
		.eq('status', 'active')
		.eq('worksheet_assignment_classes.class_id', classId)
		// `now` et non une date de Node : Postgres lit la valeur spéciale `now`
		// comme son propre `now()`, l'horloge de `student_has_worksheet_access`.
		// Une date de Node en retard ratait l'affectation tout juste créée (défaut
		// `now()` de la base) et le garde d'idempotence en distribuait une seconde.
		.or('available_from.is.null,available_from.lte.now');

	if (error) {
		logger.error('[listDistributedWorksheetIds] Affectations illisibles :', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: new Set((data ?? []).map((a) => a.worksheet_id)), error: null };
}

async function ensureWorksheetDistributed(
	chapterWorksheetId: string,
	teacherId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	// Quelle fiche, et à quelle classe ? Les deux viennent du rattachement,
	// jamais du client : c'est ce qui empêche de distribuer à une autre classe.
	const { data: lien, error: lienError } = await supabase
		.from('chapter_worksheets')
		.select('id, worksheet_id, chapter:class_chapters!inner(class_id)')
		.eq('id', chapterWorksheetId)
		.single();

	if (lienError || !lien) {
		logger.error('[ensureWorksheetDistributed] Rattachement illisible :', lienError);
		return { error: new Error('Fiche introuvable dans ce chapitre') };
	}

	// PostgREST type une jointure « vers un » en tableau quand il ne peut pas
	// prouver l'unicité ; à l'exécution c'est un objet. L'idiome du dépôt.
	const chapitre = Array.isArray(lien.chapter) ? lien.chapter[0] : lien.chapter;
	const classId = chapitre?.class_id;

	if (!classId) {
		return { error: new Error('Chapitre sans classe') };
	}

	const { error } = await distributeWorksheetToClass(
		lien.worksheet_id,
		classId,
		teacherId,
		supabase
	);
	return { error };
}

/**
 * Distribue une fiche à une classe, si elle ne l'est pas déjà : ce que fait la
 * publication dans un chapitre (ADR 0005), et « L'ouvrir à la classe » depuis le
 * cahier de texte (ADR 0053), sans chapitre. Dernière version prête,
 * déclinaison principale, sans groupe.
 *
 * Idempotent : une classe qui a déjà une affectation active (et ouverte) n'en
 * reçoit pas une seconde.
 *
 * `distributed` : la distribution vient d'être créée ; faux si la fiche l'était
 * déjà.
 */
export async function distributeWorksheetToClass(
	worksheetId: string,
	classId: string,
	teacherId: string,
	supabase: SupabaseClient<Database>
): Promise<{ distributed: boolean; error: Error | null }> {
	const { data: dejaDistribuees, error: lectureError } = await listDistributedWorksheetIds(
		[worksheetId],
		classId,
		supabase
	);

	if (lectureError) {
		return { distributed: false, error: lectureError };
	}

	if (dejaDistribuees!.has(worksheetId)) {
		return { distributed: false, error: null };
	}

	// Sujet d'un encadré Évaluation pas encore passé : distribué, ses élèves le liraient avant
	// l'évaluation (L188, L191). Toutes les voies passent ici : publication dans un chapitre,
	// « L'ouvrir à la classe », « Ajouter au cahier de texte ». Lecture en échec → refus.
	let unreleased: boolean;
	try {
		unreleased = await isUnreleasedAssessmentWorksheet(supabase, worksheetId);
	} catch {
		return { distributed: false, error: new Error('Distribution impossible') };
	}
	if (unreleased) {
		return { distributed: false, error: new UnreleasedAssessmentError() };
	}

	// Créée en BROUILLON d'abord, activée en dernier.
	//
	// Ce n'est pas un détail de style : la seule policy DELETE de
	// `worksheet_assignments` ne laisse supprimer que des brouillons. Une
	// affectation créée directement en `active` et dont le rattachement à la
	// classe échouerait serait donc **indélébile par l'API**, et le « ménage »
	// ci-dessous un no-op silencieux (un DELETE qui ne touche aucune ligne ne
	// renvoie pas d'erreur). En trois temps, le ménage fonctionne vraiment.
	//
	// Et tant qu'elle est en brouillon, elle n'atteint personne :
	// `student_has_worksheet_access` exige `status = 'active'`.
	// La version distribuée : la dernière prête au moment de publier (ADR 0050, Q7)
	const versionId = await latestReadyWorksheetVersionId(supabase, worksheetId);
	if (!versionId) {
		logger.error('[ensureWorksheetDistributed] Aucune version prête :', worksheetId);
		return { distributed: false, error: new Error('Distribution impossible') };
	}
	// La déclinaison distribuée : la principale (ADR 0050)
	const trackId = await mainWorksheetTrackId(supabase, worksheetId);
	if (!trackId) {
		logger.error('[ensureWorksheetDistributed] Déclinaison principale illisible :', worksheetId);
		return { distributed: false, error: new Error('Distribution impossible') };
	}

	const { data: affectation, error: affectationError } = await supabase
		.from('worksheet_assignments')
		.insert({
			worksheet_id: worksheetId,
			worksheet_version_id: versionId,
			worksheet_track_id: trackId,
			status: 'draft',
			created_by: teacherId
		})
		.select('id')
		.single();

	if (affectationError || !affectation) {
		logger.error('[ensureWorksheetDistributed] Affectation impossible :', affectationError);
		return { distributed: false, error: new Error('Distribution impossible') };
	}

	const { error: lienClasseError } = await supabase
		.from('worksheet_assignment_classes')
		.insert({ assignment_id: affectation.id, class_id: classId });

	if (lienClasseError) {
		logger.error(
			'[ensureWorksheetDistributed] Rattachement à la classe impossible :',
			lienClasseError
		);
		// Le brouillon, lui, est supprimable : la policy l'autorise.
		const { error: menageError } = await supabase
			.from('worksheet_assignments')
			.delete()
			.eq('id', affectation.id);
		if (menageError) {
			logger.error('[ensureWorksheetDistributed] Ménage impossible :', menageError);
		}
		return { distributed: false, error: new Error('Distribution impossible') };
	}

	// Activation en dernier : à cet instant seulement, et pas avant, la fiche
	// devient lisible par la classe.
	const { error: activationError } = await supabase
		.from('worksheet_assignments')
		.update({ status: 'active' })
		.eq('id', affectation.id);

	if (activationError) {
		logger.error('[ensureWorksheetDistributed] Activation impossible :', activationError.message);
		// Le brouillon est supprimé (son lien à la classe part avec lui) : un échec ne laisse
		// rien derrière lui (« Ajouter au cahier de texte », tout ou rien). `.select()` : un
		// refus RLS rendrait zéro ligne sans erreur.
		const { data: menage, error: menageError } = await supabase
			.from('worksheet_assignments')
			.delete()
			.eq('id', affectation.id)
			.select('id');
		if (menageError || (menage ?? []).length !== 1) {
			logger.error('[ensureWorksheetDistributed] Brouillon non supprimé :', affectation.id);
		}
		return { distributed: false, error: new Error('Distribution impossible') };
	}

	return { distributed: true, error: null };
}

/**
 * Masquer (ou démasquer) un élément du modèle dans UN chapitre (ADR 0029, Q4).
 *
 * Masqué, il disparaît du plan du professeur (« pas cette année ») et n'est
 * jamais publié : masquer force `published_at` à vide, la base refusant de toute
 * façon un élément masqué et publié. Démasquer ne republie rien.
 *
 * Seule une ligne de LIEN se masque : un élément propre au chapitre se supprime.
 * Le filtre `source_id` le garantit ; zéro ligne rendue = introuvable dans ce
 * chapitre, propre au chapitre, ou refusé par la RLS (`notFound`).
 */
export async function setLinkedElementHidden(
	input: { chapterId: string; contentType: ChapterContentType; itemId: string; hidden: boolean },
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null; notFound?: boolean; sectionHidden?: boolean }> {
	const table = Object.prototype.hasOwnProperty.call(CHAPTER_CONTENT_TABLES, input.contentType)
		? CHAPTER_CONTENT_TABLES[input.contentType]
		: undefined;

	if (!table) {
		return { error: new Error('Type de contenu inconnu'), notFound: true };
	}

	// Réafficher seul un élément d'une section masquée le rendrait publiable dans
	// une section que la classe a écartée : on réaffiche d'abord la section.
	if (!input.hidden) {
		const { data: element, error: lectureError } = await supabase
			.from(table)
			.select('section_id')
			.eq('id', input.itemId)
			.eq('chapter_id', input.chapterId)
			.maybeSingle();
		if (lectureError) {
			logger.error('[setLinkedElementHidden] Lecture impossible :', lectureError);
			return { error: new Error(lectureError.message) };
		}
		const sectionId = (element as { section_id: string | null } | null)?.section_id;
		if (sectionId) {
			const { data: section, error: sectionError } = await supabase
				.from('chapter_sections')
				.select('hidden')
				.eq('id', sectionId)
				.eq('chapter_id', input.chapterId)
				.maybeSingle();
			if (sectionError) {
				logger.error('[setLinkedElementHidden] Section illisible :', sectionError);
				return { error: new Error(sectionError.message) };
			}
			if (section?.hidden === true) {
				return {
					error: new Error('Section masquée : réaffichez la section d’abord'),
					sectionHidden: true
				};
			}
		}
	}

	const { data, error } = await supabase
		.from(table)
		.update(input.hidden ? { hidden: true, published_at: null } : { hidden: false })
		.eq('id', input.itemId)
		.eq('chapter_id', input.chapterId)
		.not('source_id', 'is', null)
		.select('id');

	if (error) {
		logger.error('[setLinkedElementHidden] Écriture impossible :', error);
		return { error: new Error(error.message) };
	}
	if (!data || data.length !== 1) {
		return { error: new Error('Élément du modèle introuvable dans ce chapitre'), notFound: true };
	}

	return { error: null };
}

/**
 * Masquer (ou réafficher) une SECTION dans un chapitre — du modèle ou propre à
 * la classe (décision du 2026-10-14). La base fait le reste
 * (`section_masquee_propage`) : masquer masque ET dépublie tout ce que la
 * section contient ; réafficher fait revenir ce contenu, non publié.
 *
 * Le filtre `chapter_id` borne l'écriture au chapitre de l'adresse. Zéro ligne
 * rendue = section introuvable dans ce chapitre ou refusée par la RLS
 * (`notFound`) : jamais un succès silencieux.
 */
export async function setChapterSectionHidden(
	input: { chapterId: string; sectionId: string; hidden: boolean },
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null; notFound?: boolean }> {
	const { data, error } = await supabase
		.from('chapter_sections')
		.update({ hidden: input.hidden })
		.eq('id', input.sectionId)
		.eq('chapter_id', input.chapterId)
		.select('id');

	if (error) {
		logger.error('[setChapterSectionHidden] Écriture impossible :', error);
		return { error: new Error(error.message) };
	}
	if (!data || data.length !== 1) {
		return { error: new Error('Section introuvable dans ce chapitre'), notFound: true };
	}

	return { error: null };
}
