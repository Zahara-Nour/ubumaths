/**
 * Réponse d'un robot à produire (bloc ```robot, `produire: oui`)
 * ==============================================================
 *
 * Réponse de l'élève : son code, en notation texte (`robot-moteur.ts`). Réponse attendue
 * (`expectedAnswer` de la case) : la scène, puis un code le plus court, séparés par ` | ` :
 *
 *   `flèches 8x5 2,1 6,4 4,1 4,2 | → → → → ↑ ↑ ↑`
 *   `avance-pivote 8x5 2,1,droite 6,4 | avance de 4, pivote à gauche, avance de 3`
 *
 * (codage, quadrillage, départ, arrivée, puis les cases grises). Le juge rejoue le code de
 * l'élève sur la scène : tout code qui finit sur l'arrivée est juste.
 *
 * Robot à exécuter (`executer:`, outil n° 104) : la réponse de l'élève est la case qu'il a
 * touchée (`4,3`) ; l'attendue commence par `executer`, son arrivée est la case où le robot
 * s'arrête, son code celui du bloc :
 *
 *   `executer avance-pivote 6x5 1,1,droite 4,3 2,3 | avance de 3, pivote à gauche, avance de 2`
 *
 * @module ubumark/utils/robot-answer
 */

import { CODAGES, SENS, type Case, type RobotScene } from '../types/robot';
import { ecrireCode, lireCode, simuler } from './robot-moteur';
import type { Instruction } from '../types/robot';

// ============================================================================
// TYPES
// ============================================================================

export interface VerdictRobot {
	juste: boolean;
	/** Pourquoi c'est faux, pour l'élève ; absent pour un code vide ou une attente illisible */
	message?: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SEPARATEUR = ' | ';

export const ROBOT_SORTIE = 'Le robot sort du quadrillage.';
export const ROBOT_INTERDITE = 'Le robot bute sur une case grise.';
export const ROBOT_AILLEURS = 'Le robot n’arrive pas sur la case verte.';
/** Robot à exécuter : la case touchée est sur son trajet, mais ce n'est pas la dernière */
export const ROBOT_PASSE_SANS_ARRET = 'Le robot passe par cette case, mais il continue.';
/** Robot à exécuter : la case touchée n'est pas sur son trajet */
export const ROBOT_NE_PASSE_PAS = 'Le robot ne passe pas par cette case.';

/** Mot qui ouvre la réponse attendue d'un robot à exécuter */
const EXECUTER = 'executer';

const CASE = /^(\d+),(\d+)$/;
/** Case touchée par l'élève, espaces tolérés */
const CASE_TOUCHEE = /^\s*(\d+)\s*,\s*(\d+)\s*$/;

// ============================================================================
// SCÈNE EN TEXTE
// ============================================================================

const caseTexte = (c: Case) => `${c.col},${c.ligne}`;

function lireCase(mot: string | undefined): Case | null {
	const m = CASE.exec(mot ?? '');
	return m ? { col: Number(m[1]), ligne: Number(m[2]) } : null;
}

/** Écrire « case de l'élève » : `4,3` (réponse d'un robot à exécuter) */
export const ecrireCaseTouchee = caseTexte;

/** Lire la case touchée par l'élève ; null si ce n'est pas une case */
export function lireCaseTouchee(texte: string): Case | null {
	const m = CASE_TOUCHEE.exec(texte);
	return m ? { col: Number(m[1]), ligne: Number(m[2]) } : null;
}

/**
 * Réponse attendue d'une case robot. À produire : la scène et un code juste (`solution`, sinon
 * celui du bloc). À exécuter (`executer:`) : `executer`, la scène dont l'arrivée est la case où
 * le robot s'arrête, et le code du bloc.
 */
export function expectedRobotAnswer(
	scene: RobotScene & {
		executer?: readonly Instruction[] | null;
		solution?: readonly Instruction[] | null;
	},
	solution?: readonly Instruction[]
): string {
	const executer = scene.executer ?? null;
	const code = executer ?? solution ?? scene.solution ?? null;
	const arrivee = executer ? simuler(scene, executer).chemin.at(-1) : scene.arrivee;
	if (code === null || arrivee == null) throw new Error('robot sans arrivée ni code');
	const depart = caseTexte(scene.depart) + (scene.sens ? `,${scene.sens}` : '');
	const mots = [
		...(executer ? [EXECUTER] : []),
		scene.codage,
		`${scene.colonnes}x${scene.lignes}`,
		depart,
		caseTexte(arrivee),
		...scene.interdites.map(caseTexte)
	];
	return `${mots.join(' ')}${SEPARATEUR}${ecrireCode(code, scene.codage)}`;
}

/** Lit une réponse attendue ; null si elle n'a pas la forme écrite par `expectedRobotAnswer`. */
export function readExpectedRobotAnswer(expected: string): {
	/** `produire` : l'élève compose le code ; `executer` : il touche la case d'arrivée */
	mode: 'produire' | 'executer';
	/** Scène ; à exécuter, son arrivée est la case où le robot s'arrête */
	scene: RobotScene;
	/** Le code : un code juste (à produire), celui que suit le robot (à exécuter) */
	solution: string;
} | null {
	const at = expected.indexOf(SEPARATEUR);
	if (at < 0) return null;
	const tete = expected.slice(0, at).split(' ');
	const mode = tete[0] === EXECUTER ? 'executer' : 'produire';
	if (mode === 'executer') tete.shift();
	const [codageMot, taille, departMot, arriveeMot, ...grises] = tete;
	const codage = CODAGES.find((c) => c === codageMot);
	const dims = /^(\d+)x(\d+)$/.exec(taille ?? '');
	if (codage === undefined || dims === null) return null;
	const [departCase, sensMot] = (() => {
		const parts = (departMot ?? '').split(',');
		return [lireCase(parts.slice(0, 2).join(',')), parts[2]] as const;
	})();
	const sens = sensMot === undefined ? null : (SENS.find((s) => s === sensMot) ?? undefined);
	const arrivee = lireCase(arriveeMot);
	const interdites = grises.map(lireCase);
	if (departCase === null || sens === undefined || arrivee === null) return null;
	if (interdites.some((c) => c === null)) return null;
	if ((codage === 'avance-pivote') !== (sens !== null)) return null;
	return {
		mode,
		scene: {
			codage,
			colonnes: Number(dims[1]),
			lignes: Number(dims[2]),
			depart: departCase,
			sens,
			arrivee,
			interdites: interdites as Case[]
		},
		solution: expected.slice(at + SEPARATEUR.length)
	};
}

// ============================================================================
// JUGE
// ============================================================================

/**
 * Texte de la réponse attendue pour le corrigé : le code (à produire), la case d'arrivée en
 * mots (à exécuter) ; la chaîne telle quelle si elle est illisible.
 */
export function robotExpectedText(expected: string): string {
	const lu = readExpectedRobotAnswer(expected);
	if (lu === null) return expected;
	if (lu.mode === 'produire' || lu.scene.arrivee === null) return lu.solution;
	return `colonne ${lu.scene.arrivee.col}, ligne ${lu.scene.arrivee.ligne}`;
}

/** Robot à exécuter : la case touchée contre celle où le robot s'arrête */
function caseVerdict(userAnswer: string, scene: RobotScene, code: string): VerdictRobot {
	const touchee = lireCaseTouchee(userAnswer);
	const lu = lireCode(code, scene.codage);
	if (touchee === null || !lu.ok || scene.arrivee === null) return { juste: false };
	const memeCase = (c: Case) => c.col === touchee.col && c.ligne === touchee.ligne;
	if (memeCase(scene.arrivee)) return { juste: true };
	const chemin = simuler({ ...scene, arrivee: null }, lu.instructions).chemin;
	if (chemin.some(memeCase)) return { juste: false, message: ROBOT_PASSE_SANS_ARRET };
	return { juste: false, message: ROBOT_NE_PASSE_PAS };
}

/** Verdict de la réponse de l'élève ; une réponse attendue illisible n'est jamais juste. */
export function robotAnswerVerdict(userAnswer: string, expected: string): VerdictRobot {
	const lu = readExpectedRobotAnswer(expected);
	if (lu === null) return { juste: false };
	if (lu.mode === 'executer') return caseVerdict(userAnswer, lu.scene, lu.solution);
	const code = lireCode(userAnswer, lu.scene.codage);
	if (!code.ok) return { juste: false, message: code.message };
	if (code.instructions.length === 0) return { juste: false };
	const trajet = simuler(lu.scene, code.instructions);
	if (trajet.fin === 'arrivée') return { juste: true };
	if (trajet.fin === 'sortie') return { juste: false, message: ROBOT_SORTIE };
	if (trajet.fin === 'interdite') return { juste: false, message: ROBOT_INTERDITE };
	return { juste: false, message: ROBOT_AILLEURS };
}

export function isRobotAnswerCorrect(userAnswer: string, expected: string): boolean {
	return robotAnswerVerdict(userAnswer, expected).juste;
}
