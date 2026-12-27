<!--
  Carte « Prochains cours » de l'élève et du parent (cours particuliers)
  =====================================================================

  La même sur le tableau de bord de l'élève et dans le carnet de liaison : date, heures, « Annulé »
  ou « Déplacé », vacances. L'heure de chez l'élève d'abord, puis celle de Paris si elle diffère.
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		agendaItems,
		lessonLine,
		timeZoneLabel,
		type LessonAgenda
	} from '#lib/utils/lesson-agenda.ts';
	import { CalendarClock } from '@lucide/svelte';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		/** `null` : lecture en échec. */
		agenda: LessonAgenda | null;
		/** Nom de la classe, quand l'élève en a plusieurs. */
		className?: string;
	}

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const SHORT_LIST = 5;

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { agenda, className }: Props = $props();

	let showAll = $state(false);

	const items = $derived(agenda ? agendaItems(agenda) : []);
	const visible = $derived(showAll ? items : items.slice(0, SHORT_LIST));

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	function capitalize(text: string): string {
		return text.charAt(0).toUpperCase() + text.slice(1);
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="flex items-center gap-2 text-lg">
			<CalendarClock class="size-5 text-muted-foreground" aria-hidden="true" />
			{className ? `Prochains cours : ${className}` : 'Prochains cours'}
		</Card.Title>
		{#if agenda}
			<Card.Description>Heure locale : {timeZoneLabel(agenda.time_zone)}</Card.Description>
		{/if}
	</Card.Header>
	<Card.Content>
		{#if !agenda}
			<p class="text-sm text-muted-foreground">
				Les cours n’ont pas pu être lus. Rechargez la page pour réessayer.
			</p>
		{:else}
			{#if agenda.lessons.length === 0}
				<p class="text-sm text-muted-foreground">Aucun cours prévu.</p>
			{/if}
			{#if items.length > 0}
				<ul class="divide-y divide-border">
					{#each visible as item, i (i)}
						<li class="py-2 text-sm">
							{#if item.kind === 'holiday'}
								<span class="text-muted-foreground">{item.text}</span>
							{:else}
								{const line = $derived(lessonLine(item.lesson, agenda.time_zone))}
								{const cancelled = $derived(item.lesson.status === 'cancelled')}
								<span class={cancelled ? 'text-muted-foreground line-through' : ''}>
									<span class="font-medium">{capitalize(line.day)}, {line.times}</span>
									{#if line.paris}
										<span class="text-muted-foreground">({line.paris} à Paris)</span>
									{/if}
								</span>
								{#if cancelled}
									<Badge variant="destructive" class="ml-1">Annulé</Badge>
								{:else if item.lesson.moved}
									<Badge variant="secondary" class="ml-1">Déplacé</Badge>
								{/if}
							{/if}
						</li>
					{/each}
				</ul>
			{/if}
			{#if items.length > SHORT_LIST}
				<Button variant="ghost" size="sm" class="mt-2" onclick={() => (showAll = !showAll)}>
					{showAll ? 'Montrer moins' : 'Tout voir'}
				</Button>
			{/if}
		{/if}
	</Card.Content>
</Card.Root>
