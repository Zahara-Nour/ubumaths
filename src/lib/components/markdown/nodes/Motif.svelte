<!--
	Motif.svelte
	============

	Bloc ```motif (chantier `outil-motif-suivant`, outil n° 72) : les étapes données d'un motif
	qui grandit, dessinées avec « Étape 1 », « Étape 2 »…, puis « Étape N » : une grille vide
	(l'étape attendue, un carreau de plus de chaque côté) où l'élève construit l'étape suivante.

	- Jetons : toucher un carreau pose un jeton, le retoucher le retire.
	- Allumettes : une grille de points ; toucher le trait entre deux points voisins pose ou
	  retire une allumette (zone de toucher en losange : le plan entier est couvert).
	- Cubes : les étapes données en perspective (le dessin de ```cubes) ; l'élève écrit la
	  hauteur de chaque pile sur une vue de dessus vide (comme `retrouver:`, « devant » dessous),
	  et son empilement se dessine en perspective à côté, au fil de la saisie.
	- Clavier : chaque carreau, chaque trait est un bouton (Tab, Entrée, Espace) ; chaque pile
	  une case à chiffre.
	- Réponse de la case : la grille (`00000/01110/00000`, `motifAnswer`), '' sans pièce ;
	  cubes : les hauteurs (`0 0 0 / 0 2 1 / 0 0 0`, `motifCubesAnswer`), '' sans cube ;
	  jugée à une translation près (`motif-answer.ts`).
	- Faux : le message (il manque, de trop, tournée, pas la bonne forme), puis l'étape
	  attendue dessinée.
	- Sans `answer` (aperçu, cours) : le même geste, rien de jugé ; `solution: oui` ou la prop
	  `solution` : l'étape attendue dessinée, sans geste.

	@module components/markdown/nodes/Motif
-->
<script lang="ts">
	import type { EspaceNode } from '#lib/ubumark/types/espace.ts';
	import { MOTIF_UNAVAILABLE, type MotifNode } from '#lib/ubumark/types/motif.ts';
	import { readDrawingAnswer } from '#lib/ubumark/utils/cubes-gestes.ts';
	import {
		cropHeights,
		expectedMotifAnswer,
		motifAnswer,
		motifAnswerVerdict,
		motifCubesAnswer,
		readExpectedMotifAnswer,
		readMotifCubesAnswer,
		solutionGrid,
		solutionHeights
	} from '#lib/ubumark/utils/motif-answer.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import Cubes from './Cubes.svelte';
	import MotifDessin, { MOTIF_MARGE } from './MotifDessin.svelte';

	interface Props {
		node: MotifNode;
		/** La case de la question ; absente : geste libre, rien de jugé */
		answer?: BuildCase;
		/** Réponse attendue de la case : le message et la correction */
		expected?: string;
		/** L'étape attendue dessinée, sans geste (bonne réponse) */
		solution?: boolean;
		/** false : sans bouton « Tout effacer » (copie corrigée) */
		showControls?: boolean;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer */
		showErrors?: boolean;
		class?: string;
	}

	let {
		node,
		answer,
		expected,
		solution = false,
		showControls = true,
		showErrors,
		class: className = ''
	}: Props = $props();

	/**
	 * Taille d'un carreau (écart entre deux points), en pixels : la MÊME pour les étapes
	 * données, la grille de l'élève et la correction — l'élève compare. Réduite d'un même
	 * facteur pour tout le bloc seulement si un dessin seul dépasse la largeur disponible.
	 */
	const UNIT_MAX = 34;
	/** Ce que la zone prend autour des dessins : son retrait (2 × 8 px) et son cadre (2 × 2 px) */
	const ZONE_PADDING = 20;

	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());

	let spec = $derived(node.spec);
	let pieces = $derived(spec?.pieces ?? 'jetons');
	let verdict = $derived<boolean | null>(answer?.isCorrect ?? null);
	let locked = $derived((answer?.disabled ?? false) || verdict !== null);
	let value = $derived(answer?.value ?? '');
	/** L'étape attendue dessinée à la place de la grille vide */
	let montrerSolution = $derived(
		spec !== null && spec.attendue !== null && (solution || (answer === undefined && spec.solution))
	);

	/** Grille vide de la taille de la grille de l'élève */
	function emptyGrid(): boolean[][] {
		if (spec === null) return [];
		return Array.from({ length: spec.grille.rows }, () =>
			Array<boolean>(spec!.grille.cols).fill(false)
		);
	}

	/**
	 * Pièces posées : relues quand la valeur de la case change, réassignées à chaque geste
	 * (dérivé modifiable) ; une réponse d'une autre taille est ignorée à l'écran
	 */
	let grid = $derived.by<boolean[][]>(() => {
		if (spec === null) return [];
		const read = readDrawingAnswer(value);
		const fits =
			read !== null && read.length === spec.grille.rows && read[0].length === spec.grille.cols;
		return fits ? read : emptyGrid();
	});

	function toggle(y: number, x: number) {
		if (locked) return;
		const next = grid.map((row) => [...row]);
		next[y][x] = !next[y][x];
		grid = next;
		answer?.onChange(motifAnswer(next));
	}

	function clearAll() {
		grid = emptyGrid();
		hauteurs = emptyHeights();
		answer?.onChange('');
	}

	// ── cubes ─────────────────────────────────────────────────

	/** Vue de dessus vide de la taille de la grille de l'élève */
	function emptyHeights(): number[][] {
		if (spec === null) return [];
		return Array.from({ length: spec.grille.rows }, () => Array<number>(spec!.grille.cols).fill(0));
	}

	/** Hauteurs écrites (0 : case vide), relues de la case comme `grid` */
	let hauteurs = $derived.by<number[][]>(() => {
		if (spec === null || pieces !== 'cubes') return [];
		const read = readMotifCubesAnswer(value);
		const fits =
			read !== null && read.length === spec.grille.rows && read[0]?.length === spec.grille.cols;
		return fits ? read : emptyHeights();
	});

	/**
	 * Une hauteur de 1 à 6 ; case effacée (ou 0) : pas de pile. Un autre caractère est refusé :
	 * la case reprend la hauteur qu'elle avait (sinon l'élève le verrait alors qu'il ne compte pas)
	 */
	function writeHeight(r: number, c: number, input: HTMLInputElement) {
		if (locked) return;
		const typed = input.value.trim();
		const before = hauteurs[r][c];
		if (typed !== '' && typed !== '0' && !/^[1-6]$/.test(typed)) {
			input.value = before > 0 ? String(before) : '';
			return;
		}
		const digit = typed === '' ? 0 : Number(typed);
		if (digit === 0) input.value = '';
		const next = hauteurs.map((row) => [...row]);
		next[r][c] = digit;
		hauteurs = next;
		answer?.onChange(motifCubesAnswer(next));
	}

	/** Un assemblage de cubes dessiné en perspective (dessin seul de ```cubes) */
	const cubesNode = (heights: number[][]): EspaceNode => ({
		type: 'espace',
		genre: 'cubes',
		source: '',
		spec: { kind: 'cubes', heights, view: 'perspective' },
		errors: []
	});

	/** L'empilement de l'élève, recadré : dessiné à côté de sa vue de dessus */
	let empilement = $derived(cropHeights(hauteurs));

	function pileName(r: number, c: number): string {
		const rows = spec?.grille.rows ?? 0;
		const where = r === 0 ? ' (au fond)' : r === rows - 1 ? ' (devant)' : '';
		return `Nombre de cubes, rangée ${r + 1}${where}, colonne ${c + 1}`;
	}

	let rienPose = $derived(
		pieces === 'cubes'
			? !hauteurs.some((row) => row.some((h) => h > 0))
			: !grid.some((row) => row.some(Boolean))
	);

	function handleKey(event: KeyboardEvent, y: number, x: number) {
		if (event.key !== ' ' && event.key !== 'Enter') return;
		event.preventDefault();
		toggle(y, x);
	}

	// ── jetons ────────────────────────────────────────────────

	const tileName = (y: number, x: number) =>
		`Carreau rangée ${y + 1}, colonne ${x + 1}${grid[y]?.[x] ? ', jeton' : ''}`;

	// ── allumettes ────────────────────────────────────────────

	/** Marge autour de la grille de points (unités : un écart entre points) */
	const MARGE = MOTIF_MARGE;

	/** Largeur d'un dessin, en carreaux (jetons, piles) ou en écarts entre points (allumettes) */
	const widthUnits = (cols: number) =>
		pieces === 'allumettes' ? (cols - 1) / 2 + 2 * MARGE : cols + 0.1;

	/** Largeur du bloc, mesurée ; 0 avant la mesure */
	let blocWidth = $state(0);

	let unit = $derived.by(() => {
		if (spec === null || blocWidth <= 0) return UNIT_MAX;
		// Cubes : les étapes en perspective se réduisent seules (largeur du conteneur)
		const widest = Math.max(
			widthUnits(spec.grille.cols),
			...(pieces === 'cubes' ? [] : spec.donnees.map((donnee) => widthUnits(donnee.cols)))
		);
		return Math.min(UNIT_MAX, (blocWidth - ZONE_PADDING) / widest);
	});

	/** Les places d'allumettes de la grille fine (rangée et colonne de parités différentes) */
	let traits = $derived(
		grid.flatMap((row, y) =>
			row.flatMap((_, x) => {
				if ((x + y) % 2 === 0) return [];
				const horizontal = y % 2 === 0;
				const x1 = horizontal ? (x - 1) / 2 : x / 2;
				const y1 = horizontal ? y / 2 : (y - 1) / 2;
				return [
					{ y, x, horizontal, x1, y1, x2: horizontal ? x1 + 1 : x1, y2: horizontal ? y1 : y1 + 1 }
				];
			})
		)
	);

	let points = $derived.by(() => {
		if (spec === null || pieces !== 'allumettes') return [];
		const pointCols = (spec.grille.cols + 1) / 2;
		return Array.from({ length: ((spec.grille.rows + 1) / 2) * pointCols }, (_, k) => ({
			x: k % pointCols,
			y: Math.floor(k / pointCols)
		}));
	});

	/** Zone de toucher : le losange entre les deux points et les centres des carrés voisins */
	function losange(t: { horizontal: boolean; x1: number; y1: number; x2: number; y2: number }) {
		const mx = (t.x1 + t.x2) / 2;
		const my = (t.y1 + t.y2) / 2;
		return t.horizontal
			? `${t.x1},${t.y1} ${mx},${my - 0.5} ${t.x2},${t.y2} ${mx},${my + 0.5}`
			: `${t.x1},${t.y1} ${mx + 0.5},${my} ${t.x2},${t.y2} ${mx - 0.5},${my}`;
	}

	const stickName = (t: { horizontal: boolean; x1: number; y1: number; y: number; x: number }) =>
		(t.horizontal
			? `Allumette horizontale, ligne ${t.y1 + 1}, entre les colonnes ${t.x1 + 1} et ${t.x1 + 2}`
			: `Allumette verticale, colonne ${t.x1 + 1}, entre les lignes ${t.y1 + 1} et ${t.y1 + 2}`) +
		(grid[t.y]?.[t.x] ? ', posée' : '');

	// ── correction ────────────────────────────────────────────

	/** La réponse attendue : celle de la case, sinon celle du bloc (absente d'un énoncé masqué) */
	let attenduTexte = $derived(expected ?? (spec?.attendue ? expectedMotifAnswer(spec) : undefined));

	let message = $derived(
		verdict === false && attenduTexte !== undefined
			? motifAnswerVerdict(value, attenduTexte).message
			: undefined
	);

	/** L'étape attendue, recadrée, pour la correction */
	let etapeAttendue = $derived(
		attenduTexte === undefined ? null : (readExpectedMotifAnswer(attenduTexte)?.grid ?? null)
	);
	let numero = $derived((spec?.donnees.length ?? 0) + 1);
	let solutionCases = $derived(spec === null ? null : solutionGrid(spec));
	let solutionPiles = $derived(spec === null ? null : solutionHeights(spec));
	/** Cubes : l'étape attendue recadrée, pour la correction */
	let hauteursAttendues = $derived(
		attenduTexte === undefined ? null : (readExpectedMotifAnswer(attenduTexte)?.hauteurs ?? null)
	);
</script>

{#snippet vueDeDessus(values: number[][], editable: boolean)}
	{@const cols = values[0]?.length ?? 0}
	<div class="flex flex-col items-center gap-1">
		<div
			class="motif-piles grid"
			role="group"
			aria-label={editable
				? `Étape ${numero} : vue de dessus où écrire le nombre de cubes de chaque pile`
				: `Étape ${numero} : vue de dessus, nombre de cubes de chaque pile`}
			style:grid-template-columns="repeat({cols}, {unit}px)"
			style:grid-auto-rows="{unit}px"
		>
			{#each values as row, r (r)}
				{#each row as h, c (c)}
					{#if editable}
						<input
							class="motif-pile h-full w-full text-center text-lg"
							data-motif-place="{r},{c}"
							inputmode="numeric"
							maxlength="1"
							autocomplete="off"
							aria-label={pileName(r, c)}
							value={h > 0 ? String(h) : ''}
							disabled={locked}
							oninput={(event) => writeHeight(r, c, event.currentTarget)}
						/>
					{:else}
						<div
							class="motif-pile motif-pile-lue flex items-center justify-center text-lg"
							data-motif-pile={h > 0 ? h : undefined}
							role="img"
							aria-label="{pileName(r, c)} : {h}"
						>
							{h > 0 ? h : ''}
						</div>
					{/if}
				{/each}
			{/each}
		</div>
		<span class="text-xs text-muted-foreground">devant</span>
	</div>
{/snippet}

{#if spec === null || node.errors.length > 0}
	{#if errorsVisible}
		<div class="rounded-md border border-destructive p-3 text-sm text-foreground {className}">
			<p class="font-medium text-destructive">Bloc motif : question non affichée</p>
			<ul class="mt-1 list-disc pl-5">
				{#each node.errors as issue, i (i)}
					<li>{issue.message}</li>
				{/each}
			</ul>
		</div>
	{:else}
		<div
			class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
		>
			{MOTIF_UNAVAILABLE}
		</div>
	{/if}
{:else}
	<div
		class="motif-bloc my-3 flex flex-col items-center gap-2 {className}"
		data-motif
		bind:clientWidth={blocWidth}
		data-etat={verdict === null ? undefined : verdict ? 'juste' : 'faux'}
	>
		<div
			class="motif-zone flex flex-wrap items-end justify-center gap-x-6 gap-y-4 rounded-md border p-2"
			class:motif-juste={verdict === true}
			class:motif-faux={verdict === false}
		>
			{#each spec.donnees as donnee, k (k)}
				<figure class="flex flex-col items-center gap-1">
					<figcaption class="text-sm font-medium">Étape {k + 1}</figcaption>
					{#if pieces === 'cubes'}
						<div data-motif-cubes class="max-w-full">
							<Cubes node={cubesNode(donnee.hauteurs ?? [[0]])} />
						</div>
					{:else}
						<MotifDessin cases={donnee.cases} {pieces} {unit} label="Étape {k + 1}" />
					{/if}
				</figure>
			{/each}

			<figure class="flex max-w-full flex-col items-center gap-1">
				<figcaption class="text-sm font-medium">Étape {numero}</figcaption>
				{#if pieces === 'cubes'}
					{@const piles = montrerSolution && solutionPiles !== null ? solutionPiles : hauteurs}
					{@const pose = cropHeights(montrerSolution ? piles : hauteurs)}
					<div class="flex flex-wrap items-end justify-center gap-4">
						{@render vueDeDessus(piles, !montrerSolution)}
						<div class="motif-empilement flex items-end justify-center" data-motif-empilement>
							{#if (montrerSolution ? pose : empilement).length > 0}
								<Cubes node={cubesNode(montrerSolution ? pose : empilement)} />
							{:else}
								<p class="max-w-32 text-center text-xs text-muted-foreground">
									Ton empilement se dessine ici.
								</p>
							{/if}
						</div>
					</div>
				{:else if montrerSolution && solutionCases !== null}
					<MotifDessin cases={solutionCases} {pieces} {unit} fond label="Étape {numero}" />
				{:else if pieces === 'jetons'}
					{@const rows = spec.grille.rows}
					{@const cols = spec.grille.cols}
					<svg
						xmlns="http://www.w3.org/2000/svg"
						viewBox="-0.05 -0.05 {cols + 0.1} {rows + 0.1}"
						role="group"
						aria-label="Étape {numero} : quadrillage où poser les jetons"
						class="motif-grille"
						class:motif-verrouille={locked}
						style:width="{(cols + 0.1) * unit}px"
						style:aspect-ratio="{cols + 0.1} / {rows + 0.1}"
					>
						{#each grid as row, y (y)}
							{#each row as tile, x (x)}
								<rect
									class="motif-carreau"
									{x}
									{y}
									width="1"
									height="1"
									stroke-width="0.03"
									data-motif-place="{y},{x}"
									role="button"
									tabindex={locked ? -1 : 0}
									aria-label={tileName(y, x)}
									aria-pressed={tile}
									aria-disabled={locked}
									onclick={() => toggle(y, x)}
									onkeydown={(event) => handleKey(event, y, x)}
								/>
								{#if tile}
									<circle data-motif-jeton class="motif-jeton" cx={x + 0.5} cy={y + 0.5} r="0.36" />
								{/if}
							{/each}
						{/each}
					</svg>
				{:else}
					{@const w = (spec.grille.cols - 1) / 2 + 2 * MARGE}
					{@const h = (spec.grille.rows - 1) / 2 + 2 * MARGE}
					<svg
						xmlns="http://www.w3.org/2000/svg"
						viewBox="{-MARGE} {-MARGE} {w} {h}"
						role="group"
						aria-label="Étape {numero} : grille de points où poser les allumettes"
						class="motif-grille"
						class:motif-verrouille={locked}
						style:width="{w * unit}px"
						style:aspect-ratio="{w} / {h}"
					>
						{#each traits as t (`${t.y},${t.x}`)}
							<polygon
								class="motif-zone-trait"
								points={losange(t)}
								data-motif-place="{t.y},{t.x}"
								role="button"
								tabindex={locked ? -1 : 0}
								aria-label={stickName(t)}
								aria-pressed={grid[t.y][t.x]}
								aria-disabled={locked}
								onclick={() => toggle(t.y, t.x)}
								onkeydown={(event) => handleKey(event, t.y, t.x)}
							/>
						{/each}
						{#each traits as t (`${t.y},${t.x}`)}
							<line
								class={grid[t.y][t.x] ? 'motif-allumette' : 'motif-trace'}
								data-motif-allumette={grid[t.y][t.x] ? '' : undefined}
								x1={t.x1}
								y1={t.y1}
								x2={t.x2}
								y2={t.y2}
								stroke-width={grid[t.y][t.x] ? 0.14 : 0.03}
								stroke-linecap="round"
							/>
						{/each}
						{#each points as { x, y } (`${x},${y}`)}
							<circle data-motif-point class="motif-point" cx={x} cy={y} r="0.07" />
						{/each}
					</svg>
				{/if}
			</figure>
		</div>

		{#if showControls && !locked && !montrerSolution}
			<button
				type="button"
				class="flex min-h-11 items-center justify-center rounded-md border border-border bg-background px-3 text-sm hover:bg-muted disabled:opacity-40"
				disabled={rienPose}
				onclick={clearAll}
			>
				Tout effacer
			</button>
		{/if}

		{#if verdict !== null}
			<p class="sr-only" role="status">{verdict ? 'réponse juste' : 'réponse fausse'}</p>
		{/if}

		{#if verdict === false}
			{#if message}
				<p class="text-center text-sm">{message}</p>
			{/if}
			{#if pieces === 'cubes' && hauteursAttendues !== null}
				<div class="motif-correction flex flex-col items-center gap-1" data-motif-correction>
					<p class="text-sm font-medium text-muted-foreground">Correction : étape {numero}</p>
					<Cubes node={cubesNode(hauteursAttendues)} />
				</div>
			{:else if etapeAttendue !== null}
				<div class="motif-correction flex flex-col items-center gap-1">
					<p class="text-sm font-medium text-muted-foreground">Correction : étape {numero}</p>
					<MotifDessin cases={etapeAttendue} {pieces} {unit} label="Correction : étape {numero}" />
				</div>
			{/if}
		{/if}
	</div>
{/if}

<style>
	.motif-grille {
		max-width: 100%;
		height: auto;
		cursor: pointer;
		-webkit-user-select: none;
		user-select: none;
		-webkit-touch-callout: none;
		touch-action: manipulation;
	}

	.motif-verrouille {
		cursor: default;
	}

	.motif-zone {
		border-color: transparent;
	}

	.motif-juste {
		border-color: var(--color-success);
		border-width: 2px;
	}

	.motif-faux {
		border-color: var(--color-destructive);
		border-width: 2px;
	}

	/* Habillage sur les tokens du thème (light-dark() dans app.css) */
	.motif-carreau {
		fill: var(--color-background);
		stroke: color-mix(in srgb, var(--color-foreground) 45%, var(--color-background));
	}

	.motif-jeton {
		fill: var(--color-fig-orange);
		stroke: var(--color-foreground);
		stroke-width: 0.04;
		pointer-events: none;
	}

	/* Zone de toucher d'une allumette : invisible, mais touchable */
	.motif-zone-trait {
		fill: transparent;
		stroke: none;
	}

	.motif-allumette {
		stroke: var(--color-fig-orange);
		pointer-events: none;
	}

	/* Place d'une allumette pas encore posée : un trait très léger, pour la trouver */
	.motif-trace {
		stroke: color-mix(in srgb, var(--color-foreground) 18%, var(--color-background));
		pointer-events: none;
	}

	.motif-point {
		fill: var(--color-foreground);
		pointer-events: none;
	}

	/* Cubes : la vue de dessus, une case à chiffre par pile, sur un quadrillage */
	.motif-pile {
		border: 1px solid color-mix(in srgb, var(--color-foreground) 45%, var(--color-background));
		margin: 0 -1px -1px 0;
		background: var(--color-background);
		color: var(--color-foreground);
	}

	.motif-pile:focus-visible {
		outline: 3px solid var(--color-ring);
		outline-offset: -2px;
		position: relative;
	}

	.motif-empilement {
		min-width: 6rem;
		min-height: 4rem;
	}

	/*
	 * Focus : un trait, pas un `outline` — dans un SVG, l'outline se compte en unités du
	 * dessin et recouvrirait les carreaux voisins
	 */
	.motif-carreau:focus,
	.motif-zone-trait:focus {
		outline: none;
	}

	.motif-carreau:focus-visible,
	.motif-zone-trait:focus-visible {
		stroke: var(--color-ring);
		stroke-width: 0.08;
	}

	.motif-zone-trait:focus-visible {
		fill: color-mix(in srgb, var(--color-ring) 15%, transparent);
	}
</style>
