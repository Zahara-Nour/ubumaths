/**
 * Intention d'un modèle (ADR 0057)
 * ================================
 *
 * Ce que le modèle fait vérifier : Cours, Méthode, Démonstration, Algorithme.
 * Sans intention, c'est une application (automatisme). Une seule par modèle,
 * dans `options.intent` ; mêmes mots que les types de série.
 *
 * Elle remplace l'ancien marqueur `options.courseQuestion`, encore lu en repli
 * le temps de la migration de remplissage : un ancien marqueur vaut « Cours ».
 * Une carte de cours (`options.courseCard`) a toujours une intention de cours :
 * Cours (par défaut) ou Méthode.
 *
 * Module sans dépendance : `types.ts` l'importe pour `isCourseQuestion`.
 *
 * @module questions/template-intent
 */

// Constantes
export const TEMPLATE_INTENTS = ['course', 'method', 'proof', 'algorithm'] as const;

export type TemplateIntent = (typeof TEMPLATE_INTENTS)[number];

/** Noms montrés au professeur (badge, fiche, menu de l'éditeur). */
export const TEMPLATE_INTENT_LABELS: Record<TemplateIntent, string> = {
	course: 'Cours',
	method: 'Méthode',
	proof: 'Démonstration',
	algorithm: 'Algorithme'
};

/** Nom d'un modèle sans intention. */
export const APPLICATION_LABEL = 'Application';

/** Intentions d'une question de cours (ADR 0057, point 3 : une méthode en est une). */
export const COURSE_INTENTS: readonly TemplateIntent[] = ['course', 'method'];

// Functions
export function isTemplateIntent(value: unknown): value is TemplateIntent {
	return typeof value === 'string' && (TEMPLATE_INTENTS as readonly string[]).includes(value);
}

/** Options lues comme un objet, ou `null` (absentes, jsonb mal formé). */
function asRecord(options: unknown): Record<string, unknown> | null {
	return typeof options === 'object' && options !== null
		? (options as Record<string, unknown>)
		: null;
}

/**
 * Intention d'un modèle ou d'une instance (qui recopie `options`) : le champ
 * `intent` s'il est connu ; sinon « Cours » pour l'ancien marqueur ou une carte
 * de cours ; sinon `null` (application). Une valeur inconnue est ignorée.
 * Une carte de cours garde une intention de cours (Cours ou Méthode).
 */
export function readIntent(q: { options?: unknown }): TemplateIntent | null {
	const options = asRecord(q.options);
	if (!options) return null;
	const isCard = options.courseCard === true;
	const intent = options.intent;
	if (isTemplateIntent(intent) && (!isCard || COURSE_INTENTS.includes(intent))) return intent;
	if (isCard || options.courseQuestion === true) return 'course';
	return null;
}

/** Nom de l'intention, « Application » sans intention. */
export function intentLabel(intent: TemplateIntent | null): string {
	return intent ? TEMPLATE_INTENT_LABELS[intent] : APPLICATION_LABEL;
}

/**
 * Écriture (éditeur) : pose `intent` sur les options en construction, rien
 * pour une application. L'ancien marqueur n'est plus écrit. Une carte de cours
 * sans intention de cours reçoit « Cours ».
 */
export function applyIntentOption(
	options: { intent?: TemplateIntent; courseQuestion?: boolean },
	state: { intent: TemplateIntent | null; isCourseCard: boolean }
): void {
	delete options.courseQuestion;
	const intent =
		state.isCourseCard && !(state.intent && COURSE_INTENTS.includes(state.intent))
			? 'course'
			: state.intent;
	if (intent) options.intent = intent;
	else delete options.intent;
}
