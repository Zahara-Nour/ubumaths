<!--
  Carte « Heures prises dans votre agenda » d'une classe de cours particuliers
  ===========================================================================

  Le professeur colle le lien « Calendrier public » d'un agenda iCloud. Le lien est un secret : une
  fois ajouté, il n'est plus affiché, seulement le nom choisi. Les mêmes agendas pour toutes ses
  classes.
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { refreshPageData, submitAction } from '#lib/utils/form-action.ts';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		/** `null` : lecture en échec. */
		calendars: { id: string; name: string; created_at: string }[] | null;
	}

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const MAX_CALENDARS = 5;

	const DAY = new Intl.DateTimeFormat('fr-FR', {
		timeZone: 'Europe/Paris',
		day: 'numeric',
		month: 'long',
		year: 'numeric'
	});

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { calendars }: Props = $props();

	const uid = $props.id();

	let name = $state('');
	let link = $state('');
	let busy = $state(false);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	async function run(action: string, fields: Record<string, string>): Promise<boolean> {
		const body = new FormData();
		for (const [key, value] of Object.entries(fields)) body.append(key, value);
		busy = true;
		try {
			const outcome = await submitAction(action, body);
			if (!outcome.ok) {
				toaster.error(outcome.message);
				return false;
			}
			await refreshPageData();
			return true;
		} finally {
			busy = false;
		}
	}

	async function add(event: SubmitEvent) {
		event.preventDefault();
		if (busy || !(await run('?/addBusyCalendar', { name, link }))) return;
		name = '';
		link = '';
		toaster.success('Agenda ajouté');
	}

	async function remove(calendarId: string) {
		if (busy) return;
		if (await run('?/removeBusyCalendar', { calendarId })) toaster.success('Agenda retiré');
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title>Heures prises dans votre agenda</Card.Title>
		<Card.Description>
			En ajoutant un cours, vous voyez les heures déjà prises ce jour-là, sans le titre des
			rendez-vous. Vous seul les voyez.
		</Card.Description>
	</Card.Header>
	<Card.Content class="space-y-4">
		{#if calendars === null}
			<p class="text-sm text-destructive">
				Vos agendas n’ont pas pu être lus. Rechargez la page pour réessayer.
			</p>
		{:else}
			{#if calendars.length > 0}
				<ul class="divide-y divide-border">
					{#each calendars as calendar (calendar.id)}
						<li class="flex flex-wrap items-center justify-between gap-2 py-2">
							<div class="min-w-0">
								<p class="font-medium break-words text-foreground">{calendar.name}</p>
								<p class="text-sm text-muted-foreground">
									Ajouté le {DAY.format(new Date(calendar.created_at))}
								</p>
							</div>
							<Button
								size="sm"
								variant="outline"
								disabled={busy}
								aria-label={`Retirer l’agenda ${calendar.name}`}
								onclick={() => remove(calendar.id)}>Retirer</Button
							>
						</li>
					{/each}
				</ul>
			{/if}
			{#if calendars.length < MAX_CALENDARS}
				<form class="space-y-4" onsubmit={add}>
					<div class="grid gap-4 sm:grid-cols-3">
						<div class="space-y-2">
							<Label for="{uid}-name">Nom</Label>
							<Input
								id="{uid}-name"
								required
								maxlength={40}
								placeholder="Perso"
								bind:value={name}
							/>
						</div>
						<div class="space-y-2 sm:col-span-2">
							<Label for="{uid}-link">Lien « Calendrier public »</Label>
							<!-- `data-secret` : masqué sur l’image d’un signalement -->
							<Input
								id="{uid}-link"
								required
								maxlength={600}
								autocomplete="off"
								placeholder="webcal://…"
								data-secret
								bind:value={link}
							/>
						</div>
					</div>
					<Button type="submit" disabled={busy}>Ajouter cet agenda</Button>
				</form>
				<p class="text-sm text-muted-foreground">
					Dans Calendrier, sur iPhone : Calendriers, puis le « i » d’un calendrier iCloud, puis
					Calendrier public et Partager le lien. Quiconque a ce lien peut lire tout le calendrier,
					titres compris. Il ne sera plus affiché ici ; pour le couper, décochez « Calendrier public
					».
				</p>
			{/if}
		{/if}
	</Card.Content>
</Card.Root>
