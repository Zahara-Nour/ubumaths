<!--
	TodayCard — l'encadré « Aujourd'hui » en tête de « Mon travail »
	================================================================
	Ce qu'il faut faire maintenant (chantier aujourd-hui, règles validées par
	David le 2026-12-15) : travaux en retard puis dus au prochain cours (cartes
	identiques à celles des sections), ligne des révisions sans nombre (D54),
	travail suivant quand rien ne presse, révisions seules pendant les vacances.
	PR 2 : ligne « Automatismes du jour » (1re), aussi pendant les vacances.
	La règle vit dans `#lib/utils/student-today.ts`.
-->

<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Layers, Sun, ChevronRight, AlertTriangle, Zap } from '@lucide/svelte';
	import WorkItemCard from './WorkItemCard.svelte';
	import type { TodayView } from '#lib/utils/student-today.ts';

	interface Props {
		today: TodayView;
	}

	let { today }: Props = $props();

	const isHolidays = $derived(today.mode === 'holidays');
	const hasUrgent = $derived(today.items.length > 0);
	const isEmpty = $derived(
		!hasUrgent && !today.showReview && today.nextUp === null && today.automatismesHref === null
	);
</script>

<Card.Root class="mb-8 border-primary/40" data-testid="today-card">
	<Card.Content class="space-y-3 p-4">
		<h2 class="flex items-center gap-2 text-lg font-semibold">
			<Sun class="h-5 w-5 text-primary" />
			{isHolidays ? 'Pendant les vacances' : "Aujourd'hui"}
		</h2>

		{#if hasUrgent}
			<div class="space-y-2">
				{#each today.items as line (`${line.item.source}:${line.item.itemId}`)}
					{#if line.late}
						<div class="space-y-1 border-l-4 border-destructive pl-2">
							<p class="flex items-center gap-1 text-sm font-medium text-destructive">
								<AlertTriangle class="h-4 w-4" />
								En retard
							</p>
							<WorkItemCard item={line.item} />
						</div>
					{:else}
						<WorkItemCard item={line.item} />
					{/if}
				{/each}
			</div>
			{#if today.hiddenCount > 0}
				<p class="text-sm text-muted-foreground">
					Et {today.hiddenCount}
					{today.hiddenCount > 1 ? 'autres travaux' : 'autre travail'} dans la liste ci-dessous.
				</p>
			{/if}
		{:else if today.nextUp}
			<p class="text-sm text-muted-foreground">Rien d'urgent aujourd'hui. Tu peux t'avancer :</p>
			<WorkItemCard item={today.nextUp} />
		{/if}

		{#if today.showReview}
			<a
				href="/dashboard/revisions"
				class="flex items-center gap-2 rounded-md border p-3 transition-colors hover:bg-accent/50"
			>
				<Layers class="h-4 w-4 text-primary" />
				<span class="font-medium">Réviser quelques cartes</span>
				<ChevronRight class="ml-auto h-4 w-4 text-muted-foreground" />
			</a>
		{/if}

		{#if today.automatismesHref}
			<a
				href={today.automatismesHref}
				data-testid="today-automatismes"
				class="flex items-center gap-2 rounded-md border p-3 transition-colors hover:bg-accent/50"
			>
				<Zap class="h-4 w-4 text-primary" />
				<span class="font-medium">Automatismes du jour</span>
				<ChevronRight class="ml-auto h-4 w-4 text-muted-foreground" />
			</a>
		{/if}

		{#if isEmpty}
			<p class="text-sm text-muted-foreground">Rien à faire pour l'instant.</p>
		{/if}
	</Card.Content>
</Card.Root>
