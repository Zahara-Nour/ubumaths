<!--
	SignTableAnswer — tableau de signes à compléter dans le résultat attendu
	========================================================================

	Copie corrigée, verso de la carte flash, bonne réponse affichée (chantier
	`docs/archive/wip/tableau-signes-progress.md`, PR 4) : le tableau lui-même, chaque
	cellule cachée remplie (phase 0, point 5) —
	- juste : la réponse de l'élève, en vert ;
	- forme à améliorer : sa réponse en ambre, la bonne dessous ;
	- fausse : sa réponse barrée en rouge, la bonne dessous en vert ;
	- vide : la bonne réponse en vert, cadre en pointillés ;
	- sans réponse (R9) : la bonne réponse en vert.

	Les réponses attendues viennent des cases (`cells`), jamais du bloc : en
	évaluation notée, l'énoncé est masqué (`??1`, `?` seul). Le statut n'est jamais
	porté par la couleur seule : chaque cellule a son libellé en toutes lettres.

	SÉCURITÉ : la réponse de l'élève arrive neutralisée (`simple-correction`) ; un
	jeton inconnu est rendu en nœud texte, jamais en markdown.

	@module components/questions/SignTableAnswer
-->
<script lang="ts">
	import VariationTable from '#lib/components/markdown/nodes/VariationTable.svelte';
	import { parseVariationTableContent } from '#lib/ubumark/parser/variation-table-parser.ts';
	import type { HiddenCell, HiddenCellKind } from '#lib/ubumark/types/variation-table.ts';
	import type { ExpectedSignCell } from '#lib/questions/simple-correction.ts';
	import { EXPECTED_STATUS_LABEL } from '#lib/questions/simple-correction-markdown.ts';

	interface Props {
		/** Texte du bloc ```variation, sans `case:` */
		source: string;
		/** Première case du tableau : la cellule `k` est la case `first + k` */
		first: number;
		/** Cellules cachées, dans l'ordre de lecture du tableau */
		cells: readonly ExpectedSignCell[];
	}

	let { source, first, cells }: Props = $props();

	const node = $derived(parseVariationTableContent(source.split('\n')).node);

	/** Ce que l'écran montre d'un signe ou d'une marque (Map : une réponse forgée
	 *  `constructor` ne trouve rien) */
	const TOKEN_TEXT = new Map([
		['+', '+'],
		['-', '−'],
		['z', '0'],
		['||', '‖'],
		['rien', 'rien'],
		['↗', '↗'],
		['↘', '↘']
	]);

	/** Ce qu'un lecteur d'écran entend d'un signe ou d'une marque */
	const TOKEN_SPOKEN = new Map([
		['+', 'plus'],
		['-', 'moins'],
		['z', 'zéro'],
		['||', 'double barre'],
		['rien', 'rien'],
		['↗', 'croissante'],
		['↘', 'décroissante']
	]);

	/** Une valeur de x lue à voix haute : `\frac{3}{2}` → « 3 sur 2 », sans commande LaTeX */
	function spokenLatex(latex: string): string {
		return latex
			.replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1 sur $2')
			.replace(/\\sqrt\{([^{}]*)\}/g, 'racine de $1')
			.replace(/\\[a-zA-Z]+/g, ' ')
			.replace(/[{}]/g, '')
			.replace(/\s+/g, ' ')
			.trim();
	}

	function spoken(kind: HiddenCellKind, value: string): string {
		return kind === 'valeur' ? spokenLatex(value) : (TOKEN_SPOKEN.get(value) ?? value);
	}

	/** Cellule de la case `first + k` (jamais par rang dans la liste : un trou la décalerait) */
	const cellAt = (k: number) => cells.find((c) => c.index === first + k);

	/** Libellé d'une cellule : sa case, sa réponse, son statut, la bonne réponse si besoin */
	function cellLabel(cell: ExpectedSignCell): string {
		const parts = [`Case ${cell.index + 1}`];
		if (cell.student !== null) parts.push(`ta réponse : ${spoken(cell.cellule, cell.student)}`);
		parts.push(EXPECTED_STATUS_LABEL[cell.status]);
		if (cell.status !== 'correct') parts.push(`attendu : ${spoken(cell.cellule, cell.expected)}`);
		return parts.join(', ');
	}

	/** Bonne réponse montrée sous celle de l'élève (fausse, forme, vide) */
	const showsExpected = (cell: ExpectedSignCell) =>
		cell.status === 'incorrect' || cell.status === 'unoptimal' || cell.student === null;
</script>

{#snippet value(kind: HiddenCellKind, text: string)}
	{#if kind === 'valeur'}
		<math-span>{text}</math-span>
	{:else if TOKEN_TEXT.has(text)}
		<span class="token" class:token-rien={text === 'rien'}>{TOKEN_TEXT.get(text)}</span>
	{:else}
		<span class="token">{text}</span>
	{/if}
{/snippet}

{#if node}
	<div class="sign-table-answer" data-sign-table-answer>
		<VariationTable {node}>
			{#snippet cell(hidden: HiddenCell)}
				{@const answer = cellAt(hidden.index)}
				{#if answer}
					<span class="answer-cell" data-sign-cell={answer.index} data-status={answer.status}>
						<span class="sr-only">{cellLabel(answer)}</span>
						{#if answer.student !== null}
							<span
								class="student"
								class:tone-correct={answer.status === 'correct'}
								class:tone-unoptimal={answer.status === 'unoptimal'}
								class:tone-incorrect={answer.status === 'incorrect'}
								data-student
								aria-hidden="true"
							>
								{@render value(answer.cellule, answer.student)}
							</span>
						{/if}
						{#if showsExpected(answer)}
							<span
								class="expected tone-solution"
								class:was-empty={answer.status === 'empty'}
								data-expected
								aria-hidden="true"
							>
								{@render value(answer.cellule, answer.expected)}
							</span>
						{/if}
					</span>
				{/if}
			{/snippet}
		</VariationTable>
	</div>
{:else}
	<!-- Tableau illisible (instance inattendue) : les cellules en liste, jamais rien (R10) -->
	<ul class="space-y-1" data-sign-table-fallback>
		{#each cells as answer (answer.index)}
			<li>{cellLabel(answer)}</li>
		{/each}
	</ul>
{/if}

<style>
	.answer-cell {
		display: inline-flex;
		flex-direction: column;
		align-items: center;
		gap: 0.1rem;
		line-height: 1.1;
	}

	.student,
	.expected {
		display: inline-flex;
		align-items: center;
		justify-content: center;
		min-width: 1.4em;
		padding: 0 0.15em;
		border-radius: 4px;
	}

	.expected {
		border: 1.5px solid currentColor;
	}

	.expected.was-empty {
		border-style: dashed;
	}

	.tone-incorrect {
		text-decoration: line-through;
	}

	.token {
		font-weight: 600;
	}

	.token-rien {
		font-size: 0.75em;
		font-style: italic;
		font-weight: 400;
	}

	/* Couleurs posées par SimpleCorrectionView ; repli sur les tokens hors de lui */
	.tone-correct,
	.tone-solution {
		color: var(--expected-correct, var(--color-green-700, #15803d));
	}

	.tone-incorrect {
		color: var(--expected-incorrect, var(--color-red-700, #b91c1c));
	}

	.tone-unoptimal {
		color: var(--expected-unoptimal, var(--color-amber-700, #b45309));
	}
</style>
