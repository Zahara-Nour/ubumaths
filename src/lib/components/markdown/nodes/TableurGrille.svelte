<!--
	TableurGrille.svelte
	====================

	Dessin d'une feuille de tableur (bloc ```tableur) : lettres des colonnes en haut, numéros
	des lignes à gauche, cellules bordées. Une cellule `?` est encadrée d'un trait épais : un
	champ texte d'une ligne (question), ou un texte (formule de la solution, de l'élève au
	corrigé, ou rien). Vert ou rouge après la validation.

	Dessin seul : l'état (valeurs, verdicts) vient de `Tableur.svelte` ou de `TableurCorrige.svelte`.

	@module components/markdown/nodes/TableurGrille
-->
<script lang="ts" module>
	/** Une cellule `?` : son texte, champ ou non, et son verdict */
	export interface CaseTableur {
		/** La formule montrée ou tapée ('' : rien) */
		texte: string;
		/** Un champ où l'élève tape (question) */
		champ: boolean;
		/** true juste, false faux, null pas jugé */
		verdict: boolean | null;
	}
</script>

<script lang="ts">
	import type { TableurSpec } from '#lib/ubumark/types/tableur.ts';
	import { TABLEUR_FORMULE_MAX } from '#lib/ubumark/utils/tableur-answer.ts';

	interface Props {
		spec: TableurSpec;
		/** Les cellules `?`, dans l'ordre de `spec.cases` */
		cases: CaseTableur[];
		/** Champs non modifiables (validé, verrouillé) */
		verrouille?: boolean;
		oninput?: (rang: number, valeur: string, champ: HTMLInputElement) => void;
		onfocus?: (rang: number, champ: HTMLInputElement) => void;
		label: string;
	}

	let { spec, cases, verrouille = false, oninput, onfocus, label }: Props = $props();

	const rangDe = (adresse: string) => spec.cases.indexOf(adresse);
</script>

<div class="tableur-defile" data-tableur-grille>
	<table class="tableur" aria-label={label}>
		<thead>
			<tr>
				<th class="tableur-coin" scope="col"><span class="sr-only">Lignes</span></th>
				{#each spec.colonnes as colonne (colonne)}
					<th class="tableur-entete" scope="col">{colonne}</th>
				{/each}
			</tr>
		</thead>
		<tbody>
			{#each spec.lignes as ligne (ligne)}
				<tr>
					<th class="tableur-entete" scope="row">{ligne}</th>
					{#each spec.colonnes as colonne (colonne)}
						{@const adresse = `${colonne}${ligne}`}
						{@const rang = rangDe(adresse)}
						{#if rang >= 0}
							{@const c = cases[rang]}
							<td
								class="tableur-case"
								data-tableur-case={adresse}
								data-etat={c?.verdict === true
									? 'juste'
									: c?.verdict === false
										? 'faux'
										: undefined}
							>
								{#if c?.champ}
									<input
										type="text"
										class="tableur-champ"
										value={c.texte}
										disabled={verrouille}
										maxlength={TABLEUR_FORMULE_MAX}
										autocomplete="off"
										autocapitalize="off"
										spellcheck="false"
										enterkeyhint="done"
										aria-label="Formule de la cellule {adresse}"
										data-tableur-focus={rang === 0 ? '' : undefined}
										oninput={(e) => oninput?.(rang, e.currentTarget.value, e.currentTarget)}
										onfocus={(e) => onfocus?.(rang, e.currentTarget)}
									/>
								{:else}
									<span class="tableur-formule">{c?.texte ?? ''}</span>
								{/if}
							</td>
						{:else}
							<td class="tableur-cellule" data-tableur-cellule={adresse}>
								{spec.cellules[adresse] ?? ''}
							</td>
						{/if}
					{/each}
				</tr>
			{/each}
		</tbody>
	</table>
</div>

<style>
	/* Une feuille large défile dans son cadre, jamais la page */
	.tableur-defile {
		max-width: 100%;
		overflow-x: auto;
		margin-inline: auto;
		width: max-content;
	}

	.tableur {
		border-collapse: collapse;
		font-size: 0.95rem;
		font-variant-numeric: tabular-nums;
	}

	.tableur th,
	.tableur td {
		border: 1px solid var(--color-border);
		padding: 0.3rem 0.5rem;
		text-align: center;
		white-space: nowrap;
	}

	.tableur-entete,
	.tableur-coin {
		background: var(--color-muted);
		color: var(--color-muted-foreground);
		font-weight: 500;
		font-size: 0.85rem;
	}

	.tableur-cellule {
		min-width: 3rem;
		background: var(--color-background);
		color: var(--color-foreground);
	}

	.tableur-case {
		min-width: 5.5rem;
		background: var(--color-background);
		outline: 2px solid var(--color-foreground);
		outline-offset: -2px;
	}

	.tableur-case[data-etat='juste'] {
		outline-color: var(--color-success);
	}

	.tableur-case[data-etat='faux'] {
		outline-color: var(--color-destructive);
	}

	.tableur-champ {
		width: 100%;
		min-width: 4.5rem;
		border: none;
		background: transparent;
		color: var(--color-foreground);
		/* 16 px au moins : Safari iPhone ne zoome pas sur le champ */
		font-size: 1rem;
		font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
		text-align: left;
	}

	.tableur-champ:focus {
		outline: none;
	}

	.tableur-formule {
		font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
	}
</style>
