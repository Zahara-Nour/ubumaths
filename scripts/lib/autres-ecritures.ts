/**
 * Autres écritures justes d'une réponse attendue — logique pure
 * =============================================================
 *
 * Un modèle peut refuser une réponse de même valeur que la sienne : `0,5` pour `\frac{1}{2}`,
 * `\frac{3e-3}{2}` pour `\frac{3}{2}(e-1)` (écarts V446, V447). Ses specs ne le voient pas quand
 * elles n'essaient que l'écriture attendue. Ce module écrit la même valeur autrement ;
 * `scripts/questions/sonde-ecritures.ts` soumet le résultat au juge.
 *
 * Limite : cinq réécritures seulement, reconnues sur le texte LaTeX. Une écriture qui n'est pas de
 * la même valeur (découpe malheureuse) est écartée par l'appelant, qui compare les valeurs.
 */

// ============================================================================
// TYPES
// ============================================================================

export type GenreEcriture =
	'décimal' | 'fraction séparée' | 'développé' | 'ordre des termes' | 'ln séparé';

export interface AutreEcriture {
	genre: GenreEcriture;
	latex: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Un décimal d'au plus trois chiffres après la virgule : au-delà, l'élève garde la fraction */
const PLUS_GRAND_DENOMINATEUR_DECIMAL = 1000;
/** Ce qui distingue une valeur exacte d'un simple calcul sur des nombres */
const VALEUR_EXACTE = /\\ln|\\mathrm|\\sqrt|\\pi/;
const MOTS_DE_FORME =
	/factoris|irréductible|développ|sous (la |une )?forme|scientifique|simplifi|fraction|écri(s|re|ture)|réduite?|exprime|décimal/i;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Retire les espaces et les `\left` / `\right`, sans effet sur la valeur */
export function nettoyer(latex: string): string {
	return latex
		.replace(/\\left|\\right/g, '')
		.replace(/\\[,;! ]/g, '')
		.trim();
}

/** Place du premier `+` ou `-` hors de toute parenthèse ou accolade, ou -1 */
export function positionSomme(latex: string): number {
	let profondeur = 0;
	for (let i = 0; i < latex.length; i++) {
		const c = latex[i];
		if (c === '{' || c === '(' || c === '[') profondeur++;
		else if (c === '}' || c === ')' || c === ']') profondeur--;
		else if (i > 0 && profondeur === 0 && (c === '+' || c === '-')) return i;
	}
	return -1;
}

/** Les accolades et parenthèses s'ouvrent et se ferment dans le texte lui-même */
function equilibre(latex: string): boolean {
	let profondeur = 0;
	for (const c of latex) {
		if (c === '{' || c === '(') profondeur++;
		else if ((c === '}' || c === ')') && --profondeur < 0) return false;
	}
	return profondeur === 0;
}

function decimal(latex: string): string | null {
	const m = /^(-?)\\[dt]?frac\{\s*(-?)(\d+)\s*\}\{\s*(\d+)\s*\}$/.exec(latex);
	if (!m) return null;
	const milliemes = (Number(m[3]) * PLUS_GRAND_DENOMINATEUR_DECIMAL) / Number(m[4]);
	if (!Number.isInteger(milliemes) || milliemes % PLUS_GRAND_DENOMINATEUR_DECIMAL === 0)
		return null;
	const signe = m[1] === m[2] ? '' : '-';
	return signe + String(milliemes / PLUS_GRAND_DENOMINATEUR_DECIMAL).replace('.', '{,}');
}

function fractionSeparee(latex: string): string | null {
	const m = /^\\[dt]?frac\{(.*)\}\{\s*(\d+)\s*\}$/.exec(latex);
	if (!m || !VALEUR_EXACTE.test(m[1])) return null;
	const i = positionSomme(m[1]);
	if (i < 0) return null;
	return `\\frac{${m[1].slice(0, i)}}{${m[2]}}${m[1][i]}\\frac{${m[1].slice(i + 1)}}{${m[2]}}`;
}

function developpe(latex: string): string | null {
	const m = /^(\d+)\((.*)\)$/.exec(latex);
	if (!m) return null;
	const i = positionSomme(m[2]);
	const [gauche, droite] = [m[2].slice(0, i).trim(), m[2].slice(i + 1).trim()];
	// `3 × 1` n'est pas une réponse d'élève : le terme entier est multiplié, l'autre reçoit le facteur
	if (i < 0 || positionSomme(droite) >= 0) return null;
	const fois = (terme: string): string | null => {
		if (/^\d+$/.test(terme)) return String(Number(terme) * Number(m[1]));
		return /^\\(ln|mathrm|sqrt|pi)/.test(terme) ? `${m[1]}${terme}` : null;
	};
	const [a, b] = [fois(gauche), fois(droite)];
	return a === null || b === null ? null : `${a}${m[2][i]}${b}`;
}

function autreOrdre(latex: string): string | null {
	const i = positionSomme(latex);
	if (i < 0 || !VALEUR_EXACTE.test(latex) || positionSomme(latex.slice(i + 1)) >= 0) return null;
	const [gauche, droite] = [latex.slice(0, i).trim(), latex.slice(i + 1).trim()];
	const suite = gauche.startsWith('-') ? gauche : `+${gauche}`;
	return latex[i] === '+' ? `${droite}${suite}` : `-${droite}${suite}`;
}

function lnSepare(latex: string): string | null {
	const m = /^(\d*)\\ln\s*\(\s*\\[dt]?frac\{(.*)\}\{(.*)\}\s*\)$/.exec(latex);
	// `\ln(\frac{a}{b})+\ln(\frac{c}{d})` : deux logarithmes, la découpe casserait les accolades
	if (!m || !equilibre(m[2]) || !equilibre(m[3])) return null;
	return `${m[1]}\\ln(${m[2]})-${m[1]}\\ln(${m[3]})`;
}

/** Les autres écritures de la même valeur que l'élève peut donner (au plus une par genre) */
export function autresEcritures(attendue: string): AutreEcriture[] {
	const latex = nettoyer(attendue);
	const candidates: [GenreEcriture, string | null][] = [
		['décimal', decimal(latex)],
		['fraction séparée', fractionSeparee(latex)],
		['développé', developpe(latex)],
		['ordre des termes', autreOrdre(latex)],
		['ln séparé', lnSepare(latex)]
	];
	return candidates.flatMap(([genre, ecrit]) => (ecrit === null ? [] : [{ genre, latex: ecrit }]));
}

/** L'énoncé parle-t-il de la forme de la réponse ? Alors le refus est peut-être voulu : à lire */
export function parleDeForme(...textes: (string | null | undefined)[]): boolean {
	return textes.some((texte) => MOTS_DE_FORME.test(texte ?? ''));
}

/** Remplace chaque lettre variable par un nombre, pour comparer deux expressions en ce point */
export function enUnPoint(latex: string, valeur: string): string {
	return latex
		.replace(/\\mathrm\{\s*e\s*\}/g, '\\E')
		.replace(/(?<![a-zA-Z\\])[a-zA-Z](?![a-zA-Z])/g, `(${valeur})`)
		.replace(/\\E(?![a-zA-Z])/g, '\\mathrm{e}');
}

/** `2/4` → la deuxième de quatre parts ; `null` si ce n'en est pas une */
export function lirePart(texte: string): { part: number; parts: number } | null {
	const m = /^(\d+)\/(\d+)$/.exec(texte);
	const [part, parts] = m ? [Number(m[1]), Number(m[2])] : [0, 0];
	return part >= 1 && part <= parts ? { part, parts } : null;
}
