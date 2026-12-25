/**
 * Les étapes de `tidy` — ce que la mise au propre raconte.
 *
 * Spécification : `docs/archive/wip/tidy-voix-phase0.md` (validée le 2026-09-21).
 *
 * `tidy` ne réécrit pas : il décompose en `TidyTerm[]`, accumule, reconstruit.
 * Il n'existe donc aucune expression intermédiaire « naturelle ». Les étapes
 * sont obtenues en **matérialisant** un AST entre deux stages du pipeline
 * (`buildSum` est appelable à tout moment) — c'est pour ça qu'une étape
 * correspond à un stage, et non à une occurrence de réécriture.
 *
 * @module mathAST/tidy/step-recorder
 */

import type { MathNode } from '../types';
import type { Verbosity } from '../common/verbosity';
import type { TypeContext } from '../numtype';
import { StepRecorderBase, type BaseStep } from '../common/step-recorder-base';

// =============================================================================
// Types
// =============================================================================

/**
 * Les gestes que `tidy` sait nommer.
 *
 * Préfixés `tidy-` : les noms de `normalize` (`'combine-like-terms'`,
 * `'simplify-fraction'`) vivent dans la même table de catégories pédagogiques
 * (`pedagogical-simplify/intent-rules.ts`), et deux gestes différents ne
 * doivent pas y porter le même nom.
 *
 * `tidy-terms` est le **filet** : ce que le travail terme par terme (nombres,
 * radicaux, facteurs, signes) a changé sans qu'une seule famille puisse en
 * répondre sort encore d'un bloc — voir `soleFamilyRule` dans `collect.ts`.
 */
export type TidyRule =
	| 'tidy-terms'
	| 'tidy-fold-numbers'
	| 'tidy-extract-radicals'
	| 'tidy-power-to-root'
	| 'tidy-merge-factors'
	| 'tidy-simplify-signs'
	| 'tidy-add-fractions'
	| 'tidy-collect-like-terms'
	| 'tidy-sort-terms'
	| 'tidy-sort-numbers'
	| 'tidy-number-first'
	| 'tidy-without-i-first'
	| 'tidy-choose-unit'
	| 'tidy-write-duration';

/** Une étape de mise au propre. */
export type TidyStep = BaseStep<TidyRule>;

// =============================================================================
// Constantes
// =============================================================================

/** Ce que chaque geste dit à l'élève. */
export const TIDY_RULE_DESCRIPTIONS: Readonly<Record<TidyRule, string>> = {
	'tidy-terms': 'On met chaque terme au propre',
	'tidy-fold-numbers': 'On calcule les nombres',
	'tidy-extract-radicals': 'On extrait du radical les facteurs qui sont des carrés parfaits',
	'tidy-power-to-root': 'On écrit la puissance avec une racine carrée',
	'tidy-merge-factors': 'On regroupe les facteurs de même base',
	'tidy-simplify-signs': 'On simplifie les signes',
	'tidy-add-fractions': 'On met au même dénominateur et on calcule',
	'tidy-collect-like-terms': 'On regroupe les termes semblables',
	'tidy-sort-terms': 'On range par degré décroissant',
	'tidy-sort-numbers': 'On range les nombres',
	'tidy-number-first': 'On écrit le nombre en tête',
	'tidy-without-i-first': 'On écrit d’abord les termes sans i',
	'tidy-choose-unit': "On choisit l'unité adaptée",
	'tidy-write-duration': 'On décompose la durée en heures, minutes, secondes'
};

// =============================================================================
// Enregistreur
// =============================================================================

/**
 * Enregistre les étapes de `tidy`.
 *
 * Une étape n'est retenue que si l'écriture change — la comparaison est
 * **structurelle**, jamais par référence : reconstruire un AST rend toujours
 * un objet neuf, donc `before !== after` est vrai même quand rien n'a bougé.
 * C'est la leçon du finding F4 de la PR #379.
 */
export class TidyStepRecorder extends StepRecorderBase<TidyStep, TidyRule> {
	recordStep(
		rule: TidyRule,
		description: string,
		before: MathNode,
		after: MathNode,
		verbosityLevel: Verbosity = 'detailed'
	): void {
		this.pushStep({ id: this.nextId++, rule, description, before, after, verbosityLevel });
	}

	/** Enregistre un geste avec sa description, en allant la chercher par son nom. */
	recordRule(rule: TidyRule, before: MathNode, after: MathNode): void {
		this.recordStep(rule, TIDY_RULE_DESCRIPTIONS[rule], before, after);
	}
}

/**
 * Ce que `tidy` accepte en second argument.
 *
 * ⚠️ **Un enregistreur vaut pour UN appel.** `tidy` ajoute ses étapes à la
 * suite sans jamais vider : réutiliser la même instance sur deux expressions
 * met bout à bout deux chaînes qui ne se recollent pas. Les invariants de
 * chaîne (`étape[i].après === étape[i+1].avant`) ne valent qu'à l'intérieur
 * d'un appel.
 */
export interface TidyOptions {
	/** À qui raconter. Absent, `tidy` ne construit aucune expression en trop. */
	readonly recorder?: TidyStepRecorder;
	/**
	 * Le choix de l'unité d'une grandeur numérique (§D.3 et lot 1 des grandeurs
	 * dans `{{eval}}`, 2026-09-27) :
	 * - `'written'` (défaut, 2026-11-02) : une des unités TAPÉES, celle où la
	 *   valeur s'écrit avec le moins de chiffres (à égalité la plus petite) ;
	 *   sinon le choix scolaire, sinon l'écriture inchangée ;
	 * - `'school'` : la plus grande unité scolaire dont la valeur est ≥ 1.
	 */
	readonly unitChoice?: UnitChoice;
	/**
	 * Les hypothèses déclarées sur les variables (ADR 0012), par exemple
	 * « x non nul » (S3, chantier simplify-carte, 2026-10-23). Sans elles,
	 * `tidy` ne simplifie pas une base qui peut s'annuler (`x/x` reste) ;
	 * avec, il le fait (`x/x → 1`).
	 */
	readonly typeCtx?: TypeContext;
	/**
	 * Des expressions dont le domaine de définition est acquis (S3) : celui de
	 * `f` pour sa dérivée. Les bases qu'elles disent non nulles (argument d'un
	 * `ln`, dénominateur) se simplifient : avec `f = ln(kx)`, `k/(kx) → 1/x`.
	 */
	readonly domain?: readonly MathNode[];
	/**
	 * L'ordre des termes d'une somme (S2, chantier simplify-carte, 2026-10-23) :
	 * - `'canonical'` (défaut) : rangés (`3+2x → 2x+3`) ;
	 * - `'kept'` : l'ordre écrit, dans chaque somme, les termes semblables
	 *   regroupés à la place du premier (`1+2x+3x → 1+5x`, `3(1+x)` inchangé).
	 * L'ordre des facteurs d'un produit reste canonique dans les deux cas.
	 */
	readonly order?: TermOrder;
	/**
	 * Une durée où l'élève a tapé au moins deux de h, min, s (2026-11-02) :
	 * - `'hms'` (défaut) : écrite en h-min-s (`2[h]+30[min]` → `2[h] 30[min]`) ;
	 * - `'single'` : une seule grandeur, la règle commune (`150[min]`) — pour
	 *   qui a besoin d'UNE unité (calcul tapé par l'élève, `.convertir`).
	 */
	readonly durations?: DurationWriting;
}

/** L'écriture d'une durée tapée en plusieurs unités : h-min-s ou une seule grandeur. */
export type DurationWriting = 'hms' | 'single';

/** Les deux politiques de choix d'unité de `tidy`. */
export type UnitChoice = 'school' | 'written';

/** L'ordre des termes d'une somme : rangés, ou tels qu'écrits (S2). */
export type TermOrder = 'canonical' | 'kept';
