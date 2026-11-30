<!--
	RobotQuadrillage.svelte
	=======================

	Le dessin d'un bloc ```robot (chantier `suite-fleches`) : le quadrillage de cases, les
	cases grises, la case verte, le robot sur sa case de départ (tourné dans son sens en
	avance-pivote).

	- `chemin` : le trajet de l'élève, de centre de case en centre de case, vert s'il arrive
	  (`verdict`), rouge sinon ; `bute` : la case où il n'a pas pu entrer, une croix rouge sur
	  le bord franchi.
	- `attendu` : le trajet d'un code juste, en pointillés.
	- `couleurs` : cases colorées, une lettre dans leur coin (R, B, J, O, V).
	- Robot à exécuter (outil n° 104) : `toucher` rend chaque case touchable (un bouton ; une
	  seule dans l'ordre de tabulation, les flèches passent d'une case à l'autre, Entrée ou
	  Espace la touche) ; `marque` : la case de l'élève, une croix, rouge si `marqueVerdict`
	  est faux ; `robotFin` : le robot dessiné sur sa case d'arrivée.
	- Repère du bloc : (1, 1) = case en bas à gauche.

	@module components/markdown/nodes/RobotQuadrillage
-->
<script lang="ts">
	import {
		LETTRE_COULEUR,
		type Case,
		type CaseColoree,
		type RobotScene,
		type Sens
	} from '#lib/ubumark/types/robot.ts';

	interface Props {
		scene: RobotScene;
		/** Trajet de l'élève, départ compris ; absent : le robot seul */
		chemin?: readonly Case[] | null;
		/** true : le trajet en vert ; false : en rouge ; null : couleur neutre */
		verdict?: boolean | null;
		/** Case où le robot n'a pas pu entrer (sortie, case grise) */
		bute?: Case | null;
		/** Trajet d'un code juste, en pointillés */
		attendu?: readonly Case[] | null;
		/** Nom accessible ; défaut : la scène décrite */
		label?: string;
		/** Cases colorées */
		couleurs?: readonly CaseColoree[];
		/** Présent : chaque case se touche (robot à exécuter) */
		toucher?: (c: Case) => void;
		/** La case de l'élève : une croix */
		marque?: Case | null;
		/** false : la croix en rouge ; true : en vert ; null : couleur neutre */
		marqueVerdict?: boolean | null;
		/** Le robot sur sa case d'arrivée (le robot de départ s'estompe) */
		robotFin?: { case: Case; sens: Sens | null } | null;
	}

	let {
		scene,
		chemin = null,
		verdict = null,
		bute = null,
		attendu = null,
		label,
		couleurs = [],
		toucher,
		marque = null,
		marqueVerdict = null,
		robotFin = null
	}: Props = $props();

	const COULEUR_DITE: Record<CaseColoree['couleur'], string> = {
		rouge: 'rouge',
		bleu: 'bleu',
		jaune: 'jaune',
		orange: 'orange',
		violet: 'violet'
	};

	/** La case qui a le focus clavier (une seule dans l'ordre de tabulation) */
	let focusVoulu = $state<Case | null>(null);
	let svg: SVGSVGElement | undefined = $state();

	/** Côté d'une case à l'écran (px), au plus */
	const CASE_PX = 44;

	const ROTATION: Record<Sens, number> = { haut: 0, droite: 90, bas: 180, gauche: 270 };
	const SENS_DIT: Record<Sens, string> = {
		haut: 'vers le haut',
		droite: 'vers la droite',
		bas: 'vers le bas',
		gauche: 'vers la gauche'
	};

	let colonnes = $derived(Array.from({ length: scene.colonnes }, (_, i) => i + 1));
	let lignes = $derived(Array.from({ length: scene.lignes }, (_, i) => i + 1));

	/** Coin haut gauche d'une case */
	const x = (c: Case) => c.col - 1;
	const y = (c: Case) => scene.lignes - c.ligne;
	/** Centre d'une case */
	const cx = (c: Case) => c.col - 0.5;
	const cy = (c: Case) => scene.lignes - c.ligne + 0.5;

	const points = (cases: readonly Case[]) => cases.map((c) => `${cx(c)},${cy(c)}`).join(' ');

	const memeCase = (a: Case, b: Case) => a.col === b.col && a.ligne === b.ligne;
	const grise = (c: Case) => scene.interdites.some((g) => memeCase(g, c));
	const couleurDe = (c: Case) => couleurs.find((x) => memeCase(x, c)) ?? null;
	let focusCase = $derived(focusVoulu ?? marque ?? scene.depart);
	let fin = $derived(chemin && chemin.length > 0 ? chemin[chemin.length - 1] : null);
	/** La croix : sur le bord entre la dernière case atteinte et celle où le robot bute */
	let croix = $derived(
		fin && bute ? { x: (cx(fin) + cx(bute)) / 2, y: (cy(fin) + cy(bute)) / 2 } : null
	);
	let couleurChemin = $derived(
		verdict === true
			? 'var(--color-success)'
			: verdict === false
				? 'var(--color-destructive)'
				: 'var(--color-primary)'
	);

	const caseDite = (c: Case) => `colonne ${c.col}, ligne ${c.ligne}`;

	/** Nom d'une case touchable : sa place, sa couleur, grise ou départ du robot */
	function nomCase(c: Case): string {
		const coloree = couleurDe(c);
		const suite = coloree
			? `, ${COULEUR_DITE[coloree.couleur]}`
			: grise(c)
				? ', case grise'
				: memeCase(c, scene.depart)
					? ', départ du robot'
					: '';
		return `${caseDite(c)}${suite}`;
	}

	const PAS_CLAVIER: Record<string, Case> = {
		ArrowUp: { col: 0, ligne: 1 },
		ArrowDown: { col: 0, ligne: -1 },
		ArrowRight: { col: 1, ligne: 0 },
		ArrowLeft: { col: -1, ligne: 0 }
	};

	function onCaseKeydown(event: KeyboardEvent, c: Case) {
		if (event.key === 'Enter' || event.key === ' ') {
			event.preventDefault();
			toucher?.(c);
			return;
		}
		const pas = PAS_CLAVIER[event.key];
		if (!pas) return;
		event.preventDefault();
		const suivante = { col: c.col + pas.col, ligne: c.ligne + pas.ligne };
		if (
			suivante.col < 1 ||
			suivante.col > scene.colonnes ||
			suivante.ligne < 1 ||
			suivante.ligne > scene.lignes
		) {
			return;
		}
		focusVoulu = suivante;
		svg
			?.querySelector<SVGElement>(`[data-robot-case="${suivante.col},${suivante.ligne}"]`)
			?.focus();
	}

	let description = $derived.by(() => {
		const morceaux = [
			`Quadrillage de ${scene.colonnes} colonnes et ${scene.lignes} lignes`,
			`le robot est sur la case ${caseDite(scene.depart)}${scene.sens ? `, tourné ${SENS_DIT[scene.sens]}` : ''}`
		];
		if (scene.arrivee) morceaux.push(`case verte : ${caseDite(scene.arrivee)}`);
		if (scene.interdites.length > 0) {
			morceaux.push(`cases grises : ${scene.interdites.map(caseDite).join(' ; ')}`);
		}
		for (const c of couleurs) morceaux.push(`case ${COULEUR_DITE[c.couleur]} : ${caseDite(c)}`);
		return `${morceaux.join(' ; ')}.`;
	});
</script>

<svg
	bind:this={svg}
	class="robot-quadrillage mx-auto block h-auto w-full"
	style:max-width="{scene.colonnes * CASE_PX}px"
	viewBox="-0.08 -0.08 {scene.colonnes + 0.16} {scene.lignes + 0.16}"
	role={toucher ? 'group' : 'img'}
	aria-label={label ?? description}
>
	{#each lignes as ligne (ligne)}
		{#each colonnes as col (col)}
			{@const c = { col, ligne }}
			{@const coloree = couleurDe(c)}
			<!-- Une case colorée garde sa couleur, même d'arrivée (son bord vert la dit) -->
			{@const classe = grise(c)
				? 'robot-grise'
				: coloree
					? `robot-case robot-${coloree.couleur}`
					: scene.arrivee?.col === col && scene.arrivee.ligne === ligne
						? 'robot-arrivee'
						: 'robot-case'}
			{#if toucher}
				<rect
					x={x(c)}
					y={y(c)}
					width="1"
					height="1"
					class="{classe} robot-touchable"
					data-robot-case="{col},{ligne}"
					role="button"
					tabindex={memeCase(c, focusCase) ? 0 : -1}
					aria-label={nomCase(c)}
					aria-pressed={marque !== null && memeCase(marque, c)}
					onclick={() => {
						focusVoulu = c;
						toucher?.(c);
					}}
					onkeydown={(event) => onCaseKeydown(event, c)}
				/>
			{:else}
				<rect
					x={x(c)}
					y={y(c)}
					width="1"
					height="1"
					class={classe}
					data-robot-case="{col},{ligne}"
				/>
			{/if}
		{/each}
	{/each}

	{#if scene.arrivee}
		<!-- Bord épais de la case d'arrivée, par-dessus ses voisines -->
		<rect
			x={x(scene.arrivee) + 0.04}
			y={y(scene.arrivee) + 0.04}
			width="0.92"
			height="0.92"
			class="robot-arrivee-bord"
		/>
	{/if}

	{#each couleurs as c (`${c.col},${c.ligne}`)}
		<text x={x(c) + 0.08} y={y(c) + 0.3} class="robot-lettre" aria-hidden="true">
			{LETTRE_COULEUR[c.couleur]}
		</text>
	{/each}

	{#if chemin && chemin.length > 1}
		<polyline points={points(chemin)} class="robot-chemin" style:stroke={couleurChemin} />
	{/if}
	<!-- Par-dessus le trajet de l'élève : visible là où les deux se recouvrent -->
	{#if attendu && attendu.length > 1}
		<polyline points={points(attendu)} class="robot-attendu" />
	{/if}
	{#if fin && chemin && chemin.length > 1}
		<circle cx={cx(fin)} cy={cy(fin)} r="0.12" style:fill={couleurChemin} />
	{/if}

	<!-- Le robot sur sa case de départ -->
	<g
		transform="translate({cx(scene.depart)} {cy(scene.depart)}) rotate({scene.sens
			? ROTATION[scene.sens]
			: 0})"
		class="robot-robot"
		class:robot-estompe={(chemin !== null && chemin.length > 1) || robotFin !== null}
	>
		<rect x="-0.3" y="-0.26" width="0.6" height="0.56" rx="0.12" class="robot-corps" />
		<circle cx="-0.13" cy="-0.04" r="0.07" class="robot-oeil" />
		<circle cx="0.13" cy="-0.04" r="0.07" class="robot-oeil" />
		{#if scene.sens}
			<!-- Son nez : le sens où il avance -->
			<path d="M -0.16 -0.28 L 0 -0.45 L 0.16 -0.28 Z" class="robot-nez" />
		{:else}
			<line x1="0" y1="-0.26" x2="0" y2="-0.38" class="robot-antenne" />
			<circle cx="0" cy="-0.4" r="0.05" class="robot-nez" />
		{/if}
	</g>

	{#if robotFin}
		<!-- Le robot sur sa case d'arrivée -->
		<g
			transform="translate({cx(robotFin.case)} {cy(robotFin.case)}) rotate({robotFin.sens
				? ROTATION[robotFin.sens]
				: 0})"
			class="robot-robot"
		>
			<rect x="-0.3" y="-0.26" width="0.6" height="0.56" rx="0.12" class="robot-corps" />
			<circle cx="-0.13" cy="-0.04" r="0.07" class="robot-oeil" />
			<circle cx="0.13" cy="-0.04" r="0.07" class="robot-oeil" />
			{#if robotFin.sens}
				<path d="M -0.16 -0.28 L 0 -0.45 L 0.16 -0.28 Z" class="robot-nez" />
			{/if}
		</g>
	{/if}

	{#if marque}
		<!-- La case de l'élève : une croix dans son coin bas droit (le robot peut occuper le centre) -->
		<g
			transform="translate({x(marque) + 0.72} {y(marque) + 0.72})"
			class="robot-marque"
			class:robot-marque-faux={marqueVerdict === false}
			class:robot-marque-juste={marqueVerdict === true}
		>
			<line x1="-0.17" y1="-0.17" x2="0.17" y2="0.17" />
			<line x1="-0.17" y1="0.17" x2="0.17" y2="-0.17" />
		</g>
	{/if}

	{#if croix}
		<g transform="translate({croix.x} {croix.y})" class="robot-croix">
			<line x1="-0.18" y1="-0.18" x2="0.18" y2="0.18" />
			<line x1="-0.18" y1="0.18" x2="0.18" y2="-0.18" />
		</g>
	{/if}
</svg>

<style>
	.robot-case,
	.robot-grise,
	.robot-arrivee {
		stroke: var(--color-muted-foreground);
		stroke-width: 0.03;
	}

	.robot-case {
		fill: var(--color-background);
	}

	.robot-grise {
		fill: var(--color-muted-foreground);
		fill-opacity: 0.55;
	}

	.robot-arrivee {
		fill: var(--color-success);
		fill-opacity: 0.35;
	}

	.robot-chemin,
	.robot-attendu {
		fill: none;
		stroke-linecap: round;
		stroke-linejoin: round;
	}

	.robot-chemin {
		stroke-width: 0.1;
	}

	.robot-attendu {
		stroke: var(--color-foreground);
		stroke-width: 0.06;
		stroke-dasharray: 0.15 0.12;
		opacity: 0.7;
	}

	.robot-corps {
		fill: var(--color-primary);
	}

	.robot-oeil {
		fill: var(--color-primary-foreground);
	}

	.robot-nez {
		fill: var(--color-primary);
	}

	.robot-antenne {
		stroke: var(--color-primary);
		stroke-width: 0.05;
	}

	.robot-estompe {
		opacity: 0.55;
	}

	/* Cases colorées : teintes fixes et légères, lisibles dans les deux thèmes ; la lettre dit
	   la couleur à qui la distingue mal */
	.robot-rouge {
		fill: #e53935;
		fill-opacity: 0.4;
	}

	.robot-bleu {
		fill: #1e88e5;
		fill-opacity: 0.4;
	}

	.robot-jaune {
		fill: #fdd835;
		fill-opacity: 0.55;
	}

	.robot-orange {
		fill: #fb8c00;
		fill-opacity: 0.45;
	}

	.robot-violet {
		fill: #8e24aa;
		fill-opacity: 0.4;
	}

	.robot-arrivee-bord {
		fill: none;
		stroke: var(--color-success);
		stroke-width: 0.08;
		pointer-events: none;
	}

	.robot-lettre {
		fill: var(--color-foreground);
		font-size: 0.28px;
		font-weight: 700;
		pointer-events: none;
	}

	.robot-touchable {
		cursor: pointer;
	}

	.robot-touchable:focus {
		outline: none;
	}

	.robot-touchable:focus-visible {
		stroke: var(--color-ring);
		stroke-width: 0.1;
	}

	.robot-chemin,
	.robot-attendu,
	.robot-robot,
	.robot-marque {
		pointer-events: none;
	}

	.robot-marque line {
		stroke: var(--color-primary);
		stroke-width: 0.09;
		stroke-linecap: round;
	}

	.robot-marque-faux line {
		stroke: var(--color-destructive);
	}

	.robot-marque-juste line {
		stroke: var(--color-success);
	}

	.robot-croix line {
		stroke: var(--color-destructive);
		stroke-width: 0.1;
		stroke-linecap: round;
	}
</style>
