/**
 * Unit System - Composite Durations
 * ==================================
 *
 * Lit une réponse d'élève écrite en durée composée : « 2 h 15 min »,
 * « 1 h 5 min 30 s », « 2 min 30 s » (lot 3, décisions de David du 2026-09-28),
 * et en jours, semaines, mois, années : « 2 j 5 h », « 6 semaines 3 j »,
 * « 3 ans 5 mois » (outil 69, décisions de David du 2026-11-30). Les mots en
 * majuscule (« 3 Ans ») et « et » entre deux termes (« 3 ans et 5 mois ») sont
 * lus sans remarque (outil 109, David, 2026-11-30).
 *
 * Deux familles qui ne se mêlent pas : années-mois (1 an = 12 mois) et
 * semaines-jours-heures-minutes-secondes. Un mois n'a pas toujours le même
 * nombre de jours : « 1 mois 3 j » est refusé.
 *
 * Saisies mesurées au vrai clavier (MathLive 0.110.0) : `2\,h\,15\,\min`,
 * `2h15\min`, `2\,h\,15`, `2\,h\,15\,mn` — « min » devient toujours `\min`,
 * l'espace tapée devient `\,`.
 *
 * La lecture rend la VALEUR, exprimée dans la plus petite unité écrite
 * (`135\unit{min}`, forme que lit `parseLatexQuantity`), et un éventuel
 * défaut de FORME, jugé seulement si la valeur est juste :
 * - perfectible : unité finale oubliée (« 2 h 15 »), forme non normalisée
 *   (« 2 h 75 min ») ;
 * - mauvaise forme : « mn » pour « min », unités dans le désordre ou répétées.
 *
 * ⚠️ N'est appelée que lorsque l'attendu est une durée : ailleurs, `mn` reste
 * une unité inconnue et « 2 h 15 min » une écriture refusée.
 *
 * @module questions/units/composite-duration
 */

import { cleanStudentQuantityLatex } from './student-input';
import { parseLatexQuantity, parseUnitExpression } from './parser';
import { isDuration } from './operations';
import { numberToLatexSafe } from '#lib/mathAST/common/numeric.ts';
import { decimalString } from '#lib/mathAST/tidy/decimal.ts';

// ============================================================================
// TYPES
// ============================================================================

type DurationUnit = 'an' | 'mois' | 'semaine' | 'j' | 'h' | 'min' | 's';

/** Années-mois d'un côté, semaines à secondes de l'autre */
type DurationFamily = 'calendar' | 'clock';

/** Défaut de forme d'une durée composée : `warning` = perfectible, `error` = mauvaise forme */
export interface DurationFormIssue {
	severity: 'error' | 'warning';
	feedback: string;
}

/** Un terme « nombre unité » tel que tapé */
interface DurationPart {
	/** Nombre tel que tapé (`15`, `7,5`) */
	written: string;
	value: number;
	unit: DurationUnit;
	/** Écriture de l'unité : `h`, `min`, `mn`, `jours`…, ou null si oubliée (dernier terme) */
	writtenUnit: string | null;
}

export type CompositeDurationReading =
	| {
			kind: 'duration';
			/** Valeur dans la plus petite unité écrite : `135\unit{min}`, `41\unit{mois}` */
			latex: string;
			/** Vrai si plusieurs termes (« 2 h 15 min ») ; faux pour « 15 mn » seul */
			multiPart: boolean;
			issue: DurationFormIssue | null;
	  }
	/** Un terme porte une vraie unité qui n'est pas une durée (« 2 h 15 kg ») */
	| { kind: 'foreign-unit' }
	/**
	 * Virgule ailleurs qu'au dernier terme (« 2,5 h 15 min ») : écriture refusée,
	 * avec un message sur la virgule plutôt que « Unité inconnue »
	 */
	| { kind: 'decimal-inside'; feedback: string }
	/** Mois ou années mêlés à des semaines, jours… (« 1 mois 3 j ») : écriture refusée */
	| { kind: 'mixed-families'; feedback: string };

// ============================================================================
// CONSTANTES
// ============================================================================

/** Famille de chaque unité */
const FAMILY: Record<DurationUnit, DurationFamily> = {
	an: 'calendar',
	mois: 'calendar',
	semaine: 'clock',
	j: 'clock',
	h: 'clock',
	min: 'clock',
	s: 'clock'
};

/** Taille de chaque unité dans l'unité de base de sa famille : le mois, ou la seconde */
const SIZE: Record<DurationUnit, number> = {
	an: 12,
	mois: 1,
	semaine: 604800,
	j: 86400,
	h: 3600,
	min: 60,
	s: 1
};

/** Ordre décroissant des unités */
const UNIT_ORDER: DurationUnit[] = ['an', 'mois', 'semaine', 'j', 'h', 'min', 's'];

/**
 * Écritures reconnues ; `mn` n'est lu que pour dire « l'abréviation est min ».
 * Les noms en toutes lettres et `sem` sont acceptés sans remarque (David, 2026-11-30).
 */
const UNIT_WRITINGS: Record<string, DurationUnit> = {
	h: 'h',
	heure: 'h',
	heures: 'h',
	min: 'min',
	mn: 'min',
	minute: 'min',
	minutes: 'min',
	s: 's',
	seconde: 's',
	secondes: 's',
	j: 'j',
	jour: 'j',
	jours: 'j',
	sem: 'semaine',
	semaine: 'semaine',
	semaines: 'semaine',
	mois: 'mois',
	an: 'an',
	ans: 'an',
	année: 'an',
	années: 'an',
	annee: 'an',
	annees: 'an'
};

/**
 * Un terme : nombre (virgule ou point décimal), puis lettres éventuelles, puis un
 * « et » éventuel, lu seulement quand un autre terme le suit (« 3 ans et 5 mois »)
 */
const TERM_PATTERN = /(\d+(?:[.,]\d+)?)\s*([A-Za-zéÉ]*)\s*(?:[Ee][Tt]\s*(?=\d))?/y;

/**
 * Raccourcis de MathLive déclenchés en tapant un nom d'unité (mesuré au vrai clavier le
 * 2026-11-30) : « semaines » arrive `sema\in es`, « années » `a\capées`, « annees »
 * `a\cap\exponentialE s`, « secondes » `\sec ondes`. Remis en lettres avant la lecture.
 */
const SHORTCUT_LETTERS: [RegExp, string][] = [
	[/\\in(?![A-Za-z])/g, 'in'],
	[/\\cap(?![A-Za-z])/g, 'nn'],
	[/\\exponentialE(?![A-Za-z])/g, 'ee'],
	[/\\sec(?![A-Za-z])/g, 'sec'],
	[/\\nu(?![A-Za-z])/g, 'nu'],
	[/\\operatorname\{(?:\\mathrm\{)?mi\}?\}/g, 'mi']
];

/**
 * Groupes de lettres séparés par une espace : un nom d'unité coupé par un raccourci
 * (`sema in es`, `min utes` — `\min` est déjà remis en lettres par le nettoyage)
 */
const LETTER_GROUPS = /[A-Za-zéÉ]+(?:\s+[A-Za-zéÉ]+)+/g;

export const DURATION_FEEDBACK = {
	abbreviation: "L'abréviation de minute est min.",
	order: 'Écris les unités de la plus grande à la plus petite, une seule fois chacune.',
	mixedFamilies:
		"Un mois n'a pas toujours le même nombre de jours : on ne mélange pas mois et jours."
} as const;

/** Noms des unités dans le message des familles mêlées */
const MIXED_NAMES: Record<DurationUnit, { one: string; many: string; feminine: boolean }> = {
	an: { one: 'année', many: 'années', feminine: true },
	mois: { one: 'mois', many: 'mois', feminine: false },
	semaine: { one: 'semaine', many: 'semaines', feminine: true },
	j: { one: 'jour', many: 'jours', feminine: false },
	h: { one: 'heure', many: 'heures', feminine: true },
	min: { one: 'minute', many: 'minutes', feminine: true },
	s: { one: 'seconde', many: 'secondes', feminine: true }
};

/**
 * Message des familles mêlées, avec les unités écrites par l'élève : « 1 mois 3 j » →
 * le message validé par David ; « 1 an 3 semaines » → « Une année n'a pas toujours le
 * même nombre de semaines : on ne mélange pas années et semaines. »
 */
function mixedFamiliesFeedback(parts: DurationPart[]): string {
	const calendar = parts.find((part) => FAMILY[part.unit] === 'calendar')?.unit ?? 'mois';
	const clock = parts.find((part) => FAMILY[part.unit] === 'clock')?.unit ?? 'j';
	const big = MIXED_NAMES[calendar];
	const small = MIXED_NAMES[clock];
	return (
		`${big.feminine ? 'Une' : 'Un'} ${big.one} n'a pas toujours le même nombre ` +
		`${/^[aeiouh]/.test(small.many) ? "d'" : 'de '}${small.many} : ` +
		`on ne mélange pas ${big.many} et ${small.many}.`
	);
}

// ============================================================================
// HELPERS
// ============================================================================

/**
 * Écriture d'unité lue, ramenée en minuscules si c'est un mot de deux lettres ou plus
 * (« Ans », « HEURES », « Min ») ; une lettre seule en majuscule n'est pas lue (J = joule,
 * H = henry : décision de David, outil 109). Null si ce n'est pas une écriture de durée.
 */
function durationWriting(letters: string): string | null {
	if (Object.hasOwn(UNIT_WRITINGS, letters)) return letters;
	const lower = letters.toLowerCase();
	return letters.length >= 2 && Object.hasOwn(UNIT_WRITINGS, lower) ? lower : null;
}

/** Nombre écrit à la française, sans bruit flottant : 7.5 → `7,5` */
function formatFrench(value: number): string {
	return String(Number(value.toFixed(6))).replace('.', ',');
}

/** Unité juste en dessous, dans la même famille (mois → aucune : les jours n'en sont pas) */
function nextSmallerUnit(unit: DurationUnit): DurationUnit | null {
	const next = UNIT_ORDER[UNIT_ORDER.indexOf(unit) + 1];
	return next && FAMILY[next] === FAMILY[unit] ? next : null;
}

/** Unité juste au-dessus, dans la même famille */
function nextLargerUnit(unit: DurationUnit): DurationUnit | null {
	const previous = UNIT_ORDER[UNIT_ORDER.indexOf(unit) - 1];
	return previous && FAMILY[previous] === FAMILY[unit] ? previous : null;
}

/** Un terme écrit pour l'élève : « 1 semaine », « 6 semaines », « 3 ans », « 5 mois » */
function termWriting(written: string, value: number, unit: DurationUnit): string {
	const plural = value >= 2 && (unit === 'semaine' || unit === 'an');
	return `${written} ${plural ? `${unit}s` : unit}`;
}

/**
 * Forme normalisée d'une durée (dans l'unité de base de la famille), de l'unité
 * `from` à l'unité `to` : 11 700 s de h à min → « 3 h 15 min ». Les termes nuls
 * sont omis.
 */
function normalizedWriting(total: number, from: DurationUnit, to: DurationUnit): string {
	const units = UNIT_ORDER.slice(UNIT_ORDER.indexOf(from), UNIT_ORDER.indexOf(to) + 1);
	let rest = total;
	const terms: string[] = [];
	units.forEach((unit, index) => {
		const isLast = index === units.length - 1;
		const amount = isLast ? rest / SIZE[unit] : Math.floor(rest / SIZE[unit] + 1e-9);
		rest -= amount * SIZE[unit];
		if (Math.abs(amount) > 1e-9) terms.push(termWriting(formatFrench(amount), amount, unit));
	});
	return terms.length > 0 ? terms.join(' ') : `0 ${to}`;
}

/** Vrai si les unités ne sont pas écrites de la plus grande à la plus petite, une fois chacune */
function outOfOrder(parts: DurationPart[]): boolean {
	const ranks = parts.map((part) => UNIT_ORDER.indexOf(part.unit));
	return ranks.some((rank, index) => index > 0 && rank <= ranks[index - 1]);
}

/** Saisie dont les raccourcis de MathLive sont remis en lettres (`sema\in es` → `semaines`) */
function undoShortcuts(latex: string): string {
	let text = latex;
	for (const [pattern, letters] of SHORTCUT_LETTERS) text = text.replace(pattern, letters);
	if (text !== latex) text = cleanStudentQuantityLatex(text);
	// Recollées seulement quand le mot entier est une écriture de durée, sans le
	// « et » qui peut le suivre (`sema in es et` → `semaines et`)
	return text.replace(LETTER_GROUPS, (group) => {
		const words = group.split(/\s+/);
		const followedByAnd = words.length > 2 && words[words.length - 1].toLowerCase() === 'et';
		const joined = (followedByAnd ? words.slice(0, -1) : words).join('');
		if (durationWriting(joined) === null) return group;
		return followedByAnd ? `${joined} ${words[words.length - 1]}` : joined;
	});
}

/** Découpe la saisie nettoyée en termes ; null si ce n'est pas une suite « nombre lettres » */
function readTerms(cleaned: string): { written: string; letters: string }[] | null {
	const terms: { written: string; letters: string }[] = [];
	TERM_PATTERN.lastIndex = 0;
	while (TERM_PATTERN.lastIndex < cleaned.length) {
		const match = TERM_PATTERN.exec(cleaned);
		if (!match || match[0] === '') return null;
		terms.push({ written: match[1], letters: match[2] });
	}
	return terms;
}

/** Vrai si un terme dépasse ce que contient l'unité au-dessus (75 min, 29 h, 10 j, 14 mois) */
function exceedsLargerUnit(part: DurationPart): boolean {
	const larger = nextLargerUnit(part.unit);
	return larger !== null && part.value >= SIZE[larger] / SIZE[part.unit];
}

function formIssue(parts: DurationPart[], total: number): DurationFormIssue | null {
	if (parts.some((part) => part.writtenUnit === 'mn')) {
		return { severity: 'error', feedback: DURATION_FEEDBACK.abbreviation };
	}

	if (outOfOrder(parts)) {
		return { severity: 'error', feedback: DURATION_FEEDBACK.order };
	}

	if (parts.some((part) => part.writtenUnit === null)) {
		const writing = parts.map((part) => termWriting(part.written, part.value, part.unit)).join(' ');
		return { severity: 'warning', feedback: `Précise l'unité : ${writing}.` };
	}

	if (parts.some((part, index) => index > 0 && exceedsLargerUnit(part))) {
		const writing = normalizedWriting(total, parts[0].unit, parts[parts.length - 1].unit);
		return { severity: 'warning', feedback: `Écris plutôt ${writing}.` };
	}

	return null;
}

// ============================================================================
// FONCTIONS PRINCIPALES
// ============================================================================

/**
 * Lit une saisie d'élève comme durée composée.
 *
 * Null quand ce n'en est pas une : durée simple (`3\,h`, `2,5\,h` : le chemin
 * ordinaire la lit déjà), nombre seul, lettres inconnues, nombre sans unité
 * ailleurs qu'à la fin. Un nombre décimal ailleurs qu'au dernier terme rend
 * `decimal-inside` (refus, avec la bonne écriture) ; mois ou années mêlés aux
 * semaines, jours… rendent `mixed-families`.
 * Un terme seul est lu quand le chemin ordinaire ne le lirait pas : `15\,mn`
 * (pour le message sur l'abréviation), `2\,années`, `3\,sem`.
 */
export function readCompositeDuration(latex: string): CompositeDurationReading | null {
	if (typeof latex !== 'string' || latex.includes('\\unit{')) return null;
	const raw = cleanStudentQuantityLatex(latex);
	const cleaned = undoShortcuts(raw);
	const terms = readTerms(cleaned);
	if (!terms || terms.length === 0) return null;

	const parts: DurationPart[] = [];
	// Décimal seulement au dernier terme (« 1 min 7,5 s ») ; ailleurs, la lecture
	// continue pour proposer la bonne écriture (« 2,5 h 15 min » → 2 h 45 min)
	let decimalInside = false;
	for (const [index, term] of terms.entries()) {
		const isLast = index === terms.length - 1;
		if (!isLast && /[.,]/.test(term.written)) decimalInside = true;
		const value = Number(term.written.replace(',', '.'));

		if (term.letters === '') {
			// Nombre sans unité : seulement en dernier, après une unité (« 2 h 15 »)
			const previous = parts[parts.length - 1];
			const inferred = isLast && previous ? nextSmallerUnit(previous.unit) : null;
			if (!inferred) return null;
			parts.push({ written: term.written, value, unit: inferred, writtenUnit: null });
			continue;
		}

		const writing = durationWriting(term.letters);
		if (writing === null) {
			// Vraie unité d'une autre grandeur (kg, m…) : incompatible ; sinon lettres inconnues
			const other = parseUnitExpression(term.letters);
			return other && !isDuration(other) ? { kind: 'foreign-unit' } : null;
		}
		parts.push({
			written: term.written,
			value,
			unit: UNIT_WRITINGS[writing],
			writtenUnit: writing
		});
	}

	// Un seul terme : durée simple, déjà lue par le chemin ordinaire — sauf « mn »,
	// les écritures que l'analyseur d'unités ne connaît pas (« années », « sem ») et
	// celles qu'un raccourci de MathLive a changées (« 6 sema\in es ») ou écrites en
	// majuscule (« 3 Ans »)
	if (parts.length === 1 && cleaned === raw && terms[0].letters === parts[0].writtenUnit) {
		const writing = parts[0].writtenUnit;
		if (writing !== 'mn' && writing !== null && parseUnitExpression(writing) !== null) return null;
	}

	// « 1 mois 3 j » : un mois n'a pas toujours le même nombre de jours
	if (new Set(parts.map((part) => FAMILY[part.unit])).size > 1) {
		return { kind: 'mixed-families', feedback: mixedFamiliesFeedback(parts) };
	}

	const total = parts.reduce((sum, part) => sum + part.value * SIZE[part.unit], 0);
	if (decimalInside) {
		// Unités dans le désordre ou répétées : c'est ce défaut-là qu'il faut dire
		// (la forme normalisée n'a pas de sens : « 2,5 min 1 h » donnerait « 0 h »)
		if (outOfOrder(parts)) {
			return { kind: 'decimal-inside', feedback: DURATION_FEEDBACK.order };
		}
		const writing = normalizedWriting(total, parts[0].unit, parts[parts.length - 1].unit);
		return {
			kind: 'decimal-inside',
			feedback: `Seule la dernière unité peut avoir une virgule : écris ${writing}.`
		};
	}
	const smallest = parts.reduce<DurationUnit>(
		(unit, part) => (SIZE[part.unit] < SIZE[unit] ? part.unit : unit),
		parts[0].unit
	);
	const inSmallest = Number((total / SIZE[smallest]).toFixed(9));

	return {
		kind: 'duration',
		// Relu par parseLatex : jamais `1e-7` (e = constante d'Euler)
		latex: `${numberToLatexSafe(inSmallest)}\\unit{${smallest}}`,
		multiPart: parts.length > 1,
		issue: formIssue(parts, total)
	};
}

/** Défaut de forme d'une durée composée (null si aucun, ou si ce n'en est pas une) */
export function compositeDurationFormIssue(latex: string): DurationFormIssue | null {
	const reading = readCompositeDuration(latex);
	return reading?.kind === 'duration' ? reading.issue : null;
}

/** Un attendu en durée composée, tel que l'écrit `{{eval}}` : `{2[h]}{30[min]}`, `{3[an]}{5[mois]}` */
const HOUSE_COMPOSITE_DURATION = /^(?:\{\d+\[(?:an|mois|semaine|j|h|min|s)\]\})+$/;

/** Une partie d'un attendu en durée composée : `2[h]` */
const HOUSE_DURATION_PART = /\{(\d+)\[(an|mois|semaine|j|h|min|s)\]\}/g;

/**
 * Un attendu écrit en durée composée par `{{eval}}` (`{2[h]}{58[min]}`, règle
 * commune de l'unité du résultat, 2026-11-02) ou par l'auteur (`{6[semaine]}{3[j]}`)
 * ramené à UNE grandeur, dans sa plus petite unité (`178[min]`, `45[j]`) : la forme
 * que lisent la correction et le clavier. Toute autre écriture est rendue telle
 * quelle, et aussi un attendu qui mêle mois et jours (`{1[mois]}{3[j]}`).
 */
export function singleExpectedDuration(expected: string): string {
	const trimmed = expected.trim();
	if (!HOUSE_COMPOSITE_DURATION.test(trimmed)) return expected;
	const parts = [...trimmed.matchAll(HOUSE_DURATION_PART)].map(([, count, unit]) => ({
		count: BigInt(count),
		unit: unit as DurationUnit
	}));
	if (new Set(parts.map((part) => FAMILY[part.unit])).size > 1) return expected;
	const smallest = parts.reduce<DurationUnit>(
		(unit, part) => (SIZE[part.unit] < SIZE[unit] ? part.unit : unit),
		parts[0].unit
	);
	const total = parts.reduce(
		(sum, part) => sum + (part.count * BigInt(SIZE[part.unit])) / BigInt(SIZE[smallest]),
		0n
	);
	return `${total}[${smallest}]`;
}

/** Un attendu en syntaxe maison dans une unité années-mois : `3[an]`, `41[mois]` */
const HOUSE_CALENDAR_QUANTITY = /^(\d+)(?:\.(\d+))?\[(an|ans|mois)\]$/;

function gcd(a: bigint, b: bigint): bigint {
	return b === 0n ? (a === 0n ? 1n : a) : gcd(b, a % b);
}

/** Mois dans une unité imposée années-mois, ou null */
function calendarMonthsOfWriting(writing: string): number | null {
	if (writing === 'mois') return 1;
	return writing === 'an' || writing === 'ans' ? 12 : null;
}

/**
 * Un attendu en années ou en mois réécrit dans l'unité imposée, années ou mois, avec
 * 1 an = 12 mois (`3[an]` imposé `mois` → `36[mois]`) : l'analyseur d'unités compterait
 * 365 j et 30 j (36,5 mois). Null si l'attendu ou l'unité imposée n'en sont pas. Valeur
 * sans écriture décimale finie (`73[mois]` en années) : l'attendu est rendu tel quel, et la
 * correction le compare avec 1 an = 12 mois (`calendarExpectedIn`).
 */
export function calendarExpectedInRequired(expected: string, required: string): string | null {
	const target = calendarMonthsOfWriting(required);
	const match = HOUSE_CALENDAR_QUANTITY.exec(singleExpectedDuration(expected).trim());
	if (target === null || !match) return null;
	const [, whole, fraction = '', unit] = match;
	const months = calendarMonthsOfWriting(unit) ?? 1;
	const n = BigInt(whole + fraction) * BigInt(months);
	const d = 10n ** BigInt(fraction.length) * BigInt(target);
	// `decimalString` veut une fraction irréductible (36/12 n'aurait pas d'écriture finie)
	const divisor = gcd(n, d);
	const text = decimalString({ n: n / divisor, d: d / divisor });
	return text === null ? expected : `${text}[${required}]`;
}

/** Mois dans une unité de la famille années-mois, d'après son coefficient (mois = 30 j, an = 365 j) */
const CALENDAR_MONTHS_BY_COEFFICIENT = new Map<number, { unit: 'an' | 'mois'; months: number }>([
	[2592000, { unit: 'mois', months: 1 }],
	[31536000, { unit: 'an', months: 12 }]
]);

/** L'unité années-mois d'une grandeur `valeur\unit{…}`, ou null */
function calendarUnitOf(latex: string): { unit: 'an' | 'mois'; months: number } | null {
	const quantity = parseLatexQuantity(latex);
	if (!quantity || !isDuration(quantity.unit) || quantity.unit.offset) return null;
	return CALENDAR_MONTHS_BY_COEFFICIENT.get(quantity.unit.coefficient) ?? null;
}

/**
 * Attendu en années ou en mois, réponse en années ou en mois : l'attendu est
 * réécrit, avec 1 an = 12 mois, dans l'unité imposée si c'en est une, sinon dans
 * celle de l'élève (`3\unit{an}` pour `36\,mois` → `36\unit{mois}`). Ailleurs,
 * l'analyseur d'unités compte 1 an = 365 j et 1 mois = 30 j, ce qui ferait
 * 3 ans ≠ 36 mois. Toute autre paire est rendue telle quelle.
 */
export function calendarExpectedIn(
	expectedLatex: string,
	studentLatex: string,
	requiredUnit?: string
): string {
	const expected = calendarUnitOf(expectedLatex);
	const student = calendarUnitOf(studentLatex);
	if (!expected || !student) return expectedLatex;
	const required = requiredUnit ? calendarUnitOf(`1\\unit{${requiredUnit}}`) : null;
	const target = required ?? student;
	if (target.unit === expected.unit) return expectedLatex;
	const value = parseLatexQuantity(expectedLatex)?.value;
	if (value === undefined) return expectedLatex;
	const converted = Number(((value * expected.months) / target.months).toFixed(9));
	return `${numberToLatexSafe(converted)}\\unit{${target.unit}}`;
}

/**
 * Unités longues écrites dans un attendu : `[j]`, `\unit{semaine}`… ; au pluriel aussi, tel que
 * `toLatex` l'accorde (`\unit{semaines}`, `\unit{ans}`, outil 110)
 */
const LONG_DURATION_WRITING = /\[(j|semaine|mois|an)s?\]|\\unit\{(j|semaine|mois|an)s?\}/g;

/**
 * Touches d'unités longues pour un attendu (David, 2026-11-30 : seulement quand
 * l'attendu les écrit) : `j` ou `semaine` → j et semaine ; `mois` ou `an` → mois et an.
 */
export function longDurationKeys(expected: string): string[] {
	const keys: string[] = [];
	for (const [, house, unit] of expected.matchAll(LONG_DURATION_WRITING)) {
		const family = FAMILY[(house ?? unit) as DurationUnit];
		const group = family === 'calendar' ? ['mois', 'an'] : ['j', 'semaine'];
		for (const key of group) if (!keys.includes(key)) keys.push(key);
	}
	return keys;
}

/** Noms de durée tels qu'un élève peut les taper : minuscules, majuscule initiale, capitales */
const DURATION_WORD_VARIANTS = Object.keys(UNIT_WRITINGS).flatMap((word) => [
	word,
	word[0].toUpperCase() + word.slice(1),
	word.toUpperCase()
]);

/**
 * Raccourcis d'un champ qui porte une case à unité : la table du champ moins ceux dont
 * les lettres se trouvent dans un nom de durée (« Minutes » → `M\in utes`, affiché
 * « M ∈ utes » ; « années » → `a\capées`), sauf `min`, qui s'affiche déjà « min ».
 * Rend une nouvelle table, celle d'origine n'est pas modifiée.
 */
export function withoutDurationWordShortcuts<T>(
	shortcuts: Readonly<Record<string, T>>
): Record<string, T> {
	return Object.fromEntries(
		Object.entries(shortcuts).filter(
			([key]) =>
				key === 'min' ||
				key.length < 2 ||
				!DURATION_WORD_VARIANTS.some((word) => word.includes(key))
		)
	);
}
