<!--
	Le tableau d'un test du khi-deux (chantier lois-post-bac, PR L2e ; phase 0 du
	lot 2 § 4) : pour chaque case, l'effectif observé, l'effectif attendu sous H₀
	et la contribution (O − E)²/E ; la plus grande contribution en gras, un
	astérisque sur un effectif attendu sous 5.

	Adéquation : une colonne par classe, trois lignes. Indépendance : le tableau
	croisé, les trois nombres empilés dans chaque case.
-->
<script lang="ts">
	import type { ChiSquaredTableScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

	// Types
	interface Props {
		table: ChiSquaredTableScene;
	}

	// Variables
	let { table }: Props = $props();

	const captionId = $props.id();

	const ROWS = [
		{ key: 'observed', label: 'Observé' },
		{ key: 'expected', label: 'Attendu sous H₀' },
		{ key: 'contribution', label: 'Contribution (O − E)²/E' }
	] as const;
</script>

<!-- Zone de défilement focalisable, comme les tableaux des dessins statistiques -->
<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
<div class="defilement" role="region" aria-labelledby={captionId} tabindex="0">
	<table class="khi-deux">
		<caption id={captionId}>Observé, attendu et contributions</caption>
		{#if table.layout === 'classes'}
			<thead>
				<tr>
					<td class="coin"><span class="sr-only">Classe</span></td>
					{#each table.columnHeaders as header, j (j)}
						<th scope="col">{header}</th>
					{/each}
				</tr>
			</thead>
			<tbody>
				{#each ROWS as row (row.key)}
					<tr>
						<th scope="row">{row.label}</th>
						{#each table.cells[0] as cell, j (j)}
							<td class:plus-grande={row.key === 'contribution' && cell.largest}
								>{cell[row.key]}{#if row.key === 'contribution' && cell.largest}<span
										class="sr-only"
									>
										(la plus grande)</span
									>{/if}{#if row.key === 'expected' && cell.small}<span
										class="asterisque"
										aria-hidden="true">*</span
									><span class="sr-only"> (inférieur à 5)</span>{/if}</td
							>
						{/each}
					</tr>
				{/each}
			</tbody>
		{:else}
			<thead>
				<tr>
					<td class="coin">{table.corner ?? ''}</td>
					{#each table.columnHeaders as header, j (j)}
						<th scope="col">{header}</th>
					{/each}
				</tr>
			</thead>
			<tbody>
				{#each table.cells as row, i (i)}
					<tr>
						<th scope="row">{table.rowHeaders[i]}</th>
						{#each row as cell, j (j)}
							<td>
								<span class="ligne"><span class="sr-only">observé </span>{cell.observed}</span>
								<span class="ligne attendu"
									><span class="sr-only">attendu </span>({cell.expected}{#if cell.small}<span
											class="asterisque"
											aria-hidden="true">*</span
										><span class="sr-only"> (inférieur à 5)</span>{/if})</span
								>
								<span class="ligne" class:plus-grande={cell.largest}
									><span class="sr-only"
										>contribution
									</span>{cell.contribution}{#if cell.largest}<span class="sr-only">
											(la plus grande)</span
										>{/if}</span
								>
							</td>
						{/each}
					</tr>
				{/each}
			</tbody>
		{/if}
	</table>
</div>
{#if table.legend !== null}
	<p class="note">{table.legend}</p>
{/if}
{#if table.note !== null}
	<p class="note">{table.note}</p>
{/if}

<style>
	.defilement {
		overflow-x: auto;
		margin-bottom: 0.5rem;
	}

	.defilement:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 2px;
	}

	.khi-deux {
		margin: 0 auto;
		border-collapse: collapse;
		font-size: 0.875rem;
	}

	caption {
		font-weight: 600;
		margin-bottom: 0.25rem;
		/* Un tableau 2 × 2 est plus étroit que son titre : sur une ligne */
		white-space: nowrap;
	}

	th,
	td {
		border: 1px solid var(--color-foreground);
		padding: 0.3rem 0.6rem;
		text-align: center;
		font-variant-numeric: tabular-nums;
	}

	th[scope='row'] {
		text-align: left;
		font-weight: 500;
	}

	.coin {
		font-style: italic;
	}

	.ligne {
		display: block;
	}

	.attendu {
		color: var(--color-muted-foreground);
	}

	.plus-grande {
		font-weight: 700;
	}

	.asterisque {
		margin-left: 0.1em;
	}

	.note {
		margin: 0 0 0.5rem;
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
		text-align: center;
	}
</style>
