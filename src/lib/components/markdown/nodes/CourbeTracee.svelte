<!--
	CourbeTracee — courbe à tracer point par point (```courbe + `tracer: courbe …`)
	============================================================================

	L'élève trace la courbe d'une fonction en posant ses points sur les nœuds de la
	grille (outil 60, `docs/archive/wip/outil-courbe-gestes-progress.md`) ; ils se relient de
	gauche à droite par une ligne brisée, redessinée à chaque point.

	- Toucher le repère pose un point sur le nœud le plus proche ; un point déjà posé
	  sur la même verticale est remplacé (une courbe n'a qu'un point par abscisse).
	- Toucher un point posé puis le glisser le déplace ; le toucher sans glisser le
	  retire.
	- Clavier : les flèches déplacent un curseur (un cran de grille), Entrée ou
	  Espace pose ou retire le point sous le curseur.
	- La courbe attendue n'est JAMAIS dans le DOM avant la correction : le repère
	  dessiné est celui du bloc sans `tracer:`, plus les points de l'élève.
	- Dans une question (`answers`, UNE case) : `x1;y1/x2;y2/…` triés par abscisse
	  (`curveAnswer`). Faux : une phrase par erreur et le repère juste à côté, la vraie
	  courbe en vert avec ses nœuds d'abscisse entière.
	- Sans `answers` (aperçu du prof, cours) : le même geste, rien de jugé.

	@module components/markdown/nodes/CourbeTracee
-->
<script lang="ts">
	import type { CourbeFunction, CourbeNode } from '#lib/ubumark/types/courbe.ts';
	import { COURBE_PAD, courbeFrame } from '#lib/ubumark/utils/courbe-scene.ts';
	import {
		moveByStep,
		nearestNode,
		pointText,
		startNode,
		type CourbePlacedPoint
	} from '#lib/ubumark/utils/courbe-placer.ts';
	import {
		CURVE_MAX_POINTS,
		curveAnswer,
		curveEvaluator,
		curveExpressionText,
		integerCurveNodes,
		readCurveAnswer,
		tracedCurveMistakes,
		withCurvePoint
	} from '#lib/ubumark/utils/courbe-tracee.ts';
	import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
	import Courbe, { type CourbeMark, type CourbeTrace } from './Courbe.svelte';
	import type { BuildCase } from './CollectionConstruire.svelte';

	interface Props {
		/** Repère à courbe à tracer (`spec.courbeTracee` défini) */
		node: CourbeNode;
		/** Une seule case : la courbe */
		answers?: BuildCase[];
		/** Avertissements d'auteur (par défaut : contexte d'édition) */
		showErrors?: boolean;
		class?: string;
	}

	let { node, answers, showErrors, class: className = '' }: Props = $props();

	/** Les points et la ligne de l'élève : la couleur d'accent, jamais le rouge de l'erreur */
	const STUDENT_COLOR = 'bleu' as const;
	/** La courbe juste, dans la correction */
	const SOLUTION_COLOR = 'vert' as const;
	/** Le curseur du clavier */
	const CURSOR_COLOR = 'gris' as const;
	/** Distance (px) sous laquelle toucher un point posé le reprend */
	const GRAB_DISTANCE = 18;

	let spec = $derived(node.spec!);
	let curve = $derived(spec.courbeTracee!);

	/**
	 * Points de l'élève, triés par abscisse : gardés ici, la case n'en garde que
	 * l'écriture. Relus quand la valeur de la case change (dérivé modifiable).
	 */
	let points = $derived<CourbePlacedPoint[]>(readCurveAnswer(answers?.[0]?.value ?? ''));
	let locked = $derived(answers?.some((a) => a.disabled) ?? false);

	/** Point repris par le doigt (son rang), et s'il a bougé depuis */
	let grabbed: number | null = null;
	let moved = false;
	let dragging = $state(false);
	/** Curseur du clavier : null tant que le clavier n'a pas servi */
	let cursor = $state<CourbePlacedPoint | null>(null);
	let zone: HTMLDivElement | undefined = $state();

	/** Le bloc sans `tracer:` : il se dessine seul */
	let base = $derived<CourbeNode>({
		...node,
		spec: { ...spec, courbeTracee: undefined },
		caseIndex: undefined
	});

	let marks = $derived<CourbeMark[]>([
		...(cursor ? [{ name: '', x: cursor.x, y: cursor.y, color: CURSOR_COLOR }] : []),
		...points.map((p) => ({ name: '', x: p.x, y: p.y, color: STUDENT_COLOR }))
	]);

	/** La ligne brisée de l'élève : un segment entre deux points consécutifs */
	let traces = $derived<CourbeTrace[]>(
		points.slice(1).map((p, i) => ({ from: points[i], to: p, color: STUDENT_COLOR }))
	);

	/** Verdict de la case */
	let verdict = $derived<boolean | null>(answers?.[0]?.isCorrect ?? null);

	let mistakes = $derived(
		verdict === false ? tracedCurveMistakes(answers?.[0]?.value ?? '', curve) : []
	);

	/** La vraie courbe, en vert sur [a ; b] : seulement dans la correction */
	let solutionNode = $derived.by<CourbeNode | null>(() => {
		if (verdict !== false) return null;
		let fn: CourbeFunction;
		try {
			fn = {
				name: curve.name === '' ? 'f' : curve.name,
				expression: curve.expression,
				ast: parseCustom(curveExpressionText(curve.expression)),
				domain: { min: curve.from, max: curve.to, minOpen: false, maxOpen: false },
				color: SOLUTION_COLOR,
				dashed: false,
				label: null,
				line: curve.line
			};
		} catch {
			return null;
		}
		return { ...base, spec: { ...base.spec!, functions: [...base.spec!.functions, fn] } };
	});

	let solutionMarks = $derived.by<CourbeMark[]>(() => {
		const f = curveEvaluator(curve.expression);
		if (verdict !== false || f === null) return [];
		return integerCurveNodes(spec, f, curve.from, curve.to).map((p) => ({
			name: '',
			x: p.x,
			y: p.y,
			color: SOLUTION_COLOR
		}));
	});

	let valueText = $derived.by(() => {
		const count =
			points.length === 0
				? 'aucun point'
				: `${points.length} point${points.length > 1 ? 's' : ''} : ${points.map((p) => pointText(p.x, p.y)).join(', ')}`;
		return cursor ? `curseur en ${pointText(cursor.x, cursor.y)} ; ${count}` : count;
	});

	function commit(next: CourbePlacedPoint[]) {
		points = next;
		answers?.[0]?.onChange(curveAnswer(next));
	}

	/** Poser un point (il remplace celui de même abscisse) */
	function put(p: CourbePlacedPoint) {
		if (locked) return;
		const same = points.find((q) => q.x === p.x && q.y === p.y);
		if (same) return;
		if (points.length >= CURVE_MAX_POINTS && !points.some((q) => q.x === p.x)) return;
		commit(withCurvePoint(points, p));
	}

	/** Retirer le point de rang i */
	function removeAt(i: number) {
		if (locked) return;
		commit(points.filter((_, k) => k !== i));
	}

	/** Cadre de la figure dans la boîte du SVG : échelle de l'écran */
	function frameOf(): { rect: DOMRect; scale: number } | null {
		const svg = zone?.querySelector('svg');
		if (!svg) return null;
		const rect = svg.getBoundingClientRect();
		const viewBoxWidth = svg.viewBox.baseVal.width;
		if (rect.width === 0 || viewBoxWidth === 0) return null;
		return { rect, scale: rect.width / viewBoxWidth };
	}

	/** Le nœud sous le doigt */
	function nodeAt(event: { clientX: number; clientY: number }): CourbePlacedPoint | null {
		const frame = frameOf();
		if (frame === null) return null;
		const { width, height } = courbeFrame(spec.size);
		const w = spec.window;
		const px = (event.clientX - frame.rect.left) / frame.scale - COURBE_PAD;
		const py = (event.clientY - frame.rect.top) / frame.scale - COURBE_PAD;
		return nearestNode(
			spec,
			w.xMin + (px / width) * (w.xMax - w.xMin),
			w.yMax - (py / height) * (w.yMax - w.yMin)
		);
	}

	/** Le point posé le plus proche du doigt, à portée ; null sinon */
	function pointNear(event: { clientX: number; clientY: number }): number | null {
		const frame = frameOf();
		if (frame === null) return null;
		const { width, height } = courbeFrame(spec.size);
		const w = spec.window;
		let best: { i: number; distance: number } | null = null;
		points.forEach((p, i) => {
			const x =
				frame.rect.left + (COURBE_PAD + ((p.x - w.xMin) / (w.xMax - w.xMin)) * width) * frame.scale;
			const y =
				frame.rect.top + (COURBE_PAD + ((w.yMax - p.y) / (w.yMax - w.yMin)) * height) * frame.scale;
			const distance = Math.hypot(x - event.clientX, y - event.clientY);
			if (distance <= GRAB_DISTANCE && (best === null || distance < best.distance)) {
				best = { i, distance };
			}
		});
		return (best as { i: number } | null)?.i ?? null;
	}

	/** iPhone : doigt posé sur un point, la page ne défile pas (sinon le glisser attend) */
	function handleTouchStart(event: TouchEvent) {
		if (locked || event.touches.length !== 1) return;
		if (pointNear(event.touches[0]) !== null) event.preventDefault();
	}

	$effect(() => {
		const el = zone;
		if (!el) return;
		el.addEventListener('touchstart', handleTouchStart, { passive: false });
		return () => el.removeEventListener('touchstart', handleTouchStart);
	});

	function handlePointerDown(event: PointerEvent) {
		if (locked || event.button !== 0) return;
		cursor = null;
		grabbed = pointNear(event);
		moved = false;
		if (grabbed === null) {
			const p = nodeAt(event);
			if (p === null) return;
			put(p);
			grabbed = points.findIndex((q) => q.x === p.x && q.y === p.y);
			moved = true;
		}
		dragging = true;
		zone?.setPointerCapture?.(event.pointerId);
	}

	function handlePointerMove(event: PointerEvent) {
		if (!dragging || grabbed === null) return;
		const p = nodeAt(event);
		const current = points[grabbed];
		if (p === null || !current || (p.x === current.x && p.y === current.y)) return;
		// Verticale d'un autre point : le glisser passe par-dessus sans l'effacer
		if (points.some((q, k) => k !== grabbed && q.x === p.x)) return;
		const next = withCurvePoint(
			points.filter((_, k) => k !== grabbed),
			p
		);
		commit(next);
		grabbed = next.findIndex((q) => q.x === p.x && q.y === p.y);
		moved = true;
	}

	function handlePointerUp() {
		// Un point posé, touché sans glisser : retiré
		if (dragging && grabbed !== null && !moved) removeAt(grabbed);
		dragging = false;
		grabbed = null;
	}

	function handleKeyDown(event: KeyboardEvent) {
		if (locked) return;
		const steps: Record<string, [number, number]> = {
			ArrowRight: [1, 0],
			ArrowLeft: [-1, 0],
			ArrowUp: [0, 1],
			ArrowDown: [0, -1]
		};
		const step = steps[event.key];
		if (step) {
			event.preventDefault();
			cursor = cursor ? moveByStep(spec, cursor, step[0], step[1]) : startNode(spec);
			return;
		}
		if (event.key === 'Enter' || event.key === ' ') {
			event.preventDefault();
			const at = cursor ?? startNode(spec);
			cursor = at;
			const i = points.findIndex((q) => q.x === at.x && q.y === at.y);
			if (i === -1) put(at);
			else removeAt(i);
		}
	}
</script>

<div class="tracee-bloc my-2 flex flex-col items-center gap-1 {className}">
	<div
		bind:this={zone}
		class="tracee-zone w-full rounded-md border py-3"
		class:tracee-juste={verdict === true}
		class:tracee-faux={verdict === false}
		class:tracee-verrouille={locked}
		role="slider"
		tabindex={locked ? -1 : 0}
		aria-label="Repère : les points de ta courbe (flèches pour se déplacer, Entrée pour poser ou retirer un point)"
		aria-valuemin={0}
		aria-valuemax={CURVE_MAX_POINTS}
		aria-valuenow={points.length}
		aria-valuetext={valueText}
		aria-disabled={locked}
		onpointerdown={handlePointerDown}
		onpointermove={handlePointerMove}
		onpointerup={handlePointerUp}
		onpointercancel={handlePointerUp}
		onkeydown={handleKeyDown}
		onblur={() => (cursor = null)}
	>
		<Courbe node={base} {showErrors} {marks} {traces} />
	</div>

	{#if verdict !== null}
		<p class="sr-only" role="status">
			{verdict ? 'réponse juste' : 'réponse fausse'}
		</p>
	{/if}

	{#if verdict === false}
		{#each mistakes as mistake (mistake)}
			<p class="text-sm">{mistake}</p>
		{/each}
		{#if solutionNode}
			<div class="tracee-correction flex w-full flex-col items-center gap-1">
				<p class="text-sm font-medium text-muted-foreground">Correction</p>
				<Courbe node={solutionNode} showErrors={false} marks={solutionMarks} />
			</div>
		{/if}
	{/if}
</div>

<style>
	.tracee-zone {
		border-color: transparent;
		cursor: pointer;
		/* Le défilement vertical reste à la page ; le doigt posé sur un point le garde */
		touch-action: pan-y;
		-webkit-user-select: none;
		user-select: none;
		-webkit-touch-callout: none;
	}

	.tracee-zone:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 2px;
	}

	.tracee-verrouille {
		cursor: default;
	}

	.tracee-juste {
		border-color: var(--color-success);
		border-width: 2px;
	}

	.tracee-faux {
		border-color: var(--color-destructive);
		border-width: 2px;
	}
</style>
