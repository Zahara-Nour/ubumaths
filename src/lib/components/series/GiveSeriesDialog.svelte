<!--
	GiveSeriesDialog — « Donner » une série à des élèves choisis (chantier `donner-serie`)

	Le prof coche des élèves, rangés par classe, avec une échéance et une consigne facultatives. La
	série arrive dans leur « Mon travail ». La même fenêtre montre qui l'a déjà, son résultat
	(premier et meilleur passage, modèles ratés), et permet de la retirer.

	Props :
	- open : fenêtre ouverte (bindable)
	- series : la série à donner ; `null` tant qu'aucune n'est choisie
-->

<script lang="ts">
	import { Loader2, Send } from '@lucide/svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type {
		SeriesAssignmentsOverview,
		SeriesAssignmentView,
		SeriesRunResult
	} from '#lib/types/series-assignment.ts';
	import { readApiErrorMessage } from '#lib/utils/errors.ts';
	import { parisDate } from '#lib/utils/student-today.ts';

	interface Props {
		open: boolean;
		series: { id: string; title: string } | null;
	}

	let { open = $bindable(false), series }: Props = $props();

	const NOTE_MAX = 500;

	let overview = $state<SeriesAssignmentsOverview | null>(null);
	let loadError = $state<string | null>(null);
	let selected = $state<string[]>([]);
	let dueDate = $state('');
	let note = $state('');
	let submitting = $state(false);
	let submitError = $state<string | null>(null);
	/** Série donnée dont le retrait attend sa confirmation */
	let confirmingId = $state<string | null>(null);
	let withdrawingId = $state<string | null>(null);
	/** Une réponse arrivée après un changement de série est ignorée */
	let request = 0;

	const alreadyGiven = $derived(new Set(overview?.assignments.map((a) => a.studentId)));
	const today = parisDate(new Date());

	// Ouverture : lit les élèves et les résultats de la série choisie
	$effect(() => {
		if (open && series) void load(series.id, true);
	});

	async function load(seriesId: string, reset: boolean) {
		const current = ++request;
		if (reset) {
			overview = null;
			selected = [];
			dueDate = '';
			note = '';
			submitError = null;
			confirmingId = null;
		}
		loadError = null;
		try {
			const response = await fetch(`/api/series/${seriesId}/dons`);
			if (!response.ok) throw new Error(await readApiErrorMessage(response));
			const body: SeriesAssignmentsOverview = await response.json();
			if (current === request) overview = body;
		} catch (e) {
			if (current === request) {
				loadError = e instanceof Error ? e.message : 'Les élèves n’ont pas pu être lus.';
			}
		}
	}

	function toggle(studentId: string, checked: boolean) {
		selected = checked
			? [...new Set([...selected, studentId])]
			: selected.filter((id) => id !== studentId);
	}

	async function give() {
		if (!series || selected.length === 0 || submitting) return;
		submitting = true;
		submitError = null;
		try {
			const response = await fetch(`/api/series/${series.id}/dons`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					studentIds: selected,
					dueDate: dueDate || null,
					note: note.trim() || null
				})
			});
			if (!response.ok) {
				submitError = await readApiErrorMessage(response);
				return;
			}
			const { given }: { given: number } = await response.json();
			toaster.success(
				given === 0
					? 'Ces élèves avaient déjà la série'
					: `Série donnée à ${given} élève${given > 1 ? 's' : ''}`
			);
			await load(series.id, true);
		} catch {
			submitError = 'La série n’a pas pu être donnée : vérifie la connexion.';
		} finally {
			submitting = false;
		}
	}

	async function withdraw(assignment: SeriesAssignmentView) {
		if (!series || withdrawingId) return;
		withdrawingId = assignment.id;
		try {
			const response = await fetch(`/api/series/${series.id}/dons/${assignment.id}`, {
				method: 'DELETE'
			});
			if (!response.ok) {
				toaster.error(await readApiErrorMessage(response));
				// Déjà retirée dans un autre onglet : la liste se remet à jour
				await load(series.id, false);
				return;
			}
			toaster.success(`Série retirée à ${assignment.studentName}`);
			confirmingId = null;
			await load(series.id, false);
		} catch {
			toaster.error('La série n’a pas pu être retirée : vérifie la connexion.');
		} finally {
			withdrawingId = null;
		}
	}

	function formatDay(iso: string): string {
		return new Date(iso.length === 10 ? `${iso}T12:00:00` : iso).toLocaleDateString('fr-FR', {
			weekday: 'long',
			day: 'numeric',
			month: 'long'
		});
	}

	function formatResult(result: SeriesRunResult): string {
		return `${result.correct} juste${result.correct > 1 ? 's' : ''} sur ${result.total}`;
	}

	/** « fait mardi 6 janvier, 6 justes sur 10 ; meilleur : 9 justes sur 10 (3 passages) » */
	function progressOf(a: SeriesAssignmentView): string {
		if (!a.doneAt || !a.first || !a.best) {
			return a.dueDate ? `Pas encore faite, pour le ${formatDay(a.dueDate)}` : 'Pas encore faite';
		}
		const done = `Faite le ${formatDay(a.doneAt)}`;
		if (a.first.total === 0) return done;
		const first = `${done}, ${formatResult(a.first)}`;
		return a.runs > 1
			? `${first} ; meilleur : ${formatResult(a.best)} (${a.runs} passages)`
			: first;
	}
</script>

<Dialog.Root bind:open>
	<Dialog.Content class="max-h-[90dvh] max-w-lg overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>Donner « {series?.title ?? ''} »</Dialog.Title>
			<Dialog.Description>
				La série arrive dans « Mon travail » des élèves cochés. Pour toute une classe, passe par «
				Ajouter au cahier de texte », dans « Modifier la série ».
			</Dialog.Description>
		</Dialog.Header>

		{#if loadError}
			<p class="text-sm text-destructive" role="alert">{loadError}</p>
		{:else if !overview}
			<p class="flex items-center gap-2 text-sm text-muted-foreground">
				<Loader2 class="h-4 w-4 animate-spin" aria-hidden="true" /> Lecture des élèves…
			</p>
		{:else}
			{#if overview.classes.length === 0}
				<p class="text-sm text-muted-foreground">Aucun élève dans tes classes.</p>
			{:else}
				<div class="space-y-4">
					<div class="max-h-60 space-y-3 overflow-y-auto rounded-md border p-3">
						{#each overview.classes as group (group.id)}
							<fieldset>
								<legend class="mb-1 text-sm font-medium">{group.name}</legend>
								<div class="space-y-2">
									{#each group.students as student (student.id)}
										{@const has = alreadyGiven.has(student.id)}
										<div class="flex items-center gap-2">
											<MyCheckbox
												label={student.name}
												checked={selected.includes(student.id)}
												disabled={has}
												onchange={(checked) => toggle(student.id, checked)}
											/>
											{#if has}<Badge variant="secondary">L’a déjà</Badge>{/if}
										</div>
									{/each}
								</div>
							</fieldset>
						{/each}
					</div>

					<div class="space-y-2">
						<Label for="give-series-due-date">Pour le (facultatif)</Label>
						<Input id="give-series-due-date" type="date" min={today} bind:value={dueDate} />
					</div>
					<div class="space-y-2">
						<Label for="give-series-note">Consigne (facultatif)</Label>
						<Textarea
							id="give-series-note"
							bind:value={note}
							maxlength={NOTE_MAX}
							rows={2}
							placeholder="Par exemple : fais-la sans calculatrice"
						/>
					</div>

					{#if submitError}
						<p class="text-sm text-destructive" role="alert">{submitError}</p>
					{/if}
					<Button class="w-full" onclick={give} disabled={selected.length === 0 || submitting}>
						{#if submitting}
							<Loader2 class="mr-2 h-4 w-4 animate-spin" aria-hidden="true" />
						{:else}
							<Send class="mr-2 h-4 w-4" aria-hidden="true" />
						{/if}
						Donner{selected.length > 0
							? ` à ${selected.length} élève${selected.length > 1 ? 's' : ''}`
							: ''}
					</Button>
				</div>
			{/if}

			{#if overview.assignments.length > 0}
				<section class="space-y-2 border-t pt-4" aria-label="Élèves qui ont la série">
					<h3 class="text-sm font-medium">Déjà donnée à</h3>
					<ul class="space-y-2">
						{#each overview.assignments as assignment (assignment.id)}
							<li class="rounded-md border p-3 text-sm" data-testid="given-series">
								<div class="flex items-start justify-between gap-2">
									<div class="min-w-0">
										<p class="font-medium">{assignment.studentName}</p>
										<p class="text-muted-foreground">{progressOf(assignment)}</p>
										{#if assignment.missedTitles.length > 0}
											<p class="text-muted-foreground">
												Ratés au dernier passage : {assignment.missedTitles.join(', ')}
											</p>
										{/if}
									</div>
									{#if confirmingId !== assignment.id}
										<Button
											size="sm"
											variant="ghost"
											aria-label="Retirer la série à {assignment.studentName}"
											onclick={() => (confirmingId = assignment.id)}
										>
											Retirer
										</Button>
									{/if}
								</div>
								{#if confirmingId === assignment.id}
									<div class="mt-2 space-y-2">
										<p>Son résultat sera effacé ; ses réponses restent dans son suivi.</p>
										<div class="flex gap-2">
											<Button
												size="sm"
												variant="destructive"
												disabled={withdrawingId !== null}
												onclick={() => withdraw(assignment)}
											>
												Oui, retirer
											</Button>
											<Button size="sm" variant="outline" onclick={() => (confirmingId = null)}>
												Annuler
											</Button>
										</div>
									</div>
								{/if}
							</li>
						{/each}
					</ul>
				</section>
			{/if}
		{/if}
	</Dialog.Content>
</Dialog.Root>
