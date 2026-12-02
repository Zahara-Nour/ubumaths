/**
 * La lecture d'une ligne qui définit (registre-reference, étape C, PR C2 ;
 * ADR 0048) : le registre répond « ceci définit f » et n'écrit rien — c'est la
 * mémoire des objets de l'outil qui range, dans un second temps que l'outil
 * peut séparer du premier (la calculatrice demande avant de remplacer).
 *
 * La FORME du membre de gauche décide (David, 2026-12-02) :
 * - un nom seul (`a = 2`, `u_1 = 3`) ou `f(lettre libre)` (`f(x) = 2x+3`,
 *   `u(n) = 2n+1`) → la ligne définit, ou redéfinit ;
 * - `u(n+1) = … [avec u(0) = 3]` → elle définit une suite RÉCURRENTE, et
 *   `u(0) = 3`, `u_1 = 5` tapés seuls posent le premier terme d'une récurrence
 *   qui existe (PR C5) ;
 * - autre chose (`f(2) = 4`, `2a = 4`, `sin(x) = 2`) → une question ;
 * - « == » demande toujours (`a == 3`) : il ne définit jamais.
 *
 * Seule lecture de cette forme : l'Atelier (`atelier/calcul.ts`), `pnpm math`
 * (`math-terminal/session.ts`) et la porte du registre appelée avec un contexte
 * de calcul passent par elle.
 *
 * @module mathAST/cli/core/definition-line
 */

import {
	isFirstIndex,
	readFirstTermClause,
	readTermLine,
	splitFirstTerm
} from './session-sequences';

// =============================================================================
// Types
// =============================================================================

/** Le genre d'un nom déjà pris chez l'appelant. */
export type KnownKind = 'value' | 'function' | 'sequence' | 'list' | 'point' | 'curve';

/** « Cette ligne définit `name` » : ce qui est écrit, sans rien juger du contenu. */
export interface DefinitionLine {
	readonly name: string;
	/** La lettre entre parenthèses : `x` de `f(x) = …`, `n` de `u(n) = …` ; absente pour `a = …`. */
	readonly parameter?: string;
	/** Le membre de droite, tel que tapé (sans « avec u(0) = 3 » pour une récurrence). */
	readonly body: string;
	/**
	 * `u(n+1) = …` : la ligne définit une suite RÉCURRENTE (`parameter` vaut `n`,
	 * `body` est la relation) ; `first`, son premier terme écrit sur la ligne
	 * (`avec u(0) = 3`), tel que tapé.
	 */
	readonly recurrence?: { readonly first?: FirstTerm };
}

/** Le premier terme d'une récurrence : son rang (0 ou 1) et ce qui est tapé. */
export interface FirstTerm {
	readonly index: number;
	readonly term: string;
}

/** Ce que la lecture a besoin de savoir de l'appelant : une partie du contexte de calcul. */
export interface KnownNames {
	/** Tous les noms pris et leur genre, prêts ou non. */
	readonly names: ReadonlyMap<string, KnownKind>;
	/** Les valeurs prêtes, par nom (seuls les noms sont lus). */
	readonly values: ReadonlyMap<string, unknown>;
	/** Les suites récurrentes, par nom (seuls les noms sont lus) : `u(0) = 3` pose leur premier terme. */
	readonly recurrences?: ReadonlyMap<string, unknown>;
}

/** Aucun objet : lire la seule forme d'une ligne. */
export const NO_NAMES: KnownNames = { names: new Map(), values: new Map() };

export type DefinitionReading =
	| { readonly reads: 'definition'; readonly line: DefinitionLine }
	/** `u(0) = 3` tapé seul, u déjà récurrente : son premier terme. */
	| ({ readonly reads: 'first-term'; readonly name: string } & FirstTerm)
	| { readonly reads: 'refusal'; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/**
 * `f(x) = …`, `u(n) = …`, `a = …` : un nom d'une lettre (indice possible, `u_1`),
 * au plus un paramètre d'une lettre, puis « = » — ni `==` ni `=>`. Les
 * parenthèses de MathLive aussi : `f\left(x\right)=2x+3`.
 */
const DEFINITION =
	/^\s*([A-Za-z](?:_\d+)?)\s*(?:(?:\\left)?\(\s*([A-Za-z])\s*(?:\\right)?\))?\s*=(?![=>])\s*(.+)$/s;

/** `u(n+1) = …` : la relation d'une suite récurrente d'ordre 1 (décision S3). */
const RECURRENCE =
	/^\s*([A-Za-z](?:_\d+)?)\s*(?:\\left)?\(\s*n\s*\+\s*1\s*(?:\\right)?\)\s*=(?![=>])\s*(.+)$/s;

/**
 * `f(x, y) = …` : plusieurs LETTRES entre parenthèses. `f(1,5) = 2,25` n'en est
 * pas une : la virgule entre deux chiffres est décimale.
 */
const SEVERAL_VARIABLES =
	/^\s*[A-Za-z](?:_\d+)?\s*(?:\\left)?\(\s*[A-Za-z]\s*(?:[,;]\s*[A-Za-z]\s*)+(?:\\right)?\)\s*=(?![=>])/;

export const SEVERAL_VARIABLES_MESSAGE =
	'Les fonctions de plusieurs variables ne sont pas encore lues ici.';

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Lire la ligne : elle définit, elle est refusée, ou — `null` — ce n'est pas une
 * définition (une question, un calcul).
 *
 * @param known - Ce que l'appelant sait de ses objets : `names`, tous les noms pris et
 *   leur genre ; `values`, les valeurs PRÊTES (celles que le calcul lira).
 *   `f(a) = 4` quand `a` est une valeur prête et `f` une fonction : `f(a)` désigne un
 *   nombre, comme `f(2)` — une question. Quand `f` n'existe pas, ou que `a` est en
 *   attente (le calcul la lirait comme une lettre libre), la ligne reste une
 *   définition : c'est le rangement qui refuse la lettre déjà prise.
 */
export function readDefinitionLine(line: string, known: KnownNames): DefinitionReading | null {
	if (SEVERAL_VARIABLES.test(line)) return { reads: 'refusal', message: SEVERAL_VARIABLES_MESSAGE };

	// `u(n+1) = 0,5u(n) + 3 [avec u(0) = 3]` : une récurrence, son premier terme à la suite
	const recurrence = RECURRENCE.exec(line);
	if (recurrence !== null) {
		const [, name, written] = recurrence;
		const { relation, clause } = splitFirstTerm(written);
		if (clause === null) {
			return {
				reads: 'definition',
				line: { name, parameter: 'n', body: relation, recurrence: {} }
			};
		}
		const first = readFirstTermClause(clause, name);
		if (!first.ok) return { reads: 'refusal', message: first.message };
		const { index, termText } = first.value;
		return {
			reads: 'definition',
			line: {
				name,
				parameter: 'n',
				body: relation,
				recurrence: { first: { index, term: termText.trim() } }
			}
		};
	}
	// `u(0) = 3`, `u_1 = 5` quand u est une récurrence : son premier terme, au rang 0 ou 1.
	// Un autre rang, une suite explicite : un test d'égalité
	const term = readTermLine(line.trim());
	if (term !== null && isFirstIndex(term.index) && known.recurrences?.has(term.name) === true) {
		return { reads: 'first-term', name: term.name, index: term.index, term: term.termText.trim() };
	}

	const match = DEFINITION.exec(line);
	if (match === null) return null;
	const [, name, parameter, body] = match;
	if (parameter !== undefined && known.values.has(parameter)) {
		const named = known.names.get(name);
		if (named === 'function' || named === 'sequence') return null;
	}
	return {
		reads: 'definition',
		line: { name, ...(parameter !== undefined && { parameter }), body }
	};
}
