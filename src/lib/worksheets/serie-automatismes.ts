/**
 * Série d'automatismes — instances figées de modèles de questions (ADR 0011)
 * ==========================================================================
 *
 * Une série est un exercice ORDINAIRE d'une fiche : une liste numérotée
 * d'instances de modèles de questions, chacune tirée avec une graine fixe
 * (même copie pour toute la classe). L'énoncé montre les cases en pointillés,
 * une case choix la liste de ses choix à la place de son bloc ; le corrigé met
 * les réponses à la place des cases (sous la liste, la bonne réponse d'une case
 * choix), puis la correction du modèle. La consigne d'exercice d'un modèle s'écrit une
 * fois, au-dessus de chaque groupe de questions consécutives qui la partagent. Une carte
 * de cours donne son recto à l'énoncé et son verso au corrigé. Les gestes à figer :
 * tableau de signes à compléter (vide / rempli), droite à tracer (repère vide / droite
 * dessinée), boîte à moustaches à construire (axe seul / boîte dessinée), points à
 * placer sur une droite graduée ou dans un repère (sans eux / points posés), éléments à
 * associer (deux colonnes à relier / la liste « élément → bonne étiquette », « 1 → étiquette »
 * quand un élément contient une courbe), texte à trous (la réserve et les trous numérotés /
 * « 1 → étiquette ; 2 → étiquette »), robot à produire (le quadrillage et 15 cases vides /
 * le quadrillage et « Un code juste : … »), labyrinthe à parcourir (la grille / le bon chemin
 * teinté et « Sortie 3 : 73 → 89 → … »), grille à traverser (la grille / le bon chemin teinté), grille à rayer (la grille / les bonnes cases
 * barrées), motif à continuer (les étapes données et la grille
 * vide / l'étape attendue dessinée), démonstration à remettre en ordre (les étapes lettrées et
 * « Ordre : …… » / l'ordre des lettres et la démonstration rangée), et les gestes d'école et de
 * collège (outil 112) : opération posée (carreaux vides / toute écrite), figure à colorier
 * (vide / parts grisées), collection et somme à construire (plan vide / « Une réponse
 * possible : » et la réponse au moins d'objets), assemblage de cubes et patron (à compléter /
 * `solution: oui`), figure à compléter (figure de départ en vraie grandeur / `solution: oui`,
 * la construction attendue en vert) et figure de travail (imprimée seule).
 *
 * Formules maison (`~…~`, `~~…~~`) : converties en LaTeX AU MOMENT DE FIGER, avec les
 * fonctions déclarées par le modèle de la question (`shared.genericFunctions`). L'écran
 * et le PDF ne relisent jamais une formule LaTeX avec la liste de l'exercice : chaque
 * question garde ainsi SES fonctions (`P` fonction dans l'une, produit dans l'autre).
 *
 * Toute anomalie (modèle absent, génération en échec, marqueur non résolu, formule
 * maison illisible) lève une exception : l'appelant ne doit rien écrire.
 */
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import {
	isCourseCard,
	type QuestionInstance,
	type QuestionTemplate
} from '#lib/questions/types.ts';
import { templateGenericFunctions } from '#lib/questions/generic-functions.ts';
import { parseCustomSafe } from '#lib/mathAST/parser/custom/index.ts';
import { toLatex } from '#lib/mathAST/index.ts';
import type { CapitalPairs, GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
import { withDigitGrouping } from '#lib/utils/french-math.ts';
import { SCHOOL_MIN_DIGITS_FOR_GROUPING } from '#lib/mathAST/digit-grouping.ts';
import {
	findHorlogesToPlace,
	parseHorlogeContent,
	withChoiceClockSize
} from '#lib/ubumark/parser/horloge-parser.ts';
import { withChoiceCollectionSize } from '#lib/ubumark/parser/collection-parser.ts';
import { withChoiceMonnaieSize } from '#lib/ubumark/parser/monnaie-parser.ts';
import { replaceChoiceBlocks, type ChoiceBlock } from '#lib/ubumark/parser/choix-parser.ts';
import { correctChoiceIndexesOf, isChoiceBlank } from '#lib/questions/choice-case.ts';
import { findCourbesToPlace, parseCourbeContent } from '#lib/ubumark/parser/courbe-parser.ts';
import {
	findLinesToPlace,
	parseNumberLineContent
} from '#lib/ubumark/parser/number-line-parser.ts';
import { lineCoefficients } from '#lib/ubumark/utils/courbe-tracer.ts';
import {
	findBarsToPlace,
	findBoxPlotsToPlace,
	parseStatChartContent,
	PLACER_LINE_REGEX
} from '#lib/ubumark/parser/stat-chart-parser.ts';
import { barsCaseCount } from '#lib/ubumark/utils/barres-placer.ts';
import { boxPlotCaseCount } from '#lib/ubumark/utils/boxplot-placer.ts';
import {
	associerItemHasBlock,
	findAssociersToPlace,
	parseAssocierContent
} from '#lib/ubumark/parser/associer-parser.ts';
import { associerPlacedOf } from '#lib/ubumark/utils/associer.ts';
import { findTrousToPlace, parseTrousContent } from '#lib/ubumark/parser/trous-parser.ts';
import { trousPlacedOf } from '#lib/ubumark/utils/trous.ts';
import { findRangersToPlace, parseRangerContent } from '#lib/ubumark/parser/ranger-parser.ts';
import { placedOfAnswer } from '#lib/ubumark/utils/ranger.ts';
import { findRobotsToProduce, parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
import { readExpectedRobotAnswer } from '#lib/ubumark/utils/robot-answer.ts';
import {
	findLabyrinthesAParcourir,
	parseLabyrintheContent
} from '#lib/ubumark/parser/labyrinthe-parser.ts';
import { findGrillesARayer, parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
import {
	findGrillesATraverser,
	parseTraverserContent
} from '#lib/ubumark/parser/traverser-parser.ts';
import { findYohakusARemplir, parseYohakuContent } from '#lib/ubumark/parser/yohaku-parser.ts';
import { findTableursARemplir, parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
import {
	findSchemasBarresACompleter,
	parseSchemaBarresContent
} from '#lib/ubumark/parser/schema-barres-parser.ts';
import {
	findEchiquiersAConstruire,
	parseEchiquierContent
} from '#lib/ubumark/parser/echiquier-parser.ts';
import { findMotifsAConstruire, parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
import {
	findTrigCirclesToPlace,
	parseTrigCircleContent
} from '#lib/ubumark/parser/trig-circle-parser.ts';
import {
	findCubesToBuild,
	findPatronsToBuild,
	findSolidesToBuild,
	parseEspaceContent
} from '#lib/ubumark/parser/espace-parser.ts';
import { unnestedLine } from '#lib/ubumark/parser/nested-line.ts';
import {
	findOperationBlocks,
	parseOperationContent
} from '#lib/ubumark/parser/operation-parser.ts';
import { operationCaseCount } from '#lib/ubumark/utils/operation-division-answer.ts';
import { isSolvedOperation } from '#lib/questions/generator/assign-blank-indices.ts';
import { findPartagesToColorier, parsePartageContent } from '#lib/ubumark/parser/partage-parser.ts';
import {
	findBuildCollections,
	parseCollectionContent
} from '#lib/ubumark/parser/collection-parser.ts';
import { findBuildMonnaies, parseMonnaieContent } from '#lib/ubumark/parser/monnaie-parser.ts';
import { parseFigure } from '#lib/ubumark/parser/figure-parser.ts';
import { solutionBuild as collectionSolution } from '#lib/ubumark/utils/collection-construire.ts';
import { solutionBuild as monnaieSolution } from '#lib/ubumark/utils/monnaie-construire.ts';
import { toCents } from '#lib/ubumark/utils/monnaie-valeurs.ts';
import { MASKED_VALUE } from '#lib/ubumark/utils/masked-value.ts';
import { parseSolideContent } from '#lib/ubumark/parser/solide-parser.ts';
import { cheminDit } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import {
	findVariationsToFill,
	revealVariationBody
} from '#lib/ubumark/parser/variation-table-parser.ts';

export type SerieItem = { templateId: string; seed: number };
/**
 * Énoncé et corrigé figés. Pas de `generic_functions` pour l'exercice : toutes les
 * formules y sont en LaTeX, déjà lues avec les fonctions de LEUR modèle (une liste
 * commune rendait `P` fonction dans toutes les questions dès qu'un modèle le déclarait).
 */
export type Serie = {
	statement: string;
	solution: string;
};

/**
 * Forme des choix d'une case choix : `cases` (défaut depuis le 2026-12-17, décision de David)
 * une case à cocher « ☐ … » par choix, la bonne cochée « ☑ » et en gras au corrigé, sans ligne
 * « Réponse » ; `lettres` (l'ancienne forme) « **a)** … » et « Réponse : **b)** … » au corrigé.
 */
export type FormeChoix = 'lettres' | 'cases';
export type SerieOptions = { choix?: FormeChoix };

/** Ce qui remplace une case dans l'énoncé figé */
export const BLANK_TEXT = '……';

/** Case dans une formule : `\placeholder[N]{}` */
const PLACEHOLDER = /\\placeholder\[(\d+)\]\{[^}]*\}/g;
/** Case dans le texte : `{{blank:N}}` */
const TEXT_BLANK = /\{\{blank:(\d+)\}\}/g;
/** Expression nommée dans une formule : `$$<<expr:NOM>>…$$` ou `$<<expr:NOM>>…$` */
const EXPRESSION_NOMMEE = /(\$\$?)<<expr:([A-Za-z_]\w*)>>([^$]*)\1/g;

/**
 * Expressions nommées (`<<expr:NOM>>`) : l'écran ajoute « = case » après
 * l'expression (`answerFormat`, cf. `augmentASTForExpressions`) ; la fiche écrit
 * de même. Une expression qui porte déjà ses cases (`\placeholder`) n'est jamais
 * augmentée (même règle que l'écran, `hasPrompts`) : le marqueur seul disparaît.
 * Formules maison (`~…~`, `~~…~~`) non dépliées : un tel modèle est refusé (0 case), pas
 * imprimé faux ; aucun modèle de calcul littéral ne s'écrit ainsi.
 */
function deplierExpressions(texte: string, instance: QuestionInstance): string {
	return texte.replace(EXPRESSION_NOMMEE, (_m, dollars: string, nom: string, corps: string) => {
		const format = instance.expressions?.find((e) => e.name === nom)?.answerFormat;
		const aSesCases = /\\placeholder\[/.test(corps);
		return `${dollars}${format && !aSesCases ? `${corps} = ${format}` : corps}${dollars}`;
	});
}

/**
 * Zones d'un texte, dans l'ordre de l'extraction d'ubumark (`math-extractor.ts`) :
 * blocs `$$…$$`, blocs maison `~~…~~`, formules `$…$`, formules maison `~…~`. Les
 * délimiteurs échappés (`\$`, `\~`) ne comptent pas. Les zones LaTeX sont repérées
 * pour être SAUTÉES : un `~` dans du LaTeX n'ouvre pas de formule maison.
 */
const ZONES: { regex: RegExp; custom: boolean; block: boolean }[] = [
	{ regex: /(?<!\\)\$\$([\s\S]+?)\$\$/g, custom: false, block: true },
	{ regex: /(?<!\\)(?<!~)~~(?!~)([\s\S]+?)(?<!~)~~(?!~)/g, custom: true, block: true },
	{ regex: /(?<!\\)\$([^$\n]+)\$/g, custom: false, block: false },
	{ regex: /(?<!\\)~([^~\n]+)~(?!~)/g, custom: true, block: false }
];

/** Jeton provisoire d'une zone déjà traitée (caractère d'usage privé, absent d'un texte d'auteur) */
const TOKEN = /\uE000(\d+)\uE000/g;

/**
 * Formules maison → LaTeX, lues avec les fonctions du modèle (absentes : défauts du
 * parseur, comme un exercice sans liste) et le sens de `AB` de l'instance (absent :
 * produit). Même écriture que l'écran et le PDF
 * (`toLatex`, nombres au point : la langue s'applique au rendu, comme avant).
 * Le reste du texte est rendu à l'octet près. `minDigits` : modèle réglé « Espaces dès
 * 4 chiffres » — les formules reçoivent leurs espaces fines ici, le rendu appliquant
 * sinon le BIPM (E2, simplify-carte § 43).
 */
function customMathToLatex(
	texte: string,
	genericFunctions: GenericFunctionConfig | undefined,
	templateId: string,
	capitalPairs?: CapitalPairs,
	minDigits?: number
): string {
	const zones: string[] = [];
	let masque = texte;
	for (const { regex, custom, block } of ZONES) {
		masque = masque.replace(regex, (brut: string, expression: string) => {
			let remplacement = brut;
			if (custom) {
				// Une formule maison qui contient une zone déjà masquée n'est pas lisible seule
				const lue = expression.includes('\uE000')
					? null
					: parseCustomSafe(expression.trim(), { genericFunctions, capitalPairs });
				if (!lue?.ast) {
					throw new Error(`${templateId} : formule maison illisible « ${expression.trim()} »`);
				}
				const latex = toLatex(lue.ast);
				remplacement = block ? `$$${latex}$$` : `$${latex}$`;
			}
			if (minDigits !== undefined) remplacement = withDigitGrouping(remplacement, minDigits);
			zones.push(remplacement);
			return `\uE000${zones.length - 1}\uE000`;
		});
	}
	// Une zone peut en contenir une autre (`$$ … ~a~ … $$` reste tel quel) : on recommence
	let resultat = masque;
	for (let profondeur = 0; profondeur < 8 && resultat.includes('\uE000'); profondeur++) {
		resultat = resultat.replace(TOKEN, (_m, i: string) => zones[Number(i)]);
	}
	return resultat;
}

/** Réponse attendue d'une case, dans la forme de son contexte (formule ou texte) */
function reponse(
	instance: QuestionInstance,
	index: number,
	dansFormule: boolean,
	minDigits?: number
): string {
	const blank = instance.blanks?.[index];
	if (!blank) throw new Error(`case ${index} sans réponse attendue`);
	const brute = blank.expectedAnswerLatex ?? blank.expectedAnswer;
	const latex = minDigits === undefined ? brute : withDigitGrouping(brute, minDigits);
	// En gras, dans la formule comme dans le texte : la réponse se repère d'un coup d'œil
	if (dansFormule) return `\\mathbf{${latex}}`;
	return blank.type === 'math' ? `$\\mathbf{${latex}}$` : `**${blank.expectedAnswer}**`;
}

/** Ligne `case: N` d'un bloc (posée par le générateur, inutile à l'impression) */
const CASE_LINE = /^\s*case\s*:/;
/** `produire: oui` d'un robot : retirée au corrigé (le quadrillage seul) */
const PRODUIRE_LINE = /^\s*produire\s*:/i;
/** `executer:` d'un robot à exécuter : `arrivée:` au corrigé (la case d'arrivée en vert) */
const EXECUTER_LINE = /^(\s*)ex[ée]cuter\s*:/i;
/** `parcourir: oui` d'un labyrinthe : `solution: oui` au corrigé (le bon chemin teinté) */
const PARCOURIR_LINE = /^\s*parcourir\s*:/i;
/** `rayer: oui` d'une grille à rayer : `solution: oui` au corrigé (les bonnes cases barrées) */
const RAYER_LINE = /^\s*rayer\s*:/i;
/** `traverser: oui` d'une grille à traverser : `solution: oui` au corrigé (le bon chemin teinté) */
const TRAVERSER_LINE = /^\s*traverser\s*:/i;
const SOLUTION_LINE = /^\s*solution\s*:/i;

/**
 * Tableaux de signes à compléter (```variation à `?`) : leur corps réécrit par
 * `reecrire`, et le nombre de cases qu'ils portent (une par cellule cachée)
 */
function tableauxACompleter(
	modele: string,
	texte: string,
	reecrire: (corps: string[]) => string[]
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const tableaux = findVariationsToFill(texte);
	// Du dernier au premier : les rangs des tableaux précédents restent justes
	for (const tableau of [...tableaux].reverse()) {
		if (tableau.nested || !tableau.node) {
			const raison = tableau.nested
				? 'bloc en retrait ou cité'
				: tableau.errors.map((e) => e.message).join(' ; ');
			throw new Error(`${modele} : tableau à compléter illisible (${raison})`);
		}
		lignes.splice(tableau.startIndex + 1, tableau.body.length, ...reecrire(tableau.body));
	}
	const cases = tableaux.reduce((n, t) => n + (t.node?.cases?.length ?? 0), 0);
	return { texte: lignes.join('\n'), cases };
}

/** Ligne `tracer:` d'un repère */
const TRACER_LINE = /^\s*tracer\s*:/i;

/** Noms possibles de la droite dessinée au corrigé, le premier libre dans le repère */
const NOMS_DE_DROITE = ['f', 'g', 'h', 'u', 'v', 'w'];

/** `y = 2x - 1` : le membre de droite d'une équation réduite */
const EQUATION_REDUITE = /^\s*y\s*=(.+)$/i;

/**
 * Un nombre écrit pour une ligne `f(x) = …` d'un repère : 12 chiffres significatifs
 * (la traîne d'un calcul flottant, `0.33333333333333326`, ne s'écrit pas), `-0` → `0`
 */
function nombre(n: number): string {
	const texte = String(Number(n.toPrecision(12)) + 0);
	// `1e-7` se lirait 1 × e − 7 (e = Euler) : refuser plutôt que dessiner faux
	if (/e/i.test(texte)) throw new Error(`coefficient hors d'écriture décimale : ${texte}`);
	return texte;
}

/** Ligne `placer:` d’un bloc (droite graduée, repère, opération à placer) */
const PLACER_LINE = /^\s*placer\s*:/i;
/** Ligne `points:` d'un repère */
const POINTS_LINE = /^\s*points\s*:/i;
/** Ligne `representer:` d'une droite graduée (intervalle à représenter) */
const REPRESENTER_LINE = /^\s*representer\s*:\s*(.*)$/i;

/** Noms donnés aux points à placer écrits sans nom (`placer: 13/10`) : la première lettre libre */
function nomsDesPoints(noms: readonly string[], pris: Iterable<string>): string[] {
	const occupes = new Set([...pris, ...noms.filter((n) => n !== '')]);
	const libres = [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'].filter((l) => !occupes.has(l));
	let k = 0;
	return noms.map((n) => {
		if (n !== '') return n;
		const libre = libres[k++];
		if (!libre) throw new Error('aucun nom libre pour un point à placer');
		return libre;
	});
}

/**
 * Points à placer d'un repère (```courbe à `placer: A=(2 ; 3)`) : à l'énoncé, le repère
 * sans eux (lignes `placer:` et `case:` retirées) ; au corrigé (`corrige`), ils
 * rejoignent les `points:` du repère (ligne créée à la place de `placer:` s'il n'en a
 * pas). Un point sans nom prend la première lettre libre. Une case par point.
 */
function pointsDuRepere(
	corpsDuRepere: string[],
	placer: readonly { name: string; x: number; y: number }[],
	pris: Iterable<string>,
	corrige: boolean
): string[] {
	const corps = corpsDuRepere.filter((ligne) => !CASE_LINE.test(ligne));
	if (!corrige) return corps.filter((ligne) => !PLACER_LINE.test(ligne));
	const noms = nomsDesPoints(
		placer.map((t) => t.name),
		pris
	);
	const attendus = placer.map((t, i) => `${noms[i]}(${nombre(t.x)} ; ${nombre(t.y)})`).join(', ');
	const iPoints = corps.findIndex((ligne) => POINTS_LINE.test(ligne));
	if (iPoints >= 0) {
		const avec = `${corps[iPoints].trimEnd()}, ${attendus}`;
		return corps
			.map((ligne, i) => (i === iPoints ? avec : ligne))
			.filter((ligne) => !PLACER_LINE.test(ligne));
	}
	return corps.map((ligne) => (PLACER_LINE.test(ligne) ? `points: ${attendus}` : ligne));
}

/**
 * Vecteur à tracer, droite verticale : aucune ligne `f(x) = …` ne les dessine, le bloc
 * dessine lui-même sa réponse (V108). À l'énoncé, le repère vide (lignes `tracer:` et
 * `case:` retirées) ; au corrigé, `case:` retirée et `solution: oui` ajoutée : la flèche
 * (avec les pointillés d'une somme) ou la droite, en vert.
 */
function dessineParLeBloc(corps: readonly string[], corrige: boolean): string[] {
	if (!corrige) return corps.filter((ligne) => !CASE_LINE.test(ligne) && !TRACER_LINE.test(ligne));
	return [...corps.filter((ligne) => !CASE_LINE.test(ligne)), 'solution: oui'];
}

/**
 * Repères à compléter (```courbe à `tracer:` ou `placer:`).
 *
 * Droite à tracer (`tracer: y = 2x - 1`) : à l'énoncé, le repère vide (lignes `tracer:`
 * et `case:` retirées) ; au corrigé (`corrige`), la ligne `tracer:` devient la droite
 * dessinée, en vert. Une case par droite. Vecteur à tracer, droite verticale, courbe à
 * tracer point par point : cf.
 * `dessineParLeBloc`, comme l'escalier à construire (une case par terme). Droite ou
 * vecteur masqués → refus.
 *
 * Points à placer : cf. `pointsDuRepere`. Repère en retrait ou cité → refus, message à
 * l'appui.
 */
function droitesATracer(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const reperes = findCourbesToPlace(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des repères précédents restent justes
	for (const repere of [...reperes].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (repere.nested) throw refus('repère à compléter en retrait ou cité');
		const node = parseCourbeContent(repere.body.join('\n'));
		if (!node.spec) {
			throw refus(`repère illisible (${node.errors.map((e) => e.message).join(' ; ')})`);
		}
		const placer = node.spec.placer ?? [];
		if (placer.length > 0) {
			const pris = node.spec.points.map((p) => p.name);
			const corps = pointsDuRepere(repere.body, placer, pris, corrige);
			lignes.splice(repere.startIndex + 1, repere.body.length, ...corps);
			cases += placer.length;
			continue;
		}
		// Escalier à construire : le repère avec la courbe, y = x et u₀ ; corrigé, le vrai escalier
		if (node.spec.construire) {
			lignes.splice(
				repere.startIndex + 1,
				repere.body.length,
				...dessineParLeBloc(repere.body, corrige)
			);
			cases += node.spec.construire.terms.length;
			continue;
		}
		// Courbe à tracer point par point : repère vide ; corrigé, la courbe et ses nœuds entiers
		if (node.spec.courbeTracee) {
			lignes.splice(
				repere.startIndex + 1,
				repere.body.length,
				...dessineParLeBloc(repere.body, corrige)
			);
			cases += 1;
			continue;
		}
		if (node.spec.vecteur) {
			if (!node.spec.vecteur.coords) throw refus('vecteur à tracer masqué');
			lignes.splice(
				repere.startIndex + 1,
				repere.body.length,
				...dessineParLeBloc(repere.body, corrige)
			);
			cases += 1;
			continue;
		}
		const tracer = node.spec.tracer;
		if (!tracer) throw refus('repère à compléter sans droite à tracer');
		const droite = lineCoefficients(tracer.equation);
		if (typeof droite === 'string') throw refus(`droite à tracer masquée ou illisible (${droite})`);
		if (droite.b === 0) {
			lignes.splice(
				repere.startIndex + 1,
				repere.body.length,
				...dessineParLeBloc(repere.body, corrige)
			);
			cases += 1;
			continue;
		}

		const pris = new Set(node.spec.functions.map((f) => f.name));
		const nom = NOMS_DE_DROITE.find((n) => !pris.has(n));
		if (!nom) throw refus('aucun nom libre pour dessiner la droite');
		// Équation réduite : son membre de droite, tel qu'écrit (`1/3x - 1`, jamais un
		// flottant) ; sinon ax + by + c = 0 → y = (-a x - c) / b
		const membre = EQUATION_REDUITE.exec(tracer.equation)?.[1];
		const expression =
			membre !== undefined && !/y/i.test(membre)
				? membre.trim()
				: `((${nombre(-droite.a)})*x+(${nombre(-droite.c)}))/(${nombre(droite.b)})`;
		const dessinee = `${nom}(x) = ${expression}   vert`;
		const corps = repere.body
			.filter((ligne) => !CASE_LINE.test(ligne))
			.flatMap((ligne) => (TRACER_LINE.test(ligne) ? (corrige ? [dessinee] : []) : [ligne]));
		lignes.splice(repere.startIndex + 1, repere.body.length, ...corps);
		cases += 1;
	}
	return { texte: lignes.join('\n'), cases };
}

/** Couleur des points attendus d'une droite à placer, au corrigé (celle de la page à cocher) */
const COULEUR_SOLUTION = 'vert';

/**
 * Droites graduées à placer (```line à `placer: 13/10` ou `placer: A=3 ; B=7`) : à
 * l'énoncé, la droite seule (lignes `placer:` et `case:` retirées) ; au corrigé
 * (`corrige`), `placer:` devient la ligne `points:` des points attendus, en vert (le
 * parseur refuse `points:` avec `placer:` : il n'y en a pas d'autre). Un point sans nom
 * prend la première lettre libre. Une case par point.
 *
 * Intervalle à représenter (`representer: [-1, 3[`, outil 24) : à l'énoncé, la droite
 * seule ; au corrigé, `representer:` devient `segments: [-1, 3[ vert` (le parseur refuse
 * `segments:` avec `representer:` : il n'y en a pas d'autre). Une case.
 *
 * À graduer (`graduer:`), intervalle masqué, droite en retrait ou citée, illisible → refus,
 * message à l'appui.
 */
function droitesAPlacer(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const droites = findLinesToPlace(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des droites précédentes restent justes
	for (const droite of [...droites].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (droite.nested) throw refus('droite à placer en retrait ou citée');
		const { node, errors } = parseNumberLineContent(droite.body);
		if (!node) {
			throw refus(`droite à placer illisible (${errors.map((e) => e.message).join(' ; ')})`);
		}
		if (node.graduer) throw refus('droite à graduer non prise en charge');
		if (node.representer) {
			const ecrit = droite.body
				.map((ligne) => REPRESENTER_LINE.exec(ligne)?.[1]?.trim())
				.find((valeur) => valeur !== undefined);
			if (!node.representer.interval || !ecrit) throw refus('intervalle à représenter masqué');
			cases += 1;
			const corps = droite.body
				.filter((ligne) => !CASE_LINE.test(ligne))
				.flatMap((ligne) =>
					REPRESENTER_LINE.test(ligne)
						? corrige
							? [`segments: ${ecrit} ${COULEUR_SOLUTION}`]
							: []
						: [ligne]
				);
			lignes.splice(droite.startIndex + 1, droite.body.length, ...corps);
			continue;
		}
		const placer = node.placer ?? [];
		if (placer.length === 0) throw refus('droite à placer sans point à placer');
		cases += placer.length;
		const noms = nomsDesPoints(
			placer.map((t) => t.name),
			[]
		);
		// Écriture de l'auteur, virgule décimale mise au point (`,` sépare les points)
		const attendus = placer
			.map((t, i) => {
				const valeur = t.value.expression.replace(/(\d),(\d)/g, '$1.$2');
				if (valeur.includes(',')) throw refus(`point à placer illisible (${t.value.expression})`);
				return `${noms[i]}=${valeur} ${COULEUR_SOLUTION}`;
			})
			.join(', ');
		const corps = droite.body
			.filter((ligne) => !CASE_LINE.test(ligne))
			.flatMap((ligne) =>
				PLACER_LINE.test(ligne) ? (corrige ? [`points: ${attendus}`] : []) : [ligne]
			);
		lignes.splice(droite.startIndex + 1, droite.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Boîtes à moustaches à construire (```boite-a-moustaches à `placer:`) : à l'énoncé,
 * la ligne `placer:` reste (le PDF ne dessine que l'axe et le nom des boîtes à
 * construire), `case:` retirée ; au corrigé (`corrige`), `placer:` retirée : toutes les
 * boîtes sont dessinées. Cinq cases par boîte à construire (minimum, Q1, médiane, Q3,
 * maximum). Bloc en retrait ou cité, ou illisible → refus, message à l'appui.
 */
function boitesAConstruire(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findBoxPlotsToPlace(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('boîte à construire en retrait ou citée');
		const node = parseStatChartContent('boite-a-moustaches', bloc.body.join('\n'));
		if (!node.spec) {
			throw refus(`boîte illisible (${node.errors.map((e) => e.message).join(' ; ')})`);
		}
		cases += boxPlotCaseCount(node.spec);
		const corps = bloc.body.filter(
			(ligne) => !CASE_LINE.test(ligne) && !(corrige && PLACER_LINE_REGEX.test(ligne.trim()))
		);
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Éléments à associer (```associer, déjà sans liens, étiquettes dans l'ordre affiché) :
 * à l'énoncé, le bloc sans `case:` (le PDF dessine les deux colonnes à relier) ; au
 * corrigé (`corrige`), à sa place la liste « élément → bonne étiquette ». Une case par
 * élément. Bloc en retrait ou cité, illisible, ou réponse attendue hors des étiquettes
 * → refus, message à l'appui.
 */
function associersAFiger(
	modele: string,
	texte: string,
	corrige: boolean,
	instance: QuestionInstance
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findAssociersToPlace(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('éléments à associer en retrait ou cités');
		const node = parseAssocierContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.caseIndex === undefined) {
			throw refus(`éléments à associer illisibles (${node.errors.join(' ; ')})`);
		}
		cases += node.items.length;
		const first = node.caseIndex;
		const fin = bloc.closed
			? bloc.startIndex + bloc.body.length + 1
			: bloc.startIndex + bloc.body.length;
		if (corrige) {
			// Un élément contient un bloc (```courbe) : éléments numérotés à l'énoncé (PDF),
			// le corrigé dit « 1 → étiquette » sans redessiner la courbe
			const numerotes = node.items.some(associerItemHasBlock);
			const liste = node.items.map((item, k) => {
				const attendue = instance.blanks?.[first + k]?.expectedAnswer ?? '';
				const position = associerPlacedOf(attendue, node.labels.length);
				if (position === null) throw refus(`élément ${k + 1} : réponse attendue illisible`);
				return `- ${numerotes ? k + 1 : item} → ${node.labels[position]}`;
			});
			lignes.splice(bloc.startIndex, fin - bloc.startIndex + 1, ...liste);
			continue;
		}
		const corps = bloc.body.filter((ligne) => !CASE_LINE.test(ligne));
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Texte à trous (```trous, déjà aux trous vides, réserve dans l'ordre affiché) : à
 * l'énoncé, le bloc sans `case:` (le PDF dessine la réserve et les trous numérotés) ;
 * au corrigé (`corrige`), à sa place « 1 → étiquette ; 2 → étiquette ». Une case par
 * trou. Bloc en retrait ou cité, illisible, ou réponse attendue hors de la réserve
 * → refus, message à l'appui.
 */
function trousAFiger(
	modele: string,
	texte: string,
	corrige: boolean,
	instance: QuestionInstance
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findTrousToPlace(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('texte à trous en retrait ou cité');
		const node = parseTrousContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.caseIndex === undefined) {
			throw refus(`texte à trous illisible (${node.errors.join(' ; ')})`);
		}
		cases += node.answers.length;
		const first = node.caseIndex;
		if (corrige) {
			const liste = node.answers.map((_, k) => {
				const attendue = instance.blanks?.[first + k]?.expectedAnswer ?? '';
				const position = trousPlacedOf(attendue, node.labels.length);
				if (position === null) throw refus(`trou ${k + 1} : réponse attendue illisible`);
				return `${k + 1} → ${node.labels[position]}`;
			});
			lignes.splice(bloc.startIndex, bloc.endIndex - bloc.startIndex + 1, liste.join(' ; '));
			continue;
		}
		const corps = bloc.body.filter((ligne) => !CASE_LINE.test(ligne));
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Étiquettes à ranger (```ranger, déjà mélangées dans l'ordre affiché, outil 24) :
 * - démonstration (`signe: aucun`) : à l'énoncé, à la place du bloc, les étapes repérées
 *   par une lettre (« - **B.** … ») et « Ordre : …… → …… » (l'élève n'écrit que les
 *   lettres) ; au corrigé, « Ordre : B → A → C », puis la démonstration dans l'ordre,
 *   numérotée, chaque étape avec sa lettre ;
 * - croissant ou décroissant : à l'énoncé, le bloc sans `case:` (le PDF dessine étiquettes
 *   et places) ; au corrigé, à sa place la suite rangée (« $2$ < $5$ < $9$ »).
 * Une case par étiquette. Bloc en retrait ou cité, illisible, ou réponse attendue hors des
 * étiquettes → refus, message à l'appui.
 */
function rangersAFiger(
	modele: string,
	texte: string,
	corrige: boolean,
	instance: QuestionInstance
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...findRangersToPlace(texte)].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('étiquettes à ranger en retrait ou citées');
		if (!bloc.closed) throw refus('étiquettes à ranger sans fin de bloc');
		const node = parseRangerContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.caseIndex === undefined) {
			throw refus(`étiquettes à ranger illisibles (${node.errors.join(' ; ')})`);
		}
		cases += node.labels.length;
		const first = node.caseIndex;
		// Le bloc entier, clôture fermante comprise (bloc sans fin refusé plus haut)
		const longueur = bloc.body.length + 2;
		// Position affichée de l'étiquette attendue à chaque place, dans l'ordre juste
		const positions = node.labels.map((_, k) => {
			const attendue = instance.blanks?.[first + k]?.expectedAnswer ?? '';
			const position = placedOfAnswer(attendue, node.labels.length);
			if (position === null) throw refus(`place ${k + 1} : réponse attendue illisible`);
			return position;
		});
		if (node.sign === 'aucun') {
			const lettre = (position: number) => String.fromCharCode(65 + position);
			const remplace = corrige
				? [
						`Ordre : ${positions.map(lettre).join(' → ')}`,
						'',
						...positions.map((p, k) => `${k + 1}. **${lettre(p)}.** ${node.labels[p]}`)
					]
				: [
						...node.labels.map((etape, p) => `- **${lettre(p)}.** ${etape}`),
						'',
						`Ordre : ${node.labels.map(() => BLANK_TEXT).join(' → ')}`
					];
			// Lignes vides autour : un bloc collé au texte ne se soude pas au paragraphe voisin
			lignes.splice(bloc.startIndex, longueur, '', ...remplace, '');
			continue;
		}
		if (corrige) {
			const signe = node.sign === '>' ? ' > ' : ' < ';
			const suite = positions.map((p) => node.labels[p]).join(signe);
			lignes.splice(bloc.startIndex, longueur, '', suite, '');
			continue;
		}
		const corps = bloc.body.filter((ligne) => !CASE_LINE.test(ligne));
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Robots à produire (```robot, `produire: oui`) : à l'énoncé, le bloc sans `case:` (le PDF
 * dessine le quadrillage, puis « Écris le code : » et 15 cases vides) ; au corrigé
 * (`corrige`), le quadrillage seul (`produire:` retirée) et « Un code juste : … » dessous —
 * le CODE de la réponse attendue, jamais la scène qui le précède. Robot à exécuter
 * (`executer:`, outil n° 104) : à l'énoncé, le bloc sans `case:` (le PDF écrit le code et « Fais
 * une croix… ») ; au corrigé, `executer:` devient `arrivée:` (la case où il s'arrête, en vert) et
 * « Code : …, le robot s'arrête sur la case verte. » dessous. Une case par robot. Bloc en
 * retrait ou cité, sans fin, illisible, ou réponse attendue illisible → refus.
 */
function robotsAFiger(
	modele: string,
	texte: string,
	corrige: boolean,
	instance: QuestionInstance
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findRobotsToProduce(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('robot à produire en retrait ou cité');
		if (!bloc.closed) throw refus('robot à produire sans fin de bloc');
		const node = parseRobotContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.spec === null || node.caseIndex === undefined) {
			throw refus(`robot à produire illisible (${node.errors.map((e) => e.message).join(' ; ')})`);
		}
		cases += 1;
		const attendue = instance.blanks?.[node.caseIndex]?.expectedAnswer ?? '';
		const lu = corrige ? readExpectedRobotAnswer(attendue) : null;
		if (corrige && lu === null) throw refus('robot à produire : réponse attendue illisible');
		const arrivee = lu?.mode === 'executer' ? lu.scene.arrivee : null;
		// Robot ramené à son départ : pas d'`arrivée:` (refusée sur le départ), le texte le dit
		const auDepart =
			arrivee !== null &&
			lu !== null &&
			arrivee.col === lu.scene.depart.col &&
			arrivee.ligne === lu.scene.depart.ligne;
		const corps = bloc.body
			.filter((ligne) => !CASE_LINE.test(ligne) && !(corrige && PRODUIRE_LINE.test(ligne)))
			.filter((ligne) => !(auDepart && EXECUTER_LINE.test(ligne)))
			.map((ligne) => {
				const executer = EXECUTER_LINE.exec(ligne);
				if (!executer || arrivee === null) return ligne;
				return `${executer[1]}arrivée: ${arrivee.col}, ${arrivee.ligne}`;
			});
		const suite: string[] = [];
		if (lu !== null) {
			suite.push(
				'',
				lu.mode === 'executer'
					? `Code : **${lu.solution}**, le robot ${auDepart ? 'revient sur sa case de départ' : 's’arrête sur la case verte'}.`
					: `Un code juste : **${lu.solution}**`
			);
		}
		// Corps du bloc, sa fin (```), puis le code juste au corrigé
		const fin = bloc.startIndex + bloc.body.length + 1;
		lignes.splice(bloc.startIndex + 1, bloc.body.length + 1, ...corps, lignes[fin], ...suite);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Labyrinthes à parcourir (```labyrinthe, `parcourir: oui`) : à l'énoncé, le bloc sans
 * `case:` (la grille, le chemin se trace au crayon) ; au corrigé (`corrige`), `parcourir:`
 * devient `solution: oui` (le bon chemin teinté) et « Sortie 3 : 73 → 89 → … » dessous. La
 * graine reste : énoncé et corrigé montrent la même grille. Une case par labyrinthe. Bloc en
 * retrait ou cité, sans fin ou illisible → refus.
 */
function labyrinthesAFiger(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findLabyrinthesAParcourir(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('labyrinthe à parcourir en retrait ou cité');
		if (!bloc.closed) throw refus('labyrinthe à parcourir sans fin de bloc');
		const node = parseLabyrintheContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.spec === null || node.caseIndex === undefined) {
			throw refus(
				`labyrinthe à parcourir illisible (${node.errors.map((e) => e.message).join(' ; ')})`
			);
		}
		cases += 1;
		const corps = bloc.body
			// Au corrigé, une `solution:` écrite par l'auteur (`non`) ferait une clé en double
			.filter((ligne) => !CASE_LINE.test(ligne) && !(corrige && SOLUTION_LINE.test(ligne)))
			.map((ligne) => (corrige && PARCOURIR_LINE.test(ligne) ? 'solution: oui' : ligne));
		const suite = corrige ? ['', `**${cheminDit(node.spec)}**`] : [];
		const fin = bloc.startIndex + bloc.body.length + 1;
		lignes.splice(bloc.startIndex + 1, bloc.body.length + 1, ...corps, lignes[fin], ...suite);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Grilles à rayer (```rayer, `rayer: oui`) : à l'énoncé, le bloc sans `case:` (l'élève barre au
 * crayon) ; au corrigé (`corrige`), `rayer:` devient `solution: oui` (les bonnes cases
 * barrées). La graine reste : énoncé et corrigé montrent la même grille. Une case par grille.
 * Bloc en retrait ou cité, sans fin ou illisible → refus.
 */
function grillesARayerAFiger(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findGrillesARayer(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('grille à rayer en retrait ou citée');
		if (!bloc.closed) throw refus('grille à rayer sans fin de bloc');
		const node = parseRayerContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.spec === null || node.caseIndex === undefined) {
			throw refus(`grille à rayer illisible (${node.errors.map((e) => e.message).join(' ; ')})`);
		}
		cases += 1;
		const corps = bloc.body
			// Au corrigé, une `solution:` écrite par l'auteur (`non`) ferait une clé en double
			.filter((ligne) => !CASE_LINE.test(ligne) && !(corrige && SOLUTION_LINE.test(ligne)))
			.map((ligne) => (corrige && RAYER_LINE.test(ligne) ? 'solution: oui' : ligne));
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Grilles à traverser (```traverser, `traverser: oui`) : à l'énoncé, le bloc sans `case:` (l'élève trace au
 * crayon) ; au corrigé (`corrige`), `traverser:` devient `solution: oui` (le bon chemin
 * teinté). La graine reste : énoncé et corrigé montrent la même grille. Une case par grille.
 * Bloc en retrait ou cité, sans fin ou illisible → refus.
 */
function grillesATraverserAFiger(
	modele: string,
	texte: string,
	corrige: boolean
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	const blocs = findGrillesATraverser(texte);
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		const refus = (raison: string) => new Error(`${modele} : ${raison}`);
		if (bloc.nested) throw refus('grille à traverser en retrait ou citée');
		if (!bloc.closed) throw refus('grille à traverser sans fin de bloc');
		const node = parseTraverserContent(bloc.body.join('\n'));
		if (node.errors.length > 0 || node.spec === null || node.caseIndex === undefined) {
			throw refus(
				`grille à traverser illisible (${node.errors.map((e) => e.message).join(' ; ')})`
			);
		}
		cases += 1;
		const corps = bloc.body
			// Au corrigé, une `solution:` écrite par l'auteur (`non`) ferait une clé en double
			.filter((ligne) => !CASE_LINE.test(ligne) && !(corrige && SOLUTION_LINE.test(ligne)))
			.map((ligne) => (corrige && TRAVERSER_LINE.test(ligne) ? 'solution: oui' : ligne));
		lignes.splice(bloc.startIndex + 1, bloc.body.length, ...corps);
	}
	return { texte: lignes.join('\n'), cases };
}

/** Un bloc à geste dont le corrigé dessine lui-même la réponse (`solution: oui`) */
interface BlocDessine {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}

/**
 * Blocs qui dessinent eux-mêmes leur réponse au corrigé (V109, David le 2026-11-28) :
 * à l'énoncé, le bloc sans `case:` (le geste se fait au crayon) ; au corrigé, `case:`
 * retirée et `solution: oui` ajoutée (une `solution:` de l'auteur ferait une clé en
 * double). `casesDu` lit le bloc et dit son nombre de cases, ou la raison du refus ;
 * bloc en retrait ou cité, ou sans fin → refus.
 */
function reponsesDessinees(
	modele: string,
	texte: string,
	corrige: boolean,
	blocs: readonly BlocDessine[],
	nom: string,
	casesDu: (corps: string) => number | string
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		if (bloc.nested) throw new Error(`${modele} : ${nom} en retrait ou cité`);
		if (!bloc.closed) throw new Error(`${modele} : ${nom} sans fin de bloc`);
		const lu = casesDu(bloc.body.join('\n'));
		if (typeof lu === 'string') throw new Error(`${modele} : ${nom} illisible (${lu})`);
		cases += lu;
		const corps = bloc.body.filter(
			(ligne) => !CASE_LINE.test(ligne) && !(corrige && SOLUTION_LINE.test(ligne))
		);
		lignes.splice(
			bloc.startIndex + 1,
			bloc.body.length,
			...(corrige ? [...corps, 'solution: oui'] : corps)
		);
	}
	return { texte: lignes.join('\n'), cases };
}

/**
 * Points à placer sur le cercle trigonométrique (```trig à `placer:`, outil 24) : à
 * l'énoncé, le cercle et ses crans sans les points ; au corrigé, `solution: oui` (les
 * points justes en vert). Une case par point ; angle masqué → refus.
 */
function cerclesAPlacer(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findTrigCirclesToPlace(texte),
		'cercle à placer',
		(corps) => {
			const { node, errors } = parseTrigCircleContent(corps);
			if (errors.length > 0 || !node?.placer) return errors.map((e) => e.message).join(' ; ');
			const masque = node.placer.find((p) => p.angle.expression === MASKED_VALUE);
			return masque ? `angle du point ${masque.name} masqué` : node.placer.length;
		}
	);
}

/**
 * Vecteurs à tracer dans un solide (```solide à `tracer:`, outil 24) : à l'énoncé, le
 * solide seul ; au corrigé, `solution: oui` (la flèche juste, en vert). Une case chacun.
 */
function solidesATracer(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findSolidesToBuild(texte),
		'solide à tracer',
		(corps) => {
			const { spec, errors } = parseSolideContent(corps);
			return errors.length > 0 || spec === null ? errors.join(' ; ') : 1;
		}
	);
}

/** Grilles yohaku à remplir : cases vides à l'énoncé, `solution: oui` au corrigé (une case chacune) */
function yohakusARemplir(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findYohakusARemplir(texte),
		'grille à remplir',
		(corps) => {
			const node = parseYohakuContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: 1;
		}
	);
}

/**
 * Formules de tableur : cellules `?` vides à l'énoncé (l'élève écrit sa formule au crayon),
 * `solution: oui` au corrigé (la formule de l'auteur dans chaque cellule) ; une case par cellule
 */
function tableursARemplir(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findTableursARemplir(texte),
		'formule de tableur',
		(corps) => {
			const node = parseTableurContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: node.spec.cases.length;
		}
	);
}

/** Échiquiers à construire : tableau vide et listes à l'énoncé, `solution: oui` au corrigé (une case chacun) */
function echiquiersAConstruire(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findEchiquiersAConstruire(texte),
		'échiquier à construire',
		(corps) => {
			const node = parseEchiquierContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: 1;
		}
	);
}

/** Motifs à continuer : grille vide à l'énoncé, `solution: oui` au corrigé (une case chacun) */
function motifsAConstruire(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findMotifsAConstruire(texte),
		'motif à continuer',
		(corps) => {
			const node = parseMotifContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: 1;
		}
	);
}

/** Schémas en barres à compléter : cadres vides à l'énoncé, nombres écrits au corrigé ; une case par nombre caché */
function schemasACompleter(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findSchemasBarresACompleter(texte),
		'schéma en barres à compléter',
		(corps) => {
			const node = parseSchemaBarresContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.join(' ; ')
				: node.spec.cases.length;
		}
	);
}

/** Horloges à régler (```horloge, `placer:`) : cadran vide à l'énoncé, aiguilles en vert au corrigé ; une case chacune */
function horlogesARegler(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findHorlogesToPlace(texte),
		'horloge à régler',
		(corps) => {
			const node = parseHorlogeContent(corps);
			return node.errors.length > 0 || node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: 1;
		}
	);
}

/**
 * Barres à construire (```barres, `placer:`) : axe sans ces barres à l'énoncé, barres en
 * vert au corrigé ; une case par barre, plus une pour l'échelle à choisir
 */
function barresAConstruire(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findBarsToPlace(texte),
		'diagramme à construire',
		(corps) => {
			const node = parseStatChartContent('barres', corps);
			return node.spec === null
				? node.errors.map((e) => e.message).join(' ; ')
				: barsCaseCount(node.spec);
		}
	);
}

/**
 * Blocs à geste dont le corrigé les REMPLACE (outil 112) : `figer` reçoit le corps du bloc
 * sans `case:` et rend les lignes qui prennent la place du bloc entier (clôtures
 * comprises), avec son nombre de cases ; ou la raison du refus. Bloc en retrait ou cité,
 * ou sans fin → refus.
 */
function blocsRemplaces(
	modele: string,
	texte: string,
	blocs: readonly BlocDessine[],
	nom: string,
	figer: (corps: string[]) => { cases: number; lignes: string[] } | string
): { texte: string; cases: number } {
	const lignes = texte.split('\n');
	let cases = 0;
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		if (bloc.nested) throw new Error(`${modele} : ${nom} en retrait ou cité`);
		if (!bloc.closed) throw new Error(`${modele} : ${nom} sans fin de bloc`);
		const fige = figer(bloc.body.filter((ligne) => !CASE_LINE.test(ligne)));
		if (typeof fige === 'string') throw new Error(`${modele} : ${nom} illisible (${fige})`);
		cases += fige.cases;
		lignes.splice(bloc.startIndex, bloc.body.length + 2, ...fige.lignes);
	}
	return { texte: lignes.join('\n'), cases };
}

/** Un bloc ```<type> refait de ses lignes */
const enBloc = (type: string, corps: readonly string[]) => ['```' + type, ...corps, '```'];

/** Ce qui précède la réponse dessinée d'une construction libre (collection, monnaie) */
const REPONSE_POSSIBLE = 'Une réponse possible :';

/** Les blocs ```operation à remplir d'un texte, délimités comme ceux des autres gestes */
function operationsDe(texte: string): BlocDessine[] {
	const lignes = texte.split('\n');
	const plain = lignes.map(unnestedLine);
	return findOperationBlocks(plain).flatMap(({ startIndex, endIndex }) => {
		const closed = /^```\s*$/.test(plain[endIndex] ?? '');
		const body = plain.slice(startIndex + 1, closed ? endIndex : endIndex + 1);
		// Opération déjà résolue (`cases: aucune`, un exemple) : sans case, gardée telle quelle
		if (isSolvedOperation(body)) return [];
		return [{ startIndex, body, closed, nested: lignes[startIndex] !== plain[startIndex] }];
	});
}

const CASES_LINE = /^\s*cases\s*:/i;

/**
 * Opérations posées (```operation) : à l'énoncé, les carreaux du résultat vides ; au
 * corrigé, `cases: aucune` (l'opération toute écrite). Une case, deux pour une division
 * euclidienne (quotient, reste) ; une décimale, une.
 */
function operationsAPoser(modele: string, texte: string, corrige: boolean) {
	return blocsRemplaces(modele, texte, operationsDe(texte), 'opération posée', (corps) => {
		const { spec, errors } = parseOperationContent(corps.join('\n'));
		if (spec === null || errors.length > 0) return errors.map((e) => e.message).join(' ; ');
		const cases = operationCaseCount(spec);
		const lignes = corrige
			? [
					// `placer:` (outil 119) est refusé avec `cases: aucune` : nombres bien posés
					...corps.filter((ligne) => !CASES_LINE.test(ligne) && !PLACER_LINE.test(ligne)),
					'cases: aucune'
				]
			: corps;
		return { cases, lignes: enBloc('operation', lignes) };
	});
}

const COLORIER_LINE = /^\s*colorier\s*:/i;

/**
 * Figures à colorier (```partage, `colorier:`) : à l'énoncé, la figure vide ; au
 * corrigé, `gris: N` (les N premières parts, les unités pleines d'abord). Une case chacune.
 */
function partagesAColorier(modele: string, texte: string, corrige: boolean) {
	return blocsRemplaces(
		modele,
		texte,
		findPartagesToColorier(texte),
		'figure à colorier',
		(corps) => {
			const { spec, errors } = parsePartageContent(corps.join('\n'));
			if (spec === null || !spec.colorier || errors.length > 0) return errors.join(' ; ');
			const parts = spec.colorier.parts;
			const lignes = corrige
				? corps.map((ligne) => (COLORIER_LINE.test(ligne) ? `gris: ${parts}` : ligne))
				: corps;
			return { cases: 1, lignes: enBloc('partage', lignes) };
		}
	);
}

const CONSTRUIRE_LINE = /^\s*construire\s*:/i;
const RESERVE_LINE = /^\s*r[ée]serve\s*:/i;

/**
 * Collections à construire (```collection, `construire:`) : à l'énoncé, la réserve et le
 * plan vide ; au corrigé, « Une réponse possible : » et la collection au moins d'objets
 * (34 → 3 barres, 4 cubes), dessinée. Une case chacune.
 */
function collectionsAConstruire(modele: string, texte: string, corrige: boolean) {
	return blocsRemplaces(
		modele,
		texte,
		findBuildCollections(texte),
		'collection à construire',
		(corps) => {
			const { spec, errors } = parseCollectionContent(corps.join('\n'));
			if (spec?.build === undefined || errors.length > 0) {
				return errors.map((e) => e.message).join(' ; ');
			}
			if (!corrige) return { cases: 1, lignes: enBloc('collection', corps) };
			const { thousands, hundreds, tens, units } = collectionSolution(spec.build);
			// Centaines et milliers seulement s'il y en a : ils font du bloc un grand bloc
			const quantites = [
				...(spec.build >= 1000 ? [`milliers: ${thousands}`] : []),
				...(spec.build >= 100 ? [`centaines: ${hundreds}`] : []),
				`dizaines: ${tens}`,
				`unités: ${units}`
			];
			const garde = corps.filter((ligne) => !CONSTRUIRE_LINE.test(ligne));
			return {
				cases: 1,
				lignes: [REPONSE_POSSIBLE, '', ...enBloc('collection', [...quantites, ...garde])]
			};
		}
	);
}

/** Une coupure écrite pour `billets:` / `pièces:` (`20`, `2`, `50c`) */
const coupure = (euros: number) => (euros >= 1 ? String(euros) : `${toCents(euros)}c`);

/**
 * Sommes à construire (```monnaie, `construire:`) : à l'énoncé, la réserve et le plan
 * vide ; au corrigé, « Une réponse possible : » et la somme au moins d'objets avec les
 * coupures de la réserve (3,45 € → 2 € + 1 € + 20 c + 20 c + 5 c). Une case chacune.
 */
function monnaiesAConstruire(modele: string, texte: string, corrige: boolean) {
	return blocsRemplaces(modele, texte, findBuildMonnaies(texte), 'somme à construire', (corps) => {
		const { spec, errors } = parseMonnaieContent(corps.join('\n'));
		if (spec?.build === undefined || spec.reserve === undefined || errors.length > 0) {
			return errors.map((e) => e.message).join(' ; ');
		}
		if (!corrige) return { cases: 1, lignes: enBloc('monnaie', corps) };
		const solution = monnaieSolution(spec.build, spec.reserve);
		if (solution === null) return 'somme infaisable avec la réserve';
		const coupures = [
			...(solution.notes.length > 0 ? [`billets: ${solution.notes.map(coupure).join(' ')}`] : []),
			...(solution.coins.length > 0 ? [`pièces: ${solution.coins.map(coupure).join(' ')}`] : [])
		];
		const garde = corps.filter(
			(ligne) => !CONSTRUIRE_LINE.test(ligne) && !RESERVE_LINE.test(ligne)
		);
		return {
			cases: 1,
			lignes: [REPONSE_POSSIBLE, '', ...enBloc('monnaie', [...coupures, ...garde])]
		};
	});
}

/** Assemblages de cubes à geste : à compléter à l'énoncé, `solution: oui` au corrigé (une case chacun) */
function cubesAConstruire(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findCubesToBuild(texte),
		'assemblage de cubes à compléter',
		(corps) => {
			const node = parseEspaceContent(corps, 'cubes');
			return node.errors.length > 0 || node.spec === null ? node.errors.join(' ; ') : 1;
		}
	);
}

/** Patrons à geste : à compléter à l'énoncé, `solution: oui` au corrigé (une case chacun) */
function patronsAConstruire(modele: string, texte: string, corrige: boolean) {
	return reponsesDessinees(
		modele,
		texte,
		corrige,
		findPatronsToBuild(texte),
		'patron à compléter',
		(corps) => {
			const node = parseEspaceContent(corps, 'patron');
			return node.errors.length > 0 || node.spec === null ? node.errors.join(' ; ') : 1;
		}
	);
}

/** Ouverture d'un bloc ```figure-a-completer ou ```figure-de-travail, citée ou en retrait comprise */
const FIGURE_A_TRACER = /^(\s*(?:>\s*)*)```figure-(a-completer|de-travail)\s*$/;
const CLOTURE = /^\s*(?:>\s*)*```\s*$/;

/** Les figures à compléter (`travail` : de travail) d'un énoncé */
function figuresATracer(texte: string, travail: boolean): BlocDessine[] {
	const lignes = texte.split('\n');
	const blocs: BlocDessine[] = [];
	for (let i = 0; i < lignes.length; i++) {
		const ouverture = FIGURE_A_TRACER.exec(lignes[i]);
		if (!ouverture) continue;
		let fin = i + 1;
		while (fin < lignes.length && !CLOTURE.test(lignes[fin])) fin++;
		if ((ouverture[2] === 'de-travail') === travail) {
			blocs.push({
				startIndex: i,
				body: lignes.slice(i + 1, fin),
				closed: fin < lignes.length,
				nested: ouverture[1] !== ''
			});
		}
		i = fin;
	}
	return blocs;
}

/** Réglages d'une figure à tracer posés par la série, dans l'en-tête (avant `---`) */
function avecReglages(corps: readonly string[], reglages: readonly string[]): string[] {
	const lignes = corps.filter((ligne) => !SOLUTION_LINE.test(ligne) && !VRAIE_GRANDEUR.test(ligne));
	const separateur = lignes.findIndex((ligne) => /^\s*---\s*$/.test(ligne));
	lignes.splice(separateur === -1 ? lignes.length : separateur, 0, ...reglages);
	return lignes;
}

const VRAIE_GRANDEUR = /^\s*vraie-grandeur\s*:/i;

/** Une figure à tracer lue : ses erreurs, ou ce que son corrigé ne sait pas dessiner */
function figureIllisible(type: string, corps: string): string | null {
	const lignes = ['```' + type, ...corps.split('\n'), '```'];
	const node = parseFigure(lignes, 0, lignes.length - 1);
	if (node.errors.length > 0) return node.errors.map((e) => e.message).join(' ; ');
	const checks = node.construction?.checks ?? [];
	if (checks.some((c) => c.kind === 'colorier')) return 'région à colorier : corrigé non dessiné';
	if (checks.some((c) => c.kind === 'codes')) return 'codes à poser : corrigé non dessiné';
	return null;
}

/**
 * Figures à compléter (```figure-a-completer) : la figure de départ à l'énoncé, imprimée en
 * vraie grandeur (`vraie-grandeur: oui`, décision A) ; au corrigé, `solution: oui` en plus (la
 * construction attendue en vert, « une construction possible », décision B). Réglages dans
 * l'en-tête, avant `---`. Une case chacune.
 */
function figuresACompleter(modele: string, texte: string, corrige: boolean) {
	return blocsRemplaces(
		modele,
		texte,
		figuresATracer(texte, false),
		'figure à compléter',
		(corps) => {
			const illisible = figureIllisible('figure-a-completer', corps.join('\n'));
			if (illisible) return illisible;
			const reglages = ['vraie-grandeur: oui', ...(corrige ? ['solution: oui'] : [])];
			return { cases: 1, lignes: enBloc('figure-a-completer', avecReglages(corps, reglages)) };
		}
	);
}

/**
 * Figures de travail : imprimées seules et en vraie grandeur, à l'énoncé comme au corrigé
 * (rien n'y est noté)
 */
function figuresDeTravail(modele: string, texte: string) {
	return blocsRemplaces(
		modele,
		texte,
		figuresATracer(texte, true),
		'figure de travail',
		(corps) => {
			const illisible = figureIllisible('figure-de-travail', corps.join('\n'));
			if (illisible) return illisible;
			const lignes = avecReglages(corps, ['vraie-grandeur: oui']);
			return { cases: 1, lignes: enBloc('figure-de-travail', lignes) };
		}
	);
}

/** Un choix à imprimer : taille des blocs (horloge, collection, monnaie) posée */
function choixImprime(contenu: string): string {
	return withChoiceMonnaieSize(withChoiceCollectionSize(withChoiceClockSize(contenu)));
}

/**
 * Liste des choix `**a)** …` (ordre affiché) et bonne(s) réponse(s)
 * `**b)** …`. Lettre en gras, pas `a) …` : une ligne `a)` serait une sous-liste,
 * que le PDF renumérote selon sa profondeur (« 1) 2) ») alors que le corrigé dit
 * « a) ». Un choix qui est un bloc (```horloge) : la lettre sur sa ligne, le bloc
 * dessous (collé à la lettre, sa fence ne serait plus lue) ; la réponse du corrigé
 * ne redessine pas le bloc.
 */
function listeDeChoix(
	contenus: readonly string[],
	bons: ReadonlySet<number>,
	forme: FormeChoix = 'cases'
): { liste: string; corrige: string } {
	const enBloc = (contenu: string) => contenu.trimStart().startsWith('```');
	const avec = (marque: string, c: string) => `${marque}${enBloc(c) ? '\n\n' : ' '}${c}`;
	if (forme === 'cases') {
		// Une case par choix ; au corrigé la bonne cochée, son texte en gras — sauf un bloc, ou un
		// texte qui a déjà un `*` (« **x** et y » donnerait « ****x** et y** ») : la case cochée suffit
		const enGras = (c: string) => (enBloc(c) || c.includes('*') ? c : `**${c}**`);
		const liste = contenus.map((c) => avec('☐', c)).join('\n\n');
		const corrige = contenus
			.map((c, i) => (bons.has(i) ? avec('☑', enGras(c)) : avec('☐', c)))
			.join('\n\n');
		return { liste, corrige };
	}
	const lettre = (i: number) => `**${String.fromCharCode(97 + i)})**`;
	const liste = contenus.map((c, i) => avec(lettre(i), c)).join('\n\n');
	const reponses = contenus
		.map((c, i) => (bons.has(i) ? (enBloc(c) ? lettre(i) : `${lettre(i)} ${c}`) : null))
		.filter((c): c is string => c !== null);
	return { liste, corrige: `${liste}\n\nRéponse : ${reponses.join(' ; ')}` };
}

/**
 * Une question figée : énoncé et corrigé, en markdown libre (avant mise en liste), et
 * la consigne d'exercice de son modèle, à part (`buildSerie` la pose une fois par groupe)
 */
type QuestionFigee = Serie & { consigne?: string };

/** Énoncé et corrigé d'une instance, consigne à part */
function figer(
	template: QuestionTemplate,
	instance: QuestionInstance,
	formeChoix: FormeChoix = 'cases'
): QuestionFigee {
	// Formules maison lues avec les fonctions DE CE MODÈLE (cf. en-tête)
	const fonctions = templateGenericFunctions(template.shared?.genericFunctions);
	// … et avec le sens de `AB` résolu pour l'instance (longueur ou produit, lot 5 des
	// longueurs de segments) : la fiche écrit comme l'écran
	// Espaces dès 4 chiffres si le modèle le demande (sinon le rendu applique le BIPM)
	const minDigits =
		template.options?.constraints?.spacesFromFourDigits === true
			? SCHOOL_MIN_DIGITS_FOR_GROUPING
			: undefined;
	const enLatex = (texte: string) =>
		customMathToLatex(texte, fonctions, template.id, instance.capitalPairs, minDigits);
	// Marqueurs de détail GARDÉS (ADR 0017, lot 3) : la fiche choisit concise ou
	// détaillée à l'impression (`correctionForPrint`), même après la création de
	// la série ; les écrans montrent la détaillée (`detailedCorrection`)
	const etapes = (instance.correction?.steps ?? []).map((step) => enLatex(step));
	// Correction générée (mode B) : ses étapes ne sont rendues qu'à l'écran ; la
	// figer demanderait generateCorrection — refuser plutôt que d'en perdre le texte
	if (etapes.length === 0 && instance.correction?.generatedSteps) {
		throw new Error(`${template.id} : correction générée (mode B) non prise en charge`);
	}
	// Question à programme (tortue, calcul, Python) : elle se fait à l'écran, pas sur une fiche
	// (David, 2026-11-14) ; refusée avec un message qui le dit au prof
	if (
		instance.blanks?.some(
			(b) => b.construire === 'tortue' || b.construire === 'calcul' || b.construire === 'python'
		)
	) {
		throw new Error(
			`${template.id} : une question à programme (tortue, calcul, Python) ne peut pas entrer dans une série d’automatismes`
		);
	}
	// Consigne du modèle : lue avec SES fonctions, posée au-dessus du groupe par `buildSerie`
	const consigne = instance.exerciseInstruction ? enLatex(instance.exerciseInstruction) : undefined;
	const texte = enLatex(deplierExpressions(instance.statement, instance));
	if (isCourseCard(template)) {
		return { statement: texte, solution: [texte, ...etapes].join('\n\n'), consigne };
	}

	// Cases choix (bloc ```choix, choix déjà dans l'ordre affiché) : la liste a) b) à
	// la place du bloc ; au corrigé, la bonne réponse sous la liste
	let casesChoix = 0;
	const choixDuBloc = (bloc: ChoiceBlock) => {
		const blank = bloc.caseIndex === undefined ? undefined : instance.blanks?.[bloc.caseIndex];
		if (!isChoiceBlank(blank)) {
			throw new Error(`${template.id} : bloc choix sans case choix (case ${bloc.caseIndex})`);
		}
		const { order } = blank.choice;
		const bons = new Set(correctChoiceIndexesOf(blank).map((i) => order.indexOf(i)));
		return listeDeChoix(bloc.choices.map(choixImprime), bons, formeChoix);
	};
	const enonceChoix = replaceChoiceBlocks(texte, (bloc) => {
		casesChoix++;
		return choixDuBloc(bloc).liste;
	});
	const corrigeChoix = replaceChoiceBlocks(texte, (bloc) => {
		return choixDuBloc(bloc).corrige;
	});

	// Tableau de signes à compléter : cellules cachées vides à l'énoncé (le PDF les
	// dessine vides), tableau rempli au corrigé ; une case par cellule cachée
	const tableauxEnonce = tableauxACompleter(template.id, enonceChoix, (corps) =>
		corps.filter((ligne) => !CASE_LINE.test(ligne))
	);
	const tableauxCorrige = tableauxACompleter(template.id, corrigeChoix, revealVariationBody);

	// Droite à tracer : repère vide à l'énoncé, droite dessinée au corrigé ; une case chacune
	const droitesEnonce = droitesATracer(template.id, tableauxEnonce.texte, false);
	const droitesCorrige = droitesATracer(template.id, tableauxCorrige.texte, true);

	// Boîte à construire : axe seul à l'énoncé, boîte dessinée au corrigé ; cinq cases chacune
	const boitesEnonce = boitesAConstruire(template.id, droitesEnonce.texte, false);
	const boitesCorrige = boitesAConstruire(template.id, droitesCorrige.texte, true);

	// Droite graduée à placer : droite seule à l'énoncé, points posés au corrigé ; une case par point
	const graduationsEnonce = droitesAPlacer(template.id, boitesEnonce.texte, false);
	const graduationsCorrige = droitesAPlacer(template.id, boitesCorrige.texte, true);

	// Éléments à associer : deux colonnes à l'énoncé, la liste des bonnes associations au corrigé
	const associerEnonce = associersAFiger(template.id, graduationsEnonce.texte, false, instance);
	const associerCorrige = associersAFiger(template.id, graduationsCorrige.texte, true, instance);

	// Texte à trous : la réserve et les trous numérotés à l'énoncé, « 1 → étiquette » au corrigé
	const trousEnonce = trousAFiger(template.id, associerEnonce.texte, false, instance);
	const trousCorrige = trousAFiger(template.id, associerCorrige.texte, true, instance);

	// Robot à produire : le quadrillage et 15 cases à l'énoncé, un code juste au corrigé
	const robotsEnonce = robotsAFiger(template.id, trousEnonce.texte, false, instance);
	const robotsCorrige = robotsAFiger(template.id, trousCorrige.texte, true, instance);

	// Labyrinthe à parcourir : la grille à l'énoncé, le bon chemin teinté au corrigé
	const labyrinthesEnonce = labyrinthesAFiger(template.id, robotsEnonce.texte, false);
	const labyrinthesCorrige = labyrinthesAFiger(template.id, robotsCorrige.texte, true);

	// Grille à rayer : la grille à l'énoncé, les bonnes cases barrées au corrigé
	const rayerEnonce = grillesARayerAFiger(template.id, labyrinthesEnonce.texte, false);
	const rayerCorrige = grillesARayerAFiger(template.id, labyrinthesCorrige.texte, true);

	// Grille à traverser : la grille à l'énoncé, le bon chemin teinté au corrigé
	const traverserEnonce = grillesATraverserAFiger(template.id, rayerEnonce.texte, false);
	const traverserCorrige = grillesATraverserAFiger(template.id, rayerCorrige.texte, true);

	// Grille yohaku à remplir : cases vides à l'énoncé, la solution de l'auteur au corrigé
	const yohakusEnonce = yohakusARemplir(template.id, traverserEnonce.texte, false);
	const yohakusCorrige = yohakusARemplir(template.id, traverserCorrige.texte, true);

	// Formule de tableur : cellules vides à l'énoncé, les formules de l'auteur au corrigé
	const tableursEnonce = tableursARemplir(template.id, yohakusEnonce.texte, false);
	const tableursCorrige = tableursARemplir(template.id, yohakusCorrige.texte, true);

	// Échiquier à construire : tableau vide et listes à l'énoncé, le tableau de l'auteur au corrigé
	const echiquiersEnonce = echiquiersAConstruire(template.id, tableursEnonce.texte, false);
	const echiquiersCorrige = echiquiersAConstruire(template.id, tableursCorrige.texte, true);

	// Motif à continuer : grille vide à l'énoncé, l'étape attendue dessinée au corrigé
	const motifsEnonce = motifsAConstruire(template.id, echiquiersEnonce.texte, false);
	const motifsCorrige = motifsAConstruire(template.id, echiquiersCorrige.texte, true);

	// Horloge à régler, barres à construire : vides à l'énoncé, réponse en vert au corrigé
	const horlogesEnonce = horlogesARegler(template.id, motifsEnonce.texte, false);
	const horlogesCorrige = horlogesARegler(template.id, motifsCorrige.texte, true);
	const barresEnonce = barresAConstruire(template.id, horlogesEnonce.texte, false);
	const barresCorrige = barresAConstruire(template.id, horlogesCorrige.texte, true);
	// Schéma en barres à compléter : cadres vides à l'énoncé, nombres écrits au corrigé
	const schemasEnonce = schemasACompleter(template.id, barresEnonce.texte, false);
	const schemasCorrige = schemasACompleter(template.id, barresCorrige.texte, true);
	// Cercle trigonométrique à placer, vecteur à tracer dans un solide (outil 24) : le
	// dessin sans réponse à l'énoncé, la réponse dessinée au corrigé (`solution: oui`)
	const cerclesEnonce = cerclesAPlacer(template.id, schemasEnonce.texte, false);
	const cerclesCorrige = cerclesAPlacer(template.id, schemasCorrige.texte, true);
	const solidesEnonce = solidesATracer(template.id, cerclesEnonce.texte, false);
	const solidesCorrige = solidesATracer(template.id, cerclesCorrige.texte, true);
	// Étiquettes à ranger (outil 24) : étapes lettrées et « Ordre : …… » à l'énoncé, l'ordre
	// et la démonstration rangée au corrigé ; un rangement croissant, la suite rangée
	const rangersEnonce = rangersAFiger(template.id, solidesEnonce.texte, false, instance);
	const rangersCorrige = rangersAFiger(template.id, solidesCorrige.texte, true, instance);
	// Gestes d'école et de collège (outil 112) : le dessin sans la réponse à l'énoncé, la
	// réponse dessinée au corrigé
	const operationsEnonce = operationsAPoser(template.id, rangersEnonce.texte, false);
	const operationsCorrige = operationsAPoser(template.id, rangersCorrige.texte, true);
	const partagesEnonce = partagesAColorier(template.id, operationsEnonce.texte, false);
	const partagesCorrige = partagesAColorier(template.id, operationsCorrige.texte, true);
	const collectionsEnonce = collectionsAConstruire(template.id, partagesEnonce.texte, false);
	const collectionsCorrige = collectionsAConstruire(template.id, partagesCorrige.texte, true);
	const monnaiesEnonce = monnaiesAConstruire(template.id, collectionsEnonce.texte, false);
	const monnaiesCorrige = monnaiesAConstruire(template.id, collectionsCorrige.texte, true);
	const cubesEnonce = cubesAConstruire(template.id, monnaiesEnonce.texte, false);
	const cubesCorrige = cubesAConstruire(template.id, monnaiesCorrige.texte, true);
	const patronsEnonce = patronsAConstruire(template.id, cubesEnonce.texte, false);
	const patronsCorrige = patronsAConstruire(template.id, cubesCorrige.texte, true);
	const figuresEnonce = figuresACompleter(template.id, patronsEnonce.texte, false);
	const figuresCorrige = figuresACompleter(template.id, patronsCorrige.texte, true);
	const travailEnonce = figuresDeTravail(template.id, figuresEnonce.texte);
	const travailCorrige = figuresDeTravail(template.id, figuresCorrige.texte);

	// Chaque case attendue doit être remplacée, ni plus ni moins (un marqueur d'une
	// autre convention, `<<expr:…>>`, laisserait sinon une question sans case)
	const cases =
		[...texte.matchAll(PLACEHOLDER), ...texte.matchAll(TEXT_BLANK)].length +
		casesChoix +
		tableauxEnonce.cases +
		droitesEnonce.cases +
		boitesEnonce.cases +
		graduationsEnonce.cases +
		associerEnonce.cases +
		trousEnonce.cases +
		robotsEnonce.cases +
		labyrinthesEnonce.cases +
		rayerEnonce.cases +
		traverserEnonce.cases +
		yohakusEnonce.cases +
		tableursEnonce.cases +
		echiquiersEnonce.cases +
		motifsEnonce.cases +
		horlogesEnonce.cases +
		barresEnonce.cases +
		schemasEnonce.cases +
		cerclesEnonce.cases +
		solidesEnonce.cases +
		rangersEnonce.cases +
		operationsEnonce.cases +
		partagesEnonce.cases +
		collectionsEnonce.cases +
		monnaiesEnonce.cases +
		cubesEnonce.cases +
		patronsEnonce.cases +
		figuresEnonce.cases +
		travailEnonce.cases;
	if (cases !== (instance.blanks?.length ?? 0)) {
		throw new Error(
			`${template.id} : ${cases} case(s) dans l'énoncé pour ${instance.blanks?.length ?? 0} réponse(s) attendue(s)`
		);
	}

	const enonce = travailEnonce.texte
		.replace(PLACEHOLDER, `\\text{${BLANK_TEXT}}`)
		.replace(TEXT_BLANK, BLANK_TEXT);
	const corrige = travailCorrige.texte
		.replace(PLACEHOLDER, (_m, i: string) => reponse(instance, Number(i), true, minDigits))
		.replace(TEXT_BLANK, (_m, i: string) => reponse(instance, Number(i), false, minDigits));

	return { statement: enonce, solution: [corrige, ...etapes].join('\n\n'), consigne };
}

/**
 * Un item de liste numérotée : première ligne après « N. », les suivantes en retrait
 * de la largeur de « N. » + espace (4 espaces à partir de « 10. », sinon les
 * paragraphes suivants sortent de la liste).
 */
function item(numero: number, texte: string): string {
	const [premiere, ...suite] = texte.trim().split('\n');
	const RETRAIT = ' '.repeat(`${numero}. `.length);
	return [
		`${numero}. ${premiere}`,
		...suite.map((ligne) => (ligne.trim() === '' ? '' : `${RETRAIT}${ligne}`))
	].join('\n');
}

/**
 * Liste numérotée des questions, la consigne d'exercice posée UNE fois au-dessus de chaque
 * groupe de questions consécutives qui la partagent (même texte) : la liste s'interrompt,
 * puis reprend à son numéro (« 3. », lu tel quel par l'écran et le PDF). Une question
 * sans consigne coupe le groupe.
 */
function enListe(figees: readonly QuestionFigee[], texteDe: (q: QuestionFigee) => string): string {
	return figees
		.map((q, i) => {
			const question = item(i + 1, texteDe(q));
			const debutDeGroupe = q.consigne !== undefined && q.consigne !== figees[i - 1]?.consigne;
			return debutDeGroupe ? `${q.consigne}\n\n${question}` : question;
		})
		.join('\n\n');
}

/**
 * Construit l'énoncé et le corrigé d'une série.
 *
 * @param modeles - Modèles de questions disponibles, par identifiant
 * @param items - (modèle, graine) dans l'ordre de la série
 * @param options - `choix` : forme des cases choix (`cases` par défaut, ou `lettres`)
 */
export function buildSerie(
	modeles: Map<string, QuestionTemplate>,
	items: SerieItem[],
	options: SerieOptions = {}
): Serie {
	if (items.length === 0) throw new Error('série vide');
	const figees = items.map(({ templateId, seed }) => {
		const template = modeles.get(templateId);
		if (!template) throw new Error(`modèle absent : ${templateId}`);
		const genere = generateInstance(template, seed);
		if (!genere.success) {
			throw new Error(
				`génération en échec : ${templateId} (graine ${seed}) — ${JSON.stringify(genere.errors)}`
			);
		}
		const serie = figer(template, genere.instance, options.choix);
		const residu = `${serie.consigne ?? ''}\n${serie.statement}\n${serie.solution}`.match(
			/\{\{[^}]*\}\}|\\placeholder|<<[^>]*>>/
		);
		if (residu) throw new Error(`marqueur non résolu dans ${templateId} : ${residu[0]}`);
		return serie;
	});
	// Deux graines peuvent tomber sur le même tirage : une série ne pose jamais deux
	// fois la même question (consigne comprise : deux consignes, deux questions)
	const vus = new Map<string, number>();
	figees.forEach((s, i) => {
		const cle = `${s.consigne ?? ''}\n\n${s.statement}`;
		const deja = vus.get(cle);
		if (deja !== undefined) {
			throw new Error(`questions ${deja + 1} et ${i + 1} identiques : changer une graine`);
		}
		vus.set(cle, i);
	});
	return {
		statement: enListe(figees, (s) => s.statement),
		solution: enListe(figees, (s) => s.solution)
	};
}
