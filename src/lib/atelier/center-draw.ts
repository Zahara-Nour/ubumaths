/**
 * Atelier — `.centrer` et `.tirer`, deux listes faites d'une autre
 *
 * Chantier lois-post-bac, PR L3h (phase 0 du lot 3 § 8) :
 *
 * - `.centrer L` crée la liste `Z` (le nom libre suivant si `Z` est pris) :
 *   z = (x − x̄) / σ, au millième ; `avec s` divise par s (n − 1) (Q-L3-8 (c)).
 *   Le texte dit la moyenne et l'écart type utilisés. Écart type nul : refus.
 *   Une case vide de L reste vide dans Z : les deux listes restent appariées
 *   par ligne (P1).
 * - `.tirer L 5` crée une liste de 5 individus tirés SANS remise, `avec remise`
 *   pour l'autre (Q-L3-9 (a)) ; graine dans la première ligne, comme
 *   `.échantillons`. Les entrées sont recopiées telles que tapées (`1/3`, les
 *   mots d'une liste qualitative).
 *
 * Sans écran (`pnpm math`), la liste créée s'écrit sous le texte.
 *
 * @module atelier/center-draw
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isList, isQualitative, MAX_LIST_VALUES, type ListObject } from './types';
import { individualEntries } from './parse';
import { holeMessage } from './cross';
import { nextName } from './names';
import { formatStatNumber } from '#lib/statistics/format.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import { sampleSummary } from '#lib/statistics/sample.ts';
import { createRandomSource, randomIndex, shuffled } from '#lib/utils/random.ts';

// =============================================================================
// Types
// =============================================================================

export type CenterDrawResult =
	{ readonly ok: true; readonly text: string } | { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

const CENTER_USAGE = 'Écris la commande ainsi : .centrer L (écart type σ), ou .centrer L avec s.';
const DRAW_USAGE = 'Écris la commande ainsi : .tirer L 5 (sans remise), ou .tirer L 5 avec remise.';

/** Le nom d'usage d'une variable centrée réduite */
const CENTERED_NAME = 'Z';

// =============================================================================
// Fonctions
// =============================================================================

function listNamed(atelier: CalcHolder, name: string): ListObject | CenterDrawResult {
	const object = atelier.get(name);
	if (object === undefined || !isList(object)) {
		return { ok: false, message: `« ${name} » n’est pas une liste de l’atelier.` };
	}
	return object;
}

/** Une valeur pour la phrase : `= 2` si elle s'écrit au millième, sinon `≈ 2,138` */
function valueText(value: number): string {
	const shown = roundNumber(value, 3);
	const exact = Math.abs(shown - value) <= 1e-9 * Math.max(1, Math.abs(value));
	return `${exact ? '=' : '≈'} ${formatStatNumber(shown, 'fr')}`;
}

/** Une valeur dans une case de la grille : virgule décimale, signe moins du clavier */
function cellText(value: number): string {
	const rounded = roundNumber(value, 3);
	// −0 s'écrirait « -0 »
	return rounded === 0 ? '0' : String(rounded).replace('.', ',');
}

/** Les valeurs d'une liste numérique créée, à la française */
function createdValues(atelier: CalcHolder, name: string): string[] {
	const created = atelier.get(name);
	if (created === undefined || !isList(created) || isQualitative(created)) return [];
	return created.values.map((value) => formatStatNumber(value, 'fr'));
}

/**
 * Sans écran : la liste créée sous le texte (`Z = −1,5 ; 0 ; 2`, `M = 1/3 ; 7`)
 *
 * @param shown les entrées à écrire : celles de la définition pour `.tirer`
 *   (`1/3` reste `1/3`), les valeurs au millième pour `.centrer`
 */
function listedLine(atelier: CalcHolder, name: string, shown: readonly string[]): string[] {
	if (atelier.screen !== undefined) return [];
	return [`${name} = ${shown.join(' ; ')}`];
}

/**
 * `.centrer L`, `.centrer L avec s` (`avec σ` dit le défaut).
 *
 * @param argument ce qui suit `.centrer`, le NOM de la liste tel que tapé
 */
export function centerCommand(atelier: CalcHolder, argument: string): CenterDrawResult {
	const match = /^(\S+)(?:\s+avec\s+(s|σ))?$/u.exec(argument.trim());
	if (match === null) return { ok: false, message: CENTER_USAGE };
	const [, name, written] = match;
	const corrected = written === 's';
	const list = listNamed(atelier, name);
	if ('ok' in list) return list;
	if (isQualitative(list)) {
		return {
			ok: false,
			message: `${name} contient des mots : centrer et réduire demande des nombres.`
		};
	}
	// Une liste en erreur (plus de 200 valeurs) garde des valeurs : son message dit pourquoi
	if (list.status !== 'ok' && list.message !== undefined)
		return { ok: false, message: list.message };
	const values = list.values;
	if (values.length === 0) return { ok: false, message: `« ${name} » n’a pas encore de valeurs.` };
	if (corrected && values.length === 1) {
		return {
			ok: false,
			message: `s demande au moins deux valeurs (division par n − 1) : ${name} n’en a qu’une.`
		};
	}
	if (values.every((value) => value === values[0])) {
		return {
			ok: false,
			message: `Toutes les valeurs de ${name} sont égales : son écart type est nul, on ne peut pas réduire.`
		};
	}
	let summary;
	try {
		summary = sampleSummary(values);
	} catch {
		return { ok: false, message: `Les valeurs de ${name} sont trop grandes pour être centrées.` };
	}
	const { count, mean } = summary;
	// σ² = s² × (n − 1) / n
	const deviation = corrected
		? summary.deviation
		: summary.deviation * Math.sqrt((count - 1) / count);
	if (!(deviation > 0) || !Number.isFinite(deviation)) {
		return {
			ok: false,
			message: `Toutes les valeurs de ${name} sont égales : son écart type est nul, on ne peut pas réduire.`
		};
	}

	// Une case par ligne de L : une case vide (ou illisible) reste vide, Z reste appariée
	const lastRow = list.rows.length === 0 ? 0 : Math.max(...list.rows);
	const cells: string[] = Array.from({ length: lastRow }, () => '');
	values.forEach((value, i) => {
		cells[list.rows[i] - 1] = cellText((value - mean) / deviation);
	});

	const target =
		atelier.get(CENTERED_NAME) === undefined ? CENTERED_NAME : nextName('list', atelier.names);
	const created = atelier.create({ kind: 'list', name: target, definition: cells.join(' ; ') });
	if (!created.ok) return { ok: false, message: created.message };

	const letter = corrected ? 's' : 'σ';
	return {
		ok: true,
		text: [
			`${name} centrée réduite → ${target} : z = (x − x̄) / ${letter}, au millième`,
			`moyenne x̄ ${valueText(mean)} ; écart type ${letter} ${valueText(deviation)} (division par ${corrected ? 'n − 1' : 'n'})`,
			...listedLine(atelier, target, createdValues(atelier, target))
		].join('\n')
	};
}

/**
 * `.tirer L 5`, `.tirer L 5 avec remise` (`sans remise` dit le défaut).
 *
 * @param argument ce qui suit `.tirer`, le NOM de la liste tel que tapé
 * @param seed la graine du tirage, affichée et rejouable
 */
export function drawCommand(atelier: CalcHolder, argument: string, seed: number): CenterDrawResult {
	const match = /^(\S+)\s+(\d+)(?:\s+(avec|sans)\s+remise)?$/u.exec(argument.trim());
	if (match === null) return { ok: false, message: DRAW_USAGE };
	const [, name, countText, how] = match;
	const replace = how === 'avec';
	const count = Number(countText);
	if (count === 0) return { ok: false, message: DRAW_USAGE };
	const list = listNamed(atelier, name);
	if ('ok' in list) return list;
	if (list.status !== 'ok' && list.message !== undefined)
		return { ok: false, message: list.message };

	// Les individus TELS QUE TAPÉS ; un trou décalerait les suivants (comme `.filtrer`)
	const read = individualEntries(list.definition, isQualitative(list));
	if ('hole' in read) return { ok: false, message: holeMessage(name, read.hole) };
	const individuals = read.entries;
	if (individuals.length === 0)
		return { ok: false, message: `« ${name} » n’a pas encore de valeurs.` };
	if (count > MAX_LIST_VALUES) {
		return {
			ok: false,
			message: `Une liste ne peut pas dépasser ${MAX_LIST_VALUES} valeurs : tire au plus ${MAX_LIST_VALUES} individus.`
		};
	}
	if (!replace && count > individuals.length) {
		return {
			ok: false,
			message: `${name} n’a que ${individuals.length} individus : on ne peut pas en tirer ${count} sans remise. Tire-en au plus ${individuals.length}, ou écris .tirer ${name} ${count} avec remise.`
		};
	}

	const random = createRandomSource(seed);
	const drawn = replace
		? Array.from({ length: count }, () => individuals[randomIndex(individuals.length, random)])
		: shuffled(individuals, random).slice(0, count);

	const target = nextName('list', atelier.names);
	const created = atelier.create({ kind: 'list', name: target, definition: drawn.join(' ; ') });
	if (!created.ok) return { ok: false, message: created.message };

	const who = count === 1 ? '1 individu tiré' : `${count} individus tirés`;
	return {
		ok: true,
		text: [
			`${who} au hasard ${replace ? 'avec' : 'sans'} remise dans ${name} (graine ${seed}) → ${target}`,
			...listedLine(atelier, target, drawn)
		].join('\n')
	};
}
