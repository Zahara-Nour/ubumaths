/**
 * Garde de rédaction des énoncés de modèles
 * =========================================
 *
 * Règles de docs/pratiques/enonces-redaction.md (décisions de David du 2026-12-15, chantier
 * `corrections-modeles`) que la machine sait lire :
 *  - une consigne commune (liste fermée) écrite en tête de l'énoncé, devant une formule seule,
 *    va dans `exerciseInstruction` ;
 *  - `exerciseInstruction` est prise dans la liste fermée ;
 *  - jamais de consigne à l'infinitif (impératif au tutoiement) ;
 *  - « Résous dans ℝ » : ℝ est implicite ;
 *  - équation à partir de la Seconde : une seule case `S = ?`, jamais `x = ?`.
 *
 * Appelée par `scripts/create-questions.ts` seulement (refus pour un modèle neuf, avertissement
 * pour un modèle déjà en base) ; jamais par `checkTemplate`, qui juge aussi la publication depuis
 * l'éditeur : un prof reste libre de rédiger ses modèles comme il l'entend.
 */

import type { QuestionTemplate } from '#lib/questions/types.ts';
import { HIGH_GRADES } from '#lib/types/grades.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Liste fermée des consignes communes (enonces-redaction.md, même ordre) */
export const COMMON_INSTRUCTIONS = [
	'Calcule.',
	'Calcule astucieusement.',
	'Complète.',
	'Complète avec le signe qui convient.',
	'Développe et réduis.',
	'Réduis.',
	'Factorise.',
	'Simplifie.',
	'Convertis.',
	"Écris sous la forme d'une seule puissance.",
	"Donne l'écriture décimale.",
	"Donne le résultat sous la forme d'une fraction irréductible.",
	'Résous.'
] as const;

type CommonInstruction = (typeof COMMON_INSTRUCTIONS)[number];

/** Apostrophe droite ou typographique */
const APOS = "['’]";

/**
 * Débuts d'énoncé qui sont une consigne commune, et la consigne à écrire (les plus longs d'abord :
 * « Calcule astucieusement » avant « Calcule »)
 */
const INSTRUCTION_VARIANTS: { pattern: RegExp; instruction: CommonInstruction }[] = [
	{
		pattern: /^calcule\s+(?:de\s+manière\s+astucieuse|astucieusement)/i,
		instruction: 'Calcule astucieusement.'
	},
	{ pattern: /^calcule(?![a-zà-ÿ])/i, instruction: 'Calcule.' },
	{
		pattern: /^complète\s+avec\s+le\s+(?:signe|symbole)\s+qui\s+convient/i,
		instruction: 'Complète avec le signe qui convient.'
	},
	{
		pattern: new RegExp(`^complète(?:\\s+l${APOS}égalité)?(?![a-zà-ÿ])`, 'i'),
		instruction: 'Complète.'
	},
	{ pattern: /^développe\s+et\s+réduis/i, instruction: 'Développe et réduis.' },
	{ pattern: /^réduis(?![a-zà-ÿ])/i, instruction: 'Réduis.' },
	{ pattern: /^factorise(?![a-zà-ÿ])/i, instruction: 'Factorise.' },
	{ pattern: /^simplifie(?![a-zà-ÿ])/i, instruction: 'Simplifie.' },
	{
		pattern: new RegExp(`^convertis(?:\\s+dans\\s+l${APOS}unité\\s+demandée)?(?![a-zà-ÿ])`, 'i'),
		instruction: 'Convertis.'
	},
	{
		pattern: new RegExp(
			`^(?:ré)?écris\\s+sous\\s+la\\s+forme\\s+d${APOS}une\\s+seule\\s+puissance(?:\\s+de\\s+\\$[^$]*\\$)?`,
			'i'
		),
		instruction: "Écris sous la forme d'une seule puissance."
	},
	{
		pattern: new RegExp(
			[
				'^écris\\s+ce\\s+nombre\\s+en\\s+écriture\\s+décimale',
				`^réécris\\s+sous\\s+la\\s+forme\\s+d${APOS}un\\s+nombre\\s+décimal`,
				'^écris\\s+la\\s+forme\\s+décimale(?:\\s+de\\s+la\\s+fraction)?',
				`^donne\\s+l${APOS}écriture\\s+décimale`
			].join('|'),
			'i'
		),
		instruction: "Donne l'écriture décimale."
	},
	{
		pattern: new RegExp(
			`^donne\\s+le\\s+résultat\\s+sous\\s+la\\s+forme\\s+d${APOS}une\\s+fraction\\s+irréductible`,
			'i'
		),
		instruction: "Donne le résultat sous la forme d'une fraction irréductible."
	},
	{
		pattern: new RegExp(`^résous(?:\\s+cette\\s+équation|\\s+l${APOS}équation)?(?![a-zà-ÿ])`, 'i'),
		instruction: 'Résous.'
	}
];

/**
 * Verbes de consigne à l'infinitif (en tête d'énoncé ou de consigne d'exercice). Une consigne seulement :
 * le verbe suivi d'un point, de deux-points, ou d'une formule qui finit la phrase (« Calculer $\\frac{p}{q}$
 * de $n$, c'est… », sujet d'une phrase de cours, n'en est pas une)
 */
const INFINITIVE_VERB =
	/^(?:calculer|résoudre|développer|réduire|factoriser|simplifier|compléter|convertir|écrire|réécrire|donner|déterminer|justifier|montrer|démontrer|tracer|placer|ranger|comparer|exprimer|encadrer|arrondir|dériver|construire|colorier|entourer|cocher|associer|lire|trouver)(?![a-zà-ÿ])/i;

function isInfinitiveInstruction(text: string): boolean {
	const match = INFINITIVE_VERB.exec(text);
	if (!match) return false;
	return /^\s*(?:[.:]|\$\$|\$[^$]*\$\s*(?:[.:]|\n|$))/.test(text.slice(match[0].length));
}

/** Consigne de résolution (impératif ou infinitif) en tête */
const SOLVE_START = /^(?:résous|résoudre)(?![a-zà-ÿ])/i;

/**
 * « Résous dans ℝ » sous toutes ses écritures (pas de drapeau `i` : `\R` n'est pas `\r`) ; ℝ*, ℝ+, ℝ², ℝ \ {0}
 * sont d'autres ensembles, qui restent dans l'énoncé
 */
const SOLVE_IN_REALS =
	/[Rr]ésou(?:s|dre)(?![a-zà-ÿ])[^$\n]{0,40}?dans\s*(?:\$\s*)?(?:\\(?:mathbb|Bbb)\s*(?:\{\s*R\s*\}|R(?![a-zA-Z]))|\\R(?![a-zA-Z])|ℝ)(?!\s*(?:[\^_*+²⁺⁻-]|\\setminus|\\smallsetminus|\\backslash))/;

/** Case « x = ? » (une lettre minuscule, indice permis) ; `S = ?` n'en est pas une */
const LETTER_CASE = /(?:^|[^\\a-zA-Z])[a-z](?:_\{?\w+\}?)?\s*=\s*\?/g;

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Le texte qui suit le début reconnu n'est-il fait que de formules ? (« Calcule $1\\,\\%$ de $c$. »
 * ou « Calcule $A$ pour $x = 3$. » portent une donnée hors des formules : consigne propre à la question)
 */
function onlyFormulasFollow(rest: string): boolean {
	if (!/^\s*[.:]?\s*\$/.test(rest)) return false;
	const outside = rest.replace(/\$\$[\s\S]*?\$\$/g, '').replace(/\$[^$]*\$/g, '');
	return !/[A-Za-zÀ-ÿ]/.test(outside);
}

/** Consigne commune écrite en tête de l'énoncé, devant une formule */
function commonInstructionIn(statement: string): CommonInstruction | null {
	const text = statement.trimStart();
	for (const { pattern, instruction } of INSTRUCTION_VARIANTS) {
		const match = pattern.exec(text);
		if (match && onlyFormulasFollow(text.slice(match[0].length))) return instruction;
	}
	return null;
}

/** Toutes les classes du modèle sont-elles au lycée (Seconde et après) ? */
function isHighSchool(grades: readonly string[] | undefined): boolean {
	const list = grades ?? [];
	return list.length > 0 && list.every((grade) => (HIGH_GRADES as string[]).includes(grade));
}

function normalizeApostrophes(text: string): string {
	return text.replace(/’/g, "'").trim();
}

/** Remarques sur la consigne d'exercice */
function instructionIssues(instruction: string | undefined): string[] {
	if (!instruction) return [];
	const issues: string[] = [];
	if (INFINITIVE_VERB.test(instruction.trim())) {
		issues.push(
			`consigne d'exercice « ${instruction} » à l'infinitif : l'écrire à l'impératif, avec un point`
		);
	} else if (
		!(COMMON_INSTRUCTIONS as readonly string[]).includes(normalizeApostrophes(instruction))
	) {
		issues.push(
			`consigne d'exercice « ${instruction} » hors de la liste des consignes communes (enonces-redaction.md)`
		);
	}
	return issues;
}

/** Remarques sur l'énoncé d'une variation */
function variationIssues(
	statement: string,
	instruction: string | undefined,
	highSchool: boolean
): string[] {
	const issues: string[] = [];
	const text = statement.trimStart();
	const common = commonInstructionIn(text);
	if (common) {
		issues.push(
			`consigne commune dans l'énoncé : la mettre en consigne d'exercice « ${common} » (\`exerciseInstruction\`) et ne garder que la formule`
		);
	}
	if (isInfinitiveInstruction(text)) {
		issues.push("consigne à l'infinitif : l'écrire à l'impératif (« Calcule. », « Résous. »)");
	}
	if (SOLVE_IN_REALS.test(text)) {
		issues.push('« Résous dans ℝ » : ℝ implicite, écrire « Résous. »');
	}
	if (highSchool) {
		const cases = text.match(LETTER_CASE) ?? [];
		const letterCases = cases.length;
		// Plusieurs inconnues (`x = ?` et `y = ?`) : un système, dont la réponse est un couple
		const unknowns = new Set(cases.map((found) => /[a-z]/.exec(found.replace(/^[^a-z]/, ''))?.[0]));
		const solving = SOLVE_START.test(text) || SOLVE_START.test((instruction ?? '').trim());
		// « ou » juste après une case (`$x=?$ ou $x=?$`, `x=? \\text{ ou } x=?`), pas « inférieur ou égal »
		const severalSolutions =
			letterCases >= 2 && /=\s*\?\s*\$?\s*(?:\\text\s*\{\s*)?ou(?![a-zà-ÿ])/.test(text);
		if (letterCases > 0 && unknowns.size === 1 && (solving || severalSolutions)) {
			issues.push(
				'équation à partir de la Seconde : une seule case `S = ?` (answerKind intervalles)'
			);
		}
	}
	return issues;
}

/**
 * Écarts d'un modèle aux règles de rédaction des énoncés (vide = conforme). Une ligne par écart,
 * préfixée par « consigne d'exercice » ou « variation N ».
 */
export function statementStyleIssues(template: Omit<QuestionTemplate, 'id'>): string[] {
	const instruction = template.exerciseInstruction;
	const highSchool = isHighSchool(template.grades);
	return [
		...instructionIssues(instruction),
		...template.variations.flatMap((variation, index) =>
			variationIssues(variation.statement ?? '', instruction, highSchool).map(
				(issue) => `variation ${index + 1} : ${issue}`
			)
		)
	];
}
