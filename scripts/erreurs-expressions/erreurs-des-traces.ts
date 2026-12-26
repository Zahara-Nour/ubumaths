/**
 * Erreurs des élèves lues dans les traces (chantier `erreurs-expressions`, lot 1)
 * ===============================================================================
 *
 * Calcul pur, sans base : d'une trace de série (`skill_attempts`) ou d'une réponse
 * de contrôle (`test_answers`), les cases FAUSSES avec l'attendu du même tirage, la
 * réponse tapée, le mois et le type d'erreur déjà reconnu (deviné ou prévu).
 *
 * - Série : l'énoncé est rejoué de la graine (`generateInstance`) ; le verdict par
 *   case est celui stocké (`part_verdicts`), jamais recalculé. Une trace antérieure
 *   à la dernière modification du modèle est illisible (graine + modèle modifié =
 *   relecture fausse), comme une trace sans graine ou répondue en QCM (rien de tapé).
 * - Contrôle : l'énoncé tiré est stocké entier ; le verdict par case est recalculé
 *   par le validateur de la note.
 *
 * « Fausse » n'a pas le même sens des deux côtés : une trace ne garde que juste ou
 * faux par case (une mauvaise forme y compte fausse) ; en contrôle, seules les cases
 * au statut « faux » comptent (une mauvaise forme a la bonne valeur).
 *
 * Toute réponse tapée compte, y compris celle d'une copie refaite ou non comptée
 * au bilan : c'est un relevé d'erreurs, pas une note. Lire les copies comptées
 * demanderait l'identifiant de l'élève, que ce module ne voit jamais.
 *
 * AUCUN identifiant d'élève, de trace ni de copie n'entre ici : les lignes lues
 * n'en portent pas (cf. `lire-erreurs-des-traces.ts`), la sortie non plus.
 *
 * @module scripts/erreurs-expressions/erreurs-des-traces
 */

import { relative, resolve, isAbsolute } from 'node:path';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { answerErrorKinds, blankErrorKindLabel } from '#lib/questions/error-kinds.ts';
import { validateAnswerDetailed } from '#lib/utils/answer-validator.ts';

// Types

/** Trace de série telle que lue en base, sans identifiant */
export interface TraceRow {
	template_id: string | null;
	success: boolean | null;
	seed: number | null;
	answer_parts: string[] | null;
	part_verdicts: boolean[] | null;
	created_at: string;
	answered_as_choice: boolean;
}

/** Réponse de contrôle telle que lue en base, sans identifiant */
export interface ControlAnswerRow {
	template_id: string | null;
	question_instance: unknown;
	user_answer: unknown;
	status: string | null;
	/** Anciennes réponses (avant le statut) : seule cette colonne dit juste ou faux */
	is_correct: boolean | null;
	created_at: string | null;
}

/** Une case fausse d'un élève */
export interface WrongBlank {
	templateId: string;
	source: 'série' | 'contrôle';
	/** Mois de la réponse (`AAAA-MM`) */
	month: string;
	statement: string;
	/** Numéro de la case, à partir de 1 */
	blank: number;
	expected: string;
	answer: string;
	/** L'attendu garde une lettre : la case attend une expression */
	expression: boolean;
	/** Type déjà reconnu (deviné, ou nom de l'erreur prévue), sinon null */
	kind: string | null;
}

/** Une même erreur d'un modèle, et le nombre de fois où elle a été faite */
export type CountedError = Omit<WrongBlank, 'templateId'> & { count: number };

export interface TemplateErrors {
	/** Début de l'identifiant du modèle */
	id: string;
	title: string;
	grades: string[];
	/** Nombre de cases fausses */
	total: number;
	errors: CountedError[];
}

// Constantes

/** Longueur gardée de l'énoncé */
const STATEMENT_LENGTH = 300;

/** Clé de la position dans la copie, rangée dans l'instance d'un contrôle */
const POSITION_KEY = 'attemptPosition';

// Functions

/** L'écriture garde-t-elle une lettre, une fois retirés commandes LaTeX et texte ? */
export function hasLetter(latex: string): boolean {
	const bare = latex
		.replace(/\\(?:text|mathrm|operatorname)\{[^}]*\}/g, '')
		.replace(/\\[a-zA-Z]+/g, '');
	return /[a-zA-Z]/.test(bare);
}

/**
 * Le fichier de sortie tombe-t-il dans le dépôt ? Il porte des réponses d'élèves
 * et le dépôt est public : le script refuse d'y écrire.
 */
export function isInsideRepository(out: string, repositoryRoot: string): boolean {
	const path = relative(resolve(repositoryRoot), resolve(out));
	return path === '' || (!path.startsWith('..') && !isAbsolute(path));
}

/** Cases fausses d'une question, d'après son verdict case par case */
function wrongBlanks(
	instance: QuestionInstance,
	detail: CorrectedDetail,
	values: readonly string[],
	wrongIndexes: readonly number[],
	origin: Pick<WrongBlank, 'templateId' | 'source' | 'month'>
): WrongBlank[] {
	const { kinds } = answerErrorKinds(instance, detail, values, 'incorrect');
	return wrongIndexes.flatMap((index) => {
		const blank = instance.blanks?.[index];
		const answer = (values[index] ?? '').trim();
		if (!blank || blank.type !== 'math' || answer === '') return [];
		const expected = blank.expectedAnswerLatex ?? blank.expectedAnswer ?? '';
		const kind = kinds.find((k) => k.blank === index + 1);
		return [
			{
				...origin,
				statement: String(instance.statement).slice(0, STATEMENT_LENGTH),
				blank: index + 1,
				expected,
				answer,
				expression: hasLetter(expected),
				kind: kind ? blankErrorKindLabel(kind) : null
			}
		];
	});
}

/**
 * Cases fausses d'une trace de série ; `null` quand la trace est illisible (sans
 * graine, en QCM, antérieure à la modification du modèle, tirage en échec,
 * plusieurs cases sans verdict stocké).
 */
export function wrongBlanksOfTrace(
	trace: TraceRow,
	template: QuestionTemplate
): WrongBlank[] | null {
	if (trace.seed === null || trace.answered_as_choice) return null;
	// Dates comparées en instants : la base écrit `+00:00` et des microsecondes, pas toujours `Z`
	if (template.updated_at && Date.parse(trace.created_at) <= Date.parse(template.updated_at)) {
		return null;
	}
	if (trace.success !== false) return [];
	const parts = trace.answer_parts;
	if (!parts || parts.length === 0) return [];

	const result = generateInstance(template, trace.seed);
	if (!result.success || !result.instance) return null;
	const instance = result.instance;

	let verdicts = trace.part_verdicts;
	if (!verdicts || verdicts.length !== parts.length) {
		// Une seule case : elle est fausse, puisque la trace l'est
		if (parts.length !== 1 || (instance.blanks ?? []).length !== 1) return null;
		verdicts = [false];
	}
	const detail: CorrectedDetail = {
		status: 'incorrect',
		blanks: verdicts.map((ok, index) => ({
			index,
			status: ok ? 'correct' : 'incorrect',
			remarks: [],
			answer: parts[index]
		}))
	};
	const wrong = verdicts.flatMap((ok, index) => (ok ? [] : [index]));
	return wrongBlanks(instance, detail, parts, wrong, {
		templateId: template.id,
		source: 'série',
		month: trace.created_at.slice(0, 7)
	});
}

/**
 * Cases fausses d'une réponse de contrôle ; `null` quand elle est illisible
 * (énoncé figé inutilisable, validateur en échec).
 */
export function wrongBlanksOfControl(row: ControlAnswerRow): WrongBlank[] | null {
	const wrongAnswer = row.status === null ? row.is_correct === false : row.status === 'incorrect';
	if (!wrongAnswer || !row.template_id) return [];
	const stored = row.question_instance;
	if (!stored || typeof stored !== 'object' || Array.isArray(stored)) return null;
	const instance = Object.fromEntries(
		Object.entries(stored).filter(([key]) => key !== POSITION_KEY)
	) as unknown as QuestionInstance;
	if (!Array.isArray(instance.blanks)) return null;

	const answer = row.user_answer;
	if (!answer || typeof answer !== 'object' || !('value' in answer)) return [];
	if (!Array.isArray(answer.value)) return [];
	const values = answer.value.map(String);

	try {
		const detail = validateAnswerDetailed(instance, { values, latex: values });
		const wrong = detail.blanks
			.filter((blank) => !blank.ungraded && blank.status === 'incorrect')
			.map((blank) => blank.index);
		return wrongBlanks(instance, detail, values, wrong, {
			templateId: row.template_id,
			source: 'contrôle',
			month: (row.created_at ?? '').slice(0, 7)
		});
	} catch {
		return null;
	}
}

/**
 * Cases fausses regroupées par modèle : une même erreur (même énoncé, même case,
 * même réponse, même mois, même source) est comptée ; modèles du plus de cases
 * fausses au moins, puis par titre.
 */
export function groupByTemplate(
	blanks: readonly WrongBlank[],
	templates: ReadonlyMap<string, { title: string; grades: string[] }>,
	options: { expressionsOnly?: boolean } = {}
): TemplateErrors[] {
	const groups = new Map<string, Map<string, CountedError>>();
	for (const { templateId, ...row } of blanks) {
		if (options.expressionsOnly && !row.expression) continue;
		const errors = groups.get(templateId) ?? new Map<string, CountedError>();
		const key = JSON.stringify([
			row.source,
			row.month,
			row.statement,
			row.blank,
			row.expected,
			row.answer
		]);
		const existing = errors.get(key);
		if (existing) existing.count += 1;
		else errors.set(key, { ...row, count: 1 });
		groups.set(templateId, errors);
	}
	return [...groups]
		.map(([templateId, errors]) => {
			const list = [...errors.values()].sort((a, b) => b.count - a.count);
			return {
				id: templateId.slice(0, 8),
				title: templates.get(templateId)?.title ?? '',
				grades: templates.get(templateId)?.grades ?? [],
				total: list.reduce((n, e) => n + e.count, 0),
				errors: list
			};
		})
		.sort((a, b) => b.total - a.total || a.title.localeCompare(b.title, 'fr'));
}
