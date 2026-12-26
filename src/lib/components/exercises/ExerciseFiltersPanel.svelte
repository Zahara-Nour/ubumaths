<script lang="ts">
	/**
	 * Panneau de filtres de la banque d'exercices (ADR 0058 point 9)
	 * ==============================================================
	 *
	 * Les mêmes filtres pour la bibliothèque du prof et le sélecteur d'une fiche :
	 * recherche (titre, source, énoncé), Notion, Thèmes, Niveau, Catégorie, Format,
	 * Source, Correction, « Pas encore donné à » une classe. Ils se combinent en ET ; Thèmes : OU dans un groupe, ET
	 * entre groupes. Le panneau ne fait que remplir `value` ; `onapply` lance la
	 * recherche, `onclear` retire tout.
	 */
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import NodeFilterField from '#lib/components/exercises/NodeFilterField.svelte';
	import { EXERCISE_CATEGORIES, EXERCISE_FORMATS } from '#lib/exercises/categories.ts';
	import { GRADE_OPTIONS, isGradeCode } from '#lib/types/grades.ts';
	import {
		examCentresOf,
		examYearsOf,
		type ExerciseFilterOptions,
		type ExerciseFilterState
	} from '#lib/exercises/filters.ts';

	// ============================================================================
	// Props
	// ============================================================================

	interface Props {
		value: ExerciseFilterState;
		options: ExerciseFilterOptions;
		onapply: () => void;
		onclear: () => void;
		/** Case « seulement rangés sur aucune notion » (bibliothèque du prof) */
		showUnranked?: boolean;
		/** Champ « Recherche » (le sélecteur d'une fiche a le sien, toujours visible) */
		showSearch?: boolean;
		/** Préfixe des identifiants (deux panneaux sur une page) */
		idPrefix?: string;
	}

	let {
		value = $bindable(),
		options,
		onapply,
		onclear,
		showUnranked = false,
		showSearch = true,
		idPrefix = 'filters'
	}: Props = $props();

	// ============================================================================
	// Constantes
	// ============================================================================

	const ALL = 'all';
	const NONE = 'none';

	const categoryItems = [{ value: ALL, label: 'Toutes' }, ...EXERCISE_CATEGORIES];
	const formatItems = [{ value: ALL, label: 'Tous' }, ...EXERCISE_FORMATS];
	const correctionItems = [
		{ value: ALL, label: 'Toutes' },
		{ value: 'with', label: 'Avec correction' },
		{ value: 'without', label: 'Sans correction' }
	];
	const levelItems = [
		{ value: ALL, label: 'Tous niveaux' },
		{ value: NONE, label: 'Sans niveau' },
		...GRADE_OPTIONS
	];

	// ============================================================================
	// État dérivé
	// ============================================================================

	const sourceItems = $derived([
		{ value: ALL, label: 'Toutes' },
		...options.sourceTypes.map((type) => ({ value: type.id, label: type.name })),
		{ value: NONE, label: 'Sans source' }
	]);

	/** Type de source choisi qui a des sujets d'examen : années et centres proposés. */
	const examTypeId = $derived(
		value.sourceType && value.sourceType !== NONE ? value.sourceType : null
	);
	const years = $derived(examTypeId ? examYearsOf(options.examPapers, examTypeId) : []);
	const centres = $derived(
		examTypeId ? examCentresOf(options.examPapers, examTypeId, value.year) : []
	);
	const yearItems = $derived([
		{ value: ALL, label: 'Toutes' },
		...years.map((year) => ({ value: String(year), label: String(year) }))
	]);
	const centreItems = $derived([
		{ value: ALL, label: 'Tous' },
		...centres.map((centre) => ({ value: centre, label: centre }))
	]);

	const classItems = $derived([
		{ value: ALL, label: 'Peu importe' },
		...options.classes.map((c) => ({ value: c.id, label: c.name }))
	]);

	const hasRealLevel = $derived(value.level !== null && value.level !== NONE);

	// ============================================================================
	// Fonctions
	// ============================================================================

	function labelOf(items: { value: string; label: string }[], current: string): string {
		return items.find((item) => item.value === current)?.label ?? '';
	}

	function setSource(next: string) {
		value.sourceType = next === ALL ? null : next;
		// Années et centres dépendent du type
		value.year = null;
		value.centre = '';
	}

	function setYear(next: string) {
		value.year = next === ALL ? null : Number(next);
		if (
			value.centre &&
			!examCentresOf(options.examPapers, examTypeId ?? '', value.year).includes(value.centre)
		) {
			value.centre = '';
		}
	}

	function setLevel(next: string) {
		value.level = next === NONE ? NONE : isGradeCode(next) ? next : null;
		if (value.level === null || value.level === NONE) value.newOnly = false;
	}

	function toggleTheme(themeId: string, checked: boolean) {
		value.themeIds = checked
			? [...value.themeIds, themeId]
			: value.themeIds.filter((id) => id !== themeId);
	}

	function chosenInGroup(themes: { id: string }[]): number {
		return themes.filter((theme) => value.themeIds.includes(theme.id)).length;
	}
</script>

<form
	class="space-y-4"
	onsubmit={(event) => {
		event.preventDefault();
		onapply();
	}}
>
	<div class="grid gap-4 md:grid-cols-4">
		{#if showSearch}
			<div class="space-y-2 md:col-span-2">
				<Label for="{idPrefix}-search">Recherche</Label>
				<Input
					id="{idPrefix}-search"
					type="search"
					placeholder="Titre, source ou énoncé…"
					bind:value={value.search}
				/>
			</div>
		{/if}

		<div class="space-y-2">
			<Label>Catégorie</Label>
			<MySelect
				type="single"
				value={value.category ?? ALL}
				items={categoryItems}
				onValueChange={(next) =>
					(value.category = EXERCISE_CATEGORIES.find((c) => c.value === next)?.value ?? null)}
				triggerAriaLabel="Catégorie : {labelOf(categoryItems, value.category ?? ALL)}"
			/>
		</div>

		<div class="space-y-2">
			<Label>Format</Label>
			<MySelect
				type="single"
				value={value.format ?? ALL}
				items={formatItems}
				onValueChange={(next) =>
					(value.format = EXERCISE_FORMATS.find((f) => f.value === next)?.value ?? null)}
				triggerAriaLabel="Format : {labelOf(formatItems, value.format ?? ALL)}"
			/>
		</div>

		<div class="space-y-2">
			<Label>Niveau</Label>
			<MySelect
				type="single"
				value={value.level ?? ALL}
				items={levelItems}
				onValueChange={setLevel}
				triggerAriaLabel="Niveau : {labelOf(levelItems, value.level ?? ALL)}"
			/>
			<MyCheckbox
				bind:checked={value.newOnly}
				disabled={!hasRealLevel}
				label="Seulement ce qui est nouveau à ce niveau"
			/>
		</div>

		<div class="space-y-2">
			<Label>Source</Label>
			<MySelect
				type="single"
				value={value.sourceType ?? ALL}
				items={sourceItems}
				onValueChange={setSource}
				triggerAriaLabel="Source : {labelOf(sourceItems, value.sourceType ?? ALL)}"
			/>
		</div>

		{#if years.length > 0}
			<div class="space-y-2">
				<Label>Année</Label>
				<MySelect
					type="single"
					value={value.year === null ? ALL : String(value.year)}
					items={yearItems}
					onValueChange={setYear}
					triggerAriaLabel="Année : {value.year ?? 'toutes'}"
				/>
			</div>
		{/if}

		{#if centres.length > 0}
			<div class="space-y-2">
				<Label>Centre</Label>
				<MySelect
					type="single"
					value={value.centre || ALL}
					items={centreItems}
					onValueChange={(next) => (value.centre = next === ALL ? '' : next)}
					triggerAriaLabel="Centre : {value.centre || 'tous'}"
				/>
			</div>
		{/if}

		<div class="space-y-2">
			<Label>Correction</Label>
			<MySelect
				type="single"
				value={value.correction ?? ALL}
				items={correctionItems}
				onValueChange={(next) =>
					(value.correction = next === 'with' || next === 'without' ? next : null)}
				triggerAriaLabel="Correction : {labelOf(correctionItems, value.correction ?? ALL)}"
			/>
		</div>

		{#if options.classes.length > 0}
			<div class="space-y-2">
				<Label>Pas encore donné à</Label>
				<MySelect
					type="single"
					value={value.notGivenTo ?? ALL}
					items={classItems}
					onValueChange={(next) => (value.notGivenTo = next === ALL ? null : next)}
					triggerAriaLabel="Pas encore donné à : {labelOf(classItems, value.notGivenTo ?? ALL)}"
				/>
			</div>
		{/if}
	</div>

	<div class="space-y-2">
		<Label for="{idPrefix}-nodes">Notion</Label>
		<NodeFilterField id="{idPrefix}-nodes" nodes={options.nodes} bind:value={value.nodeIds} />
	</div>

	<fieldset class="space-y-2">
		<legend class="text-sm font-medium">Thèmes</legend>
		<p class="text-xs text-muted-foreground">
			Un thème d'un groupe OU un autre du même groupe ; un groupe ET un autre groupe.
		</p>
		<div class="grid gap-2 md:grid-cols-2">
			{#each options.themeGroups as group (group.id)}
				<details class="rounded-md border px-3 py-2" open={chosenInGroup(group.themes) > 0}>
					<summary class="cursor-pointer text-sm">
						{group.name}
						{#if chosenInGroup(group.themes) > 0}
							<span class="text-muted-foreground">({chosenInGroup(group.themes)})</span>
						{/if}
					</summary>
					<div class="mt-2 space-y-1">
						{#each group.themes as theme (theme.id)}
							<MyCheckbox
								checked={value.themeIds.includes(theme.id)}
								onchange={(checked) => toggleTheme(theme.id, checked)}
								label={theme.name}
							/>
						{/each}
					</div>
				</details>
			{/each}
		</div>
	</fieldset>

	{#if showUnranked}
		<MyCheckbox
			bind:checked={value.unranked}
			label="Seulement les {lore.learning.exercise}s rangées sur aucune notion"
		/>
	{/if}

	<div class="flex gap-2">
		<Button type="submit">{lore.actions.filter}</Button>
		<Button type="button" variant="outline" onclick={onclear}>Retirer les filtres</Button>
	</div>
</form>
