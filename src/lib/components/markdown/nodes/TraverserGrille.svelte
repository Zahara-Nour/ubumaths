<!--
	TraverserGrille.svelte
	======================

	Le dessin d'un bloc ```traverser (chantier `peages`) : le nombre de départ au-dessus de la
	première case, les cases, la valeur demandée sous la dernière. Une opération a un bord plein,
	un contrôle (« passe si > 3 ») un bord en tirets et des coins ronds.

	- `chemin` : les cases d'un chemin, teintées (neutre ; vert ou rouge selon `verdict`) ; leur
	  rang dans le chemin en petit, ou `valeurs` (le nombre après chaque case) au corrigé.
	- `faute` : la case où le chemin casse, en rouge vif.
	- `attendu` : le bon chemin, cases cerclées en pointillés.
	- `touchables` + `ontoucher` : les cases sont des boutons ; seules les cases touchables
	  répondent. Clavier : flèches d'une case à l'autre (un seul arrêt de tabulation), Entrée ou
	  Espace pour toucher.

	@module components/markdown/nodes/TraverserGrille
-->
<script lang="ts">
	import type { Case, GrilleTraverser } from '#lib/ubumark/types/traverser.ts';
	import { ecrireCase, ecrireNombre, morceauxCase } from '#lib/ubumark/utils/traverser-answer.ts';
	import { caseDuRang, estControle } from '#lib/ubumark/utils/traverser-moteur.ts';

	interface Props {
		grille: GrilleTraverser;
		chemin?: readonly Case[];
		/** true : le chemin en vert ; false : en rouge ; null : couleur neutre */
		verdict?: boolean | null;
		faute?: Case | null;
		attendu?: readonly Case[] | null;
		/** Le nombre après chaque case du chemin, dans son ordre (corrigé) */
		valeurs?: readonly number[] | null;
		/** Cases qui répondent au toucher ; absent : la grille est un dessin */
		touchables?: readonly Case[] | null;
		ontoucher?: (c: Case) => void;
		/** Début du nom accessible (« Ton chemin ») ; suivent la grille et le chemin montré */
		label?: string;
	}

	let {
		grille,
		chemin = [],
		verdict = null,
		faute = null,
		attendu = null,
		valeurs = null,
		touchables = null,
		ontoucher,
		label
	}: Props = $props();

	const cle = (c: Case) => `${c.ligne},${c.col}`;

	let rangs = $derived(new Map(chemin.map((c, i) => [cle(c), i])));
	let surAttendu = $derived(new Set((attendu ?? []).map(cle)));
	let touchable = $derived(new Set((touchables ?? []).map(cle)));
	let interactive = $derived(touchables !== null && ontoucher !== undefined);
	let derniere = $derived(chemin.length > 0 ? cle(chemin[chemin.length - 1]) : null);

	/** La case qui porte l'arrêt de tabulation (clavier) */
	let focus = $state<Case | null>(null);
	let arret = $derived(focus ?? touchables?.[0] ?? { ligne: 1, col: 1 });

	let description = $derived(
		`Grille de ${grille.colonnes} colonnes et ${grille.lignes} lignes ; départ : ${ecrireNombre(grille.depart)}, en haut à gauche ; sortie en bas à droite, valeur demandée : ${ecrireNombre(grille.cible)}. Cases, ligne par ligne : ${grille.cases.map(ecrireCase).join(' ; ')}.`
	);

	/** Le chemin montré, en mots : ses cases, le nombre après chacune (corrigé), où il casse */
	let cheminDecrit = $derived.by(() => {
		if (chemin.length === 0) return '';
		const cases = chemin.map((c, i) => {
			const valeur = valeurs?.[i];
			const nombre = valeur === undefined ? '' : `, ${ecrireNombre(valeur)}`;
			const casse = faute !== null && cle(faute) === cle(c) ? ', le chemin casse ici' : '';
			return `ligne ${c.ligne}, colonne ${c.col}${nombre}${casse}`;
		});
		return ` Chemin : ${cases.join(' ; ')}.`;
	});

	let racine = $state<HTMLDivElement>();

	function caseDite(c: Case, rang: number): string {
		const morceaux = [`ligne ${c.ligne}, colonne ${c.col} : ${ecrireCase(grille.cases[rang])}`];
		if (rang === 0) morceaux.push('entrée');
		if (rang === grille.cases.length - 1) morceaux.push('sortie');
		if (faute !== null && cle(faute) === cle(c)) morceaux.push('ton chemin casse ici');
		if (surAttendu.has(cle(c))) morceaux.push('sur le bon chemin');
		return morceaux.join(', ');
	}

	/** Coupures permises : « |x − 2| / < 5 » (pas entre les barres), « multiple / de 5 » */
	const sansCoupure = (texte: string) =>
		texte.replace(/ (?=[^<]*\|)/g, '\u00a0').replace('de ', 'de\u00a0');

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
			ligne: Math.min(grille.lignes, Math.max(1, c.ligne + d[0])),
			col: Math.min(grille.colonnes, Math.max(1, c.col + d[1]))
		};
		focus = suivante;
		racine?.querySelector<HTMLButtonElement>(`[data-traverser-case="${cle(suivante)}"]`)?.focus();
	}

	function onClick(c: Case) {
		focus = c;
		if (touchable.has(cle(c))) ontoucher?.(c);
	}
</script>

{#snippet contenu(rang: number, k: string)}
	{@const m = morceauxCase(grille.cases[rang])}
	{@const i = rangs.get(k)}
	{#if i !== undefined}
		<span class="traverser-rang" aria-hidden="true">
			{valeurs?.[i] === undefined ? i + 1 : ecrireNombre(valeurs[i])}
		</span>
	{/if}
	{#if m.avant !== ''}
		<span class="traverser-avant">{m.avant}</span>
	{/if}
	<span
		class={m.avant === '' ? 'traverser-texte' : 'traverser-condition'}
		class:traverser-mots={grille.cases[rang].kind === 'carre'}>{sansCoupure(m.texte)}</span
	>
{/snippet}

<div class="traverser-place" style:--traverser-colonnes={grille.colonnes}>
	<div
		bind:this={racine}
		class="traverser-grille"
		class:traverser-juste={verdict === true}
		class:traverser-faux={verdict === false}
		role={interactive ? 'group' : 'img'}
		aria-label={interactive
			? (label ?? description)
			: `${label ? `${label}. ` : ''}${description}${cheminDecrit}`}
	>
		<p class="traverser-bout" aria-hidden="true">
			Départ <strong>{ecrireNombre(grille.depart)}</strong> ↓
		</p>
		<div class="traverser-cases" class:traverser-quatre={grille.colonnes === 4}>
			{#each grille.cases as contenuCase, rang (rang)}
				{@const c = caseDuRang(rang, grille.colonnes)}
				{@const k = cle(c)}
				{@const classes = [
					'traverser-case',
					estControle(contenuCase) && 'traverser-controle',
					rangs.has(k) && 'traverser-pris',
					faute !== null && cle(faute) === k && 'traverser-fautive',
					surAttendu.has(k) && 'traverser-attendu',
					touchable.has(k) && 'traverser-touchable'
				]
					.filter(Boolean)
					.join(' ')}
				{#if interactive}
					{@const ici = arret.ligne === c.ligne && arret.col === c.col}
					<button
						type="button"
						class={classes}
						data-traverser-case={k}
						data-traverser-focus={ici ? '' : undefined}
						tabindex={ici ? 0 : -1}
						aria-label={caseDite(c, rang)}
						aria-pressed={rangs.has(k)}
						aria-disabled={!touchable.has(k)}
						aria-current={derniere === k ? 'step' : undefined}
						onclick={() => onClick(c)}
						onkeydown={(event) => onKeydown(event, c)}
					>
						{@render contenu(rang, k)}
					</button>
				{:else}
					<span class={classes} data-traverser-case={k}>{@render contenu(rang, k)}</span>
				{/if}
			{/each}
		</div>
		<p class="traverser-bout traverser-sortie" aria-hidden="true">
			↓ Sortie <strong>{ecrireNombre(grille.cible)}</strong>
		</p>
	</div>
</div>

<style>
	/* La piste donne sa largeur à la grille : `container-type: inline-size` lui retire la sienne,
	   elle tombait à zéro dans un cadre réglé sur son contenu. Minimum 0 : elle rétrécit. */
	.traverser-place {
		display: grid;
		grid-template-columns: minmax(0, calc(var(--traverser-colonnes) * 6.5rem));
		justify-content: center;
	}

	.traverser-grille {
		container-type: inline-size;
	}

	.traverser-cases {
		display: grid;
		grid-template-columns: repeat(var(--traverser-colonnes), minmax(0, 1fr));
		gap: 0.375rem;
	}

	.traverser-bout {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		margin: 0.25rem 0;
		font-size: 0.95rem;
	}

	.traverser-bout strong {
		padding: 0.1rem 0.7rem;
		border-radius: 999px;
		background: color-mix(in oklab, var(--color-primary) 22%, var(--color-background));
		font-size: 1.15rem;
		font-variant-numeric: tabular-nums;
	}

	.traverser-sortie {
		justify-content: flex-end;
	}

	.traverser-case {
		position: relative;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		min-height: 4rem;
		padding: 0.9rem 0.1rem 0.4rem;
		border: 1px solid var(--color-muted-foreground);
		border-radius: 0.375rem;
		background: var(--color-background);
		color: var(--color-foreground);
		line-height: 1.15;
		text-align: center;
		font-variant-numeric: tabular-nums;
		touch-action: manipulation;
	}

	.traverser-controle {
		border-style: dashed;
		border-width: 1.5px;
		border-radius: 1.1rem;
		padding-top: 1.2rem;
	}

	.traverser-texte {
		font-size: 1.1rem;
		font-weight: 600;
		white-space: nowrap;
	}

	/* « au carré » passe sur deux lignes dans une case étroite */
	.traverser-mots {
		white-space: normal;
	}

	.traverser-avant {
		font-size: 0.75rem;
	}

	.traverser-condition {
		font-size: 0.875rem;
		font-weight: 600;
	}

	.traverser-rang {
		position: absolute;
		top: 0.2rem;
		left: 0.45rem;
		font-size: 0.75rem;
		font-weight: 600;
		color: var(--color-muted-foreground);
	}

	/* 4 colonnes sur un petit téléphone : cases de 55 à 60 px */
	@container (max-width: 20rem) {
		.traverser-quatre {
			gap: 0.25rem;
		}

		.traverser-quatre .traverser-texte {
			font-size: 1rem;
		}

		.traverser-quatre .traverser-avant {
			font-size: 0.6875rem;
		}

		.traverser-quatre .traverser-condition {
			font-size: 0.75rem;
		}
	}

	button.traverser-case {
		cursor: pointer;
	}

	button.traverser-case[aria-disabled='true'] {
		cursor: default;
	}

	button.traverser-case:focus-visible {
		z-index: 1;
		outline: 2px solid var(--color-ring);
		outline-offset: 1px;
	}

	.traverser-touchable {
		box-shadow: inset 0 0 0 2px var(--color-primary);
	}

	.traverser-pris {
		background: color-mix(in oklab, var(--color-primary) 22%, var(--color-background));
	}

	.traverser-juste .traverser-pris {
		background: color-mix(in oklab, var(--color-success) 30%, var(--color-background));
	}

	.traverser-faux .traverser-pris {
		background: color-mix(in oklab, var(--color-destructive) 18%, var(--color-background));
	}

	.traverser-case.traverser-fautive {
		background: color-mix(in oklab, var(--color-destructive) 40%, var(--color-background));
	}

	.traverser-pris .traverser-rang {
		color: var(--color-foreground);
	}

	.traverser-attendu::after {
		content: '';
		position: absolute;
		inset: 2px;
		border: 2px dashed var(--color-success);
		border-radius: inherit;
		pointer-events: none;
	}
</style>
