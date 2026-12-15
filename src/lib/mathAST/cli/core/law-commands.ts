/**
 * Les commandes de lois du registre : `.binomial`, `.geometric`, `.uniform`,
 * `.exponential`, `.gaussian` (registre-reference, étape C, PR C8b ; avant :
 * `atelier/law-commands.ts` et `atelier/binomial.ts`, manche 13 et Q142), et
 * `.distribution`, la loi donnée par un tableau (K12b du chantier calculatrice).
 *
 * Chaque commande écrit le bloc ```loi correspondant et en construit la scène :
 * les MÊMES textes et les mêmes valeurs que dans une fiche, sans code de calcul
 * en double. La réponse porte la phrase (« X suit B(10 ; 0,3) »), les lignes du
 * dessin, la scène pour l'outil qui dessine, et la ligne de tête du bloc.
 *
 * Le registre ne RETIENT rien : l'outil garde la ligne de tête à côté de ses
 * objets et la rend dans le contexte de calcul (`lawOf`) — `P(X ⩽ 3)` tapé seul
 * la relit et passe par le même bloc (`lawEvent`), une seule fonction de calcul
 * (Q-C8-3, David, 2026-12-03).
 *
 * @module mathAST/cli/core/law-commands
 */

import { Fraction } from '../../../statistics/fraction';
import { parseStatChartContent } from '../../../ubumark/parser/stat-chart-parser';
import {
	buildStatChartScene,
	type IndicatorValue,
	type LawScene,
	type StatChartScene
} from '../../../ubumark/utils/stat-chart-scene';
import type { LawFrame, StatChartSpec } from '../../../ubumark/types/stat-chart';
import { approximationName } from '../../../ubumark/utils/law-approximation';
import { lawHandlesFor } from '../../../ubumark/utils/law-handles';
import { readSumLine } from '../../../ubumark/utils/law-sum';
import type { AnswerQuantity } from '../web/types';
import {
	isEventProbability,
	isTableHead,
	lawHeadSentence,
	lawMomentOf,
	lawQueriesOf,
	type LawCommandName
} from './law-lines';

// =============================================================================
// Types
// =============================================================================

export type LawCommandResult =
	| {
			readonly ok: true;
			/** La phrase : « X suit B(10 ; 0,3) » */
			readonly text: string;
			readonly chart: StatChartScene;
			readonly variable: string;
			/** La ligne de tête du bloc (`X ~ B(10 ; 0,3)`) : ce que l'outil retient */
			readonly head: string;
	  }
	| { readonly ok: false; readonly message: string };

/**
 * La valeur d'un paramètre qui n'est pas un nombre écrit (`n`, `2a`, `1/a`),
 * calculée avec le contexte de l'appelant ; `null` : pas de valeur (Q-C8-1) ;
 * `refusal` : une valeur que le bloc ne peut pas prendre (`sqrt(2)`, seulement
 * approchée : la loi l'écrirait comme exacte — revue de C8b).
 */
export type ParameterValue = (written: string) => string | null | { readonly refusal: string };

/** La tête retenue d'une variable aléatoire (`.approcher X par Z`, L1d), si elle en a une */
export type LawOf = (variable: string) => string | undefined;

/** Le refus d'un paramètre, remonté jusqu'à la porte des commandes (`lawCommand`) */
class ParameterRefused extends Error {}

/**
 * `P(X ⩽ 3)` tapé seul : la ligne de la probabilité, ou le refus. `value` : la
 * valeur que la ligne arrondit, sans arrondi (`LawScene.indicatorValues`).
 */
export type LawEventResult =
	| {
			readonly ok: true;
			readonly text: string;
			readonly value?: IndicatorValue;
			/** Une réponse de plusieurs lignes (`P(? ⩽ X ⩽ ?) = 0,95`, L1c) : une valeur par ligne */
			readonly values?: readonly IndicatorValue[];
	  }
	| { readonly ok: false; readonly message: string };

/** `P(X ⩽ 3) ; E(X)` tapé seul : les lignes, et leurs valeurs sans arrondi, ligne pour ligne */
export type LawQueriesResult =
	| { readonly ok: true; readonly text: string; readonly values: readonly IndicatorValue[] }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

const INDICATORS = 'indicateurs: espérance ; variance ; écart type';

const GEOMETRIC_EXAMPLE = '.geometrique X 0,2';
const UNIFORM_EXAMPLE = '.uniforme X 1 6 ou .uniforme X [0 ; 10]';
const EXPONENTIAL_EXAMPLE = '.exponentielle T 0,5';
const NORMAL_EXAMPLE = '.normale Y 0 1';
const BINOMIAL_EXAMPLE = '.binomiale X 10 0,3';
const DISTRIBUTION_EXAMPLE = '.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3';
const POISSON_EXAMPLE = '.poisson X 3';
const STUDENT_EXAMPLE = '.student T 10';
const CHI_SQUARED_EXAMPLE = '.khideux K 4';
const FISHER_EXAMPLE = '.fisher F 3 20';
const GAMMA_EXAMPLE = '.gamma G 2 3';
const BETA_EXAMPLE = '.bêta Y 2 5';
const HYPERGEOMETRIC_EXAMPLE = '.hypergéométrique X 32 4 5';
const APPROXIMATE_EXAMPLE = '.approcher X par N';

/** `X par N`, `T par Z` (L1d) */
const APPROXIMATE = /^([A-Z])\s+par\s+(\S+)$/;

/** La loi d'une variable de l'élève qui peut en approcher une autre : `Z ~ N(0 ; 1)` */
const APPROXIMATING_HEAD = /^[A-Z] ~ (?:N|P|T|χ²)\(/;

/** La ligne `approximation:` d'une tête retenue (L1d) */
const APPROXIMATION_LINE = /^approximation:/;

/** Un nombre écrit (`10`, `0,3`, `1/3`, `30%`, `-1`) : rien à calculer */
const WRITTEN_PARAMETER = /^[-−+]?\d+(?:[.,]\d+)?(?:\/\d+)?%?$/;

/** `X 0,2` puis, éventuellement, les options séparées par « ; » */
const ONE_PARAMETER = /^([A-Z])\s+(\S+)(?:\s+(.*))?$/;
/** `X 1 6` puis les options */
const TWO_PARAMETERS = /^([A-Z])\s+(\S+)\s+(\S+)(?:\s+(.*))?$/;
/** `X 32 4 5` puis les options (H(N ; K ; n), L4b-H) */
const THREE_PARAMETERS = /^([A-Z])\s+(\S+)\s+(\S+)\s+(\S+)(?:\s+(.*))?$/;
/** `X [0 ; 10]` puis les options : l'intervalle contient un « ; » */
const INTERVAL = /^([A-Z])\s+\[([^\]\n\r]*)\](?:\s*(.*))?$/;

/** Un intervalle mal fermé, ou des bornes séparées par « ; » sans crochets */
const BROKEN_INTERVAL = /^[A-Z]\s+(?:[[\]]|[^\s;[\]]+\s*;)|^[A-Z]\s+\S+\s+[^\s]*[[\];]/;

/** `X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3` : la variable, les valeurs, puis leurs probabilités */
const TABLE_LAW = /^([A-Z])\s+([^:]*):(.*)$/;

/** `jusqu'à 15`, apostrophe droite ou courbe */
const UP_TO = /^jusqu['’]à(?:\s+(.*))?$/i;

// =============================================================================
// Fonctions communes
// =============================================================================

/** Un saut de ligne glisserait une ligne dans le bloc (`diagramme: non`) : refusé dès l'entrée */
const SINGLE_LINE = 'Écris la commande sur une seule ligne';

/**
 * « 30 % » et « 1 / 2 » avec des espaces : comme le bloc les accepte (revue) ;
 * null si l'argument tient sur plusieurs lignes
 */
function normalizeLawArgument(argument: string): string | null {
	if (/[\r\n]/.test(argument)) return null;
	return argument
		.trim()
		.replace(/(\d)\s+%/g, '$1%')
		.replace(/(\d)\s*\/\s*(\d)/g, '$1/$2');
}

/**
 * La ligne ne se lit pas : une variable en minuscule est expliquée (revue),
 * sinon l'usage. `example` : « .binomiale X 10 0,3 ».
 */
function lawUsageError(written: string, example: string): LawCommandResult {
	if (/^[a-z]\s+\S+/.test(written)) {
		return { ok: false, message: `La variable s’écrit en majuscule : ${example}` };
	}
	return { ok: false, message: `Écris la commande ainsi : ${example}` };
}

/**
 * `.binomiale X 10 1 - p` : un paramètre calculé, écrit avec des espaces, est coupé ;
 * la suite commence par un opérateur. Le dire, plutôt que « écrire P(X ⩽ 4)… »
 * (revue de C8b) ; null sinon.
 */
function spacedParameterRefusal(rest: string | undefined): LawCommandResult | null {
	if (rest === undefined || !/^[-−+*/×÷^]/.test(rest)) return null;
	return { ok: false, message: 'Écris chaque paramètre sans espace, par exemple 1-p' };
}

/**
 * Les options de la ligne, séparées par « ; », dans l'écriture du bloc : le
 * champ écrit `P\left(X\le4\right)`, comme pour la probabilité tapée seule (L151)
 */
function lawOptions(rest: string | undefined): string[] {
	return (rest ?? '')
		.split(';')
		.map(eventText)
		.map((o) => o.trim())
		.filter((o) => o !== '');
}

/** La ligne du bloc qui dessine F à côté de la loi (L1f) */
const CDF_LINE = 'répartition: oui';

/**
 * Le bouton « Répartition » de l'Atelier (L1f-b, phase 0 § 6f) : une loi dessinée
 * sans `répartition: oui` reçoit quand même F, repliée (`cdfHidden`) — mêmes
 * lignes, même description (vérifié pour toutes les familles). Une loi qui ne
 * dessine pas F (tableau, B(100 ; 0,3) sans bâtons) reste telle quelle.
 */
function withFoldedCdf(
	lines: readonly string[],
	scene: StatChartScene,
	frame?: LawFrame
): StatChartScene {
	if (lines.includes(CDF_LINE) || scene.kind !== 'loi' || scene.cdfChart !== undefined) {
		return scene;
	}
	if (scene.densityChart === undefined && scene.chart === undefined) return scene;
	const node = parseStatChartContent('loi', [...lines, CDF_LINE].join('\n'));
	if (node.spec === null) return scene;
	const withCdf = buildStatChartScene(framed(node.spec, frame), { locale: 'fr' });
	if (withCdf.kind !== 'loi' || withCdf.cdfChart === undefined) return scene;
	return { ...withCdf, cdfHidden: true };
}

/** La ligne des probabilités du bloc */
const QUERIES_LINE = 'probabilités: ';

/**
 * Les poignées de l'aire (L1g, phase 0 § 6g) : sur la première probabilité de
 * la ligne, celle que le dessin colorie. Posées ici seulement, par les
 * commandes de loi : jamais dans un bloc de fiche (Q-L1-6). Une loi donnée par
 * un tableau (`X = 1 ; 2`) n'en a pas : sa tête tient sur deux lignes.
 */
function withHandles(lines: readonly string[], scene: StatChartScene): StatChartScene {
	if (scene.kind !== 'loi' || /^[A-Z] = /.test(lines[0])) return scene;
	const queries = lines.find((line) => line.startsWith(QUERIES_LINE));
	const first = queries?.slice(QUERIES_LINE.length).split(';')[0].trim();
	if (first === undefined || first === '') return scene;
	const handles = lawHandlesFor(lines[0], first, scene);
	return handles === undefined ? scene : { ...scene, handles };
}

/** La spec du bloc avec le cadre imposé (L1h), ou telle quelle */
function framed(spec: StatChartSpec, frame: LawFrame | undefined): StatChartSpec {
	return frame === undefined || spec.law === null ? spec : { ...spec, law: { ...spec.law, frame } };
}

/**
 * Le dessin d'une commande de loi : la scène du bloc, F repliée, les poignées,
 * et les lignes du bloc (`block`), pour le refaire sur un autre cadre (L1h)
 */
function lawChartOf(
	lines: readonly string[],
	spec: StatChartSpec,
	frame?: LawFrame
): StatChartScene {
	const chart = withHandles(
		lines,
		withFoldedCdf(lines, buildStatChartScene(framed(spec, frame), { locale: 'fr' }), frame)
	);
	return chart.kind === 'loi' ? { ...chart, block: [...lines] } : chart;
}

/**
 * Le dessin d'une commande de loi refait sur le cadre `frame` (L1h : une loi qui
 * suit un curseur s'élargit sans sauter à chaque cran), d'après ses lignes
 * (`LawScene.block`) ; `null` si elles ne se lisent plus
 */
export function lawChartFor(block: readonly string[], frame: LawFrame): LawScene | null {
	const node = parseStatChartContent('loi', block.join('\n'));
	if (node.spec === null) return null;
	const chart = lawChartOf(block, node.spec, frame);
	return chart.kind === 'loi' ? chart : null;
}

/**
 * Le bloc d'une fiche, analysé et dessiné comme tel (`lines[0]` : sa ligne de tête) : mêmes messages (sans
 * « Ligne N : »), mêmes valeurs. `text` : la ligne de l'historique, ou null
 * pour la tirer du titre du bloc (« Loi de X : G(0,2) » → « X suit G(0,2) »,
 * « … : loi uniforme sur [0 ; 10] » → « X suit la loi uniforme sur [0 ; 10] »).
 */
function runLawBlock(
	lines: readonly string[],
	variable: string,
	text: string | null,
	example: string
): LawCommandResult {
	const node = parseStatChartContent('loi', lines.join('\n'));
	if (node.spec === null) {
		const message = node.errors[0]?.message ?? `Écris la commande ainsi : ${example}`;
		return { ok: false, message: message.replace(/^Ligne \d+ : /, '') };
	}
	const chart = lawChartOf(lines, node.spec);
	// « loi uniforme sur … » : « X suit LA loi uniforme sur … »
	const name = chart.accessibleTitle.replace(/^Loi de [A-Z] : /, '').replace(/^loi /, 'la loi ');
	return { ok: true, text: text ?? `${variable} suit ${name}`, chart, variable, head: lines[0] };
}

/** Le paramètre tel que le bloc le lit : un nombre écrit, sinon sa valeur s'il en a une */
function parameter(written: string, valueOf: ParameterValue): string {
	if (WRITTEN_PARAMETER.test(written)) return written;
	const value = valueOf(written);
	if (value !== null && typeof value === 'object') throw new ParameterRefused(value.refusal);
	return value ?? written;
}

/**
 * `seuil P(X > k) ⩽ 0,05` (binomiale ; géométrique, manche 14) : la ligne du
 * bloc ; `seuil` sans valeur expliqué (revue) ; null si ce n'est pas un seuil
 */
function thresholdOption(
	option: string,
	variable: string
): { readonly line: string } | { readonly message: string } | null {
	const match = /^seuil(?:\s+(.*))?$/i.exec(option);
	if (!match) return null;
	if (match[1] === undefined || match[1].trim() === '') {
		return {
			message: `« ${option} » sans valeur : écrire par exemple seuil P(${variable} > k) ⩽ 0,05`
		};
	}
	return { line: `seuil: ${match[1].trim()}` };
}

/** Une option de probabilité (`P(X ⩽ 3)`) ; sinon null */
function query(option: string): string | null {
	return option.startsWith('P(') ? option : null;
}

// =============================================================================
// Commandes
// =============================================================================

/** `.binomiale X 10 0,3 [P(X ⩽ 4) ; intervalle 0,95 ; seuil P(X > k) ⩽ 0,05]` (Q142) */
function binomialCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	// Un saut de ligne glisserait une ligne dans le bloc (revue : injection)
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const head = TWO_PARAMETERS.exec(written);
	if (!head) return lawUsageError(written, BINOMIAL_EXAMPLE);
	const [, variable, writtenN, writtenP, rest] = head;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const n = parameter(writtenN, valueOf);
	const p = parameter(writtenP, valueOf);

	const queries: string[] = [];
	// Le diagramme en bâtons, comme les autres lois discrètes (accord de David, 2026-10-04)
	const lines = [`${variable} ~ B(${n} ; ${p})`, INDICATORS, 'diagramme: oui'];
	for (const option of lawOptions(rest)) {
		// Une option sans valeur : dire ce qui manque (revue)
		if (/^intervalle$/i.test(option)) {
			return {
				ok: false,
				message: `« ${option} » sans valeur : écrire par exemple intervalle 0,95`
			};
		}
		const threshold = thresholdOption(option, variable);
		if (threshold !== null && 'message' in threshold) {
			return { ok: false, message: threshold.message };
		}
		if (threshold !== null) lines.push(threshold.line);
		else if (option.startsWith('P(')) queries.push(option);
		else if (/^intervalle\s+/i.test(option))
			lines.push(`intervalle: ${option.replace(/^intervalle\s+/i, '')}`);
		else {
			return {
				ok: false,
				message: `« ${option} » : écrire P(${variable} ⩽ 4), intervalle 0,95 ou seuil P(${variable} > k) ⩽ 0,05`
			};
		}
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);

	// Le texte reste « X suit B(n ; p) », même pour B(1 ; p) (le titre dit « Bernoulli »)
	return runLawBlock(lines, variable, `${variable} suit B(${n} ; ${p})`, BINOMIAL_EXAMPLE);
}

/** `.geometrique X 0,2 [P(X ⩽ 3) ; P(X > 5 | X > 2) ; jusqu'à 15 ; seuil P(X > k) ⩽ 0,05]` */
function geometricCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const head = ONE_PARAMETER.exec(written);
	if (!head) return lawUsageError(written, GEOMETRIC_EXAMPLE);
	const [, variable, writtenP, rest] = head;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const p = parameter(writtenP, valueOf);

	const lines = [`${variable} ~ G(${p})`, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		const threshold = thresholdOption(option, variable);
		if (threshold !== null) {
			if ('message' in threshold) return { ok: false, message: threshold.message };
			lines.push(threshold.line);
			continue;
		}
		const upTo = UP_TO.exec(option);
		if (upTo) {
			// Une option sans valeur : dire ce qui manque (revue)
			if (upTo[1] === undefined || upTo[1].trim() === '') {
				return { ok: false, message: "« jusqu'à » sans valeur : écrire par exemple jusqu'à 15" };
			}
			lines.push(`jusqu'à: ${upTo[1].trim()}`);
		} else if (query(option)) queries.push(option);
		else {
			return {
				ok: false,
				message: `« ${option} » : écrire P(${variable} ⩽ 3), jusqu'à 15 ou seuil P(${variable} > k) ⩽ 0,05`
			};
		}
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, GEOMETRIC_EXAMPLE);
}

/** `.uniforme X 1 6 [P(…)]` (discrète) ou `.uniforme X [0 ; 10] [P(…)]` (à densité) */
function uniformCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const interval = INTERVAL.exec(written);
	if (interval) {
		const [, variable, writtenBounds, rest] = interval;
		const bounds = writtenBounds
			.split(';')
			.map((bound) => parameter(bound.trim(), valueOf))
			.join(' ; ');
		return uniformBlock(
			variable,
			[`${variable} ~ U([${bounds}])`, INDICATORS, 'répartition: oui', 'diagramme: oui'],
			rest
		);
	}
	// `[0 ; 10[`, `[0 ; 10`, `0 ; 10` : un intervalle mal écrit, pas des options (revue)
	if (BROKEN_INTERVAL.test(written)) {
		return { ok: false, message: 'écrire [0 ; 10] avec deux crochets fermés' };
	}
	const discrete = TWO_PARAMETERS.exec(written);
	if (!discrete) return lawUsageError(written, UNIFORM_EXAMPLE);
	const [, variable, writtenA, writtenB, rest] = discrete;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const a = parameter(writtenA, valueOf);
	const b = parameter(writtenB, valueOf);
	return uniformBlock(
		variable,
		[`${variable} ~ U(${a} ; ${b})`, INDICATORS, 'diagramme: oui'],
		rest
	);
}

/** Les options `P(…)` d'une loi uniforme, puis le bloc */
function uniformBlock(
	variable: string,
	lines: string[],
	rest: string | undefined
): LawCommandResult {
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 3)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, UNIFORM_EXAMPLE);
}

/** `.exponentielle T 0,5 [P(T ⩽ 2) ; P(T > 5 | T > 2)]` */
function exponentialCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const head = ONE_PARAMETER.exec(written);
	if (!head) return lawUsageError(written, EXPONENTIAL_EXAMPLE);
	const [, variable, writtenLambda, rest] = head;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const lambda = parameter(writtenLambda, valueOf);
	const lines = [`${variable} ~ E(${lambda})`, INDICATORS, 'répartition: oui', 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 2)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, EXPONENTIAL_EXAMPLE);
}

/**
 * `.poisson X 3 [P(X = 2) ; P(X > 5 | X > 2) ; jusqu'à 15]` (L1b) : X suit P(λ),
 * le diagramme en bâtons comme la loi géométrique
 */
function poissonCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const head = ONE_PARAMETER.exec(written);
	if (!head) return lawUsageError(written, POISSON_EXAMPLE);
	const [, variable, writtenLambda, rest] = head;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const lambda = parameter(writtenLambda, valueOf);
	const lines = [`${variable} ~ P(${lambda})`, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		const upTo = UP_TO.exec(option);
		if (upTo) {
			if (upTo[1] === undefined || upTo[1].trim() === '') {
				return { ok: false, message: "« jusqu'à » sans valeur : écrire par exemple jusqu'à 15" };
			}
			lines.push(`jusqu'à: ${upTo[1].trim()}`);
		} else if (query(option)) queries.push(option);
		else {
			return {
				ok: false,
				message: `« ${option} » : écrire P(${variable} ⩽ 3) ou jusqu'à 15`
			};
		}
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, POISSON_EXAMPLE);
}

/**
 * `.student T 10 [P(T ⩽ 2,228)]` et `.khideux K 4 [P(K > 9,488)]` (L1b) : une
 * loi à densité à un paramètre ν, la courbe sous la ligne. `head` : la ligne de
 * tête du bloc pour ν (`T(10)`, `χ²(4)`).
 */
function degreesCommand(
	argument: string,
	valueOf: ParameterValue,
	head: (nu: string) => string,
	example: string
): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const match = ONE_PARAMETER.exec(written);
	if (!match) return lawUsageError(written, example);
	const [, variable, writtenNu, rest] = match;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const nu = parameter(writtenNu, valueOf);
	const lines = [`${variable} ~ ${head(nu)}`, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 2)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, example);
}

/**
 * `.fisher F 3 20`, `.gamma G 2 3`, `.bêta Y 2 5` [P(F > 3,1)] (lot 4, L4b) : une
 * loi à densité à deux paramètres, la courbe sous la ligne. `head` : la ligne
 * de tête du bloc pour les deux paramètres (`F(3 ; 20)`, `Γ(2 ; 3)`, `Bêta(2 ; 5)`).
 */
function twoParametersCommand(
	argument: string,
	valueOf: ParameterValue,
	head: (first: string, second: string) => string,
	example: string
): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const match = TWO_PARAMETERS.exec(written);
	if (!match) return lawUsageError(written, example);
	const [, variable, writtenFirst, writtenSecond, rest] = match;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const first = parameter(writtenFirst, valueOf);
	const second = parameter(writtenSecond, valueOf);
	const lines = [`${variable} ~ ${head(first, second)}`, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 2)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, example);
}

/**
 * `.hypergéométrique X 32 4 5` [P(X ⩽ 1)] (lot 4, L4b-H) : H(N ; K ; n), n
 * tirages sans remise parmi N individus dont K succès ; le tableau et les
 * bâtons sous la ligne, comme `.binomiale`.
 */
function hypergeometricCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const match = THREE_PARAMETERS.exec(written);
	if (!match) return lawUsageError(written, HYPERGEOMETRIC_EXAMPLE);
	const [, variable, writtenN, writtenK, writtenDraws, rest] = match;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const [N, K, n] = [writtenN, writtenK, writtenDraws].map((p) => parameter(p, valueOf));
	const head = `${variable} ~ H(${N} ; ${K} ; ${n})`;
	const lines = [head, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 2)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	const result = runLawBlock(lines, variable, null, HYPERGEOMETRIC_EXAMPLE);
	if (!result.ok) return result;
	// La phrase de la phase 0 (§ 1) ; une seule valeur possible : dite à la fin
	const plural = (count: string, word: string) => `${count} ${word}${Number(count) > 1 ? 's' : ''}`;
	const certain = /, ([A-Z] = \d+ à coup sûr)$/.exec(result.chart.accessibleTitle);
	const text =
		`${variable} suit H(${N} ; ${K} ; ${n}) : ${plural(n, 'tirage')} sans remise parmi ` +
		`${plural(N, 'individu')} dont ${K} succès ; ${variable} compte les succès` +
		(certain === null ? '' : ` (${certain[1]})`);
	return { ...result, text };
}

/**
 * σ² écrit pour le bloc : décimal exact (`0,25`), sinon fraction (`1/9`) ;
 * `N(μ ; σ²)` est la notation du programme, la calculatrice demande σ
 */
function varianceText(sigma: Fraction): string {
	return decimalText(sigma.mul(sigma));
}

/** Une fraction écrite en décimal quand elle l'est (`0,25`), sinon `a/b` */
function decimalText(variance: Fraction): string {
	if (!variance.isDecimal()) return variance.toString();
	let places = 0;
	while (places < 40 && (variance.num * 10n ** BigInt(places)) % variance.den !== 0n) places++;
	const digits = ((variance.num * 10n ** BigInt(places)) / variance.den).toString();
	if (places === 0) return digits;
	const padded = digits.padStart(places + 1, '0');
	return `${padded.slice(0, -places)},${padded.slice(-places)}`;
}

/** `.normale Y 0 1 [P(Y ⩽ 1,96) ; P(-1,96 ⩽ Y ⩽ 1,96)]` : Y suit N(μ ; σ²), σ donné */
function normalCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const head = TWO_PARAMETERS.exec(written);
	if (!head) return lawUsageError(written, NORMAL_EXAMPLE);
	const [, variable, writtenMu, writtenSigma, rest] = head;
	const spaced = spacedParameterRefusal(rest);
	if (spaced !== null) return spaced;
	const mu = parameter(writtenMu, valueOf);
	// `√21` : la variance donnée, écrite par `Y ~ N(30 ; 21)` (outil 117, Q117-2bis)
	const byVariance = writtenSigma.startsWith('√');
	const given = Fraction.parse(
		parameter(byVariance ? writtenSigma.slice(1) : writtenSigma, valueOf)
	);
	if (given === null || given.isNegative() || given.equals(Fraction.ZERO)) {
		const name = byVariance ? 'σ²' : 'σ';
		return { ok: false, message: `${name} est un nombre strictement positif` };
	}
	const variance = byVariance ? decimalText(given) : varianceText(given);
	const lines = [`${variable} ~ N(${mu} ; ${variance})`, INDICATORS, 'diagramme: oui'];
	const queries: string[] = [];
	for (const option of lawOptions(rest)) {
		if (!query(option)) {
			return { ok: false, message: `« ${option} » : écrire P(${variable} ⩽ 1,96)` };
		}
		queries.push(option);
	}
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	return runLawBlock(lines, variable, null, NORMAL_EXAMPLE);
}

/** Les morceaux d'une liste écrite avec « ; » ; `null` si l'un est vide (`1 ; ; 3`) */
function tablePieces(written: string): string[] | null {
	const pieces = written.split(';').map((piece) => piece.trim());
	return pieces.some((piece) => piece === '') ? null : pieces;
}

/**
 * `.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3` (K12b du chantier calculatrice, Q-K12-2 (a)) :
 * la loi donnée par un tableau, posée au bloc ```loi (`X = …`, `P = …`) — le même
 * calcul que dans une fiche (`statistics/random-variable.ts`) : E, V, σ, et les refus
 * du bloc (somme ≠ 1, probabilité hors de [0 ; 1], valeur en double). Une valeur
 * calculée (`1/6`, `1-0,3`, `a`) passe par `valueOf`, comme un paramètre de loi.
 * La tête retenue tient sur deux lignes ; `P(X ⩽ 2)` et `E(X)` la relisent. Les
 * questions écrites après les probabilités (`; P(X ⩾ 2)`) passent par
 * `probabilités:` du bloc (K12c) ; la tête ne les garde pas.
 */
function distributionCommand(argument: string, valueOf: ParameterValue): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const table = TABLE_LAW.exec(written);
	if (!table) return lawUsageError(written, DISTRIBUTION_EXAMPLE);
	const [, variable, writtenValues, writtenProbabilities] = table;
	// `P = …` est la ligne des probabilités du bloc : `.loi P …` la donnerait deux fois (revue)
	if (variable === 'P') {
		return { ok: false, message: 'P est la ligne des probabilités : choisis une autre lettre' };
	}
	const values = tablePieces(writtenValues);
	const pieces = tablePieces(writtenProbabilities);
	// Après les probabilités, les questions (`; P(X ⩾ 2)`), comme pour .binomiale (K12c)
	const firstQuery = pieces?.findIndex((piece) => query(piece) !== null) ?? -1;
	const probabilities = firstQuery === -1 ? pieces : (pieces?.slice(0, firstQuery) ?? null);
	const queries = firstQuery === -1 ? [] : (pieces?.slice(firstQuery) ?? []);
	if (queries.some((piece) => query(piece) === null)) {
		return {
			ok: false,
			message: `Écris les probabilités demandées après la loi, comme ${DISTRIBUTION_EXAMPLE} ; P(X ⩾ 2)`
		};
	}
	if (values === null || probabilities === null) {
		return {
			ok: false,
			message: `Une case est vide : écris la loi ainsi : ${DISTRIBUTION_EXAMPLE}`
		};
	}
	// Le bloc d'une fiche permet « ? » (une probabilité à trouver) : rien ne s'en calcule ici
	if (probabilities.includes('?') || values.includes('?')) {
		return {
			ok: false,
			message: 'Écris chaque valeur et chaque probabilité : « ? » ne se calcule pas'
		};
	}
	const head = [
		`${variable} = ${values.map((value) => parameter(value, valueOf)).join(' ; ')}`,
		`P = ${probabilities.map((probability) => parameter(probability, valueOf)).join(' ; ')}`
	];
	const lines = [...head, INDICATORS];
	if (queries.length > 0) lines.push(`probabilités: ${queries.join(' ; ')}`);
	const outcome = runLawBlock(lines, variable, null, DISTRIBUTION_EXAMPLE);
	if (!outcome.ok) return outcome;
	const shown = head.map((line) => line.replace(/^[A-Z] = /, ''));
	return {
		...outcome,
		text: `${variable} prend les valeurs ${shown[0]} avec les probabilités ${shown[1]}`,
		head: head.join('\n')
	};
}

/**
 * `.approcher X par N | P | Z` (L1d ; phase 0, § 4) : la loi RETENUE de X, et la
 * ligne `approximation:` du bloc — N : la loi normale de même espérance et même
 * variance, P : la loi de Poisson de même espérance, Z : la loi d'une variable
 * de l'élève. La tête rendue garde la ligne : `P(X ⩽ 25)` tapé seul répond
 * avec les valeurs approchées. Une nouvelle approximation remplace l'ancienne ;
 * retaper la loi de X la retire.
 */
function approximateCommand(argument: string, lawOf: LawOf): LawCommandResult {
	const written = normalizeLawArgument(argument);
	if (written === null) return { ok: false, message: SINGLE_LINE };
	const match = APPROXIMATE.exec(written);
	if (!match) return lawUsageError(written, APPROXIMATE_EXAMPLE);
	const [, variable, target] = match;
	const head = lawOf(variable);
	if (head === undefined) {
		return {
			ok: false,
			message: `${variable} n’a pas de loi : écris d’abord sa loi, par exemple .binomiale ${variable} 100 0,3`
		};
	}
	let option: string;
	// `B` : une loi hypergéométrique par la binomiale (L4b-H) ; le bloc refuse les autres
	if (target === 'N' || target === 'P' || target === 'B') option = target;
	else if (/^[A-Z]$/.test(target)) {
		const other = lawOf(target)?.split('\n')[0];
		if (other === undefined) {
			return {
				ok: false,
				message: `${target} n’a pas de loi : approche ${variable} par N (loi normale), P (loi de Poisson), B (loi binomiale, pour une loi hypergéométrique) ou une variable aléatoire qui a déjà une loi, par exemple .approcher ${variable} par Z`
			};
		}
		if (!APPROXIMATING_HEAD.test(other)) {
			return {
				ok: false,
				message: `${lawHeadSentence(other)} : approche par une loi normale, de Poisson, de Student ou du khi-deux (une loi hypergéométrique : par B)`
			};
		}
		option = other;
	} else {
		// `par Poisson`, `par normale` : la liste des choix (phase 0, § 4)
		return {
			ok: false,
			message: `approche ${variable} par N (loi normale), P (loi de Poisson), B (loi binomiale, pour une loi hypergéométrique) ou une variable aléatoire qui a déjà une loi, par exemple .approcher ${variable} par Z`
		};
	}
	// La loi de X sans son approximation précédente, puis la nouvelle
	const law = head.split('\n').filter((line) => !APPROXIMATION_LINE.test(line));
	const kept = [...law, `approximation: ${option}`];
	// Les lois à densité de la manche 13 montrent leur fonction de répartition, comme leur commande
	const cdf = /^[A-Z] ~ (?:U\(\[|E\()/.test(law[0]) ? ['répartition: oui'] : [];
	const node = parseStatChartContent(
		'loi',
		[...kept, INDICATORS, ...cdf, 'diagramme: oui'].join('\n')
	);
	const approximation = node.spec?.law?.approximation;
	if (node.spec === null || approximation === undefined) {
		const message = node.errors[0]?.message ?? `Écris la commande ainsi : ${APPROXIMATE_EXAMPLE}`;
		return { ok: false, message: message.replace(/^Ligne \d+ : (?:approximation : )?/, '') };
	}
	const chart = buildStatChartScene(node.spec, { locale: 'fr' });
	return {
		ok: true,
		text: `${lawHeadSentence(law.join('\n'))}, approchée par ${approximationName(approximation, 'fr')}`,
		chart,
		variable,
		head: kept.join('\n')
	};
}

// =============================================================================
// Somme de deux variables (L1e)
// =============================================================================

/** La tête retenue d'une somme : `S = X + Y`, puis les lois de X et de Y */
const SUM_HEAD = /^[A-Z] = [A-Z] \+ [A-Z]\n/;

/** La tête d'un tableau retenue (`X = 1 ; 2` puis `P = …`) */
const TABLE_HEAD_LINES = /^([A-Z]) = (.*)\nP = (.*)$/;

/**
 * La ligne du bloc qui pose la loi d'un opérande, d'après sa tête retenue : la
 * loi seule, sans approximation ; un tableau sur une ligne
 * (`X = 1 ; 2 : 0,5 ; 0,5`) ; refus pour une somme (trois variables : pas encore)
 */
function operandLine(variable: string, head: string): string | { readonly refusal: string } {
	if (SUM_HEAD.test(head)) {
		return {
			refusal: `${variable} est déjà une somme : la somme de trois variables n’est pas encore prise en charge`
		};
	}
	const law = head
		.split('\n')
		.filter((line) => !APPROXIMATION_LINE.test(line))
		.join('\n');
	const table = TABLE_HEAD_LINES.exec(law);
	return table === null ? law : `${table[1]} = ${table[2]} : ${table[3]}`;
}

/**
 * `S = X + Y` dans l'Atelier (L1e ; phase 0, § 5) : X et Y ont une loi retenue ;
 * le bloc ```loi de la somme (`S = X + Y` puis les deux lois) la calcule, et sa
 * tête est ce que l'Atelier retient — `P(S ⩽ 7)`, `E(S)` la relisent. La phrase
 * dit toujours que X et Y sont supposées indépendantes.
 */
export function lawSum(line: string, lawOf: LawOf): LawCommandResult {
	const sum = readSumLine(line);
	if (sum === null) return { ok: false, message: 'Écris la somme ainsi : S = X + Y' };
	const operands: string[] = [];
	for (const letter of new Set([sum.left, sum.right])) {
		const head = lawOf(letter);
		if (head === undefined) {
			return {
				ok: false,
				message: `${letter} n’a pas de loi : écris d’abord sa loi, par exemple .uniforme ${letter} 1 6`
			};
		}
		const operand = operandLine(letter, head);
		if (typeof operand !== 'string') return { ok: false, message: operand.refusal };
		operands.push(operand);
	}
	const written = `${sum.variable} = ${sum.left} + ${sum.right}`;
	// `S = X + X` : le bloc refuse (une seule loi suffit à le dire)
	const head = [written, ...operands, ...(operands.length === 1 ? operands : [])].join('\n');
	const lines = [head, INDICATORS, 'diagramme: oui'];
	const node = parseStatChartContent('loi', lines.join('\n'));
	if (node.spec === null || node.spec.law === null) {
		const message = node.errors[0]?.message ?? 'Écris la somme ainsi : S = X + Y';
		return { ok: false, message: message.replace(/^Ligne \d+ : /, '') };
	}
	const law = node.spec.law;
	const chart = withFoldedCdf(lines, buildStatChartScene(node.spec, { locale: 'fr' }));
	const independent = `${written}, ${sum.left} et ${sum.right} supposées indépendantes`;
	const family = law.sum?.family ?? null;
	const values = law.values;
	const text =
		family !== null
			? `${independent} : ${sum.variable} suit ${family}`
			: `${independent} : ${sum.variable} prend ${values.length} valeurs, de ${values[0]} à ${values[values.length - 1]}`;
	return { ok: true, text, chart, variable: sum.variable, head };
}

// =============================================================================
// La porte des commandes de lois
// =============================================================================

const COMMANDS: Readonly<
	Record<
		LawCommandName,
		(argument: string, valueOf: ParameterValue, lawOf: LawOf) => LawCommandResult
	>
> = {
	binomial: binomialCommand,
	geometric: geometricCommand,
	uniform: uniformCommand,
	exponential: exponentialCommand,
	gaussian: normalCommand,
	distribution: distributionCommand,
	poisson: poissonCommand,
	student: (argument, valueOf) =>
		degreesCommand(argument, valueOf, (nu) => `T(${nu})`, STUDENT_EXAMPLE),
	chisquared: (argument, valueOf) =>
		degreesCommand(argument, valueOf, (nu) => `χ²(${nu})`, CHI_SQUARED_EXAMPLE),
	fisher: (argument, valueOf) =>
		twoParametersCommand(argument, valueOf, (d1, d2) => `F(${d1} ; ${d2})`, FISHER_EXAMPLE),
	gamma: (argument, valueOf) =>
		twoParametersCommand(argument, valueOf, (k, lambda) => `Γ(${k} ; ${lambda})`, GAMMA_EXAMPLE),
	beta: (argument, valueOf) =>
		twoParametersCommand(argument, valueOf, (a, b) => `Bêta(${a} ; ${b})`, BETA_EXAMPLE),
	hypergeometric: hypergeometricCommand,
	approximate: (argument, _valueOf, lawOf) => approximateCommand(argument, lawOf)
};

/**
 * Une commande de loi : la phrase, la scène du bloc, la ligne de tête à retenir
 * — ou le refus. `valueOf` : la valeur d'un paramètre qui n'est pas un nombre
 * écrit (`.binomial X n p`, Q-C8-1) ; sans valeur, le paramètre reste tel quel
 * et le bloc dit lui-même ce qu'il attend. `lawOf` : les lois retenues de
 * l'appelant (`.approcher X par N`, L1d).
 */
export function lawCommand(
	name: LawCommandName,
	argument: string,
	valueOf: ParameterValue = () => null,
	lawOf: LawOf = () => undefined
): LawCommandResult {
	try {
		return COMMANDS[name](argument, valueOf, lawOf);
	} catch (refused) {
		if (refused instanceof ParameterRefused) return { ok: false, message: refused.message };
		throw refused;
	}
}

// =============================================================================
// Probabilité tapée seule (2026-10-09)
// =============================================================================

/**
 * `P(X\leqslant 3)`, `P\left(X<=3\right)`, `P(T ⩽ 1{,}5)` : l'écriture du bloc
 * (`⩽ ⩾ < > =`, `|`, virgule décimale, moins ASCII)
 */
function eventText(input: string): string {
	return input
		.trim()
		.replace(/\\(?:left|right)/g, '')
		.replace(/\\(?:leqslant|leq|le)(?![a-zA-Z])/g, '⩽')
		.replace(/\\(?:geqslant|geq|ge)(?![a-zA-Z])/g, '⩾')
		.replace(/\\lt(?![a-zA-Z])/g, '<')
		.replace(/\\gt(?![a-zA-Z])/g, '>')
		.replace(/\\(?:mid|vert|lvert|rvert)(?![a-zA-Z])/g, '|')
		.replace(/\\[,;:! ]/g, ' ')
		.replace(/\{,\}/g, ',')
		.replace(/[−–]/g, '-')
		.replace(/≤|<=/g, '⩽')
		.replace(/≥|>=/g, '⩾')
		.replace(/^P\s*\(/, 'P(')
		.replace(/\s+/g, ' ');
}

/** Les formes d'événement que lisent les lois, pour la variable `v` */
function eventShapes(v: string): RegExp[] {
	const n = String.raw`-?\d+(?:[.,]\d+)?`;
	const op = '(?:⩽|⩾|<|>|=)';
	const s = ' ?';
	// X ⩽ a ou a ⩽ X ⩽ b : de part et d'autre du « sachant que » (2026-10-09)
	const side = `(?:${v}${s}${op}${s}${n}|${n}${s}${op}${s}${v}${s}${op}${s}${n})`;
	return [
		`^P\\(${s}${v}${s}${op}${s}${n}${s}\\)$`,
		`^P\\(${s}${n}${s}${op}${s}${v}${s}${op}${s}${n}${s}\\)$`,
		`^P\\(${s}${side}${s}\\|${s}${side}${s}\\)$`,
		`^P\\(${s}\\|${s}${v}${s}(?:[-+]${s}\\d+(?:[.,]\\d+)?${s})?\\|${s}${op}${s}${n}${s}\\)$`,
		// Les quantiles (L1c) : `P(X ⩽ ?) = 0,95`, `P(? ⩽ X ⩽ ?) = 0,95` ; le bloc refuse en
		// français ce qui ne se lit pas (`P(X = ?)`, un seul « ? » dans un encadrement)
		`^P\\([^()]*\\?[^()]*\\)${s}=${s}\\S.*$`
	].map((source) => new RegExp(source));
}

/**
 * `P(X ⩽ 3)` tapé seul : relit la loi RETENUE de X (`lawOf`, chez l'appelant) et passe par le
 * même bloc ```loi que la ligne de la loi — même texte, mêmes valeurs. Sans
 * loi : le refus dit comment en définir une.
 */
export function lawEvent(
	lawOf: (variable: string) => string | undefined,
	input: string
): LawEventResult {
	// Un saut de ligne ou un « ; » glisserait une ligne ou une probabilité de plus dans le bloc
	if (/[\r\n;]/.test(input)) {
		return { ok: false, message: 'Écris une seule probabilité, par exemple P(X ⩽ 3)' };
	}
	const event = eventText(input);
	const variable = /[A-Z]/.exec(event.slice(2))?.[0];
	if (variable === undefined) {
		// `P(x ⩽ 3)` : une minuscule n'est pas une variable aléatoire (revue)
		const lower = /[a-z]/.exec(event.slice(2))?.[0];
		return {
			ok: false,
			message:
				lower === undefined
					? 'Écris la probabilité ainsi : P(X ⩽ 3)'
					: `${lower} n’a pas de loi : une variable aléatoire s’écrit en majuscule, par exemple P(${lower.toUpperCase()} ⩽ 3)`
		};
	}
	const head = lawOf(variable);
	if (head === undefined) return { ok: false, message: noLawMessage(variable) };
	// `P(2X ⩽ 3)`, `P(X² ⩽ 4)` : hors des formes que lisent les lois (revue) ; une loi
	// donnée par un tableau a ses formes à elle, que son bloc dit (K12c)
	if (!isTableHead(head) && !eventShapes(variable).some((shape) => shape.test(event))) {
		const v = variable;
		return {
			ok: false,
			message: `Seuls les événements de la forme P(${v} ⩽ a), P(a ⩽ ${v} ⩽ b), P(|${v} − m| ⩽ a) et P(A | B) (par exemple P(${v} > a | ${v} > b)) sont pris en charge.`
		};
	}
	const node = parseStatChartContent(
		'loi',
		[head, 'indicateurs: aucun', `probabilités: ${event}`].join('\n')
	);
	if (node.spec === null) {
		const message = node.errors[0]?.message ?? 'Écris la probabilité ainsi : P(X ⩽ 3)';
		return { ok: false, message: message.replace(/^Ligne \d+ : (?:probabilités : )?/, '') };
	}
	const scene = buildStatChartScene(node.spec, { locale: 'fr' });
	const last = scene.indicators.length - 1;
	const line = scene.indicators[last];
	if (line === undefined) return { ok: false, message: 'Écris la probabilité ainsi : P(X ⩽ 3)' };
	const values = scene.kind === 'loi' ? scene.indicatorValues : undefined;
	// `indicateurs: aucun` : toutes les lignes répondent à la question (deux pour
	// `P(? ⩽ X ⩽ ?) = 0,95`, L1c) ; une loi uniforme ou géométrique écrit E(X) d'office
	if (event.includes('?') && scene.indicators.length > 1) {
		const lines = scene.indicators.slice(-quantileLineCount(event));
		return {
			ok: true,
			text: lines.join('\n'),
			values: lines.map((_, i) => values?.[last - lines.length + 1 + i] ?? null)
		};
	}
	// Une loi approchée (L1d) : la probabilité, puis ses lignes approchées
	const first = scene.indicators.findLastIndex((shown) => shown.startsWith('P('));
	if (APPROXIMATED.test(head) && first !== -1 && first < last) {
		const lines = scene.indicators.slice(first);
		return {
			ok: true,
			text: lines.join('\n'),
			values: lines.map((_, i) => values?.[first + i] ?? null)
		};
	}
	const value = values?.[last];
	return { ok: true, text: line, ...(value !== undefined && { value }) };
}

/** La tête retenue d'une loi approchée (L1d) */
const APPROXIMATED = /\napproximation:/;

/** Les lignes d'un quantile : deux pour `P(? ⩽ X ⩽ ?) = 0,95` (la règle sous la réponse), sinon une */
function quantileLineCount(event: string): number {
	return /^P\(\s*\?/.test(event) ? 2 : 1;
}

/** Le refus d'une question sur une variable sans loi retenue */
function noLawMessage(variable: string): string {
	return `${variable} n’a pas de loi : définis-la avec une commande de loi (.binomiale, .geometrique, .uniforme, .exponentielle, .normale, .poisson, .student, .khideux, .fisher, .gamma, .bêta, .hypergéométrique, .loi), par exemple .normale ${variable} 0 1`;
}

/** L'indicateur du bloc ```loi de chaque grandeur tapée seule */
const MOMENT_INDICATORS: Readonly<Record<'E' | 'V' | 'σ', string>> = {
	E: 'espérance',
	V: 'variance',
	σ: 'écart type'
};

/**
 * `E(X)`, `V(X)`, `σ(X)` tapé seul (V187, 2026-12-04) : relit la loi RETENUE de X
 * et passe par le même bloc ```loi — la ligne de la carte de la loi
 * (`E(X) = 3`). Sans loi : le même refus que `P(X ⩽ 3)`.
 */
export function lawMoment(
	lawOf: (variable: string) => string | undefined,
	input: string
): LawEventResult {
	const moment = lawMomentOf(input);
	if (moment === null) return { ok: false, message: 'Écris la grandeur ainsi : E(X)' };
	const head = lawOf(moment.variable);
	if (head === undefined) return { ok: false, message: noLawMessage(moment.variable) };
	const node = parseStatChartContent(
		'loi',
		[head, `indicateurs: ${MOMENT_INDICATORS[moment.letter]}`].join('\n')
	);
	const scene = node.spec === null ? null : buildStatChartScene(node.spec, { locale: 'fr' });
	const line = scene?.indicators[0];
	if (scene === null || line === undefined) {
		return {
			ok: false,
			message:
				node.errors[0]?.message.replace(/^Ligne \d+ : /, '') ?? 'Écris la grandeur ainsi : E(X)'
		};
	}
	const value = scene.kind === 'loi' ? scene.indicatorValues?.[0] : undefined;
	return { ok: true, text: line, ...(value !== undefined && { value }) };
}

/**
 * `P(X ⩽ 3) ; P(X ⩽ 4) ; E(X)` tapé seul (V191, 2026-12-04) : chaque question
 * répond sur sa ligne, comme après la commande de la loi. Le premier refus
 * l'emporte.
 */
export function lawQueries(
	lawOf: (variable: string) => string | undefined,
	input: string
): LawQueriesResult {
	const pieces = lawQueriesOf(input);
	if (pieces === null) return { ok: false, message: 'Écris la probabilité ainsi : P(X ⩽ 3)' };
	const lines: string[] = [];
	const values: IndicatorValue[] = [];
	for (const piece of pieces) {
		const answer = isEventProbability(piece) ? lawEvent(lawOf, piece) : lawMoment(lawOf, piece);
		if (!answer.ok) return answer;
		lines.push(answer.text);
		values.push(...(answer.values ?? [answer.value ?? null]));
	}
	return { ok: true, text: lines.join('\n'), values };
}

// =============================================================================
// Grandeurs rangées (Q-C8-6)
// =============================================================================

const MOMENT_IDS: Readonly<Record<string, string>> = {
	E: 'expectation',
	V: 'variance',
	σ: 'deviation'
};

/** Un nombre écrit par le bloc : `3`, `2,1`, `−1,96`, `1 000` */
const SHOWN_NUMBER = /^[-−]?\d[\d\s\u202f\u00a0]*(?:,\d+)?$/;
const SHOWN_FRACTION = /^[-−]?\d+\/\d+$/;
/** Une petite probabilité écrite par le bloc : `6,2 × 10⁻¹⁶` (L1b) */
const SHOWN_SCIENTIFIC = /^(\d+(?:,\d+)?) × 10(⁻?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)$/;
const SUPERSCRIPT_DIGITS = '⁰¹²³⁴⁵⁶⁷⁸⁹';

function numberOf(shown: string): number {
	const scientific = SHOWN_SCIENTIFIC.exec(shown);
	if (scientific !== null) {
		const exponent = [...scientific[2]]
			.map((c) => (c === '⁻' ? '-' : String(SUPERSCRIPT_DIGITS.indexOf(c))))
			.join('');
		return Number(`${scientific[1].replace(',', '.')}e${exponent}`);
	}
	return Number(
		shown
			.replace(/[\s\u202f\u00a0]/g, '')
			.replace('−', '-')
			.replace(',', '.')
	);
}

/** `P(X > 5 | X > 2)` en tête de ligne : jusqu'à sa parenthèse fermante */
function eventLabel(line: string): string | null {
	let depth = 0;
	for (let index = 1; index < line.length; index++) {
		if (line[index] === '(') depth++;
		else if (line[index] === ')' && --depth === 0) return line.slice(0, index + 1);
	}
	return null;
}

/**
 * Ce qui suit le nom d'une grandeur (` = 10/3 ≈ 3,33`), rangé : la dernière
 * écriture est la valeur montrée (`exact` : précédée de « = »), une fraction
 * écrite avant elle est la valeur exacte. `null` : pas un nombre au bout.
 */
function quantityOf(id: string, label: string, rest: string): AnswerQuantity | null {
	const parts = rest.split(/ (=|≈) /);
	if (parts.length < 3 || parts[0] !== '') return null;
	const text = parts[parts.length - 1];
	if (!SHOWN_NUMBER.test(text) && !SHOWN_SCIENTIFIC.test(text)) return null;
	const exact = parts[parts.length - 2] === '=';
	const written = parts.slice(2, -1).find((part) => SHOWN_FRACTION.test(part));
	const fraction =
		written ?? (exact ? Fraction.parse(text.replace('−', '-'))?.toString() : undefined);
	return {
		id,
		label,
		value: numberOf(text),
		text,
		exact,
		...(fraction !== undefined && { fraction: fraction.replace('−', '-') })
	};
}

/** `P(…) ≈ 0,850` : la grandeur d'une probabilité, sa parenthèse d'explication ôtée */
function probabilityOf(id: string, line: string): AnswerQuantity | null {
	const label = eventLabel(line);
	if (label === null) return null;
	// « P(T = 2) = 0 (loi à densité : P(T = x) = 0) » : la parenthèse dit pourquoi
	const rest = line.slice(label.length).replace(/^( (?:=|≈) [-−]?[\d,]+) \(.*\)$/, '$1');
	return quantityOf(id, label, rest);
}

/** Un quantile d'une loi discrète (L1c) : « plus petit k tel que … : k = 8 (… ⩾ 0,95) » */
const DISCRETE_QUANTILE =
	/^plus petite? (?:k tel|valeur x telle) que .* : ([kx]) = (\S+) \(.*[⩽⩾] [^()]+\)$/;

/**
 * Les grandeurs d'une ligne de quantile (L1c) : `quantile` (k, ou a), et
 * `quantileHigh` (b, deux « ? ») ; null si la ligne n'en est pas une.
 * « P(X ⩽ a) = 0,95 pour a ≈ 1,645 », « P(a ⩽ X ⩽ b) ≈ 0,962 ⩾ 0,95 pour
 * a = 12 et b = 25 », « P(X ⩽ k) = 0,5 pour k = 1 », « plus petit k … : k = 8 (…) ».
 */
function quantilesOf(line: string): AnswerQuantity[] | null {
	const discrete = DISCRETE_QUANTILE.exec(line);
	if (discrete !== null) {
		const quantity = quantityOf('quantile', discrete[1], ` = ${discrete[2]}`);
		return quantity === null ? null : [quantity];
	}
	const answer = /^P\([^()]*\b[abkx]\b[^()]*\) .* pour ([abkx]) (.*)$/.exec(line);
	if (answer === null) return null;
	const [first, second] = answer[2].split(' et b ');
	const quantities = [quantityOf('quantile', answer[1], ` ${first}`)];
	if (second !== undefined) quantities.push(quantityOf('quantileHigh', 'b', ` ${second}`));
	return quantities.filter((q): q is AnswerQuantity => q !== null);
}

/**
 * Les grandeurs d'une loi, lues dans les lignes de son dessin : `expectation`,
 * `variance`, `deviation`, `probability1`, `probability2`… (dans l'ordre des
 * lignes), l'intervalle de fluctuation (`intervalLow`, `intervalHigh`,
 * `intervalProbability`) et le seuil (`threshold`, `thresholdProbability`).
 *
 * `values` (lois binomiale et géométrique, K12a de la calculatrice ; loi d'un
 * tableau, K12b) : la valeur sans arrondi de chaque ligne
 * (`LawScene.indicatorValues`) ; `value` et `fraction` la prennent. ⚠️ Sans elle (lois uniforme, exponentielle, normale),
 * `value` est la valeur MONTRÉE : arrondie comme le dessin quand `exact` est faux.
 */
export function lawQuantities(
	indicators: readonly string[],
	values: readonly IndicatorValue[] = []
): AnswerQuantity[] {
	const quantities: AnswerQuantity[] = [];
	const push = (quantity: AnswerQuantity | null, value: IndicatorValue = null) => {
		if (quantity !== null) quantities.push(withValue(quantity, value));
	};
	let probabilities = 0;
	for (const [index, line] of indicators.entries()) {
		const value = values[index] ?? null;
		const moment = /^([EVσ])\([A-Z]\)/.exec(line);
		if (moment !== null) {
			push(quantityOf(MOMENT_IDS[moment[1]], moment[0], line.slice(moment[0].length)), value);
			continue;
		}
		const quantile = quantilesOf(line);
		if (quantile !== null) {
			// k ou a prend la valeur sans arrondi de la ligne ; b n'en a pas
			quantile.forEach((q, i) => push(q, i === 0 ? value : null));
			continue;
		}
		if (line.startsWith('P(')) {
			push(probabilityOf(`probability${++probabilities}`, line), value);
			continue;
		}
		const interval = /^I = \[(\S+) ; (\S+)\] : (P\([A-Z] ∈ I\) (?:=|≈) \S+)/.exec(line);
		if (interval !== null) {
			push(quantityOf('intervalLow', 'a', ` = ${interval[1]}`));
			push(quantityOf('intervalHigh', 'b', ` = ${interval[2]}`));
			push(probabilityOf('intervalProbability', interval[3]), value);
			continue;
		}
		const threshold = / : k = (\S+) \((P\(.*\) (?:=|≈) [^()]+)\)$/.exec(line);
		if (threshold !== null) {
			push(quantityOf('threshold', 'k', ` = ${threshold[1]}`));
			push(probabilityOf('thresholdProbability', threshold[2]), value);
		}
	}
	return quantities;
}

/**
 * La grandeur avec sa valeur sans arrondi, quand le dessin la rend (K12a de la
 * calculatrice) : `value` exacte (flottant de la fraction, ou l'écart type
 * irrationnel) et `fraction` quand elle est rationnelle. Le texte reste celui du dessin.
 */
function withValue(quantity: AnswerQuantity, value: IndicatorValue): AnswerQuantity {
	if (value === null) return quantity;
	return {
		...quantity,
		value: value.float,
		...(value.fraction !== undefined && { fraction: value.fraction })
	};
}
