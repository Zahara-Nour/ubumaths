/**
 * L'application Hasard de la calculatrice du collège (K4 du chantier
 * calculatrice, décision 17).
 *
 * Tirer une fois un entier entre a et b (raccourcis dé et pièce) ; simuler n
 * répétitions d'un dé, d'une pièce, de la somme de deux dés ou d'une urne
 * (tirages avec remise) → effectifs et fréquences observées par issue, et la
 * fréquence de chaque issue au fil des répétitions (stabilisation, 3e).
 *
 * Le tirage reste à la calculatrice : rien pour le registre (décision 17).
 * ⚠️ Aucune probabilité théorique ici : la donner ferait l'exercice.
 *
 * Les réglages sont gardés tels que l'élève les a tapés (textes) : la page les
 * rouvre à l'identique, et un refus d'une phrase dit ce qui ne va pas.
 *
 * @module calculator/hasard
 */

import type { RandomSource } from '#lib/utils/random.ts';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';

// Types

export type Experiment = 'die' | 'coin' | 'two-dice' | 'urn';

export interface UrnColor {
	/** Le nom de la couleur, tel que tapé */
	readonly name: string;
	/** Le nombre de boules, tel que tapé */
	readonly count: string;
}

/** Ce que l'élève a réglé, tel qu'il l'a tapé. */
export interface HasardSettings {
	/** Tirer une fois : un entier entre `low` et `high` */
	readonly low: string;
	readonly high: string;
	readonly experiment: Experiment;
	readonly repetitions: string;
	readonly urn: readonly UrnColor[];
}

export type HasardOutcome<T> =
	{ readonly ok: true; readonly value: T } | { readonly ok: false; readonly message: string };

export interface SimulationIssue {
	readonly label: string;
	readonly count: number;
}

export interface Simulation {
	readonly n: number;
	readonly issues: readonly SimulationIssue[];
	/** Les rangs (de 1 à n) où la fréquence est relevée ; au plus `TRACK_POINTS` */
	readonly steps: readonly number[];
	/** Pour chaque issue, sa fréquence observée à chacun de ces rangs */
	readonly tracks: readonly (readonly number[])[];
}

// Constantes

export const EXPERIMENTS: readonly Experiment[] = ['die', 'coin', 'two-dice', 'urn'];

export const EXPERIMENT_LABELS: Readonly<Record<Experiment, string>> = {
	die: 'Un dé',
	coin: 'Une pièce',
	'two-dice': 'Somme de deux dés',
	urn: 'Une urne'
};

/** Les choix tout faits du nombre de répétitions (décision 17) ; on peut aussi taper n. */
export const REPETITION_CHOICES: readonly number[] = [10, 100, 1000, 10000];

/** K4-L1 : au-delà, refus qui dit la borne. */
export const MAX_REPETITIONS = 100_000;

/** Points relevés de la fréquence au fil des répétitions : invisible à l'œil, léger. */
export const TRACK_POINTS = 500;

export const MAX_URN_COLORS = 8;
export const MAX_BALLS = 1000;
const MAX_BOUND = 1_000_000_000;
/** Longueur d'un champ tapé : un nom de couleur, un nombre */
export const MAX_FIELD_LENGTH = 20;

export const DEFAULT_HASARD: HasardSettings = {
	low: '1',
	high: '6',
	experiment: 'die',
	repetitions: '1000',
	urn: [
		{ name: 'rouge', count: '3' },
		{ name: 'bleue', count: '2' }
	]
};

const COIN_FACES = ['Pile', 'Face'] as const;
const WHOLE_NUMBER = /^[-−]?\d+$/;

// Fonctions

function refusal<T>(message: string): HasardOutcome<T> {
	return { ok: false, message };
}

/** 100000 → « 100 000 », comme dans un message à l'élève. */
export function grouped(value: number): string {
	return groupNumberText(String(value), ' ').replace('-', '−');
}

/** Un entier tapé (`10 000`, `−3`), ou `null` (vide, décimal, lettres). */
export function readWholeNumber(text: string): number | null {
	const compact = text.replace(/\s/g, '');
	if (!WHOLE_NUMBER.test(compact)) return null;
	const value = Number(compact.replace('−', '-'));
	return Number.isSafeInteger(value) ? value : null;
}

/** Tirer une fois un entier entre a et b, bornes comprises (K4-N1, K4-E1). */
export function drawBetween(
	lowText: string,
	highText: string,
	random: RandomSource
): HasardOutcome<number> {
	const low = readWholeNumber(lowText);
	const high = readWholeNumber(highText);
	if (low === null || high === null)
		return refusal('Les deux bornes doivent être des nombres entiers.');
	if (Math.abs(low) > MAX_BOUND || Math.abs(high) > MAX_BOUND) {
		return refusal(
			`Les bornes doivent rester entre ${grouped(-MAX_BOUND)} et ${grouped(MAX_BOUND)}.`
		);
	}
	if (low > high) return refusal('Le premier nombre doit être plus petit que le second.');
	return { ok: true, value: low + Math.min(high - low, Math.floor((high - low + 1) * random())) };
}

/** Pile ou face. */
export function flipCoin(random: RandomSource): (typeof COIN_FACES)[number] {
	return COIN_FACES[Math.min(1, Math.floor(2 * random()))];
}

/** Les issues d'une expérience et le tirage d'un indice d'issue. */
function prepare(
	settings: HasardSettings
): HasardOutcome<{ labels: string[]; draw: (random: RandomSource) => number }> {
	switch (settings.experiment) {
		case 'die':
			return {
				ok: true,
				value: {
					labels: ['1', '2', '3', '4', '5', '6'],
					draw: (random) => Math.min(5, Math.floor(6 * random()))
				}
			};
		case 'coin':
			return {
				ok: true,
				value: { labels: [...COIN_FACES], draw: (random) => Math.min(1, Math.floor(2 * random())) }
			};
		case 'two-dice':
			return {
				ok: true,
				value: {
					labels: Array.from({ length: 11 }, (_, k) => String(k + 2)),
					// La somme moins 2 : de 0 à 10
					draw: (random) =>
						Math.min(5, Math.floor(6 * random())) + Math.min(5, Math.floor(6 * random()))
				}
			};
		case 'urn':
			return prepareUrn(settings.urn);
	}
}

/** L'urne : des noms distincts, des nombres de boules entiers, au moins une boule. */
function prepareUrn(
	urn: readonly UrnColor[]
): HasardOutcome<{ labels: string[]; draw: (random: RandomSource) => number }> {
	const labels: string[] = [];
	const counts: number[] = [];
	for (const color of urn.slice(0, MAX_URN_COLORS)) {
		const name = color.name.trim();
		if (name === '') return refusal('Donne un nom à chaque couleur de l’urne.');
		if (labels.some((label) => label.toLowerCase() === name.toLowerCase())) {
			return refusal(`Deux couleurs ont le même nom : « ${name} ».`);
		}
		const count = readWholeNumber(color.count);
		if (count === null || count < 0 || count > MAX_BALLS) {
			return refusal(
				`Le nombre de boules « ${name} » doit être un nombre entier entre 0 et ${grouped(MAX_BALLS)}.`
			);
		}
		labels.push(name);
		counts.push(count);
	}
	const total = counts.reduce((sum, count) => sum + count, 0);
	if (total === 0) return refusal('L’urne est vide : mets-y au moins une boule.');

	// Boule k (de 0 à total − 1) → sa couleur ; une couleur sans boule n'est jamais tirée
	const owner: number[] = counts.flatMap((count, index) =>
		Array.from({ length: count }, () => index)
	);
	return {
		ok: true,
		value: { labels, draw: (random) => owner[Math.min(total - 1, Math.floor(total * random()))] }
	};
}

/** Les rangs où relever la fréquence : tous jusqu'à `TRACK_POINTS`, sinon régulièrement espacés. */
function trackSteps(n: number): number[] {
	if (n <= TRACK_POINTS) return Array.from({ length: n }, (_, k) => k + 1);
	return Array.from({ length: TRACK_POINTS }, (_, k) =>
		Math.round(1 + (k * (n - 1)) / (TRACK_POINTS - 1))
	);
}

/** Simuler n répétitions (K4-N1, K4-N2, K4-L1, K4-E1). */
export function simulate(
	settings: HasardSettings,
	random: RandomSource
): HasardOutcome<Simulation> {
	const n = readWholeNumber(settings.repetitions);
	if (n === null) return refusal('Le nombre de répétitions doit être un nombre entier.');
	if (n < 1) return refusal('Il faut au moins une répétition.');
	if (n > MAX_REPETITIONS) return refusal(`Au plus ${grouped(MAX_REPETITIONS)} répétitions.`);

	const prepared = prepare(settings);
	if (!prepared.ok) return prepared;
	const { labels, draw } = prepared.value;

	const counts = Array.from({ length: labels.length }, () => 0);
	const steps = trackSteps(n);
	const tracks = labels.map(() => [] as number[]);
	let next = 0;
	for (let k = 1; k <= n; k++) {
		counts[draw(random)]++;
		if (steps[next] === k) {
			for (let i = 0; i < labels.length; i++) tracks[i].push(counts[i] / k);
			next++;
		}
	}
	return {
		ok: true,
		value: {
			n,
			issues: labels.map((label, i) => ({ label, count: counts[i] })),
			steps,
			tracks
		}
	};
}

/**
 * Fréquence observée : exacte jusqu'à quatre décimales, sinon arrondie et précédée de ≈ ;
 * une issue sortie trop peu pour l'arrondi s'écrit « < 0,0001 », jamais « ≈ 0 ».
 */
export function formatFrequency(count: number, n: number): string {
	if (count > 0 && count * 20_000 < n) return '< 0,0001';
	const rounded = Math.round((count / n) * 10_000) / 10_000;
	// En entiers : 0,167 × 1000 n'est pas 167 en flottants
	const exact = (count * 10_000) % n === 0;
	const text = String(rounded).replace('.', ',');
	return exact ? text : `≈ ${text}`;
}
