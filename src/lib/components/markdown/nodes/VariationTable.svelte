<!--
	VariationTable Component
	========================

	Renders a sign/variation table used in mathematical analysis.
	Displays:
	- Variable header row with domain points
	- Sign rows showing +/- values with markers (zero, asymptote, etc.)
	- Variation rows showing function values with arrows indicating increase/decrease

	Features:
	- Responsive sizing using em/rem units
	- SVG arrows for variations (ascending/descending)
	- Double bars for asymptotes (||)
	- Diagonal hatches for forbidden zones (|h|)
	- MathLive rendering for mathematical expressions
	- Dark mode support via CSS variables
	- Cellules cachées (`?`, tableau de signes à compléter) : case vide en pointillés
	  (`hiddenCells="blank"`, défaut : la réponse ne s'affiche jamais par mégarde),
	  remplie (`"filled"` : éditeur, bonne réponse), ou rendue par l'appelant
	  (`cell`, saisie de l'élève)

	@module components/markdown/nodes/VariationTable
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import 'mathlive';
	import type { Snippet } from 'svelte';
	import type {
		HiddenCell,
		LimitSide,
		VariationTableNode,
		SignRow,
		VariationRow,
		SignValue,
		VariationValue,
		DomainPoint,
		VariationMarker
	} from '#lib/ubumark/types/variation-table.ts';
	import {
		variationRowForDisplay,
		withImplicitEndpoints
	} from '#lib/ubumark/parser/variation-table-parser.ts';
	import { variationTableTitle } from '#lib/ubumark/utils/variation-table-title.ts';
	import { toLocaleDecimal } from '#lib/utils/french-math.ts';
	import { readContentLocale } from '../content-locale';

	interface Props {
		node: VariationTableNode;
		class?: string;
		/** Cellules cachées sans `cell` : vides (défaut) ou remplies de la réponse */
		hiddenCells?: 'blank' | 'filled';
		/** Contenu d'une cellule cachée (saisie de l'élève) ; prime sur `hiddenCells` */
		cell?: Snippet<[HiddenCell]>;
		/**
		 * Réponses des cellules cachées pour `filled` (une par case, ordre de lecture) : celles
		 * de la question, quand l'énoncé est masqué (`??n`, `?` seul : le nœud ne les a pas)
		 */
		answers?: readonly string[];
	}

	let { node, class: className = '', hiddenCells = 'blank', cell, answers }: Props = $props();

	/** Langue du contenu : virgule décimale en français, point en anglais */
	const contentLocale = readContentLocale();

	/** La légende lue par les lecteurs d'écran : elle nomme la fonction (E15) */
	const title = $derived(variationTableTitle(node));

	/** Cellules cachées, par ligne (`'domain'` ou rang dans `rows`), clé et côté d'une limite */
	let hiddenByKey = $derived(
		new Map(
			(node.cases ?? []).map((hidden) => [
				`${hidden.row}|${hidden.key}|${hidden.side ?? ''}`,
				hidden
			])
		)
	);

	/** Du tableau reste caché à gauche / à droite : ombre sur ce bord */
	let hiddenLeft = $state(false);
	let hiddenRight = $state(false);

	/**
	 * Attachement de la zone qui défile : relit ce qui dépasse de chaque côté au défilement
	 * et quand la zone ou le tableau change de taille (écran tourné, MathLive chargé).
	 * Marge d'un pixel : arrondis du navigateur.
	 */
	function watchOverflow(zone: HTMLDivElement) {
		const update = () => {
			const { scrollLeft, clientWidth, scrollWidth } = zone;
			hiddenLeft = scrollLeft > 1;
			hiddenRight = scrollLeft + clientWidth < scrollWidth - 1;
		};
		const observer = new ResizeObserver(update);
		observer.observe(zone);
		if (zone.firstElementChild) observer.observe(zone.firstElementChild);
		zone.addEventListener('scroll', update, { passive: true });
		update();
		return () => {
			observer.disconnect();
			zone.removeEventListener('scroll', update);
		};
	}

	/**
	 * La cellule cachée de cette ligne et de cette clé, s'il y en a une ; `side` : une
	 * limite cachée autour d'une double barre (`||, ?-inf, +inf`)
	 */
	function hiddenAt(row: 'domain' | number, key: string, side?: LimitSide): HiddenCell | undefined {
		return hiddenByKey.get(`${row}|${key}|${side ?? ''}`);
	}

	/**
	 * Unique ID for this component instance - CRITICAL for SVG markers.
	 *
	 * SVG markers use `url(#marker-id)` references which are GLOBAL in the DOM.
	 * Without unique IDs, when multiple VariationTable components exist on the
	 * same page (e.g., in different exercise variation tabs like "Guidée" and
	 * "Autonome"), the second table's arrows reference the first table's markers.
	 *
	 * Problem scenario:
	 * 1. User views "Guidée" tab → Table 1 renders with markers id="vt-arrowhead-up"
	 * 2. User switches to "Autonome" tab → Table 2 renders, references url(#vt-arrowhead-up)
	 * 3. Table 1's DOM may be hidden/destroyed → url(#vt-arrowhead-up) points to nothing
	 * 4. Result: arrows display without arrowheads in Table 2
	 *
	 * Solution: Each instance gets unique marker IDs like "vt-arrowhead-s1-up"
	 *
	 * L'identifiant vient de Svelte ($props.id()) : unique dans la page, le même au
	 * rendu serveur et dans le navigateur, et disponible partout. crypto.randomUUID
	 * n'existe qu'en HTTPS et sur localhost : en HTTP sur une adresse IP, le tableau
	 * plantait, et avec lui tout ce qui l'entourait.
	 */
	const instanceId = $props.id();

	/**
	 * Convert expression to proper LaTeX for MathLive rendering
	 * Handles infinity symbols and other common patterns
	 * Nombres selon la langue du contenu, comme le texte autour et le PDF (V358)
	 */
	function toLatex(expr: string): string {
		const processed = expr
			.replace(/\+inf/g, '+\\infty')
			.replace(/-inf/g, '-\\infty')
			.replace(/^inf$/g, '\\infty');
		return toLocaleDecimal(processed, contentLocale());
	}

	// Separate sign rows from variation rows
	// Rang de chaque ligne dans `rows` gardé : il repère les cellules cachées
	let signRows = $derived(
		node.rows.flatMap((row, rowIndex) => (row.type === 'sign' ? [{ row, rowIndex }] : []))
	);
	// Bornes sans valeur (tableau de 1re, sans limites) : position déduite de la
	// valeur voisine, sinon aucune flèche n'était dessinée vers ±∞
	// Flèche cachée (saisie, case vide) : les valeurs qui l'encadrent au milieu, rien
	// ne la dit ; cases remplies (bonne réponse) : le tableau juste
	let showsAnswers = $derived(!cell && hiddenCells === 'filled');
	let variationRows = $derived(
		node.rows.flatMap((row, rowIndex) =>
			row.type === 'variation'
				? [
						{
							row: showsAnswers
								? withImplicitEndpoints(row, node.domain)
								: variationRowForDisplay(node, rowIndex),
							rowIndex
						}
					]
				: []
		)
	);

	/**
	 * Generate interval key for sign row lookups
	 * Intervals are stored as "point1,point2" in the Map
	 */
	function getIntervalKey(point1: DomainPoint, point2: DomainPoint): string {
		return `${point1.expression},${point2.expression}`;
	}

	/**
	 * Get sign value for a specific point or interval
	 */
	function getSignValue(row: SignRow, key: string): SignValue | undefined {
		return row.values.get(key);
	}

	/**
	 * Get variation value at a specific domain point
	 */
	function getVariationValue(row: VariationRow, point: DomainPoint): VariationValue | undefined {
		return row.values.get(point.expression);
	}

	/**
	 * Get position order from a LimitValue or position string
	 */
	function getPositionOrder(position: string): number {
		const positionOrderMap: Record<string, number> = {
			top: 3,
			'limit-top': 3,
			center: 2,
			bottom: 1,
			'limit-bottom': 1
		};
		return positionOrderMap[position] ?? 2;
	}

	/**
	 * Determine arrow direction between two variation values
	 * Returns 'up' for ascending, 'down' for descending, or null if undetermined
	 */
	function getArrowDirection(
		row: VariationRow,
		fromPoint: DomainPoint,
		toPoint: DomainPoint
	): 'up' | 'down' | null {
		const fromValue = getVariationValue(row, fromPoint);
		const toValue = getVariationValue(row, toPoint);

		if (!fromValue || !toValue) return null;

		// Determine the "from" order
		let fromOrder: number;
		if (fromValue.marker === 'asymptote') {
			if (fromValue.limits) {
				// Leaving an asymptote with two limits: use the RIGHT limit (limits[1])
				fromOrder = getPositionOrder(fromValue.limits[1].position);
			} else if (fromValue.limitSide === 'left') {
				// Single limit on left: use that limit's position
				fromOrder = getPositionOrder(fromValue.position);
			} else if (fromValue.limitSide === 'right') {
				// Single limit on right: arrow starts from the right limit
				fromOrder = getPositionOrder(fromValue.position);
			} else {
				fromOrder = getPositionOrder(fromValue.position);
			}
		} else {
			fromOrder = getPositionOrder(fromValue.position);
		}

		// Determine the "to" order
		let toOrder: number;
		if (toValue.marker === 'asymptote') {
			if (toValue.limits) {
				// Approaching an asymptote with two limits: use the LEFT limit (limits[0])
				toOrder = getPositionOrder(toValue.limits[0].position);
			} else if (toValue.limitSide === 'left') {
				// Single limit on left: arrow goes to the left limit
				toOrder = getPositionOrder(toValue.position);
			} else if (toValue.limitSide === 'right') {
				// Single limit on right: use that limit's position
				toOrder = getPositionOrder(toValue.position);
			} else {
				toOrder = getPositionOrder(toValue.position);
			}
		} else {
			toOrder = getPositionOrder(toValue.position);
		}

		if (toOrder > fromOrder) return 'up';
		if (toOrder < fromOrder) return 'down';
		return null; // Same level - no arrow
	}

	/**
	 * Check if a marker indicates a forbidden zone (no arrow should be drawn)
	 * Asymptotes with limits (or limitSide) still allow arrows - only pure forbidden zones block arrows
	 */
	function isForbiddenZone(value: VariationValue | undefined): boolean {
		if (!value) return false;
		if (value.marker === 'forbidden') return true;
		// Asymptote without limits AND without limitSide is a forbidden zone
		if (value.marker === 'asymptote' && !value.limits && !value.limitSide) return true;
		return false;
	}

	/**
	 * Get CSS class for marker rendering
	 */
	function getMarkerClass(marker: VariationMarker): string {
		switch (marker) {
			case 'zero':
				return 'vt-marker-zero';
			case 'asymptote':
				return 'vt-marker-asymptote';
			case 'forbidden':
				return 'vt-marker-forbidden';
			case 'discontinuity':
				return 'vt-marker-discontinuity';
			default:
				return '';
		}
	}

	/**
	 * Get CSS class for variation value position
	 */
	function getPositionClass(position: string): string {
		switch (position) {
			case 'top':
			case 'limit-top':
				return 'vt-pos-top';
			case 'bottom':
			case 'limit-bottom':
				return 'vt-pos-bottom';
			case 'center':
			default:
				return 'vt-pos-center';
		}
	}

	/**
	 * Render sign point cell content
	 */
	function renderSignPointValue(row: SignRow, point: DomainPoint): SignValue | undefined {
		return getSignValue(row, point.expression);
	}

	/**
	 * Get data for interval cell
	 */
	function getIntervalData(row: SignRow, point: DomainPoint, idx: number) {
		if (idx >= node.domain.length - 1) return null;
		const nextPoint = node.domain[idx + 1];
		const intervalKey = getIntervalKey(point, nextPoint);
		const intervalValue = getSignValue(row, intervalKey);
		return { nextPoint, intervalKey, intervalValue };
	}

	/**
	 * Get data for arrow cell
	 */
	function getArrowData(row: VariationRow, point: DomainPoint, idx: number) {
		if (idx >= node.domain.length - 1) return null;
		const nextPoint = node.domain[idx + 1];
		const currentValue = getVariationValue(row, point);
		const nextValue = getVariationValue(row, nextPoint);
		const arrowDir = getArrowDirection(row, point, nextPoint);
		return { nextPoint, currentValue, nextValue, arrowDir };
	}
</script>

<!-- Cellule cachée : saisie de l'appelant, sinon case vide ou remplie de la réponse -->
{#snippet hiddenCell(hidden: HiddenCell)}
	{@const answer = answers?.[hidden.index] ?? hidden.answer}
	<span
		class="vt-case"
		class:vt-case-vide={!cell && hiddenCells === 'blank'}
		class:vt-case-remplie={!cell && hiddenCells === 'filled'}
		data-vt-case={hidden.index}
		aria-label={!cell && hiddenCells === 'blank' ? 'à compléter' : undefined}
	>
		{#if cell}
			{@render cell(hidden)}
		{:else if hiddenCells === 'filled' && answer !== ''}
			{#if hidden.kind === 'valeur'}
				<math-span>{toLatex(answer)}</math-span>
			{:else if hidden.kind === 'fleche'}
				<span class="vt-fleche" aria-label={answer === '↗' ? 'croissante' : 'décroissante'}>
					{answer}
				</span>
			{:else if answer === 'z'}
				<span class="vt-zero">0</span>
			{:else if answer === '||'}
				<span class="vt-asymptote-bar vt-asymptote-bar-sign" aria-label="double barre"></span>
			{:else if answer === '+' || answer === '-'}
				<span class="vt-sign-value vt-sign-{answer === '+' ? 'plus' : 'minus'}">
					{answer}
				</span>
			{/if}
		{/if}
	</span>
{/snippet}

<div
	class="variation-table {className}"
	data-deborde-gauche={hiddenLeft ? '' : undefined}
	data-deborde-droite={hiddenRight ? '' : undefined}
>
	<div class="vt-defilement" data-vt-defilement {@attach watchOverflow}>
		<table class="vt-grid" aria-label={title}>
			<caption class="sr-only">{title}</caption>
			<!-- Header row with variable and domain points -->
			<thead class="vt-header">
				<tr>
					<!-- Variable column -->
					<th class="vt-variable-cell">
						<math-span>{node.variable}</math-span>
					</th>
					<!-- Domain points - each point gets its own column -->
					{#each node.domain as point, idx (idx)}
						{@const hiddenPoint = hiddenAt('domain', point.expression)}
						<th class="vt-domain-cell">
							{#if hiddenPoint}
								{@render hiddenCell(hiddenPoint)}
							{:else}
								<span class="vt-domain-point" class:vt-open={point.open}>
									<math-span>{toLatex(point.expression)}</math-span>
								</span>
							{/if}
						</th>
						<!-- Interval columns between domain points -->
						{#if idx < node.domain.length - 1}
							<th class="vt-interval-header"></th>
						{/if}
					{/each}
				</tr>
			</thead>

			<tbody>
				<!-- Sign rows -->
				{#each signRows as { row, rowIndex }, rowIdx (`sign-${rowIdx}`)}
					<tr class="vt-sign-row">
						<!-- Label column -->
						<td class="vt-label-cell">
							<math-span>{toLatex(row.label)}</math-span>
						</td>
						<!-- Value cells - alternating between point and interval -->
						{#each node.domain as point, idx (idx)}
							{@const pointValue = renderSignPointValue(row, point)}
							{@const intervalData = getIntervalData(row, point, idx)}
							{@const hiddenPoint = hiddenAt(rowIndex, point.expression)}
							<!-- Point cell (for markers like zero, asymptote) -->
							<td class="vt-sign-point-cell">
								{#if hiddenPoint}
									{@render hiddenCell(hiddenPoint)}
								{:else if pointValue}
									{#if pointValue.type === 'marker'}
										<span class="vt-sign-marker {getMarkerClass(pointValue.marker)}">
											{#if pointValue.marker === 'zero'}
												<span class="vt-zero">0</span>
											{:else if pointValue.marker === 'asymptote'}
												<span class="vt-asymptote-bar vt-asymptote-bar-sign"></span>
											{:else if pointValue.marker === 'forbidden'}
												<span class="vt-hatch"></span>
											{:else if pointValue.marker === 'discontinuity'}
												<span class="vt-discontinuity">d</span>
											{/if}
										</span>
									{:else}
										<span
											class="vt-sign-value vt-sign-{pointValue.value === '+' ? 'plus' : 'minus'}"
										>
											{pointValue.value}
										</span>
									{/if}
								{/if}
							</td>
							<!-- Interval cell (for signs between points) -->
							{#if intervalData}
								{@const hiddenInterval = hiddenAt(rowIndex, intervalData.intervalKey)}
								<td class="vt-sign-interval-cell">
									{#if hiddenInterval}
										{@render hiddenCell(hiddenInterval)}
									{:else if intervalData.intervalValue}
										{#if intervalData.intervalValue.type === 'sign'}
											<span
												class="vt-sign-value vt-sign-{intervalData.intervalValue.value === '+'
													? 'plus'
													: 'minus'}"
											>
												{intervalData.intervalValue.value}
											</span>
										{:else if intervalData.intervalValue.type === 'marker'}
											{#if intervalData.intervalValue.marker === 'forbidden'}
												<span class="vt-hatch vt-hatch-wide"></span>
											{/if}
										{/if}
									{/if}
								</td>
							{/if}
						{/each}
					</tr>
				{/each}

				<!-- Variation rows -->
				{#each variationRows as { row, rowIndex }, rowIdx (`var-${rowIdx}`)}
					<tr class="vt-variation-row">
						<!-- Label column -->
						<td class="vt-label-cell">
							<math-span>{toLatex(row.label)}</math-span>
						</td>
						<!-- Value cells with arrows -->
						{#each node.domain as point, idx (idx)}
							{@const value = getVariationValue(row, point)}
							{@const arrowData = getArrowData(row, point, idx)}
							{@const hiddenValue = hiddenAt(rowIndex, point.expression)}
							<!-- Value cell at domain point -->
							<td class="vt-variation-value-cell">
								{#if hiddenValue && value}
									<!-- Valeur cachée : la case, à la hauteur affichée -->
									<div class="vt-value-container {getPositionClass(value.position)}">
										{@render hiddenCell(hiddenValue)}
									</div>
								{:else if value}
									{#if value.marker === 'asymptote' && value.limits}
										<!-- Asymptote with two limits -->
										{@const hiddenLeft = hiddenAt(rowIndex, point.expression, 'left')}
										{@const hiddenRight = hiddenAt(rowIndex, point.expression, 'right')}
										<div class="vt-asymptote-limits">
											<span
												class="vt-limit vt-limit-left {getPositionClass(value.limits[0].position)}"
											>
												{#if hiddenLeft}
													{@render hiddenCell(hiddenLeft)}
												{:else}
													<math-span>{toLatex(value.limits[0].expression)}</math-span>
												{/if}
											</span>
											<span class="vt-asymptote-bar"></span>
											<span
												class="vt-limit vt-limit-right {getPositionClass(value.limits[1].position)}"
											>
												{#if hiddenRight}
													{@render hiddenCell(hiddenRight)}
												{:else}
													<math-span>{toLatex(value.limits[1].expression)}</math-span>
												{/if}
											</span>
										</div>
									{:else if value.marker === 'asymptote' && value.limitSide === 'left'}
										<!-- Asymptote with single limit on the left -->
										{@const hiddenLimit = hiddenAt(rowIndex, point.expression, 'left')}
										<div class="vt-asymptote-limits vt-asymptote-single-left">
											<span class="vt-limit vt-limit-left {getPositionClass(value.position)}">
												{#if hiddenLimit}
													{@render hiddenCell(hiddenLimit)}
												{:else}
													<math-span>{toLatex(value.expression)}</math-span>
												{/if}
											</span>
											<span class="vt-asymptote-bar"></span>
										</div>
									{:else if value.marker === 'asymptote' && value.limitSide === 'right'}
										{@const hiddenLimit = hiddenAt(rowIndex, point.expression, 'right')}
										<!-- Asymptote with single limit on the right -->
										<div class="vt-asymptote-limits vt-asymptote-single-right">
											<span class="vt-asymptote-bar"></span>
											<span class="vt-limit vt-limit-right {getPositionClass(value.position)}">
												{#if hiddenLimit}
													{@render hiddenCell(hiddenLimit)}
												{:else}
													<math-span>{toLatex(value.expression)}</math-span>
												{/if}
											</span>
										</div>
									{:else if value.marker === 'forbidden'}
										<div class="vt-forbidden-cell">
											<span class="vt-hatch vt-hatch-tall"></span>
										</div>
									{:else}
										<div class="vt-value-container {getPositionClass(value.position)}">
											<math-span>{toLatex(value.expression)}</math-span>
										</div>
									{/if}
								{/if}
							</td>
							<!-- Arrow cell between points -->
							{#if arrowData}
								{@const hiddenArrow = hiddenAt(
									rowIndex,
									getIntervalKey(point, arrowData.nextPoint)
								)}
								<td class="vt-arrow-cell">
									{#if hiddenArrow}
										<!-- Flèche cachée : la case (choix ↗ / ↘), aucune flèche dessinée -->
										{@render hiddenCell(hiddenArrow)}
									{:else if !isForbiddenZone(arrowData.currentValue) && !isForbiddenZone(arrowData.nextValue) && arrowData.arrowDir}
										<svg
											class="vt-arrow vt-arrow-{arrowData.arrowDir}"
											viewBox="0 0 100 60"
											preserveAspectRatio="xMidYMid meet"
											role="img"
											aria-label={arrowData.arrowDir === 'up'
												? 'Fonction croissante'
												: 'Fonction décroissante'}
										>
											<defs>
												<!-- Unique marker ID per component instance to avoid conflicts -->
												<marker
													id="vt-arrowhead-{instanceId}-{arrowData.arrowDir}"
													viewBox="0 0 10 10"
													refX="10"
													refY="5"
													markerWidth="8"
													markerHeight="8"
													orient="auto"
												>
													<path d="M 0 0 L 10 5 L 0 10 z" class="vt-arrow-head" />
												</marker>
											</defs>
											{#if arrowData.arrowDir === 'up'}
												<!-- Ascending arrow (bottom-left to top-right) -->
												<line
													x1="5"
													y1="55"
													x2="95"
													y2="5"
													class="vt-arrow-line"
													marker-end="url(#vt-arrowhead-{instanceId}-up)"
												/>
											{:else if arrowData.arrowDir === 'down'}
												<!-- Descending arrow (top-left to bottom-right) -->
												<line
													x1="5"
													y1="5"
													x2="95"
													y2="55"
													class="vt-arrow-line"
													marker-end="url(#vt-arrowhead-{instanceId}-down)"
												/>
											{/if}
										</svg>
									{:else if isForbiddenZone(arrowData.currentValue) || isForbiddenZone(arrowData.nextValue)}
										<!-- No arrow for forbidden zones -->
										<span class="vt-hatch vt-hatch-arrow"></span>
									{/if}
								</td>
							{/if}
						{/each}
					</tr>
				{/each}
			</tbody>
		</table>
	</div>
</div>

<style>
	/* Screen reader only - visually hidden but accessible */
	.sr-only {
		position: absolute;
		width: 1px;
		height: 1px;
		padding: 0;
		margin: -1px;
		overflow: hidden;
		clip: rect(0, 0, 0, 0);
		white-space: nowrap;
		border-width: 0;
	}

	/* CSS Variables for customization */
	.variation-table {
		/* Tokens du thème (light-dark() dans app.css) : rien à redéfinir en sombre */
		--vt-border-color: var(--color-border);
		--vt-header-bg: var(--color-muted);
		--vt-text-color: var(--color-foreground);
		/* Variables MORTES, volontairement : depuis 1416cef11 (choix de David, déc. 2025)
		   les signes ± sont en couleur du texte (`.vt-sign-plus { color: inherit }`,
		   vérifié par test). Rattachées à la palette au cas où on les rallumerait. */
		--vt-plus-color: var(--color-fig-vert);
		--vt-minus-color: var(--color-fig-rouge);
		--vt-arrow-color: var(--color-foreground);
		--vt-hatch-color: var(--color-muted-foreground);
		--vt-cell-padding: 0.5em;
		--vt-row-height: 3em;
		--vt-variation-row-height: 4em;
	}

	/* Main container : porte les ombres ; le tableau défile dans `.vt-defilement` */
	.variation-table {
		position: relative;
		margin: 1rem 0;
		font-size: inherit;
	}

	/* `relative` : un descendant absolu (libellé MathLive, `.sr-only`) reste dans la zone
	   qui défile, au lieu d'élargir la page */
	.vt-defilement {
		position: relative;
		overflow-x: auto;
	}

	/* Ombre du bord derrière lequel il reste du tableau (au téléphone : +∞ hors écran) */
	.variation-table[data-deborde-gauche]::before,
	.variation-table[data-deborde-droite]::after {
		content: '';
		position: absolute;
		top: 0;
		bottom: 0;
		z-index: 1;
		width: 1rem;
		pointer-events: none;
	}

	.variation-table[data-deborde-gauche]::before {
		left: 0;
		background: linear-gradient(
			to right,
			color-mix(in srgb, var(--color-foreground) 20%, transparent),
			transparent
		);
	}

	.variation-table[data-deborde-droite]::after {
		right: 0;
		background: linear-gradient(
			to left,
			color-mix(in srgb, var(--color-foreground) 20%, transparent),
			transparent
		);
	}

	/* Tableau à compléter sur écran étroit : marges de moitié, case MathLive moins rembourrée */
	@media (max-width: 30rem) {
		.variation-table:has(.vt-case) {
			--vt-cell-padding: 0.25em;
		}

		.vt-case :global(math-field) {
			padding: 2px 4px;
		}
	}

	/* Écran tactile : pas de bouton clavier dans la case de valeur — la toucher ouvre le
	   clavier, « Fermer le clavier » (MathKeyboardClose) le referme. Gagne 64 px par case. */
	@media (pointer: coarse) {
		.vt-case :global(math-field::part(virtual-keyboard-toggle)) {
			display: none;
		}
	}

	/* Table grid */
	.vt-grid {
		border-collapse: collapse;
		border: 1px solid var(--vt-border-color);
		width: auto;
		min-width: 100%;
	}

	/* Header row */
	.vt-header {
		background-color: var(--vt-header-bg);
	}

	.vt-header th {
		border: 1px solid var(--vt-border-color);
		padding: var(--vt-cell-padding);
		text-align: center;
		font-weight: normal;
		white-space: nowrap;
	}

	/* Variable cell (first column header) */
	.vt-variable-cell {
		min-width: 3em;
	}

	/* Domain point cells */
	.vt-domain-cell {
		min-width: 3em;
	}

	.vt-domain-point {
		display: inline-block;
	}

	.vt-domain-point.vt-open {
		/* Visual indicator for open bounds - could add parentheses styling */
		opacity: 0.85;
	}

	/* Interval header (empty, just for spacing) */
	.vt-interval-header {
		min-width: 3em;
		border-left: none !important;
		border-right: none !important;
	}

	/* Body rows */
	.vt-sign-row td,
	.vt-variation-row td {
		border: 1px solid var(--vt-border-color);
		padding: var(--vt-cell-padding);
		text-align: center;
		vertical-align: middle;
	}

	/* Label cell (first column) */
	.vt-label-cell {
		background-color: var(--vt-header-bg);
		font-weight: normal;
		white-space: nowrap;
		min-width: 4em;
	}

	/* Sign row styling */
	.vt-sign-row {
		height: var(--vt-row-height);
	}

	.vt-sign-point-cell {
		min-width: 2em;
	}

	.vt-sign-interval-cell {
		min-width: 3em;
		border-left: none !important;
		border-right: none !important;
	}

	/* Sign values */
	.vt-sign-value {
		font-weight: bold;
		font-size: 1.2em;
	}

	.vt-sign-plus,
	.vt-sign-minus {
		color: inherit;
	}

	/* Cellule cachée : case vide en pointillés, ou remplie (bordure pointillée gardée) */
	.vt-case {
		display: inline-flex;
		align-items: center;
		justify-content: center;
		vertical-align: middle;
	}

	.vt-case-vide,
	.vt-case-remplie {
		min-width: 1.75em;
		min-height: 1.75em;
		padding: 0 0.2em;
		border: 1.5px dashed var(--color-muted-foreground);
		border-radius: 0.25rem;
	}

	/* Flèche cachée remplie (bonne réponse) : la flèche en grand, comme celles dessinées */
	.vt-fleche {
		font-size: 1.6em;
		line-height: 1;
	}

	/* Petite case MathLive de la valeur de x : sans menu, à la taille de la cellule */
	.vt-case :global(math-field) {
		min-width: 2.5em;
	}

	.vt-case :global(math-field::part(menu-toggle)) {
		display: none;
	}

	/* Zero marker */
	.vt-zero {
		font-weight: normal;
	}

	/* Discontinuity marker */
	.vt-discontinuity {
		font-style: italic;
		font-weight: bold;
	}

	/* Hatched pattern for forbidden zones */
	.vt-hatch {
		display: inline-block;
		width: 1.5em;
		height: 1.5em;
		background: repeating-linear-gradient(
			45deg,
			transparent,
			transparent 2px,
			var(--vt-hatch-color) 2px,
			var(--vt-hatch-color) 4px
		);
	}

	.vt-hatch-wide {
		width: 100%;
		min-width: 2em;
		height: 1em;
	}

	.vt-hatch-tall {
		width: 1.5em;
		height: 100%;
		min-height: 2em;
	}

	.vt-hatch-arrow {
		width: 100%;
		height: 100%;
		min-height: 2em;
	}

	/* Variation row styling */
	.vt-variation-row {
		height: var(--vt-variation-row-height);
	}

	.vt-variation-value-cell {
		min-width: 3em;
		position: relative;
	}

	/* Value container with position */
	.vt-value-container {
		display: flex;
		align-items: center;
		justify-content: center;
		height: 100%;
		min-height: 3em;
	}

	.vt-pos-top {
		align-items: flex-start;
		padding-top: 0.25em;
	}

	.vt-pos-bottom {
		align-items: flex-end;
		padding-bottom: 0.25em;
	}

	.vt-pos-center {
		align-items: center;
	}

	/* Asymptote with limits */
	.vt-asymptote-limits {
		display: flex;
		flex-direction: row;
		align-items: stretch;
		justify-content: center;
		height: 100%;
		min-height: 3em;
		gap: 0.25em;
	}

	/* Single limit asymptote - center horizontally */
	.vt-asymptote-single-left,
	.vt-asymptote-single-right {
		justify-content: center;
	}

	.vt-limit {
		display: flex;
		align-items: center;
		justify-content: center;
	}

	/* Position classes for limits - use align-self to position within stretched container */
	.vt-limit.vt-pos-top {
		align-self: flex-start;
	}

	.vt-limit.vt-pos-bottom {
		align-self: flex-end;
	}

	.vt-limit.vt-pos-center {
		align-self: center;
	}

	.vt-asymptote-bar {
		width: 5px;
		margin: 0 0.25em;
		background: linear-gradient(
			to right,
			var(--vt-text-color) 0px,
			var(--vt-text-color) 1px,
			transparent 1px,
			transparent 4px,
			var(--vt-text-color) 4px,
			var(--vt-text-color) 5px
		);
	}

	.vt-asymptote-bar-sign {
		display: inline-block;
		height: 1.5em;
		vertical-align: middle;
	}

	/* Forbidden cell */
	.vt-forbidden-cell {
		display: flex;
		align-items: center;
		justify-content: center;
		height: 100%;
		min-height: 3em;
	}

	/* Arrow cells */
	.vt-arrow-cell {
		min-width: 4em;
		padding: 0.25em !important;
		border-left: none !important;
		border-right: none !important;
	}

	.vt-arrow {
		width: 100%;
		height: 2.5em;
		color: var(--vt-arrow-color);
	}

	/* SVG arrow styling - use stroke and fill with currentColor */
	.variation-table :global(.vt-arrow-line) {
		stroke: currentColor;
		stroke-width: 2;
	}

	.variation-table :global(.vt-arrow-head) {
		fill: currentColor;
	}

	/* Math element styling */
	.variation-table :global(math-span) {
		font-size: inherit;
	}

	/* Responsive adjustments */
	@media (max-width: 640px) {
		.variation-table {
			font-size: 0.9em;
		}

		.vt-arrow-cell {
			min-width: 3em;
		}
	}
</style>
