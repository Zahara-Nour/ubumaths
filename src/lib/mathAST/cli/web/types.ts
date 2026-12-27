/**
 * Web REPL Types
 *
 * Type definitions specific to the browser-based REPL interface.
 */

import type { DefinitionLine, FirstTerm } from '../core/definition-line';
import type { MathNode } from '../../types';
import type { EvalMode } from '../core/eval-state';
import type { LastAnswer } from '../core/calculation-context';
import type { RenderedStep } from '../../common/step-renderer-base';
import type { UnderCondition } from '../../pedagogical-simplify/under-condition';
import type { StatChartScene } from '../../../ubumark/utils/stat-chart-scene';

// =============================================================================
// Execution Results
// =============================================================================

/**
 * Result of executing a REPL input (command or expression).
 *
 * Contains the plain text output, with the AST and LaTeX for display.
 */
/**
 * Une grandeur d'une réponse, rangée À CÔTÉ du texte (Q-C8-6, David, 2026-12-03) :
 * l'outil qui copie une valeur (la calculatrice) la lit ici, sans redécouper `output`.
 */
export interface AnswerQuantity {
	/** Son nom stable : `mean`, `median`, `slope`, `correlation`… */
	readonly id: string;
	/** Son nom dans `output` : « Moyenne », « Coefficient directeur a ». */
	readonly label: string;
	/**
	 * Sa valeur, sans arrondi — un flottant (`0.15000000000000002`) : pour une valeur
	 * exacte, c'est `text` (ou `fraction`) qui se recopie.
	 */
	readonly value: number;
	/** Son écriture dans `output`, arrondie comme lui (`2.29`, `−0.667` au moins typographique), sans `=` ni `≈`. */
	readonly text: string;
	/** `true` : `text` est la valeur exacte (`=`) ; `false` : un arrondi (`≈`). */
	readonly exact: boolean;
	/** Sa valeur exacte en fraction (`5/2`, `-2/3`, `3`), quand le calcul est exact. */
	readonly fraction?: string;
}

/**
 * Une prévision de `.ajustement` (V188, demande de la calculatrice pour K11b), dans
 * l'ordre tapé : `x = 8` donne y (`predictedY`), `y = 40` donne x (`predictedX`).
 * `result` est `null` quand il n'y a pas de valeur (pente nulle, hors domaine,
 * trop grande) : `sentence` dit pourquoi. `sentence` = la ligne d'`output`.
 */
export interface AnswerPrediction {
	readonly axis: 'x' | 'y';
	/** La valeur donnée, telle que tapée (`8`, `5,5`, `1/3`) */
	readonly given: string;
	readonly result: AnswerQuantity | null;
	/** `true` : dans l'étendue des x du nuage ; `null` sans valeur */
	readonly interpolation: boolean | null;
	readonly sentence: string;
}

/**
 * Une ligne du tableau de `.stats` (PR C8a bis, demande de la calculatrice pour
 * K11a) : quatre grandeurs de la forme de `quantities`. La fréquence a pour
 * `value` une proportion (0.4), pour `text` un pourcentage (`40 %`), pour
 * `fraction` la proportion exacte (`2/5`).
 */
export interface FrequencyRowQuantities {
	readonly value: AnswerQuantity;
	readonly count: AnswerQuantity;
	readonly frequency: AnswerQuantity;
	readonly cumulativeCount: AnswerQuantity;
}

/**
 * Une case d'un tableau de valeurs (PR C8c) : son écriture exacte, telle que la
 * ligne tapée seule l'écrit (`1/9`, `sin(1)`), sa valeur, et l'écriture approchée
 * quand l'exacte n'est pas un décimal (`0,8415`, sans `≈`).
 */
export interface TabulationCell {
	readonly text: string;
	/** Un flottant ; `text` est la valeur à recopier. */
	readonly value: number;
	/** La valeur exacte en LaTeX, comme `answer` (`\\dfrac{1}{9}`) ; absente pour un décimal. */
	readonly latex?: string;
	/** Présente quand `text` n'est pas un décimal : l'arrondi à 4 décimales. */
	readonly approximate?: string;
	/**
	 * Une valeur sans écriture exacte (un terme de récurrence `√(u(n) + 2)`) :
	 * `text` et `approximate` disent son arrondi, sans `latex` (K10a du chantier
	 * calculatrice : la ligne écrivait `≈ 1,4142135623731 ≈ 1,4142`).
	 */
	readonly approximateOnly?: true;
}

/** Une ligne d'un tableau de valeurs : l'abscisse (ou le rang), l'image ou sa raison. */
export interface TabulationRow {
	readonly x: TabulationCell;
	/** `null` : pas de valeur ici (`1/x` en 0), `missing` dit pourquoi. */
	readonly image: TabulationCell | null;
	readonly missing?: string;
}

/**
 * Le tableau de `.tabulate` (PR C8c, Q-C8-6) : ce qui est tabulé, ses bornes telles
 * qu'à écrire (tapées, ou celles par défaut ; pas 1 s'il manque), ses lignes.
 */
export interface AnswerTabulation {
	/** `f`, `f'`, `u` */
	readonly name: string;
	readonly kind: 'function' | 'sequence';
	/** La lettre de la variable : `x` (ou celle de la fonction, `t`), `n` pour une suite. */
	readonly letter: string;
	readonly from: string;
	readonly to: string;
	readonly step: string;
	/** Le pas ne tombe pas juste : la fin écrite, que la dernière ligne n'atteint pas. */
	readonly shortOf: string | null;
	readonly rows: readonly TabulationRow[];
}

/**
 * Une coordonnée d'un point rangé (PR C10b-1) : sa valeur, et ses écritures.
 */
export interface AnswerCoordinate {
	/** Sa valeur, sans arrondi (un flottant) : pour une valeur exacte, c'est `text` ou `node` qui se recopie. */
	readonly value: number;
	/** `true` : `text`, `latex` et `node` disent la valeur exacte ; `false` : un arrondi à 4 décimales. */
	readonly exact: boolean;
	/** Son écriture de terminal, comme `quantities.text` (`2-sqrt(6)`, `-1.8414`), sans `=` ni `≈`. */
	readonly text: string;
	/** Son LaTeX : l'écriture exacte (`2 - \sqrt{6}`), ou l'approchée (`-1.8414`). */
	readonly latex: string;
	/** La valeur exacte, quand `exact` : l'arbre à afficher (la vue Graphe l'écrit en LaTeX). */
	readonly node?: MathNode;
}

/**
 * Un point d'une réponse, rangé À CÔTÉ du texte (PR C10b-1, ADR 0049, complément
 * du 2026-12-03) : la vue Graphe lit ici les points qu'elle marque, sans
 * redécouper `output`.
 */
export interface AnswerPoint {
	/** Son nom stable, dans l'ordre des abscisses : `point1`, `point2`… */
	readonly id: string;
	readonly x: AnswerCoordinate;
	readonly y: AnswerCoordinate;
	/**
	 * `.variations` (PR C10b-2) : la nature de l'extremum. Une réponse approchée
	 * (`approached`) ne dit que « local ».
	 */
	readonly extremum?: 'local_minimum' | 'local_maximum' | 'global_minimum' | 'global_maximum';
	/**
	 * `.tangent` (PR C10b-3) : la pente de la tangente en ce point (exacte, ou
	 * mesurée quand `approached`). Absente pour une tangente verticale.
	 */
	readonly slope?: AnswerCoordinate;
}

/**
 * Une asymptote de `.asymptotes` (PR C10b-4 du chantier `registre-reference`),
 * rangée pour la vue Graphe, qui la trace sans redécouper `output`.
 */
export interface AnswerAsymptote {
	readonly kind: 'vertical' | 'horizontal' | 'oblique' | 'curve';
	/**
	 * En −∞ (`left`), en +∞ (`right`) ou les deux ; pour une verticale, le côté
	 * où la limite est infinie.
	 */
	readonly side: 'left' | 'right' | 'both';
	/** Trouvée par le sondage numérique : coefficients mesurés, `latex` en ≈. */
	readonly approached: boolean;
	/**
	 * Verticale : `[x]` (une famille : sa base) ; sinon les coefficients par degré
	 * croissant, `[p, m]` pour y = m x + p — à pleine précision.
	 */
	readonly coefficients: readonly number[];
	/** L'équation : `x = 1`, `y = x + 5`, `y \approx 1.5708` (virgule à la porte). */
	readonly latex: string;
	/**
	 * Une infinité de verticales x = base + k·période (tan sans intervalle, ou
	 * trop nombreuses dans l'intervalle) : rangée seule, sans liste.
	 */
	readonly family?: {
		readonly base: number;
		readonly period: number;
		/** `\dfrac{\pi}{2} + k\pi` */
		readonly latex: string;
	};
}

export interface ReplExecutionResult {
	/** Whether execution succeeded */
	readonly success: boolean;

	/** Plain text output (always present) */
	readonly output: string;

	/** LaTeX representation for MathLive rendering */
	readonly latex?: string;

	/** Parsed AST for tree viewer */
	readonly ast?: MathNode;

	/**
	 * La **réponse brute** de la ligne, en LaTeX, seule (ni rappel de la
	 * question, ni étapes, ni valeur approchée) : `(x+1)\exponentialE^x`,
	 * `S = \left\{ -2 \,;\, 2 \right\}`, `D = \mathbb{R}`. C'est ce que
	 * l'Atelier, `pnpm math` et la calculatrice montrent tous (chantier
	 * `registre-reference`, D1) ; le corpus `tests/fixtures/mathast/registre-corpus.ts`
	 * en est le contrat. Absente : la commande n'a pas encore de réponse déclarée.
	 * Exacte dans les deux modes : le mode décimal (`.decimal`) est un choix
	 * d'affichage de l'outil, qui lit `decimal` (décision B du lot 2).
	 * ⚠️ L'égalité tapée seule (`2=2`, pas de champ) et l'expression non évaluée
	 * (`x+1` recopiée) seront tranchées par les PR suivantes du lot 2.
	 */
	readonly answer?: string;

	/**
	 * La même réponse en TEXTE, seule (`{1/3}x^3 + C`, `≈ 0.7468`) : ce qu'écrit
	 * `pnpm math`, sans formule composée (V326, V327). Seulement `.simplify`,
	 * `.taylor`, `.integrate`, dont `output` porte un rappel ou d'autres écritures.
	 */
	readonly answerText?: string;

	/**
	 * La ligne DÉFINIT un objet (`f(x) = 2x+3`, `a = 2`) : ce qu'elle écrit, lu sans
	 * rien ranger — l'outil le range dans sa mémoire des objets (PR C2, ADR 0048).
	 * Présent seulement quand la porte a reçu un contexte de calcul.
	 */
	readonly definition?: DefinitionLine;

	/**
	 * La ligne pose le PREMIER TERME d'une suite récurrente de l'appelant
	 * (`u(0) = 3`, `u_1 = 5`), lu sans rien ranger : l'outil le pose (PR C5).
	 */
	readonly firstTerm?: { readonly name: string } & FirstTerm;

	/**
	 * `.reciprocal f [sur I]` d'une fonction de l'appelant (PR C6b) : la fonction
	 * dont l'outil peut poser la carte `f⁻¹`, et l'intervalle tapé — le registre ne
	 * range aucune réciproque.
	 */
	readonly reciprocal?: { readonly base: string; readonly on?: string };

	/**
	 * Les étapes que le calcul rend avec sa réponse (`.reciprocal` : résoudre
	 * y = f(x), renommer, dire les ensembles) — PR C6b. Les autres commandes n'en
	 * rendent pas : leurs étapes sont à l'Atelier.
	 */
	readonly steps?: readonly RenderedStep[];

	/**
	 * La ligne de calcul a été lue avec le contexte de l'appelant : un appel, une
	 * dérivée ou un nom y a été remplacé (`f(x+1)` → `(x+1)^2`, PR C3). `ast` porte
	 * alors la ligne ainsi lue, pas celle qui a été tapée.
	 */
	readonly contextCalls?: true;

	/**
	 * La réponse porte sur les RANGS entiers d'une suite (`.variations u`,
	 * `.résoudre u(n) > 10`) — ou les refuse —, pas sur ℝ (PR C5) : l'Atelier
	 * l'habille autrement (les étapes sur ℝ au-dessus, la note).
	 */
	readonly onRanks?: true;

	/**
	 * Le calcul contient un terme de récurrence APPROCHÉ (V159) : `output` et
	 * `answer` le disent déjà « ≈ » (PR C5).
	 */
	readonly approximateTerms?: true;

	/**
	 * Une phrase pour l'élève, À CÔTÉ de la réponse (étape H de
	 * `registre-reference`) : l'hypothèse `avec` / `dans` ne suffit pas (« x > -1
	 * ne garantit pas x ≠ 0 : la ligne garde l'écriture. »), ne sert pas, ou
	 * manque (« On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » »).
	 */
	readonly note?: string;

	/**
	 * La simplification qui CHANGERAIT le domaine, à côté de `answer` qui le
	 * garde (`x/x` : `1`, pour x ≠ 0). Absente quand l'hypothèse de la ligne l'a
	 * permise : elle est alors la réponse.
	 */
	readonly underCondition?: UnderCondition;

	/**
	 * `.diff` : la restriction de f que l'écriture de f′ a effacée, et que
	 * `answer` dit (`.diff ln(x)` : `\dfrac{1}{x}\text{,}\quad\text{pour }x > 0`).
	 * Ses conditions (celles que l'hypothèse de la ligne ne garantit pas), et la
	 * dérivée seule. Absente : rien d'effacé, ou l'hypothèse garantit tout.
	 */
	readonly restriction?: UnderCondition;

	/**
	 * L'**écriture décimale** de la réponse d'un calcul, rendue À CÔTÉ de
	 * `answer` (décisions A et B du lot 2) : au point, en LaTeX comme `answer`
	 * (unité `\unit{…}`), sans `=` ni `≈` devant (le moins d'un négatif, lui,
	 * reste), arrondie selon Q3 (4 décimales ; `8.7700 \times 10^{9}` hors de
	 * [10⁻⁶ ; 10⁹[ ; un entier jusqu'à 15 chiffres) — `0.25`, `-3`,
	 * `0.3333~\unit{km}`. Présente dans les DEUX modes, même pour un nombre
	 * déjà écrit (`3` → `3`) et pour une écriture gardée (sans `answer`).
	 * Absente sans valeur décimale (lettres, comparaison, valeur non réelle,
	 * durée en h-min-s). L'outil pose `=` / `≈`, la virgule, le `×`.
	 */
	readonly decimal?: string;

	/** `true` : `decimal` est la valeur exacte (`=`) ; `false` : un arrondi (`≈`). Avec `decimal`. */
	readonly decimalExact?: boolean;

	/**
	 * La même valeur que `decimal`, à **pleine précision** (K0 du chantier
	 * calculatrice, Q5 de David, 2026-12-02) : au point, en LaTeX, mêmes seuils
	 * que `decimal` (entier exact jusqu'à 15 chiffres, notation scientifique hors
	 * de [10⁻⁶ ; 10⁹[) — `5.83095189484530`, `0.25`, `1099511627776`,
	 * `1.84467440737096 \times 10^{19}`, `3.33333333333333~\unit{km}`.
	 *
	 * ⚠️ **Chaque chiffre rendu est juste** (arrondi au plus proche) : 15 chiffres
	 * significatifs pour une valeur exacte (fraction), et pour une valeur où entre
	 * un flottant (fonction transcendante, puissance calculée en flottant) autant
	 * que la borne de son erreur en garantit — 15 d'ordinaire, moins quand le
	 * calcul amplifie l'erreur (`1.0000001^{1000000}` : `1.10517091`). Aucun
	 * minimum : absente si aucun chiffre n'est sûr, ou sans écriture décimale.
	 * π et e y entrent à 50 décimales (`e^{100}` : 15 chiffres justes). C'est
	 * l'outil qui choisit combien de chiffres montrer. **Sur demande seulement** :
	 * le drapeau `fullPrecision` du contexte de calcul (sa borne d'erreur relance
	 * le calcul une fois par flottant) ; une fonction à sauts (`floor`, `round`…)
	 * d'un flottant n'en a pas.
	 */
	readonly fullDecimal?: string;

	/** `true` : `fullDecimal` est la valeur exacte (`=`) ; `false` : un arrondi (`≈`). Avec `fullDecimal`. */
	readonly fullDecimalExact?: boolean;

	/**
	 * Les grandeurs de la réponse, rangées (PR C8a) : les indicateurs de `.stats`
	 * (`count`, `mean`, `median`, `q1`, `q3`, `iqr`, `d1`, `d9`, `min`, `max`,
	 * `range`, `variance`, `deviation`), la droite de `.linreg` (`slope`,
	 * `intercept`, `meanX`, `meanY`, `correlation` — celles de la droite en z ou
	 * en t avec un changement de variable). `output` ne change pas.
	 *
	 * Une loi (PR C8b) : `expectation`, `variance`, `deviation`, `probability1`,
	 * `probability2`… (dans l'ordre demandé), `intervalLow`, `intervalHigh`,
	 * `intervalProbability`, `threshold`, `thresholdProbability` ; `P(X ⩽ 3)` tapé
	 * seul : `probability1`. ⚠️ Pour une loi, `value` est la valeur MONTRÉE
	 * (arrondie quand `exact` est faux).
	 */
	readonly quantities?: readonly AnswerQuantity[];

	/**
	 * Les points de la réponse, triés par abscisse (PR C10b-1) : `.résoudre` d'une
	 * ÉQUATION à une inconnue dont l'ensemble est FINI, avec ou sans `dans`,
	 * solutions exactes ou approchées. L'abscisse est la solution ; l'ordonnée,
	 * le membre de droite quand il ne contient pas l'inconnue (`f(x) = 3` : 3),
	 * sinon le membre de gauche calculé en la solution (`f(x) = g(x)` : f(x)).
	 * Absents pour une inéquation, une famille périodique sans intervalle, une
	 * solution sous condition ou qui dépend d'un paramètre, une réponse en degrés.
	 *
	 * `.variations` (PR C10b-2) : ses extremums, triés par abscisse, chacun avec
	 * sa nature (`extremum`) ; absents quand il n'y en a aucun.
	 *
	 * `.tangent` (PR C10b-3) : un seul point, le point de contact, avec la pente
	 * (`slope`) — sans pente pour une tangente verticale (`verticalTangent`).
	 */
	readonly points?: readonly AnswerPoint[];

	/**
	 * `.variations f dans I` (PR C10b-2) : la réponse est en extremums APPROCHÉS
	 * (l'étude exacte en a manqué, ou n'a pas conclu) — pas de tableau de
	 * variations à dessiner ; `answer` dit ces extremums.
	 *
	 * `.tangent` (PR C10b-3) : la dérivée ne se calcule pas, la pente est mesurée
	 * (`y \approx x - 2`).
	 */
	readonly approached?: true;

	/**
	 * `.tangent` (PR C10b-3) : la tangente est verticale, `answer` = `x = a` ; le
	 * point de contact est rangé sans pente.
	 */
	readonly verticalTangent?: true;

	/**
	 * `.integrate f de a à b` (PR C10b-3, N3-2) : la valeur de l'intégrale,
	 * exacte (`exact`, `node`) ou approchée à 4 décimales (sans primitive connue,
	 * bornes numériques) — `value` à pleine précision dans les deux cas.
	 */
	readonly integral?: AnswerCoordinate;

	/**
	 * `.asymptotes` (PR C10b-4) : les asymptotes de la courbe, dans l'ordre de
	 * la réponse (verticales par abscisse, horizontales, obliques, courbes) ;
	 * vide pour « Aucune asymptote. ».
	 */
	readonly asymptotes?: readonly AnswerAsymptote[];

	/**
	 * `.stats` (PR C8a bis) : le tableau valeur / effectif / fréquence / effectif
	 * cumulé, une ligne par valeur, triées, valeurs égales réunies — aussi pour une
	 * liste simple (effectif 1 chacune). Absent du texte `output` (Q-C8a bis-1 (a)).
	 */
	readonly frequencyRows?: readonly FrequencyRowQuantities[];

	/** `.ajustement … ; x = 8` (V188) : les prévisions rangées, absent sans prévision. */
	readonly predictions?: readonly AnswerPrediction[];

	/**
	 * `.ajustement` sans changement de variable (lois-post-bac, L3e) : les valeurs
	 * lues, telles qu'écrites en langue interne, et les prévisions tapées — le
	 * nuage que l'Atelier dessine sous la ligne (aucun dessin sans écran).
	 */
	readonly cloud?: {
		readonly xs: readonly string[];
		readonly ys: readonly string[];
		readonly predictions: readonly { readonly axis: 'x' | 'y'; readonly value: string }[];
	};

	/**
	 * Une commande de loi (`.binomial X 10 0,3`, PR C8b) : la variable, la ligne de
	 * tête du bloc ```loi (`X ~ B(10 ; 0,3)`) et la phrase (« X suit B(10 ; 0,3) »).
	 * Le registre ne retient rien : l'outil garde `head` à côté de ses objets et le
	 * rend dans le contexte (`lawOf`), pour `P(X ⩽ 3)` tapé seul. `output` porte la
	 * phrase puis les lignes du dessin.
	 */
	readonly law?: { readonly variable: string; readonly head: string; readonly sentence: string };

	/** La scène d'une loi, pour l'outil qui dessine (PR C8b) ; ses lignes sont dans `output`. */
	readonly chart?: StatChartScene;

	/** `.tabulate` (PR C8c) : le tableau rangé, ses lignes sont aussi dans `output`. */
	readonly tabulation?: AnswerTabulation;
	/** Error details if execution failed */
	readonly error?: {
		readonly code: string;
		readonly message: string;
		readonly position?: number;
	};

	/**
	 * Le résultat exact aurait ce nombre de caractères (environ) : trop long, il garde
	 * l'écriture tapée (option A de David, 2026-10-12, seuil 1 000) — `ast` est alors
	 * l'écriture, à ne pas développer (`tidy` la recalculerait).
	 */
	readonly exactTooLong?: number;

	/**
	 * La valeur approchée d'un résultat exact (`\approx 0.7071`, `= 0.25`),
	 * pour le bouton ≈ de l'atelier — mode exact seulement
	 * (`approximation.ts`).
	 */
	readonly approximateLatex?: string;

	/** La valeur exacte d'un calcul fait en mode décimal, en LaTeX. */
	readonly exactLatex?: string;

	/**
	 * La grandeur EXACTE d'une réponse, quand l'arbre affiché en est une autre
	 * écriture (`2 h 30 min` juxtaposées) : c'est elle que « Garder » range.
	 */
	readonly quantityAst?: MathNode;

	/**
	 * Le mode que règle cette ligne (`.mode décimal`, `.exact`), avec un contexte de
	 * calcul : l'appelant le range dans sa mémoire (PR C9a). Le registre ne le garde pas.
	 */
	readonly mode?: EvalMode;

	/**
	 * La dernière réponse après cette ligne, quand elle a changé, avec un contexte de
	 * calcul : la console de l'appelant la range dans sa mémoire (PR C9a).
	 */
	readonly lastAnswer?: LastAnswer;
}
