<!--
	ChapterCheckBlock
	=================

	Le bloc « Je vérifie que j'ai compris », en bas du chapitre (chantier
	`bilan-chapitre`) : les séries typées, rangées par partie puis par groupe,
	le bilan de chaque partie à sa fin et le bilan du chapitre tout au bout.
	Chaque série est une tuile qui la lance dans la forme choisie par le
	professeur ; son titre est en infobulle.

	Les parties arrivent déjà rangées (`server/chapter-check-block`) ; ce
	composant ne fait que les montrer. Une partie sans titre (une seule partie,
	ou les séries sans partie) montre ses groupes directement.

	@module components/cours/ChapterCheckBlock
-->
<script lang="ts">
	import { resolvePath } from '#lib/navigation/resolve-path.ts';
	import type { ChapterSeries, CheckPart } from '#lib/types/chapters.ts';
	import { SERIES_TYPE_LABELS } from '#lib/validation/series-type.ts';
	import { CircleCheckBig } from '@lucide/svelte';

	// Types
	interface Props {
		parts: CheckPart[];
	}

	// Constantes
	const FORM_LABELS: Record<ChapterSeries['form'], string> = {
		flash: 'Flash-cards',
		interactive: 'Contrôle blanc',
		typing: 'Saisie'
	};

	// Variables
	let { parts }: Props = $props();

	/** Avec des titres de partie, les groupes descendent d'un niveau de titre. */
	let hasPartTitles = $derived(parts.some((part) => part.title !== null));

	// Functions
	function typeLabel(series: ChapterSeries): string {
		return series.seriesType ? SERIES_TYPE_LABELS[series.seriesType] : 'Série';
	}

	function details(series: ChapterSeries): string {
		const n = series.questionCount;
		return `${n} question${n > 1 ? 's' : ''} · ${FORM_LABELS[series.form]}`;
	}
</script>

<section
	class="flex flex-col gap-4 rounded-xl border bg-card p-4"
	aria-labelledby="check-block-title"
>
	<h2
		id="check-block-title"
		class="flex items-center gap-2 [font-family:inherit] text-base! leading-normal! font-semibold"
	>
		<CircleCheckBig class="h-5 w-5 text-primary" aria-hidden="true" />
		Je vérifie que j'ai compris
	</h2>

	{#each parts as part (part.key)}
		<div class="flex flex-col gap-3">
			{#if part.title}
				<h3 class="[font-family:inherit] text-sm! leading-normal! font-semibold">{part.title}</h3>
			{/if}
			{#each part.groups as group (group.key)}
				<div class="flex flex-col gap-2">
					<svelte:element
						this={hasPartTitles ? 'h4' : 'h3'}
						class="[font-family:inherit] text-xs! leading-normal! font-semibold tracking-wider text-muted-foreground uppercase"
					>
						{group.title}
					</svelte:element>
					<ul class="grid grid-cols-2 gap-2 sm:grid-cols-3">
						{#each group.series as series (series.id)}
							<li>
								{#if series.launchHref}
									<a
										href={resolvePath(series.launchHref)}
										class="flex h-full flex-col rounded-lg border bg-background px-3 py-2 transition-colors hover:border-primary hover:bg-accent"
										title={series.title ?? undefined}
									>
										<span class="font-medium">{typeLabel(series)}</span>
										<span class="text-xs text-muted-foreground">{details(series)}</span>
									</a>
								{:else}
									<div
										class="flex h-full flex-col rounded-lg border border-dashed px-3 py-2 text-muted-foreground"
									>
										<span class="font-medium">{typeLabel(series)}</span>
										<span class="text-xs">Pas disponible pour l’instant</span>
									</div>
								{/if}
							</li>
						{/each}
					</ul>
				</div>
			{/each}
		</div>
	{/each}
</section>
