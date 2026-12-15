/**
 * La calculatrice dans un modèle de question (K3 du chantier calculatrice,
 * décisions 5, 7, 9 et 10).
 *
 * Le prof règle deux choses, rangées dans `options.calculator` (colonne jsonb
 * `question_templates.options`, aucune migration) : le préréglage (Collège /
 * Lycée) et les applications utiles. Rien d'autre (décision 10).
 *
 * - Écriture (éditeur, API) : `calculatorOptionSchema`, strict (K3-E1).
 * - Lecture (élève) : `readCalculatorOption`, indulgente : une application
 *   inconnue ou retirée est ignorée, une valeur fausse donne « pas de
 *   calculatrice », jamais une exception (K3-L2, K3-E1).
 *
 * @module calculator/question
 */

import { z } from 'zod';
import { HIGH_GRADES, type GradeCode } from '#lib/types/grades.ts';
import { PRESET_APPS, PRESETS, READY_APPS, type AppId, type Preset } from './presets';
import type { StoredOutcome } from './storage';

// Types

export interface CalculatorOption {
	readonly preset: Preset;
	/** Dans l'ordre de l'accueil du préréglage, sans doublon */
	readonly apps: readonly AppId[];
}

/** Une valeur qu'on peut copier dans le champ réponse (décision 7). */
export interface CopyChoice {
	readonly kind: 'exact' | 'approx' | 'decimal';
	readonly label: string;
	/** Le LaTeX inséré dans le champ réponse */
	readonly latex: string;
}

type TemplateOptionsWithCalculator = { calculator?: CalculatorOption };

// Constantes

const ALL_APPS = [
	...new Set([...PRESET_APPS.college, ...PRESET_APPS.lycee])
] as readonly AppId[] as [AppId, ...AppId[]];

const HIGH_GRADE_SET: ReadonlySet<string> = new Set(HIGH_GRADES);

/** Écriture : préréglage parmi deux, applications du préréglage, sans doublon (K3-E1). */
export const calculatorOptionSchema = z
	.strictObject({
		preset: z.enum(PRESETS as [Preset, ...Preset[]]),
		apps: z.array(z.enum(ALL_APPS)).min(1).max(ALL_APPS.length)
	})
	.refine(({ apps }) => new Set(apps).size === apps.length, {
		message: 'Application en double',
		path: ['apps']
	})
	.refine(({ preset, apps }) => apps.every((app) => PRESET_APPS[preset].includes(app)), {
		message: 'Application hors du préréglage',
		path: ['apps']
	});

/** Lecture : la forme seule ; les applications sont triées ensuite. */
const storedOptionSchema = z.object({
	preset: z.enum(PRESETS as [Preset, ...Preset[]]),
	apps: z.array(z.unknown()).max(50)
});

// Fonctions

/**
 * Le réglage d'un modèle ou d'une instance (qui recopie `options`), ou `null` :
 * pas de réglage, valeur fausse, ou plus aucune application du préréglage.
 */
export function readCalculatorOption(options: unknown): CalculatorOption | null {
	if (typeof options !== 'object' || options === null || !('calculator' in options)) return null;
	const parsed = storedOptionSchema.safeParse((options as { calculator: unknown }).calculator);
	if (!parsed.success) return null;
	const { preset, apps } = parsed.data;
	const kept = PRESET_APPS[preset].filter((app) => apps.includes(app));
	return kept.length === 0 ? null : { preset, apps: kept };
}

/**
 * Les applications que l'élève voit : celles du réglage déjà construites
 * (les autres arrivent avec K4 à K12). Vide : pas de bouton.
 */
export function questionApps(option: CalculatorOption | null): AppId[] {
	if (option === null) return [];
	return option.apps.filter((app) => READY_APPS.has(app));
}

/** Préréglage proposé au prof : Lycée si tous les niveaux du modèle sont au lycée. */
export function proposedPreset(grades: readonly GradeCode[]): Preset {
	return grades.length > 0 && grades.every((grade) => HIGH_GRADE_SET.has(grade))
		? 'lycee'
		: 'college';
}

/** Case cochée : le préréglage proposé, toutes ses applications cochées (K3-N1). */
export function defaultCalculatorOption(grades: readonly GradeCode[]): CalculatorOption {
	const preset = proposedPreset(grades);
	return { preset, apps: [...PRESET_APPS[preset]] };
}

/** Changer de préréglage : toutes les applications du nouveau, cochées. */
export function withPreset(preset: Preset): CalculatorOption {
	return { preset, apps: [...PRESET_APPS[preset]] };
}

/** Cocher ou décocher une application ; la dernière ne se décoche pas. */
export function toggleApp(option: CalculatorOption, app: AppId): CalculatorOption {
	if (!PRESET_APPS[option.preset].includes(app)) return option;
	const chosen = option.apps.includes(app)
		? option.apps.filter((other) => other !== app)
		: [...option.apps, app];
	if (chosen.length === 0) return option;
	return {
		preset: option.preset,
		apps: PRESET_APPS[option.preset].filter((a) => chosen.includes(a))
	};
}

/**
 * Écriture : pose `calculator` sur les options en construction si la case est
 * cochée. Sinon, aucune clé : une option absente ne pollue pas la colonne jsonb.
 */
export function applyCalculatorOption(
	options: TemplateOptionsWithCalculator,
	option: CalculatorOption | null
): void {
	if (option !== null) options.calculator = { preset: option.preset, apps: [...option.apps] };
}

/**
 * Les valeurs d'une ligne qu'on peut copier dans la réponse (décision 7) :
 * l'exacte et l'approchée, ou la seule montrée. Un refus, l'aide, une réponse
 * en texte : rien.
 */
export function copyChoices(outcome: StoredOutcome): CopyChoice[] {
	if (outcome.kind !== 'answer' || outcome.text !== undefined) return [];
	const choices: CopyChoice[] = [];
	if (outcome.exact !== undefined) {
		choices.push({ kind: 'exact', label: 'Valeur exacte', latex: outcome.exact });
	}
	if (outcome.approx !== undefined) {
		choices.push(
			outcome.relation === '='
				? { kind: 'decimal', label: 'Écriture décimale', latex: outcome.approx }
				: { kind: 'approx', label: 'Valeur approchée', latex: outcome.approx }
		);
	}
	return choices;
}
