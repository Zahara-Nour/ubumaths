<!--
	SolideGeste — vecteur à tracer sur un solide (```solide + `tracer:`)
	===================================================================

	Chantier `solide-vecteur`, lot 2 (`docs/wip/solide-vecteur-progress.md`, Phase 0,
	points 2 à 5). Le solide est dessiné comme `Solide.svelte` (même scène que le PDF).

	- Les points cliquables (sommets nommés, puis points déclarés) sont des boutons
	  « Point A » posés sur la figure. Toucher un point pose l'origine, puis
	  l'extrémité ; les boutons « Origine » / « Extrémité » choisissent ce que le
	  prochain toucher pose. Dès que les deux sont posés et distincts, une flèche
	  les relie (le dessin d'un vecteur donné, `solideArrowBetween`).
	- Origine imposée (`depuis A`) : A est posée d'office (ni bouton, ni toucher) ;
	  aucun bouton « Extrémité » non plus (il ne choisirait rien), seul « Effacer » reste.
	- Réponse de la case : `A/G` (`solideAnswer`). Rien n'est émis avant un toucher :
	  le cadre, le dessin et les noms ne donnent aucune réponse.
	- Faux : la phrase (`solideVectorMistake`, formules rendues en ubumark en ligne)
	  et la flèche juste en vert sur un second dessin.
	- Sans `answer` (aperçu du prof, cours) : le même geste, rien de jugé.
	  `solution` : la flèche juste, sans geste (bonne réponse, verso de la copie).
	- Nom accessible : jamais la forme du solide (cube, pavé…) ni la flèche attendue.
	- `tourner: oui` (chantier `solides-3d`, lot 5 ; journal, § 12) : toucher un
	  point sans glisser le pose, glisser tourne la figure (même parti d'un point,
	  rien n'est posé). Anneaux, points choisis et flèche suivent ; la vue ne
	  compte pas dans la réponse. Flèches du clavier et Échap comme sur
	  `Solide.svelte`, depuis la figure ou depuis un point. Deux points au même
	  endroit de l'écran : le toucher pose celui de devant (`solideTouchedPoint`) ;
	  au clavier, chaque point reste lui-même. La figure verrouillée et celle de la
	  correction tournent encore, chacune de son côté (`solide-rotation.svelte.ts`).

	@module components/markdown/nodes/SolideGeste
-->
<script lang="ts">
	import { createSolideRotation, type SolideRotation } from './solide-rotation.svelte.ts';
	import SolideRotationNote from './SolideRotationNote.svelte';
	import SolideVueDeDepart from './SolideVueDeDepart.svelte';
	import type { EspaceNode, SolideSpec } from '#lib/ubumark/types/espace.ts';
	import { ESPACE_MARGIN, ESPACE_STROKE } from '#lib/ubumark/utils/espace-scene.ts';
	import {
		SOLIDE_DASH,
		SOLIDE_DOT_RADIUS,
		SOLIDE_LABEL_SIZE,
		SOLIDE_SUB_SCALE,
		solideLineStroke,
		solideArrowBetween,
		solideLabel,
		type SolideScene
	} from '#lib/ubumark/utils/espace-solides.ts';
	import {
		readSolideAnswer,
		solideAnswer,
		solideClickablePoints,
		solidePointAt,
		solidePointNearness,
		solideSolutionVector,
		solideTouchedPoint,
		solideVectorMistake,
		type SolideVectorEnds
	} from '#lib/ubumark/utils/solide-gestes.ts';
	import InlineMarkdown from '../InlineMarkdown.svelte';
	import type { BuildCase } from './CollectionConstruire.svelte';

	interface Props {
		/** Solide à geste (`spec.task` défini) */
		node: EspaceNode;
		/** La case de la question ; absente : geste libre, rien de jugé */
		answer?: BuildCase;
		/** La flèche juste, sans geste */
		solution?: boolean;
		/** false : sans bouton « Effacer » (copie corrigée) */
		showControls?: boolean;
		class?: string;
	}

	let {
		node,
		answer,
		solution = false,
		showControls = true,
		class: className = ''
	}: Props = $props();

	/** Rayon (cm) maximal de la zone qui reçoit le toucher : ~15 px sur la figure de 4 cm */
	const HIT_RADIUS = 0.45;
	/**
	 * Figure que l'on tourne : la zone ne descend pas sous ce rayon (cm) quand deux points se
	 * rapprochent à l'écran — là où deux zones se recouvrent, le toucher pose le point le plus
	 * près du doigt, et celui de devant s'ils sont au même endroit (`solideTouchedPoint`)
	 */
	const HIT_MIN = 0.2;
	/** Deux points à moins de cet écart (cm) à l'écran : au même endroit */
	const SAME_SPOT = 1e-6;
	/** Rayon (cm) de l'anneau qui montre qu'un point se touche, et du point choisi */
	const RING_RADIUS = 0.15;
	const CHOSEN_RADIUS = 0.2;
	/** La flèche se distingue des arêtes : un peu plus épaisse */
	const ARROW_STROKE = ESPACE_STROKE * 1.4;

	// Seul un solide à geste arrive ici (aiguillage d'`Espace.svelte`, des cases)
	let spec = $derived(node.spec as SolideSpec);
	let task = $derived(spec.task!);
	let rotatable = $derived(spec.rotate === true && node.errors.length === 0);
	/** Deux figures, deux rotations : celle de l'élève (ou de la bonne réponse), celle de la correction */
	const rotationOptions = {
		source: () => node.source,
		spec: () => spec,
		rotatable: () => rotatable
	};
	const mainRotation = createSolideRotation(rotationOptions);
	const correctionRotation = createSolideRotation(rotationOptions);
	// `spec` n'est jamais null ici : la scène non plus
	let scene = $derived(mainRotation.scene!);
	let clickable = $derived(solideClickablePoints(spec));
	/**
	 * Rayon des zones de toucher : HIT_RADIUS, réduit à la moitié de la plus petite distance
	 * entre deux points à l'écran (pavé aplati, points déclarés serrés) — deux zones qui se
	 * chevauchent donneraient le toucher à la dernière dessinée. Deux points au même endroit
	 * (A(1 ; 0 ; 0) et I d'un repère) ne comptent pas : ils rendraient toute la figure intouchable
	 */
	let hitRadius = $derived.by(() => {
		const at = clickable.map((c) => solidePointAt(scene, c.index));
		let radius = HIT_RADIUS;
		for (let i = 0; i < at.length; i++) {
			for (let j = i + 1; j < at.length; j++) {
				const gap = Math.hypot(at[i].x - at[j].x, at[i].y - at[j].y);
				if (gap > SAME_SPOT) radius = Math.min(radius, gap / 2);
			}
		}
		return rotatable ? Math.max(HIT_MIN, radius) : radius;
	});
	let locked = $derived(solution || (answer?.disabled ?? false));
	let verdict = $derived<boolean | null>(solution ? null : (answer?.isCorrect ?? null));
	let value = $derived(answer?.value ?? '');

	/** Origine imposée (`depuis A`) : son nom, posée d'office ; null : libre */
	let fixedName = $derived(
		task.origin === null ? null : (clickable.find((c) => c.index === task.origin)?.name ?? null)
	);
	let solutionEnds = $derived(solideSolutionVector(spec));

	/** Points au format de l'attribut `points`, marge comprise */
	const pointsOf = (points: { x: number; y: number }[]) =>
		points.map((p) => `${p.x + ESPACE_MARGIN},${p.y + ESPACE_MARGIN}`).join(' ');

	/** Indice (sommets, puis points déclarés) du point de ce nom */
	const indexOf = (name: string | null) => clickable.find((c) => c.name === name)?.index ?? null;

	/**
	 * Origine et extrémité de l'élève : relues quand la valeur de la case change,
	 * réassignées à chaque geste (dérivé modifiable). Origine imposée : posée d'office.
	 */
	let ends = $derived.by<{ from: string | null; to: string | null }>(() => {
		const read = readSolideAnswer(value);
		return { from: fixedName ?? read.from, to: read.to };
	});

	/** Ce que pose le prochain toucher ; origine imposée : toujours l'extrémité */
	let chosen = $state<'from' | 'to'>('from');
	let active = $derived(fixedName === null ? chosen : 'to');

	/** La flèche de l'élève, dès que ses deux bouts sont posés et distincts */
	let drawn = $derived.by<SolideVectorEnds | null>(() => {
		const from = indexOf(ends.from);
		const to = indexOf(ends.to);
		return from === null || to === null || from === to ? null : { from, to };
	});

	/** Rien à effacer : ni extrémité, ni origine libre */
	let nothing = $derived(ends.to === null && (fixedName !== null || ends.from === null));

	function arrowOf(drawing: SolideScene, arrow: SolideVectorEnds) {
		return solideArrowBetween(solidePointAt(drawing, arrow.from), solidePointAt(drawing, arrow.to));
	}

	function pick(name: string) {
		if (locked) return;
		ends = active === 'from' ? { from: name, to: ends.to } : { from: ends.from, to: name };
		if (active === 'from') chosen = 'to';
		answer?.onChange(solideAnswer(ends.from, ends.to));
	}

	/**
	 * Toucher (doigt, souris) d'un point. Figure que l'on tourne : deux points peuvent se trouver
	 * au même endroit de l'écran — c'est celui de devant qui est posé. Clic sans position
	 * (lecteur d'écran, `click()`) : le point lui-même.
	 */
	function touchPoint(event: MouseEvent, name: string) {
		const svg = (event.currentTarget as SVGElement).ownerSVGElement;
		if (!rotatable || event.detail === 0 || svg === null) {
			pick(name);
			return;
		}
		const box = svg.getBoundingClientRect();
		const width = scene.width + 2 * ESPACE_MARGIN;
		const height = scene.height + 2 * ESPACE_MARGIN;
		const touch = {
			x: ((event.clientX - box.left) / box.width) * width - ESPACE_MARGIN,
			y: ((event.clientY - box.top) / box.height) * height - ESPACE_MARGIN
		};
		const nearness = solidePointNearness(spec, mainRotation.vue);
		const zones = clickable
			.filter((c) => c.name !== fixedName)
			.map((c) => ({
				index: c.index,
				at: solidePointAt(scene, c.index),
				nearness: nearness[c.index]
			}));
		const index = solideTouchedPoint(zones, touch, hitRadius);
		pick(clickable.find((c) => c.index === index)?.name ?? name);
	}

	function handlePointKey(event: KeyboardEvent, name: string) {
		if (event.key !== ' ' && event.key !== 'Enter') return;
		event.preventDefault();
		pick(name);
	}

	function clearAll() {
		if (locked) return;
		ends = { from: fixedName, to: null };
		chosen = 'from';
		answer?.onChange('');
	}

	let mistake = $derived(verdict === false ? solideVectorMistake(value, spec) : null);

	/** Nom accessible d'un point : son état dit s'il est l'origine ou l'extrémité */
	function pointLabel(name: string): string {
		if (name === ends.from) return `Point ${name}, origine`;
		if (name === ends.to) return `Point ${name}, extrémité`;
		return `Point ${name}`;
	}
</script>

<SolideRotationNote {node} />

{#snippet figure(
	rotation: SolideRotation,
	arrow: SolideVectorEnds | null,
	kind: 'eleve' | 'juste',
	markers: boolean
)}
	{@const scene = rotation.scene!}
	{@const width = scene.width + 2 * ESPACE_MARGIN}
	{@const height = scene.height + 2 * ESPACE_MARGIN}
	<!-- Figure que l'on peut tourner : le clavier l'atteint (flèches, Échap), son nom le dit -->
	<!-- svelte-ignore a11y_no_noninteractive_tabindex, a11y_no_noninteractive_element_interactions -->
	<svg
		xmlns="http://www.w3.org/2000/svg"
		viewBox="0 0 {width} {height}"
		role="group"
		aria-label={markers ? `${solideLabel(spec)}, points à toucher` : solideLabel(spec)}
		class="solide-figure"
		class:solide-verrouille={locked}
		class:solide-tournante={rotatable}
		class:solide-saisie={rotation.dragging}
		tabindex={rotatable ? 0 : undefined}
		onpointerdown={rotatable ? rotation.handlePointerDown : undefined}
		onpointermove={rotatable ? rotation.handlePointerMove : undefined}
		onpointerup={rotatable ? rotation.handlePointerEnd : undefined}
		onpointercancel={rotatable ? rotation.handlePointerEnd : undefined}
		onkeydown={rotatable ? rotation.handleKeyDown : undefined}
		onkeyup={rotatable ? rotation.handleKeyUp : undefined}
		onfocusout={rotatable ? rotation.handleBlur : undefined}
		{@attach rotatable ? rotation.attach : undefined}
		style:width="{width}cm"
		style:aspect-ratio="{width} / {height}"
		fill="none"
		stroke-linecap="round"
		stroke-linejoin="round"
	>
		{#each scene.fills as fill, i (i)}
			<polygon class="solide-face-marquee" points={pointsOf(fill)} />
		{/each}
		{#if scene.section}
			<polygon class="solide-section" points={pointsOf(scene.section)} />
		{/if}
		<!-- Plans, droites, segments donnés (outil n° 74) : dessinés comme sur Solide.svelte,
		     sous les points ; ils ne prennent pas le toucher -->
		{#each scene.plans ?? [] as plan, i (i)}
			<polygon
				class="solide-plan"
				class:solide-plan-second={i === 1}
				points={pointsOf(plan.fill)}
			/>
		{/each}
		{#each scene.lines as line, i (i)}
			<polyline
				class="solide-trait"
				points={pointsOf(line.points)}
				stroke-width={solideLineStroke(line)}
				stroke-dasharray={line.dashed ? SOLIDE_DASH.join(' ') : undefined}
			/>
		{/each}
		{#each scene.plans ?? [] as plan, i (i)}
			{#each plan.border as piece, j (j)}
				<polyline
					class="solide-plan-bord"
					class:solide-plan-second={i === 1}
					points={pointsOf(piece.points)}
					stroke-width={solideLineStroke(piece)}
					stroke-dasharray={piece.dashed ? SOLIDE_DASH.join(' ') : undefined}
				/>
			{/each}
		{/each}
		{#each scene.droites ?? [] as pieces, i (i)}
			{#each pieces as piece, j (j)}
				<polyline
					class="solide-droite"
					points={pointsOf(piece.points)}
					stroke-width={solideLineStroke(piece)}
					stroke-dasharray={piece.dashed ? SOLIDE_DASH.join(' ') : undefined}
				/>
			{/each}
		{/each}
		{#each scene.segments ?? [] as piece, i (i)}
			<polyline
				class="solide-droite"
				points={pointsOf(piece.points)}
				stroke-width={solideLineStroke(piece)}
				stroke-dasharray={piece.dashed ? SOLIDE_DASH.join(' ') : undefined}
			/>
		{/each}
		{#each scene.ticks ?? [] as [from, to], i (i)}
			<line
				class="solide-trait solide-graduation"
				x1={from.x + ESPACE_MARGIN}
				y1={from.y + ESPACE_MARGIN}
				x2={to.x + ESPACE_MARGIN}
				y2={to.y + ESPACE_MARGIN}
				stroke-width={ESPACE_STROKE}
				stroke-linecap="butt"
			/>
		{/each}
		{#each scene.arrows as given, i (i)}
			<line
				class="solide-trait"
				x1={given.shaft[0].x + ESPACE_MARGIN}
				y1={given.shaft[0].y + ESPACE_MARGIN}
				x2={given.shaft[1].x + ESPACE_MARGIN}
				y2={given.shaft[1].y + ESPACE_MARGIN}
				stroke-width={given.small ? ESPACE_STROKE * 0.8 : ESPACE_STROKE}
			/>
			<polygon class="solide-pointe" points={pointsOf(given.head)} />
		{/each}
		{#each scene.dots as dot, i (i)}
			<circle
				class="solide-point"
				cx={dot.x + ESPACE_MARGIN}
				cy={dot.y + ESPACE_MARGIN}
				r={SOLIDE_DOT_RADIUS}
			/>
		{/each}
		{#each scene.labels as label, i (i)}
			<text
				class="solide-etiquette"
				x={label.at.x + ESPACE_MARGIN}
				y={label.at.y + ESPACE_MARGIN}
				font-size={SOLIDE_LABEL_SIZE}
				text-anchor="middle"
				dominant-baseline="central"
				>{label.text}{#if label.sub}<tspan
						font-size={SOLIDE_LABEL_SIZE * SOLIDE_SUB_SCALE}
						dy={SOLIDE_LABEL_SIZE * 0.3}>{label.sub}</tspan
					>{/if}</text
			>
		{/each}
		{#if markers}
			{#each clickable as c (c.index)}
				{@const at = solidePointAt(scene, c.index)}
				{@const isFrom = c.name === ends.from}
				{@const isTo = c.name === ends.to}
				{#if c.name === fixedName}
					<!-- Origine imposée : posée d'office, ni touchée ni reprise -->
					<circle
						class="solide-choisi solide-origine"
						cx={at.x + ESPACE_MARGIN}
						cy={at.y + ESPACE_MARGIN}
						r={CHOSEN_RADIUS}
					/>
				{:else}
					<!-- Anneau qui dit « ce point se touche » ; l'extrémité le garde : un disque bleu cacherait
					     la pointe de la flèche -->
					<circle
						class="solide-anneau"
						class:solide-choisi={isFrom}
						cx={at.x + ESPACE_MARGIN}
						cy={at.y + ESPACE_MARGIN}
						r={isFrom ? CHOSEN_RADIUS : RING_RADIUS}
					/>
					<!-- Zone de toucher confortable (doigt), invisible, autour de l'anneau -->
					<circle
						class="solide-cliquable"
						cx={at.x + ESPACE_MARGIN}
						cy={at.y + ESPACE_MARGIN}
						r={hitRadius}
						role="button"
						tabindex={locked ? -1 : 0}
						aria-label={pointLabel(c.name)}
						aria-pressed={isFrom || isTo}
						aria-disabled={locked}
						onclick={(event) => touchPoint(event, c.name)}
						onkeydown={(event) => handlePointKey(event, c.name)}
					/>
				{/if}
			{/each}
		{/if}
		<!-- Flèche par-dessus les points : sa pointe reste visible sur le point choisi -->
		{#if arrow !== null}
			{@const drawing = arrowOf(scene, arrow)}
			<g class={kind === 'juste' ? 'solide-fleche-juste' : 'solide-fleche-eleve'}>
				<line
					class="solide-fleche-trait"
					x1={drawing.shaft[0].x + ESPACE_MARGIN}
					y1={drawing.shaft[0].y + ESPACE_MARGIN}
					x2={drawing.shaft[1].x + ESPACE_MARGIN}
					y2={drawing.shaft[1].y + ESPACE_MARGIN}
					stroke-width={ARROW_STROKE}
				/>
				<polygon class="solide-fleche-pointe" points={pointsOf(drawing.head)} />
			</g>
		{/if}
	</svg>
	{#if rotatable}
		<SolideVueDeDepart moved={rotation.moved} onreset={rotation.resetFromButton} />
	{/if}
{/snippet}

<div class="solide-geste my-2 flex flex-col items-center gap-2 {className}">
	<div
		class="solide-cadre flex flex-col items-center gap-1 rounded-md border p-2"
		class:solide-juste={verdict === true}
		class:solide-faux={verdict === false}
	>
		{#if solution}
			<!-- La réponse juste : la flèche en vert, rien à toucher -->
			{@render figure(mainRotation, solutionEnds, 'juste', false)}
		{:else}
			{@render figure(mainRotation, drawn, 'eleve', true)}
		{/if}
	</div>

	{#if showControls && !locked}
		<div class="flex flex-wrap justify-center gap-1" role="group" aria-label="Ce que tu places">
			{#if fixedName === null}
				<button
					type="button"
					class="solide-bouton"
					class:solide-bouton-actif={active === 'from'}
					class:solide-bouton-absent={ends.from === null}
					aria-pressed={active === 'from'}
					aria-label={ends.from === null ? 'Origine' : `Origine : point ${ends.from}`}
					onclick={() => (chosen = 'from')}
				>
					Origine
				</button>
				<button
					type="button"
					class="solide-bouton"
					class:solide-bouton-actif={active === 'to'}
					class:solide-bouton-absent={ends.to === null}
					aria-pressed={active === 'to'}
					aria-label={ends.to === null ? 'Extrémité' : `Extrémité : point ${ends.to}`}
					onclick={() => (chosen = 'to')}
				>
					Extrémité
				</button>
			{/if}
			<button type="button" class="solide-bouton" disabled={nothing} onclick={clearAll}>
				Effacer
			</button>
		</div>
	{/if}

	{#if verdict !== null}
		<p class="sr-only" role="status">
			{verdict ? 'réponse juste' : 'réponse fausse'}
		</p>
	{/if}

	{#if verdict === false}
		{#if mistake !== null}
			<p class="text-sm"><InlineMarkdown content={mistake.text} /></p>
		{/if}
		{#if solutionEnds !== null}
			<div class="solide-correction flex flex-col items-center gap-1">
				<p class="text-sm font-medium text-muted-foreground">Correction</p>
				{@render figure(correctionRotation, solutionEnds, 'juste', false)}
			</div>
		{/if}
	{/if}
</div>

<style>
	.solide-figure {
		max-width: min(100%, var(--espace-taille, 100%));
		height: auto;
		-webkit-user-select: none;
		user-select: none;
		-webkit-touch-callout: none;
	}

	/* Figure que l'on peut tourner : le doigt la tourne au lieu de faire défiler la page ;
	   rien n'est rogné pendant le passage d'une vue à l'autre */
	.solide-tournante {
		touch-action: none;
		cursor: grab;
		overflow: visible;
		border-radius: 0.5rem;
	}

	.solide-tournante.solide-saisie,
	.solide-tournante.solide-saisie .solide-cliquable {
		cursor: grabbing;
	}

	.solide-tournante:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 2px;
	}

	.solide-cadre {
		border-color: transparent;
	}

	.solide-juste {
		border-color: var(--color-success);
		border-width: 2px;
	}

	.solide-faux {
		border-color: var(--color-destructive);
		border-width: 2px;
	}

	.solide-trait {
		stroke: var(--color-foreground);
	}

	/* Face marquée : translucide, les arêtes cachées restent visibles à travers */
	.solide-face-marquee {
		fill: color-mix(in srgb, var(--color-foreground) 18%, transparent);
		stroke: none;
	}

	.solide-section {
		fill: color-mix(in srgb, var(--color-fig-orange) 40%, transparent);
		stroke: none;
	}

	/* Droite, segment, angle droit donnés : comme sur Solide.svelte */
	.solide-droite {
		stroke: var(--color-fig-bleu);
	}

	/* Plan donné : comme sur Solide.svelte (vert, le second en violet) */
	.solide-plan {
		--solide-plan: var(--color-fig-vert);
		fill: color-mix(in srgb, var(--solide-plan) 28%, transparent);
		stroke: none;
	}

	.solide-plan-bord {
		--solide-plan: var(--color-fig-vert);
		stroke: var(--solide-plan);
	}

	.solide-plan.solide-plan-second,
	.solide-plan-bord.solide-plan-second {
		--solide-plan: var(--color-fig-violet);
	}

	.solide-point,
	.solide-pointe,
	.solide-etiquette {
		fill: var(--color-foreground);
		stroke: none;
	}

	/* Les noms et les traits ne reçoivent jamais le toucher */
	.solide-trait,
	.solide-droite,
	.solide-plan,
	.solide-plan-bord,
	.solide-point,
	.solide-pointe,
	.solide-etiquette,
	.solide-fleche-eleve,
	.solide-fleche-juste {
		pointer-events: none;
	}

	/* La seule couleur d'accent : la flèche de l'élève et ses deux points ; la juste en vert */
	.solide-fleche-eleve {
		--fleche: var(--color-fig-bleu);
	}

	.solide-fleche-juste {
		--fleche: var(--color-fig-vert);
	}

	.solide-fleche-trait {
		stroke: var(--fleche);
	}

	.solide-fleche-pointe {
		fill: var(--fleche);
		stroke: none;
	}

	/* Anneau qui dit « ce point se touche » */
	.solide-anneau {
		fill: var(--color-background);
		stroke: color-mix(in srgb, var(--color-foreground) 60%, transparent);
		stroke-width: 0.04;
		pointer-events: none;
	}

	/* stroke-width explicite : sinon 1 unité du viewBox, soit 1 cm (disque géant) */
	.solide-choisi {
		fill: var(--color-fig-bleu);
		stroke: var(--color-fig-bleu);
		stroke-width: 0.04;
	}

	.solide-origine {
		pointer-events: none;
	}

	/* Zone de toucher invisible, plus large que l'anneau */
	.solide-cliquable {
		fill: transparent;
		stroke: none;
		cursor: pointer;
	}

	.solide-verrouille .solide-cliquable {
		cursor: default;
	}

	/*
	 * Focus : un trait, pas un `outline` — dans un SVG, l'outline se compte en
	 * unités du dessin (1 unité = 1 cm)
	 */
	.solide-cliquable:focus {
		outline: none;
	}

	.solide-cliquable:focus-visible {
		stroke: var(--color-ring);
		stroke-width: 0.06;
	}

	.solide-bouton {
		display: flex;
		min-height: 2.75rem;
		min-width: 2.75rem;
		align-items: center;
		justify-content: center;
		border: 1px solid var(--color-border);
		border-radius: var(--radius-md);
		background: var(--color-background);
		padding: 0 0.75rem;
		font-size: 0.875rem;
		font-weight: 600;
	}

	.solide-bouton:hover:not(:disabled) {
		background: var(--color-muted);
	}

	/* Bout pas encore posé : bord en pointillés */
	.solide-bouton-absent {
		border-style: dashed;
	}

	.solide-bouton-actif {
		border-color: var(--color-fig-bleu);
		background: var(--color-fig-bleu);
		color: var(--color-background);
	}

	.solide-bouton:disabled {
		opacity: 0.4;
	}
</style>
