/**
 * Retours qui dépendent de la page d'origine
 *
 * Règle du bouton retour (docs/pratiques/composants-ui.md § BackLink) : le retour
 * mène à la page parente, lue dans l'adresse. Une page qui a deux parents possibles
 * le dit dans son adresse, par `?depuis=`. La valeur vient de l'URL : seule une
 * origine connue est retenue, sinon la page parente par défaut.
 */
import { lore } from '#lib/config/lore.ts';
import { exerciseAnchorHash } from '#lib/worksheets/exercise-anchor.ts';
import type { ReadonlyURLSearchParams } from '$app/state';

export const FROM_PARAM = 'depuis';

export type ReturnLink = { href: string; label: string };

const UUID_PATTERN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

// ============================================================================
// JOURNAL D'UN ÉLÈVE (prof) — ouvert depuis les classes, l'accueil ou le suivi
// ============================================================================

export function studentJournalHref(studentId: string, from?: 'accueil' | 'suivi'): string {
	const href = `/dashboard/teacher/students/${studentId}/journal`;
	return from ? `${href}?${FROM_PARAM}=${from}` : href;
}

/**
 * Suivi d'un élève (prof) : ouvert depuis la liste des classes, ou depuis
 * l'analytique d'une classe (grille A) : il y revient alors.
 */
export function studentFollowUpHref(studentId: string, fromClassId?: string): string {
	const href = `/dashboard/teacher/students/${studentId}`;
	if (!fromClassId) return href;
	return `${href}?${FROM_PARAM}=analytique&${CLASS_PARAM}=${encodeURIComponent(fromClassId)}`;
}

export function studentJournalReturn(
	studentId: string,
	searchParams: ReadonlyURLSearchParams
): ReturnLink {
	const from = searchParams.get(FROM_PARAM);
	if (from === 'accueil') {
		return { href: '/dashboard', label: "Retour à l'accueil" };
	}
	if (from === 'suivi') {
		return { href: studentFollowUpHref(studentId), label: 'Retour au suivi' };
	}
	return { href: '/dashboard/teacher/classes', label: `Retour aux ${lore.entities.class}s` };
}

// ============================================================================
// NOTION DU PROGRAMME (élève) — ouverte depuis « Ma progression » ou depuis le
// deck « Programme »
// ============================================================================

export function notionHref(notionId: string, from?: 'programme'): string {
	const href = `/dashboard/student/notions/${notionId}`;
	return from ? `${href}?${FROM_PARAM}=${from}` : href;
}

export function notionReturn(searchParams: ReadonlyURLSearchParams): ReturnLink {
	if (searchParams.get(FROM_PARAM) === 'programme') {
		return { href: '/dashboard/revisions/decks/programme', label: 'Retour au Programme' };
	}
	return {
		href: '/dashboard/student/progression?onglet=objectifs',
		label: 'Retour à ma progression'
	};
}

// ============================================================================
// EXERCICE HORS FICHE (élève) — ouvert depuis « Mon travail » ou depuis un
// chapitre de cours
// ============================================================================

const CHAPTER_PARAM = 'chapitre';
const STUDENT_CHAPTER_FROM = 'cours';

export function studentExerciseHref(exerciseId: string, fromChapterId?: string): string {
	const href = `/dashboard/student/exercises/${exerciseId}`;
	if (!fromChapterId) return href;
	return `${href}?${FROM_PARAM}=${STUDENT_CHAPTER_FROM}&${CHAPTER_PARAM}=${encodeURIComponent(fromChapterId)}`;
}

export function studentExerciseReturnHref(searchParams: ReadonlyURLSearchParams): string {
	return studentChapterOf(searchParams) ?? '/dashboard/student/work';
}

/** Le chapitre de l'élève d'où il vient (`?depuis=cours&chapitre=<uuid>`), `null` sinon. */
function studentChapterOf(searchParams: ReadonlyURLSearchParams): string | null {
	const chapterId = searchParams.get(CHAPTER_PARAM);
	if (searchParams.get(FROM_PARAM) !== STUDENT_CHAPTER_FROM) return null;
	if (!chapterId || !UUID_PATTERN.test(chapterId)) return null;
	return `/dashboard/student/cours/${chapterId}`;
}

/** Objectif lancé par l'élève depuis son chapitre : « Quitter » y ramène. */
export function fromStudentChapter(launchHref: string, chapterId: string): string {
	return withParams(launchHref, {
		[FROM_PARAM]: STUDENT_CHAPTER_FROM,
		[CHAPTER_PARAM]: chapterId
	});
}

// ============================================================================
// SESSION DE RÉVISION — lancée depuis la page du deck, le Programme ou un chapitre,
// en flash-cards ou en saisie
// ============================================================================

/**
 * Façon de répondre en séance de révision (chantiers `revision-saisie`,
 * `revision-qcm`) : flash-cards (l'élève se note), saisie (« Valider »
 * corrige) ou QCM (la question en QCM quand elle le peut, sinon en saisie).
 */
export type ReviewAnswerMode = 'flash' | 'typing' | 'choice';

const REVIEW_MODE_PARAM = 'mode';
/** Valeurs reconnues dans l'adresse ; toute autre donne les flash-cards */
const REVIEW_MODE_VALUES: Record<Exclude<ReviewAnswerMode, 'flash'>, string> = {
	typing: 'saisie',
	choice: 'qcm'
};

/** Mode de la séance lu dans l'adresse */
export function reviewModeOf(searchParams: ReadonlyURLSearchParams): ReviewAnswerMode {
	const value = searchParams.get(REVIEW_MODE_PARAM);
	if (value === REVIEW_MODE_VALUES.typing) return 'typing';
	if (value === REVIEW_MODE_VALUES.choice) return 'choice';
	return 'flash';
}

function setReviewMode(query: URLSearchParams, mode: ReviewAnswerMode | undefined) {
	if (mode && mode !== 'flash') query.set(REVIEW_MODE_PARAM, REVIEW_MODE_VALUES[mode]);
}

export function studySessionHref(
	deckId: string,
	options: { states?: string; from?: 'programme'; mode?: ReviewAnswerMode } = {}
): string {
	const query = new URLSearchParams();
	if (options.states) query.set('states', options.states);
	if (options.from) query.set(FROM_PARAM, options.from);
	setReviewMode(query, options.mode);
	const search = query.toString();
	return `/dashboard/revisions/decks/${deckId}/study${search ? `?${search}` : ''}`;
}

/** Séance de révision du paquet calculé d'un chapitre */
export function chapterRevisionHref(chapterId: string, mode: ReviewAnswerMode): string {
	const query = new URLSearchParams();
	setReviewMode(query, mode);
	const search = query.toString();
	return `/dashboard/revisions/chapitres/${chapterId}${search ? `?${search}` : ''}`;
}

export function studySessionReturnHref(
	deckId: string,
	searchParams: ReadonlyURLSearchParams
): string {
	return searchParams.get(FROM_PARAM) === 'programme'
		? '/dashboard/revisions/decks/programme'
		: `/dashboard/revisions/decks/${deckId}`;
}

// ============================================================================
// APERÇU « VUE ÉLÈVE » D'UNE AFFECTATION — ouvert depuis la fiche ou depuis un
// signalement (D6) : il revient alors à la page du signalement
// ============================================================================

const REPORT_PARAM = 'signalement';

function assignmentBase(worksheetId: string, assignmentId: string): string {
	return `/dashboard/teacher/contenu/worksheets/${worksheetId}/assignments/${assignmentId}`;
}

export function assignmentPreviewHref(
	worksheetId: string,
	assignmentId: string,
	options: { studentId?: string; reportId?: string; worksheetExerciseId?: string } = {}
): string {
	const query = new URLSearchParams();
	if (options.studentId) query.set('studentId', options.studentId);
	if (options.reportId) {
		query.set(FROM_PARAM, REPORT_PARAM);
		query.set(REPORT_PARAM, options.reportId);
	}
	const search = query.toString();
	const hash = options.worksheetExerciseId ? exerciseAnchorHash(options.worksheetExerciseId) : '';
	return `${assignmentBase(worksheetId, assignmentId)}/preview${search ? `?${search}` : ''}${hash}`;
}

const PREVIEW_PARAM = 'apercu';

/**
 * Les copies par élève d'une affectation, nom pré-imprimé (ADR 0030, lot 5).
 * Deux parents : la fiche, ou l'aperçu de l'affectation (`fromPreview`).
 */
export function assignmentCopiesHref(
	worksheetId: string,
	assignmentId: string,
	options: { fromPreview?: boolean } = {}
): string {
	const search = options.fromPreview ? `?${FROM_PARAM}=${PREVIEW_PARAM}` : '';
	return `${assignmentBase(worksheetId, assignmentId)}/copies${search}`;
}

/** Retour des copies par élève : l'aperçu si on en vient, sinon la fiche */
export function assignmentCopiesReturn(
	worksheetId: string,
	assignmentId: string,
	searchParams: ReadonlyURLSearchParams
): ReturnLink {
	if (searchParams.get(FROM_PARAM) === PREVIEW_PARAM) {
		return {
			href: `${assignmentBase(worksheetId, assignmentId)}/preview`,
			label: 'Retour à l’aperçu'
		};
	}
	return {
		href: `/dashboard/teacher/contenu/worksheets/${worksheetId}`,
		label: 'Retour à la fiche'
	};
}

export function assignmentPreviewReturn(
	worksheetId: string,
	assignmentId: string,
	searchParams: ReadonlyURLSearchParams
): ReturnLink {
	const reportId = searchParams.get(REPORT_PARAM);
	if (searchParams.get(FROM_PARAM) === REPORT_PARAM && reportId && UUID_PATTERN.test(reportId)) {
		return {
			href: `${assignmentBase(worksheetId, assignmentId)}/reports/${reportId}`,
			label: 'Retour au signalement'
		};
	}
	return {
		href: `/dashboard/teacher/contenu/worksheets/${worksheetId}`,
		label: 'Retour à la fiche'
	};
}

// ============================================================================
// « QUITTER » UN TEST D'AUTOMATISMES
// ============================================================================

/** Origine d'un entraînement lancé par la page de travail libre (`?depuis=travail-libre`) */
export const FROM_FREE_PRACTICE = 'travail-libre';

export const CART_RETURN: ReturnLink = { href: '/automaths/panier', label: 'Retour à ma série' };
const FREE_PRACTICE_RETURN: ReturnLink = { href: '/automaths', label: 'Choisir un autre thème' };

/** Origine d'une série lancée par la page « Mes séries » du prof (`?depuis=series`) */
export const FROM_SERIES = 'series';
const SERIES_RETURN: ReturnLink = {
	href: '/dashboard/teacher/series',
	label: 'Retour à mes séries'
};

/** Origine des « Automatismes du jour » de « Mon travail » (`?depuis=mon-travail`, chantier `aujourd-hui`) */
export const FROM_STUDENT_WORK = 'mon-travail';
const STUDENT_WORK_RETURN: ReturnLink = {
	href: '/dashboard/student/work',
	label: 'Retour à Mon travail'
};

/** Série donnée par le prof à cet élève : son identifiant de don (`?don=<uuid>`, chantier `donner-serie`) */
export const SERIES_ASSIGNMENT_PARAM = 'don';

/** Le don lu dans l'adresse d'un entraînement ; `null` s'il manque ou n'est pas un uuid. */
export function seriesAssignmentOf(searchParams: ReadonlyURLSearchParams): string | null {
	const value = searchParams.get(SERIES_ASSIGNMENT_PARAM);
	return value && UUID_PATTERN.test(value) ? value : null;
}

/**
 * Retour d'un entraînement : la page de travail libre s'il en vient (chantier
 * `travail-libre`), « Mes séries » si le prof l'y a lancée (chantier
 * `series-tuiles`), l'aperçu ou la page d'un modèle de chapitre, ou le chapitre
 * d'une classe, si le prof l'y teste (chantier `tester-series`), le chapitre de
 * l'élève pour un objectif (chantier `objectifs-chapitre`), « Mon travail » pour les automatismes du jour (chantier
 * `aujourd-hui`), le panier sinon (série composée dans le catalogue).
 */
export function practiceReturn(searchParams: ReadonlyURLSearchParams): ReturnLink {
	const from = searchParams.get(FROM_PARAM);
	const chapterReturn =
		templatePreviewReturn(searchParams) ??
		templateEditorReturn(searchParams) ??
		classChapterReturn(searchParams);
	if (chapterReturn) return chapterReturn;
	const studentChapter = studentChapterOf(searchParams);
	if (studentChapter) return { href: studentChapter, label: 'Retour au chapitre' };
	if (from === FROM_FREE_PRACTICE) return FREE_PRACTICE_RETURN;
	if (from === FROM_SERIES) return SERIES_RETURN;
	if (from === FROM_STUDENT_WORK) return STUDENT_WORK_RETURN;
	return CART_RETURN;
}

/**
 * Un contrôle ramène à « Mes contrôles », un entraînement à sa page d'origine
 * (`practiceHref`, le panier par défaut).
 *
 * En contrôle, partir garde la tentative ouverte : à la reprise, mêmes questions
 * mais réponses à retaper, et le chrono d'une course a continué de tourner.
 * D'où une confirmation, qui ne parle du temps que s'il y en a un — et seulement
 * quand une tentative est ouverte : l'aperçu du prof n'en a pas.
 */
export function automathsQuitLink(options: {
	inEvaluation: boolean;
	attemptOpen: boolean;
	timed: boolean;
	practiceHref?: string;
}): {
	href: string;
	confirmLeave: string | undefined;
} {
	if (!options.inEvaluation) {
		return { href: options.practiceHref ?? CART_RETURN.href, confirmLeave: undefined };
	}
	if (!options.attemptOpen)
		return { href: '/dashboard/student/assessments', confirmLeave: undefined };
	const consequence = options.timed
		? 'Tes réponses tapées seront perdues et le temps continue de courir.'
		: 'Tes réponses tapées seront perdues.';
	return {
		href: '/dashboard/student/assessments',
		confirmLeave: `${consequence} Quitter quand même ?`
	};
}

// ============================================================================
// SUIVI D'UN ÉLÈVE (prof) — ouvert depuis les classes ou depuis l'analytique
// d'une classe ; RÉSULTATS D'UN CONTRÔLE — ouverts depuis la liste des
// contrôles ou depuis le suivi d'un élève
// ============================================================================

const CLASS_PARAM = 'classe';
const STUDENT_PARAM = 'eleve';

export function studentFollowUpReturn(searchParams: ReadonlyURLSearchParams): ReturnLink {
	const classId = searchParams.get(CLASS_PARAM);
	if (searchParams.get(FROM_PARAM) === 'analytique' && classId && UUID_PATTERN.test(classId)) {
		return {
			href: `/dashboard/teacher/classes/${classId}/analytics`,
			label: "Retour à l'analytique"
		};
	}
	return { href: '/dashboard/teacher/classes', label: `Retour aux ${lore.entities.class}s` };
}

export function evaluationResultsHref(evaluationId: string, fromStudentId?: string): string {
	const href = `/dashboard/teacher/assessments/${evaluationId}/results`;
	if (!fromStudentId) return href;
	return `${href}?${FROM_PARAM}=suivi&${STUDENT_PARAM}=${encodeURIComponent(fromStudentId)}`;
}

export function evaluationResultsReturn(searchParams: ReadonlyURLSearchParams): ReturnLink {
	const studentId = searchParams.get(STUDENT_PARAM);
	if (searchParams.get(FROM_PARAM) === 'suivi' && studentId && UUID_PATTERN.test(studentId)) {
		return { href: studentFollowUpHref(studentId), label: 'Retour au suivi' };
	}
	return { href: '/dashboard/teacher/assessments', label: 'Retour aux contrôles' };
}

// ============================================================================
// APERÇU D'UN MODÈLE DE CHAPITRE (prof) — « Voir comme un élève ». Exercices et
// fiches s'ouvrent dans des pages de l'aperçu ; une série et un exercice Blocs
// ouvrent la page commune, qui revient par `?depuis=apercu-modele&modele=<uuid>`.
// ============================================================================

const TEMPLATE_PREVIEW_FROM = 'apercu-modele';
const TEMPLATE_PARAM = 'modele';

export function templatePreviewHref(templateId: string): string {
	return `/dashboard/teacher/contenu/templates/${templateId}/apercu`;
}

/** Un exercice de l'aperçu : le même écran que la page élève */
export function templatePreviewExerciseHref(templateId: string, exerciseId: string): string {
	return `${templatePreviewHref(templateId)}/exercice/${exerciseId}`;
}

/** Une fiche de l'aperçu : la même page que chez l'élève */
export function templatePreviewWorksheetHref(templateId: string, worksheetId: string): string {
	return `${templatePreviewHref(templateId)}/fiche/${worksheetId}`;
}

/** Ajoute à la page d'une ressource de quoi revenir à l'aperçu du modèle. */
export function fromTemplatePreview(pageHref: string, templateId: string): string {
	return withParams(pageHref, {
		[FROM_PARAM]: TEMPLATE_PREVIEW_FROM,
		[TEMPLATE_PARAM]: templateId
	});
}

/** Ajoute des paramètres à une adresse qui en porte peut-être déjà (lien de série). */
function withParams(href: string, params: Record<string, string>): string {
	return `${href}${href.includes('?') ? '&' : '?'}${new URLSearchParams(params).toString()}`;
}

/**
 * Retour à l'aperçu si la page est ouverte depuis lui, `null` sinon (la page
 * garde alors son retour habituel). Le modèle vient de l'URL : un UUID, jamais
 * une adresse libre.
 */
export function templatePreviewReturn(
	searchParams: ReadonlyURLSearchParams | URLSearchParams
): ReturnLink | null {
	const templateId = searchParams.get(TEMPLATE_PARAM);
	if (
		searchParams.get(FROM_PARAM) === TEMPLATE_PREVIEW_FROM &&
		templateId &&
		UUID_PATTERN.test(templateId)
	) {
		return { href: templatePreviewHref(templateId), label: 'Retour à l’aperçu' };
	}
	return null;
}

// ============================================================================
// SÉRIE TESTÉE PAR LE PROF — depuis la page d'un modèle de chapitre ou depuis le
// chapitre d'une classe (bouton « Tester », chantier `tester-series`)
// ============================================================================

const TEMPLATE_EDITOR_FROM = 'modele-chapitre';
const CLASS_CHAPTER_FROM = 'chapitre-classe';

/** Série lancée depuis la page du modèle : « Quitter » y ramène. */
export function fromTemplateEditor(launchHref: string, templateId: string): string {
	return withParams(launchHref, {
		[FROM_PARAM]: TEMPLATE_EDITOR_FROM,
		[TEMPLATE_PARAM]: templateId
	});
}

function templateEditorReturn(searchParams: ReadonlyURLSearchParams): ReturnLink | null {
	const templateId = searchParams.get(TEMPLATE_PARAM);
	if (searchParams.get(FROM_PARAM) !== TEMPLATE_EDITOR_FROM) return null;
	if (!templateId || !UUID_PATTERN.test(templateId)) return null;
	return {
		href: `/dashboard/teacher/contenu/templates/${templateId}`,
		label: 'Retour au modèle'
	};
}

/** Série lancée par le prof depuis le chapitre d'une classe : « Quitter » y ramène. */
export function fromClassChapter(launchHref: string, classId: string, chapterId: string): string {
	return withParams(launchHref, {
		[FROM_PARAM]: CLASS_CHAPTER_FROM,
		[CLASS_PARAM]: classId,
		[CHAPTER_PARAM]: chapterId
	});
}

function classChapterReturn(searchParams: ReadonlyURLSearchParams): ReturnLink | null {
	const classId = searchParams.get(CLASS_PARAM);
	const chapterId = searchParams.get(CHAPTER_PARAM);
	if (searchParams.get(FROM_PARAM) !== CLASS_CHAPTER_FROM) return null;
	if (!classId || !UUID_PATTERN.test(classId)) return null;
	if (!chapterId || !UUID_PATTERN.test(chapterId)) return null;
	return { href: `/dashboard/teacher/cours/${classId}/${chapterId}`, label: 'Retour au chapitre' };
}
