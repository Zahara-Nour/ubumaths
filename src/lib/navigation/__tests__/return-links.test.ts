import { describe, expect, it } from 'vitest';
import {
	assignmentPreviewHref,
	assignmentPreviewReturn,
	automathsQuitLink,
	practiceReturn,
	fromStudentChapter,
	notionHref,
	notionReturn,
	studentFollowUpHref,
	studentFollowUpReturn,
	evaluationResultsHref,
	evaluationResultsReturn,
	studentExerciseHref,
	studentExerciseReturnHref,
	studentJournalHref,
	studentJournalReturn,
	studySessionHref,
	studySessionReturnHref,
	chapterRevisionHref,
	reviewModeOf,
	templatePreviewHref,
	templatePreviewReturn,
	fromTemplatePreview,
	fromTemplateEditor,
	fromClassChapter,
	CART_RETURN
} from '../return-links';

const params = (query: string) => new URLSearchParams(query);

describe('notion du programme (élève)', () => {
	it('ouverte depuis « Ma progression » : retour à la progression', () => {
		expect(notionHref('n1')).toBe('/dashboard/student/notions/n1');
		expect(notionReturn(params(''))).toEqual({
			href: '/dashboard/student/progression?onglet=objectifs',
			label: 'Retour à ma progression'
		});
	});

	it('ouverte depuis le deck « Programme » : retour au deck', () => {
		expect(notionHref('n1', 'programme')).toBe('/dashboard/student/notions/n1?depuis=programme');
		expect(notionReturn(params('depuis=programme'))).toEqual({
			href: '/dashboard/revisions/decks/programme',
			label: 'Retour au Programme'
		});
	});

	it('origine inconnue : retour à la progression', () => {
		expect(notionReturn(params('depuis=https://exemple.com')).href).toBe(
			'/dashboard/student/progression?onglet=objectifs'
		);
	});
});

describe('journal d’un élève (prof)', () => {
	it('ouvert depuis les classes : retour aux classes', () => {
		expect(studentJournalHref('s1')).toBe('/dashboard/teacher/students/s1/journal');
		expect(studentJournalReturn('s1', params(''))).toEqual({
			href: '/dashboard/teacher/classes',
			label: 'Retour aux Bataillons'
		});
	});

	it('ouvert depuis l’accueil : retour à l’accueil', () => {
		expect(studentJournalHref('s1', 'accueil')).toBe(
			'/dashboard/teacher/students/s1/journal?depuis=accueil'
		);
		expect(studentJournalReturn('s1', params('depuis=accueil'))).toEqual({
			href: '/dashboard',
			label: "Retour à l'accueil"
		});
	});

	it('origine inconnue (adresse bricolée) : retour aux classes', () => {
		expect(studentJournalReturn('s1', params('depuis=https://exemple.com')).href).toBe(
			'/dashboard/teacher/classes'
		);
	});

	it('ouvert depuis le suivi : retour au suivi de cet élève', () => {
		expect(studentJournalHref('s1', 'suivi')).toBe(
			'/dashboard/teacher/students/s1/journal?depuis=suivi'
		);
		expect(studentJournalReturn('s1', params('depuis=suivi'))).toEqual({
			href: '/dashboard/teacher/students/s1',
			label: 'Retour au suivi'
		});
	});

	it('le suivi d’un élève a sa propre adresse', () => {
		expect(studentFollowUpHref('s1')).toBe('/dashboard/teacher/students/s1');
	});
});

describe('suivi d’un élève (prof)', () => {
	const CLASS_ID = '11111111-2222-4333-8444-555555555555';

	it('ouvert depuis les classes : retour aux classes', () => {
		expect(studentFollowUpReturn(params('')).href).toBe('/dashboard/teacher/classes');
	});

	it('ouvert depuis l’analytique (grille A) : retour à l’analytique de cette classe', () => {
		expect(studentFollowUpHref('s1', CLASS_ID)).toBe(
			`/dashboard/teacher/students/s1?depuis=analytique&classe=${CLASS_ID}`
		);
		expect(studentFollowUpReturn(params(`depuis=analytique&classe=${CLASS_ID}`))).toEqual({
			href: `/dashboard/teacher/classes/${CLASS_ID}/analytics`,
			label: "Retour à l'analytique"
		});
	});

	it('classe bricolée ou absente : retour aux classes', () => {
		expect(studentFollowUpReturn(params('depuis=analytique&classe=../admin')).href).toBe(
			'/dashboard/teacher/classes'
		);
		expect(studentFollowUpReturn(params('depuis=analytique')).href).toBe(
			'/dashboard/teacher/classes'
		);
	});
});

describe('résultats d’un contrôle (prof)', () => {
	const STUDENT_ID = '11111111-2222-4333-8444-555555555555';

	it('ouverts depuis la liste : retour aux contrôles', () => {
		expect(evaluationResultsHref('e1')).toBe('/dashboard/teacher/assessments/e1/results');
		expect(evaluationResultsReturn(params(''))).toEqual({
			href: '/dashboard/teacher/assessments',
			label: 'Retour aux contrôles'
		});
	});

	it('ouverts depuis le suivi : retour au suivi de cet élève', () => {
		expect(evaluationResultsHref('e1', STUDENT_ID)).toBe(
			`/dashboard/teacher/assessments/e1/results?depuis=suivi&eleve=${STUDENT_ID}`
		);
		expect(evaluationResultsReturn(params(`depuis=suivi&eleve=${STUDENT_ID}`))).toEqual({
			href: `/dashboard/teacher/students/${STUDENT_ID}`,
			label: 'Retour au suivi'
		});
	});

	it('élève bricolé : retour aux contrôles', () => {
		expect(evaluationResultsReturn(params('depuis=suivi&eleve=x/../../admin')).href).toBe(
			'/dashboard/teacher/assessments'
		);
	});
});

describe('session de révision', () => {
	it('lancée depuis la page du deck : « Quitter » y ramène', () => {
		expect(studySessionHref('d1')).toBe('/dashboard/revisions/decks/d1/study');
		expect(studySessionReturnHref('d1', params(''))).toBe('/dashboard/revisions/decks/d1');
	});

	it('lancée depuis le Programme : « Quitter » ramène au Programme, filtre conservé dans le lien', () => {
		expect(studySessionHref('d1', { states: 'learning,relearning', from: 'programme' })).toBe(
			'/dashboard/revisions/decks/d1/study?states=learning%2Crelearning&depuis=programme'
		);
		expect(
			studySessionReturnHref('d1', params('states=learning%2Crelearning&depuis=programme'))
		).toBe('/dashboard/revisions/decks/programme');
	});

	it('origine inconnue : la page du deck', () => {
		expect(studySessionReturnHref('d1', params('depuis=ailleurs'))).toBe(
			'/dashboard/revisions/decks/d1'
		);
	});

	it('lancée en mode saisie : l’adresse le dit ; en flash-cards, rien de plus', () => {
		expect(studySessionHref('d1', { mode: 'typing' })).toBe(
			'/dashboard/revisions/decks/d1/study?mode=saisie'
		);
		expect(studySessionHref('d1', { mode: 'flash' })).toBe('/dashboard/revisions/decks/d1/study');
		expect(
			studySessionHref('d1', { states: 'relearning', from: 'programme', mode: 'typing' })
		).toBe('/dashboard/revisions/decks/d1/study?states=relearning&depuis=programme&mode=saisie');
	});

	it('révision d’un chapitre : même paramètre', () => {
		expect(chapterRevisionHref('c1', 'flash')).toBe('/dashboard/revisions/chapitres/c1');
		expect(chapterRevisionHref('c1', 'typing')).toBe(
			'/dashboard/revisions/chapitres/c1?mode=saisie'
		);
	});

	it('mode lu dans l’adresse : « saisie » seul donne la saisie, tout le reste les flash-cards', () => {
		expect(reviewModeOf(params('mode=saisie'))).toBe('typing');
		expect(reviewModeOf(params(''))).toBe('flash');
		expect(reviewModeOf(params('mode=autre'))).toBe('flash');
		expect(reviewModeOf(params('mode=SAISIE'))).toBe('flash');
	});

	it('séance en QCM (chantier `revision-qcm`) : `mode=qcm`, aller et retour', () => {
		expect(studySessionHref('d1', { mode: 'choice' })).toBe(
			'/dashboard/revisions/decks/d1/study?mode=qcm'
		);
		expect(chapterRevisionHref('c1', 'choice')).toBe('/dashboard/revisions/chapitres/c1?mode=qcm');
		expect(reviewModeOf(params('mode=qcm'))).toBe('choice');
		expect(reviewModeOf(params('mode=QCM'))).toBe('flash');
	});
});

describe('« Quitter » un test d’automatismes', () => {
	it('entraînement : le panier, sans confirmation', () => {
		expect(automathsQuitLink({ inEvaluation: false, attemptOpen: false, timed: true })).toEqual({
			href: '/automaths/panier',
			confirmLeave: undefined
		});
	});

	it('contrôle chronométré : « Mes contrôles », confirmation qui prévient du temps qui court', () => {
		const link = automathsQuitLink({ inEvaluation: true, attemptOpen: true, timed: true });
		expect(link.href).toBe('/dashboard/student/assessments');
		expect(link.confirmLeave).toContain('réponses tapées seront perdues');
		expect(link.confirmLeave).toContain('le temps continue de courir');
	});

	it('aperçu du prof (contrôle sans tentative ouverte) : « Mes contrôles », sans confirmation', () => {
		expect(automathsQuitLink({ inEvaluation: true, attemptOpen: false, timed: true })).toEqual({
			href: '/dashboard/student/assessments',
			confirmLeave: undefined
		});
	});

	it('entraînement lancé par le travail libre : retour à /automaths, pas au panier', () => {
		const from = practiceReturn(params('mode=typing&depuis=travail-libre'));
		expect(from).toEqual({ href: '/automaths', label: 'Choisir un autre thème' });
		expect(
			automathsQuitLink({
				inEvaluation: false,
				attemptOpen: false,
				timed: false,
				practiceHref: from.href
			}).href
		).toBe('/automaths');
	});

	it('série lancée depuis « Mes séries » : retour à « Mes séries »', () => {
		expect(practiceReturn(params('mode=display&depuis=series'))).toEqual({
			href: '/dashboard/teacher/series',
			label: 'Retour à mes séries'
		});
	});

	it('automatismes du jour lancés depuis « Mon travail » : retour à « Mon travail »', () => {
		expect(practiceReturn(params('mode=typing&depuis=mon-travail'))).toEqual({
			href: '/dashboard/student/work',
			label: 'Retour à Mon travail'
		});
	});

	it('objectif lancé par l’élève depuis son chapitre : retour au chapitre', () => {
		const id = '99999999-9999-4999-8999-999999999999';
		const href = fromStudentChapter('/automaths/test?mode=typing', id);
		expect(practiceReturn(params(href.split('?')[1]))).toEqual({
			href: `/dashboard/student/cours/${id}`,
			label: 'Retour au chapitre'
		});
		expect(practiceReturn(params('depuis=cours&chapitre=//ailleurs')).href).toBe(
			'/automaths/panier'
		);
	});

	it('sans origine, ou origine inconnue : le panier, « Retour à ma série »', () => {
		const cart = { href: '/automaths/panier', label: 'Retour à ma série' };
		expect(practiceReturn(params('mode=typing'))).toEqual(cart);
		expect(practiceReturn(params('depuis=ailleurs'))).toEqual(cart);
	});

	it('contrôle sans chrono : confirmation, sans parler du temps', () => {
		const link = automathsQuitLink({ inEvaluation: true, attemptOpen: true, timed: false });
		expect(link.href).toBe('/dashboard/student/assessments');
		expect(link.confirmLeave).toContain('réponses tapées seront perdues');
		expect(link.confirmLeave).not.toContain('temps');
	});
});

describe('aperçu « vue élève » d’une affectation (D6)', () => {
	const W = '550e8400-e29b-41d4-a716-446655440011';
	const A = '550e8400-e29b-41d4-a716-446655440010';
	const S = '550e8400-e29b-41d4-a716-446655440501';
	const R = '550e8400-e29b-41d4-a716-446655440030';
	const E = '550e8400-e29b-41d4-a716-446655440012';
	const preview = `/dashboard/teacher/contenu/worksheets/${W}/assignments/${A}/preview`;

	it('ouvert depuis un signalement : élève, origine et ancre de l’exercice dans l’adresse', () => {
		expect(assignmentPreviewHref(W, A, { studentId: S, reportId: R, worksheetExerciseId: E })).toBe(
			`${preview}?studentId=${S}&depuis=signalement&signalement=${R}#exercice-${E}`
		);
	});

	it('retour : à la page du signalement quand l’aperçu en vient', () => {
		expect(
			assignmentPreviewReturn(W, A, params(`studentId=${S}&depuis=signalement&signalement=${R}`))
		).toEqual({
			href: `/dashboard/teacher/contenu/worksheets/${W}/assignments/${A}/reports/${R}`,
			label: 'Retour au signalement'
		});
	});

	it('sinon (ou origine invalide) : à la fiche, comme avant', () => {
		const fiche = {
			href: `/dashboard/teacher/contenu/worksheets/${W}`,
			label: 'Retour à la fiche'
		};
		expect(assignmentPreviewReturn(W, A, params(''))).toEqual(fiche);
		expect(assignmentPreviewReturn(W, A, params('depuis=signalement'))).toEqual(fiche);
		expect(assignmentPreviewReturn(W, A, params('depuis=signalement&signalement=../../x'))).toEqual(
			fiche
		);
	});
});

describe('exercice hors fiche (élève)', () => {
	const chapterId = '11111111-2222-4333-8444-555555555555';

	it('ouvert depuis « Mon travail » : on y revient', () => {
		expect(studentExerciseHref('e1')).toBe('/dashboard/student/exercises/e1');
		expect(studentExerciseReturnHref(params(''))).toBe('/dashboard/student/work');
	});

	it('ouvert depuis un chapitre de cours : retour au chapitre', () => {
		expect(studentExerciseHref('e1', chapterId)).toBe(
			`/dashboard/student/exercises/e1?depuis=cours&chapitre=${chapterId}`
		);
		expect(studentExerciseReturnHref(params(`depuis=cours&chapitre=${chapterId}`))).toBe(
			`/dashboard/student/cours/${chapterId}`
		);
	});

	it('chapitre absent ou mal formé : retour à « Mon travail »', () => {
		expect(studentExerciseReturnHref(params('depuis=cours'))).toBe('/dashboard/student/work');
		expect(studentExerciseReturnHref(params('depuis=cours&chapitre=../../admin'))).toBe(
			'/dashboard/student/work'
		);
	});
});

describe('aperçu d’un modèle de chapitre (prof)', () => {
	const T = '11111111-2222-4333-8444-555555555555';
	const apercu = {
		href: `/dashboard/teacher/contenu/templates/${T}/apercu`,
		label: 'Retour à l’aperçu'
	};

	it('l’adresse de l’aperçu', () => {
		expect(templatePreviewHref(T)).toBe(`/dashboard/teacher/contenu/templates/${T}/apercu`);
	});

	it('une page de ressource ouverte depuis l’aperçu y revient', () => {
		expect(fromTemplatePreview('/dashboard/teacher/series/s1/edit', T)).toBe(
			`/dashboard/teacher/series/s1/edit?depuis=apercu-modele&modele=${T}`
		);
		expect(templatePreviewReturn(params(`depuis=apercu-modele&modele=${T}`))).toEqual(apercu);
	});

	it('sans origine, ou avec un modèle mal formé : pas de retour à l’aperçu', () => {
		expect(templatePreviewReturn(params(''))).toBeNull();
		expect(templatePreviewReturn(params(`modele=${T}`))).toBeNull();
		expect(templatePreviewReturn(params('depuis=apercu-modele'))).toBeNull();
		expect(templatePreviewReturn(params('depuis=apercu-modele&modele=../../admin'))).toBeNull();
		expect(templatePreviewReturn(params(`depuis=ailleurs&modele=${T}`))).toBeNull();
	});
});

describe('série testée par le prof (chantier `tester-series`)', () => {
	const T = '11111111-1111-4111-8111-111111111111';
	const C = '22222222-2222-4222-8222-222222222222';
	const LIEN = '/automaths/test?modeles=abc&mode=flash';
	const retour = (href: string) => practiceReturn(new URL(href, 'http://x').searchParams);

	it('revient à l’aperçu, au modèle ou au chapitre, selon la page de départ', () => {
		expect(retour(fromTemplatePreview(LIEN, T)).href).toBe(templatePreviewHref(T));
		expect(retour(fromTemplateEditor(LIEN, T))).toEqual({
			href: `/dashboard/teacher/contenu/templates/${T}`,
			label: 'Retour au modèle'
		});
		expect(retour(fromClassChapter(LIEN, C, T))).toEqual({
			href: `/dashboard/teacher/cours/${C}/${T}`,
			label: 'Retour au chapitre'
		});
	});

	it('garde les paramètres de la série', () => {
		const url = new URL(fromTemplateEditor(LIEN, T), 'http://x');
		expect(url.searchParams.get('modeles')).toBe('abc');
		expect(url.searchParams.get('mode')).toBe('flash');
	});

	it('identifiant mal formé : retour ordinaire, jamais une adresse libre', () => {
		for (const query of [
			'depuis=modele-chapitre&modele=../../admin',
			'depuis=chapitre-classe&classe=../x&chapitre=' + T,
			`depuis=chapitre-classe&classe=${C}`
		]) {
			expect(retour(`/automaths/test?${query}`)).toEqual(CART_RETURN);
		}
	});
});
