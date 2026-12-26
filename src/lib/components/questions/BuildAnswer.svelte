<!--
	BuildAnswer — case à construire dans le résultat attendu
	========================================================

	Verso de la carte flash, copie corrigée et bonne réponse affichée : le plan
	d'un bloc ```collection ou ```monnaie à construire (chantier
	`docs/wip/construire-progress.md`, Q8). Avec la réponse de l'élève : sa
	construction, verrouillée, sans réserve (juste : cadre vert ; faux : sa valeur
	et une construction juste à côté) ; sans réponse (R9), la construction juste
	seule. Lecture seule : jamais de réserve active. Droite à placer (```line,
	`placer:`) : la droite verrouillée avec les points de l'élève (`answers`, un par
	point, quand il y en a plusieurs), ou les points justes. Droite à représenter
	(```line, `representer:`) : l'intervalle de l'élève, ou l'intervalle juste. Droite à
	graduer (```line, `graduer:`) : les parts et les points de l'élève (cases dans l'ordre),
	ou la droite juste partagée. Horloge à placer
	(```horloge, `placer:`) : le cadran verrouillé avec les aiguilles de l'élève,
	ou le cadran à l'heure juste. Figure à colorier (```partage, `colorier:`) : la
	figure verrouillée avec les parts de l'élève, ou la figure juste. Diagramme en barres à construire (```barres,
	`placer:`) : le diagramme verrouillé avec les barres de l'élève (`answers`, une
	par barre), ou le diagramme juste. Boîte à moustaches à construire
	(```boite-a-moustaches, `placer:`) : les traits de l'élève (cinq cases par boîte),
	ou la boîte juste. Étiquettes à ranger (```ranger) : les places
	verrouillées avec les étiquettes de l'élève (`answers`, une par place) et, faux,
	le rangement juste (`expected`) ; ou le rangement juste seul. Éléments à associer
	(```associer) : les rangées verrouillées avec les étiquettes de l'élève (`answers`, une
	par élément) et, faux, la bonne étiquette dessous (`expected`) ; ou les bonnes
	étiquettes seules. Texte à trous (```trous) : de même, le texte aux places de
	l'élève, la bonne étiquette sous une place fausse ; ou les bonnes étiquettes seules.
	Cercle trigonométrique
	à placer (```trig, `placer:`) : le cercle verrouillé avec les points de l'élève
	(`answers`, un par point), ou les points justes en vert. Escalier à construire
	(```courbe, `construire N`) : les termes de l'élève (`answers`, un par terme), ou le
	vrai escalier en vert. Schéma en barres à compléter (```schema-barres, `?12`) : les
	nombres de l'élève dans le schéma (`answers`, un par nombre caché, justes en vert, faux
	en rouge) et, faux, le schéma juste dessous (`expected`) ; ou le schéma juste seul.

	@module components/questions/BuildAnswer
-->
<script lang="ts">
	import Collection from '#lib/components/markdown/nodes/Collection.svelte';
	import SchemaBarres from '#lib/components/markdown/nodes/SchemaBarres.svelte';
	import { parseSchemaBarresContent } from '#lib/ubumark/parser/schema-barres-parser.ts';
	import CollectionConstruire from '#lib/components/markdown/nodes/CollectionConstruire.svelte';
	import Monnaie from '#lib/components/markdown/nodes/Monnaie.svelte';
	import MonnaieConstruire from '#lib/components/markdown/nodes/MonnaieConstruire.svelte';
	import NumberLine from '#lib/components/markdown/nodes/NumberLine.svelte';
	import NumberLinePlacer from '#lib/components/markdown/nodes/NumberLinePlacer.svelte';
	import NumberLineRepresenter from '#lib/components/markdown/nodes/NumberLineRepresenter.svelte';
	import NumberLineGraduer from '#lib/components/markdown/nodes/NumberLineGraduer.svelte';
	import { graduerSolutionNode } from '#lib/ubumark/utils/number-line-graduer.ts';
	import Courbe from '#lib/components/markdown/nodes/Courbe.svelte';
	import { parseCourbeContent } from '#lib/ubumark/parser/courbe-parser.ts';
	import { solutionLine } from '#lib/ubumark/utils/courbe-tracer.ts';
	import { solutionVector } from '#lib/ubumark/utils/courbe-vecteur.ts';
	import { constructionTraces } from '#lib/ubumark/utils/courbe-combinaison.ts';
	import { solutionCobweb } from '#lib/ubumark/utils/courbe-construire.ts';
	import Horloge from '#lib/components/markdown/nodes/Horloge.svelte';
	import HorlogePlacer from '#lib/components/markdown/nodes/HorlogePlacer.svelte';
	import { parseHorlogeContent } from '#lib/ubumark/parser/horloge-parser.ts';
	import BarresPlacer from '#lib/components/markdown/nodes/BarresPlacer.svelte';
	import RangerPlacer from '#lib/components/markdown/nodes/RangerPlacer.svelte';
	import { parseRangerContent } from '#lib/ubumark/parser/ranger-parser.ts';
	import AssocierPlacer from '#lib/components/markdown/nodes/AssocierPlacer.svelte';
	import { parseAssocierContent } from '#lib/ubumark/parser/associer-parser.ts';
	import TrousEtiquettes from '#lib/components/markdown/nodes/TrousEtiquettes.svelte';
	import { parseTrousContent } from '#lib/ubumark/parser/trous-parser.ts';
	import TortueCorrige from '#lib/components/markdown/nodes/TortueCorrige.svelte';
	import { parseTortueContent } from '#lib/ubumark/parser/tortue-parser.ts';
	import RobotCorrige from '#lib/components/markdown/nodes/RobotCorrige.svelte';
	import { parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
	import LabyrintheCorrige from '#lib/components/markdown/nodes/LabyrintheCorrige.svelte';
	import RayerCorrige from '#lib/components/markdown/nodes/RayerCorrige.svelte';
	import { parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
	import TraverserCorrige from '#lib/components/markdown/nodes/TraverserCorrige.svelte';
	import { parseTraverserContent } from '#lib/ubumark/parser/traverser-parser.ts';
	import { parseLabyrintheContent } from '#lib/ubumark/parser/labyrinthe-parser.ts';
	import YohakuCorrige from '#lib/components/markdown/nodes/YohakuCorrige.svelte';
	import PythonCorrige from '#lib/components/markdown/nodes/PythonCorrige.svelte';
	import { parsePythonAEcrireContent } from '#lib/ubumark/parser/python-a-ecrire-parser.ts';
	import { parseYohakuContent } from '#lib/ubumark/parser/yohaku-parser.ts';
	import TableurCorrige from '#lib/components/markdown/nodes/TableurCorrige.svelte';
	import { parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
	import EchiquierCorrige from '#lib/components/markdown/nodes/EchiquierCorrige.svelte';
	import { parseEchiquierContent } from '#lib/ubumark/parser/echiquier-parser.ts';
	import Motif from '#lib/components/markdown/nodes/Motif.svelte';
	import { parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
	import CalculCorrige from '#lib/components/markdown/nodes/CalculCorrige.svelte';
	import { parseCalculContent } from '#lib/ubumark/parser/calcul-parser.ts';
	import Partage from '#lib/components/markdown/nodes/Partage.svelte';
	import PartageColorier from '#lib/components/markdown/nodes/PartageColorier.svelte';
	import { parsePartageContent } from '#lib/ubumark/parser/partage-parser.ts';
	import CubesGeste from '#lib/components/markdown/nodes/CubesGeste.svelte';
	import PatronGeste from '#lib/components/markdown/nodes/PatronGeste.svelte';
	import SolideGeste from '#lib/components/markdown/nodes/SolideGeste.svelte';
	import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
	import { solvedSpec } from '#lib/ubumark/utils/barres-placer.ts';
	import { solvedBoxPlotSpec } from '#lib/ubumark/utils/boxplot-placer.ts';
	import BoxPlotPlacer from '#lib/components/markdown/nodes/BoxPlotPlacer.svelte';
	import { HORLOGE_SIZE_CM } from '#lib/ubumark/types/horloge.ts';
	import TrigPlacer from '#lib/components/markdown/nodes/TrigPlacer.svelte';
	import TrigCircle from '#lib/components/markdown/nodes/TrigCircle.svelte';
	import { parseTrigCircleContent } from '#lib/ubumark/parser/trig-circle-parser.ts';
	import { TRIG_PLACER_STEPS } from '#lib/ubumark/utils/trig-placer.ts';
	import { parseNumberLineContent } from '#lib/ubumark/parser/number-line-parser.ts';
	import { parseCollectionContent } from '#lib/ubumark/parser/collection-parser.ts';
	import { parseMonnaieContent } from '#lib/ubumark/parser/monnaie-parser.ts';
	import { solutionBuild as collectionSolution } from '#lib/ubumark/utils/collection-construire.ts';
	import {
		EMPTY_BUILD as EMPTY_MONNAIE,
		solutionBuild as monnaieSolution
	} from '#lib/ubumark/utils/monnaie-construire.ts';
	import type { ExpectedStatus } from '#lib/questions/simple-correction.ts';
	import type { BuildKind } from '#lib/questions/types.ts';

	interface Props {
		kind: BuildKind;
		/** Texte du bloc (variables résolues), entre les clôtures, sans `case:` */
		source: string;
		/** Valeur posée par l'élève ; null : la construction juste seule */
		answer: string | null;
		status: ExpectedStatus;
		/**
		 * Droite à plusieurs points, diagramme à plusieurs barres : la réponse et le
		 * statut de chaque point (barre), prime sur `answer`
		 */
		answers?: { answer: string; status: ExpectedStatus }[];
		/** Étiquettes à ranger, éléments à associer, texte à trous : la bonne réponse de chaque place (le bloc ne la dit pas) */
		expected?: readonly string[];
	}

	let { kind, source, answer, status, answers, expected }: Props = $props();

	const accepted = (s: ExpectedStatus) => s === 'correct' || s === 'unoptimal';
	const lockedCase = (value: string, s: ExpectedStatus) => ({
		value,
		isCorrect: accepted(s),
		disabled: true,
		onChange: () => {}
	});

	let locked = $derived(answer === null ? undefined : lockedCase(answer, status));
	/** Cases de la droite (du diagramme), une par point (barre) ; undefined : la figure juste seule */
	let lineCases = $derived(
		answers ? answers.map((a) => lockedCase(a.answer, a.status)) : locked ? [locked] : undefined
	);
	let collection = $derived(kind === 'collection' ? parseCollectionContent(source) : null);
	let monnaie = $derived(kind === 'monnaie' ? parseMonnaieContent(source) : null);
	let line = $derived(kind === 'line' ? parseNumberLineContent(source).node : null);
	let courbe = $derived(kind === 'courbe' ? parseCourbeContent(source) : null);
	let trig = $derived(kind === 'trig' ? parseTrigCircleContent(source).node : null);
	let horloge = $derived(kind === 'horloge' ? parseHorlogeContent(source) : null);
	let barres = $derived(kind === 'barres' ? parseStatChartContent('barres', source) : null);
	let boite = $derived(
		kind === 'boite-a-moustaches' ? parseStatChartContent('boite-a-moustaches', source) : null
	);
	let ranger = $derived(kind === 'ranger' ? parseRangerContent(source) : null);
	let associer = $derived(kind === 'associer' ? parseAssocierContent(source) : null);
	let trous = $derived(kind === 'trous' ? parseTrousContent(source) : null);
	let tortue = $derived(kind === 'tortue' ? parseTortueContent(source) : null);
	let calcul = $derived(kind === 'calcul' ? parseCalculContent(source) : null);
	let robot = $derived(kind === 'robot' ? parseRobotContent(source) : null);
	let labyrinthe = $derived(kind === 'labyrinthe' ? parseLabyrintheContent(source) : null);
	let rayer = $derived(kind === 'rayer' ? parseRayerContent(source) : null);
	let traverser = $derived(kind === 'traverser' ? parseTraverserContent(source) : null);
	let yohaku = $derived(kind === 'yohaku' ? parseYohakuContent(source) : null);
	let tableur = $derived(kind === 'tableur' ? parseTableurContent(source) : null);
	/** Formule de tableur : la formule de l'élève et son verdict, une par cellule `?` */
	let tableurAnswers = $derived(
		answers
			? answers.map((a) => ({ answer: a.answer, correct: accepted(a.status) }))
			: answer !== null
				? [{ answer, correct: accepted(status) }]
				: undefined
	);
	let echiquier = $derived(kind === 'echiquier' ? parseEchiquierContent(source) : null);
	let motif = $derived(kind === 'motif' ? parseMotifContent(source) : null);
	let python = $derived(kind === 'python' ? parsePythonAEcrireContent(source) : null);
	let partage = $derived(kind === 'partage' ? parsePartageContent(source) : null);
	let cubes = $derived(kind === 'cubes' ? parseEspaceContent(source) : null);
	let patron = $derived(kind === 'patron' ? parseEspaceContent(source, 'patron') : null);
	let solide = $derived(kind === 'solide' ? parseEspaceContent(source, 'solide') : null);
	let schema = $derived(kind === 'schema-barres' ? parseSchemaBarresContent(source) : null);
	/** Réponses de l'élève au schéma, une par nombre caché (une seule case : `answer`) */
	let schemaAnswers = $derived(answers ?? (answer === null ? undefined : [{ answer, status }]));
</script>

{#if schema?.spec}
	{@const solution = expected ?? schema.spec.cases}
	{#if schemaAnswers}
		<SchemaBarres
			node={schema}
			fill={schemaAnswers.map((a) => a.answer)}
			verdicts={schemaAnswers.map((a) => (a.answer.trim() === '' ? null : accepted(a.status)))}
		/>
		{#if !schemaAnswers.every((a) => accepted(a.status))}
			<p class="text-center text-sm text-muted-foreground">Le schéma juste :</p>
			<SchemaBarres node={schema} fill={solution} />
		{/if}
	{:else}
		<SchemaBarres node={schema} fill={solution} />
	{/if}
{:else if collection?.spec?.build !== undefined}
	{@const spec = collection.spec}
	{#if locked}
		<CollectionConstruire {spec} build={spec.build!} answer={locked} showReserve={false} />
	{:else}
		<Collection
			node={{
				...collection,
				spec: { ...spec, build: undefined, sets: [collectionSolution(spec.build!)] }
			}}
		/>
	{/if}
{:else if line?.graduer !== undefined}
	{#if lineCases}
		<NumberLineGraduer node={line} answers={lineCases} showControls={false} />
	{:else}
		<!-- La droite juste : d parts, les points en vert, sans `graduer:` : dessinée seule -->
		{@const solution = graduerSolutionNode(line)}
		{#if solution}
			<NumberLine node={solution} pointsOnLine />
		{/if}
	{/if}
{:else if line?.representer !== undefined}
	{#if lineCases}
		<NumberLineRepresenter node={line} answers={lineCases} showControls={false} />
	{:else if line.representer.interval}
		<!-- L'intervalle juste, sans `representer:` : dessiné seul -->
		<NumberLine
			node={{
				...line,
				representer: undefined,
				segments: [{ ...line.representer.interval, color: 'vert' }]
			}}
		/>
	{/if}
{:else if line?.placer !== undefined}
	{#if lineCases}
		<NumberLinePlacer node={line} answers={lineCases} showControls={false} />
	{:else}
		<!-- La droite avec les points justes, sans `placer:` : dessinée seule -->
		<NumberLine
			node={{
				...line,
				placer: undefined,
				points: line.placer.map((t) => ({ label: t.name, value: t.value, color: 'vert' }))
			}}
			pointsOnLine
		/>
	{/if}
{:else if courbe?.spec?.tracer !== undefined}
	{@const spec = courbe.spec}
	{#if lineCases}
		<Courbe node={courbe} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le repère avec la droite juste et deux de ses nœuds, sans `tracer:` : dessiné seul -->
		{@const solution = solutionLine(spec, spec.tracer!.equation)}
		<Courbe
			node={{ ...courbe, spec: { ...spec, tracer: undefined } }}
			marks={(solution?.points ?? []).map((p) => ({ name: '', x: p.x, y: p.y, color: 'vert' }))}
			traces={solution
				? [{ from: solution.segment[0], to: solution.segment[1], color: 'vert' }]
				: []}
		/>
	{/if}
{:else if courbe?.spec?.courbeTracee !== undefined}
	{@const spec = courbe.spec}
	{#if lineCases}
		<Courbe node={courbe} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le repère avec la courbe juste et ses nœuds d'abscisse entière (corrigé dessiné) -->
		<Courbe node={{ ...courbe, spec: { ...spec, solution: true } }} />
	{/if}
{:else if courbe?.spec?.vecteur !== undefined}
	{@const spec = courbe.spec}
	{#if lineCases}
		<Courbe node={courbe} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le repère avec la flèche juste (et la construction d'une somme), sans `tracer:` -->
		{@const vector = spec.vecteur!}
		{@const arrow = vector.coords
			? solutionVector(spec, vector.coords, null, vector.origin, vector.end)
			: null}
		{@const construction =
			arrow && vector.terms
				? constructionTraces(spec, vector.terms, arrow.from).map((t) => ({
						...t,
						color: 'vert' as const,
						dashed: true
					}))
				: []}
		<Courbe
			node={{ ...courbe, spec: { ...spec, vecteur: undefined } }}
			traces={arrow ? [...construction, { ...arrow, color: 'vert', arrow: true }] : []}
		/>
	{/if}
{:else if courbe?.spec?.construire !== undefined}
	{@const spec = courbe.spec}
	{#if lineCases}
		<Courbe node={courbe} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le repère avec le vrai escalier depuis u₀, sans le geste : dessiné seul -->
		<Courbe
			node={{ ...courbe, spec: { ...spec, construire: undefined } }}
			traces={solutionCobweb(spec.construire!, spec.window).map((t) => ({
				...t,
				color: 'vert' as const
			}))}
		/>
	{/if}
{:else if courbe?.spec?.placer !== undefined}
	{@const spec = courbe.spec}
	{#if lineCases}
		<Courbe node={courbe} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le repère avec les points justes, sans `placer:` : dessiné seul -->
		<Courbe
			node={{ ...courbe, spec: { ...spec, placer: undefined } }}
			marks={spec.placer!.map((t) => ({ name: t.name, x: t.x, y: t.y, color: 'vert' }))}
		/>
	{/if}
{:else if trig?.placer !== undefined}
	{#if lineCases}
		<TrigPlacer node={trig} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le cercle avec les points justes, sans `placer:` : dessiné seul -->
		<TrigCircle
			node={{ ...trig, placer: undefined, caseIndex: undefined }}
			ticks={TRIG_PLACER_STEPS}
			marks={trig.placer.map((point) => ({ point, color: 'vert' }))}
		/>
	{/if}
{:else if barres?.spec?.toPlace}
	{#if lineCases}
		<BarresPlacer node={barres} answers={lineCases} showControls={false} />
	{:else}
		<!-- Le diagramme juste, sans `placer:` : toutes les barres dessinées -->
		<StatChart node={{ ...barres, spec: solvedSpec(barres.spec) }} />
	{/if}
{:else if boite?.spec?.boxPlot?.toPlace}
	{#if lineCases}
		<BoxPlotPlacer node={boite} answers={lineCases} showControls={false} />
	{:else}
		<!-- La boîte juste, sans `placer:` : toutes les boîtes dessinées -->
		<StatChart node={{ ...boite, spec: solvedBoxPlotSpec(boite.spec) }} />
	{/if}
{:else if ranger && ranger.errors.length === 0}
	{@const node = { ...ranger, caseIndex: 0 }}
	{#if lineCases}
		<RangerPlacer {node} answers={lineCases} {expected} showControls={false} />
	{:else if expected}
		<!-- Le rangement juste : chaque place a sa bonne étiquette -->
		<RangerPlacer
			{node}
			answers={expected.map((value) => ({
				value,
				isCorrect: null,
				disabled: true,
				onChange: () => {}
			}))}
			showControls={false}
		/>
	{/if}
{:else if associer && associer.errors.length === 0}
	{@const node = { ...associer, caseIndex: 0 }}
	{#if lineCases}
		<AssocierPlacer {node} answers={lineCases} {expected} showControls={false} />
	{:else if expected}
		<!-- La bonne réponse : chaque élément avec sa bonne étiquette -->
		<AssocierPlacer
			{node}
			answers={expected.map((value) => ({
				value,
				isCorrect: null,
				disabled: true,
				onChange: () => {}
			}))}
			showControls={false}
		/>
	{/if}
{:else if tortue}
	<!-- Programme tortue : le tracé de l'élève et l'attendu en pointillés, les programmes en texte -->
	<TortueCorrige node={tortue} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if robot}
	<!-- Robot à produire : le trajet de l'élève, un code juste et son trajet en pointillés -->
	<RobotCorrige node={robot} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if labyrinthe}
	<!-- Labyrinthe à parcourir : le chemin de l'élève, le bon chemin en pointillés et sa sortie -->
	<LabyrintheCorrige
		node={labyrinthe}
		{answer}
		correct={accepted(status)}
		expected={expected?.[0]}
	/>
{:else if rayer}
	<!-- Grille à rayer : la grille de l'élève (totaux faux en rouge), la grille juste et ses calculs -->
	<RayerCorrige node={rayer} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if traverser}
	<!-- Grille à traverser : le chemin de l'élève, le bon chemin et la valeur après chaque case -->
	<TraverserCorrige node={traverser} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if motif && motif.spec !== null && motif.errors.length === 0}
	<!-- Motif à continuer : la grille de l'élève, le message et la correction ; ou l'étape attendue -->
	{#if locked}
		<Motif node={motif} answer={locked} expected={expected?.[0]} showControls={false} />
	{:else}
		<Motif node={motif} solution />
	{/if}
{:else if tableur}
	<!-- Formule de tableur : la feuille, les formules de l'élève et une juste, le tableau des essais -->
	<TableurCorrige node={tableur} answers={tableurAnswers} {expected} />
{:else if yohaku}
	<!-- Grille yohaku : la grille de l'élève (lignes et colonnes fausses en rouge) ou une grille juste -->
	<YohakuCorrige node={yohaku} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if echiquier}
	<!-- Échiquier : le tableau de l'élève (en-têtes et cases fausses en rouge) ou celui de l'auteur -->
	<EchiquierCorrige node={echiquier} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if python}
	<!-- Programme Python : le programme de l'élève (et son message), la solution de l'auteur -->
	<PythonCorrige node={python} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if calcul}
	<!-- Programme de calcul : les programmes en texte, le tableau nombre → résultat -->
	<CalculCorrige node={calcul} {answer} correct={accepted(status)} expected={expected?.[0]} />
{:else if trous && trous.errors.length === 0}
	{@const node = { ...trous, caseIndex: 0 }}
	{#if lineCases}
		<TrousEtiquettes {node} answers={lineCases} {expected} showControls={false} />
	{:else if expected}
		<!-- La bonne réponse : chaque trou avec sa bonne étiquette -->
		<TrousEtiquettes
			{node}
			answers={expected.map((value) => ({
				value,
				isCorrect: null,
				disabled: true,
				onChange: () => {}
			}))}
			showControls={false}
		/>
	{/if}
{:else if partage?.spec?.colorier !== undefined}
	{@const spec = partage.spec}
	{#if locked}
		<PartageColorier node={partage} answer={locked} showControls={false} />
	{:else}
		<!-- La figure juste, sans `colorier:` : les premières parts coloriées, dessinées seules -->
		<Partage
			node={{
				...partage,
				spec: {
					...spec,
					colorier: undefined,
					gray: Array.from({ length: spec.colorier!.parts }, (_, i) => i + 1)
				}
			}}
		/>
	{/if}
{:else if cubes?.spec?.task !== undefined && cubes.errors.length === 0}
	{#if locked}
		<CubesGeste node={cubes} answer={locked} showControls={false} />
	{:else}
		<!-- La réponse juste, sans geste : la vue coloriée, ou les hauteurs du bloc -->
		<CubesGeste node={cubes} solution />
	{/if}
{:else if patron?.spec?.task !== undefined && patron.errors.length === 0}
	{#if locked}
		<PatronGeste node={patron} answer={locked} showControls={false} />
	{:else}
		<!-- La réponse juste, sans geste : les faces attendues, ou le patron du prof -->
		<PatronGeste node={patron} solution />
	{/if}
{:else if solide?.spec?.kind === 'solide' && solide.spec.task !== undefined && solide.errors.length === 0}
	{#if locked}
		<SolideGeste node={solide} answer={locked} showControls={false} />
	{:else}
		<!-- La réponse juste, sans geste : la flèche attendue -->
		<SolideGeste node={solide} solution />
	{/if}
{:else if horloge?.spec?.placer !== undefined}
	{@const spec = horloge.spec}
	{#if locked}
		<HorlogePlacer node={horloge} answer={locked} showControls={false} />
	{:else}
		<!-- Le cadran à l'heure juste, sans `placer:` : dessiné seul -->
		<Horloge
			node={{
				...horloge,
				spec: {
					...spec,
					placer: undefined,
					times: [spec.placer!],
					sizeCm: spec.sizeCm ?? HORLOGE_SIZE_CM.placer
				}
			}}
		/>
	{/if}
{:else if monnaie?.spec?.build !== undefined && monnaie.spec.reserve !== undefined}
	{@const spec = monnaie.spec}
	{#if locked}
		<MonnaieConstruire
			{spec}
			build={spec.build!}
			reserve={spec.reserve!}
			answer={locked}
			showReserve={false}
		/>
	{:else}
		<Monnaie
			node={{
				...monnaie,
				spec: {
					...spec,
					build: undefined,
					reserve: undefined,
					sets: [monnaieSolution(spec.build!, spec.reserve!) ?? EMPTY_MONNAIE]
				}
			}}
		/>
	{/if}
{/if}
