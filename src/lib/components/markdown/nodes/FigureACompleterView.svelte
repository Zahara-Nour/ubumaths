<!--
	FigureACompleterView — case « figure » d'un bloc ```figure-a-completer (chargé à la demande)
	=========================================================================================

	La figure de départ (`FigureBlockView`, même SVG qu'en statique et qu'au PDF)
	et, par-dessus, le tracé de l'élève. Comportements validés par David le
	2026-10-25 (`docs/archive/wip/geometrie-validation-progress.md` § 5) :

	- toucher un point puis un autre trace la droite, qui va jusqu'aux bords ;
	  près d'un point, le toucher est aimanté (`SNAP_RADIUS_PX` à l'écran) ;
	- outil segment sur quadrillage (CP-060, § 9) : chaque toucher va au nœud le
	  plus proche, le segment s'arrête à ses deux bouts ;
	- outil point (chantier `controles-figure`, lot 2a) : un toucher place un
	  point (au nœud sur quadrillage) ; la correction montre chaque point attendu
	  avec son nom et, pour un symétrique, [AA'] codé ;
	- instruments sur papier uni (lot 2b, `docs/archive/wip/controles-figure-progress.md`
	  § 7) : plusieurs outils = une palette (Règle, Équerre, Compas…) ; équerre :
	  toucher une droite (surlignée), puis un point → la perpendiculaire ; compas :
	  le centre, puis un point → le cercle ; aimantation : point → intersection
	  de deux traits → sur un trait → libre ;
	- report (lot 4, § 13) : deux touchers prennent l'écartement (trait fin),
	  chaque toucher suivant pique un cercle de ce rayon ; les bouts des
	  segments de la figure s'aimantent (longueurs à reporter) ;
	- rapporteur (lot 5, § 16) : le centre, puis un point de la base le posent ;
	  chaque toucher place un repère au degré entier le plus proche ; ‹ › (ou les
	  flèches, le rapporteur ayant le focus) le décalent d'un degré ; Retourner
	  passe le corps de l'autre côté ; à la correction, l'arc de l'angle codé ;
	- règle graduée (chantier `regle-graduee`, ADR 0036) : le 0, puis la direction
	  la posent, graduée à l'échelle de la figure (1 unité = 1 cm) ; au segment,
	  le bout s'aimante à la graduation du mm la plus proche, ‹ › (ou les flèches,
	  la règle ayant le focus) le décalent d'1 mm ; Retourner change son bord ; à
	  la correction, la règle posée en A et le bon segment ; cercle de rayon donné
	  en cm (PR 3) : au compas, l'ouverture s'aimante à la graduation du mm, ‹ › la
	  décalent d'1 mm ; à la correction, la règle posée au centre et le cercle ;
	- arcs de cercle (outil n° 84, `verifier: arc(A, O, B)`) : au compas, le centre,
	  puis le départ (l'ouverture), puis l'arc suit le pointeur (souris, ou doigt qui
	  glisse) comme la mine d'un vrai compas ; un toucher sur l'arrivée (aimantée sur le
	  cercle, aux nœuds ou aux points de la figure) le trace ; sans mouvement, l'arc le
	  plus court ; un tour complet, le cercle ; à la correction, les arcs attendus ;
	- clavier : les points nommés sont des boutons (Tab, puis Entrée ou Espace),
	  avec les instruments les intersections aussi, et les droites pour l'équerre ;
	  sur quadrillage, un curseur se déplace de nœud en nœud avec les flèches ;
	- « Effacer » : le départ ou la droite en attente, sinon le dernier objet ;
	- après Valider : juste → ses droites en vert ; faux → la bonne droite en
	  pointillés par-dessus (le message est celui de l'écran) ;
	- `showSolution` (mode correction) : la figure et la bonne droite ;
	- figure de travail (```figure-de-travail, `construction.work`) : rien n'est
	  noté ; une fois la saisie finie (Valider, copie), les traits sont gris.

	Importé UNIQUEMENT par `FigureBlock` via `import()`. Il inscrit le calcul des
	positions (`positions-setup`) dont le juge a besoin à la validation.

	@module components/markdown/nodes/FigureACompleterView
-->
<script lang="ts">
	import type { FigureNode } from '#lib/ubumark/types/figure.ts';
	import type { FigureScene } from '#lib/ubumark/utils/figure-scene.ts';
	import { isTriangularPaper, latticeNeighbor } from '#lib/ubumark/utils/figure-lattice.ts';
	import { createTransformer } from '#lib/geometry-core/viewport/viewport.ts';
	// Inscrit aussi le calcul des positions du juge (effet de bord voulu, cf. positions.ts)
	import {
		allNamedPointPositions,
		figureShapes,
		namedPointPositions
	} from '#lib/questions/construction/positions-setup.ts';
	import {
		CHECK_TOOL,
		INSTRUMENT_TOOLS,
		isCompositeFigure,
		isDiagonalRectangleCheck,
		triangleMeasuresOf,
		triangleTools,
		type ConstructionCheck,
		type ConstructionTool
	} from '#lib/ubumark/types/construction.ts';
	import {
		intersectionsOf,
		isInFrame,
		repereAt,
		rulerDirection,
		rulerGraduationNear,
		snapInstrument,
		isStraight,
		straightAt,
		traitsOfObjects,
		type SnapTargets,
		type StraightTrait,
		type Trait
	} from '#lib/questions/construction/instruments.ts';
	import {
		arcEndOf,
		isDrawnArc,
		isDrawnCircle,
		isDrawnLine,
		isDrawnRay,
		isDrawnPoint,
		isDrawnReport,
		isDrawnRepere,
		parseConstructionAnswer,
		serializeConstructionAnswer,
		serializeMeasuredAnswer,
		serializeMeasuredAnswers,
		splitMeasuredAnswers,
		type DrawnLine,
		type DrawnRay,
		type DrawnRegle
	} from '#lib/questions/construction/answer.ts';
	import type { Position } from '#lib/questions/construction/judge.ts';
	import {
		constructionExpected,
		constructionPositions
	} from '#lib/questions/construction/positions.ts';
	import type { ExpectedPoints, PointSolution } from '#lib/questions/construction/point.ts';
	import { compositeSteps, type CompositeStep } from '#lib/questions/construction/composite.ts';
	import { paveBackLabels } from '#lib/questions/construction/pave.ts';
	import type { FigureShapes } from '#lib/questions/construction/symmetry.ts';
	import {
		SNAP_RADIUS_PX,
		addTap,
		canErase,
		cancelPending,
		chooseGuide,
		clipLineToWindow,
		currentRuler,
		eraseLast,
		gridNodesNear,
		resumeArcStart,
		snapArcEnd,
		trackArc,
		turnArc,
		flipProtractor,
		flipRuler,
		markDegree,
		nudgeMark,
		nudgeRulerEnd,
		rulerSegmentMm,
		snapTap,
		snapWithInstruments,
		snapToGrid,
		solutionArcs,
		solutionCircles,
		solutionCodages,
		solutionLines,
		solutionPoints,
		solutionAngle,
		solutionBissectrices,
		solutionRulers,
		solutionSegmentMeasure,
		solutionThroughLines,
		solutionTriangleMeasures,
		solutionTriangle,
		type ConstructionAnswerInput,
		type Drawing,
		type PendingArc,
		type Protractor as PosedProtractor,
		type RulerShape
	} from '#lib/questions/construction/drawing.ts';
	import { PROTRACTOR_RADIUS } from '#lib/constructions-v2/constants.ts';
	import { protractorRadiusOf } from '#lib/questions/construction/angle.ts';
	import { posedProtractorOf } from '#lib/questions/construction/measure.ts';
	import {
		coloredRuns,
		regionSolution,
		type ExpectedRegion
	} from '#lib/questions/construction/region.ts';
	import Protractor from '#lib/constructions-v2/instruments/components/Protractor.svelte';
	import Ruler from '#lib/constructions-v2/instruments/components/Ruler.svelte';
	import { formatLength, rulerLengthOf } from '#lib/questions/construction/segment-length.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import FigureBlockView from './FigureBlockView.svelte';

	interface Props {
		node: FigureNode;
		errorsVisible: boolean;
		/** Case de la question : l'élève trace */
		answer?: ConstructionAnswerInput;
		/** Mode correction : la bonne droite */
		showSolution?: boolean;
		class?: string;
	}

	let {
		node,
		errorsVisible,
		answer,
		showSolution = false,
		class: className = ''
	}: Props = $props();
	/** Identifiants des motifs SVG (hachures, enclos) : un par bloc de la page */
	const uid = $props.id();

	/**
	 * Départ d'une droite, en attente du second toucher (jamais dans la réponse),
	 * lié au bloc où il a été posé : la vue peut rester montée d'une question à
	 * la suivante (`{#each}` de `FillBlanksInput` indexé par position)
	 */
	// `raw` : sans proxy, le nœud reste comparable par référence
	let pending = $state.raw<{
		node: FigureNode;
		at: Position | null;
		guide?: StraightTrait | null;
		span?: { a: Position; b: Position } | null;
		protractor?: PosedProtractor | null;
		arc?: PendingArc | null;
	} | null>(null);
	/** Outil choisi dans la palette, lié au bloc comme `pending` */
	let chosen = $state.raw<{ node: FigureNode; tool: ConstructionTool } | null>(null);
	/** Outil n° 102 : le segment en tirets (arête cachée), lié au bloc comme `chosen` */
	let dashedChoice = $state.raw<{ node: FigureNode; dashed: boolean } | null>(null);
	/** « Touche d'abord une droite. » (équerre), lié au bloc */
	let hint = $state.raw<{ node: FigureNode; text: string } | null>(null);

	let interactive = $derived(answer !== undefined && !answer.disabled);
	/**
	 * Outil n° 97 : un triangle à construire, puis ses mesures (une case chacune, sous la
	 * figure) ; dans l'énoncé masqué, `verifier: ? · mesure MC` (les cases seules)
	 */
	let triangleMeasures = $derived(node.construction ? triangleMeasuresOf(node.construction) : null);
	/** Angle à mesurer (lot 6, § 19) : la mesure se tape sous la figure, à part des repères */
	let measureCheck = $derived(
		triangleMeasures ? null : (node.construction?.checks.find((c) => c.kind === 'mesure') ?? null)
	);
	/** Segment à mesurer (n° 26) : la longueur se tape sous la figure, à part des règles posées */
	let segmentMeasure = $derived(
		triangleMeasures
			? null
			: (node.construction?.checks.find((c) => c.kind === 'mesure_segment') ?? null)
	);
	/** Une case à taper sous la figure (angle ou segment) : la réponse finit par `mesure(n)` */
	let typed = $derived(
		measureCheck !== null || segmentMeasure !== null || triangleMeasures !== null
	);
	let measured = $derived(
		typed ? splitMeasuredAnswers(answer?.value ?? '', triangleMeasures?.measures.length ?? 1) : null
	);
	/** Les mesures tapées, une par case (null : case vide) */
	let typedMeasures = $derived(measured?.measures ?? []);
	/** Outil n° 97 : le texte tapé dans chaque case de mesure, virgule comprise */
	let measureTexts = $state<Record<number, string>>({});
	let typedMeasure = $derived(typedMeasures[0] ?? null);
	/**
	 * Outil n° 97 : la règle graduée ne sert qu'à mesurer (le triangle ne s'en sert pas) :
	 * posée sans rien régler, les segments ne s'arrêtent pas sur ses graduations. Énoncé
	 * masqué (triangle inconnu) : la règle garde son rôle de construction
	 */
	let measuringRuler = $derived(
		triangleMeasures?.triangle
			? !triangleTools(triangleMeasures.triangle, Boolean(node.header.grid)).includes('regle')
			: false
	);
	/** Rapporteur déjà posé (lot 8, § 23) : figé, aucun outil ; l'élève tape seulement la mesure */
	let posedMeasure = $derived(measureCheck?.posed === true);
	/** L'élève peut-il tracer ? (pas quand le rapporteur est déjà posé) */
	let drawable = $derived(interactive && !posedMeasure);
	let objects = $derived(
		parseConstructionAnswer(typed ? (measured?.drawn ?? '') : (answer?.value ?? '')) ?? []
	);
	let lines = $derived(objects.filter(isDrawnLine));
	/** Demi-droites tracées (outil n° 85) */
	let rays = $derived(objects.filter(isDrawnRay));
	let placedPoints = $derived(objects.filter(isDrawnPoint));
	let circles = $derived(objects.filter(isDrawnCircle));
	/** Arcs du compas (outil n° 84) */
	let arcs = $derived(objects.filter(isDrawnArc));
	/** Cercles du report, dessinés comme ceux du compas */
	let reports = $derived(
		objects.filter(isDrawnReport).map((r) => ({
			cx: r.cx,
			cy: r.cy,
			radius: Math.hypot(r.bx - r.ax, r.by - r.ay)
		}))
	);
	/** Repères du rapporteur (lot 5) : des points, où le segment s'aimante */
	let marks = $derived(objects.filter(isDrawnRepere));
	// Plus de saisie (Valider, correction) ou autre bloc : le départ en attente disparaît
	let mine = $derived(drawable && pending?.node === node ? pending : null);
	let drawing: Drawing = $derived({
		objects,
		start: mine?.at ?? null,
		...(mine?.guide && { guide: mine.guide }),
		...(mine?.span && { span: mine.span }),
		...(mine?.protractor && { protractor: mine.protractor }),
		...(mine?.arc && { arc: mine.arc })
	});
	/** Règle graduée posée (la dernière de la réponse), tant que l'élève trace */
	let ruler = $derived(drawable ? currentRuler(drawing) : null);
	/** Longueur de la règle (cm) : celle du refus à la publication (`rulerLengthOf`) */
	let rulerLength = $derived(rulerLengthOf(node.header.window));
	/** Longueur (mm) du dernier segment tracé le long de la règle (ou rayon du dernier cercle) */
	let rulerMm = $derived(rulerSegmentMm(drawing, rulerLength));
	let corrected = $derived(answer?.isCorrect === false || showSolution);
	let checks = $derived(node.construction?.checks ?? []);
	/** Question d'arcs (outil n° 84) : le Compas trace des arcs */
	let arcCheck = $derived(checks.some((c) => c.kind === 'arc'));
	/** Pavé en perspective (outil n° 102) : le segment se trace en trait plein ou en tirets */
	let paveCheck = $derived(checks.some((c) => c.kind === 'pave'));
	let dashedStroke = $derived(paveCheck && dashedChoice?.node === node && dashedChoice.dashed);
	let tools = $derived<ConstructionTool[]>(node.construction?.tools ?? ['droite']);
	/** Palette au compas sans segment : le cercle de rayon donné en cm (PR 3) */
	/**
	 * Outil n° 38 : la règle graduée marque un point (le milieu), sans Segment dans la
	 * palette ; ‹ › y déplacent le point, quel que soit l'outil choisi (revue)
	 */
	let rulerMarksPoint = $derived(
		tools.includes('regle') && tools.includes('point') && !tools.includes('segment')
	);
	let compassOnly = $derived(
		tools.includes('compas') && !tools.includes('segment') && !rulerMarksPoint
	);
	/** Outil de départ : celui de la vérification s'il est dans la palette (le point, le segment) */
	let firstTool = $derived.by((): ConstructionTool => {
		// Cercle de rayon donné en cm (PR 3) : on pose la règle avant d'ouvrir le compas
		if (compassOnly && tools.includes('regle')) return 'regle';
		const own = checks[0] ? CHECK_TOOL[checks[0].kind] : null;
		return own && tools.includes(own) ? own : (tools[0] ?? 'droite');
	});
	let tool = $derived(chosen?.node === node ? chosen.tool : firstTool);
	/**
	 * Le trait que mène la règle : le cercle au compas (PR 3 ; ou le Compas choisi
	 * dans une palette qui a aussi le segment, triangle coté en cm), sinon le segment
	 */
	let rulerShape = $derived<RulerShape>(
		compassOnly || (tools.includes('compas') && tool === 'compas')
			? 'cercle'
			: // Outil n° 38 : le milieu marqué au Point sur la règle
				tool === 'point' || rulerMarksPoint
				? 'point'
				: 'segment'
	);
	/** Palette avec équerre ou compas : aimantation des instruments (hors quadrillage) */
	let instruments = $derived(tools.some((t) => INSTRUMENT_TOOLS.includes(t)));
	/** Report : ce qu'attend le prochain toucher (dont : reprendre Report pour une autre longueur) */
	let reportHint = $derived.by(() => {
		if (!interactive) return '';
		if (posedMeasure) return 'Lis la mesure sur le rapporteur, puis tape-la sous la figure.';
		// Outil n° 82 : le pot de peinture
		if (tool === 'colorier') {
			return 'Touche l’intérieur d’une zone fermée pour la colorier ; touche-la encore pour la décolorier.';
		}
		// Outil n° 84 : le compas d'une question d'arcs
		if (arcCheck && tool === 'compas') {
			if (drawing.arc) {
				return 'Tourne le compas : glisse le doigt (ou la souris) dans le sens de l’arc, ou touche ↺ ↻, puis touche le point où il finit. Un tour complet trace le cercle.';
			}
			if (drawing.start) return 'Touche le point où commence l’arc, pour ouvrir le compas.';
			return 'Touche où piquer le compas : le centre de l’arc.';
		}
		if (tool === 'rapporteur') {
			if (drawing.protractor && measureCheck) {
				return 'Lis la mesure sur le rapporteur, puis tape-la sous la figure. Pour le reposer, touche Rapporteur.';
			}
			if (drawing.protractor) {
				return 'Touche le bord du rapporteur pour placer un repère, ‹ › pour l’ajuster. Pour le reposer, touche Rapporteur.';
			}
			if (drawing.start) return 'Touche un point du côté, pour y poser la base du rapporteur.';
			return 'Touche où piquer le centre du rapporteur.';
		}
		if (tool === 'regle') {
			if (drawing.start && rulerShape === 'cercle')
				return 'Touche un point dans la direction où ouvrir le compas, pour y poser la règle.';
			if (drawing.start)
				return 'Touche un point dans la direction du segment, pour y poser la règle.';
			if (ruler && rulerShape === 'cercle') {
				return 'Règle posée : touche Compas pour l’ouvrir sur la règle. Pour la reposer, touche où mettre le 0.';
			}
			// Outil n° 38 : le milieu se marque au Point sur une graduation
			if (ruler && rulerMarksPoint) {
				return 'Règle posée : touche Point pour marquer une graduation. Pour la reposer, touche où mettre le 0.';
			}
			// Segment à mesurer (n° 26), ou mesure après un triangle (outil n° 97)
			if (ruler && (segmentMeasure || measuringRuler)) {
				return 'Règle posée : lis la longueur du segment, puis tape-la sous la figure. Pour la reposer, touche où mettre le 0.';
			}
			// Triangle coté en cm : le compas s'ouvre sur la règle ; avec l'angle (rapporteur), le
			// côté se trace aussi le long de la règle (revue de #2658), comme au rectangle sans
			// équerre (O à 3 cm, D à 6 cm de B)
			if (ruler && tools.includes('compas')) {
				// Figure composée (outil n° 45) : une étape peut tracer le long de la règle
				return tools.includes('rapporteur') ||
					checks.some(isDiagonalRectangleCheck) ||
					checks.some((c) => c.kind === 'losange') ||
					isCompositeFigure(checks)
					? 'Règle posée : touche Compas pour l’ouvrir sur la règle, ou Segment pour tracer le long de la règle. Pour la reposer, touche où mettre le 0.'
					: 'Règle posée : touche Compas pour l’ouvrir sur la règle. Pour la reposer, touche où mettre le 0.';
			}
			if (ruler) {
				return 'Règle posée : touche Segment pour tracer le long de la règle. Pour la reposer, touche où mettre le 0.';
			}
			return 'Touche où mettre le 0 de la règle.';
		}
		if (tool === 'segment' && ruler) {
			return 'Trace le segment le long de la règle : son bout s’arrête sur une graduation, ‹ › pour l’ajuster d’un millimètre.';
		}
		if (tool === 'point' && ruler) {
			return 'Marque le point sur une graduation de la règle, ‹ › pour l’ajuster d’un millimètre.';
		}
		if (tool === 'compas' && ruler && rulerShape === 'cercle') {
			return 'Pique le compas au 0 de la règle, puis ouvre-le sur une graduation, ‹ › pour l’ajuster d’un millimètre.';
		}
		if (tool !== 'report') return '';
		if (drawing.span) return 'Touche où piquer le compas. Pour une autre longueur, touche Report.';
		return 'Touche les deux bouts de la longueur à reporter.';
	});
	let hintText = $derived(interactive && hint?.node === node ? hint.text : reportHint);
	/** Figure de travail : traits gris une fois la saisie finie, jamais de verdict */
	let workDone = $derived(node.construction?.work === true && answer !== undefined && !interactive);
	/** Droite à construire (lot 3) : sur quadrillage, tous ses outils vont aux nœuds */
	let lineCheck = $derived(checks.some((c) => c.kind === 'droite'));
	/** Outil n° 1 : la droite et le cercle images d'un symétrique se tracent aux nœuds */
	let symmetryImage = $derived(
		(tool === 'droite' || tool === 'compas') && checks.some((c) => c.kind === 'symetrique')
	);
	/** Quadrillage + segment ou point (ou droite à construire) : touchers sur les nœuds (sinon aimantation sur les points) */
	let grid = $derived(
		tool === 'segment' ||
			tool === 'point' ||
			tool === 'demidroite' ||
			lineCheck ||
			arcCheck ||
			symmetryImage
			? node.header.grid
			: // Outil n° 85 : figure composée sur quadrillage, la droite (AB) aussi aux nœuds
				isCompositeFigure(checks)
				? node.header.grid
				: null
	);
	/**
	 * Figure composée (outil n° 45) : les étapes de la correction, chacune avec ses points
	 * (ceux construits aux étapes d'avant, du côté où l'élève a tracé) ; null sinon
	 */
	let compositeCorrection = $derived.by((): CompositeStep[] | null => {
		if (!corrected || !isCompositeFigure(checks)) return null;
		try {
			return compositeSteps(checks, node.source, tools, objects);
		} catch (error) {
			// Figure qui ne se construit pas (la garde de l'auteur l'aurait refusée) : la
			// correction d'ensemble, et l'erreur dans la console (revue)
			console.error('Figure composée : correction impossible', error);
			return null;
		}
	});
	/** Ce que dessine la correction : la figure entière, ou chaque étape d'une figure composée */
	interface CorrectionStep {
		checks: ConstructionCheck[];
		points: ReadonlyMap<string, Position>;
		shapes: FigureShapes;
		expected: ExpectedPoints | undefined;
	}
	function correctionSteps(
		scene: FigureScene,
		allPoints: ReadonlyMap<string, Position>
	): CorrectionStep[] {
		if (compositeCorrection) {
			return compositeCorrection.map((step) => ({
				checks: [step.check],
				points: step.points,
				shapes: step.shapes,
				expected: step.expected
			}));
		}
		return [
			{
				checks,
				points: allPoints,
				shapes: figureShapes(scene, node.header),
				expected: expectedOf()
			}
		];
	}
	/** Outil n° 102 : les noms des sommets du fond (F, G, H), écrits à la correction */
	let paveLabels = $derived.by(() => {
		const check = checks.find((c) => c.kind === 'pave');
		if (!corrected || !check) return [];
		try {
			return paveBackLabels(check, constructionPositions(node.source));
		} catch {
			return [];
		}
	});
	/** Points à placer, montrés à la correction (calculés à part : jamais aimantés) */
	let pointSolutions = $derived.by((): PointSolution[] => {
		if (!corrected || !checks.some((c) => c.kind === 'point' || c.kind === 'point_sur')) return [];
		if (compositeCorrection) {
			return compositeCorrection.flatMap((step): PointSolution[] => {
				const { check } = step;
				if (check.kind === 'point') {
					return solutionPoints([check], step.expected, step.points, {
						grid: Boolean(node.header.grid)
					});
				}
				// Outil n° 85 : un nœud qui remplit la condition (`compositeSteps`)
				const at = check.kind === 'point_sur' ? step.expected.positions.get(check.name) : undefined;
				return at && check.kind === 'point_sur' ? [{ name: check.name, at }] : [];
			});
		}
		try {
			return solutionPoints(
				checks,
				constructionExpected(node.source),
				constructionPositions(node.source),
				{ grid: Boolean(node.header.grid) }
			);
		} catch {
			// Figure qui ne se construit pas : l'erreur est celle de la figure
			return [];
		}
	});
	/** Droites et points attendus (droite à construire, lot 3) ; rien si la figure ne se construit pas */
	function expectedOf(): ExpectedPoints | undefined {
		try {
			return constructionExpected(node.source);
		} catch {
			return undefined;
		}
	}
	/** Curseur clavier sur le quadrillage (nœud), affiché quand la zone a le focus */
	let cursor = $state.raw<Position | null>(null);

	function apply(next: Drawing) {
		pending =
			next.start || next.guide || next.span || next.protractor || next.arc
				? {
						node,
						at: next.start,
						guide: next.guide ?? null,
						span: next.span ?? null,
						protractor: next.protractor ?? null,
						arc: next.arc ?? null
					}
				: null;
		hint = null;
		if (next.objects !== drawing.objects) {
			answer?.onChange(
				triangleMeasures
					? serializeMeasuredAnswers(next.objects, typedMeasures)
					: typed
						? serializeMeasuredAnswer(next.objects, typedMeasure)
						: serializeConstructionAnswer(next.objects)
			);
		}
	}

	/** « Au degré près » : une virgule a été tapée (lot 6), liée au bloc */
	let measureHint = $state.raw<{ node: FigureNode; index: number } | null>(null);

	/**
	 * Mesure tapée (lot 6) : chiffres seulement, trois au plus ; vide = rien de
	 * tapé. Une virgule ou un point : les chiffres d'avant, et la consigne (revue)
	 */
	function typeMeasure(event: Event & { currentTarget: HTMLInputElement }) {
		const raw = event.currentTarget.value;
		const decimal = /[,.]/.test(raw);
		measureHint = decimal ? { node, index: 0 } : null;
		const digits = raw.split(/[,.]/)[0].replace(/\D/g, '').slice(0, 3);
		event.currentTarget.value = digits;
		answer?.onChange(serializeMeasuredAnswer(objects, digits === '' ? null : Number(digits)));
	}

	/**
	 * Outil n° 97 : la mesure tapée dans la case `index`. Longueur : chiffres et une
	 * virgule (le point devient virgule), deux décimales au plus ; angle : chiffres
	 * seulement, comme `typeMeasure`. Vide = rien de tapé.
	 */
	function typeTriangleMeasure(
		event: Event & { currentTarget: HTMLInputElement },
		index: number,
		length: boolean
	) {
		const raw = event.currentTarget.value;
		let text: string;
		if (length) {
			const [whole = '', ...rest] = raw.replace(/\./g, ',').split(',');
			const decimals = rest.join('').replace(/\D/g, '').slice(0, 2);
			text = whole.replace(/\D/g, '').slice(0, 3) + (rest.length > 0 ? `,${decimals}` : '');
			measureHint = null;
		} else {
			measureHint = /[,.]/.test(raw) ? { node, index } : null;
			text = raw.split(/[,.]/)[0].replace(/\D/g, '').slice(0, 3);
		}
		event.currentTarget.value = text;
		measureTexts[index] = text;
		// Une case par mesure, même si la réponse gardée est illisible (jamais de trou)
		const count = triangleMeasures?.measures.length ?? 1;
		const next = Array.from({ length: count }, (_, i) => typedMeasures[i] ?? null);
		next[index] = measureOfText(text);
		answer?.onChange(serializeMeasuredAnswers(objects, next));
	}

	/** Le nombre d'un texte de case (« 3,4 », « 3, ») ; null si aucun chiffre */
	function measureOfText(text: string): number | null {
		const value = text.replace(',', '.').replace(/\.$/, '');
		return /\d/.test(value) ? Number(value) : null;
	}

	/**
	 * Une mesure dans sa case : le texte tapé tant qu'il dit le nombre de la réponse
	 * (« 3, » ou « 3,0 » gardent leur virgule), sinon le nombre à la française (3,4)
	 */
	function shownMeasure(index: number): string {
		const value = typedMeasures[index];
		const text = measureTexts[index];
		if (text !== undefined && measureOfText(text) === (value ?? null)) return text;
		return value === null || value === undefined ? '' : String(value).replace('.', ',');
	}

	/** Rayon du rapporteur à poser (unités de la figure), choisi par l'écran au premier toucher */
	let protractorRadius = $state(3);

	function tapAt(position: Position) {
		if (!drawable) return;
		apply(
			addTap(drawing, position, tool, {
				protractorRadius,
				arcs: arcCheck,
				dashed: dashedStroke
			})
		);
	}

	/** ‹ › et flèches : décaler le repère du rapporteur */
	function nudge(delta: number) {
		if (!drawable) return;
		apply(nudgeMark(drawing, delta));
	}

	function flip() {
		if (!drawable) return;
		apply(flipProtractor(drawing));
	}

	/** ‹ › et flèches : décaler d'un millimètre le bout du segment le long de la règle */
	function nudgeRuler(delta: number) {
		// Segment à mesurer (n° 26) : rien à tracer, la règle seule
		if (!drawable || segmentMeasure || measuringRuler) return;
		apply(
			nudgeRulerEnd(drawing, delta, {
				rulerLength,
				window: node.header.window,
				shape: rulerShape
			})
		);
	}

	function flipTheRuler() {
		if (!drawable) return;
		apply(flipRuler(drawing));
	}

	/** Clavier, la règle ayant le focus : flèches = ±1 mm, Maj + flèches = ±1 cm */
	function handleRulerKey(event: KeyboardEvent) {
		const step = event.shiftKey ? 10 : 1;
		const delta =
			event.key === 'ArrowRight' || event.key === 'ArrowUp'
				? step
				: event.key === 'ArrowLeft' || event.key === 'ArrowDown'
					? -step
					: 0;
		if (delta === 0) return;
		event.preventDefault();
		nudgeRuler(delta);
	}

	/**
	 * La règle posée, à l'écran : son 0, sa rotation (degrés SVG), à l'échelle de
	 * la figure (ADR 0036 : une grande graduation par unité)
	 */
	function rulerOnScreen(posed: DrawnRegle, scene: FigureScene, width: number, height: number) {
		const transformer = createTransformer(scene.viewport, width, height);
		const o = transformer.mathToSvg(posed.ox, posed.oy);
		const u = rulerDirection(posed);
		const b = transformer.mathToSvg(posed.ox + u.x, posed.oy + u.y);
		const rotation = (Math.atan2(b.y - o.y, b.x - o.x) * 180) / Math.PI;
		return {
			x: o.x,
			y: o.y,
			rotation,
			pixelsPerUnit: Math.hypot(b.x - o.x, b.y - o.y),
			mirrored: posed.sens === -1
		};
	}

	/**
	 * Rayon du rapporteur : une part de la fenêtre, le même que celui du refus à la
	 * publication (`protractorRadiusOf`, décision de David, § 18)
	 */
	function radiusFor(scene: FigureScene): number {
		return protractorRadiusOf(scene.viewport);
	}

	/** Le rapporteur posé, à l'écran : centre, rotation (degrés SVG), échelle du dessin */
	function protractorOnScreen(
		protractor: PosedProtractor,
		scene: FigureScene,
		width: number,
		height: number
	) {
		const transformer = createTransformer(scene.viewport, width, height);
		const c = transformer.mathToSvg(protractor.center.x, protractor.center.y);
		const b = transformer.mathToSvg(protractor.base.x, protractor.base.y);
		const along = (Math.atan2(b.y - c.y, b.x - c.x) * 180) / Math.PI;
		// Le corps du dessin est du côté trigonométrique de sa base ; retourné : un demi-tour
		const rotation = protractor.sens === 1 ? along : along + 180;
		const pixelsPerUnit = (protractor.radius * transformer.scaleX) / PROTRACTOR_RADIUS;
		return { x: c.x, y: c.y, rotation, pixelsPerUnit };
	}

	/** Clavier, le rapporteur ayant le focus : flèches = ±1°, Maj + flèches = ±10° */
	function handleProtractorKey(event: KeyboardEvent) {
		const step = event.shiftKey ? 10 : 1;
		const delta =
			event.key === 'ArrowRight' || event.key === 'ArrowUp'
				? step
				: event.key === 'ArrowLeft' || event.key === 'ArrowDown'
					? -step
					: 0;
		if (delta === 0) return;
		event.preventDefault();
		nudge(delta);
	}

	/** Repère du rapporteur à l'écran : un petit trait dans l'axe du centre */
	function markTick(
		mark: (typeof marks)[number],
		scene: FigureScene,
		width: number,
		height: number
	) {
		const transformer = createTransformer(scene.viewport, width, height);
		const at = repereAt(mark);
		const c = transformer.mathToSvg(mark.vx, mark.vy);
		const m = transformer.mathToSvg(at.x, at.y);
		const length = Math.hypot(m.x - c.x, m.y - c.y);
		if (length === 0) return null;
		const u = { x: (m.x - c.x) / length, y: (m.y - c.y) / length };
		return { x1: m.x - u.x * 5, y1: m.y - u.y * 5, x2: m.x + u.x * 8, y2: m.y + u.y * 8 };
	}

	/** Arc codé de l'angle à la correction, et sa mesure écrite au milieu */
	const ANGLE_ARC_SVG = 30;

	function angleArc(
		arc: NonNullable<ReturnType<typeof solutionAngle>>,
		scene: FigureScene,
		width: number,
		height: number
	) {
		const transformer = createTransformer(scene.viewport, width, height);
		const c = transformer.mathToSvg(arc.center.x, arc.center.y);
		const unit = (p: Position) => {
			const q = transformer.mathToSvg(p.x, p.y);
			const length = Math.hypot(q.x - c.x, q.y - c.y);
			return { x: (q.x - c.x) / length, y: (q.y - c.y) / length };
		};
		const u = unit(arc.from);
		const v = unit(arc.to);
		const r = ANGLE_ARC_SVG;
		// Sens trigonométrique à l'écran (y vers le bas) : arc SVG de sens 0
		const sweep = arc.sens === 1 ? 0 : 1;
		const d = `M ${c.x + u.x * r} ${c.y + u.y * r} A ${r} ${r} 0 0 ${sweep} ${c.x + v.x * r} ${c.y + v.y * r}`;
		const mid = { x: u.x + v.x, y: u.y + v.y };
		const midLength = Math.hypot(mid.x, mid.y) || 1;
		const label = {
			x: c.x + (mid.x / midLength) * (r + 16),
			y: c.y + (mid.y / midLength) * (r + 16)
		};
		return { d, label, text: `${arc.measure}°` };
	}

	/** Écart (px) entre le segment mesuré et sa longueur écrite à la correction */
	const SEGMENT_LABEL_SVG = 14;

	/**
	 * Longueur du segment mesuré à la correction (n° 26) : au milieu de [AB], du
	 * côté opposé au corps de la règle posée en A (local y > 0 de `Ruler`)
	 */
	function segmentLabel(
		segment: { from: Position; to: Position },
		scene: FigureScene,
		width: number,
		height: number
	): Position {
		const transformer = createTransformer(scene.viewport, width, height);
		const a = transformer.mathToSvg(segment.from.x, segment.from.y);
		const b = transformer.mathToSvg(segment.to.x, segment.to.y);
		const length = Math.hypot(b.x - a.x, b.y - a.y) || 1;
		const u = { x: (b.x - a.x) / length, y: (b.y - a.y) / length };
		// Corps de la règle : la normale (-u.y, u.x) ; la longueur de l'autre côté
		return {
			x: (a.x + b.x) / 2 + u.y * SEGMENT_LABEL_SVG,
			y: (a.y + b.y) / 2 - u.x * SEGMENT_LABEL_SVG
		};
	}

	/**
	 * Demi-angle d'une bissectrice à la correction (lot 9) : son arc, et un petit
	 * trait en travers (le même signe sur les deux demi-angles), en SVG
	 */
	function halfAngleCodage(
		center: Position,
		from: Position,
		to: Position,
		sens: 1 | -1,
		scene: FigureScene,
		width: number,
		height: number
	) {
		const arc = angleArc({ center, from, to, sens, measure: 0 }, scene, width, height);
		const transformer = createTransformer(scene.viewport, width, height);
		const c = transformer.mathToSvg(center.x, center.y);
		const unit = (p: Position) => {
			const q = transformer.mathToSvg(p.x, p.y);
			const length = Math.hypot(q.x - c.x, q.y - c.y);
			return { x: (q.x - c.x) / length, y: (q.y - c.y) / length };
		};
		const u = unit(from);
		const v = unit(to);
		const mid = { x: u.x + v.x, y: u.y + v.y };
		const length = Math.hypot(mid.x, mid.y) || 1;
		const m = { x: mid.x / length, y: mid.y / length };
		const r = ANGLE_ARC_SVG;
		const tick = {
			x1: c.x + m.x * (r - 5),
			y1: c.y + m.y * (r - 5),
			x2: c.x + m.x * (r + 5),
			y2: c.y + m.y * (r + 5)
		};
		return { d: arc.d, tick };
	}

	/** Outil n° 102 : trait plein ou tirets pour les prochains segments */
	function selectStroke(dashed: boolean) {
		dashedChoice = { node, dashed };
	}

	function selectTool(next: ConstructionTool) {
		chosen = { node, tool: next };
		apply(cancelPending(drawing));
	}

	/** Équerre : la droite à longer */
	function chooseLine(guide: StraightTrait) {
		if (!drawable) return;
		apply(chooseGuide(drawing, guide));
	}

	/** Traits visibles : ceux de la figure et ceux de l'élève */
	function traitsOf(scene: FigureScene): Trait[] {
		return [...figureShapes(scene, node.header).traits, ...traitsOfObjects(objects)];
	}

	/**
	 * Bouts des segments de la figure qui ne sont pas des points nommés : le
	 * report y prend l'écartement d'une longueur donnée (lot 4)
	 */
	function segmentEnds(scene: FigureScene): Position[] {
		const named = [...namedPointPositions(scene).values()];
		const ends: Position[] = [];
		for (const s of figureShapes(scene, node.header).segments) {
			for (const p of [s.a, s.b]) {
				const known = [...named, ...ends].some((q) => Math.hypot(p.x - q.x, p.y - q.y) < 1e-9);
				if (!known) ends.push(p);
			}
		}
		return ends;
	}

	/** Ce sur quoi les instruments s'aimantent ; intersections dans la fenêtre seulement */
	function snapTargets(scene: FigureScene): SnapTargets {
		const traits = traitsOf(scene);
		const { xMin, xMax, yMin, yMax } = scene.viewport;
		return {
			// Repères du rapporteur : le côté de l'angle se trace jusqu'à eux (lot 5)
			points: [...namedPointPositions(scene).values(), ...placedPoints, ...marks.map(repereAt)],
			// Bouts des segments (figure, élève : deux côtés finis au même endroit se rejoignent),
			// au rang des intersections : le plus proche du toucher l'emporte (revue du lot 4)
			ends: [
				...segmentEnds(scene),
				...lines
					.filter((l) => l.kind === 'segment')
					.flatMap((l) => [
						{ x: l.x1, y: l.y1 },
						{ x: l.x2, y: l.y2 }
					])
			],
			// Marge de `isInFrame` : une intersection construite sur le bord reste atteignable (revue)
			intersections: intersectionsOf(traits).filter((p) =>
				isInFrame(p, { xMin, xMax, yMin, yMax })
			),
			traits
		};
	}

	const TOOL_LABELS: Record<ConstructionTool, string> = {
		droite: 'Règle',
		segment: 'Segment',
		point: 'Point',
		equerre: 'Équerre',
		compas: 'Compas',
		report: 'Report',
		rapporteur: 'Rapporteur',
		regle: 'Règle graduée',
		colorier: 'Colorier',
		// Outil n° 86 : jamais dans cette vue (`FigureCodesView`)
		noms: 'Noms',
		codes: 'Codes',
		demidroite: 'Demi-droite'
	};

	/**
	 * Un événement du pointeur en coordonnées de la figure, et le rayon d'aimantation
	 * (unités de la figure) ; null hors d'un élément SVG
	 */
	function pointerToMath(
		event: MouseEvent,
		scene: FigureScene,
		width: number,
		height: number
	): { math: Position; radius: number } | null {
		const target = event.currentTarget;
		if (!(target instanceof SVGGraphicsElement)) return null;
		const matrix = target.getScreenCTM();
		if (!matrix) return null;
		const local = new DOMPoint(event.clientX, event.clientY).matrixTransform(matrix.inverse());
		const transformer = createTransformer(scene.viewport, width, height);
		// Rayon à l'écran → unités de la fenêtre (échelle d'affichage) → unités de la figure
		const radius = SNAP_RADIUS_PX / Math.abs(matrix.a) / transformer.scaleX;
		return { math: transformer.svgToMath(local.x, local.y), radius };
	}

	/**
	 * Outil n° 84 : la mine du compas suit le pointeur (souris qui survole, doigt qui
	 * glisse : l'iPhone n'a pas de survol, la zone ne fait alors pas défiler la page)
	 */
	function handlePointerMove(
		event: PointerEvent,
		scene: FigureScene,
		width: number,
		height: number
	) {
		if (!drawable || !drawing.arc) return;
		const at = pointerToMath(event, scene, width, height);
		if (at) apply(trackArc(drawing, at.math));
	}

	/** Toucher (doigt, souris) : coordonnées de la fenêtre, puis de la figure */
	function handleTap(event: MouseEvent, scene: FigureScene, width: number, height: number) {
		const at = pointerToMath(event, scene, width, height);
		if (!at) return;
		const { math, radius } = at;
		// Outil n° 82 : le pot de peinture vise une zone, jamais aimanté
		if (tool === 'colorier') {
			tapAt(math);
			return;
		}
		// Outil n° 84 : l'arrivée de l'arc, aimantée sur le cercle (nœud, point de la figure)
		if (tool === 'compas' && drawing.arc) {
			const targets = grid ? null : snapTargets(scene);
			const candidates = targets
				? [...targets.points, ...targets.intersections]
				: grid
					? gridNodesNear(math, grid, radius, scene.viewport, node.header.paper)
					: [];
			const end = snapArcEnd(drawing.arc, math, candidates, radius);
			if (cursor) cursor = end;
			tapAt(end);
			return;
		}
		// Reprendre un arc levé en chemin : le départ va au bout (ou sur le cercle) d'un arc de ce centre
		if (arcCheck && tool === 'compas' && drawing.start) {
			const resumed = resumeArcStart(drawing.start, math, objects, radius);
			if (resumed) {
				if (cursor) cursor = resumed;
				tapAt(resumed);
				return;
			}
		}
		if (grid) {
			// Équerre (droite à construire sur quadrillage) : d'abord la droite à longer
			if (tool === 'equerre' && !drawing.guide) {
				const guide = straightAt(math, traitsOf(scene), radius);
				if (guide) chooseLine(guide);
				else if (interactive) hint = { node, text: 'Touche d’abord une droite.' };
				return;
			}
			const nearest = snapToGrid(math, grid, scene.viewport, node.header.paper);
			// Le curseur clavier (s'il est là) suit le dernier toucher
			if (cursor) cursor = nearest;
			tapAt(nearest);
			return;
		}
		if (!instruments) {
			tapAt(snapTap(math, namedPointPositions(scene), radius));
			return;
		}
		// Rapporteur posé : le toucher vise une graduation (jamais aimanté)
		if (tool === 'rapporteur' && drawing.protractor) {
			if (markDegree(drawing.protractor, math) === null) {
				if (interactive) {
					hint = { node, text: 'Touche du côté des graduations, ou touche Retourner.' };
				}
				return;
			}
			tapAt(math);
			return;
		}
		if (tool === 'rapporteur') protractorRadius = radiusFor(scene);
		const targets = snapTargets(scene);
		// Règle posée : le départ va d'abord à un point (A, le 0) ; le bout, sur le bord de la
		// règle, à la graduation du mm la plus proche avant tout point (revue de #2485 : sinon
		// A, tout proche, avale les petites longueurs)
		if ((tool === 'segment' || tool === 'compas') && ruler && !measuringRuler) {
			const onRuler = rulerGraduationNear(math, ruler, rulerLength, radius, scene.viewport);
			const onPoint = snapInstrument(
				math,
				{ points: targets.points, intersections: [], traits: [] },
				radius
			);
			// Bout d'un segment : tout croisement de traits (arcs, droites, segments ; par exemple deux
			// arcs du triangle coté en cm) passe avant la graduation de la dernière règle posée, sauf
			// au départ (revue de #2658)
			const start = drawing.start;
			const crossing =
				tool === 'segment' && start
					? snapInstrument(
							math,
							{
								points: [],
								intersections: targets.intersections.filter(
									(p) => Math.hypot(p.x - start.x, p.y - start.y) > radius
								),
								traits: []
							},
							radius
						)
					: null;
			const first = start ? (crossing ?? onRuler ?? onPoint) : (onPoint ?? onRuler);
			tapAt(first ?? snapWithInstruments(math, targets, radius));
			return;
		}
		// Outil n° 38 : règle posée, le Point marque une graduation (le milieu de [AB])
		if (tool === 'point' && ruler) {
			const onRuler = rulerGraduationNear(math, ruler, rulerLength, radius, scene.viewport);
			tapAt(onRuler ?? snapWithInstruments(math, targets, radius));
			return;
		}
		if (tool === 'equerre' && !drawing.guide) {
			const guide = straightAt(math, targets.traits, radius);
			if (guide) chooseLine(guide);
			else if (interactive) hint = { node, text: 'Touche d’abord une droite.' };
			return;
		}
		tapAt(snapWithInstruments(math, targets, radius));
	}

	const ARROWS: Record<string, [number, number]> = {
		ArrowLeft: [-1, 0],
		ArrowRight: [1, 0],
		ArrowUp: [0, 1],
		ArrowDown: [0, -1]
	};

	/** Clavier sur le quadrillage : flèches = nœud voisin (dans la fenêtre), Entrée / Espace = toucher */
	function handleGridKey(event: KeyboardEvent, scene: FigureScene) {
		if (!grid) return;
		const at =
			cursor ??
			snapToGrid(
				{
					x: (scene.viewport.xMin + scene.viewport.xMax) / 2,
					y: (scene.viewport.yMin + scene.viewport.yMax) / 2
				},
				grid,
				scene.viewport,
				node.header.paper
			);
		if (event.key === 'Enter' || event.key === ' ') {
			event.preventDefault();
			cursor = at;
			tapAt(at);
			return;
		}
		const move = ARROWS[event.key];
		if (!move) return;
		event.preventDefault();
		// Outil 111 : sur papier triangulaire, haut / bas = la rangée voisine
		const next = latticeNeighbor(at, move, grid, node.header.paper);
		const { xMin, xMax, yMin, yMax } = scene.viewport;
		cursor = next.x >= xMin && next.x <= xMax && next.y >= yMin && next.y <= yMax ? next : at;
		// Outil n° 84 : la mine du compas suit le curseur clavier
		if (drawing.arc) apply(trackArc(drawing, cursor));
	}

	/** Focus au clavier seulement (un clic donne aussi le focus : pas de curseur au centre) */
	function focusGrid(event: FocusEvent, scene: FigureScene) {
		if (!grid || cursor) return;
		if (event.currentTarget instanceof Element && !event.currentTarget.matches(':focus-visible')) {
			return;
		}
		const { xMin, xMax, yMin, yMax } = scene.viewport;
		cursor = snapToGrid(
			{ x: (xMin + xMax) / 2, y: (yMin + yMax) / 2 },
			grid,
			scene.viewport,
			node.header.paper
		);
	}

	/** Annonce du lecteur d'écran : nœud du curseur (quadrillage), départ ou droite choisis */
	let gridStatus = $derived.by(() => {
		if (hintText) return hintText;
		if (!cursor) {
			if (drawing.guide) return 'Équerre : droite choisie, touche un point';
			if (drawing.arc) return `Compas : arc de ${Math.round(Math.abs(drawing.arc.sweep))} degrés`;
			if (drawing.start && tool === 'compas') return 'Compas : centre choisi';
			if (drawing.start && tool === 'report')
				return 'Report : premier point de l’écartement choisi';
			if (drawing.span && tool === 'report') return 'Report : écartement pris, touche un centre';
			if (drawing.protractor) {
				const last = marks.at(-1);
				return last ? `Rapporteur posé, repère à ${last.deg}` : 'Rapporteur posé';
			}
			if (drawing.start && tool === 'rapporteur') return 'Rapporteur : centre choisi';
			if (drawing.start && tool === 'regle') return 'Règle : 0 choisi';
			if (ruler) {
				if (rulerMm === null) return 'Règle posée';
				if (rulerShape === 'point') return `Règle posée, point à ${formatLength(rulerMm, 'cm-mm')}`;
				return rulerShape === 'cercle'
					? `Règle posée, compas ouvert à ${formatLength(rulerMm, 'cm-mm')}`
					: `Règle posée, segment de ${formatLength(rulerMm, 'cm-mm')}`;
			}
			return drawing.start ? 'Départ choisi' : '';
		}
		const count = tool === 'point' ? placedPoints.length : lines.length + rays.length;
		const plural = count > 1 ? 's' : '';
		const what =
			tool === 'point' ? `point${plural} placé${plural}` : `trait${plural} tracé${plural}`;
		// Outil 111 : sur papier triangulaire, la rangée (l'ordonnée n'est pas un nombre rond)
		const where =
			grid && isTriangularPaper(node.header.paper)
				? `Point ${Math.round(cursor.x * 100) / 100}, rangée ${Math.round(cursor.y / (grid.x * (Math.sqrt(3) / 2)))}`
				: `Nœud ${cursor.x} ; ${cursor.y}`;
		return `${where}${drawing.start ? ', départ choisi' : ''}, ${count} ${what}`;
	});

	function handlePointKey(event: KeyboardEvent, position: Position, scene: FigureScene) {
		if (event.key !== 'Enter' && event.key !== ' ') return;
		event.preventDefault();
		if (tool === 'rapporteur' && !drawing.protractor) {
			protractorRadius = radiusFor(scene);
		}
		if (tool === 'equerre' && !drawing.guide) {
			hint = { node, text: 'Touche d’abord une droite.' };
			return;
		}
		tapAt({ x: position.x, y: position.y });
	}

	/** Boutons ↺ ↻ (clavier, papier uni compris) : tourner la mine de 15° */
	function turnTheArc(delta: number) {
		if (!drawable) return;
		apply(turnArc(drawing, delta));
	}

	function erase() {
		apply(eraseLast(drawing));
	}

	/** Le trait droit choisi pour l'équerre, en coordonnées SVG (découpé à la fenêtre) */
	function guideToScreen(guide: StraightTrait, scene: FigureScene, width: number, height: number) {
		const line: DrawnLine = {
			kind: guide.kind === 'segment' ? 'segment' : 'droite',
			x1: guide.a.x,
			y1: guide.a.y,
			x2: guide.b.x,
			y2: guide.b.y
		};
		return toScreen(line, scene, width, height);
	}

	/**
	 * Un trait à l'écran, en coordonnées SVG : la droite est découpée à la fenêtre, la
	 * demi-droite de son origine au bord (outil n° 85), le segment tel quel
	 */
	function toScreen(line: DrawnLine | DrawnRay, scene: FigureScene, width: number, height: number) {
		const clipped = line.kind === 'segment' ? line : clipLineToWindow(line, scene.viewport);
		if (!clipped) return null;
		const transformer = createTransformer(scene.viewport, width, height);
		const a = transformer.mathToSvg(clipped.x1, clipped.y1);
		const b = transformer.mathToSvg(clipped.x2, clipped.y2);
		return { x1: a.x, y1: a.y, x2: b.x, y2: b.y };
	}

	/** Taille des codages (angle droit, marques), en unités SVG */
	const MARK = 8;

	/**
	 * Codage du symétrique d'un point, en coordonnées SVG : angle droit au pied
	 * de [AA'] sur l'axe (symétrie axiale), une marque sur chaque moitié
	 */
	function codage(solution: PointSolution, scene: FigureScene, width: number, height: number) {
		const { from, foot } = solution;
		if (!from || !foot) return null;
		const transformer = createTransformer(scene.viewport, width, height);
		const a = transformer.mathToSvg(from.x, from.y);
		const h = transformer.mathToSvg(foot.x, foot.y);
		const b = transformer.mathToSvg(solution.at.x, solution.at.y);
		const length = Math.hypot(a.x - h.x, a.y - h.y);
		if (length === 0) return null;
		// u : de H vers A ; v : le long de l'axe
		const u = { x: (a.x - h.x) / length, y: (a.y - h.y) / length };
		const v = { x: -u.y, y: u.x };
		const tick = (m: { x: number; y: number }) => ({
			x1: m.x - (v.x * MARK) / 2,
			y1: m.y - (v.y * MARK) / 2,
			x2: m.x + (v.x * MARK) / 2,
			y2: m.y + (v.y * MARK) / 2
		});
		const corner = solution.axial
			? `M ${h.x + u.x * MARK} ${h.y + u.y * MARK} L ${h.x + (u.x + v.x) * MARK} ${h.y + (u.y + v.y) * MARK} L ${h.x + v.x * MARK} ${h.y + v.y * MARK}`
			: null;
		return {
			segment: { x1: a.x, y1: a.y, x2: b.x, y2: b.y },
			corner,
			ticks: [
				tick({ x: (a.x + h.x) / 2, y: (a.y + h.y) / 2 }),
				tick({ x: (h.x + b.x) / 2, y: (h.y + b.y) / 2 })
			]
		};
	}

	/** Codage d'un angle droit (triangle rectangle, n° 20) : le petit carré en `center`, en SVG */
	function rightCorner(
		corner: { center: Position; from: Position; to: Position },
		scene: FigureScene,
		width: number,
		height: number
	): string | null {
		const transformer = createTransformer(scene.viewport, width, height);
		const o = transformer.mathToSvg(corner.center.x, corner.center.y);
		const unit = (p: Position) => {
			const q = transformer.mathToSvg(p.x, p.y);
			const length = Math.hypot(q.x - o.x, q.y - o.y);
			return length === 0 ? null : { x: (q.x - o.x) / length, y: (q.y - o.y) / length };
		};
		const u = unit(corner.from);
		const v = unit(corner.to);
		if (!u || !v) return null;
		return `M ${o.x + u.x * MARK} ${o.y + u.y * MARK} L ${o.x + (u.x + v.x) * MARK} ${o.y + (u.y + v.y) * MARK} L ${o.x + v.x * MARK} ${o.y + v.y * MARK}`;
	}

	/** Codage d'une longueur (triangle) : `count` petits traits au milieu du segment, en SVG */
	function lengthTicks(
		mark: { from: Position; to: Position; count: number },
		scene: FigureScene,
		width: number,
		height: number
	) {
		const transformer = createTransformer(scene.viewport, width, height);
		const a = transformer.mathToSvg(mark.from.x, mark.from.y);
		const b = transformer.mathToSvg(mark.to.x, mark.to.y);
		const length = Math.hypot(b.x - a.x, b.y - a.y);
		if (length === 0) return [];
		const u = { x: (b.x - a.x) / length, y: (b.y - a.y) / length };
		const v = { x: -u.y, y: u.x };
		const middle = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
		return Array.from({ length: mark.count }, (_, k) => {
			const shift = (k - (mark.count - 1) / 2) * 4;
			const m = { x: middle.x + u.x * shift, y: middle.y + u.y * shift };
			return {
				x1: m.x - (v.x * MARK) / 2,
				y1: m.y - (v.y * MARK) / 2,
				x2: m.x + (v.x * MARK) / 2,
				y2: m.y + (v.y * MARK) / 2
			};
		});
	}

	/**
	 * Un arc de cercle (outil n° 84) en chemin SVG : centre, départ, angle balayé en degrés
	 * (sens trigonométrique de la figure si positif) ; un tour : le cercle, en deux moitiés
	 */
	function arcPath(
		arc: { center: Position; from: Position; sweep: number },
		scene: FigureScene,
		width: number,
		height: number
	): string {
		const transformer = createTransformer(scene.viewport, width, height);
		const r = Math.hypot(arc.from.x - arc.center.x, arc.from.y - arc.center.y);
		const rx = r * transformer.scaleX;
		const ry = r * transformer.scaleY;
		const start = transformer.mathToSvg(arc.from.x, arc.from.y);
		const at = (deg: number) => {
			const p = arcEndOf({
				kind: 'arc',
				cx: arc.center.x,
				cy: arc.center.y,
				sx: arc.from.x,
				sy: arc.from.y,
				deg
			});
			return transformer.mathToSvg(p.x, p.y);
		};
		// Sens trigonométrique de la figure (y vers le haut) = drapeau 0 à l'écran (y vers le bas)
		const flag = arc.sweep > 0 ? 0 : 1;
		if (Math.abs(arc.sweep) >= 360) {
			const half = at(180);
			return `M ${start.x} ${start.y} A ${rx} ${ry} 0 0 ${flag} ${half.x} ${half.y} A ${rx} ${ry} 0 0 ${flag} ${start.x} ${start.y}`;
		}
		const end = at(arc.sweep);
		const large = Math.abs(arc.sweep) > 180 ? 1 : 0;
		return `M ${start.x} ${start.y} A ${rx} ${ry} 0 ${large} ${flag} ${end.x} ${end.y}`;
	}

	/** Outil n° 82 : les zones coloriées, en un seul tracé (pas de joint entre les rangées) */
	function coloredPath(scene: FigureScene, width: number, height: number): string {
		const shapes = figureShapes(scene, node.header);
		const runs = coloredRuns(shapes.window ?? scene.viewport, shapes, objects);
		const transformer = createTransformer(scene.viewport, width, height);
		return runs
			.map((run) => {
				const a = transformer.mathToSvg(run.x, run.y + run.height);
				const b = transformer.mathToSvg(run.x + run.width, run.y);
				return `M${a.x} ${a.y}H${b.x}V${b.y}H${a.x}Z`;
			})
			.join('');
	}

	/** La région attendue : le disque, moins le petit disque (règle pair-impair) */
	function regionPath(
		region: ExpectedRegion,
		scene: FigureScene,
		width: number,
		height: number
	): string {
		const transformer = createTransformer(scene.viewport, width, height);
		return [region.disc, ...(region.hole ? [region.hole] : [])]
			.map(({ center, radius }) => {
				const c = transformer.mathToSvg(center.x, center.y);
				const rx = radius * transformer.scaleX;
				const ry = radius * transformer.scaleY;
				return `M${c.x - rx} ${c.y}A${rx} ${ry} 0 1 0 ${c.x + rx} ${c.y}A${rx} ${ry} 0 1 0 ${c.x - rx} ${c.y}Z`;
			})
			.join('');
	}

	/** Les sommets d'un polygone, à l'écran */
	function polygonPoints(
		polygon: readonly Position[],
		scene: FigureScene,
		width: number,
		height: number
	): string {
		const transformer = createTransformer(scene.viewport, width, height);
		return polygon
			.map((p) => {
				const q = transformer.mathToSvg(p.x, p.y);
				return `${q.x},${q.y}`;
			})
			.join(' ');
	}
</script>

{#snippet layer({ scene, width, height }: { scene: FigureScene; width: number; height: number })}
	{@const points = namedPointPositions(scene)}
	{@const allPoints = allNamedPointPositions(scene)}
	{@const transformer = createTransformer(scene.viewport, width, height)}
	<g class="figure-a-completer-trace">
		{#if drawable}
			<!-- Zone de toucher : toute la fenêtre (un toucher hors d'un point part de là) -->
			{#if grid}
				<!-- Quadrillage : la zone prend le focus, les flèches mènent le curseur -->
				<rect
					data-testid="zone-de-trace"
					class="zone-de-trace"
					x="0"
					y="0"
					{width}
					{height}
					fill="transparent"
					role="button"
					tabindex="0"
					aria-label="Quadrillage : flèches pour choisir un nœud, Entrée pour le toucher"
					class:arc-en-cours={Boolean(drawing.arc)}
					onclick={(event) => handleTap(event, scene, width, height)}
					onpointermove={(event) => handlePointerMove(event, scene, width, height)}
					onfocus={(event) => focusGrid(event, scene)}
					onblur={() => (cursor = null)}
					onkeydown={(event) => handleGridKey(event, scene)}
				/>
			{:else}
				<rect
					data-testid="zone-de-trace"
					class="zone-de-trace"
					x="0"
					y="0"
					{width}
					{height}
					fill="transparent"
					role="presentation"
					class:arc-en-cours={Boolean(drawing.arc)}
					onclick={(event) => handleTap(event, scene, width, height)}
					onpointermove={(event) => handlePointerMove(event, scene, width, height)}
				/>
			{/if}
		{/if}
		<!-- Outil n° 82 : les zones coloriées, sous les traits (le toucher passe au travers) -->
		{#if objects.some((o) => o.kind === 'colorier')}
			<path
				data-testid="zone-coloriee"
				class="zone-coloriee"
				class:zone-juste={answer?.isCorrect === true}
				d={coloredPath(scene, width, height)}
			/>
		{/if}
		{#each placedPoints as point, i (i)}
			{@const p = transformer.mathToSvg(point.x, point.y)}
			<g
				data-testid="point-eleve"
				class="point-eleve"
				class:point-juste={answer?.isCorrect === true}
				class:point-travail={workDone}
			>
				<line x1={p.x - 6} y1={p.y - 6} x2={p.x + 6} y2={p.y + 6} />
				<line x1={p.x - 6} y1={p.y + 6} x2={p.x + 6} y2={p.y - 6} />
			</g>
		{/each}
		{#each [...lines, ...rays] as line, i (i)}
			{@const s = toScreen(line, scene, width, height)}
			{#if s}
				<line
					data-testid={line.kind === 'segment'
						? 'segment-eleve'
						: line.kind === 'demidroite'
							? 'demi-droite-eleve'
							: 'droite-eleve'}
					class="droite-eleve"
					class:droite-juste={answer?.isCorrect === true}
					class:droite-travail={workDone}
					class:trait-tirets={line.kind === 'segment' && line.dashed}
					x1={s.x1}
					y1={s.y1}
					x2={s.x2}
					y2={s.y2}
				/>
			{/if}
		{/each}
		{#each circles as c, i (i)}
			{@const center = transformer.mathToSvg(c.cx, c.cy)}
			{@const edge = transformer.mathToSvg(c.x, c.y)}
			<circle
				data-testid="cercle-eleve"
				class="cercle-eleve"
				class:droite-juste={answer?.isCorrect === true}
				class:droite-travail={workDone}
				cx={center.x}
				cy={center.y}
				r={Math.hypot(edge.x - center.x, edge.y - center.y)}
			/>
		{/each}
		{#each reports as c, i (i)}
			{@const center = transformer.mathToSvg(c.cx, c.cy)}
			{@const edge = transformer.mathToSvg(c.cx + c.radius, c.cy)}
			<circle
				data-testid="report-eleve"
				class="cercle-eleve"
				class:droite-juste={answer?.isCorrect === true}
				class:droite-travail={workDone}
				cx={center.x}
				cy={center.y}
				r={Math.hypot(edge.x - center.x, edge.y - center.y)}
			/>
		{/each}
		{#each arcs as a, i (i)}
			<path
				data-testid="arc-eleve"
				class="cercle-eleve"
				class:droite-juste={answer?.isCorrect === true}
				class:droite-travail={workDone}
				d={arcPath(
					{ center: { x: a.cx, y: a.cy }, from: { x: a.sx, y: a.sy }, sweep: a.deg },
					scene,
					width,
					height
				)}
			/>
		{/each}
		{#if drawable && drawing.arc}
			{@const c = transformer.mathToSvg(drawing.arc.center.x, drawing.arc.center.y)}
			{@const from = transformer.mathToSvg(drawing.arc.from.x, drawing.arc.from.y)}
			<!-- Outil n° 84 : le cercle que suit la mine (trait fin), l'arc déjà tourné, le centre -->
			<g data-testid="arc-en-cours" class="arc-en-cours-trace">
				<path class="arc-guide" d={arcPath({ ...drawing.arc, sweep: 360 }, scene, width, height)} />
				{#if drawing.arc.sweep !== 0}
					<path
						data-testid="arc-apercu"
						class="arc-apercu"
						d={arcPath(drawing.arc, scene, width, height)}
					/>
				{/if}
				<circle class="depart" cx={c.x} cy={c.y} r="5" />
				<circle class="depart" cx={from.x} cy={from.y} r="9" />
			</g>
		{/if}
		{#each marks as mark, i (i)}
			{@const t = markTick(mark, scene, width, height)}
			{#if t}
				<line
					data-testid="repere-eleve"
					class="repere-eleve"
					class:droite-juste={answer?.isCorrect === true}
					class:droite-travail={workDone}
					{...t}
				/>
			{/if}
		{/each}
		{#if measureCheck?.posed}
			{@const posed = posedProtractorOf(measureCheck, allPoints, figureShapes(scene, node.header))}
			{#if posed}
				{@const p = protractorOnScreen(posed, scene, width, height)}
				<!-- Rapporteur déjà posé (lot 8) : figé, gardé à la correction et dans la copie -->
				<g data-testid="rapporteur-pose" class="rapporteur-pose" aria-hidden="true">
					<Protractor x={p.x} y={p.y} rotation={p.rotation} pixelsPerUnit={p.pixelsPerUnit} />
				</g>
			{/if}
		{/if}
		{#if drawable && drawing.protractor}
			{@const p = protractorOnScreen(drawing.protractor, scene, width, height)}
			<!-- Clavier : le rapporteur a le focus, les flèches mènent le repère -->
			<g
				data-testid="rapporteur"
				class="rapporteur"
				role="slider"
				tabindex="0"
				aria-label="Rapporteur : flèches pour placer le repère"
				aria-valuemin={0}
				aria-valuemax={180}
				aria-valuenow={marks.at(-1)?.deg ?? 0}
				onkeydown={handleProtractorKey}
			>
				<Protractor x={p.x} y={p.y} rotation={p.rotation} pixelsPerUnit={p.pixelsPerUnit} />
			</g>
		{/if}
		{#if ruler && (segmentMeasure || measuringRuler)}
			{@const r = rulerOnScreen(ruler, scene, width, height)}
			<!-- Segment à mesurer (n° 26) : la règle posée, rien à régler au clavier -->
			<g
				data-testid="regle"
				data-sens={ruler.sens}
				class="rapporteur"
				role="img"
				aria-label="Règle graduée posée"
			>
				<Ruler
					x={r.x}
					y={r.y}
					rotation={r.rotation}
					length={rulerLength}
					pixelsPerUnit={r.pixelsPerUnit}
					mirrored={r.mirrored}
				/>
			</g>
		{:else if ruler}
			{@const r = rulerOnScreen(ruler, scene, width, height)}
			<!-- Clavier : la règle a le focus, les flèches mènent le bout du segment -->
			<g
				data-testid="regle"
				data-sens={ruler.sens}
				class="rapporteur"
				role="slider"
				tabindex="0"
				aria-label={rulerShape === 'cercle'
					? 'Règle graduée : flèches pour régler l’ouverture du compas'
					: rulerShape === 'point'
						? 'Règle graduée : flèches pour déplacer le point d’un millimètre'
						: 'Règle graduée : flèches pour régler la longueur du segment'}
				aria-valuemin={0}
				aria-valuemax={rulerLength * 10}
				aria-valuenow={rulerMm ?? 0}
				aria-valuetext={formatLength(rulerMm ?? 0, 'cm-mm')}
				onkeydown={handleRulerKey}
			>
				<Ruler
					x={r.x}
					y={r.y}
					rotation={r.rotation}
					length={rulerLength}
					pixelsPerUnit={r.pixelsPerUnit}
					mirrored={r.mirrored}
				/>
			</g>
		{/if}
		{#if drawable && drawing.span}
			{@const a = transformer.mathToSvg(drawing.span.a.x, drawing.span.a.y)}
			{@const b = transformer.mathToSvg(drawing.span.b.x, drawing.span.b.y)}
			<line data-testid="ecartement" class="ecartement" x1={a.x} y1={a.y} x2={b.x} y2={b.y} />
		{/if}
		{#if drawable && drawing.guide}
			{@const g = guideToScreen(drawing.guide, scene, width, height)}
			{#if g}
				<line data-testid="droite-choisie" class="droite-choisie" {...g} />
			{/if}
		{/if}
		<!-- Figure composée (outil n° 45) : la correction de chaque étape, avec ses points -->
		{#each correctionSteps(scene, allPoints) as step, k (k)}
			{#if corrected}
				<!-- Segment de longueur donnée (ou cercle de rayon donné en cm) : la règle posée en A (ou en O) -->
				{#each solutionRulers(step.checks, step.points, step.shapes, objects) as goodRuler, i (i)}
					{@const r = rulerOnScreen(goodRuler, scene, width, height)}
					<g data-testid="bonne-regle" class="bonne-regle" aria-hidden="true">
						<Ruler
							x={r.x}
							y={r.y}
							rotation={r.rotation}
							length={rulerLength}
							pixelsPerUnit={r.pixelsPerUnit}
							mirrored={r.mirrored}
						/>
					</g>
				{/each}
				{#each solutionLines(step.checks, step.points, objects, step.shapes, step.expected) as line, i (i)}
					{@const s = toScreen(line, scene, width, height)}
					{#if s}
						<line
							data-testid={line.kind === 'segment'
								? 'bon-segment'
								: line.kind === 'demidroite'
									? 'bonne-demi-droite'
									: 'bonne-droite'}
							class="bonne-droite"
							class:arete-vue={paveCheck && !(line.kind === 'segment' && line.dashed)}
							class:arete-cachee={paveCheck && line.kind === 'segment' && line.dashed}
							x1={s.x1}
							y1={s.y1}
							x2={s.x2}
							y2={s.y2}
						/>
					{/if}
				{/each}
			{/if}
			{#if corrected}
				{#each solutionCodages(step.checks, step.points) as m, i (i)}
					{@const c = codage(
						{ name: '', at: m.to, from: m.from, foot: m.foot, axial: true },
						scene,
						width,
						height
					)}
					{#if c}
						<g data-testid="codage-mediatrice" class="bon-point">
							{#if c.corner}<path class="bon-point-codage" d={c.corner} />{/if}
							{#each c.ticks as t, j (j)}<line class="bon-point-codage" {...t} />{/each}
						</g>
					{/if}
				{/each}
			{/if}
			{#if corrected}
				<!-- Perpendiculaire ou parallèle par un point (outil n° 40) : l'angle droit codé au pied ;
			     pour la parallèle, la perpendiculaire par le point en trait fin -->
				{#each solutionThroughLines(step.checks, step.points, step.shapes) as solution, i (i)}
					<g data-testid="bonne-droite-equerre" class="bon-point">
						{#each solution.guides as guide, j (j)}
							{@const s = toScreen(guide, scene, width, height)}
							{#if s}
								<line
									data-testid="bonne-droite-perpendiculaire"
									class="bon-cercle-mediatrice"
									x1={s.x1}
									y1={s.y1}
									x2={s.x2}
									y2={s.y2}
								/>
							{/if}
						{/each}
						{#each solution.rightAngles as corner, j (j)}
							{@const d = rightCorner(corner, scene, width, height)}
							{#if d}
								<path data-testid="bonne-droite-angle-droit" class="bon-point-codage" {d} />
							{/if}
						{/each}
					</g>
				{/each}
			{/if}
			{#if corrected}
				<!-- Arcs à tracer (outil n° 84) : chaque arc attendu, en vert -->
				{#each solutionArcs(step.checks, step.points) as solution, i (i)}
					<g data-testid="bon-arc" class="bon-cercle">
						<path class="bon-cercle-trait" d={arcPath(solution, scene, width, height)} />
					</g>
				{/each}
			{/if}
			{#if corrected}
				<!-- Région à colorier (outil n° 82) : la région hachurée, ses cercles en pointillés -->
				{#each step.checks as check, i (i)}
					{#if check.kind === 'colorier'}
						{@const region = regionSolution(check, step.expected, step.points)}
						{#if region}
							{@const id = `${uid}-${k}-${i}`}
							<g data-testid="bonne-region" class="bonne-region">
								<defs>
									<pattern
										id="{id}-hachures"
										width="8"
										height="8"
										patternUnits="userSpaceOnUse"
										patternTransform="rotate(45)"
									>
										<line class="bonne-region-hachure" x1="0" y1="0" x2="0" y2="8" />
									</pattern>
									{#if region.polygon}
										<clipPath id="{id}-enclos">
											<polygon points={polygonPoints(region.polygon, scene, width, height)} />
										</clipPath>
									{/if}
								</defs>
								<path
									d={regionPath(region, scene, width, height)}
									fill="url(#{id}-hachures)"
									fill-rule="evenodd"
									clip-path={region.polygon ? `url(#${id}-enclos)` : undefined}
								/>
								{#each [region.disc, ...(region.hole ? [region.hole] : [])] as circle, j (j)}
									{@const center = transformer.mathToSvg(circle.center.x, circle.center.y)}
									<ellipse
										class="bonne-region-cercle"
										cx={center.x}
										cy={center.y}
										rx={circle.radius * transformer.scaleX}
										ry={circle.radius * transformer.scaleY}
									/>
								{/each}
							</g>
						{/if}
					{/if}
				{/each}
			{/if}
			{#if corrected}
				<!-- Cercle à construire (lot 3b) : le cercle, son centre, deux médiatrices en traits fins -->
				{#each solutionCircles(step.checks, step.expected, step.points, step.shapes) as solution (solution.name)}
					{@const center = transformer.mathToSvg(solution.center.x, solution.center.y)}
					{@const edge = transformer.mathToSvg(
						solution.center.x + solution.radius,
						solution.center.y
					)}
					<g data-testid="bon-cercle" class="bon-cercle">
						{#each solution.mediatrices as line, i (i)}
							{@const s = toScreen(line, scene, width, height)}
							{#if s}
								<line
									data-testid="bon-cercle-mediatrice"
									class="bon-cercle-mediatrice"
									x1={s.x1}
									y1={s.y1}
									x2={s.x2}
									y2={s.y2}
								/>
							{/if}
						{/each}
						<circle
							class="bon-cercle-trait"
							cx={center.x}
							cy={center.y}
							r={Math.hypot(edge.x - center.x, edge.y - center.y)}
						/>
						<circle class="bon-cercle-centre" cx={center.x} cy={center.y} r="3.5" />
					</g>
				{/each}
			{/if}
			{#if corrected}
				<!-- Triangle à construire (lot 4) : arcs de report en traits fins, longueurs codées ;
			     lot 7 : angles donnés codés -->
				{@const triangle = solutionTriangle(step.checks, step.points, step.shapes, lines)}
				{#if triangle}
					<g data-testid="bon-triangle" class="bon-cercle">
						{#each triangle.arcs as arc, i (i)}
							{@const center = transformer.mathToSvg(arc.center.x, arc.center.y)}
							{@const edge = transformer.mathToSvg(arc.center.x + arc.radius, arc.center.y)}
							<circle
								data-testid="bon-triangle-arc"
								class="bon-triangle-arc"
								cx={center.x}
								cy={center.y}
								r={Math.hypot(edge.x - center.x, edge.y - center.y)}
							/>
						{/each}
						{#each triangle.marks as mark, i (i)}
							{#each lengthTicks(mark, scene, width, height) as t, j (j)}
								<line data-testid="bon-triangle-marque" class="bon-point-codage" {...t} />
							{/each}
						{/each}
						<!-- Angles donnés (lot 7) : l'arc codé de leur mesure, comme au lot 5 -->
						{#each triangle.angles as angle, i (i)}
							{@const a = angleArc(angle, scene, width, height)}
							<g data-testid="bon-triangle-angle" class="bon-point">
								<path class="bon-point-codage" d={a.d} />
								<text x={a.label.x} y={a.label.y} text-anchor="middle" dominant-baseline="middle"
									>{a.text}</text
								>
							</g>
						{/each}
						<!-- Triangle rectangle (n° 20) : la perpendiculaire à l'équerre en trait fin,
					     l'angle droit codé d'un petit carré -->
						{#each triangle.guides as guide, i (i)}
							{@const s = toScreen(guide, scene, width, height)}
							{#if s}
								<line
									data-testid="bon-triangle-perpendiculaire"
									class="bon-cercle-mediatrice"
									x1={s.x1}
									y1={s.y1}
									x2={s.x2}
									y2={s.y2}
								/>
							{/if}
						{/each}
						{#each triangle.rightAngles as corner, i (i)}
							{@const d = rightCorner(corner, scene, width, height)}
							{#if d}
								<path data-testid="bon-triangle-angle-droit" class="bon-point-codage" {d} />
							{/if}
						{/each}
					</g>
				{/if}
			{/if}
			{#if corrected}
				<!-- Bissectrice à construire (lot 9) : l'arc en O et les deux arcs égaux en traits fins,
			     les deux demi-angles codés du même signe -->
				{#each solutionBissectrices(step.checks, step.points) as solution, i (i)}
					<g data-testid="bonne-bissectrice" class="bon-point">
						{#each solution.arcs as arc, j (j)}
							{@const center = transformer.mathToSvg(arc.center.x, arc.center.y)}
							{@const edge = transformer.mathToSvg(arc.center.x + arc.radius, arc.center.y)}
							<circle
								data-testid="bonne-bissectrice-arc"
								class="bon-triangle-arc"
								cx={center.x}
								cy={center.y}
								r={Math.hypot(edge.x - center.x, edge.y - center.y)}
							/>
						{/each}
						{#each [[solution.from, solution.middle], [solution.middle, solution.to]] as [from, to], j (j)}
							{@const h = halfAngleCodage(
								solution.center,
								from,
								to,
								solution.sens,
								scene,
								width,
								height
							)}
							<path data-testid="bonne-bissectrice-demi-angle" class="bon-point-codage" d={h.d} />
							<line class="bon-point-codage" {...h.tick} />
						{/each}
					</g>
				{/each}
			{/if}
			{#if corrected}
				<!-- Segment à mesurer (n° 26) : sa longueur, écrite du côté opposé au corps de la règle -->
				{@const measuredSegment = solutionSegmentMeasure(step.checks, step.points, step.shapes)}
				{#if measuredSegment}
					{@const l = segmentLabel(measuredSegment, scene, width, height)}
					<g data-testid="bonne-longueur" class="bon-point">
						<text x={l.x} y={l.y} text-anchor="middle" dominant-baseline="middle"
							>{measuredSegment.text}</text
						>
					</g>
				{/if}
			{/if}
			{#if corrected}
				<!-- Outil n° 97 : les mesures du triangle, écrites sur la figure corrigée -->
				{@const triangleMeasured = solutionTriangleMeasures(
					step.checks,
					step.points,
					step.shapes,
					lines
				)}
				{#each triangleMeasured.segments as measuredSegment, i (i)}
					{@const l = segmentLabel(measuredSegment, scene, width, height)}
					{@const p1 = transformer.mathToSvg(measuredSegment.from.x, measuredSegment.from.y)}
					{@const p2 = transformer.mathToSvg(measuredSegment.to.x, measuredSegment.to.y)}
					<g data-testid="bonne-longueur" class="bon-point">
						<!-- Le segment mesuré, que l'élève n'avait pas à tracer -->
						<line
							data-testid="segment-mesure"
							class="bon-point-segment"
							x1={p1.x}
							y1={p1.y}
							x2={p2.x}
							y2={p2.y}
						/>
						<text x={l.x} y={l.y} text-anchor="middle" dominant-baseline="middle"
							>{measuredSegment.text}</text
						>
					</g>
				{/each}
				{#each triangleMeasured.angles as measuredAngle, i (i)}
					{@const a = angleArc(measuredAngle, scene, width, height)}
					<g data-testid="bonne-mesure" class="bon-point">
						<path class="bon-point-codage" d={a.d} />
						<text x={a.label.x} y={a.label.y} text-anchor="middle" dominant-baseline="middle"
							>{a.text}</text
						>
					</g>
				{/each}
			{/if}
			{#if corrected}
				<!-- Angle à construire (lot 5) : l'arc de l'angle, codé de sa mesure -->
				{@const arc = solutionAngle(step.checks, step.points, step.shapes, lines)}
				{#if arc}
					{@const a = angleArc(arc, scene, width, height)}
					<g data-testid="bon-angle" class="bon-point">
						<path class="bon-point-codage" d={a.d} />
						<text x={a.label.x} y={a.label.y} text-anchor="middle" dominant-baseline="middle"
							>{a.text}</text
						>
					</g>
				{/if}
			{/if}
		{/each}
		{#each paveLabels as label (label.name)}
			{@const p = transformer.mathToSvg(label.at.x, label.at.y)}
			<g data-testid="nom-sommet-pave" class="bon-point">
				<text x={p.x + 7} y={p.y - 7}>{label.name.replaceAll("'", '’')}</text>
			</g>
		{/each}
		{#each pointSolutions as solution (solution.name)}
			{@const p = transformer.mathToSvg(solution.at.x, solution.at.y)}
			{@const c = codage(solution, scene, width, height)}
			<g data-testid="bon-point" class="bon-point">
				<!-- 4e sommet (lot 4) : [CD], [DA] en pointillés, côtés opposés codés -->
				{#each solution.sides ?? [] as [from, to], i (i)}
					{@const p1 = transformer.mathToSvg(from.x, from.y)}
					{@const p2 = transformer.mathToSvg(to.x, to.y)}
					<line
						data-testid="bon-point-cote"
						class="bon-point-segment"
						x1={p1.x}
						y1={p1.y}
						x2={p2.x}
						y2={p2.y}
					/>
				{/each}
				{#each solution.marks ?? [] as mark, i (i)}
					{#each lengthTicks(mark, scene, width, height) as t, j (j)}
						<line class="bon-point-codage" {...t} />
					{/each}
				{/each}
				<!-- Rotation sur papier uni (outil n° 71a) : l'arc de l'angle, codé de sa mesure -->
				{#if solution.angle}
					{@const a = angleArc(solution.angle, scene, width, height)}
					<path data-testid="bon-point-angle" class="bon-point-codage" d={a.d} />
					<text x={a.label.x} y={a.label.y} text-anchor="middle" dominant-baseline="middle"
						>{a.text}</text
					>
				{/if}
				{#if c}
					<line class="bon-point-segment" {...c.segment} />
					{#if c.corner}<path class="bon-point-codage" d={c.corner} />{/if}
					{#each c.ticks as t, i (i)}<line class="bon-point-codage" {...t} />{/each}
				{/if}
				<circle cx={p.x} cy={p.y} r="6" />
				<text x={p.x + 9} y={p.y - 9}>{solution.name.replaceAll("'", '’')}</text>
			</g>
		{/each}
		{#if drawing.start}
			{@const p = transformer.mathToSvg(drawing.start.x, drawing.start.y)}
			<circle data-testid="depart" class="depart" cx={p.x} cy={p.y} r="9" />
		{/if}
		{#if drawable && cursor}
			{@const p = transformer.mathToSvg(cursor.x, cursor.y)}
			<circle data-testid="curseur" class="curseur" cx={p.x} cy={p.y} r="7" />
		{/if}
		{#if drawable}
			<!-- Clavier : chaque point nommé est un bouton (le toucher passe par la zone) -->
			{#each [...points] as [name, position] (name)}
				{@const p = transformer.mathToSvg(position.x, position.y)}
				<circle
					class="point-cible"
					cx={p.x}
					cy={p.y}
					r="11"
					role="button"
					tabindex="0"
					aria-label="Point {name}"
					pointer-events="none"
					onkeydown={(event) => handlePointKey(event, position, scene)}
				/>
			{/each}
			{#if instruments && (!grid || (tool === 'equerre' && !drawing.guide))}
				{@const targets = snapTargets(scene)}
				{#if tool === 'equerre' && !drawing.guide}
					<!-- Équerre au clavier : chaque droite est un bouton -->
					{#each targets.traits.filter(isStraight) as trait, i (i)}
						{@const g = guideToScreen(trait, scene, width, height)}
						{#if g}
							<line
								class="droite-cible"
								{...g}
								role="button"
								tabindex="0"
								aria-label="Droite {i + 1}"
								pointer-events="none"
								onkeydown={(event) => {
									if (event.key !== 'Enter' && event.key !== ' ') return;
									event.preventDefault();
									chooseLine(trait);
								}}
							/>
						{/if}
					{/each}
				{:else}
					<!-- Une intersection sur un point nommé : le bouton du point suffit -->
					{#each targets.intersections.filter((q) => ![...points.values()].some((p) => Math.hypot(p.x - q.x, p.y - q.y) < 1e-9)) as position, i (i)}
						{@const p = transformer.mathToSvg(position.x, position.y)}
						<circle
							class="point-cible"
							cx={p.x}
							cy={p.y}
							r="11"
							role="button"
							tabindex="0"
							aria-label="Intersection {i + 1}"
							pointer-events="none"
							onkeydown={(event) => handlePointKey(event, position, scene)}
						/>
					{/each}
					<!-- Repères du rapporteur (côté de l'angle) -->
					{#each marks as mark, i (i)}
						{@const position = repereAt(mark)}
						{@const p = transformer.mathToSvg(position.x, position.y)}
						<circle
							class="point-cible"
							cx={p.x}
							cy={p.y}
							r="11"
							role="button"
							tabindex="0"
							aria-label="Repère {i + 1}"
							pointer-events="none"
							onkeydown={(event) => handlePointKey(event, position, scene)}
						/>
					{/each}
					<!-- Bouts des segments donnés (report d'une longueur) -->
					{#each segmentEnds(scene) as position, i (i)}
						{@const p = transformer.mathToSvg(position.x, position.y)}
						<circle
							class="point-cible"
							cx={p.x}
							cy={p.y}
							r="11"
							role="button"
							tabindex="0"
							aria-label="Extrémité {i + 1}"
							pointer-events="none"
							onkeydown={(event) => handlePointKey(event, position, scene)}
						/>
					{/each}
				{/if}
			{/if}
		{/if}
	</g>
{/snippet}

<div class="figure-a-completer {className}">
	<FigureBlockView {node} {errorsVisible} overlay={layer} interactive={drawable} />
	{#if drawable}
		<div class="figure-a-completer-outils">
			{#if tools.length > 1}
				<div class="palette" role="group" aria-label="Instruments">
					{#each tools as t (t)}
						<Button
							variant={t === tool ? 'default' : 'outline'}
							size="sm"
							aria-pressed={t === tool}
							data-testid="outil-{t}"
							onclick={() => selectTool(t)}
						>
							{TOOL_LABELS[t]}
						</Button>
					{/each}
				</div>
			{/if}
			{#if drawing.protractor}
				<div class="palette" role="group" aria-label="Rapporteur">
					<Button
						variant="outline"
						size="sm"
						data-testid="rapporteur-moins"
						aria-label="Repère : un degré de moins"
						onclick={() => nudge(-1)}>‹ 1°</Button
					>
					<Button
						variant="outline"
						size="sm"
						data-testid="rapporteur-plus"
						aria-label="Repère : un degré de plus"
						onclick={() => nudge(1)}>1° ›</Button
					>
					<Button variant="outline" size="sm" data-testid="rapporteur-retourner" onclick={flip}>
						Retourner
					</Button>
				</div>
			{/if}
			{#if drawing.arc}
				<div class="palette" role="group" aria-label="Compas">
					<Button
						variant="outline"
						size="sm"
						data-testid="arc-tourner-plus"
						aria-label="Tourner le compas de 15 degrés, sens inverse des aiguilles d’une montre"
						onclick={() => turnTheArc(15)}>↺ 15°</Button
					>
					<Button
						variant="outline"
						size="sm"
						data-testid="arc-tourner-moins"
						aria-label="Tourner le compas de 15 degrés, sens des aiguilles d’une montre"
						onclick={() => turnTheArc(-15)}>15° ↻</Button
					>
				</div>
			{/if}
			{#if ruler}
				<div class="palette" role="group" aria-label="Règle graduée">
					{#if !segmentMeasure && !measuringRuler}
						<Button
							variant="outline"
							size="sm"
							data-testid="regle-moins"
							aria-label={rulerShape === 'cercle'
								? 'Compas : un millimètre de moins'
								: rulerShape === 'point'
									? 'Point : un millimètre de moins'
									: 'Segment : un millimètre de moins'}
							onclick={() => nudgeRuler(-1)}>‹ 1 mm</Button
						>
						<Button
							variant="outline"
							size="sm"
							data-testid="regle-plus"
							aria-label={rulerShape === 'cercle'
								? 'Compas : un millimètre de plus'
								: rulerShape === 'point'
									? 'Point : un millimètre de plus'
									: 'Segment : un millimètre de plus'}
							onclick={() => nudgeRuler(1)}>1 mm ›</Button
						>
					{/if}
					<Button variant="outline" size="sm" data-testid="regle-retourner" onclick={flipTheRuler}>
						Retourner
					</Button>
				</div>
			{/if}
			{#if paveCheck}
				<div class="palette" role="group" aria-label="Trait">
					<Button
						variant={dashedStroke ? 'outline' : 'default'}
						size="sm"
						aria-pressed={!dashedStroke}
						data-testid="trait-plein"
						onclick={() => selectStroke(false)}
					>
						Trait plein
					</Button>
					<Button
						variant={dashedStroke ? 'default' : 'outline'}
						size="sm"
						aria-pressed={dashedStroke}
						data-testid="trait-tirets"
						onclick={() => selectStroke(true)}
					>
						Tirets
					</Button>
				</div>
			{/if}
			<Button variant="outline" size="sm" onclick={erase} disabled={!canErase(drawing)}>
				Effacer
			</Button>
		</div>
	{/if}
	{#if interactive}
		{#if hintText}
			<p class="figure-a-completer-consigne" data-testid="consigne-outil">{hintText}</p>
		{/if}
	{/if}
	{#if measureCheck && answer !== undefined}
		{@const name = measureCheck.points.join('')}
		<!-- Angle à mesurer (lot 6) : la mesure lue au rapporteur, en degrés entiers -->
		<label class="figure-a-completer-mesure">
			<span>Mesure de l’angle {name} :</span>
			<Input
				class="w-20 text-center"
				type="text"
				inputmode="numeric"
				autocomplete="off"
				maxlength={3}
				data-testid="mesure-angle"
				aria-label="Mesure de l’angle {name}, en degrés"
				value={typedMeasure === null ? '' : String(typedMeasure)}
				disabled={!interactive}
				aria-invalid={answer.isCorrect === false || undefined}
				oninput={typeMeasure}
			/>
			<span aria-hidden="true">°</span>
		</label>
		{#if interactive && measureHint?.node === node}
			<p class="figure-a-completer-consigne" data-testid="mesure-consigne">
				Au degré près : tape un nombre entier.
			</p>
		{/if}
	{/if}
	{#if segmentMeasure && answer !== undefined}
		{@const name = segmentMeasure.points.join('')}
		<!-- Segment à mesurer (n° 26) : la longueur lue sur la règle, en cm (ou mm) entiers -->
		<label class="figure-a-completer-mesure">
			<span>Longueur du segment [{name}] :</span>
			<Input
				class="w-20 text-center"
				type="text"
				inputmode="numeric"
				autocomplete="off"
				maxlength={3}
				data-testid="mesure-segment"
				aria-label="Longueur du segment [{name}], en {segmentMeasure.unit}"
				value={typedMeasure === null ? '' : String(typedMeasure)}
				disabled={!interactive}
				aria-invalid={answer.isCorrect === false || undefined}
				oninput={typeMeasure}
			/>
			<span aria-hidden="true">{segmentMeasure.unit}</span>
		</label>
		{#if interactive && measureHint?.node === node}
			<p class="figure-a-completer-consigne" data-testid="mesure-consigne">
				Tape un nombre entier de {segmentMeasure.unit}.
			</p>
		{/if}
	{/if}
	{#if triangleMeasures && answer !== undefined}
		<!-- Outil n° 97 : une case par mesure, dans l'ordre de verifier: -->
		{#each triangleMeasures.measures as measure, i (i)}
			{@const name = measure.points.join('')}
			{#if measure.kind === 'mesure_segment'}
				<label class="figure-a-completer-mesure">
					<span>Longueur du segment [{name}] :</span>
					<Input
						class="w-20 text-center"
						type="text"
						inputmode="decimal"
						autocomplete="off"
						maxlength={6}
						data-testid="mesure-segment"
						aria-label="Longueur du segment [{name}], en {measure.unit}"
						value={shownMeasure(i)}
						disabled={!interactive}
						aria-invalid={answer.isCorrect === false || undefined}
						oninput={(event) => typeTriangleMeasure(event, i, true)}
					/>
					<span aria-hidden="true">{measure.unit}</span>
				</label>
			{:else}
				<label class="figure-a-completer-mesure">
					<span>Mesure de l’angle {name} :</span>
					<Input
						class="w-20 text-center"
						type="text"
						inputmode="numeric"
						autocomplete="off"
						maxlength={3}
						data-testid="mesure-angle"
						aria-label="Mesure de l’angle {name}, en degrés"
						value={shownMeasure(i)}
						disabled={!interactive}
						aria-invalid={answer.isCorrect === false || undefined}
						oninput={(event) => typeTriangleMeasure(event, i, false)}
					/>
					<span aria-hidden="true">°</span>
				</label>
				{#if interactive && measureHint?.node === node && measureHint.index === i}
					<p class="figure-a-completer-consigne" data-testid="mesure-consigne">
						Au degré près : tape un nombre entier.
					</p>
				{/if}
			{/if}
		{/each}
	{/if}
	<!-- Zone toujours présente : une zone live insérée déjà remplie est souvent tue -->
	<p class="sr-only" role="status">
		{#if answer?.isCorrect === true}réponse juste{:else if answer?.isCorrect === false}réponse
			fausse{:else}{gridStatus}{/if}
	</p>
</div>

<style>
	.figure-a-completer-mesure {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 0.5rem;
		margin-top: 0.5rem;
	}

	.zone-de-trace {
		cursor: crosshair;
		/* Pas de double-tap pour zoomer : deux touchers rapides tracent une droite */
		touch-action: manipulation;
	}

	.droite-eleve {
		stroke: var(--color-primary);
		stroke-width: 2.5;
		stroke-linecap: round;
		pointer-events: none;
	}

	.droite-juste {
		stroke: var(--color-success);
	}

	.droite-travail {
		stroke: var(--color-muted-foreground);
	}

	.bonne-droite {
		stroke: var(--color-success);
		stroke-width: 2.5;
		stroke-dasharray: 8 5;
		pointer-events: none;
	}

	/* Outil n° 102 : un segment en tirets (arête cachée d'une perspective) */
	.trait-tirets {
		stroke-dasharray: 6 5;
		stroke-linecap: butt;
	}

	/* … et la correction du pavé : les arêtes qui se voient en trait plein, les cachées en tirets */
	.bonne-droite.arete-vue {
		stroke-dasharray: none;
	}

	.bonne-droite.arete-cachee {
		stroke-dasharray: 6 5;
	}

	.point-eleve line {
		stroke: var(--color-primary);
		stroke-width: 2.5;
		stroke-linecap: round;
		pointer-events: none;
	}

	.point-juste line {
		stroke: var(--color-success);
	}

	.point-travail line {
		stroke: var(--color-muted-foreground);
	}

	.bon-cercle {
		pointer-events: none;
	}

	.zone-coloriee {
		pointer-events: none;
		fill: color-mix(in srgb, var(--color-primary) 30%, transparent);
	}
	.zone-coloriee.zone-juste {
		fill: color-mix(in srgb, var(--color-success) 30%, transparent);
	}
	.bonne-region-hachure {
		stroke: var(--color-success);
		stroke-width: 2;
	}
	.bonne-region-cercle {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 2;
		stroke-dasharray: 6 4;
	}
	.bon-cercle-trait {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 2.5;
		stroke-dasharray: 8 5;
	}

	.bon-cercle-centre {
		fill: var(--color-success);
	}

	.bon-cercle-mediatrice {
		stroke: var(--color-success);
		stroke-width: 1;
		stroke-dasharray: 4 4;
		opacity: 0.7;
	}

	.bon-point {
		pointer-events: none;
	}

	.bon-point circle {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 2.5;
		stroke-dasharray: 4 3;
	}

	.bon-point text {
		fill: var(--color-success);
		/* `--figure-zoom` : posé par FigureBlockView, la figure réduite (outil n° 37) */
		font-size: calc(15px * var(--figure-zoom, 1));
		font-style: italic;
	}

	.bon-point-segment {
		stroke: var(--color-success);
		stroke-width: 1.5;
		stroke-dasharray: 8 5;
	}

	.bon-point-codage {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 1.5;
	}

	.depart {
		fill: none;
		stroke: var(--color-primary);
		stroke-width: 2.5;
		pointer-events: none;
	}

	.curseur {
		fill: none;
		stroke: var(--color-ring);
		stroke-width: 2;
		stroke-dasharray: 3 2;
		pointer-events: none;
	}

	/* Outil n° 84 : le doigt qui glisse tourne le compas, la page ne défile pas */
	.zone-de-trace.arc-en-cours {
		touch-action: none;
	}

	.arc-en-cours-trace {
		pointer-events: none;
	}

	.arc-guide {
		fill: none;
		stroke: var(--color-ring);
		stroke-width: 1;
		stroke-dasharray: 3 4;
		opacity: 0.6;
	}

	.arc-apercu {
		fill: none;
		stroke: var(--color-primary);
		stroke-width: 2;
		opacity: 0.7;
	}

	.zone-de-trace:focus-visible {
		outline: none;
	}

	.point-cible {
		fill: transparent;
		outline: none;
	}

	.point-cible:focus-visible {
		stroke: var(--color-ring);
		stroke-width: 2;
	}

	.figure-a-completer-outils {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.5rem;
		margin-top: 0.25rem;
	}

	.palette {
		display: flex;
		flex-wrap: wrap;
		gap: 0.25rem;
	}

	.figure-a-completer-consigne {
		margin-top: 0.25rem;
		text-align: center;
		font-size: 0.875rem;
		color: var(--color-muted-foreground);
	}

	.cercle-eleve {
		fill: none;
		stroke: var(--color-primary);
		stroke-width: 2;
		pointer-events: none;
	}

	.cercle-eleve.droite-juste {
		stroke: var(--color-success);
	}

	.cercle-eleve.droite-travail {
		stroke: var(--color-muted-foreground);
	}

	.ecartement {
		stroke: var(--color-ring);
		stroke-width: 1.5;
		stroke-dasharray: 3 3;
		pointer-events: none;
	}

	.repere-eleve {
		stroke: var(--color-primary);
		stroke-width: 2;
		stroke-linecap: round;
		pointer-events: none;
	}

	.repere-eleve.droite-juste {
		stroke: var(--color-success);
	}

	.repere-eleve.droite-travail {
		stroke: var(--color-muted-foreground);
	}

	/* Le toucher passe à travers le rapporteur (zone de tracé dessous) ; le clavier le prend */
	.rapporteur {
		pointer-events: none;
		outline: none;
	}

	.rapporteur:focus-visible {
		filter: drop-shadow(0 0 2px var(--color-ring));
	}

	/* Règle de la correction : sous le bon segment, un peu effacée */
	.bonne-regle {
		pointer-events: none;
		opacity: 0.6;
	}

	/* Le second sélecteur : dans un groupe `.bon-point` (bissectrice), `.bon-point circle`
	   l'emporterait et l'arc aurait l'épaisseur du tracé attendu */
	.bon-triangle-arc,
	.bon-point circle.bon-triangle-arc {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 1;
		stroke-dasharray: 4 4;
		opacity: 0.7;
	}

	.droite-choisie {
		stroke: var(--color-ring);
		stroke-width: 6;
		stroke-opacity: 0.45;
		stroke-linecap: round;
		pointer-events: none;
	}

	.droite-cible {
		stroke: transparent;
		stroke-width: 12;
		outline: none;
	}

	.droite-cible:focus-visible {
		stroke: var(--color-ring);
		stroke-opacity: 0.6;
	}
</style>
