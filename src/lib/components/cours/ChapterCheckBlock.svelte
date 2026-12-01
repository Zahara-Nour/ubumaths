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

	Maîtrise (PR 3, `server/series-mastery`) : carte grise (pas commencée),
	orange (commencée) ou verte (tous les modèles réussis), un rond par modèle,
	les pleins d'abord, « 4 / 6 » ; une barre au-delà de 10 modèles.
	`mastery` absent = pas de maîtrise à montrer ; `'unavailable'` = réponses
	illisibles, « Progression indisponible ».

	@module components/cours/ChapterCheckBlock
-->
<script lang="ts">
	import { resolvePath } from '#lib/navigation/resolve-path.ts';
	import type { ChapterSeries, CheckPart, SeriesMastery } from '#lib/types/chapters.ts';
	import { SERIES_TYPE_LABELS } from '#lib/validation/series-type.ts';
	import { CircleCheckBig } from '@lucide/svelte';

	// Types
	interface Props {
		parts: CheckPart[];
		/** Par rattachement (`ChapterSeries.id`) ; absent = pas de maîtrise à montrer. */
		mastery?: Record<string, SeriesMastery> | 'unavailable';
	}

	type MasteryStatus = 'not-started' | 'started' | 'mastered';

	// Constantes
	const FORM_LABELS: Record<ChapterSeries['form'], string> = {
		flash: 'Flash-cards',
		interactive: 'Contrôle blanc',
		typing: 'Saisie'
	};
	/**
	 * Au-delà, une barre remplace les ronds (M4). Phase 0 : 12, baissé à 10 après
	 * essai à l'écran (12 ronds débordent d'une carte sur iPhone SE).
	 */
	const MAX_DOTS = 10;
	const CARD_BY_STATUS: Record<MasteryStatus, string> = {
		'not-started': '',
		started: 'border-warning',
		mastered: 'border-success bg-success/10'
	};

	// Variables
	let { parts, mastery }: Props = $props();

	// Functions
	function typeLabel(series: ChapterSeries): string {
		return series.seriesType ? SERIES_TYPE_LABELS[series.seriesType] : 'Série';
	}

	function masteryOf(series: ChapterSeries): SeriesMastery | null {
		if (!mastery || mastery === 'unavailable') return null;
		const m = mastery[series.id];
		return m && m.total > 0 ? m : null;
	}

	function statusOf(m: SeriesMastery): MasteryStatus {
		if (m.mastered === m.total) return 'mastered';
		return m.started ? 'started' : 'not-started';
	}

	function details(series: ChapterSeries): string {
		const n = series.questionCount;
		return `${n} question${n > 1 ? 's' : ''} · ${FORM_LABELS[series.form]}`;
	}
</script>

{#snippet progress(m: SeriesMastery)}
	{@const status = statusOf(m)}
	<span
		class={[
			'mt-1 flex flex-wrap items-center gap-x-2 gap-y-0.5 text-xs',
			// Texte lisible (4,5:1) : les jetons `success` / `warning` sont trop clairs pour du petit texte
			status === 'mastered'
				? 'text-green-700 dark:text-green-300'
				: status === 'started'
					? 'text-amber-700 dark:text-amber-300'
					: 'text-muted-foreground'
		]}
	>
		{#if m.total > MAX_DOTS}
			<span
				class="h-1.5 min-w-12 flex-1 overflow-hidden rounded-full bg-muted"
				role="progressbar"
				aria-valuemin={0}
				aria-valuemax={m.total}
				aria-valuenow={m.mastered}
				aria-label="Modèles réussis"
			>
				<span class="block h-full bg-current" style:width="{(100 * m.mastered) / m.total}%"></span>
			</span>
		{:else}
			<span class="flex gap-0.5" aria-hidden="true">
				{#each { length: m.total }, i (i)}
					<span
						data-dot={i < m.mastered ? 'full' : 'empty'}
						class={['size-2 rounded-full border border-current', i < m.mastered && 'bg-current']}
					></span>
				{/each}
			</span>
		{/if}
		<span class="whitespace-nowrap tabular-nums">{m.mastered} / {m.total}</span>
		<span class="sr-only">modèles réussis</span>
	</span>
{/snippet}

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
	{#if mastery === 'unavailable'}
		<p class="-mt-2 text-sm text-muted-foreground">Progression indisponible</p>
	{/if}

	{#each parts as part (part.key)}
		<div class="flex flex-col gap-3">
			{#if part.title}
				<h3 class="[font-family:inherit] text-sm! leading-normal! font-semibold">{part.title}</h3>
			{/if}
			{#each part.groups as group (group.key)}
				<div class="flex flex-col gap-2">
					<svelte:element
						this={part.title ? 'h4' : 'h3'}
						class="[font-family:inherit] text-xs! leading-normal! font-semibold tracking-wider text-muted-foreground uppercase"
					>
						{group.title}
					</svelte:element>
					<ul class="grid grid-cols-2 gap-2 sm:grid-cols-3">
						{#each group.series as series (series.id)}
							<li>
								{#if series.launchHref}
									{@const m = masteryOf(series)}
									<a
										href={resolvePath(series.launchHref)}
										class={[
											'flex h-full flex-col rounded-lg border bg-background px-3 py-2 transition-colors hover:border-primary hover:bg-accent',
											m && CARD_BY_STATUS[statusOf(m)]
										]}
										title={series.title ?? undefined}
										data-mastery={m ? statusOf(m) : undefined}
									>
										<span class="font-medium">{typeLabel(series)}</span>
										<span class="text-xs text-muted-foreground">{details(series)}</span>
										{#if m}
											{@render progress(m)}
										{/if}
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
