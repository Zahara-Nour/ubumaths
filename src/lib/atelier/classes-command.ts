/**
 * Atelier — `.classes`, regrouper une liste en classes, et l'histogramme
 * réglable de la vue Données
 *
 * Chantier lois-post-bac, PR L3b (phase 0 du lot 3 § 3, Q-L3-1 (a)) :
 *
 * - `.classes L pas 5`, `.classes L pas 5 de 0`, `.classes L : 0 ; 5 ; 10 ; 20`
 *   (et `.classes L` seule : les classes de départ de la carte). Réponse : le
 *   tableau classe / effectif / fréquence (densité si les largeurs diffèrent),
 *   puis l'histogramme dans l'Atelier. Le texte est le même dans `pnpm math` ;
 * - l'action « Histogramme » d'une carte de liste : classes de départ rondes,
 *   deux curseurs (largeur, début) qui ne changent que le dessin, et « Écrire »
 *   qui pose la ligne `.classes` correspondante dans la console.
 *
 * Le dessin passe par le parseur du bloc ```histogramme (mêmes contrôles, même
 * composant) ; au-delà des 20 classes du bloc, des classes de même largeur
 * gardent leur dessin (aucun quadrillage à calculer), jusqu'à 50.
 *
 * @module atelier/classes-command
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isList, isQualitative, type ListObject } from './types';
import {
	cleanDecimal,
	defaultClassWidth,
	groupIntoClasses,
	multipleBelow,
	type ClassSpec,
	type GroupedClasses
} from '#lib/statistics/grouping.ts';
import { formatStatNumber } from '#lib/statistics/format.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { STAT_CHART_LIMITS, type StatChartNode } from '#lib/ubumark/types/stat-chart.ts';
import { buildStatChartScene, type StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Types
// =============================================================================

export type ClassesResult =
	| { readonly ok: true; readonly text: string; readonly chart?: StatChartScene }
	| { readonly ok: false; readonly message: string };

/** L'histogramme d'une carte : le dessin, ou pourquoi il n'y en a pas */
export type ListHistogram =
	| { readonly ok: true; readonly node: StatChartNode; readonly classCount: number }
	| { readonly ok: false; readonly message: string };

/**
 * Ce que règlent les deux curseurs de l'histogramme d'une carte, en multiples
 * de `unit` (des entiers : aucun bruit de virgule flottante sous le curseur).
 */
export interface HistogramSettings {
	/** Le pas des deux curseurs */
	readonly unit: number;
	/** La largeur de départ, en unités */
	readonly width: number;
	/** Largeurs possibles, en unités (au plus 50 classes) */
	readonly widthMin: number;
	readonly widthMax: number;
	readonly min: number;
}

// =============================================================================
// Constantes
// =============================================================================

const USAGE =
	'Écris la commande ainsi : .classes L pas 5 (largeur des classes), .classes L pas 5 de 0 (début de la première classe), ou .classes L : 0 ; 5 ; 10 ; 20 (bornes des classes).';

/** Un nombre tapé : `5`, `0,5`, `-10`, `−10` */
const NUMBER = /^[-−]?\d+(?:[.,]\d+)?$/;

/** Le préfixe « Ligne n : » renvoie au texte généré, que l'élève ne voit pas */
const LINE_PREFIX = /^Ligne \d+ : /;

// =============================================================================
// Fonctions
// =============================================================================

function readNumber(written: string): number | null {
	const text = written.trim();
	return NUMBER.test(text) ? Number(text.replace('−', '-').replace(',', '.')) : null;
}

/** Un nombre de la réponse, à la française */
function french(value: number): string {
	return formatStatNumber(value, 'fr');
}

/** Au millième, à la française */
function thousandth(value: number): string {
	return formatStatNumber(roundNumber(value, 3), 'fr');
}

/**
 * Les valeurs d'une liste qu'on peut regrouper, ou pourquoi non — la même
 * raison pour la commande et pour la carte.
 */
export function groupableValues(
	list: ListObject
): { values: readonly number[] } | { problem: string } {
	if (isQualitative(list)) {
		return {
			problem: `${list.name} contient des mots : regrouper en classes demande des nombres.`
		};
	}
	// Une liste en erreur garde des valeurs, ou n'en a aucune : son message dit pourquoi
	if (list.status !== 'ok' && list.message !== undefined) return { problem: list.message };
	if (list.values.length === 0) return { problem: `« ${list.name} » n’a pas encore de valeurs.` };
	// −1e308 et 1e308 : une étendue infinie ne se découpe pas (revue)
	if (!Number.isFinite(Math.max(...list.values) - Math.min(...list.values))) {
		return {
			problem: `Les valeurs de ${list.name} sont trop écartées pour être regroupées en classes.`
		};
	}
	return { values: list.values };
}

/** `L pas 5 de 0`, `L : 0 ; 5 ; 10` → le nom et la façon de former les classes */
function readArgument(argument: string): { name: string; spec: ClassSpec | null } | null {
	const text = argument.trim();
	const colon = text.indexOf(':');
	if (colon !== -1) {
		const name = text.slice(0, colon).trim();
		const bounds = text
			.slice(colon + 1)
			.split(';')
			.map(readNumber);
		if (name === '' || /\s/.test(name) || bounds.some((b) => b === null)) return null;
		return { name, spec: { kind: 'bounds', bounds: bounds as number[] } };
	}
	const parts = text.split(/\s+/);
	const [name, ...rest] = parts;
	if (name === undefined || name === '') return null;
	if (rest.length === 0) return { name, spec: null };
	if (rest[0] !== 'pas' || (rest.length !== 2 && rest.length !== 4)) return null;
	const width = readNumber(rest[1]);
	if (width === null) return null;
	if (rest.length === 2) return { name, spec: { kind: 'step', width } };
	const start = rest[2] === 'de' ? readNumber(rest[3]) : null;
	if (start === null) return null;
	return { name, spec: { kind: 'step', width, start } };
}

/** `[150 ; 155[`, ou `[185 ; 190]` pour une dernière classe fermée */
function classLabel(lower: number, upper: number, closed: boolean): string {
	return `[${french(lower)} ; ${french(upper)}${closed ? ']' : '['}`;
}

/** La ligne d'en-tête : combien de classes, de quelle largeur, d'où à où */
function heading(name: string, grouped: GroupedClasses): string {
	const { classes } = grouped;
	const first = classes[0];
	const last = classes[classes.length - 1];
	const count = classes.length === 1 ? '1 classe' : `${classes.length} classes`;
	const widths = grouped.equalWidths
		? `de largeur ${french(cleanDecimal(first.upper - first.lower))}`
		: 'de largeurs différentes';
	const values = grouped.total === 1 ? '1 valeur' : `${grouped.total} valeurs`;
	return `${name} regroupée en ${count} ${widths}, de ${french(first.lower)} à ${french(last.upper)} (${values})`;
}

/** Le tableau classe / effectif / fréquence (densité si les largeurs diffèrent) */
function tableLines(grouped: GroupedClasses): string[] {
	const { classes, total } = grouped;
	return classes.map(({ lower, upper, count }, i) => {
		const closed = grouped.lastClosed && i === classes.length - 1;
		const cells = [`effectif ${count}`, `fréquence ${thousandth(count / total)}`];
		if (!grouped.equalWidths) cells.push(`densité ${thousandth(count / (upper - lower))}`);
		return `${classLabel(lower, upper, closed)} : ${cells.join(' ; ')}`;
	});
}

/** Une classe telle que l'écrit le bloc ```histogramme */
function blockClass(lower: number, upper: number, count: number): string {
	const bound = (value: number) => String(value).replace('.', ',');
	return `[${bound(lower)} ; ${bound(upper)}[ = ${count}`;
}

/**
 * Le dessin de ces classes, par le parseur du bloc ```histogramme. Au-delà de
 * ses 20 classes, des classes de même largeur gardent leur dessin : le bloc
 * est lu sur ses 20 premières, puis reçoit toutes les classes.
 */
function histogramNode(name: string, grouped: GroupedClasses): ListHistogram {
	const { classes } = grouped;
	const widened = classes.length > STAT_CHART_LIMITS.classes;
	if (widened && !grouped.equalWidths) {
		return {
			ok: false,
			message: `Histogramme impossible : au plus ${STAT_CHART_LIMITS.classes} classes de largeurs différentes.`
		};
	}
	const read = widened ? classes.slice(0, STAT_CHART_LIMITS.classes) : classes;
	const source = [
		`titre: Histogramme de ${name}`,
		`axes: ${name} ; Effectif`,
		...read.map(({ lower, upper, count }) => blockClass(lower, upper, count))
	].join('\n');
	const node = parseStatChartContent('histogramme', source);
	if (node.spec === null) {
		const reason = node.errors[0]?.message.replace(LINE_PREFIX, '') ?? 'classes illisibles';
		return { ok: false, message: `Histogramme impossible : ${reason}` };
	}
	if (!widened) return { ok: true, node, classCount: classes.length };
	const template = node.spec.data[0];
	const data = classes.map(({ lower, upper, count }, i) => ({
		...template,
		label: `[${french(lower)} ; ${french(upper)}[`,
		value: count,
		interval: { lower, upper },
		line: template.line + i
	}));
	return { ok: true, node: { ...node, spec: { ...node.spec, data } }, classCount: classes.length };
}

/** La largeur de départ d'une liste, et son début : le multiple de la largeur au-dessous du minimum */
function defaultSpec(values: readonly number[]): ClassSpec {
	return { kind: 'step', width: defaultClassWidth(values) };
}

/**
 * `.classes L pas 5`, `.classes L pas 5 de 0`, `.classes L : 0 ; 5 ; 10 ; 20`,
 * `.classes L` (classes de départ).
 *
 * @param argument ce qui suit `.classes`, le NOM de la liste tel que tapé
 */
export function classesCommand(atelier: CalcHolder, argument: string): ClassesResult {
	const read = readArgument(argument);
	if (read === null) return { ok: false, message: USAGE };
	const object = atelier.get(read.name);
	if (object === undefined || !isList(object)) {
		return { ok: false, message: `« ${read.name} » n’est pas une liste de l’atelier.` };
	}
	const groupable = groupableValues(object);
	if ('problem' in groupable) return { ok: false, message: groupable.problem };

	const outcome = groupIntoClasses(groupable.values, read.spec ?? defaultSpec(groupable.values));
	if (!outcome.ok) return outcome;
	const grouped = outcome.value;
	const lines = [heading(read.name, grouped), ...tableLines(grouped)];
	const drawn = histogramNode(read.name, grouped);
	if (!drawn.ok) return { ok: true, text: [...lines, drawn.message].join('\n') };
	return {
		ok: true,
		text: lines.join('\n'),
		chart: buildStatChartScene(drawn.node.spec!, { locale: 'fr' })
	};
}

/**
 * Les réglages de départ des curseurs de l'histogramme d'une liste : une
 * unité (la largeur de départ ÷ 10 si elle s'écrit 1 × 10ᵏ, sinon 10ᵏ), la
 * largeur de départ, les largeurs permises (de quoi faire de 1 à 50 classes).
 */
export function histogramSettings(values: readonly number[]): HistogramSettings {
	const width = defaultClassWidth(values);
	const power = 10 ** Math.floor(Math.log10(width) + 1e-9);
	const unit = cleanDecimal(Math.abs(width / power - 1) < 1e-9 ? power / 10 : power);
	const min = Math.min(...values);
	const range = Math.max(...values) - min;
	const units = (value: number) => Math.round(value / unit);
	// Assez large pour une seule classe ; assez fin pour 50 classes au plus, quel
	// que soit le début (une largeur w en donne au plus range / w + 1)
	const widthMax = Math.max(units(width), Math.ceil(range / unit - 1e-9));
	const widthMin = Math.max(1, Math.ceil(range / (49 * unit) - 1e-9));
	return { unit, width: units(width), widthMin: Math.min(widthMin, units(width)), widthMax, min };
}

/**
 * Les débuts permis pour cette largeur, en unités : au plus le minimum, et
 * moins d'une largeur au-dessous (sinon la première classe serait vide).
 */
export function startRange(
	settings: HistogramSettings,
	width: number
): { readonly low: number; readonly high: number } {
	const high = Math.floor(settings.min / settings.unit + 1e-9);
	return { low: high - width + 1, high };
}

/** Le début de départ pour cette largeur : le multiple de la largeur au-dessous du minimum */
export function defaultStart(settings: HistogramSettings, width: number): number {
	const real = multipleBelow(settings.min, cleanDecimal(width * settings.unit));
	return Math.round(real / settings.unit);
}

/** Une quantité de curseur en nombre réel */
export function fromUnits(settings: HistogramSettings, units: number): number {
	return cleanDecimal(units * settings.unit);
}

/** L'histogramme de la carte de `name`, classes de largeur `width` à partir de `start` */
export function listHistogram(
	atelier: CalcHolder,
	name: string,
	width: number,
	start: number
): ListHistogram {
	const object = atelier.get(name);
	if (object === undefined || !isList(object)) {
		return { ok: false, message: `« ${name} » n’est pas une liste.` };
	}
	const groupable = groupableValues(object);
	if ('problem' in groupable) return { ok: false, message: groupable.problem };
	const outcome = groupIntoClasses(groupable.values, { kind: 'step', width, start });
	if (!outcome.ok) return outcome;
	return histogramNode(name, outcome.value);
}

/** La ligne de console qui redonne ces classes : `.classes L pas 2 de 10` */
export function classesLine(name: string, width: number, start: number): string {
	// Comme l'élève le tape : virgule décimale, signe moins du clavier
	const typed = (value: number) => String(cleanDecimal(value)).replace('.', ',');
	return `.classes ${name} pas ${typed(width)} de ${typed(start)}`;
}
