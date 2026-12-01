<!--
	ChapterCheckTable
	=================

	Le tableau du prof du bloc « Je vérifie que j'ai compris » (chantier
	`bilan-chapitre`, PR 4, phase 0 validée par David le 2026-12-01) : une ligne
	par élève actif, une colonne par série publiée du bloc, dans l'ordre du bloc
	de l'élève. En-tête : la partie (s'il y en a plusieurs), le groupe, puis le
	type en abrégé, le titre de la série en infobulle. Chaque case prend la
	couleur de l'élève (grise / orange / verte) avec « 4/6 » ; la dernière ligne
	compte les élèves au vert.

	Le tableau défile de côté ; la colonne des noms reste fixe.

	@module components/cours/teacher/ChapterCheckTable
-->
<script lang="ts">
	import type { CheckTable, CheckTableColumn, SeriesMastery } from '#lib/types/chapters.ts';
	import { SERIES_TYPE_LABELS, type SeriesType } from '#lib/validation/series-type.ts';

	// Types
	interface Props {
		table: CheckTable;
	}

	type MasteryStatus = 'not-started' | 'started' | 'mastered';

	// Constantes
	const TYPE_SHORT: Record<SeriesType, string> = {
		course: 'C',
		methods: 'M',
		proofs: 'D',
		algorithms: 'Alg',
		applications: 'A',
		problems: 'P',
		review: 'B'
	};
	/** Texte lisible (4,5:1) : les jetons `success` / `warning` sont trop clairs pour du petit texte. */
	const CELL_BY_STATUS: Record<MasteryStatus, string> = {
		'not-started': 'bg-muted/60 text-muted-foreground',
		started: 'bg-warning/25 text-amber-800 dark:text-amber-200',
		mastered: 'bg-success/30 text-green-800 dark:text-green-200'
	};
	const STATUS_LABELS: Record<MasteryStatus, string> = {
		'not-started': 'pas commencée',
		started: 'commencée',
		mastered: 'réussie'
	};

	// Variables
	let { table }: Props = $props();

	const columns = $derived(table.groups.flatMap((g) => g.columns));
	/** Parties consécutives, pour la ligne d'en-tête du dessus (absente sans partie affichée). */
	const parts = $derived.by(() => {
		const result: { key: string; title: string | null; span: number }[] = [];
		for (const group of table.groups) {
			const last = result.at(-1);
			if (last && last.title === group.partTitle) last.span += group.columns.length;
			else result.push({ key: group.key, title: group.partTitle, span: group.columns.length });
		}
		return result;
	});
	const showParts = $derived(parts.some((p) => p.title !== null));

	// Functions
	function cellOf(cells: Record<string, SeriesMastery> | null, id: string): SeriesMastery | null {
		const m = cells?.[id];
		return m && m.total > 0 ? m : null;
	}

	/** Pourquoi une case n'a pas de maîtrise : réponses illisibles, ou série sans modèle lisible. */
	function emptyReason(cells: Record<string, SeriesMastery> | null): string {
		return cells === null ? 'Progression indisponible' : 'Aucun modèle';
	}

	function statusOf(m: SeriesMastery): MasteryStatus {
		if (m.mastered === m.total) return 'mastered';
		return m.started ? 'started' : 'not-started';
	}

	function columnTitle(column: CheckTableColumn): string {
		return column.title ?? SERIES_TYPE_LABELS[column.seriesType];
	}

	function masteredCount(column: CheckTableColumn): number {
		return table.rows.filter((row) => {
			const m = cellOf(row.cells, column.id);
			return m !== null && statusOf(m) === 'mastered';
		}).length;
	}
</script>

{#if table.unavailable}
	<p class="mb-2 text-sm text-muted-foreground">Progression indisponible</p>
{/if}

{#if table.rows.length === 0}
	<p class="rounded-lg border p-4 text-sm text-muted-foreground">Aucun élève dans cette classe.</p>
{:else}
	<div class="overflow-x-auto rounded-lg border">
		<table class="w-full border-collapse text-sm">
			<caption class="sr-only">
				Séries « Je vérifie que j'ai compris » : modèles réussis par élève et par série
			</caption>
			<thead>
				{#if showParts}
					<tr>
						<th class="sticky left-0 z-10 border-r bg-card" aria-hidden="true"></th>
						{#each parts as part (part.key)}
							<th
								colspan={part.span}
								scope="colgroup"
								class="border-b border-l px-2 py-1 text-left text-xs font-semibold"
							>
								{part.title ?? ''}
							</th>
						{/each}
					</tr>
				{/if}
				<tr>
					<th class="sticky left-0 z-10 border-r bg-card" aria-hidden="true"></th>
					{#each table.groups as group (group.key)}
						<th
							colspan={group.columns.length}
							scope="colgroup"
							class="border-b border-l px-2 py-1 text-left text-xs font-medium whitespace-nowrap text-muted-foreground"
						>
							{group.title}
						</th>
					{/each}
				</tr>
				<tr>
					<th
						scope="col"
						class="sticky left-0 z-10 border-r border-b bg-card px-3 py-1 text-left font-medium"
					>
						Élève
					</th>
					{#each columns as column (column.id)}
						<th
							scope="col"
							class="border-b border-l px-1 py-1 text-center text-xs font-semibold"
							title={columnTitle(column)}
						>
							<span aria-hidden="true">{TYPE_SHORT[column.seriesType]}</span>
							<span class="sr-only">{columnTitle(column)}</span>
						</th>
					{/each}
				</tr>
			</thead>
			<tbody>
				{#each table.rows as row (row.studentId)}
					<tr>
						<th
							scope="row"
							class="sticky left-0 z-10 max-w-40 truncate border-b bg-card px-3 py-1 text-left font-normal"
						>
							{row.name}
						</th>
						{#each columns as column (column.id)}
							{@const m = cellOf(row.cells, column.id)}
							<td class="border-b border-l p-0.5 text-center">
								{#if m}
									{@const status = statusOf(m)}
									<span
										class={[
											'block min-w-10 rounded px-1 py-0.5 text-xs whitespace-nowrap tabular-nums',
											CELL_BY_STATUS[status]
										]}
										data-mastery={status}
										title="{row.name} · {columnTitle(column)} : {STATUS_LABELS[status]}"
									>
										{m.mastered}/{m.total}
										<span class="sr-only">modèles réussis, {STATUS_LABELS[status]}</span>
									</span>
								{:else}
									<span class="text-muted-foreground" aria-hidden="true">–</span>
									<span class="sr-only">{emptyReason(row.cells)}</span>
								{/if}
							</td>
						{/each}
					</tr>
				{/each}
			</tbody>
			<tfoot>
				<tr>
					<th
						scope="row"
						class="sticky left-0 z-10 border-r bg-card px-3 py-1 text-left text-xs font-medium text-muted-foreground"
					>
						Au vert
					</th>
					{#each columns as column (column.id)}
						<td
							class="border-l px-1 py-1 text-center text-xs whitespace-nowrap text-muted-foreground tabular-nums"
							data-mastered-count={column.id}
						>
							{#if !table.unavailable}{masteredCount(column)}/{table.rows.length}{/if}
						</td>
					{/each}
				</tr>
			</tfoot>
		</table>
	</div>
{/if}
