<!--
	AddWorksheetToJournalDialog — bouton et dialogue « Ajouter au cahier de texte » depuis la page d'une fiche
	(ADR 0053, Q5 et Q5 bis ; mon-travail PR 3, points 1 à 14).

	Classe → le serveur propose la séance (celle du jour, à défaut le dernier cours passé),
	les échéances (jours de cours), les distributions de la fiche à la classe et les lignes
	qui la citent déjà. Le prof ajuste, ajoute du texte s'il veut, puis écrit la ligne :
	tout ou rien côté serveur.
-->
<script lang="ts">
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { MAX_EXTRA_TEXT } from '#lib/journal/worksheet-line.ts';
	import { CalendarPlus, CircleCheck, Info, Loader2 } from '@lucide/svelte';

	// ============================================================================
	// TYPES
	// ============================================================================

	interface Props {
		worksheetId: string;
	}

	interface ClassOption {
		id: string;
		name: string;
	}

	interface Distribution {
		id: string;
		title: string | null;
		openedAt: string;
	}

	interface AddForm {
		entryDate: string;
		hasSchedule: boolean;
		dueDates: string[];
		defaultDueDate: string | null;
		distributions: Distribution[];
		alreadyCited: { entryDate: string; dueDate: string | null }[];
	}

	interface Added {
		classId: string;
		className: string;
		entryDate: string;
		dueDate: string | null;
		opened: boolean;
	}

	// ============================================================================
	// VARIABLES
	// ============================================================================

	let { worksheetId }: Props = $props();

	let open = $state(false);

	let classes = $state<ClassOption[]>([]);
	let classesLoaded = $state(false);
	let classId = $state('');
	let form = $state<AddForm | null>(null);
	/** Numéro de la dernière lecture demandée : une réponse plus ancienne est ignorée */
	let formRequest = 0;
	let loadingForm = $state(false);
	let formError = $state<string | null>(null);

	let entryDate = $state('');
	let dueDate = $state('');
	let assignmentId = $state('');
	let openToClass = $state(true);
	let extraText = $state('');
	let submitting = $state(false);
	let submitError = $state<string | null>(null);
	let added = $state<Added | null>(null);

	let classItems = $derived(classes.map((c) => ({ value: c.id, label: c.name })));
	let dueItems = $derived((form?.dueDates ?? []).map((d) => ({ value: d, label: formatDate(d) })));
	let distributionItems = $derived(
		(form?.distributions ?? []).map((d, i) => ({
			value: d.id,
			label: `${d.title || 'Distribution'} — ouverte le ${new Date(d.openedAt).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' })}${i === 0 ? ' (la plus récente)' : ''}`
		}))
	);
	let canSubmit = $derived(
		form !== null && !loadingForm && !submitting && entryDate !== '' && dueDate !== ''
	);

	// ============================================================================
	// FUNCTIONS
	// ============================================================================

	/** La date du jour chez le prof (le serveur est en UTC). */
	function localToday(): string {
		const now = new Date();
		const month = String(now.getMonth() + 1).padStart(2, '0');
		const day = String(now.getDate()).padStart(2, '0');
		return `${now.getFullYear()}-${month}-${day}`;
	}

	function formatDate(iso: string): string {
		return new Date(`${iso}T12:00:00`).toLocaleDateString('fr-FR', {
			weekday: 'long',
			day: 'numeric',
			month: 'long'
		});
	}

	function shortDate(iso: string): string {
		return new Date(`${iso}T12:00:00`).toLocaleDateString('fr-FR', {
			day: '2-digit',
			month: '2-digit'
		});
	}

	function reset(): void {
		formRequest++;
		loadingForm = false;
		classId = '';
		form = null;
		formError = null;
		entryDate = '';
		dueDate = '';
		assignmentId = '';
		openToClass = true;
		extraText = '';
		submitError = null;
		added = null;
	}

	async function loadClasses(): Promise<void> {
		try {
			const response = await fetch('/api/teacher/classes');
			const body = (await response.json()) as { classes?: ClassOption[] };
			if (!response.ok) throw new Error();
			classes = (body.classes ?? []).map((c) => ({ id: c.id, name: c.name }));
			classesLoaded = true;
			if (classes.length === 1) void chooseClass(classes[0].id);
		} catch {
			formError = 'Les classes n’ont pas pu être lues.';
		}
	}

	/** Lit ce que le serveur propose ; `wantedEntryDate` : une séance choisie par le prof. */
	async function loadForm(wantedEntryDate?: string): Promise<void> {
		if (!classId) return;
		const request = ++formRequest;
		loadingForm = true;
		formError = null;
		const params = new URLSearchParams({ classId, worksheetId, today: localToday() });
		if (wantedEntryDate) params.set('entryDate', wantedEntryDate);
		try {
			const response = await fetch(`/api/teacher/journal/add-worksheet?${params}`);
			const body = (await response.json()) as AddForm & { error?: string };
			if (request !== formRequest) return;
			if (!response.ok) throw new Error(body.error ?? 'Lecture impossible');
			form = body;
			entryDate = body.entryDate;
			// Échéance gardée si elle reste un jour de cours, sinon le prochain cours
			if (!body.hasSchedule) {
				dueDate = dueDate && dueDate >= body.entryDate ? dueDate : '';
			} else if (!body.dueDates.includes(dueDate)) {
				dueDate = body.defaultDueDate ?? '';
			}
			assignmentId = body.distributions[0]?.id ?? '';
		} catch (e) {
			if (request !== formRequest) return;
			form = null;
			formError = e instanceof Error ? e.message : 'Lecture impossible';
		} finally {
			if (request === formRequest) loadingForm = false;
		}
	}

	function chooseClass(value: string): void {
		if (value === classId) return;
		classId = value;
		dueDate = '';
		void loadForm();
	}

	function changeEntryDate(event: Event): void {
		const value = (event.currentTarget as HTMLInputElement).value;
		if (!value || value === entryDate) return;
		void loadForm(value);
	}

	async function submit(): Promise<void> {
		if (!canSubmit || !form) return;
		submitting = true;
		submitError = null;
		try {
			const response = await fetch('/api/teacher/journal/add-worksheet', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					classId,
					worksheetId,
					entryDate,
					dueDate,
					extraText,
					assignmentId: form.distributions.length > 1 ? assignmentId || null : null,
					openToClass: form.distributions.length === 0 && openToClass
				})
			});
			const body = (await response.json()) as {
				error?: string;
				entryDate?: string;
				dueDate?: string | null;
				opened?: boolean;
				warning?: string;
			};
			if (!response.ok) throw new Error(body.error ?? 'La ligne n’a pas été ajoutée');
			const className = classes.find((c) => c.id === classId)?.name ?? '';
			added = {
				classId,
				className,
				entryDate: body.entryDate ?? entryDate,
				dueDate: body.dueDate ?? null,
				opened: body.opened ?? false
			};
			toaster.success(`Ajouté au cahier de texte du ${shortDate(added.entryDate)} (${className})`);
			if (body.warning) toaster.warning(body.warning);
		} catch (e) {
			submitError = e instanceof Error ? e.message : 'La ligne n’a pas été ajoutée';
		} finally {
			submitting = false;
		}
	}

	/** Ouvre un formulaire neuf ; les classes sont lues une fois */
	function openDialog(): void {
		reset();
		open = true;
		if (!classesLoaded) void loadClasses();
		else if (classes.length === 1) void chooseClass(classes[0].id);
	}
</script>

<Button variant="outline" size="sm" onclick={openDialog}>
	<CalendarPlus class="mr-2 h-4 w-4" />
	Ajouter au cahier de texte
</Button>

<Dialog.Root bind:open>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title class="flex items-center gap-2">
				<CalendarPlus class="h-5 w-5" />
				Ajouter au cahier de texte
			</Dialog.Title>
			<Dialog.Description>
				La fiche devient un travail à faire de la classe : elle arrive dans « Mon travail » de
				chaque élève avec son échéance.
			</Dialog.Description>
		</Dialog.Header>

		{#if added}
			<div class="space-y-3 py-2">
				<p class="flex items-start gap-2">
					<CircleCheck class="mt-0.5 h-5 w-5 shrink-0 text-primary" />
					<span>
						Ajouté au cahier de texte du {shortDate(added.entryDate)} ({added.className}){added.dueDate
							? `, pour le ${formatDate(added.dueDate)}`
							: ''}.{added.opened ? ' La fiche est maintenant ouverte à la classe.' : ''}
					</span>
				</p>
			</div>
			<Dialog.Footer>
				<Button variant="outline" onclick={() => (open = false)}>Fermer</Button>
				<Button href="/dashboard/teacher/cahier-texte/{added.classId}/{added.entryDate}">
					Voir la séance
				</Button>
			</Dialog.Footer>
		{:else}
			<div class="space-y-4 py-2">
				<div class="space-y-2">
					<Label>Classe</Label>
					{#if classesLoaded && classes.length === 0}
						<p class="text-sm text-muted-foreground">Aucune classe.</p>
					{:else}
						<MySelect
							type="single"
							value={classId || undefined}
							items={classItems}
							onValueChange={chooseClass}
							placeholder="Choisir une classe"
							triggerAriaLabel="Classe"
							class="w-full"
						/>
					{/if}
				</div>

				{#if loadingForm}
					<p class="flex items-center gap-2 text-sm text-muted-foreground">
						<Loader2 class="h-4 w-4 animate-spin" /> Lecture du cahier de la classe…
					</p>
				{/if}

				{#if formError}
					<p class="text-sm text-destructive">{formError}</p>
				{/if}

				{#if form && !loadingForm}
					<div class="grid gap-4 sm:grid-cols-2">
						<div class="space-y-2">
							<Label for="add-journal-entry-date">Séance</Label>
							<Input
								id="add-journal-entry-date"
								type="date"
								value={entryDate}
								onchange={changeEntryDate}
							/>
						</div>
						<div class="space-y-2">
							<Label for="add-journal-due-date">Pour le</Label>
							{#if form.hasSchedule}
								{#if dueItems.length > 0}
									<MySelect
										type="single"
										bind:value={dueDate}
										items={dueItems}
										triggerAriaLabel="Échéance"
										class="w-full"
									/>
								{:else}
									<p class="text-sm text-destructive">Aucun cours après cette séance.</p>
								{/if}
							{:else}
								<Input id="add-journal-due-date" type="date" min={entryDate} bind:value={dueDate} />
								<p class="text-xs text-muted-foreground">
									Pas d’emploi du temps pour cette classe : choisissez la date.
								</p>
							{/if}
						</div>
					</div>

					{#if form.alreadyCited.length > 0}
						<Alert.Root>
							<Info class="h-4 w-4" />
							<Alert.Description>
								Cette fiche est déjà au cahier pour {form.alreadyCited
									.map((c) =>
										c.dueDate
											? `le ${shortDate(c.dueDate)}`
											: `la séance du ${shortDate(c.entryDate)}`
									)
									.join(', ')}.
							</Alert.Description>
						</Alert.Root>
					{/if}

					{#if form.distributions.length === 0}
						<div class="flex items-start space-x-3">
							<MyCheckbox id="add-journal-open" bind:checked={openToClass} />
							<div class="space-y-1">
								<Label for="add-journal-open" class="cursor-pointer font-normal">
									L’ouvrir à la classe
								</Label>
								<p class="text-xs text-muted-foreground">
									La fiche n’est pas encore ouverte à cette classe. Sans cela, les élèves voient la
									ligne sans pouvoir ouvrir la fiche.
								</p>
							</div>
						</div>
					{:else if form.distributions.length > 1}
						<div class="space-y-2">
							<Label>Distribution</Label>
							<MySelect
								type="single"
								bind:value={assignmentId}
								items={distributionItems}
								triggerAriaLabel="Distribution"
								class="w-full"
							/>
						</div>
					{/if}

					<div class="space-y-2">
						<Label for="add-journal-extra">Texte en plus (facultatif)</Label>
						<Textarea
							id="add-journal-extra"
							bind:value={extraText}
							maxlength={MAX_EXTRA_TEXT}
							rows={2}
							placeholder="Par exemple : faire les exercices 1 à 3"
						/>
						<p class="text-xs text-muted-foreground">
							Sans texte, « fait » se coche seul quand l’élève a fait la fiche ; avec du texte,
							l’élève coche lui-même.
						</p>
					</div>
				{/if}

				{#if submitError}
					<p class="text-sm text-destructive">{submitError}</p>
				{/if}
			</div>

			<Dialog.Footer>
				<Button variant="outline" onclick={() => (open = false)}>Annuler</Button>
				<Button onclick={submit} disabled={!canSubmit}>
					{#if submitting}
						<Loader2 class="mr-2 h-4 w-4 animate-spin" />
					{/if}
					Ajouter
				</Button>
			</Dialog.Footer>
		{/if}
	</Dialog.Content>
</Dialog.Root>
