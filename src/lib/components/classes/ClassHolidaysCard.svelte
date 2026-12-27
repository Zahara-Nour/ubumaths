<!--
  Carte « Vacances » d'une classe de cours particuliers
  =====================================================

  Trois réglages : une académie (dates officielles, reprises chaque année), à la main, ou aucune.
  Chaque période se corrige pour cette classe. Les cours hebdomadaires qui tombent dedans sautent.
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		ACADEMIES,
		formatHolidayRange,
		type ClassHoliday,
		type ClassHolidaySettings
	} from '#lib/utils/class-holidays.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		classId: string;
		/** `null` : lecture en échec. */
		settings: ClassHolidaySettings | null;
	}

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const MODE_ITEMS = [
		{ value: 'none', label: 'Aucune' },
		{ value: 'academy', label: 'Celles d’une académie' },
		{ value: 'manual', label: 'Écrites à la main' }
	];

	const ACADEMY_ITEMS = ACADEMIES.map((name) => ({ value: name, label: name }));

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { classId, settings }: Props = $props();

	const uid = $props.id();

	let busy = $state(false);

	let modeOpen = $state(false);
	let mode = $state<string>('none');
	let academy = $state('');

	let periodOpen = $state(false);
	let target = $state<ClassHoliday | null>(null);
	let name = $state('');
	let startDate = $state('');
	let endDate = $state('');

	const summary = $derived(
		settings?.mode === 'academy'
			? `Académie : ${settings.academy}. Dates officielles, reprises chaque année.`
			: settings?.mode === 'manual'
				? 'Écrites à la main.'
				: 'Aucune : les cours ont lieu toute l’année.'
	);
	const replaces = $derived(mode !== 'manual' && (settings?.holidays.length ?? 0) > 0);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	function openMode() {
		mode = settings?.mode ?? 'none';
		academy = settings?.academy ?? '';
		modeOpen = true;
	}

	function openPeriod(holiday: ClassHoliday | null) {
		target = holiday;
		name = holiday?.name ?? '';
		startDate = holiday?.start_date ?? '';
		endDate = holiday?.end_date ?? '';
		periodOpen = true;
	}

	/** Poste une action ; `false` : refusée, le message est déjà affiché. */
	async function run(
		action: string,
		fields: Record<string, string>,
		success: string
	): Promise<boolean> {
		if (busy) return false;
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
			toaster.success(success);
			return true;
		} finally {
			busy = false;
		}
	}

	async function submitMode(event: SubmitEvent) {
		event.preventDefault();
		const fields = { classId, mode, academy: mode === 'academy' ? academy : '' };
		if (await run('?/setHolidayMode', fields, 'Vacances réglées')) modeOpen = false;
	}

	async function submitPeriod(event: SubmitEvent) {
		event.preventDefault();
		const fields = { classId, holidayId: target?.id ?? '', name, startDate, endDate };
		if (await run('?/saveHoliday', fields, 'Vacances enregistrées')) periodOpen = false;
	}
</script>

<Card.Root>
	<Card.Header>
		<div class="flex flex-wrap items-start justify-between gap-3">
			<div class="space-y-1.5">
				<Card.Title>Vacances</Card.Title>
				{#if settings}<Card.Description>{summary}</Card.Description>{/if}
			</div>
			<div class="flex flex-wrap gap-2">
				{#if settings && settings.mode !== 'none'}
					<Button variant="outline" disabled={busy} onclick={() => openPeriod(null)}>
						Ajouter des vacances
					</Button>
				{/if}
				<Button variant="outline" disabled={busy || !settings} onclick={openMode}>
					Régler les vacances
				</Button>
			</div>
		</div>
	</Card.Header>
	{#if !settings}
		<Card.Content>
			<p class="text-sm text-destructive">
				Les vacances n’ont pas pu être lues. Rechargez la page pour réessayer.
			</p>
		</Card.Content>
	{:else if settings.holidays.length > 0}
		<Card.Content>
			<ul class="divide-y divide-border">
				{#each settings.holidays as holiday (holiday.id)}
					<li class="flex flex-wrap items-center justify-between gap-2 py-3">
						<div class="min-w-0">
							<p class="font-medium text-foreground">{holiday.name}</p>
							<p class="text-sm text-muted-foreground">{formatHolidayRange(holiday)}</p>
						</div>
						<div class="flex gap-1">
							<Button
								size="sm"
								variant="outline"
								disabled={busy}
								onclick={() => openPeriod(holiday)}>Modifier</Button
							>
							<Button
								size="sm"
								variant="ghost"
								disabled={busy}
								onclick={() =>
									run('?/deleteHoliday', { holidayId: holiday.id }, 'Vacances effacées')}
								>Effacer</Button
							>
						</div>
					</li>
				{/each}
			</ul>
		</Card.Content>
	{:else if settings.mode !== 'none'}
		<Card.Content>
			<p class="py-4 text-center text-muted-foreground">Aucunes vacances à venir.</p>
		</Card.Content>
	{/if}
</Card.Root>

<Dialog.Root bind:open={modeOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Régler les vacances</Dialog.Title>
			<Dialog.Description>
				Les cours « chaque semaine » sautent pendant les vacances. Un cours ajouté une seule fois a
				toujours lieu.
			</Dialog.Description>
		</Dialog.Header>
		<form class="space-y-4" onsubmit={submitMode}>
			<div class="space-y-2">
				<Label>Quelles vacances ?</Label>
				<MySelect
					type="single"
					bind:value={mode}
					items={MODE_ITEMS}
					triggerAriaLabel="Quelles vacances"
					class="w-full"
				/>
			</div>
			{#if mode === 'academy'}
				<div class="space-y-2">
					<Label>Académie</Label>
					<MySelect
						type="single"
						bind:value={academy}
						items={ACADEMY_ITEMS}
						placeholder="Choisir une académie"
						triggerAriaLabel="Académie"
						class="w-full"
					/>
				</div>
			{/if}
			{#if replaces}
				<p class="text-sm text-muted-foreground">
					{mode === 'none'
						? 'Les vacances à venir de la liste seront effacées.'
						: 'Les vacances à venir de la liste seront remplacées, y compris celles que vous avez corrigées.'}
				</p>
			{/if}
			<Dialog.Footer>
				<Button variant="outline" onclick={() => (modeOpen = false)}>Fermer</Button>
				<Button type="submit" disabled={busy || (mode === 'academy' && !academy)}>
					Enregistrer
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<Dialog.Root bind:open={periodOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>{target ? 'Modifier les vacances' : 'Ajouter des vacances'}</Dialog.Title>
			<Dialog.Description>Le premier et le dernier jour sans cours.</Dialog.Description>
		</Dialog.Header>
		<form class="space-y-4" onsubmit={submitPeriod}>
			<div class="space-y-2">
				<Label for="{uid}-name">Nom</Label>
				<Input id="{uid}-name" required maxlength={80} bind:value={name} />
			</div>
			<div class="grid gap-4 sm:grid-cols-2">
				<div class="space-y-2">
					<Label for="{uid}-start">Du</Label>
					<Input id="{uid}-start" type="date" required bind:value={startDate} />
				</div>
				<div class="space-y-2">
					<Label for="{uid}-end">Au</Label>
					<Input id="{uid}-end" type="date" min={startDate} required bind:value={endDate} />
				</div>
			</div>
			<Dialog.Footer>
				<Button variant="outline" onclick={() => (periodOpen = false)}>Fermer</Button>
				<Button type="submit" disabled={busy}>Enregistrer</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>
