/**
 * Pedagogical Solve — Quadratic Equation Renderer
 *
 * Maps `EquationStep[]` produced by `generateQuadraticEquationSteps` into
 * `RenderedStep[]` adapted to a French SchoolLevel and verbosity. Mirrors the
 * structure of `LinearEquationRenderer` but handles the quadratic-specific
 * `EquationOperation` kinds.
 *
 * Levels supported : `lycee`, `superieur`. `primaire` and `college` are
 * refused at runtime (the second-degree formula is not in the syllabus before
 * 1ère).
 *
 * @module mathAST/pedagogical-solve/quadratic-renderer
 */

import type {
	StepRenderer,
	PedagogicalRenderOptions,
	RenderedStep,
	SchoolLevel
} from '../common/step-renderer-base';
import { toLatex, RELATION_MAP } from '../latex-generator';
import { computeNumericValue } from '../eval/numeric-value';
import { constantSign } from '../common/constant-sign';
import type { MathNode } from '../types';
import type { SignMark, SignTableGrid, SignTableRow } from './sign-table-grid';
import type { EquationStep, EquationOperation, QuadraticSchoolLevel } from './types';
import { domainDescriptionLatex } from './_helpers';

// =============================================================================
// Vocabulary tables
// =============================================================================

type TitleFn = (op: EquationOperation, step: EquationStep) => string;
type ExplanationFn = (op: EquationOperation, step: EquationStep) => string;

/** Render a MathNode to LaTeX with the implicit-mult literal space removed. */
function fmt(node: MathNode): string {
	return toLatex(node).replace(/(\d|\})\s+([a-zA-Z\\])/g, '$1$2');
}

/**
 * True when the step transforms an inequality (relation operator other than
 * `=`). Used to branch TITLES/EXPLANATIONS between equation- and inequality-
 * specific phrasing — same pattern as `linear-renderer.ts:isInequalityStep`.
 */
function isInequalityStep(step: EquationStep): boolean {
	return step.before.type === 'relation' && step.before.relation !== '=';
}

/** L'opérateur de l'étape en LaTeX (`\geqslant`…), pour la prose entre `$…$`. */
function relationLatex(step: EquationStep): string {
	return step.before.type === 'relation' ? RELATION_MAP[step.before.relation] : '=';
}

/**
 * Best-effort detection of the unknown variable name in an EquationStep —
 * walks the AST searching for a `variable` node. Falls back to `'x'`.
 */
function variableOf(step: EquationStep): string {
	const find = (n: { type: string } & object): string | null => {
		const rec = n as Record<string, unknown>;
		if (rec.type === 'variable' && typeof rec.name === 'string') return rec.name;
		for (const key of Object.keys(rec)) {
			const v = rec[key];
			if (Array.isArray(v)) {
				for (const item of v) {
					if (typeof item === 'object' && item !== null && 'type' in item) {
						const found = find(item as { type: string } & object);
						if (found) return found;
					}
				}
			} else if (typeof v === 'object' && v !== null && 'type' in v) {
				const found = find(v as { type: string } & object);
				if (found) return found;
			}
		}
		return null;
	};
	return find(step.before as { type: string } & object) ?? 'x';
}

/** Format a coefficient with surrounding parentheses for substitution display. */
function paren(node: MathNode): string {
	const latex = fmt(node);

	// ⚠️ **Un entier positif se pose nu ; tout le reste garde ses parenthèses.**
	// Elles ne sont pas décoratives : sans elles, `(-3)^2` devient `-3^2`, soit
	// −9 au lieu de 9 ; `4 \times (-6)` devient `4 \times -6` ; et `-(-3)`
	// devient `--3`. Une fraction en garde aussi — `\dfrac{1}{2}^2` élèverait
	// le seul dénominateur.
	//
	// La règle s'écrit donc en positif : on ne retire les parenthèses QUE pour
	// ce dont on est sûr, un nombre sans signe ni structure.
	return /^\d+(?:[.,]\d+)?$/.test(latex) ? latex : `\\left(${latex}\\right)`;
}

/**
 * Explication de `isolate-square`. Une équation garde la formule générale ;
 * une inéquation nomme le diviseur et dit si le sens est conservé ou retourné,
 * comme le premier degré (`divideExplanation` de `linear-renderer.ts`).
 *
 * ⚠️ Elle disait « on obtient x² = −c / a » même pour `2x^2 < 2` : un `=` que
 * l'élève ne doit pas écrire.
 */
function isolateSquareExplanation(op: EquationOperation, step: EquationStep): string {
	const generic = 'En divisant par a et en transposant, on obtient x² = −c / a.';
	if (op.kind !== 'isolate-square' || !isInequalityStep(step) || op.divisor === undefined) {
		return generic;
	}
	const result = `$${fmt(step.after)}$`;
	const divisor = `$${fmt(op.divisor)}$`;
	const divisorValue = computeNumericValue(op.divisor);
	const square = `$${variableOf(step)}^2$`;
	// Pas de terme constant à transposer quand le second membre isolé est nul.
	const transpose = computeNumericValue(op.rhs) !== 0;

	if (divisorValue === 1) {
		return transpose
			? `On transpose le terme constant : ${result}.`
			: `On lit directement ${result}.`;
	}
	const divide = `divise les deux membres par ${divisor} pour isoler ${square}`;
	const opening = transpose ? `On transpose le terme constant, puis on ${divide}` : `On ${divide}`;
	// ⚠️ `≠` n'a pas de sens à retourner : diviser par un nombre non nul le garde.
	if (step.before.type === 'relation' && step.before.relation === '!=') {
		return `${opening}. ${divisor} n’est pas nul, donc la relation $\\neq$ est préservée : ${result}.`;
	}
	if (divisorValue !== null && divisorValue < 0) {
		return `${opening}. Comme ${divisor} est négatif, l’opérateur de l’inéquation est retourné (changement de sens : < devient >, ≤ devient ≥, etc.) : ${result}.`;
	}
	return `${opening}. ${divisor} est positif, donc l’inéquation est préservée : ${result}.`;
}

/** Pick the right discriminant-comparison symbol for the supérieur narrative. */
function discriminantSymbol(numericValue: number | undefined): '>' | '=' | '<' {
	if (numericValue === undefined || numericValue === null) return '>';
	if (numericValue > 0) return '>';
	if (numericValue === 0) return '=';
	return '<';
}

// =============================================================================
// TITLES
// =============================================================================

const TITLES: Record<QuadraticSchoolLevel, Partial<Record<EquationOperation['kind'], TitleFn>>> = {
	lycee: {
		'identify-equation': (op, step) => {
			const eqType = (op as EquationOperation & { kind: 'identify-equation' }).equationType;
			if (eqType === 'rational') {
				return 'Inéquation rationnelle';
			}
			return isInequalityStep(step) ? 'Inéquation du second degré' : 'Équation du second degré';
		},
		standardize: (_op, step) =>
			isInequalityStep(step)
				? `On met l’inéquation sous la forme $ax^2 + bx + c ${relationLatex(step)} 0$`
				: 'On met l’équation sous la forme $ax^2 + bx + c = 0$',
		'identify-coefficients': () => 'On identifie les coefficients a, b et c',
		'compute-discriminant': () => 'On calcule le discriminant Δ = b² − 4ac',
		'discriminant-positive': (_op, step) =>
			isInequalityStep(step)
				? 'Δ > 0 : le polynôme admet deux racines distinctes'
				: 'Δ > 0 : deux solutions distinctes',
		'discriminant-zero': (_op, step) =>
			isInequalityStep(step)
				? 'Δ = 0 : le polynôme admet une racine double'
				: 'Δ = 0 : une solution double',
		'discriminant-negative': (_op, step) =>
			isInequalityStep(step)
				? 'Δ < 0 : le polynôme n’a pas de racine réelle'
				: 'Δ < 0 : pas de solution réelle',
		'apply-quadratic-formula': (op, step) => {
			const kind = (op as EquationOperation & { kind: 'apply-quadratic-formula' }).case;
			// Equation phrasing (preserved verbatim for snapshot stability) ; the
			// inequality context only swaps the implicit noun "solutions" → "racines"
			// inside the explanation field, not the title.
			if (kind === 'double') {
				return 'On applique la formule : x = −b / (2a)';
			}
			void step;
			return 'On applique la formule : x = (−b ± √Δ) / (2a)';
		},
		'simplify-solutions': (_op, step) =>
			isInequalityStep(step) ? 'On simplifie les racines' : 'On simplifie les solutions',
		'read-solutions': () => 'Solutions',
		'no-real-solution': () => 'Pas de solution réelle',
		'recognize-no-linear-term': () => 'Le coefficient de x est nul : on isole le carré',
		'recognize-no-constant-term': () => 'Le terme constant est nul : on factorise par x',
		'recognize-factored': (_op, step) =>
			isInequalityStep(step)
				? 'L’inéquation est déjà sous forme factorisée'
				: 'L’équation est déjà sous forme factorisée',
		'isolate-square': () => 'On isole le carré',
		'extract-square-root': () => 'On extrait la racine carrée',
		'factor-common-x': (_op, step) => `On factorise par ${variableOf(step)}`,
		'zero-product': () => 'Par la propriété du produit nul',
		'solve-each-factor': () => 'On résout chaque facteur séparément',
		'factor-gcd': (op) => {
			const g = (op as EquationOperation & { kind: 'factor-gcd' }).gcd;
			return `On divise les deux membres par ${fmt(g)} (PGCD)`;
		},
		// === Quadratic inequality kinds (palier 2b) ===
		'quadratic-sign-table': () => 'On dresse le tableau de signes',
		'inequality-conclude-quadratic': (op) => {
			const description = (op as EquationOperation & { kind: 'inequality-conclude-quadratic' })
				.solutionDescription;
			return `Solution : $S = ${domainDescriptionLatex(description)}$`;
		},
		// === Palier 2c — fast path b = 0 ===
		'inequality-conclude-from-isolated-square': (op) => {
			const description = (
				op as EquationOperation & { kind: 'inequality-conclude-from-isolated-square' }
			).solutionDescription;
			return `Solution : $S = ${domainDescriptionLatex(description)}$`;
		},
		// === Palier 3 — Rational inequality ===
		'combine-fractions': () => 'On réduit au même dénominateur',
		'identify-rational': () => 'On reconnaît la forme P(x) / Q(x)',
		'rational-domain-restriction': () =>
			'Domaine de définition : on exclut les zéros du dénominateur',
		'rational-locate-roots': () => 'Racines du numérateur et zéros du dénominateur',
		'rational-sign-table': () =>
			'On dresse le tableau de signes combiné de P(x), Q(x) et P(x)/Q(x)',
		'inequality-conclude-rational': (op) => {
			const description = (op as EquationOperation & { kind: 'inequality-conclude-rational' })
				.solutionDescription;
			return `Solution : $S = ${domainDescriptionLatex(description)}$`;
		}
	},
	superieur: {
		'identify-equation': (op, step) => {
			const eqType = (op as EquationOperation & { kind: 'identify-equation' }).equationType;
			if (eqType === 'rational') {
				return 'Inéquation rationnelle';
			}
			return isInequalityStep(step) ? 'Inéquation du second degré' : 'Équation du second degré';
		},
		standardize: () => 'Forme standard',
		'identify-coefficients': () => 'Coefficients a, b, c',
		'compute-discriminant': (op) => {
			const numeric = (op as EquationOperation & { kind: 'compute-discriminant' }).numericValue;
			const sym = discriminantSymbol(numeric);
			return `Discriminant : Δ ${sym} 0`;
		},
		// discriminant-{positive,zero,negative} : not emitted at supérieur (folded).
		'apply-quadratic-formula': () => 'Formule du second degré',
		'simplify-solutions': () => 'Simplification',
		'read-solutions': () => 'Ensemble des solutions',
		'no-real-solution': () => 'S = ∅',
		'recognize-no-linear-term': () => 'b = 0 → isoler x²',
		'recognize-no-constant-term': () => 'c = 0 → factoriser par x',
		'recognize-factored': () => 'Forme factorisée',
		'isolate-square': () => 'Isoler x²',
		'extract-square-root': () => 'Racine carrée',
		'factor-common-x': () => 'Factorisation par x',
		'zero-product': () => 'Produit nul',
		'solve-each-factor': () => 'Résolution par facteur',
		'factor-gcd': (op) => {
			const g = (op as EquationOperation & { kind: 'factor-gcd' }).gcd;
			return `Simplification (÷ ${fmt(g)})`;
		},
		// === Quadratic inequality kinds (palier 2b) ===
		'quadratic-sign-table': () => 'Tableau de signes',
		'inequality-conclude-quadratic': (op) => {
			const description = (op as EquationOperation & { kind: 'inequality-conclude-quadratic' })
				.solutionDescription;
			return `$S = ${domainDescriptionLatex(description)}$`;
		},
		// === Palier 2c — fast path b = 0 ===
		'inequality-conclude-from-isolated-square': (op) => {
			const description = (
				op as EquationOperation & { kind: 'inequality-conclude-from-isolated-square' }
			).solutionDescription;
			return `$S = ${domainDescriptionLatex(description)}$`;
		},
		// === Palier 3 — Rational inequality ===
		'combine-fractions': () => 'Réduction au même dénominateur',
		'identify-rational': () => 'P(x) / Q(x)',
		'rational-domain-restriction': () => 'Domaine',
		'rational-locate-roots': () => 'Racines & zéros',
		'rational-sign-table': () => 'Tableau de signes',
		'inequality-conclude-rational': (op) => {
			const description = (op as EquationOperation & { kind: 'inequality-conclude-rational' })
				.solutionDescription;
			return `$S = ${domainDescriptionLatex(description)}$`;
		}
	}
};

// =============================================================================
// EXPLANATIONS
// =============================================================================

const EXPLANATIONS: Record<
	QuadraticSchoolLevel,
	Partial<Record<EquationOperation['kind'], ExplanationFn>>
> = {
	lycee: {
		'identify-equation': (op, step) =>
			op.kind === 'identify-equation' && op.equationType === 'rational'
				? 'L’inconnue est au dénominateur : on étudie les signes du numérateur et du dénominateur, puis on dresse le tableau de signes pour lire la solution.'
				: isInequalityStep(step)
					? 'Une inéquation du second degré s’écrit ax² + bx + c ⊻ 0 avec a ≠ 0 (où ⊻ ∈ $\\{<, >, \\leq, \\geq, \\neq\\}$). On calcule le discriminant pour déterminer les racines, puis on dresse le tableau de signes pour lire la solution.'
					: 'Une équation du second degré s’écrit ax² + bx + c = 0 avec a ≠ 0. On va calculer le discriminant pour déterminer le nombre de solutions.',
		standardize: (_op, step) =>
			isInequalityStep(step)
				? `On déplace tous les termes dans le membre de gauche : $f(x) - g(x) ${relationLatex(step)} 0$. La nouvelle inéquation est équivalente à la précédente.`
				: 'On déplace tous les termes dans le membre de gauche : $f(x) - g(x) = 0$. La nouvelle équation est équivalente à la précédente.',
		'identify-coefficients': () =>
			'a est le coefficient de x², b celui de x, c le terme constant. Ils servent ensuite au calcul du discriminant.',
		'compute-discriminant': () =>
			'Le discriminant Δ = b² − 4ac détermine le nombre de racines réelles du polynôme : Δ > 0 (deux), Δ = 0 (une double), Δ < 0 (aucune).',
		'discriminant-positive': (_op, step) =>
			isInequalityStep(step)
				? 'Le discriminant est strictement positif : le polynôme possède deux racines réelles distinctes. Elles serviront à dresser le tableau de signes.'
				: 'Le discriminant est strictement positif : l’équation possède deux solutions réelles distinctes données par la formule quadratique.',
		'discriminant-zero': (_op, step) =>
			isInequalityStep(step)
				? 'Le discriminant est nul : le polynôme admet une racine double. Le polynôme est du signe de a sauf en cette racine, où il s’annule.'
				: 'Le discriminant est nul : l’équation possède une unique solution dite double, x = −b / (2a).',
		'discriminant-negative': (_op, step) =>
			isInequalityStep(step)
				? 'Le discriminant est strictement négatif : le polynôme n’a pas de racine réelle. Le polynôme garde un signe constant (celui de a) sur tout ℝ.'
				: 'Le discriminant est strictement négatif : l’équation n’a pas de solution réelle. Dans ℝ, S = ∅.',
		'apply-quadratic-formula': (_op, step) =>
			isInequalityStep(step)
				? 'On substitue les valeurs de a, b et Δ dans la formule pour obtenir les racines du polynôme (avant simplification).'
				: 'On substitue les valeurs de a, b et Δ dans la formule pour obtenir les solutions brutes (avant simplification).',
		'simplify-solutions': (_op, step) =>
			isInequalityStep(step)
				? 'On réduit chaque racine à sa forme canonique.'
				: 'On réduit chaque solution à sa forme canonique.',
		'read-solutions': () =>
			'On donne l’ensemble des solutions sous la forme $S = \\{ \\ldots \\}$.',
		'no-real-solution': () => 'Dans ℝ, l’équation n’admet aucune solution. On note S = ∅.',
		'factor-gcd': () =>
			'Quand les coefficients ont un facteur entier commun, on divise les deux membres par ce PGCD pour simplifier les calculs ; les solutions de l’équation simplifiée sont identiques à celles de l’équation originale.',
		'recognize-no-linear-term': (_op, step) =>
			isInequalityStep(step)
				? `Quand $b = 0$, l’inéquation s’écrit $ax^2 + c ${relationLatex(step)} 0$ : on isole $x^2$, puis on conclut sans tableau de signes.`
				: 'Quand b = 0, l’équation se réduit à ax² + c = 0 : on isole x² et on extrait la racine carrée plutôt que d’utiliser la formule générale.',
		'recognize-no-constant-term': (_op, step) =>
			isInequalityStep(step)
				? `Quand $c = 0$, $x$ est facteur commun : l’inéquation devient $x(ax + b) ${relationLatex(step)} 0$, et on étudie le signe du produit dans un tableau.`
				: 'Quand c = 0, x est facteur commun : l’équation devient x(ax + b) = 0 et on applique la propriété du produit nul.',
		'recognize-factored': () =>
			'L’équation est déjà un produit de facteurs égal à zéro : on applique directement la propriété du produit nul.',
		'isolate-square': isolateSquareExplanation,
		'extract-square-root': () =>
			'Si le second membre est positif, x = ±√(rhs) ; s’il est nul, x = 0 ; s’il est négatif, pas de solution réelle.',
		'factor-common-x': () => 'On met x en facteur : ax² + bx = x(ax + b).',
		'zero-product': () => 'Si A · B = 0, alors A = 0 ou B = 0.',
		'solve-each-factor': () =>
			'On résout indépendamment chaque équation linéaire issue du produit nul.',
		// === Quadratic inequality kinds (palier 2b) ===
		'quadratic-sign-table': () =>
			'Le tableau de signes synthétise le signe du polynôme sur chaque intervalle déterminé par les racines. Le polynôme est du signe de a à l’extérieur des racines et du signe opposé entre les racines (cas Δ > 0).',
		'inequality-conclude-quadratic': () =>
			'On lit la solution dans le tableau : on garde les intervalles où le signe satisfait l’opérateur de l’inéquation.',
		// === Palier 2c — fast paths ===
		'inequality-conclude-from-isolated-square': () =>
			'Comme x² ≥ 0 toujours, on raisonne directement sur la valeur isolée à droite : selon son signe et l’opérateur, la solution est ∅, ℝ, ou un intervalle borné par ±√k.',
		// === Palier 3 — Rational ===
		'combine-fractions': () =>
			'Pour comparer plusieurs fractions à zéro, on les réduit au même dénominateur. Le dénominateur commun est le produit des dénominateurs distincts ; chaque numérateur est ajusté en le multipliant par les dénominateurs des autres fractions.',
		'identify-rational': () =>
			'Une inéquation rationnelle s’écrit P(x)/Q(x) ⊻ 0. La fraction n’est définie que là où le dénominateur Q(x) ≠ 0.',
		'rational-domain-restriction': () =>
			'On exclut du domaine les valeurs qui annulent le dénominateur — la fraction n’y est pas définie.',
		'rational-locate-roots': () =>
			'Le numérateur s’annule en ses racines (la fraction y vaut 0, sauf si le dénominateur s’y annule aussi). Le dénominateur s’annule en ses zéros (la fraction n’y est pas définie).',
		'rational-sign-table': () =>
			'On porte le signe de P(x) et de Q(x) sur chaque intervalle, puis on en déduit le signe du quotient. Une double-barre marque les valeurs interdites.',
		'inequality-conclude-rational': () =>
			'On lit dans la dernière ligne les intervalles où le signe satisfait l’opérateur de l’inéquation, en excluant les zéros du dénominateur.'
	},
	superieur: {
		// Compact one-liners for supérieur — students at this level know the
		// algebra and only need anchor phrases.
		'compute-discriminant': () => 'Δ = b² − 4ac détermine le cardinal de l’ensemble solution.',
		'apply-quadratic-formula': () => 'Substitution dans x = (−b ± √Δ) / (2a).',
		'simplify-solutions': () => 'Réduction canonique.',
		'read-solutions': () => 'Ensemble solution.',
		'no-real-solution': () => 'Δ < 0 ⇒ S = ∅ dans ℝ.',
		'recognize-no-linear-term': (_op, step) =>
			isInequalityStep(step)
				? `$ax^2 + c ${relationLatex(step)} 0$ : on isole $x^2$.`
				: 'ax² + c = 0 ⇒ x² = −c/a.',
		'recognize-no-constant-term': (_op, step) =>
			isInequalityStep(step)
				? `$ax^2 + bx ${relationLatex(step)} 0$ : on factorise par $x$.`
				: 'ax² + bx = 0 ⇒ x(ax + b) = 0.',
		'recognize-factored': () => 'Produit de facteurs nul.',
		'zero-product': () => 'A · B = 0 ⇒ A = 0 ∨ B = 0.',
		'quadratic-sign-table': () => 'Signe(P) = signe(a) à l’extérieur des racines.',
		'inequality-conclude-quadratic': () => 'Lecture du tableau pour l’opérateur donné.',
		'inequality-conclude-from-isolated-square': () => 'x² ≥ 0 ⇒ déduction directe sans tableau.',
		// === Palier 3 — Rational ===
		'combine-fractions': () => 'Mise au même dénominateur.',
		'identify-rational': () => 'Forme P(x)/Q(x) ⊻ 0.',
		'rational-domain-restriction': () => 'Exclusion des zéros du dénominateur.',
		'rational-locate-roots': () => 'Racines (P) et zéros (Q).',
		'rational-sign-table': () => 'Signe(P/Q) = signe(P) · signe(Q) ; double-barre aux zéros de Q.',
		'inequality-conclude-rational': () => 'Lecture du tableau pour l’opérateur donné.'
	}
};

/** La grille du tableau de signes que porte l'étape, s'il y en a un. */
function signTableOf(step: EquationStep): SignTableGrid | null {
	const op = step.operation;
	if (op?.kind === 'quadratic-sign-table') return quadraticSignTableGrid(op);
	if (op?.kind === 'rational-sign-table') return rationalSignTableGrid(op);
	return null;
}

// =============================================================================
// Renderer
// =============================================================================

export class QuadraticEquationRenderer implements StepRenderer<
	EquationStep,
	PedagogicalRenderOptions
> {
	render(step: EquationStep, options: PedagogicalRenderOptions): RenderedStep {
		assertSupportedLevel(options.schoolLevel);
		const level = options.schoolLevel;

		const title = this.resolveTitle(step, level);
		const explanation =
			options.verbosity === 'detailed' ? this.resolveExplanation(step, level) : undefined;

		const expressionLatex = formatExpressionLatex(step);
		const renderedSubSteps = step.subSteps?.map((s) => this.render(s, options));

		// ⚠️ Le tableau de signes voyage aussi en DONNÉES : son `\begin{array}`
		// n'est affichable par aucun composant du dépôt (MathLive ne connaît pas
		// l'environnement). `VariationTable.svelte`, lui, dessine la grille.
		const signTable = signTableOf(step);

		const base: RenderedStep = {
			id: step.id,
			rule: step.rule,
			title,
			...(explanation !== undefined && { explanation }),
			expressionLatex,
			schoolLevel: level,
			...(signTable !== null && { signTable }),
			...(renderedSubSteps !== undefined &&
				renderedSubSteps.length > 0 && { subSteps: renderedSubSteps })
		};

		if (options.format === 'text') {
			const lines = [`[${step.id}] ${title}`, `  ${expressionLatex}`];
			if (explanation) lines.push(`  → ${explanation}`);
			return { ...base, text: lines.join('\n') };
		}

		return base;
	}

	renderAll(
		steps: readonly EquationStep[],
		options: PedagogicalRenderOptions
	): readonly RenderedStep[] {
		return steps.map((s) => this.render(s, options));
	}

	private resolveTitle(step: EquationStep, level: QuadraticSchoolLevel): string {
		const op = step.operation;
		if (op) {
			const titleFn = TITLES[level][op.kind] ?? TITLES.lycee[op.kind];
			if (titleFn) return titleFn(op, step);
		}
		return step.description;
	}

	private resolveExplanation(step: EquationStep, level: QuadraticSchoolLevel): string | undefined {
		const op = step.operation;
		if (!op) return undefined;
		const explanationFn = EXPLANATIONS[level][op.kind] ?? EXPLANATIONS.lycee[op.kind];
		return explanationFn?.(op, step);
	}
}

/**
 * Narrow `SchoolLevel` to `QuadraticSchoolLevel`. The quadratic pipeline does
 * not cover `primaire` nor `college` (the second-degree formula is not in the
 * syllabus before 1ère), so calling the renderer with either is a programmer
 * error.
 */
function assertSupportedLevel(level: SchoolLevel): asserts level is QuadraticSchoolLevel {
	if (level === 'primaire' || level === 'college') {
		throw new Error(
			`QuadraticEquationRenderer: school level '${level}' is not supported (the second-degree formula is not in the syllabus before 1ère).`
		);
	}
}

// =============================================================================
// Per-kind LaTeX formatting
// =============================================================================

/**
 * Build the LaTeX expression for a step. Branches on `operation.kind` because
 * many quadratic kinds carry side information (formula, discriminant value,
 * solution set) that needs to be displayed instead of the raw equation.
 */
function formatExpressionLatex(step: EquationStep): string {
	const op = step.operation;
	if (!op) return fmt(step.before);

	switch (op.kind) {
		// -------- Pure-label kinds : just show the equation --------
		case 'identify-equation':
		case 'recognize-no-linear-term':
		case 'recognize-no-constant-term':
		case 'discriminant-positive':
		case 'discriminant-zero':
		case 'discriminant-negative':
			return fmt(step.before);

		// -------- Equation transformation kinds (before → after) --------
		case 'standardize':
		case 'isolate-square':
		case 'factor-common-x':
		case 'factor-gcd':
			return alignedTransformation(step);

		case 'extract-square-root':
			return formatExtractSquareRoot(step, op);

		// -------- Info-rich kinds : custom rendering from operation fields --------
		case 'identify-coefficients':
			return formatIdentifyCoefficients(op);
		case 'compute-discriminant':
			return formatComputeDiscriminant(op);
		case 'apply-quadratic-formula':
			return formatApplyQuadraticFormula(op);
		case 'simplify-solutions':
			return formatSimplifySolutions(op);
		case 'read-solutions':
			return formatReadSolutions(op);
		case 'no-real-solution':
			return 'S = \\emptyset';
		case 'recognize-factored':
			return fmt(step.before);
		case 'zero-product':
			return formatZeroProduct(op);
		case 'solve-each-factor':
			return formatSolveEachFactor(op);

		// -------- Quadratic inequality kinds (palier 2b) --------
		case 'quadratic-sign-table':
			return formatSignTable(op);
		case 'inequality-conclude-quadratic':
			return formatConcludeQuadratic(op);

		// -------- Palier 2c — fast path b = 0 conclude --------
		case 'inequality-conclude-from-isolated-square':
			return formatConcludeFromIsolatedSquare(op);

		// -------- Palier 3 — Rational kinds --------
		case 'combine-fractions':
			return formatCombineFractions(op);
		case 'identify-rational':
			return formatIdentifyRational(op);
		case 'rational-domain-restriction':
			return formatDomainRestriction(op);
		case 'rational-locate-roots':
			return formatLocateRoots(op);
		case 'rational-sign-table':
			return formatRationalSignTable(op);
		case 'inequality-conclude-rational':
			return formatConcludeRational(op);

		// -------- Linear kinds (cross-pipeline misuse) — fallback to plain equation --------
		default:
			return fmt(step.before);
	}
}

/**
 * Render an aligned `before / after` block for transformation steps where
 * both sides are relations and `before !== after` structurally. Falls back to
 * a single line when either condition fails.
 */
function alignedTransformation(step: EquationStep): string {
	// Each line carries its OWN relation operator. For flip-aware steps (palier
	// 2c b=0 fast path divides by `a < 0`), the after-line uses the flipped
	// operator, while the before-line keeps the original. For non-flip steps,
	// both relations are equal and the rendering is unchanged.
	// ⚠️ L'opérateur passe par `RELATION_MAP`, comme dans `toLatex` : brut, il
	// s'écrivait `&>=` au lieu de `\geqslant`.
	const relBefore = step.before.type === 'relation' ? RELATION_MAP[step.before.relation] : '=';
	const relAfter = step.after.type === 'relation' ? RELATION_MAP[step.after.relation] : '=';
	const bL = step.before.type === 'relation' ? fmt(step.before.left) : fmt(step.before);
	const bR = step.before.type === 'relation' ? fmt(step.before.right) : '';
	const aL = step.after.type === 'relation' ? fmt(step.after.left) : fmt(step.after);
	const aR = step.after.type === 'relation' ? fmt(step.after.right) : '';

	if (bL === aL && bR === aR && relBefore === relAfter) {
		// No actual transformation — display once.
		return `${bL} ${relBefore} ${bR}`;
	}

	return [
		'\\begin{aligned}',
		`  ${bL} &${relBefore} ${bR} \\\\`,
		`  ${aL} &${relAfter} ${aR}`,
		'\\end{aligned}'
	].join(' ');
}

/** `a = …, \quad b = …, \quad c = …` */
function formatIdentifyCoefficients(
	op: EquationOperation & { kind: 'identify-coefficients' }
): string {
	return `a = ${fmt(op.a)}, \\quad b = ${fmt(op.b)}, \\quad c = ${fmt(op.c)}`;
}

/**
 * `Δ = b² − 4ac = (b)² − 4 · (a) · (c) = result`
 *
 * The substituted form uses `\left(\right)` around each coefficient to keep
 * the sign visible (negative coefficients are properly bracketed).
 */
function formatComputeDiscriminant(
	op: EquationOperation & { kind: 'compute-discriminant' }
): string {
	const substituted = `${paren(op.b)}^2 - 4 \\times ${paren(op.a)} \\times ${paren(op.c)}`;
	const result = fmt(op.discriminant);
	return `\\Delta = b^2 - 4ac = ${substituted} = ${result}`;
}

/**
 * Apply-formula : show the general formula AND the substituted form, on
 * separate lines. The simplification of the result is handled by the next
 * step (`simplify-solutions`).
 */
function formatApplyQuadraticFormula(
	op: EquationOperation & { kind: 'apply-quadratic-formula' }
): string {
	if (op.case === 'double') {
		const substituted = `\\dfrac{-${paren(op.b)}}{2 \\times ${paren(op.a)}}`;
		return [
			'\\begin{aligned}',
			'  x &= \\dfrac{-b}{2a} \\\\',
			`  &= ${substituted}`,
			'\\end{aligned}'
		].join(' ');
	}
	// ⚠️ **Les deux racines s'écrivent toutes les deux** (dit par David). L'étape
	// n'affichait qu'une ligne avec un `\pm`, juste après une étape annonçant
	// « deux solutions distinctes » : l'élève lisait deux solutions, puis une
	// seule expression. Chaque racine porte donc son indice et son signe.
	const denominator = `2 \\times ${paren(op.a)}`;
	const numerator = (sign: '-' | '+') => `-${paren(op.b)} ${sign} \\sqrt{${fmt(op.discriminant)}}`;
	return [
		'\\begin{aligned}',
		`  x_1 &= \\dfrac{-b - \\sqrt{\\Delta}}{2a} = \\dfrac{${numerator('-')}}{${denominator}} \\\\`,
		`  x_2 &= \\dfrac{-b + \\sqrt{\\Delta}}{2a} = \\dfrac{${numerator('+')}}{${denominator}}`,
		'\\end{aligned}'
	].join(' ');
}

/**
 * Display each raw solution and its simplified form, side by side. Layout
 * adapts to the cardinality (1 = double, 2 = distinct).
 */
function formatSimplifySolutions(op: EquationOperation & { kind: 'simplify-solutions' }): string {
	if (op.solutions.length === 1) {
		return `x_0 = ${fmt(op.rawSolutions[0])} = ${fmt(op.solutions[0])}`;
	}
	const lines = op.solutions.map(
		(s, i) => `  x_${i + 1} &= ${fmt(op.rawSolutions[i])} = ${fmt(s)}`
	);
	return ['\\begin{aligned}', lines.join(' \\\\\n'), '\\end{aligned}'].join(' ');
}

/** `S = \{x_1 \,;\, x_2\}` (FR convention with semicolon) — or singleton / empty. */
function formatReadSolutions(op: EquationOperation & { kind: 'read-solutions' }): string {
	if (op.solutions.length === 0) return 'S = \\emptyset';
	if (op.solutions.length === 1) {
		return `S = \\left\\{ ${fmt(op.solutions[0])} \\right\\}`;
	}
	const items = op.solutions.map(fmt).join(' \\,;\\, ');
	return `S = \\left\\{ ${items} \\right\\}`;
}

/**
 * `extract-square-root` : custom rendering — for rhs > 0 the after-equation is
 * the same as the before-equation (the operation is encoded only in the
 * `argument` field), so we synthesise `x = \pm\sqrt{rhs}` for display.
 */
function formatExtractSquareRoot(
	step: EquationStep,
	op: EquationOperation & { kind: 'extract-square-root' }
): string {
	// If the step's `after` differs from `before` (rhs == 0 case), use the
	// transformation display.
	if (step.before.type === 'relation' && step.after.type === 'relation') {
		const before = `${fmt(step.before.left)} ${step.before.relation} ${fmt(step.before.right)}`;
		const after = `${fmt(step.after.left)} ${step.after.relation} ${fmt(step.after.right)}`;
		if (before !== after) {
			return alignedTransformation(step);
		}
	}
	// Synthetic `x = \pm \sqrt{argument}` line for rhs > 0.
	return `x = \\pm \\sqrt{${fmt(op.argument)}}`;
}

/**
 * `(A) \cdot (B) = 0 \;\Longleftrightarrow\; A = 0 \;\text{ou}\; B = 0`
 *
 * Each factor is wrapped in `\left( \right)` on the product side so the
 * multiplication binds correctly when the factor is itself a sum or
 * difference (e.g. `(x − 2)(x + 3) = 0`). On the disjunction side we drop the
 * parens — `x − 2 = 0` reads cleaner than `(x − 2) = 0`.
 */
function formatZeroProduct(op: EquationOperation & { kind: 'zero-product' }): string {
	const factorsNullified = op.factors.map((f) => `${fmt(f)} = 0`).join(' \\;\\text{ou}\\; ');
	const product = op.factors.map((f) => `\\left(${fmt(f)}\\right)`).join(' \\times ');
	return `${product} = 0 \\;\\Longleftrightarrow\\; ${factorsNullified}`;
}

/** `factor_1 = 0 ⇒ x = value_1` ; one line per pair. */
function formatSolveEachFactor(op: EquationOperation & { kind: 'solve-each-factor' }): string {
	if (op.pairs.length === 0) return '';
	const lines = op.pairs.map(
		(p) => `  ${fmt(p.factor)} = 0 &\\;\\Longleftrightarrow\\; x = ${fmt(p.value)}`
	);
	return ['\\begin{aligned}', lines.join(' \\\\\n'), '\\end{aligned}'].join(' ');
}

/**
 * Format the quadratic sign table as a LaTeX `\begin{array}` block.
 *
 * Layout :
 * - Header row with `x`, then alternating roots and the labels `-\infty` /
 *   `+\infty` at the boundaries.
 * - Body row with the polynomial label on the left, then alternating signs
 *   (`+`, `-`, `0`) on the intervals and roots.
 *
 * Sign rules :
 * - 2 roots (Δ > 0) : signe(a), 0, signe(−a), 0, signe(a)
 * - 1 root (Δ = 0)  : signe(a), 0, signe(a)
 * - 0 roots (Δ < 0) : signe(a) on the whole line
 */
/**
 * Build the quadratic sign table as DATA.
 *
 * Sign rules :
 * - 2 roots (Δ > 0) : signe(a), 0, signe(−a), 0, signe(a)
 * - 1 root (Δ = 0)  : signe(a), 0, signe(a)
 * - 0 roots (Δ < 0) : signe(a) on the whole line
 *
 * ⚠️ Cette fonction est la SEULE à décider des signes du second degré : le
 * `\begin{array}` et le tableau de l'application en dérivent tous deux.
 */
export function quadraticSignTableGrid(
	op: EquationOperation & { kind: 'quadratic-sign-table' }
): SignTableGrid | null {
	// Signe de a lu sur sa VALEUR : `-\frac12` est négatif (écart V36 — la
	// lecture sur `number` / `opposite(number)` seulement le voyait positif).
	const aSignValue = constantSign(op.a);
	if (aSignValue === null || aSignValue === 0) return null;
	const aSign: '+' | '-' = aSignValue < 0 ? '-' : '+';
	const oppSign: '+' | '-' = aSign === '+' ? '-' : '+';
	const label = formatQuadraticPolynomialLabel(op);

	const sortedRoots = sortRoots(op.roots);

	// Defensive: a quadratic has at most 2 distinct roots. If a future caller
	// passes more (degree-3 extension, internal bug), refuse rather than
	// mis-dimension a table.
	if (sortedRoots.length > 2) return null;

	const points = ['-\\infty', ...sortedRoots.map((r) => fmt(r)), '+\\infty'];
	const intervals: ('+' | '-')[] =
		sortedRoots.length === 2
			? [aSign, oppSign, aSign]
			: sortedRoots.length === 1
				? [aSign, aSign]
				: [aSign];
	const marks: (SignMark | null)[] = [null, ...sortedRoots.map((): SignMark => 'zero'), null];

	return { variable: op.variable, points, rows: [{ label, intervals, marks }] };
}

/**
 * Format the quadratic sign table as a LaTeX `\begin{array}` block.
 *
 * Layout :
 * - Header row with `x`, then alternating roots and the labels `-\infty` /
 *   `+\infty` at the boundaries.
 * - Body row with the polynomial label on the left, then alternating signs
 *   (`+`, `-`, `0`) on the intervals and roots.
 */
function formatSignTable(op: EquationOperation & { kind: 'quadratic-sign-table' }): string {
	const grid = quadraticSignTableGrid(op);
	if (grid === null) {
		return `\\text{tableau de signes (${op.roots.length} racines, hors V1)}`;
	}
	return formatGridInline(grid);
}

/**
 * Render a one-row grid as the historical single-line `\begin{array}`.
 *
 * Kept byte-identical to what the quadratic formatter emitted before the grid
 * was extracted — `__tests__/sign-table-grid.test.ts` pins it.
 */
function formatGridInline(grid: SignTableGrid): string {
	const row = grid.rows[0];
	const xCells: string[] = [grid.variable];
	const bodyCells: string[] = [row.label];

	grid.points.forEach((point, index) => {
		if (index > 0) {
			xCells.push('');
			bodyCells.push(row.intervals[index - 1]);
		}
		xCells.push(point);
		const mark = row.marks[index];
		// Les bornes infinies ne portent jamais rien ; un `zero` s'écrit « 0 ».
		bodyCells.push(
			index === 0 || index === grid.points.length - 1 ? '' : mark === 'zero' ? '0' : ''
		);
	});

	// Une case vide ne produit qu'UNE espace entre ses deux `&` : la forme
	// historique s'écrivait `& &`, et `__tests__/sign-table-grid.test.ts` la
	// fige au caractère près.
	const line = (cells: readonly string[]): string =>
		cells.join(' & ').replace(/ {2,}/g, ' ').trimEnd();

	const columns = xCells.length;
	return [
		`\\begin{array}{|c|${'c'.repeat(columns - 1)}|}`,
		'\\hline',
		`${line(xCells)} \\\\`,
		'\\hline',
		`${line(bodyCells)} \\\\`,
		'\\hline',
		'\\end{array}'
	].join(' ');
}

/** `S = ]2 ; 3[` etc. — the description is computed by the inequality module. */
function formatConcludeQuadratic(
	op: EquationOperation & { kind: 'inequality-conclude-quadratic' }
): string {
	return `S = ${domainDescriptionLatex(op.solutionDescription)}`;
}

/**
 * Palier 2c — fast path conclusion when `b = 0`. Same Unicode-to-LaTeX
 * post-processing as `formatConcludeQuadratic`.
 */
function formatConcludeFromIsolatedSquare(
	op: EquationOperation & { kind: 'inequality-conclude-from-isolated-square' }
): string {
	return `S = ${domainDescriptionLatex(op.solutionDescription)}`;
}

/**
 * Build a short LaTeX label for the polynomial `ax² + bx + c` to use as the
 * row header in the sign table. Falls back to a generic `P(x)` if the
 * coefficient `a` is non-trivial enough that re-printing would clutter the
 * table.
 */
function formatQuadraticPolynomialLabel(
	op: EquationOperation & { kind: 'quadratic-sign-table' }
): string {
	// Always use the generic `P(x)` label for the table — the explicit polynomial
	// has already been displayed in earlier steps and would crowd the array.
	return `P(${op.variable})`;
}

/** Sort roots by approximate numeric value (smallest first). Uses the full
 *  `computeNumericValue` so irrational forms like `(1 + \sqrt{5}) / 2` are
 *  ordered correctly. */
function sortRoots(roots: readonly MathNode[]): MathNode[] {
	const withVals = roots.map((r) => ({
		node: r,
		value: computeNumericValue(r) ?? Number.MAX_SAFE_INTEGER
	}));
	withVals.sort((a, b) => a.value - b.value);
	return withVals.map((w) => w.node);
}

// =============================================================================
// Palier 3 — Rational inequality formatters
// =============================================================================

/** `\dfrac{P(x)}{Q(x)}` */
/**
 * Palier 3 V2 — pedagogical layout of the « réduction au même dénominateur »
 * step. Shows the original sum, then the adjusted fractions over the common
 * denominator, then the combined fraction.
 *
 * Layout :
 *   <original_term_1> + <original_term_2> + …
 *   = <adjusted_num_1>/D + <adjusted_num_2>/D + …
 *   = <combined_numerator>/D
 */
function formatCombineFractions(op: EquationOperation & { kind: 'combine-fractions' }): string {
	const lines: string[] = ['\\begin{aligned}'];
	const D = fmt(op.commonDenominator);

	// Line 1 : original sum.
	const origParts = op.originalTerms.map((t, i) => {
		const sign = t.sign === '-' ? '-' : i === 0 ? '' : '+';
		const body =
			t.denominator === null
				? fmt(t.numerator)
				: `\\dfrac{${fmt(t.numerator)}}{${fmt(t.denominator)}}`;
		return sign ? `${sign} ${body}` : body;
	});
	lines.push(`& ${origParts.join(' ')} \\\\`);

	// Line 2 : adjusted fractions, all over D (skip if there's only 1 term).
	if (op.originalTerms.length > 1) {
		const adjParts = op.originalTerms.map((t, i) => {
			const sign = t.sign === '-' ? '-' : i === 0 ? '' : '+';
			// Use the precomputed adjusted numerator from the pipeline.
			const adjNum = fmt(op.adjustedNumerators[i] ?? t.numerator);
			const body = `\\dfrac{${adjNum}}{${D}}`;
			return sign ? `${sign} ${body}` : body;
		});
		lines.push(`= & ${adjParts.join(' ')} \\\\`);
	}

	// Line 3 : combined fraction.
	lines.push(`= & \\dfrac{${fmt(op.combinedNumerator)}}{${D}}`);
	lines.push('\\end{aligned}');
	return lines.join(' ');
}

function formatIdentifyRational(op: EquationOperation & { kind: 'identify-rational' }): string {
	return `P(x) = ${fmt(op.numerator)}, \\quad Q(x) = ${fmt(op.denominator)}`;
}

/** `D = \mathbb{R} \setminus \{z_1 ; z_2\}` (or `\mathbb{R}` if no exclusions). */
function formatDomainRestriction(
	op: EquationOperation & { kind: 'rational-domain-restriction' }
): string {
	if (op.excluded.length === 0) {
		return 'D = \\mathbb{R}';
	}
	const points = op.excluded.map(fmt).join(' \\,;\\, ');
	return `D = \\mathbb{R} \\setminus \\{${points}\\}`;
}

/** Aligned-list of numerator roots and denominator zeros. */
function formatLocateRoots(op: EquationOperation & { kind: 'rational-locate-roots' }): string {
	const lines: string[] = ['\\begin{aligned}'];
	if (op.numeratorRoots.length === 0) {
		lines.push('  \\text{Racines de } P(x)\\,&: \\text{aucune (le polynôme ne s’annule pas)} \\\\');
	} else {
		const roots = op.numeratorRoots.map(fmt).join(' \\,,\\, ');
		lines.push(`  \\text{Racines de } P(x)\\,&: ${roots} \\\\`);
	}
	if (op.denominatorZeros.length === 0) {
		lines.push('  \\text{Zéros de } Q(x)\\,&: \\text{aucun}');
	} else {
		const zeros = op.denominatorZeros.map(fmt).join(' \\,,\\, ');
		lines.push(`  \\text{Zéros de } Q(x)\\,&: ${zeros}`);
	}
	lines.push('\\end{aligned}');
	return lines.join(' ');
}

/** `S = ]a ; b[ ∪ …` — same shape as `formatConcludeQuadratic`. */
function formatConcludeRational(
	op: EquationOperation & { kind: 'inequality-conclude-rational' }
): string {
	return `S = ${domainDescriptionLatex(op.solutionDescription)}`;
}

/**
 * Build the 4-row rational sign table : `x | P(x) | Q(x) | P(x)/Q(x)`.
 *
 * Sign computation : for each row, the sign at +∞ is given by the sign of the
 * leading coefficient (positive for an even-degree polynomial with positive
 * leading coef, etc.). The sign FLIPS at each root of that row's polynomial.
 * The quotient row is the product of the P and Q signs per interval, with
 * `0` at numerator roots and `||` (double-bar, undefined) at denominator zeros.
 */
/**
 * Build the rational sign table as DATA.
 *
 * ⚠️ Cette fonction est la SEULE à décider des signes d'un quotient : le
 * `\\begin{array}` et le tableau de l'application en dérivent tous deux.
 * Rend `null` quand un point critique n'est pas évaluable numériquement — le
 * tableau serait structurellement faux.
 */
export function rationalSignTableGrid(
	op: EquationOperation & { kind: 'rational-sign-table' }
): SignTableGrid | null {
	type Critical = {
		node: MathNode;
		value: number;
		isP: boolean;
		isQ: boolean;
		multP: number; // multiplicity in P (0 if not a P-root)
		multQ: number; // multiplicity in Q (0 if not a Q-zero)
	};

	// 1. Collect critical points (numerator roots + denominator zeros), tagged.
	//    Multiplicities run in parallel arrays alongside the roots/zeros lists
	//    (computed by the pipeline). A double root (mult=2) is a tangent — the
	//    polynomial's sign does not change across it ; the renderer skips the
	//    sign flip for even multiplicities.
	const criticals: Critical[] = [];
	for (let i = 0; i < op.numeratorRoots.length; i++) {
		const r = op.numeratorRoots[i];
		const v = computeNumericValue(r);
		if (v === null) return null;
		criticals.push({
			node: r,
			value: v,
			isP: true,
			isQ: false,
			multP: op.numeratorMultiplicities[i] ?? 1,
			multQ: 0
		});
	}
	for (let i = 0; i < op.denominatorZeros.length; i++) {
		const z = op.denominatorZeros[i];
		const v = computeNumericValue(z);
		if (v === null) return null;
		const m = op.denominatorMultiplicities[i] ?? 1;
		// Merge if a root and a zero coincide (rare but possible after canonicalForm).
		const same = criticals.find((c) => Math.abs(c.value - v) < 1e-9);
		if (same) {
			same.isQ = true;
			same.multQ = m;
		} else {
			criticals.push({ node: z, value: v, isP: false, isQ: true, multP: 0, multQ: m });
		}
	}
	criticals.sort((a, b) => a.value - b.value);

	// 2. Determine starting sign (at -∞) for P and Q.
	// `op.degP`/`op.degQ` are the actual polynomial degrees, distinct from the
	// number of distinct real roots (e.g. degree 2 with Δ < 0 has 0 real roots).
	const pLead = computeNumericValue(op.leadingCoefP);
	const qLead = computeNumericValue(op.leadingCoefQ);
	function signAtMinusInf(leadSign: '+' | '-', degree: number): '+' | '-' {
		// At +∞, sign = leadSign. At -∞, sign = leadSign × (-1)^degree.
		if (degree % 2 === 0) return leadSign;
		return leadSign === '+' ? '-' : '+';
	}
	const pLeadSign: '+' | '-' = pLead !== null && pLead < 0 ? '-' : '+';
	const qLeadSign: '+' | '-' = qLead !== null && qLead < 0 ? '-' : '+';
	let pSign = signAtMinusInf(pLeadSign, op.degP);
	let qSign = signAtMinusInf(qLeadSign, op.degQ);
	const flip = (s: '+' | '-'): '+' | '-' => (s === '+' ? '-' : '+');

	// 3. Walk the critical points, recording the sign on each interval and the
	//    mark carried at each point.
	const variable = op.variable;
	const points: string[] = ['-\\infty'];
	const pIntervals: ('+' | '-')[] = [];
	const qIntervals: ('+' | '-')[] = [];
	const fIntervals: ('+' | '-')[] = [];
	const pMarks: (SignMark | null)[] = [null];
	const qMarks: (SignMark | null)[] = [null];
	const fMarks: (SignMark | null)[] = [null];

	for (const c of criticals) {
		pIntervals.push(pSign);
		qIntervals.push(qSign);
		fIntervals.push(quotientSign(pSign, qSign));

		points.push(fmt(c.node));
		pMarks.push(c.isP ? 'zero' : null);
		qMarks.push(c.isQ ? 'zero' : null);
		// Le quotient porte une double barre là où Q s'annule : la valeur est
		// interdite, pas nulle.
		fMarks.push(c.isQ ? 'bar' : c.isP ? 'zero' : null);

		// Flip signs as we cross the critical point — only at odd-multiplicity
		// roots/zeros (double roots are tangents and don't change sign).
		if (c.isP && c.multP % 2 === 1) pSign = flip(pSign);
		if (c.isQ && c.multQ % 2 === 1) qSign = flip(qSign);
	}

	// Final interval to +∞
	pIntervals.push(pSign);
	qIntervals.push(qSign);
	fIntervals.push(quotientSign(pSign, qSign));
	points.push('+\\infty');
	pMarks.push(null);
	qMarks.push(null);
	fMarks.push(null);

	const rows: SignTableRow[] = [
		{ label: `P(${variable})`, intervals: pIntervals, marks: pMarks },
		{ label: `Q(${variable})`, intervals: qIntervals, marks: qMarks },
		{
			label: `\\dfrac{P(${variable})}{Q(${variable})}`,
			intervals: fIntervals,
			marks: fMarks
		}
	];

	return { variable, points, rows };
}

/**
 * Format the rational sign table as a LaTeX `\begin{array}` block.
 *
 * ⚠️ La forme produite ici est figée au caractère près par
 * `__tests__/sign-table-grid.test.ts`, spécification de colonnes comprise —
 * elle compte une colonne de moins qu'il n'y a de cases, et c'était déjà le
 * cas avant l'extraction de la grille.
 */
function formatRationalSignTable(op: EquationOperation & { kind: 'rational-sign-table' }): string {
	const grid = rationalSignTableGrid(op);
	if (grid === null) {
		return '\\text{tableau de signes (valeurs symboliques non évaluables, hors V1)}';
	}

	// Reconstituer les lignes plates attendues par le format historique :
	// `[étiquette, '', signe, marque, signe, …, signe, '']`.
	const flatten = (label: string, cells: readonly string[]): string[] => [label, ...cells];

	const xCells: string[] = [];
	const bodyCells: string[][] = grid.rows.map(() => []);
	grid.points.forEach((point, index) => {
		if (index > 0) {
			xCells.push('');
			grid.rows.forEach((row, r) => bodyCells[r].push(row.intervals[index - 1]));
		}
		xCells.push(point);
		grid.rows.forEach((row, r) => {
			const mark = row.marks[index];
			bodyCells[r].push(mark === 'zero' ? '0' : mark === 'bar' ? '||' : '');
		});
	});

	const lines = [
		flatten(grid.variable, xCells),
		...grid.rows.map((row, r) => flatten(row.label, bodyCells[r]))
	];

	const numColumns = lines[0].length;
	// ⚠️ Une colonne par case : la première (`|c|`) porte l'étiquette de ligne,
	// les autres les valeurs. La forme d'origine en déclarait UNE de moins
	// (`- 2`), ce qui laissait la dernière colonne hors spécification.
	const colSpec = '|c|' + 'c'.repeat(numColumns - 1) + '|';
	const rows = lines.map((r) => r.join(' & ')).join(' \\\\\n\\hline\n');
	return `\\begin{array}{${colSpec}}\n\\hline\n${rows} \\\\\n\\hline\n\\end{array}`;
}

/** Multiplicative sign rule : `+ * + = +`, `- * - = +`, mixed = `-`. */
function quotientSign(p: '+' | '-', q: '+' | '-'): '+' | '-' {
	return p === q ? '+' : '-';
}
