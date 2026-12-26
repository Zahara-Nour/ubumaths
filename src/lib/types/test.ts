/**
 * Types des formes de série (TestMode) : En classe, Contrôle blanc, Course aux
 * nombres, Flash-cards, Saisie (CONTEXT.md, ADR 0037).
 */

import type { SeriesItem } from '#lib/validation/series.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { QuestionSource } from '#lib/types/bug-reports.ts';
import type { AnswerData } from '#lib/types/question-display.ts';

// ===========================================================================
// TEST MODES
// ===========================================================================

/**
 * Forme de série
 * - display : « En classe » - projetée par le prof, questions une à une avec minuteur, sans note
 * - interactive : « Contrôle blanc » - l'élève répond question par question, correction et note à la fin
 * - course : « Course aux nombres » - toutes les questions à la fois, temps global, score
 * - flash : « Flash-cards » - l'élève retourne chaque carte et s'auto-évalue, sans chrono
 * - typing : « Saisie » - l'élève tape sa réponse, la carte se retourne après « Valider », sans chrono
 */
export type TestMode = 'display' | 'interactive' | 'course' | 'flash' | 'typing';

// ===========================================================================
// TEST CONFIGURATION
// ===========================================================================

/**
 * Test configuration passed via URL params
 */
export interface TestConfig {
	mode: TestMode;
	items: SeriesItem[];
	timeLimit?: number; // Time limit in seconds (for 'course' mode only)
}

// ===========================================================================
// TEST SESSION (runtime state)
// ===========================================================================

/**
 * Active test session state
 * Used during the test to track progress and answers
 */
export interface TestSession {
	mode: TestMode;
	items: SeriesItem[];
	instances: QuestionInstance[];
	userAnswers: Map<number, AnswerData>; // Key = question index
	startTime: number; // Timestamp
	timeLimit?: number; // Time limit in seconds (course mode)
	currentQuestionIndex: number;
	isPaused: boolean;
}

// ===========================================================================
// SÉRIE « EN CLASSE » (projection)
// ===========================================================================

/**
 * Une question projetée en classe (forme « En classe » d'une série)
 */
export interface ClassroomItem {
	instance: QuestionInstance;
	/** Durée de SA ligne de série en secondes (déjà résolue, > 0) */
	delaySeconds: number;
	/** Modèle de la question : ±5 s s'applique à toutes les questions du modèle */
	templateId: string;
	/** Évaluation : touches d'unités calculées par le serveur (cf. public-question.ts) */
	unitKeys?: string[];
	/** Contrôle : où le serveur garde la question, pour « Un souci ? » */
	reportSource?: QuestionSource;
	/**
	 * « En classe », multivue : versions B et C de la question (même modèle,
	 * autres nombres, `drawOtherViews`). Moins que demandé : question montrée une fois.
	 */
	otherViews?: QuestionInstance[];
}

// ===========================================================================
// TEST RESULTS
// ===========================================================================

/**
 * Test results after completion
 * Used for displaying final score and corrections
 */
export interface TestResult {
	sessionId?: string; // UUID from database (if saved)
	mode: TestMode;
	score: number; // Score on 10 scale (e.g., 7.5)
	scorePercentage: number; // Percentage (e.g., 75)
	totalQuestions: number;
	correctAnswers: number; // Parmi les questions notées (hors cartes de cours)
	reviewedCards?: number; // Cartes de cours révisées, hors score (#617)
	timeSpent: number; // Total time in seconds
	averageTime: number; // Average time per question in seconds
	answers: TestAnswerResult[];
	completedAt: string; // ISO timestamp
}

/**
 * Individual answer result
 */
export interface TestAnswerResult {
	index: number; // Question index (for display order)
	instance: QuestionInstance;
	userAnswer?: AnswerData;
	isCorrect: boolean;
	timeSpent?: number; // Time spent on this question (seconds)
	attempts?: number;
	/**
	 * Fin de la question (contrôle, PR 4 bis) : validée, ou temps écoulé ; absente
	 * pour une question laissée par « Terminer »
	 */
	endReason?: 'validated' | 'timeout';
}

// ===========================================================================
// DATABASE TYPES
// ===========================================================================

/**
 * Test session database row
 * Corresponds to public.test_sessions table
 */
export interface DbTestSession {
	id: string;
	user_id: string;
	mode: TestMode;
	/** Composition jouée (jsonb, colonne `items`) : nouvelle ou ancienne forme */
	items: unknown;
	score: number | null;
	total_questions: number;
	time_spent: number | null;
	time_limit: number | null;
	completed_at: string | null;
	created_at: string;
}

/**
 * Test answer database row
 * Corresponds to public.test_answers table
 */
export interface DbTestAnswer {
	id: string;
	test_session_id: string;
	template_id: string | null;
	question_instance: QuestionInstance; // Stored as JSONB
	user_answer: AnswerData | null; // Stored as JSONB
	is_correct: boolean | null;
	time_spent: number | null;
	attempts: number;
	created_at: string;
}

// ===========================================================================
// HELPER TYPES
// ===========================================================================

/**
 * Timer state for countdown components
 */
export interface TimerState {
	duration: number; // Total duration in seconds
	remaining: number; // Remaining time in seconds
	isPaused: boolean;
	isComplete: boolean;
	startTime: number; // Timestamp when timer started
}

/**
 * Test statistics (for display)
 */
export interface TestStatistics {
	totalTests: number;
	averageScore: number;
	bestScore: number;
	totalTimeSpent: number;
	favoriteMode: TestMode;
	byMode: {
		display: { count: number; avgScore: number };
		interactive: { count: number; avgScore: number };
		course: { count: number; avgScore: number };
	};
}
