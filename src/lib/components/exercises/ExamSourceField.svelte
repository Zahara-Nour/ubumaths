<script lang="ts">
	/**
	 * Source d'un exercice (ADR 0058, PR 3) : un sujet d'examen et le numéro de
	 * l'exercice dans ce sujet, ou un texte libre.
	 *
	 * Avec un sujet, la base écrit elle-même le texte de la source (« Bac 2025
	 * Métropole juin J1 · exercice 2 ») ; on n'en montre ici que l'aperçu.
	 * « Nouveau sujet » crée un sujet (prof ou admin) ; un sujet qui existait déjà
	 * est simplement choisi.
	 */
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		EXAM_EXERCISE_NUMBER_MAX,
		EXAM_PAPER_CENTRE_MAX,
		EXAM_PAPER_DAYS,
		EXAM_PAPER_MONTHS,
		EXAM_PAPER_VARIANTS,
		examSourceText,
		EXAM_PAPER_YEAR_MAX,
		EXAM_PAPER_YEAR_MIN,
		knownCentres,
		paperYears,
		sortPapers,
		type ExamPaperOption
	} from '#lib/exercises/exam-papers.ts';
	import { Plus } from '@lucide/svelte';

	// ============================================================================
	// Types
	// ============================================================================

	interface SourceTypeOption {
		id: string;
		name: string;
	}

	interface Props {
		papers: ExamPaperOption[];
		sourceTypes: SourceTypeOption[];
		paperId: string | null;
		exerciseNumber: number | null;
		source: string;
		onchange?: () => void;
	}

	// ============================================================================
	// Constantes
	// ============================================================================

	const NONE = 'aucun';
	const MONTH_ITEMS = EXAM_PAPER_MONTHS.map((m, i) => ({ value: String(i + 1), label: m }));
	const DAY_ITEMS = [
		{ value: NONE, label: 'Aucun' },
		...EXAM_PAPER_DAYS.map((d) => ({ value: String(d), label: `J${d}` }))
	];
	const VARIANT_ITEMS = [
		{ value: NONE, label: 'Aucune' },
		...EXAM_PAPER_VARIANTS.map((v) => ({ value: v.value, label: v.label }))
	];

	// ============================================================================
	// Variables
	// ============================================================================

	let {
		papers = $bindable(),
		sourceTypes,
		paperId = $bindable(),
		exerciseNumber = $bindable(),
		source = $bindable(),
		onchange
	}: Props = $props();

	const initialPaper = papers.find((p) => p.id === paperId);
	let year = $state<string>(String(initialPaper?.year ?? paperYears(papers)[0] ?? ''));

	let creating = $state(false);
	let saving = $state(false);
	let newTypeId = $state('');
	let newYear = $state('');
	let newMonth = $state('6');
	let newCentre = $state('');
	let newDay = $state(NONE);
	let newVariant = $state(NONE);

	let years = $derived(paperYears(papers));
	// L'année filtre la liste, sans jamais détacher le sujet choisi : il y reste
	let papersOfYear = $derived(papers.filter((p) => String(p.year) === year || p.id === paperId));
	let paper = $derived(papers.find((p) => p.id === paperId));
	let preview = $derived(
		paper && exerciseNumber ? examSourceText(paper.label, exerciseNumber) : null
	);
	let centres = $derived(knownCentres(papers));

	// ============================================================================
	// Fonctions
	// ============================================================================

	function choosePaper(id: string) {
		if (id === NONE) {
			// Le texte que la base avait écrit devient le texte libre, sous les yeux du prof
			if (preview) source = preview;
			paperId = null;
			exerciseNumber = null;
		} else {
			paperId = id;
			exerciseNumber ??= 1;
		}
		onchange?.();
	}

	function chooseYear(value: string) {
		year = value;
	}

	function setNumber(event: Event) {
		const value = Number((event.currentTarget as HTMLInputElement).value);
		exerciseNumber = Number.isInteger(value) && value >= 1 ? value : null;
		onchange?.();
	}

	function openCreation() {
		creating = true;
		newTypeId ||= sourceTypes[0]?.id ?? '';
		newYear ||= year || String(new Date().getFullYear());
	}

	async function createPaper() {
		const yearValue = Number(newYear);
		if (
			!newTypeId ||
			!Number.isInteger(yearValue) ||
			yearValue < EXAM_PAPER_YEAR_MIN ||
			yearValue > EXAM_PAPER_YEAR_MAX
		) {
			toaster.error('Choisis l’examen et l’année du sujet');
			return;
		}
		saving = true;
		try {
			const response = await fetch('/api/exam-papers', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					source_type_id: newTypeId,
					year: yearValue,
					month: Number(newMonth),
					centre: newCentre.trim() || null,
					day: newDay === NONE ? null : Number(newDay),
					variant: newVariant === NONE ? null : newVariant
				})
			});
			const body = (await response.json()) as {
				paper?: ExamPaperOption;
				existed?: boolean;
				error?: string;
			};
			if (!response.ok || !body.paper) {
				toaster.error(body.error ?? 'Le sujet n’a pas pu être créé');
				return;
			}
			const created = body.paper;
			if (!papers.some((p) => p.id === created.id)) {
				papers = sortPapers([...papers, created]);
			}
			year = String(created.year);
			choosePaper(created.id);
			creating = false;
			if (body.existed) toaster.info(`« ${created.label} » existait déjà : il est choisi`);
			else toaster.success(`Sujet « ${created.label} » créé`);
		} catch {
			toaster.error('Le sujet n’a pas pu être créé');
		} finally {
			saving = false;
		}
	}
</script>

<div class="space-y-3">
	<div class="grid gap-3 sm:grid-cols-[8rem_1fr_7rem]">
		<div class="space-y-2">
			<Label for="exam-year">Année du sujet</Label>
			<MySelect
				id="exam-year"
				triggerAriaLabel="Année du sujet"
				type="single"
				value={year}
				onValueChange={chooseYear}
				items={years.map((y) => ({ value: String(y), label: String(y) }))}
				placeholder="Année"
				disabled={years.length === 0}
			/>
		</div>
		<div class="space-y-2">
			<Label for="exam-paper">Sujet d’examen</Label>
			<MySelect
				id="exam-paper"
				triggerAriaLabel="Sujet d’examen"
				type="single"
				value={paperId ?? NONE}
				onValueChange={choosePaper}
				items={[
					{ value: NONE, label: 'Aucun (texte libre)' },
					...papersOfYear.map((p) => ({ value: p.id, label: p.label }))
				]}
			/>
		</div>
		{#if paperId}
			<div class="space-y-2">
				<Label for="exam-number">Exercice n°</Label>
				<Input
					id="exam-number"
					type="number"
					min={1}
					max={EXAM_EXERCISE_NUMBER_MAX}
					value={exerciseNumber ?? ''}
					oninput={setNumber}
				/>
			</div>
		{/if}
	</div>

	{#if paperId}
		<p class="text-sm text-muted-foreground" aria-live="polite">
			Source affichée : <span class="font-medium text-foreground"
				>{preview ?? 'donne le numéro de l’exercice'}</span
			>
		</p>
	{:else}
		<div class="space-y-2">
			<Label for="source">Source (texte libre)</Label>
			<Input
				id="source"
				type="text"
				placeholder="Ex. : Livre de 3e, p. 42"
				bind:value={source}
				oninput={() => onchange?.()}
			/>
		</div>
	{/if}

	{#if !creating}
		<Button type="button" variant="outline" size="sm" onclick={openCreation}>
			<Plus class="mr-1 h-4 w-4" /> Nouveau sujet
		</Button>
	{:else}
		<fieldset class="space-y-3 rounded-md border p-3">
			<legend class="px-1 text-sm font-medium">Nouveau sujet d’examen</legend>
			<div class="grid gap-3 sm:grid-cols-3">
				<div class="space-y-2">
					<Label for="new-exam-type">Examen</Label>
					<MySelect
						id="new-exam-type"
						triggerAriaLabel="Examen"
						type="single"
						bind:value={newTypeId}
						items={sourceTypes.map((t) => ({ value: t.id, label: t.name }))}
					/>
				</div>
				<div class="space-y-2">
					<Label for="new-exam-year">Année</Label>
					<Input id="new-exam-year" type="number" min={2000} max={2100} bind:value={newYear} />
				</div>
				<div class="space-y-2">
					<Label for="new-exam-month">Mois</Label>
					<MySelect
						id="new-exam-month"
						triggerAriaLabel="Mois"
						type="single"
						bind:value={newMonth}
						items={MONTH_ITEMS}
					/>
				</div>
				<div class="space-y-2">
					<Label for="new-exam-centre">Centre (facultatif)</Label>
					<Input
						id="new-exam-centre"
						type="text"
						list="exam-centres"
						maxlength={EXAM_PAPER_CENTRE_MAX}
						placeholder="Ex. : Métropole"
						bind:value={newCentre}
					/>
					<datalist id="exam-centres">
						{#each centres as centre (centre)}
							<option value={centre}></option>
						{/each}
					</datalist>
				</div>
				<div class="space-y-2">
					<Label for="new-exam-day">Jour</Label>
					<MySelect
						id="new-exam-day"
						triggerAriaLabel="Jour"
						type="single"
						bind:value={newDay}
						items={DAY_ITEMS}
					/>
				</div>
				<div class="space-y-2">
					<Label for="new-exam-variant">Précision</Label>
					<MySelect
						id="new-exam-variant"
						triggerAriaLabel="Précision"
						type="single"
						bind:value={newVariant}
						items={VARIANT_ITEMS}
					/>
				</div>
			</div>
			<div class="flex gap-2">
				<Button type="button" size="sm" onclick={createPaper} disabled={saving}>
					Créer et choisir
				</Button>
				<Button type="button" variant="ghost" size="sm" onclick={() => (creating = false)}>
					Annuler
				</Button>
			</div>
		</fieldset>
	{/if}
</div>
