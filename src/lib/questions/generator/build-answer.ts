/**
 * Réponse attendue d'un bloc qui porte sa case (à construire ou à placer)
 * =====================================================================
 *
 * Lit le texte du bloc (variables résolues, sans clôtures) : la valeur de
 * `construire:` (```collection, ```monnaie) ou la graduation d'un point de
 * `placer:` (```line, écrite par `placerAnswer`, comme la réponse de l'élève ; droite
 * à graduer, `graduer: 3` : le nombre de parts `3`, puis la valeur de chaque point),
 * ou l'heure de `placer:` (```horloge, sur le cadran de 12 : `9 h 25`), ou
 * l'effectif d'une barre de `placer:` (```barres, `12` ; avec `axe: à choisir`,
 * la première case est l'échelle, `5`), ou une des cinq valeurs d'une boîte de
 * `placer:` (```boite-a-moustaches, `11` : minimum, Q1, médiane, Q3, maximum,
 * boîte après boîte), ou le rang ÉCRIT de
 * l'étiquette d'une place (```ranger, `2` ; le générateur le change en position
 * affichée après le mélange), ou le rang ÉCRIT de la bonne étiquette d'un élément
 * (```associer, `1` ; changé de même en position affichée), ou le rang ÉCRIT de la bonne étiquette
 * d'un trou (```trous, de même), ou les parts à colorier d'une figure (```partage,
 * `colorier: 3/8` : `3/8`, parts à colorier sur parts de la figure), ou la vue ou
 * les vues d'un assemblage de cubes (```cubes, `dessiner: face` : `100/111` ;
 * `retrouver: face` : `face : 2 1 / 1 2`), ou les coordonnées d'un point à placer
 * dans un repère (```courbe, `placer: A=(2 ; 3)` : `2;3`, écrites par `pointAnswer`,
 * comme la réponse de l'élève), ou l'équation d'une droite à tracer (```courbe,
 * `tracer: y = 2x - 1` : `y = 2x - 1`, normalisée par le parseur), ou un terme d'un
 * escalier à construire (```courbe, `construire N` : `escalier k=1 ; u0=0 ; marge=0.12 ;
 * f=sqrt(2*(x)+3)`, une case par terme), ou la mesure principale d'un point à placer sur le
 * cercle trigonométrique (```trig, `placer: M = -pi/4` : `-\frac{\pi}{4}`).
 *
 * @module questions/generator/build-answer
 */

import type { BuildKind } from '../types';
import { parseCollectionContent } from '#lib/ubumark/parser/collection-parser.ts';
import { parseMonnaieContent } from '#lib/ubumark/parser/monnaie-parser.ts';
import { amountAnswer, toCents } from '#lib/ubumark/utils/monnaie-valeurs.ts';
import { parseNumberLineContent } from '#lib/ubumark/parser/number-line-parser.ts';
import { parseHorlogeContent } from '#lib/ubumark/parser/horloge-parser.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { parseRangerContent } from '#lib/ubumark/parser/ranger-parser.ts';
import { missingLabelMessage, parseAssocierContent } from '#lib/ubumark/parser/associer-parser.ts';
import { emptyHoleMessage, parseTrousContent } from '#lib/ubumark/parser/trous-parser.ts';
import { adaptedScale, barsCaseCount } from '#lib/ubumark/utils/barres-placer.ts';
import {
	boxesToPlace,
	boxPlotCaseCount,
	boxValueAnswer,
	CASES_PER_BOX
} from '#lib/ubumark/utils/boxplot-placer.ts';
import { RANGER_MIN_LABELS_IN_QUESTION } from '#lib/ubumark/utils/ranger.ts';
import { parsePartageContent } from '#lib/ubumark/parser/partage-parser.ts';
import { expectedColoringAnswer } from '#lib/ubumark/utils/partage-colorier.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import { expectedCubesAnswer } from '#lib/ubumark/utils/cubes-gestes.ts';
import { expectedPatronAnswer } from '#lib/ubumark/utils/patron-gestes.ts';
import { expectedSolideAnswer } from '#lib/ubumark/utils/solide-gestes.ts';
import { timeText } from '#lib/ubumark/utils/horloge-placer.ts';
import { indexOfValue, placerAnswer } from '#lib/ubumark/utils/number-line-placer.ts';
import {
	graduerCaseCount,
	graduerPointAnswer,
	partsAnswer
} from '#lib/ubumark/utils/number-line-graduer.ts';
import { expectedInterval, representerAnswer } from '#lib/ubumark/utils/number-line-representer.ts';
import { numVal } from '#lib/ubumark/utils/number-line-render.ts';
import { parseCourbeContent } from '#lib/ubumark/parser/courbe-parser.ts';
import { pointAnswer } from '#lib/ubumark/utils/courbe-placer.ts';
import { vectorExpected } from '#lib/ubumark/utils/courbe-vecteur.ts';
import { curveExpected } from '#lib/ubumark/utils/courbe-tracee.ts';
import { staircaseExpected } from '#lib/ubumark/utils/courbe-construire.ts';
import { parseTrigCircleContent } from '#lib/ubumark/parser/trig-circle-parser.ts';
import { expectedStepAnswer, stepOfRadians } from '#lib/ubumark/utils/trig-placer.ts';
import { hasMaskedValue } from '#lib/ubumark/utils/masked-value.ts';
import { parseTortueContent } from '#lib/ubumark/parser/tortue-parser.ts';
import { expectedTortueAnswer } from '#lib/ubumark/utils/tortue-answer.ts';
import { parseCalculContent } from '#lib/ubumark/parser/calcul-parser.ts';
import { expectedCalculAnswer } from '#lib/ubumark/utils/calcul-answer.ts';
import { parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
import { expectedRobotAnswer } from '#lib/ubumark/utils/robot-answer.ts';
import { parseLabyrintheContent } from '#lib/ubumark/parser/labyrinthe-parser.ts';
import { expectedLabyrintheAnswer } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import { parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
import { expectedRayerAnswer } from '#lib/ubumark/utils/rayer-answer.ts';
import { parseTraverserContent } from '#lib/ubumark/parser/traverser-parser.ts';
import { expectedTraverserAnswer } from '#lib/ubumark/utils/traverser-answer.ts';
import { parseYohakuContent } from '#lib/ubumark/parser/yohaku-parser.ts';
import { expectedYohakuAnswer } from '#lib/ubumark/utils/yohaku-answer.ts';
import { parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
import { expectedTableurAnswer } from '#lib/ubumark/utils/tableur-answer.ts';
import { parseEchiquierContent } from '#lib/ubumark/parser/echiquier-parser.ts';
import { expectedEchiquierAnswer } from '#lib/ubumark/utils/echiquier-answer.ts';
import { parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
import { expectedMotifAnswer } from '#lib/ubumark/utils/motif-answer.ts';
import { parsePythonAEcrireContent } from '#lib/ubumark/parser/python-a-ecrire-parser.ts';
import { expectedPythonAnswer } from '#lib/questions/python/python-answer.ts';
import { parseSchemaBarresContent } from '#lib/ubumark/parser/schema-barres-parser.ts';

// Constantes

const MOTIF_MASQUEE_DANS_LE_MODELE =
	'etape: ? est réservé à l’énoncé masqué : dessine la dernière étape';

/** Blocs dont l'énoncé d'évaluation masque la valeur (`masked-statement.ts`) */
const MASKABLE_KINDS = new Set<BuildKind>([
	'line',
	'courbe',
	'trig',
	'tortue',
	'calcul',
	'horloge',
	'collection',
	'monnaie',
	'partage',
	'barres',
	'boite-a-moustaches'
]);
export const MASKED_IN_TEMPLATE =
	'« ? » à la place d’une valeur : écris la valeur attendue (le « ? » est réservé à l’énoncé envoyé pendant une évaluation)';
const CASE_IS_AUTOMATIC = 'case: est posée automatiquement, retirer cette ligne du bloc';

// Functions

/**
 * Nombre de cases du bloc : une par point d'une droite à placer, une par barre d'un
 * diagramme à construire, une par étiquette à ranger, une par élément à associer, une
 * par trou d'un texte à trous, une
 * par point d'un repère, sinon
 * une ; un bloc illisible compte une case (refusé au générateur avec ses messages)
 */
export function buildCaseCount(kind: BuildKind, source: string): number {
	if (kind === 'line') {
		const node = parseNumberLineContent(source).node;
		// Droite à graduer : la case des parts, puis une par point
		if (node?.graduer) return graduerCaseCount(node);
		return Math.max(1, node?.placer?.length ?? 1);
	}
	if (kind === 'ranger') return Math.max(1, parseRangerContent(source).labels.length);
	if (kind === 'associer') return Math.max(1, parseAssocierContent(source).items.length);
	if (kind === 'trous') return Math.max(1, parseTrousContent(source).answers.length);
	// Formule de tableur : une case par cellule `?`
	if (kind === 'tableur') return Math.max(1, parseTableurContent(source).spec?.cases.length ?? 1);
	if (kind === 'courbe') {
		const spec = parseCourbeContent(source).spec;
		// Escalier à construire : une case par terme
		return Math.max(1, spec?.construire?.terms.length ?? spec?.placer?.length ?? 1);
	}
	if (kind === 'trig') return Math.max(1, parseTrigCircleContent(source).node?.placer?.length ?? 1);
	if (kind === 'barres') {
		const spec = parseStatChartContent('barres', source).spec;
		return Math.max(1, spec ? barsCaseCount(spec) : 1);
	}
	if (kind === 'boite-a-moustaches') {
		const spec = parseStatChartContent('boite-a-moustaches', source).spec;
		return Math.max(1, spec ? boxPlotCaseCount(spec) : 1);
	}
	// Schéma en barres : une case par nombre caché (`?12`)
	if (kind === 'schema-barres') {
		return Math.max(1, parseSchemaBarresContent(source).spec?.cases.length ?? 1);
	}
	return 1;
}

/**
 * La réponse du bloc (droite à placer : celle du point de rang `point` ; diagramme
 * en barres : celle de la barre à construire de rang `point` ; étiquettes à ranger :
 * le rang écrit de la place `point`), ou les messages qui l'empêchent (pour le prof)
 */
export function buildAnswerOf(
	kind: BuildKind,
	source: string,
	point = 0
): { answer: string } | { errors: string[] } {
	// `?` : forme réservée à l'énoncé envoyé pendant une évaluation (rien à attendre)
	if (MASKABLE_KINDS.has(kind) && hasMaskedValue(source)) return { errors: [MASKED_IN_TEMPLATE] };
	if (kind === 'tortue') {
		// Programme tortue : le niveau (`niveau:`), la comparaison, le nombre maximal de blocs
		// (`blocs:`) et le programme de référence (`attendu:`)
		const node = parseTortueContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors.map((e) => e.message) };
		if (node.spec?.attendu == null) return { errors: ['attendu: absent'] };
		return {
			answer: expectedTortueAnswer(
				node.spec.comparer,
				node.spec.attendu,
				node.spec.blocsMax,
				node.spec.niveau
			)
		};
	}
	if (kind === 'calcul') {
		// Programme de calcul : les nombres d'essai et le programme de référence (`attendu:`)
		const node = parseCalculContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors.map((e) => e.message) };
		if (node.spec?.attendu == null) return { errors: ['attendu: absent'] };
		return { answer: expectedCalculAnswer(node.spec.essais, node.spec.attendu, node.spec.niveau) };
	}
	if (kind === 'robot') {
		// Robot à produire : la scène et un code le plus court (le juge rejoue celui de l'élève) ;
		// à exécuter (outil n° 104) : la scène, la case où le robot s'arrête et son code
		const node = parseRobotContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors.map((e) => e.message) };
		if (node.spec === null || (node.spec.solution === null && node.spec.executer === null)) {
			return { errors: ['arrivée: absente'] };
		}
		return { answer: expectedRobotAnswer(node.spec) };
	}
	if (kind === 'labyrinthe') {
		// Labyrinthe à parcourir : la grille, l'entrée et le bon chemin (le juge suit la règle)
		const node = parseLabyrintheContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		return { answer: expectedLabyrintheAnswer(node.spec) };
	}
	if (kind === 'rayer') {
		// Grille à rayer : les nombres, les totaux et la solution (le juge suit les totaux)
		const node = parseRayerContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		return { answer: expectedRayerAnswer(node.spec) };
	}
	if (kind === 'traverser') {
		// Grille à traverser : la grille et le bon chemin (le juge refait le calcul)
		const node = parseTraverserContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		return { answer: expectedTraverserAnswer(node.spec) };
	}
	if (kind === 'motif') {
		// Motif à continuer : la dernière étape du bloc, recadrée (jugée à une translation près)
		const node = parseMotifContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		// `etape: ?` n'existe que dans l'énoncé masqué d'une évaluation : sans dessin, rien à juger
		if (node.spec.attendue === null) return { errors: [MOTIF_MASQUEE_DANS_LE_MODELE] };
		return { answer: expectedMotifAnswer(node.spec) };
	}
	if (kind === 'tableur') {
		// Formule de tableur : la cellule de rang `point`, la grille et les formules de l'auteur (le
		// juge recalcule les deux formules sur des grilles d'essai)
		const node = parseTableurContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		const spec = node.spec;
		if (spec.cases.some((adresse) => spec.attendus[adresse] === null)) {
			return { errors: [MASKED_IN_TEMPLATE] };
		}
		const cible = spec.cases[point];
		if (cible === undefined) return { errors: ['cellule ? absente'] };
		return { answer: expectedTableurAnswer(spec, cible) };
	}
	if (kind === 'yohaku') {
		// Grille yohaku à remplir : l'opération, la solution de l'auteur et les totaux (le juge
		// suit les contraintes, pas la solution)
		const node = parseYohakuContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		return { answer: expectedYohakuAnswer(node.spec) };
	}
	if (kind === 'echiquier') {
		// Échiquier à construire : le tableau de l'auteur (en-têtes et données)
		const node = parseEchiquierContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		if (node.spec.masque)
			return { errors: ['échiquier masqué : écris lignes:, colonnes:, cases:'] };
		return { answer: expectedEchiquierAnswer(node.spec) };
	}
	if (kind === 'python') {
		// Programme Python : la fonction, la solution de l'auteur, les essais, les exigences et
		// la tolérance (le navigateur rejoue les deux programmes sur chaque essai)
		const node = parsePythonAEcrireContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0 || node.spec === null) {
			return { errors: node.errors.map((e) => e.message) };
		}
		const { fonction, solution, essais, exiger, tolerance } = node.spec;
		return {
			answer: expectedPythonAnswer({
				fonction,
				solution,
				essais,
				exiger,
				...(tolerance !== undefined && { tolerance })
			})
		};
	}
	if (kind === 'line') {
		const { node, errors } = parseNumberLineContent(source);
		if (node === null) return { errors: errors.map((e) => e.message) };
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		// Droite à graduer : case 0 = le nombre de parts, case 1 + k = le point k (sa valeur
		// sur la droite partagée, écrite comme la réponse de l'élève)
		if (node.graduer) {
			const parts = node.graduer.parts;
			if (parts === null) return { errors: [MASKED_IN_TEMPLATE] };
			if (point === 0) return { answer: partsAnswer(parts) };
			const target = node.placer?.[point - 1];
			const answer = target ? graduerPointAnswer(node.config, parts, numVal(target.value)) : null;
			if (answer === null) return { errors: ['placer: absent ou hors graduation'] };
			return { answer };
		}
		// Droite à représenter : l'intervalle, écrit comme la réponse de l'élève
		if (node.representer?.interval) {
			const state = expectedInterval(node.config, node.representer.interval);
			return { answer: representerAnswer(node.config, state, node.representer.bounded) };
		}
		const target = node.placer?.[point];
		const k = target ? indexOfValue(node.config, numVal(target.value)) : null;
		if (k === null) return { errors: ['placer: absent ou hors graduation'] };
		return { answer: placerAnswer(node.config, k) };
	}
	if (kind === 'courbe') {
		const node = parseCourbeContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.spec === null) return { errors: node.errors.map((e) => e.message) };
		// Droite à tracer : l'équation (le juge accepte toute paire de points de la droite)
		if (node.spec.tracer !== undefined) return { answer: node.spec.tracer.equation };
		// Vecteur à tracer : ses coordonnées, et le bout imposé (le juge accepte toute flèche du vecteur)
		const vecteur = node.spec.vecteur;
		if (vecteur?.coords)
			return { answer: vectorExpected(vecteur.coords, vecteur.origin, vecteur.end) };
		// Courbe à tracer point par point : l'expression, l'intervalle, le nombre de points
		const curve = node.spec.courbeTracee;
		if (curve !== undefined) return { answer: curveExpected(curve) };
		// Escalier à construire : le terme de rang point + 1, jugé depuis le précédent de l'élève
		const build = node.spec.construire;
		if (build !== undefined) {
			if (point >= build.terms.length) return { errors: ['construire : terme absent'] };
			return {
				answer: staircaseExpected({
					k: point + 1,
					start: build.start,
					margin: build.margin,
					relation: build.relation
				})
			};
		}
		const target = node.spec.placer?.[point];
		if (target === undefined) return { errors: ['placer: absent'] };
		return { answer: pointAnswer(target.x, target.y) };
	}
	if (kind === 'trig') {
		const { node, errors } = parseTrigCircleContent(source);
		if (node?.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node === null || errors.length > 0) return { errors: errors.map((e) => e.message) };
		const target = node.placer?.[point];
		const step = target ? stepOfRadians(target.angle.radians) : null;
		if (step === null) return { errors: ['placer: absent ou hors des crans'] };
		return { answer: expectedStepAnswer(step) };
	}
	if (kind === 'barres') {
		const node = parseStatChartContent('barres', source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.spec === null) return { errors: node.errors.map((e) => e.message) };
		// Échelle à choisir : sa case vient d'abord (§ 25)
		if (node.spec.chooseScale) {
			if (point === 0) {
				const scale = adaptedScale(node.spec.data.map((d) => d.value));
				return scale === null
					? { errors: ['aucune échelle ne rentre'] }
					: { answer: String(scale) };
			}
			point -= 1;
		}
		const rank = node.spec.toPlace?.[point];
		if (rank === undefined) return { errors: ['placer: absent'] };
		return { answer: String(node.spec.data[rank].value) };
	}
	if (kind === 'schema-barres') {
		// Nombre caché de rang `point` (`?2,5` → `2.5`, `?1 000` → `1000`)
		const node = parseSchemaBarresContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.spec === null) return { errors: node.errors };
		const value = node.spec.cases[point];
		if (value === undefined) return { errors: ['nombre caché absent'] };
		if (value === '') return { errors: [MASKED_IN_TEMPLATE] };
		return { answer: value.replace(/\s/g, '').replace(',', '.') };
	}
	if (kind === 'boite-a-moustaches') {
		const node = parseStatChartContent('boite-a-moustaches', source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.spec === null) return { errors: node.errors.map((e) => e.message) };
		// Cinq cases par boîte : minimum, Q1, médiane, Q3, maximum
		const box = boxesToPlace(node.spec)[Math.floor(point / CASES_PER_BOX)];
		if (box === undefined) return { errors: ['placer: absent'] };
		return { answer: boxValueAnswer(box.expected[point % CASES_PER_BOX]) };
	}
	if (kind === 'ranger') {
		const node = parseRangerContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		// À 2, le seul désordre est l'inverse : l'élève devinerait sans calculer
		if (node.labels.length < RANGER_MIN_LABELS_IN_QUESTION) {
			return {
				errors: [
					`au moins ${RANGER_MIN_LABELS_IN_QUESTION} étiquettes à ranger dans une question (à 2, l’affichage serait toujours l’inverse : la réponse se devine)`
				]
			};
		}
		return { answer: String(point) };
	}
	if (kind === 'associer') {
		const node = parseAssocierContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		const answer = node.answers[point];
		if (answer === undefined || answer === null) {
			return { errors: [missingLabelMessage(point, node.items[point] ?? '')] };
		}
		return { answer: String(answer) };
	}
	if (kind === 'trous') {
		const node = parseTrousContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		const answer = node.answers[point];
		if (answer === undefined || answer === null) return { errors: [emptyHoleMessage(point)] };
		return { answer: String(answer) };
	}
	if (kind === 'partage') {
		const node = parsePartageContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		if (node.spec?.colorier === undefined) return { errors: ['colorier: absent'] };
		return { answer: expectedColoringAnswer(node.spec) };
	}
	if (kind === 'cubes') {
		const node = parseEspaceContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		if (node.spec?.kind !== 'cubes' || node.spec.task === undefined) {
			return { errors: ['dessiner: ou retrouver: absent'] };
		}
		if (node.spec.givenViews !== undefined) return { errors: [MASKED_IN_TEMPLATE] };
		return { answer: expectedCubesAnswer(node.spec) };
	}
	if (kind === 'patron') {
		const node = parseEspaceContent(source, 'patron');
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		if (node.spec?.kind !== 'patron' || node.spec.task === undefined) {
			return { errors: ['designer: ou completer: absent'] };
		}
		if (node.spec.task.kind === 'completer' && node.spec.task.masked !== undefined) {
			return { errors: [MASKED_IN_TEMPLATE] };
		}
		return { answer: expectedPatronAnswer(node.spec) };
	}
	if (kind === 'solide') {
		const node = parseEspaceContent(source, 'solide');
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors };
		if (node.spec?.kind !== 'solide' || node.spec.task === undefined) {
			return { errors: ['tracer: absent'] };
		}
		return { answer: expectedSolideAnswer(node.spec) };
	}
	if (kind === 'horloge') {
		const node = parseHorlogeContent(source);
		if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
		if (node.errors.length > 0) return { errors: node.errors.map((e) => e.message) };
		if (node.spec?.placer === undefined) return { errors: ['placer: absent'] };
		return { answer: timeText(node.spec.placer) };
	}
	const node = kind === 'collection' ? parseCollectionContent(source) : parseMonnaieContent(source);
	if (node.caseIndex !== undefined) return { errors: [CASE_IS_AUTOMATIC] };
	if (node.errors.length > 0) return { errors: node.errors.map((e) => e.message) };
	if (node.spec?.build === undefined) return { errors: [] };
	// Monnaie : `3,45` (virgule, deux chiffres), une somme entière reste `35`
	return {
		answer: kind === 'monnaie' ? amountAnswer(toCents(node.spec.build)) : String(node.spec.build)
	};
}
