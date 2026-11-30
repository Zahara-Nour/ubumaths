<!--
	FigureCodesView — case « figure » d'un bloc ```figure-a-completer à `verifier: codes …`
	==================================================================================

	Outil n° 86 (chantier `outil-figure-codes`, phase 0 validée par David le 2026-11-29,
	`docs/wip/outil-figure-codes-progress.md`) : sur un polygone tracé, l'élève pose les noms
	des sommets et les codes, qui sont jugés d'après l'énoncé (`questions/construction/codes.ts`).

	- outil Noms : les noms des sommets sont cachés ; l'élève touche une lettre, puis un
	  sommet. Une lettre déjà posée change de sommet. Toucher un sommet nommé, sans lettre
	  choisie, retire sa lettre ;
	- outil Codes : toucher un côté pose un trait ; le toucher encore : deux, trois, puis
	  rien. Toucher un coin, à l'intérieur du polygone, fait tourner son code : petit carré de
	  l'angle droit, un, deux, trois petits arcs (angles de même mesure, outil n° 91), puis
	  rien. Un sommet de plus de deux côtés (pied d'une hauteur, outil n° 92) a une cible par
	  coin ;
	- symétrie à coder (outil n° 94, `codes symetrique A par d`) : [AA'] se touche en deux
	  moitiés, et son pied sur l'axe a quatre coins ; l'axe lui-même ne prend pas de trait ;
	- clavier : sommets, côtés et coins sont des boutons (Tab, puis Entrée ou Espace) ;
	- « Effacer » retire le dernier code ou le dernier nom posé ;
	- correction (`showSolution`, ou réponse fausse) : les noms et les codes attendus seuls,
	  en vert (ceux de l'élève s'y mêleraient).

	Une vue à part de `FigureACompleterView` : rien n'y est tracé, la réponse n'est pas un
	tracé. Importé UNIQUEMENT par `FigureBlock` via `import()`.

	@module components/markdown/nodes/FigureCodesView
-->
<script lang="ts">
	import type { FigureNode } from '#lib/ubumark/types/figure.ts';
	import type { FigureScene } from '#lib/ubumark/utils/figure-scene.ts';
	import type { CodesCheck } from '#lib/ubumark/types/construction.ts';
	import { createTransformer } from '#lib/geometry-core/viewport/viewport.ts';
	// Inscrit aussi le calcul des positions du juge (effet de bord voulu, cf. positions.ts)
	import '#lib/questions/construction/positions-setup.ts';
	import { constructionShapes } from '#lib/questions/construction/positions.ts';
	import type { FigureShapes } from '#lib/questions/construction/symmetry.ts';
	import {
		codesCorners,
		codesNameHeadings,
		codesNamePositions,
		codesSides,
		codesSolution,
		codesVertices,
		cornerPlacement,
		footOf,
		parseCodesAnswer,
		placedCorner,
		serializeCodesAnswer,
		type CodesCorner,
		type CodesSide,
		type CodesVertex,
		type PlacedCode,
		type PlacedTicks
	} from '#lib/questions/construction/codes.ts';
	import type { ConstructionAnswerInput } from '#lib/questions/construction/drawing.ts';
	import type { Position } from '#lib/questions/construction/judge.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import FigureBlockView from './FigureBlockView.svelte';

	interface Props {
		node: FigureNode;
		errorsVisible: boolean;
		/** Case de la question : l'élève pose */
		answer?: ConstructionAnswerInput;
		/** Mode correction : les noms et les codes attendus */
		showSolution?: boolean;
		class?: string;
	}

	type CodesTool = 'noms' | 'codes';

	let {
		node,
		errorsVisible,
		answer,
		showSolution = false,
		class: className = ''
	}: Props = $props();

	/** Longueur d'un trait, côté du petit carré (px) */
	const MARK = 8;
	/** Écart entre deux traits d'un même côté (px) */
	const TICK_GAP = 4;
	/** Distance du nom à son sommet (px) */
	const NAME_OFFSET = 15;
	/** Rayon du premier petit arc d'un coin, écart entre deux arcs (px) */
	const ARC_RADIUS = 14;
	const ARC_GAP = 3;
	/** Distance du bouton d'un coin à son sommet, vers l'intérieur (px) ; plus loin dans un coin étroit */
	const CORNER_OFFSET = 28;
	const CORNER_OFFSET_MAX = 60;
	/** Rayon du bouton d'un coin (px) */
	const CORNER_RADIUS = 12;
	const TOOL_LABELS: Record<CodesTool, string> = { noms: 'Noms', codes: 'Codes' };

	/** Outil et lettre choisis, liés au bloc (la vue peut passer d'une question à l'autre) */
	let chosen = $state.raw<{ node: FigureNode; tool: CodesTool } | null>(null);
	let picked = $state.raw<{ node: FigureNode; letter: string } | null>(null);

	let check = $derived(
		(node.construction?.checks.find((c) => c.kind === 'codes') ?? null) as CodesCheck | null
	);
	let tools = $derived<CodesTool[]>(
		(node.construction?.tools ?? []).filter((t): t is CodesTool => t === 'noms' || t === 'codes')
	);
	let withNames = $derived(tools.includes('noms'));
	let tool = $derived<CodesTool>(chosen?.node === node ? chosen.tool : (tools[0] ?? 'codes'));
	let letter = $derived(picked?.node === node ? picked.letter : null);
	let interactive = $derived(answer !== undefined && !answer.disabled);
	let placed = $derived(parseCodesAnswer(answer?.value ?? '') ?? []);
	let corrected = $derived(answer?.isCorrect === false || showSolution);
	/** Les traits que lit le juge, du même bloc : mêmes sommets, mêmes positions */
	let shapes = $derived.by((): FigureShapes | undefined => {
		try {
			return constructionShapes(node.source);
		} catch {
			// Figure qui ne se construit pas : la garde de l'auteur l'aurait refusée
			return undefined;
		}
	});
	let geometry = $derived(geometryOf(shapes, check));
	/** Les étiquettes : les noms des sommets, dans l'ordre alphabétique */
	let letters = $derived(geometry.vertices.map((v) => v.name));
	let solution = $derived(corrected && check ? codesSolution(check, shapes) : []);
	/** Noms hors des coins (chantier `etiquettes-codes`) : ceux de la figure, ceux de l'élève */
	let nameHeadings = $derived(codesNameHeadings(check, shapes));
	let figureNamePositions = $derived(withNames ? undefined : codesNamePositions(check, shapes));

	// ==========================================================================
	// Fonctions
	// ==========================================================================

	function geometryOf(from: FigureShapes | undefined, own: CodesCheck | null) {
		const sides = codesSides(from, own);
		// Les côtés qui prennent des traits : pas les bouts de l'axe (outil n° 94)
		const codable = sides.filter((side) => !side.axis);
		const vertices = codesVertices(sides);
		const n = Math.max(1, vertices.length);
		const center = {
			x: vertices.reduce((sum, v) => sum + v.at.x, 0) / n,
			y: vertices.reduce((sum, v) => sum + v.at.y, 0) / n
		};
		// Ordre de lecture à l'écran (haut en bas, gauche à droite) : jamais celui des noms
		const reading = [...vertices].sort((u, v) => v.at.y - u.at.y || u.at.x - v.at.x);
		const corners = codesCorners(sides);
		return { sides: codable, vertices, center, reading, corners };
	}

	const same = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y) < 1e-9;
	const sameSide = (t: PlacedTicks, side: CodesSide) =>
		(same({ x: t.x1, y: t.y1 }, side.a) && same({ x: t.x2, y: t.y2 }, side.b)) ||
		(same({ x: t.x1, y: t.y1 }, side.b) && same({ x: t.x2, y: t.y2 }, side.a));

	function letterAt(vertex: CodesVertex, from: readonly PlacedCode[]): string | null {
		const found = from.find((p) => p.kind === 'nom' && same(p, vertex.at));
		return found?.kind === 'nom' ? found.letter : null;
	}

	function ticksOn(side: CodesSide, from: readonly PlacedCode[]): number {
		const found = from.find((p): p is PlacedTicks => p.kind === 'trait' && sameSide(p, side));
		return found?.count ?? 0;
	}

	/** Le code posé dans ce coin (carré ou arcs) ; undefined sinon */
	function codeAt(corner: CodesCorner, from: readonly PlacedCode[]): PlacedCode | undefined {
		return from.find(
			(p) =>
				(p.kind === 'droit' || p.kind === 'arc') &&
				placedCorner(geometry.corners, p)?.key === corner.key
		);
	}

	function rightAt(corner: CodesCorner, from: readonly PlacedCode[]): boolean {
		return codeAt(corner, from)?.kind === 'droit';
	}

	/** Nombre de petits arcs d'un coin (0 sans arc) */
	function arcsAt(corner: CodesCorner, from: readonly PlacedCode[]): number {
		const found = codeAt(corner, from);
		return found?.kind === 'arc' ? found.count : 0;
	}

	function commit(next: PlacedCode[]) {
		answer?.onChange(serializeCodesAnswer(next));
	}

	function selectTool(next: CodesTool) {
		chosen = { node, tool: next };
	}

	function pickLetter(next: string) {
		picked = letter === next ? null : { node, letter: next };
	}

	function tapVertex(vertex: CodesVertex) {
		if (!interactive) return;
		const own = letterAt(vertex, placed);
		if (!letter) {
			if (own) commit(placed.filter((p) => !(p.kind === 'nom' && same(p, vertex.at))));
			return;
		}
		// La lettre quitte son ancien sommet ; le sommet perd son ancienne lettre
		const kept = placed.filter(
			(p) => !(p.kind === 'nom' && (p.letter === letter || same(p, vertex.at)))
		);
		commit([...kept, { kind: 'nom', letter, x: vertex.at.x, y: vertex.at.y }]);
		picked = null;
	}

	function tapSide(side: CodesSide) {
		if (!interactive) return;
		const count = (ticksOn(side, placed) + 1) % 4;
		const kept = placed.filter((p) => !(p.kind === 'trait' && sameSide(p, side)));
		commit(
			count === 0
				? kept
				: [
						...kept,
						{
							kind: 'trait',
							x1: side.a.x,
							y1: side.a.y,
							x2: side.b.x,
							y2: side.b.y,
							count: count as 1 | 2 | 3
						}
					]
		);
	}

	/** Un coin tourne : rien → carré → 1 arc → 2 arcs → 3 arcs → rien (phase 0 du n° 91, Q1) */
	function tapCorner(corner: CodesCorner) {
		if (!interactive) return;
		const own = codeAt(corner, placed);
		const kept = placed.filter((p) => p !== own);
		const at = cornerPlacement(corner);
		const arcs = arcsAt(corner, placed);
		if (rightAt(corner, placed)) commit([...kept, { kind: 'arc', ...at, count: 1 }]);
		else if (arcs === 1 || arcs === 2) {
			commit([...kept, { kind: 'arc', ...at, count: (arcs + 1) as 2 | 3 }]);
		} else if (arcs === 3) commit(kept);
		else commit([...kept, { kind: 'droit', ...at }]);
	}

	function erase() {
		commit(placed.slice(0, -1));
	}

	function onKey(event: KeyboardEvent, action: () => void) {
		if (event.key !== 'Enter' && event.key !== ' ') return;
		event.preventDefault();
		action();
	}

	function unit(p: Position, q: Position): Position | null {
		const length = Math.hypot(q.x - p.x, q.y - p.y);
		return length === 0 ? null : { x: (q.x - p.x) / length, y: (q.y - p.y) / length };
	}

	/** Les traits d'un côté, au milieu, en SVG */
	function tickLines(side: CodesSide, count: number, toSvg: (x: number, y: number) => Position) {
		const a = toSvg(side.a.x, side.a.y);
		const b = toSvg(side.b.x, side.b.y);
		const u = unit(a, b);
		if (!u) return [];
		const v = { x: -u.y, y: u.x };
		const middle = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
		return Array.from({ length: count }, (_, k) => {
			const shift = (k - (count - 1) / 2) * TICK_GAP;
			const m = { x: middle.x + u.x * shift, y: middle.y + u.y * shift };
			return {
				x1: m.x - (v.x * MARK) / 2,
				y1: m.y - (v.y * MARK) / 2,
				x2: m.x + (v.x * MARK) / 2,
				y2: m.y + (v.y * MARK) / 2
			};
		});
	}

	/** Le sommet d'un coin et la direction de ses deux côtés, en SVG ; null si un côté est nul */
	function cornerFrame(corner: CodesCorner, toSvg: (x: number, y: number) => Position) {
		const o = toSvg(corner.at.x, corner.at.y);
		const [u, v] = corner.rays.map((ray) => unit(o, toSvg(ray.to.x, ray.to.y)));
		return u && v ? { o, u, v } : null;
	}

	/** Le petit carré d'un coin, en SVG */
	function cornerSquare(
		corner: CodesCorner,
		toSvg: (x: number, y: number) => Position
	): string | null {
		const frame = cornerFrame(corner, toSvg);
		if (!frame) return null;
		const { o, u, v } = frame;
		return `M ${o.x + u.x * MARK} ${o.y + u.y * MARK} L ${o.x + (u.x + v.x) * MARK} ${o.y + (u.y + v.y) * MARK} L ${o.x + v.x * MARK} ${o.y + v.y * MARK}`;
	}

	/** Les petits arcs d'un coin, en SVG (du premier côté au second, par l'intérieur) */
	function cornerArcs(
		corner: CodesCorner,
		count: number,
		toSvg: (x: number, y: number) => Position
	): string[] {
		const frame = cornerFrame(corner, toSvg);
		if (!frame || count === 0) return [];
		const { o, u, v } = frame;
		const sweep = u.x * v.y - u.y * v.x > 0 ? 1 : 0;
		return Array.from({ length: count }, (_, k) => {
			const r = ARC_RADIUS + k * ARC_GAP;
			return `M ${o.x + u.x * r} ${o.y + u.y * r} A ${r} ${r} 0 0 ${sweep} ${o.x + v.x * r} ${o.y + v.y * r}`;
		});
	}

	/** Le code d'un coin, dit à voix haute */
	function cornerLabel(corner: CodesCorner): string {
		if (rightAt(corner, placed)) return ', codé droit';
		const arcs = arcsAt(corner, placed);
		return arcs > 0 ? `, codé de ${arcs} arc${arcs > 1 ? 's' : ''}` : '';
	}

	/**
	 * Le nom d'un coin, dit à voix haute : son sommet, et s'il en a plusieurs, les sommets vers
	 * lesquels vont ses côtés (rangs de lecture : les lettres peuvent être cachées)
	 */
	function cornerName(corner: CodesCorner): string {
		const point = footOf(corner.vertex);
		if (point) {
			const k = geometry.corners.filter((c) => c.vertex === corner.vertex).indexOf(corner) + 1;
			return `Angle ${k} au pied de [${point}${point}'] sur l’axe`;
		}
		const rank = rankOf;
		if (corner.alone) return `Angle au sommet ${rank(corner.vertex)}`;
		const [p, q] = corner.rays.map((ray) => rank(ray.name)).sort((u, v) => u - v);
		return `Angle au sommet ${rank(corner.vertex)}, entre les sommets ${p} et ${q}`;
	}

	/**
	 * Où toucher un coin : sur la bissectrice, vers l'intérieur ; dans un coin étroit, assez loin
	 * pour que le bouton ne déborde pas sur le coin voisin
	 */
	function cornerSpot(
		corner: CodesCorner,
		toSvg: (x: number, y: number) => Position
	): Position | null {
		const frame = cornerFrame(corner, toSvg);
		if (!frame) return null;
		const { o, u, v } = frame;
		const w = unit({ x: 0, y: 0 }, { x: u.x + v.x, y: u.y + v.y });
		if (!w) return null;
		const half = Math.acos(Math.max(-1, Math.min(1, u.x * w.x + u.y * w.y)));
		const offset = Math.min(
			CORNER_OFFSET_MAX,
			Math.max(CORNER_OFFSET, CORNER_RADIUS / Math.max(Math.sin(half), 1e-3))
		);
		return { x: o.x + w.x * offset, y: o.y + w.y * offset };
	}

	/** Rang de lecture d'un sommet, sans les pieds cachés d'une symétrie (outil n° 94) */
	function rankOf(name: string): number {
		return (
			geometry.reading.filter((v) => footOf(v.name) === null).findIndex((v) => v.name === name) + 1
		);
	}

	/** Le nom d'un côté, dit à voix haute (rangs de lecture : les lettres peuvent être cachées) */
	function sideName(side: CodesSide): string {
		// Outil n° 94 : les noms sont visibles, la moitié se dit par son bout nommé
		if (side.half) {
			const end = side.ends.find((name) => footOf(name) === null) ?? side.half;
			return `Moitié de [${side.half}${side.half}'] du côté de ${end}`;
		}
		const [ia, ib] = side.ends.map(rankOf);
		return `Côté du sommet ${Math.min(ia, ib)} au sommet ${Math.max(ia, ib)}`;
	}

	/**
	 * Où écrire le nom d'un sommet : au milieu du plus grand vide entre ses côtés
	 * (`codesNameHeadings`), à défaut à l'opposé du centre de la figure
	 */
	function nameSpot(
		vertex: CodesVertex,
		center: Position,
		toSvg: (x: number, y: number) => Position
	) {
		const o = toSvg(vertex.at.x, vertex.at.y);
		const deg = nameHeadings.get(vertex.name);
		// Repère de l'écran : y vers le bas
		const w =
			deg === undefined
				? (unit(toSvg(center.x, center.y), o) ?? { x: 0, y: -1 })
				: { x: Math.cos((deg * Math.PI) / 180), y: -Math.sin((deg * Math.PI) / 180) };
		return { x: o.x + w.x * NAME_OFFSET, y: o.y + w.y * NAME_OFFSET };
	}

	let hintText = $derived.by(() => {
		if (!interactive) return '';
		if (tool === 'noms') {
			return letter
				? `Touche le sommet où poser ${letter}.`
				: 'Touche une lettre, puis le sommet où la poser.';
		}
		return 'Touche un côté pour y mettre un trait (encore : deux, trois, puis rien). Touche un coin : angle droit, puis un, deux, trois arcs, puis rien.';
	});
</script>

{#snippet layer({ scene, width, height }: { scene: FigureScene; width: number; height: number })}
	{@const transformer = createTransformer(scene.viewport, width, height)}
	{@const toSvg = (x: number, y: number) => transformer.mathToSvg(x, y)}
	<g class="figure-codes">
		<!-- Codes de l'élève ; à la correction, seuls les codes attendus (sinon les traits se mêlent) -->
		{#if !corrected}
			{#each geometry.sides as side, i (i)}
				{#each tickLines(side, ticksOn(side, placed), toSvg) as t, j (j)}
					<line
						data-testid="trait-eleve"
						class="code-eleve"
						class:code-juste={answer?.isCorrect === true}
						{...t}
					/>
				{/each}
			{/each}
			{#each geometry.corners as corner (corner.key)}
				{#if rightAt(corner, placed)}
					{@const d = cornerSquare(corner, toSvg)}
					{#if d}
						<path
							data-testid="angle-droit-eleve"
							class="code-eleve"
							class:code-juste={answer?.isCorrect === true}
							{d}
						/>
					{/if}
				{/if}
				{#each cornerArcs(corner, arcsAt(corner, placed), toSvg) as d, j (j)}
					<path
						data-testid="arc-eleve"
						class="code-eleve"
						class:code-juste={answer?.isCorrect === true}
						{d}
					/>
				{/each}
			{/each}
		{/if}
		<!-- Noms : ceux de l'élève, ou ceux de la correction -->
		{#if withNames}
			{#each geometry.vertices as vertex (vertex.name)}
				{@const own = corrected ? letterAt(vertex, solution) : letterAt(vertex, placed)}
				{#if own}
					{@const p = nameSpot(vertex, geometry.center, toSvg)}
					<text
						data-testid={corrected ? 'bon-nom' : 'nom-eleve'}
						class="nom-pose"
						class:nom-juste={answer?.isCorrect === true}
						class:nom-corrige={corrected}
						x={p.x}
						y={p.y}
						text-anchor="middle"
						dominant-baseline="middle">{own}</text
					>
				{/if}
			{/each}
		{/if}
		<!-- Correction : les codes attendus -->
		{#if corrected && tools.includes('codes')}
			<g data-testid="bons-codes" class="bons-codes" aria-hidden="true">
				{#each geometry.sides as side, i (i)}
					{#each tickLines(side, ticksOn(side, solution), toSvg) as t, j (j)}
						<line {...t} />
					{/each}
				{/each}
				{#each geometry.corners as corner (corner.key)}
					{#if rightAt(corner, solution)}
						{@const d = cornerSquare(corner, toSvg)}
						{#if d}<path {d} />{/if}
					{/if}
					{#each cornerArcs(corner, arcsAt(corner, solution), toSvg) as d, j (j)}
						<path {d} />
					{/each}
				{/each}
			</g>
		{/if}
		<!-- Zones à toucher -->
		{#if interactive}
			{#if tool === 'codes'}
				{#each geometry.sides as side, i (i)}
					{@const a = toSvg(side.a.x, side.a.y)}
					{@const b = toSvg(side.b.x, side.b.y)}
					<line
						data-testid="cote"
						class="cible-cote"
						x1={a.x}
						y1={a.y}
						x2={b.x}
						y2={b.y}
						role="button"
						tabindex="0"
						aria-label="{sideName(side)}, {ticksOn(side, placed)} trait(s)"
						onclick={() => tapSide(side)}
						onkeydown={(event) => onKey(event, () => tapSide(side))}
					/>
				{/each}
				{#each geometry.reading as vertex (vertex.name)}
					{#each geometry.corners.filter((c) => c.vertex === vertex.name) as corner (corner.key)}
						{@const spot = cornerSpot(corner, toSvg)}
						{#if spot}
							<circle
								data-testid="coin"
								class="cible-coin"
								cx={spot.x}
								cy={spot.y}
								r={CORNER_RADIUS}
								role="button"
								tabindex="0"
								aria-label="{cornerName(corner)}{cornerLabel(corner)}"
								aria-pressed={rightAt(corner, placed) || arcsAt(corner, placed) > 0}
								onclick={() => tapCorner(corner)}
								onkeydown={(event) => onKey(event, () => tapCorner(corner))}
							/>
						{/if}
					{/each}
				{/each}
			{:else}
				{#each geometry.reading as vertex, i (vertex.name)}
					{@const p = toSvg(vertex.at.x, vertex.at.y)}
					{@const own = letterAt(vertex, placed)}
					<circle
						data-testid="sommet"
						class="cible-sommet"
						class:cible-active={letter !== null}
						cx={p.x}
						cy={p.y}
						r="16"
						role="button"
						tabindex="0"
						aria-label="Sommet {i + 1}{own ? `, nommé ${own}` : ''}"
						onclick={() => tapVertex(vertex)}
						onkeydown={(event) => onKey(event, () => tapVertex(vertex))}
					/>
				{/each}
			{/if}
		{/if}
	</g>
{/snippet}

<div class="figure-a-completer {className}">
	<FigureBlockView
		{node}
		{errorsVisible}
		overlay={layer}
		{interactive}
		hidePointLabels={withNames}
		labelPositions={figureNamePositions}
	/>
	{#if interactive}
		<div class="figure-a-completer-outils">
			{#if tools.length > 1}
				<div class="palette" role="group" aria-label="Outils">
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
			{#if tool === 'noms'}
				<div class="palette" role="group" aria-label="Lettres">
					{#each letters as l (l)}
						<Button
							variant={l === letter ? 'default' : 'outline'}
							size="sm"
							aria-pressed={l === letter}
							data-testid="lettre-{l}"
							onclick={() => pickLetter(l)}
						>
							{l}
						</Button>
					{/each}
				</div>
			{/if}
			<Button variant="outline" size="sm" onclick={erase} disabled={placed.length === 0}>
				Effacer
			</Button>
		</div>
		{#if hintText}
			<p class="figure-a-completer-consigne" data-testid="consigne-outil">{hintText}</p>
		{/if}
	{/if}
</div>

<style>
	.figure-a-completer {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.5rem;
	}
	.figure-a-completer-outils {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.5rem;
	}
	.palette {
		display: flex;
		flex-wrap: wrap;
		gap: 0.25rem;
	}
	.figure-a-completer-consigne {
		font-size: 0.875rem;
		color: var(--color-muted-foreground);
		text-align: center;
	}
	.code-eleve {
		stroke: var(--color-primary);
		stroke-width: 2;
		fill: none;
	}
	.code-eleve.code-juste {
		stroke: var(--color-success);
	}
	.bons-codes line,
	.bons-codes path {
		stroke: var(--color-success);
		stroke-width: 2;
		fill: none;
	}
	.nom-pose {
		fill: var(--color-primary);
		font-style: italic;
		/* `--figure-zoom` : posé par FigureBlockView, la figure réduite (outil n° 37) */
		font-size: calc(15px * var(--figure-zoom, 1));
	}
	.nom-pose.nom-juste,
	.nom-pose.nom-corrige {
		fill: var(--color-success);
	}
	.cible-cote {
		stroke: transparent;
		stroke-width: 22;
		cursor: pointer;
	}
	.cible-coin,
	.cible-sommet {
		fill: transparent;
		cursor: pointer;
	}
	.cible-coin {
		stroke: var(--color-muted-foreground);
		stroke-width: 1;
		stroke-dasharray: 2 3;
	}
	.cible-sommet.cible-active {
		stroke: var(--color-primary);
		stroke-width: 1.5;
		stroke-dasharray: 3 3;
	}
	.cible-cote:focus-visible,
	.cible-coin:focus-visible,
	.cible-sommet:focus-visible {
		outline: none;
		stroke: var(--color-ring);
		stroke-width: 3;
	}
	.cible-cote:focus-visible {
		stroke-width: 6;
		stroke-opacity: 0.5;
	}
</style>
