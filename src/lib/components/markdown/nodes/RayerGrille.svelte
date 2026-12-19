<!--
	RayerGrille.svelte
	==================

	Le dessin d'un bloc ```rayer (chantier `comptes-mere-ubu`) : la grille de nombres, le total
	de chaque ligne à droite et de chaque colonne en dessous.

	- `rayees` : les cases rayées (nombre grisé, trait en travers).
	- `verdict` : true, cadre vert ; false, cadre rouge ; null, neutre.
	- `lignesFausses` / `colonnesFausses` : leurs totaux en rouge (après la validation).
	- `ontoucher` : les cases sont des boutons (sauf `verrouille`). Clavier : flèches d'une case
	  à l'autre (un seul arrêt de tabulation), Entrée ou Espace pour rayer ou remettre.

	@module components/markdown/nodes/RayerGrille
-->
<script lang="ts">
	import type { Case } from '#lib/ubumark/types/rayer.ts';
	import { ecrireValeur } from '#lib/ubumark/utils/rayer-moteur.ts';

	interface Props {
		echelle: 1 | 10;
		valeurs: readonly (readonly number[])[];
		totauxLignes: readonly number[];
		totauxColonnes: readonly number[];
		rayees?: readonly Case[];
		verdict?: boolean | null;
		lignesFausses?: readonly number[];
		colonnesFausses?: readonly number[];
		/** Absent : la grille est un dessin */
		ontoucher?: (c: Case) => void;
		/** Les cases restent des boutons (le focus ne se perd pas), aucune ne répond */
		verrouille?: boolean;
		/** Mis en tête du nom accessible (« Ta grille »), devant la grille décrite */
		label?: string;
	}

	let {
		echelle,
		valeurs,
		totauxLignes,
		totauxColonnes,
		rayees = [],
		verdict = null,
		lignesFausses = [],
		colonnesFausses = [],
		ontoucher,
		verrouille = false,
		label
	}: Props = $props();

	const cle = (c: Case) => `${c.ligne},${c.col}`;

	let nLignes = $derived(valeurs.length);
	let nColonnes = $derived(totauxColonnes.length);
	let lignes = $derived(Array.from({ length: nLignes }, (_, i) => i + 1));
	let colonnes = $derived(Array.from({ length: nColonnes }, (_, i) => i + 1));
	let rayee = $derived(new Set(rayees.map(cle)));
	let interactive = $derived(ontoucher !== undefined);

	/** La case qui porte l'arrêt de tabulation (clavier) */
	let focus = $state<Case>({ ligne: 1, col: 1 });

	/** La grille dite : taille, totaux et cases rayées (un dessin n'annonce pas ses cases) */
	let description = $derived.by(() => {
		const morceaux = [
			`Grille de ${nColonnes} colonnes et ${nLignes} lignes`,
			`totaux des lignes : ${totauxLignes.map(ecrire).join(', ')}`,
			`totaux des colonnes : ${totauxColonnes.map(ecrire).join(', ')}`
		];
		if (rayees.length > 0) {
			const dites = rayees.map(
				(c) => `ligne ${c.ligne} colonne ${c.col} (${ecrire(valeurs[c.ligne - 1][c.col - 1])})`
			);
			morceaux.push(`cases rayées : ${dites.join(', ')}`);
		}
		return `${morceaux.join(' ; ')}.`;
	});

	let grille = $state<HTMLDivElement>();

	/** Police : plus petite pour les nombres longs (la grille tient sur un téléphone) */
	let taille = $derived.by(() => {
		const textes = [...valeurs.flat(), ...totauxLignes, ...totauxColonnes].map(ecrire);
		const plusLong = Math.max(...textes.map((t) => t.length));
		if (plusLong <= 3) return '0.95rem';
		if (plusLong <= 5) return '0.85rem';
		return '0.7rem';
	});

	function ecrire(v: number): string {
		return ecrireValeur(v, echelle);
	}

	function caseDite(c: Case): string {
		const nombre = ecrire(valeurs[c.ligne - 1][c.col - 1]);
		return `ligne ${c.ligne}, colonne ${c.col} : ${nombre}${rayee.has(cle(c)) ? ', rayé' : ''}`;
	}

	function onKeydown(event: KeyboardEvent, c: Case) {
		const pas: Record<string, [number, number]> = {
			ArrowUp: [-1, 0],
			ArrowDown: [1, 0],
			ArrowLeft: [0, -1],
			ArrowRight: [0, 1]
		};
		const d = pas[event.key];
		if (d === undefined) return;
		event.preventDefault();
		const suivante = {
			ligne: Math.min(nLignes, Math.max(1, c.ligne + d[0])),
			col: Math.min(nColonnes, Math.max(1, c.col + d[1]))
		};
		focus = suivante;
		grille?.querySelector<HTMLButtonElement>(`[data-rayer-case="${cle(suivante)}"]`)?.focus();
	}

	function onClick(c: Case) {
		focus = c;
		if (!verrouille) ontoucher?.(c);
	}
</script>

<div class="rayer-defile overflow-x-auto">
	<div
		bind:this={grille}
		class="rayer-grille mx-auto"
		class:rayer-juste={verdict === true}
		class:rayer-faux={verdict === false}
		style:grid-template-columns="repeat({nColonnes}, minmax(2.125rem, max-content)) minmax(2.125rem,
		max-content)"
		style:--rayer-taille={taille}
		role={interactive ? 'group' : 'img'}
		aria-label={label === undefined ? description : `${label}. ${description}`}
	>
		{#each lignes as ligne (ligne)}
			{#each colonnes as col (col)}
				{@const c = { ligne, col }}
				{@const k = cle(c)}
				{@const classes = ['rayer-case', rayee.has(k) && 'rayer-rayee'].filter(Boolean).join(' ')}
				{@const nombre = ecrire(valeurs[ligne - 1][col - 1])}
				{#if interactive}
					<button
						type="button"
						class={classes}
						data-rayer-case={k}
						data-rayer-focus={focus.ligne === ligne && focus.col === col ? '' : undefined}
						tabindex={focus.ligne === ligne && focus.col === col ? 0 : -1}
						aria-label={caseDite(c)}
						aria-pressed={rayee.has(k)}
						aria-disabled={verrouille}
						onclick={() => onClick(c)}
						onkeydown={(event) => onKeydown(event, c)}
					>
						<span class="rayer-nombre">{nombre}</span>
					</button>
				{:else}
					<span class={classes} data-rayer-case={k}><span class="rayer-nombre">{nombre}</span></span
					>
				{/if}
			{/each}
			<span
				class="rayer-total rayer-total-ligne"
				class:rayer-total-faux={lignesFausses.includes(ligne - 1)}
				data-rayer-total="l{ligne}"
				aria-hidden="true">{ecrire(totauxLignes[ligne - 1])}</span
			>
		{/each}
		{#each colonnes as col (col)}
			<span
				class="rayer-total rayer-total-colonne"
				class:rayer-total-faux={colonnesFausses.includes(col - 1)}
				data-rayer-total="c{col}"
				aria-hidden="true">{ecrire(totauxColonnes[col - 1])}</span
			>
		{/each}
		<span aria-hidden="true"></span>
	</div>
</div>

<style>
	.rayer-grille {
		display: grid;
		width: max-content;
		gap: 0;
	}

	.rayer-case {
		display: flex;
		align-items: center;
		justify-content: center;
		min-height: 2.75rem;
		padding: 0 0.25rem;
		margin: -0.5px;
		border: 1px solid var(--color-muted-foreground);
		background: var(--color-background);
		color: var(--color-foreground);
		font-size: var(--rayer-taille);
		font-variant-numeric: tabular-nums;
		white-space: nowrap;
		touch-action: manipulation;
	}

	button.rayer-case {
		cursor: pointer;
	}

	button.rayer-case[aria-disabled='true'] {
		cursor: default;
	}

	button.rayer-case:focus-visible {
		position: relative;
		z-index: 1;
		outline: 2px solid var(--color-ring);
		outline-offset: -3px;
	}

	/*
	 * Rayée : nombre grisé, trait fin en diagonale, lisible aussi sans couleur. Jamais un trait
	 * horizontal : il se confondrait avec le signe moins d'un relatif (−9 rayé lu 9).
	 */
	.rayer-rayee {
		position: relative;
		background: color-mix(in oklab, var(--color-muted-foreground) 18%, var(--color-background));
	}

	.rayer-rayee .rayer-nombre {
		color: var(--color-muted-foreground);
	}

	.rayer-rayee::after {
		--trait: color-mix(in oklab, var(--color-foreground) 60%, transparent);
		content: '';
		position: absolute;
		inset: 0;
		background: linear-gradient(
			to top right,
			transparent calc(50% - 0.75px),
			var(--trait) calc(50% - 0.75px),
			var(--trait) calc(50% + 0.75px),
			transparent calc(50% + 0.75px)
		);
		pointer-events: none;
	}

	.rayer-total {
		display: flex;
		align-items: center;
		justify-content: center;
		min-height: 2.75rem;
		padding: 0 0.25rem;
		font-size: var(--rayer-taille);
		font-weight: 700;
		font-variant-numeric: tabular-nums;
		white-space: nowrap;
	}

	.rayer-total-ligne {
		border-left: 2px solid var(--color-foreground);
	}

	.rayer-total-colonne {
		border-top: 2px solid var(--color-foreground);
	}

	.rayer-total-faux {
		color: var(--color-destructive);
		background: color-mix(in oklab, var(--color-destructive) 12%, var(--color-background));
	}
</style>
