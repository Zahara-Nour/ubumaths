/**
 * L'application Fonctions de la calculatrice (K8 du chantier calculatrice,
 * décision 15, Q-K8-1 à 5).
 *
 * Les fonctions sont celles de la mémoire des noms (K7, Q-K8-1 (a)) : f tapée
 * dans Calculs est tracée, g définie ici sert à `g(2)` dans Calculs.
 *
 * Les outils « Sur la courbe » (lycée) ne calculent rien eux-mêmes (D1, ADR
 * 0049 : une seule réponse par question, calculée au registre). Chacun tape au
 * registre la ligne qu'un élève taperait dans Calculs — `.solve f(x) = 0 dans
 * ]a ; b[`, `.variations f(x) dans …`, `.tangent f(x) en a`, `.integrate f(x)
 * de a à b` —, avec le contexte de la calculatrice, et lit les points rangés de
 * la réponse. Seuls les points de la fenêtre sont gardés (Q-K8-3 (a)), douze au
 * plus (K8-L1).
 *
 * En DEG, le contexte relit déjà chaque fonction en degrés (`contextOf`, K7) :
 * la question se pose donc en radians sur ces corps convertis — `.solve` ne
 * range aucun point pour une réponse en degrés.
 *
 * @module calculator/fonctions
 */

import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { CalculationContext } from '#lib/mathAST/cli/core/calculation-context.ts';
import type { AnswerCoordinate, AnswerPoint } from '#lib/mathAST/cli/web/types.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { calcTextOf } from '#lib/atelier/natural-input.ts';
import { outwardBounds } from '#lib/grapheur/registry-questions.ts';
import type { Viewport } from '#lib/grapheur/types.ts';
import { contextOf, dressed, readValue, runCalculsLine, type CalculsEngine } from './calculs';
import { nameChipsOf, type NameMemory } from './names';
import { significant } from './significant';
import type { CopyChoice } from './question';
import type { Preset } from './presets';

// Types

/** Une fonction de la mémoire, prête à tracer. */
export interface CurveFunction {
	readonly name: string;
	/** Sa définition, telle que la bande « Mémoire » l'écrit : `f\left(x\right) = x^2` */
	readonly latex: string;
	/** Son corps, noms remplacés, lu dans l'unité d'angle choisie : ce que le grapheur trace */
	readonly plotLatex: string;
}

export type CurveTool =
	'zeros' | 'extrema' | 'antecedents' | 'intersection' | 'tangent' | 'integral';

/** Une question « Sur la courbe ». Les cases (`k`, `at`, `from`, `to`) : le LaTeX du champ. */
export type CurveRequest =
	| { readonly tool: 'zeros'; readonly name: string }
	| { readonly tool: 'extrema'; readonly name: string }
	| { readonly tool: 'antecedents'; readonly name: string; readonly k: string }
	| { readonly tool: 'intersection'; readonly name: string; readonly other: string }
	| { readonly tool: 'tangent'; readonly name: string; readonly at: string }
	| {
			readonly tool: 'integral';
			readonly name: string;
			readonly from: string;
			readonly to: string;
	  };

export interface CurveSettings {
	readonly engine: CalculsEngine;
	readonly memory: NameMemory;
	readonly angleUnit: AngleUnit;
	/** La fenêtre du dessin : seuls ses points sont listés */
	readonly viewport: Viewport;
}

/** Une ligne de résultat : ce qu'elle écrit, ce qu'elle copie dans la réponse (Q-K8-5). */
export interface ToolLine {
	readonly latex: string;
	readonly choices: readonly CopyChoice[];
}

/** Un point marqué sur le dessin. */
export interface ToolMark {
	readonly x: number;
	readonly y: number;
}

export type CurveOutcome =
	| {
			readonly kind: 'result';
			/** Ce que le résultat dit, en tête (LaTeX) */
			readonly title: string;
			readonly lines: readonly ToolLine[];
			readonly marks: readonly ToolMark[];
			/** Antécédents : la droite y = k */
			readonly level?: number;
			/** Tangente : l'abscisse du point de contact */
			readonly tangentAt?: number;
			/** Intégrale : les bornes de l'aire coloriée, dans l'ordre croissant */
			readonly integral?: { readonly from: number; readonly to: number };
	  }
	| { readonly kind: 'refusal'; readonly message: string };

/** Ce que devient la case « g(x) = ▢ » : rangée, question de la décision 32, ou refus. */
export type FunctionDefinition =
	| { readonly kind: 'stored' }
	| { readonly kind: 'confirm'; readonly name: string; readonly current: string }
	| { readonly kind: 'refusal'; readonly message: string };

/** Une valeur montrée : exacte, approchée, ou les deux (décision 14). */
interface Dressed {
	readonly exact?: string;
	readonly relation?: '=' | '≈';
	readonly approx?: string;
}

/** Une case lue par le registre. */
export interface Parameter {
	/** Ce que la ligne posée au registre écrit */
	readonly text: string;
	/** Ce que le titre écrit (LaTeX) */
	readonly latex: string;
	readonly value: number;
	/**
	 * La case n'est connue qu'en valeur approchée (en DEG, `sin(10)`) : la ligne
	 * posée porte un décimal, les coordonnées qui en sortent ne sont pas exactes.
	 */
	readonly approximate: boolean;
}

// Constantes

/** Les lettres proposées par « + Fonction », dans l'ordre (ni e ni i : des nombres). */
const FUNCTION_LETTERS = ['f', 'g', 'h', 'k', 'm', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w'];

/** Plus de points que cela dans la fenêtre : resserrer (K8-L1, même plafond que V178). */
export const MAX_POINTS = 12;

const TOO_MANY = 'Trop de points : resserre la fenêtre.';

/** Une fonction trigonométrique dans une case : en DEG, on passe par sa valeur. */
const TRIGONOMETRY = /(?:sin|cos|tan)/;

/** Une réponse exacte qui garde une fonction trigonométrique (`\sin\left(\dfrac{\pi}{18}\right)`). */
export const TRIGONOMETRY_LATEX = /\\(?:arc)?(?:sin|cos|tan)(?![A-Za-z])/;

const UNREADABLE = 'Le registre n’a pas su répondre.';

/** `-1{,}8794`, `2`, `1{,}2 \times 10^{-5}` : une écriture décimale de `fullDecimal`. */
const FULL_DECIMAL = /^(-?\d+(?:\{,\}\d+)?)(?: \\times 10\^\{?(-?\d+)\}?)?$/;

// Fonctions

/** Les fonctions de la mémoire, dans l'ordre où elles ont été créées. */
export function curveFunctionsOf(memory: NameMemory, angleUnit: AngleUnit): CurveFunction[] {
	const context = contextOf(memory, angleUnit);
	const chips = new Map(nameChipsOf(memory).map((chip) => [chip.name, chip.latex]));
	return memory.objects.flatMap((object) => {
		const binding = context.functions[object.name];
		const latex = chips.get(object.name);
		if (object.kind !== 'function' || binding === undefined || latex === undefined) return [];
		return [{ name: object.name, latex, plotLatex: toLatex(binding.expression) }];
	});
}

/** La lettre de « + Fonction » : la première libre. */
export function nextFunctionName(memory: NameMemory): string {
	return FUNCTION_LETTERS.find((letter) => memory.get(letter) === undefined) ?? 'f';
}

/**
 * La case « g(x) = ▢ » validée : la ligne `g(x) = …` passe par Calculs, qui la
 * range (mêmes refus, même question « Remplacer g ? », décision 32).
 */
export function defineFunction(
	name: string,
	body: string,
	settings: {
		readonly engine: CalculsEngine;
		readonly preset: Preset;
		readonly memory: NameMemory;
		readonly angleUnit: AngleUnit;
		readonly replace?: boolean;
	}
): FunctionDefinition {
	if (body.trim() === '') return refusal(`Tape l’expression de ${name}(x).`);
	const outcome = runCalculsLine(`${name}\\left(x\\right)=${body}`, { ...settings, ans: null });
	if (outcome.kind === 'stored') return { kind: 'stored' };
	if (outcome.kind === 'confirm' || outcome.kind === 'refusal') return outcome;
	// Une réponse ou l'aide : la ligne n'a pas défini g (`=` lu comme une comparaison)
	return refusal('Cette expression ne se lit pas.');
}

function refusal(message: string): { kind: 'refusal'; message: string } {
	return { kind: 'refusal', message };
}

/** Un flottant écrit comme `fullDecimal` (virgule, puissance de dix), 15 chiffres. */
function decimalOf(value: number): string {
	const [mantissa, exponent] = value.toPrecision(15).split('e');
	const written = mantissa.includes('.')
		? mantissa.replace(/0+$/, '').replace(/\.$/, '').replace('.', '{,}')
		: mantissa;
	return exponent === undefined ? written : `${written} \\times 10^{${Number(exponent)}}`;
}

/** `fullDecimal` lu en flottant, ou `null`. */
function valueOf(fullDecimal: string | undefined): number | null {
	const match = fullDecimal === undefined ? null : FULL_DECIMAL.exec(fullDecimal.trim());
	if (match === null) return null;
	return Number(match[1].replace('{,}', '.')) * 10 ** Number(match[2] ?? 0);
}

/**
 * Une coordonnée rangée, habillée comme une réponse de Calculs (décision 14) :
 * l'exacte avec son approchée à 7 chiffres, que le registre donne en lisant
 * l'écriture exacte ; l'approchée seule quand l'exacte manque, sans message.
 */
function dressCoordinate(
	coordinate: AnswerCoordinate,
	settings: { engine: CalculsEngine; context: CalculationContext; angleUnit: AngleUnit },
	approximate = false
): Dressed {
	const { engine, context, angleUnit } = settings;
	if (!coordinate.exact || approximate) {
		const approx = significant(decimalOf(coordinate.value), false);
		return approx === null ? { exact: coordinate.latex } : { relation: '≈', approx: approx.latex };
	}
	const reading = engine.registry.executeTyped(coordinate.text, context);
	return dressed(
		{
			answer: coordinate.latex,
			...(reading.fullDecimal !== undefined && {
				fullDecimal: reading.fullDecimal,
				fullDecimalExact: reading.fullDecimalExact === true
			})
		},
		// En DEG, une exacte qui garde cos / sin / tan ne se montre qu'en approchée (Q8)
		angleUnit
	);
}

/** `2 - \sqrt{3} \approx 0{,}2679492`, `-3`, `\approx 0{,}3472964`. */
function valueLatex(value: Dressed): string {
	const { exact, relation, approx } = value;
	if (approx === undefined) return exact ?? '';
	const sign = relation === '=' ? '=' : '\\approx';
	if (exact === undefined) return relation === '=' ? approx : `${sign} ${approx}`;
	return `${exact} ${sign} ${approx}`;
}

/** `x = 2 - \sqrt{3} \approx 0{,}27`, `x \approx 0{,}35` : le signe suit l'écriture de tête. */
function equalsLatex(name: string, value: Dressed): string {
	if (value.exact === undefined && value.relation === '≈') return `${name} ${valueLatex(value)}`;
	return `${name} = ${valueLatex(value)}`;
}

/** Les choix de copie d'une valeur (Q-K8-5), comme ceux d'une ligne de Calculs. */
function choicesOf(value: Dressed): CopyChoice[] {
	const choices: CopyChoice[] = [];
	if (value.exact !== undefined) {
		choices.push({ kind: 'exact', label: 'Valeur exacte', latex: value.exact });
	}
	if (value.approx !== undefined) {
		choices.push(
			value.relation === '='
				? { kind: 'decimal', label: 'Écriture décimale', latex: value.approx }
				: { kind: 'approx', label: 'Valeur approchée', latex: value.approx }
		);
	}
	return choices;
}

/** La valeur à recopier : l'exacte, sinon l'approchée. */
function shortest(value: Dressed): string {
	return value.exact ?? value.approx ?? '';
}

/**
 * Le contexte de la question : celui de Calculs (noms, pleine précision), lu
 * en radians — en DEG, ses fonctions et valeurs y sont déjà converties.
 */
export function questionContext(memory: NameMemory, angleUnit: AngleUnit): CalculationContext {
	return { ...contextOf(memory, angleUnit), angleUnit: 'rad' };
}

/**
 * Une case (k, a, b) lue par le registre dans l'unité choisie : sa valeur
 * exacte pour le titre, son écriture pour la ligne posée, sa valeur pour le
 * dessin. Un refus : sa phrase.
 */
export function readParameter(
	latex: string,
	label: string,
	settings: Pick<CurveSettings, 'engine' | 'memory' | 'angleUnit'>
): Parameter | { readonly refused: string } {
	if (latex.trim() === '') return { refused: `Tape la valeur de ${label}.` };
	const converted = calcTextOf(latex, settings.engine.allWords);
	if (!converted.ok) return { refused: converted.message };
	// La case passe par la conduite, comme une ligne de Calculs (B2)
	const result = readValue(converted.text, settings.engine, settings.memory, settings.angleUnit);
	if (result.kind === 'refused') return { refused: result.message };
	const value =
		result.kind === 'value'
			? (valueOf(result.fullDecimal) ?? Number(result.latex.replace('{,}', '.')))
			: Number.NaN;
	if (result.kind !== 'value' || !Number.isFinite(value)) {
		return { refused: `${label} doit être un nombre.` };
	}
	if (settings.angleUnit === 'rad' || !TRIGONOMETRY.test(converted.text)) {
		return { text: converted.text, latex: result.latex, value, approximate: false };
	}
	// En DEG, la question relirait `cos(30)` en radians : on passe par sa valeur
	// exacte quand elle n'a plus de fonction trigonométrique (`sqrt(3)/2`), sinon
	// par son approchée, et ce qui en sort n'est plus exact
	if (!TRIGONOMETRY_LATEX.test(result.latex) && result.text) {
		return { text: result.text, latex: result.latex, value, approximate: false };
	}
	const approx = significant(decimalOf(value), false);
	return {
		text: decimalOf(value).replace('{,}', ','),
		latex: approx?.latex ?? String(value),
		value,
		approximate: true
	};
}

/** La phrase d'un refus du registre, jamais vide. */
function refusalOf(result: { error?: { message?: string }; output?: string }): CurveOutcome {
	return refusal(result.error?.message || result.output || UNREADABLE);
}

/** La fenêtre en intervalle ouvert de la ligne posée : `]-10,01 ; 10,01[`. */
function windowInterval(viewport: Viewport): string | null {
	const bounds = outwardBounds(viewport.xMin, viewport.xMax);
	if (bounds === null) return null;
	const typed = (bound: string) => bound.replace('.', ',');
	return `]${typed(bounds.lower)} ; ${typed(bounds.upper)}[`;
}

/** Ce que dit la fenêtre vide, outil par outil (K8-L2). */
function nonePhrase(request: CurveRequest, parameter: Parameter | null): string {
	switch (request.tool) {
		case 'zeros':
			return 'Aucun zéro dans la fenêtre.';
		case 'extrema':
			return 'Aucun extremum dans la fenêtre.';
		case 'antecedents':
			return `Aucun antécédent de ${parameter?.latex ?? 'k'} dans la fenêtre.`;
		default:
			return 'Aucun point d’intersection dans la fenêtre.';
	}
}

/** Les points de la réponse qui sont dans la fenêtre ; un refus au-delà de douze. */
function windowPoints(
	points: readonly AnswerPoint[],
	viewport: Viewport
): readonly AnswerPoint[] | null {
	// La fenêtre en x ET en y : un point hors du dessin n'est ni listé ni marqué
	const inside = points.filter(
		(p) =>
			p.x.value >= viewport.xMin &&
			p.x.value <= viewport.xMax &&
			p.y.value >= viewport.yMin &&
			p.y.value <= viewport.yMax
	);
	return inside.length > MAX_POINTS ? null : inside;
}

/**
 * Le nom d'un extremum (Q-K8-6, David, 2026-12-05 : « c, à défaut a »).
 * `onReals` : sa nature dans l'étude de f sur tout son ensemble (`.variations`
 * sans `dans`) — « maximum » ou « maximum local ». À défaut (étude sans ce
 * point, approchée ou refusée), la nature dans la fenêtre : « maximum sur la
 * fenêtre » ou « maximum local » ; sans cela, le mot changerait avec le zoom.
 */
function extremumName(
	inWindow: AnswerPoint['extremum'],
	onReals: AnswerPoint['extremum'] | undefined
): string {
	const sense = inWindow?.endsWith('minimum') ? 'minimum' : 'maximum';
	if (onReals !== undefined) return onReals.startsWith('global') ? sense : `${sense} local`;
	return inWindow?.startsWith('global') ? `${sense} sur la fenêtre` : `${sense} local`;
}

/** Les extremums de l'étude de f sur tout son ensemble ; rien si elle échoue ou n'est qu'approchée. */
function extremaOnReals(
	f: string,
	ask: (line: string) => { success: boolean; approached?: true; points?: readonly AnswerPoint[] }
): readonly AnswerPoint[] {
	const study = ask(`.variations ${f}(x)`);
	if (!study.success || study.approached === true) return [];
	return (study.points ?? []).filter((point) => point.extremum !== undefined);
}

/** Le même point (abscisse, à l'arrondi près) dans l'étude sur tout l'ensemble. */
function sameExtremum(
	point: AnswerPoint,
	study: readonly AnswerPoint[]
): AnswerPoint['extremum'] | undefined {
	const x = point.x.value;
	const tolerance = 1e-9 * Math.max(1, Math.abs(x));
	return study.find((other) => Math.abs(other.x.value - x) <= tolerance)?.extremum;
}

/** Ce que dit un ensemble qui couvre la fenêtre (LaTeX), ou `null`. */
function wholeWindowPhrase(request: CurveRequest, parameter: Parameter | null): string | null {
	switch (request.tool) {
		case 'zeros':
			return `${request.name} \\text{ est nulle sur toute la fenêtre.}`;
		case 'antecedents':
			return `${request.name}\\left(x\\right) = ${parameter?.latex ?? 'k'} \\text{ pour tout } x \\text{ de la fenêtre.}`;
		case 'intersection':
			return `\\text{Les courbes de } ${request.name} \\text{ et } ${request.other} \\text{ sont confondues dans la fenêtre.}`;
		default:
			return null;
	}
}

/**
 * Une question « Sur la courbe » posée au registre : les lignes écrites sous
 * la courbe et ce que le dessin marque, ou la phrase du refus.
 */
export function runCurveTool(request: CurveRequest, settings: CurveSettings): CurveOutcome {
	try {
		return runTool(request, settings);
	} catch (cause) {
		if (cause instanceof SecurityError) return refusal('Cette valeur ne se lit pas.');
		throw cause;
	}
}

function runTool(request: CurveRequest, settings: CurveSettings): CurveOutcome {
	const { engine, memory, angleUnit, viewport } = settings;
	const context = questionContext(memory, angleUnit);
	const known = (name: string) => context.functions[name] !== undefined;
	if (!known(request.name)) return refusal(`« ${request.name} » n’est plus dans la mémoire.`);
	if (request.tool === 'intersection' && !known(request.other)) {
		return refusal(`« ${request.other} » n’est plus dans la mémoire.`);
	}
	const f = request.name;
	const ask = (line: string) => engine.registry.executeTyped(line, context);
	const dressing = { engine, context, angleUnit };

	if (request.tool === 'tangent') {
		const at = readParameter(request.at, 'a', settings);
		if ('refused' in at) return refusal(at.refused);
		const result = ask(`.tangent ${f}(x) en ${at.text}`);
		if (!result.success) return refusalOf(result);
		const contact = result.points?.[0];
		const lines: ToolLine[] = [];
		// Le nombre dérivé, puis l'équation de la tangente : chacun se copie (Q-K8-5)
		if (contact?.slope !== undefined) {
			const slope = dressCoordinate(contact.slope, dressing, at.approximate);
			lines.push({
				latex: equalsLatex(`${f}'\\left(${at.latex}\\right)`, slope),
				choices: choicesOf(slope)
			});
		}
		if (result.answer !== undefined) {
			const exactLine = result.approached !== true && !at.approximate;
			lines.push({
				latex: result.answer,
				choices: exactLine ? [{ kind: 'exact', label: 'Équation', latex: result.answer }] : []
			});
		}
		return {
			kind: 'result',
			title: `\\text{Tangente à } ${f} \\text{ en } ${at.latex}`,
			lines,
			marks: contact === undefined ? [] : [{ x: contact.x.value, y: contact.y.value }],
			tangentAt: contact?.x.value ?? at.value
		};
	}

	if (request.tool === 'integral') {
		const from = readParameter(request.from, 'a', settings);
		if ('refused' in from) return refusal(from.refused);
		const to = readParameter(request.to, 'b', settings);
		if ('refused' in to) return refusal(to.refused);
		const result = ask(`.integrate ${f}(x) de ${from.text} à ${to.text}`);
		if (!result.success || result.integral === undefined) return refusalOf(result);
		const value = dressCoordinate(result.integral, dressing, from.approximate || to.approximate);
		// Sur une ligne, avec son « = » (V239) : pas de titre au-dessus
		const integral = `\\int_{${from.latex}}^{${to.latex}} ${f}\\left(x\\right) \\,\\mathrm{d}x`;
		return {
			kind: 'result',
			title: '',
			lines: [{ latex: equalsLatex(integral, value), choices: choicesOf(value) }],
			marks: [],
			integral: { from: Math.min(from.value, to.value), to: Math.max(from.value, to.value) }
		};
	}

	const interval = windowInterval(viewport);
	if (interval === null) return refusal('La fenêtre est vide : touche la maison.');
	let k: Parameter | null = null;
	if (request.tool === 'antecedents') {
		const read = readParameter(request.k, 'k', settings);
		if ('refused' in read) return refusal(read.refused);
		k = read;
	}
	const line =
		request.tool === 'extrema'
			? `.variations ${f}(x) dans ${interval}`
			: request.tool === 'zeros'
				? `.solve ${f}(x) = 0 dans ${interval}`
				: request.tool === 'antecedents'
					? `.solve ${f}(x) = ${k?.text} dans ${interval}`
					: `.solve ${f}(x) = ${request.other}(x) dans ${interval}`;
	const result = ask(line);
	if (!result.success) {
		const message = result.error?.message || result.output || UNREADABLE;
		const code = result.error?.code;
		if (code === 'EQUATION_UNSOLVED' && /aucune solution/i.test(message)) {
			return refusal(nonePhrase(request, k));
		}
		if (code === 'VARIATIONS_UNSUPPORTED') {
			if (message.startsWith('Trop d')) return refusal(TOO_MANY);
			if (/aucun extremum/i.test(message)) return refusal(nonePhrase(request, k));
		}
		return refusal(message);
	}
	// Tous les nombres de la fenêtre sont solutions (`f(x) = f(x)`) : aucun point rangé,
	// mais un ensemble qui n'est pas vide
	if (
		result.points === undefined &&
		result.answer !== undefined &&
		!/\\emptyset/.test(result.answer)
	) {
		const whole = wholeWindowPhrase(request, k);
		if (whole !== null) return { kind: 'result', title: whole, lines: [], marks: [] };
	}
	const approximate = k?.approximate === true;
	const all = (result.points ?? []).filter(
		(p) => request.tool !== 'extrema' || p.extremum !== undefined
	);
	const points = windowPoints(all, viewport);
	if (points === null) return refusal(TOO_MANY);
	if (points.length === 0) return refusal(nonePhrase(request, k));
	const marks = points.map((p) => ({ x: p.x.value, y: p.y.value }));

	if (request.tool === 'extrema') {
		const study = extremaOnReals(f, ask);
		return {
			kind: 'result',
			title: `\\text{Extremums de } ${f}`,
			lines: points.map((p) => {
				const x = dressCoordinate(p.x, dressing, approximate);
				const y = dressCoordinate(p.y, dressing, approximate);
				const name = extremumName(p.extremum, sameExtremum(p, study));
				return {
					latex: `\\text{${name} } ${valueLatex(y)} \\text{ en } ${equalsLatex('x', x)}`,
					choices: choicesOf(y)
				};
			}),
			marks
		};
	}
	if (request.tool === 'intersection') {
		return {
			kind: 'result',
			title: `${f} \\text{ et } ${request.other} \\text{ se coupent en}`,
			lines: points.map((p) => {
				const x = dressCoordinate(p.x, dressing, approximate);
				const y = dressCoordinate(p.y, dressing, approximate);
				const pair = (first: string, second: string) => `\\left(${first} \\,;\\, ${second}\\right)`;
				// Un entier ou un décimal exact n'a que son écriture décimale (`relation: '='`)
				const exactOf = (value: Dressed) =>
					value.exact ?? (value.relation === '=' ? value.approx : undefined);
				const exactX = exactOf(x);
				const exactY = exactOf(y);
				const exactLatex =
					exactX !== undefined && exactY !== undefined ? pair(exactX, exactY) : null;
				const approxLatex = pair(x.approx ?? shortest(x), y.approx ?? shortest(y));
				const choices: CopyChoice[] = [];
				if (exactLatex !== null) {
					choices.push({ kind: 'exact', label: 'Valeur exacte', latex: exactLatex });
				}
				const rounded = x.relation === '≈' || y.relation === '≈';
				if (rounded)
					choices.push({ kind: 'approx', label: 'Valeur approchée', latex: approxLatex });
				const latex =
					exactLatex === null
						? `${pair(valueLatex(x), valueLatex(y))}`
						: rounded
							? `${exactLatex} \\approx ${approxLatex}`
							: exactLatex;
				return { latex, choices };
			}),
			marks
		};
	}
	return {
		kind: 'result',
		title:
			request.tool === 'zeros'
				? `\\text{Zéros de } ${f}`
				: `${f}\\left(x\\right) ${k?.approximate ? '\\approx' : '='} ${k?.latex ?? ''}`,
		lines: points.map((p) => {
			const x = dressCoordinate(p.x, dressing, approximate);
			return { latex: equalsLatex('x', x), choices: choicesOf(x) };
		}),
		marks,
		...(k !== null && { level: k.value })
	};
}
