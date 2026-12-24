<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import * as Collapsible from '#lib/components/ui/collapsible/index.ts';
	import ExerciseResourceEditor from './ExerciseResourceEditor.svelte';
	import VariationEditor from './VariationEditor.svelte';
	import BareGreekWarning from './BareGreekWarning.svelte';
	import ExerciseVisibilityFields from './ExerciseVisibilityFields.svelte';
	import ExamSourceField from './ExamSourceField.svelte';
	import type { ExamPaperOption } from '#lib/exercises/exam-papers.ts';
	import { hasEnglishStatement } from '#lib/exercises/translation-draft.ts';
	import LaTeXImportDialog from './LaTeXImportDialog.svelte';
	import GenericFunctionInput from './GenericFunctionInput.svelte';
	import ExerciseLevelField from './ExerciseLevelField.svelte';
	import ExerciseLevelWarning from './ExerciseLevelWarning.svelte';
	import TagBadgeSelector from '#lib/components/TagBadgeSelector.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { Database } from '#lib/types/database.ts';
	import type { SupabaseClient } from '@supabase/supabase-js';
	import type { TranspileWarning } from '#lib/ubumark/importers/latex/index.ts';
	import type { GradeCode } from '#lib/types/grades.ts';
	import type {
		ExerciseResource,
		ExerciseVariation,
		SharedExerciseDefaults,
		Exercise,
		ExerciseCategory,
		ExerciseFormat
	} from '#lib/exercises/types.ts';
	import { EXERCISE_CATEGORIES, EXERCISE_FORMATS } from '#lib/exercises/types.ts';
	import { asExerciseCategory, asExerciseFormat } from '#lib/types/exercise-row.ts';
	import type { Variable } from '#lib/ubumark/index.ts';
	import { Save, Loader2 } from '@lucide/svelte';
	import { provideCapitalPairs } from '#lib/components/markdown/content-capital-pairs.ts';
	import { OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE } from '#lib/exercises/off-programme.ts';
	import { exerciseCapitalPairs } from '#lib/questions/capital-pairs.ts';

	type ExerciseInsert = Database['public']['Tables']['exercises']['Insert'];

	interface Props {
		exercise?: Exercise;
		onsubmit: (data: Partial<ExerciseInsert>) => void | Promise<void>;
		submitting?: boolean;
		supabase?: SupabaseClient;
		userId?: string;
		/** Initial variation label to select (from URL) */
		initialVariation?: string;
		/** Callback when variation tab changes */
		onvariationchange?: (label: string) => void;
		/** Sujets d'examen à proposer (ADR 0058) ; absents : la source reste un texte libre */
		examPapers?: ExamPaperOption[];
		/** Examens (Bac, Concours…) pour créer un sujet */
		sourceTypes?: { id: string; name: string }[];
		/** Notions de l'exercice : nomment celles qui n'ont aucun point (niveau calculé) */
		notions?: { node_id: string; label: string }[];
		/** Note du prof sur un exercice hors programme, lue à part de l'exercice */
		offProgrammeNote?: string | null;
	}

	let {
		exercise = undefined,
		onsubmit,
		submitting = false,
		supabase,
		userId,
		initialVariation,
		onvariationchange,
		examPapers = undefined,
		sourceTypes = [],
		notions = [],
		offProgrammeNote = null
	}: Props = $props();

	// Snapshot of the initial exercise prop for $state initializers below.
	// svelte-ignore state_referenced_locally
	const initialExercise = exercise;

	// Form state
	let title = $state(initialExercise?.title || '');
	// Titre des fiches en anglais ; vide = le titre français y est imprimé
	const storedEnglishTitle = initialExercise?.translations?.en?.title;
	let englishTitle = $state(typeof storedEnglishTitle === 'string' ? storedEnglishTitle : '');
	let slug = $state(initialExercise?.slug || '');
	let source = $state(initialExercise?.source || '');
	// svelte-ignore state_referenced_locally
	let papers = $state<ExamPaperOption[]>(examPapers ?? []);
	let examPaperId = $state<string | null>(initialExercise?.exam_paper_id ?? null);
	let examExerciseNumber = $state<number | null>(initialExercise?.exam_exercise_number ?? null);
	// La page passe la ligne brute : une catégorie inconnue se lit `technique`
	// (ADR 0058), sinon le menu resterait vide et l'API refuserait l'enregistrement
	let category = $state<ExerciseCategory | ''>(
		initialExercise?.category ? asExerciseCategory(initialExercise.category) : ''
	);
	let format = $state<ExerciseFormat>(asExerciseFormat(initialExercise?.format));
	let tags = $state<string[]>(initialExercise?.tags || []);
	let topic = $state(initialExercise?.topic || '');
	// Aperçus des versions : sens de `AB` selon le thème saisi (Q-J), comme à l'affichage
	provideCapitalPairs(() => exerciseCapitalPairs(topic));
	// Niveau calculé (ADR 0058) : lu, jamais saisi ; « Possible aussi en… » à la main.
	// Les niveaux cochés (`grades`) ne sont plus envoyés : la base les garde tels quels.
	let extraGrades = $state<GradeCode[]>(initialExercise?.extra_grades ?? []);
	let level = $derived(exercise?.level ?? null);
	let offProgramme = $state(initialExercise?.off_programme ?? false);
	// svelte-ignore state_referenced_locally
	let offNote = $state(offProgrammeNote ?? '');
	let resources = $state<ExerciseResource[]>(
		(initialExercise?.resources as unknown as ExerciseResource[]) || []
	);
	let isPublic = $state(initialExercise?.is_public ?? false);
	// « Afficher sur Google » : n'a de sens que pour un exercice public
	let searchIndexed = $state(
		(initialExercise?.is_public ?? false) && (initialExercise?.search_indexed ?? false)
	);

	/**
	 * Generic function names for math expression parsing.
	 * Now properly typed via Exercise interface from #lib/exercises/types.
	 */
	let genericFunctions = $state<string[]>(initialExercise?.generic_functions ?? []);

	/**
	 * Variations are the single source of truth for exercise content.
	 * New exercises start with a single empty 'guided' variation.
	 * Existing exercises must have variations (legacy fields are deprecated).
	 */
	// La page passe la ligne de la base sans schéma : une version ancienne ou écrite hors API
	// peut n'avoir pas de `solution_md`, malgré le type. On la lit vide, sinon `.match` /
	// `.trim` font tomber l'éditeur (écart L232) ; `validate()` exige ensuite la correction.
	let variations = $state<ExerciseVariation[]>(
		initialExercise?.variations?.map((v) => ({
			...v,
			solution_md: (v.solution_md as string | undefined) ?? ''
		})) ?? [
			{
				label: 'guided',
				statement_md: '',
				solution_md: '',
				hints: []
			}
		]
	);

	/**
	 * Shared defaults for variations (variables, statement, solution fallbacks).
	 * Properly typed via Exercise interface.
	 */
	let shared = $state<SharedExerciseDefaults | undefined>(initialExercise?.shared);

	// Active variation tab - find index from initialVariation label or default to first
	function getInitialTabIndex(): string {
		if (initialVariation) {
			const index = variations.findIndex((v) => v.label === initialVariation);
			if (index !== -1) return String(index);
		}
		return '0';
	}
	let activeVariationTab = $state(getInitialTabIndex());

	// Notify parent when variation tab changes
	$effect(() => {
		const index = parseInt(activeVariationTab);
		if (index >= 0 && index < variations.length) {
			onvariationchange?.(variations[index].label);
		}
	});

	// Collapsible section states
	// Metadata collapsed by default when editing, open when creating
	let metadataOpen = $state(!initialExercise);
	let sharedVariablesOpen = $state(false);
	let resourcesOpen = $state(false);
	let genericFunctionsOpen = $state(false);
	let newSharedVarName = $state('');
	let newSharedVarExpression = $state('');

	// Simple dirty state tracking - activates on any user modification
	let isDirty = $state(false);

	// Mark form as dirty (called by input handlers)
	function markDirty() {
		isDirty = true;
	}

	// Reset dirty state after successful save
	function resetDirty() {
		isDirty = false;
	}

	// Image counter for slug-based naming
	// Count existing images in all variations to initialize counter
	function countExistingImages(): number {
		let count = 0;
		const imageRegex = /!\[.*?\]\(.*?\)/g;
		for (const v of variations) {
			count += (v.statement_md.match(imageRegex) || []).length;
			count += (v.solution_md.match(imageRegex) || []).length;
			count += (v.answers_md?.match(imageRegex) || []).length;
		}
		return count;
	}
	let imageCounter = $state(countExistingImages() + 1);

	/**
	 * Get the next image number for this exercise and increment the counter
	 */
	function getNextImageNumber(): number {
		return imageCounter++;
	}

	// Slug generation state
	let isGeneratingSlug = $state(false);

	/**
	 * Ensure slug exists - generates one via API if needed
	 * Called before image upload to ensure proper naming
	 */
	async function ensureSlugExists(): Promise<string | undefined> {
		// Already have a slug
		if (slug) return slug;

		// Already generating
		if (isGeneratingSlug) return undefined;

		isGeneratingSlug = true;
		try {
			const response = await fetch('/api/exercises/generate-slug', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ topic: topic || undefined })
			});

			if (!response.ok) {
				console.error('Failed to generate slug:', await response.text());
				return undefined;
			}

			const data = await response.json();
			slug = data.slug;
			return slug;
		} catch (err) {
			console.error('Error generating slug:', err);
			return undefined;
		} finally {
			isGeneratingSlug = false;
		}
	}

	/**
	 * Reference to the form element for programmatic submission (Ctrl+S).
	 * Using bind:this instead of document.querySelector for Svelte-idiomatic approach.
	 */
	let formElement: HTMLFormElement | undefined = $state();

	/**
	 * Keyboard shortcuts handler (Ctrl+S / Cmd+S to save).
	 * Triggers form submission via the bound form reference.
	 */
	function handleKeydown(e: KeyboardEvent) {
		if ((e.ctrlKey || e.metaKey) && e.key === 's') {
			e.preventDefault();
			if (!submitting && formElement) {
				formElement.requestSubmit();
			}
		}
	}

	// LaTeX import state
	let latexImportOpen = $state(false);

	// Validation
	let errors = $state<Record<string, string>>({});

	/**
	 * Get display label for a variation
	 */
	function getVariationDisplayLabel(variation: ExerciseVariation): string {
		switch (variation.label) {
			case 'guided':
				return 'Guidée';
			case 'intermediate':
				return 'Intermédiaire';
			case 'autonomous':
				return 'Autonome';
			case 'custom':
				return 'Personnalisée';
			default:
				return variation.label;
		}
	}

	/**
	 * Add a new variation
	 */
	function addVariation() {
		if (variations.length >= 10) {
			toaster.warning('10 niveaux de guidage au plus');
			return;
		}

		const newVariation: ExerciseVariation = {
			label: 'intermediate',
			statement_md: '',
			solution_md: '',
			hints: []
		};

		variations = [...variations, newVariation];
		activeVariationTab = String(variations.length - 1);
		toaster.success('Niveau de guidage ajouté');
	}

	/**
	 * Remove a variation
	 */
	function removeVariation(index: number) {
		if (variations.length <= 1) {
			toaster.warning('Il faut au moins un niveau de guidage');
			return;
		}

		variations = variations.filter((_, i) => i !== index);

		// Adjust active tab if needed
		const currentIndex = parseInt(activeVariationTab);
		if (currentIndex >= variations.length) {
			activeVariationTab = String(variations.length - 1);
		} else if (currentIndex > index) {
			activeVariationTab = String(currentIndex - 1);
		}
	}

	/**
	 * Duplicate a variation
	 */
	function duplicateVariation(index: number) {
		if (variations.length >= 10) {
			toaster.warning('10 niveaux de guidage au plus');
			return;
		}

		const source = variations[index];
		const duplicate: ExerciseVariation = {
			label: source.label,
			statement_md: source.statement_md,
			solution_md: source.solution_md,
			// Réponses seules : facultatives, absentes par défaut
			answers_md: source.answers_md,
			variables: source.variables ? [...source.variables.map((v) => ({ ...v }))] : undefined,
			hints: source.hints ? [...source.hints.map((h) => ({ ...h }))] : undefined,
			// The translation follows its statement: duplicating a translated
			// variation must not silently produce a French-only one.
			translations: source.translations ? $state.snapshot(source.translations) : undefined
		};

		// Insert the duplicate after the source
		const newVariations = [...variations];
		newVariations.splice(index + 1, 0, duplicate);
		variations = newVariations;

		// Switch to the new duplicate
		activeVariationTab = String(index + 1);
		toaster.success('Niveau de guidage dupliqué');
	}

	/**
	 * Add shared variable
	 */
	function addSharedVariable() {
		if (!newSharedVarName.trim() || !newSharedVarExpression.trim()) return;

		const newVar: Variable = {
			name: newSharedVarName.trim(),
			expression: newSharedVarExpression.trim()
		};

		if (!shared) {
			shared = { variables: [newVar] };
		} else {
			shared.variables = [...(shared.variables ?? []), newVar];
		}

		// Reset form
		newSharedVarName = '';
		newSharedVarExpression = '';
	}

	/**
	 * Remove shared variable
	 */
	function removeSharedVariable(index: number) {
		if (!shared?.variables) return;
		shared.variables = shared.variables.filter((_, i) => i !== index);
		if (shared.variables.length === 0) {
			shared.variables = undefined;
		}
	}

	/**
	 * Validate form
	 */
	function validate(): boolean {
		errors = {};

		// Validate each variation
		for (let i = 0; i < variations.length; i++) {
			const v = variations[i];
			if (!v.statement_md.trim()) {
				errors[`variation_${i}_statement`] = `L’énoncé du niveau de guidage ${i + 1} est requis`;
			}
			if (!v.solution_md.trim()) {
				errors[`variation_${i}_solution`] = `La solution du niveau de guidage ${i + 1} est requise`;
			}
		}

		if (!category) {
			errors.category = 'La catégorie est requise';
		}

		if (examPaperId && !examExerciseNumber) {
			errors.examExerciseNumber = 'Donne le numéro de l’exercice dans son sujet';
			toaster.error(errors.examExerciseNumber);
		}

		if (offProgramme && extraGrades.length === 0) {
			errors.extraGrades = OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE;
			metadataOpen = true;
			toaster.error(errors.extraGrades);
		}

		// Validate slug format if provided
		if (slug.trim()) {
			const slugRegex = /^[a-z0-9][a-z0-9-]*[a-z0-9]$/;
			if (slug.length < 3) {
				errors.slug = 'Le slug doit contenir au moins 3 caractères';
			} else if (slug.length > 100) {
				errors.slug = 'Le slug ne peut pas dépasser 100 caractères';
			} else if (!slugRegex.test(slug)) {
				errors.slug = 'Format invalide (minuscules, chiffres et tirets uniquement)';
			}
		}

		return Object.keys(errors).length === 0;
	}

	/**
	 * Handle form submission
	 */
	async function handleSubmit(e: SubmitEvent) {
		e.preventDefault();

		if (!validate()) {
			// If there are variation errors, show toast and switch to first problematic tab
			const variationErrorKeys = Object.keys(errors).filter((k) => k.startsWith('variation_'));
			if (variationErrorKeys.length > 0) {
				const firstErrorKey = variationErrorKeys[0];
				const match = firstErrorKey.match(/variation_(\d+)/);
				if (match) {
					activeVariationTab = match[1];
				}
				toaster.error('Corrige les erreurs dans les niveaux de guidage');
			}
			return;
		}

		// Prepare data based on mode
		const data: Partial<ExerciseInsert> & {
			generic_functions?: string[] | null;
			variations?: ExerciseVariation[] | null;
			shared?: SharedExerciseDefaults | null;
			tags?: string[] | null;
			off_programme_note?: string | null;
		} = {
			title: title.trim() || null,
			// null efface la traduction : le titre français reprend sa place
			translations: englishTitle.trim() ? { en: { title: englishTitle.trim() } } : null,
			slug: slug.trim() || null,
			source: source.trim() || null,
			// Avec un sujet, la base réécrit `source` d'après lui
			...(examPapers
				? {
						exam_paper_id: examPaperId,
						exam_exercise_number: examPaperId ? examExerciseNumber : null
					}
				: {}),
			category: category as ExerciseCategory,
			format,
			tags,
			topic: topic.trim() || null,
			extra_grades: extraGrades,
			off_programme: offProgramme,
			off_programme_note: offProgramme ? offNote.trim() || null : null,
			resources: (resources.length > 0 ? resources : null) as ExerciseInsert['resources'],
			generic_functions: genericFunctions.length > 0 ? genericFunctions : null,
			is_public: isPublic,
			search_indexed: isPublic && searchIndexed
		};

		// Always use variations - they are the single source of truth
		// Legacy statement_md/solution_md fields are no longer saved
		data.variations = variations;
		data.shared =
			shared && (shared.variables?.length || shared.statement_md || shared.solution_md)
				? shared
				: undefined;

		await onsubmit(data);
		// Reset dirty state after successful save
		// Note: The parent component should handle errors before we get here
		resetDirty();
	}

	/**
	 * Handle LaTeX import
	 */
	function handleLatexImport(result: {
		statement: string;
		solution: string | null;
		warnings: TranspileWarning[];
	}) {
		const currentIndex = parseInt(activeVariationTab);
		const currentVariation = variations[currentIndex];

		const hasExistingStatement = currentVariation?.statement_md.trim().length > 0;
		const hasExistingSolution = currentVariation?.solution_md.trim().length > 0;

		if (hasExistingStatement || hasExistingSolution) {
			const confirmMsg = 'Le contenu existant de ce niveau de guidage sera remplacé. Continuer ?';
			if (!confirm(confirmMsg)) {
				return;
			}
		}

		// Update current variation
		variations[currentIndex] = {
			...currentVariation,
			statement_md: result.statement,
			solution_md: result.solution ?? currentVariation.solution_md
		};

		// Close dialog
		latexImportOpen = false;

		// Show success toast with warning count if any
		if (result.warnings.length > 0) {
			const errorCount = result.warnings.filter((w) => w.severity === 'error').length;
			const warningCount = result.warnings.filter((w) => w.severity === 'warning').length;

			if (errorCount > 0) {
				toaster.warning(
					`Contenu importe avec ${errorCount} erreur${errorCount > 1 ? 's' : ''} et ${warningCount} avertissement${warningCount > 1 ? 's' : ''}. Verifiez le contenu.`
				);
			} else if (warningCount > 0) {
				toaster.info(
					`Contenu importe avec ${warningCount} avertissement${warningCount > 1 ? 's' : ''}. Verifiez le contenu.`
				);
			}
		} else {
			toaster.success('Contenu LaTeX importe avec succes');
		}
	}
</script>

<!-- Keyboard shortcuts handler -->
<svelte:window onkeydown={handleKeydown} />

<!-- Header with LaTeX import button (only for new exercises) -->
<div class="mb-6 flex items-center justify-between">
	{#if !exercise}
		<Button variant="outline" onclick={() => (latexImportOpen = true)}>
			<svg
				class="mr-2 h-4 w-4"
				fill="none"
				stroke="currentColor"
				viewBox="0 0 24 24"
				xmlns="http://www.w3.org/2000/svg"
			>
				<path
					stroke-linecap="round"
					stroke-linejoin="round"
					stroke-width="2"
					d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
				/>
			</svg>
			Import LaTeX
		</Button>
	{/if}
</div>

<form bind:this={formElement} onsubmit={handleSubmit} class="space-y-6 pb-20">
	<!-- Pas de niveau calculé (ADR 0058) : visible même métadonnées repliées -->
	<ExerciseLevelWarning
		{level}
		{offProgramme}
		notionLabel={(id) => notions.find((n) => n.node_id === id)?.label}
	/>

	<!-- Metadata (collapsible, closed by default when editing) -->
	<Collapsible.Root bind:open={metadataOpen}>
		<Card.Root>
			<Collapsible.Trigger>
				{#snippet child({ props })}
					<Card.Header class="cursor-pointer py-3" {...props}>
						<div class="flex items-center justify-between">
							<div>
								<Card.Title>Métadonnées</Card.Title>
								{#if !metadataOpen && title}
									<Card.Description class="mt-1 truncate">{title}</Card.Description>
								{/if}
							</div>
							<span
								class="text-muted-foreground transition-transform"
								class:rotate-180={metadataOpen}
							>
								&#9660;
							</span>
						</div>
					</Card.Header>
				{/snippet}
			</Collapsible.Trigger>
			<Collapsible.Content>
				<Card.Content class="space-y-4 pt-0">
					<!-- Title & Source -->
					<div class="grid gap-4 md:grid-cols-2">
						<div class="space-y-2">
							<Label for="title">Titre</Label>
							<Input
								id="title"
								type="text"
								placeholder="Ex. : Équations du premier degré"
								bind:value={title}
							/>
						</div>
						<div class="space-y-2">
							<Label for="english-title">Titre en anglais</Label>
							<Input
								id="english-title"
								type="text"
								placeholder="Ex: Linear equations"
								bind:value={englishTitle}
							/>
							<p class="text-xs text-muted-foreground">
								Imprimé dans les fiches en anglais ; vide, c’est le titre français.
							</p>
						</div>
						{#if !examPapers}
							<div class="space-y-2">
								<Label for="source">Source</Label>
								<Input
									id="source"
									type="text"
									placeholder="Ex: Livre de 3eme, p. 42"
									bind:value={source}
								/>
							</div>
						{/if}
					</div>

					{#if examPapers}
						<ExamSourceField
							bind:papers
							{sourceTypes}
							bind:paperId={examPaperId}
							bind:exerciseNumber={examExerciseNumber}
							bind:source
							onchange={markDirty}
						/>
					{/if}

					<!-- Catégorie, format, slug et thème -->
					<div class="grid gap-4 md:grid-cols-4">
						<div class="space-y-2">
							<Label for="category">
								Catégorie <span class="text-destructive">*</span>
							</Label>
							<MySelect
								type="single"
								value={category}
								onValueChange={(v) => {
									category = v as ExerciseCategory;
									markDirty();
								}}
								items={EXERCISE_CATEGORIES}
								placeholder="Sélectionnez une catégorie…"
							/>
							{#if errors.category}
								<p class="text-sm text-destructive">{errors.category}</p>
							{/if}
						</div>

						<div class="space-y-2">
							<Label for="format">Format</Label>
							<MySelect
								type="single"
								value={format}
								onValueChange={(v) => {
									format = v as ExerciseFormat;
									markDirty();
								}}
								items={EXERCISE_FORMATS}
							/>
						</div>

						<div class="space-y-2">
							<Label for="slug">Slug</Label>
							<Input
								id="slug"
								type="text"
								placeholder="Ex: algebre-equations-k8m2n4"
								bind:value={slug}
								disabled={!!slug}
								class="font-mono text-sm {slug ? 'bg-muted' : ''}"
							/>
							{#if errors.slug}
								<p class="text-sm text-destructive">{errors.slug}</p>
							{/if}
						</div>

						<div class="space-y-2">
							<Label for="topic">Thème</Label>
							<Input id="topic" type="text" placeholder="Ex. : Algèbre" bind:value={topic} />
						</div>
					</div>

					<!-- Tags & Grade Levels -->
					<div class="grid gap-4 md:grid-cols-2">
						<div class="space-y-2">
							<Label>Tags</Label>
							<TagBadgeSelector
								kind="exercise"
								bind:value={tags}
								placeholder="Ajouter des tags"
								maxSelections={20}
							/>
						</div>

						<ExerciseLevelField
							{level}
							saved={!!exercise?.id}
							bind:extraGrades
							bind:offProgramme
							bind:note={offNote}
							error={errors.extraGrades}
							onchange={markDirty}
						/>
					</div>

					<!-- Visibilité : publique, puis « Afficher sur Google » -->
					<ExerciseVisibilityFields bind:isPublic bind:searchIndexed onchange={markDirty} />
				</Card.Content>
			</Collapsible.Content>
		</Card.Root>
	</Collapsible.Root>

	<!-- Variations Editor -->
	<Card.Root>
		<Card.Header>
			<Card.Title>Niveaux de guidage</Card.Title>
		</Card.Header>
		<Card.Content>
			<Tabs.Root bind:value={activeVariationTab}>
				<!-- Sticky tabs bar -->
				<div class="sticky top-0 z-10 mb-4 flex items-center gap-2 bg-card py-2">
					<Tabs.List class="flex-wrap">
						{#each variations as variation, index (index)}
							<Tabs.Trigger value={String(index)} class="relative pr-8">
								{getVariationDisplayLabel(variation)}
								{#if hasEnglishStatement(variation.translations)}
									<span
										class="ml-1.5 rounded border border-border px-1 text-[10px] leading-tight text-muted-foreground"
										title="Version anglaise disponible">EN</span
									>
								{/if}
								{#if variations.length > 1}
									<span
										role="button"
										tabindex="0"
										onclick={(e) => {
											e.stopPropagation();
											removeVariation(index);
										}}
										onkeydown={(e) => {
											if (e.key === 'Enter' || e.key === ' ') {
												e.preventDefault();
												e.stopPropagation();
												removeVariation(index);
											}
										}}
										class="absolute top-1/2 right-1 -translate-y-1/2 cursor-pointer rounded-full p-0.5 text-muted-foreground hover:bg-destructive/20 hover:text-destructive"
										title="Supprimer ce niveau de guidage"
									>
										<svg class="h-3 w-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
											<path
												stroke-linecap="round"
												stroke-linejoin="round"
												stroke-width="2"
												d="M6 18L18 6M6 6l12 12"
											/>
										</svg>
									</span>
								{/if}
							</Tabs.Trigger>
						{/each}
					</Tabs.List>
					<Button
						type="button"
						variant="outline"
						size="sm"
						onclick={() => duplicateVariation(parseInt(activeVariationTab))}
						disabled={variations.length >= 10}
						title="Dupliquer le niveau de guidage affiché"
					>
						<svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
							<path
								stroke-linecap="round"
								stroke-linejoin="round"
								stroke-width="2"
								d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"
							/>
						</svg>
					</Button>
					<Button
						type="button"
						variant="outline"
						size="sm"
						onclick={addVariation}
						disabled={variations.length >= 10}
						title="Ajouter un niveau de guidage vide"
					>
						+
					</Button>
				</div>

				{#each variations as _, index (index)}
					<Tabs.Content value={String(index)}>
						{#if errors[`variation_${index}_statement`] || errors[`variation_${index}_solution`]}
							<div class="mb-4 rounded-md border border-destructive bg-destructive/10 p-3">
								{#if errors[`variation_${index}_statement`]}
									<p class="text-sm text-destructive">{errors[`variation_${index}_statement`]}</p>
								{/if}
								{#if errors[`variation_${index}_solution`]}
									<p class="text-sm text-destructive">{errors[`variation_${index}_solution`]}</p>
								{/if}
							</div>
						{/if}
						<BareGreekWarning variation={variations[index]} />
						<VariationEditor
							bind:variation={variations[index]}
							{supabase}
							{userId}
							{genericFunctions}
							imageSlug={slug || undefined}
							{getNextImageNumber}
							{ensureSlugExists}
							onchange={markDirty}
						/>
					</Tabs.Content>
				{/each}
			</Tabs.Root>
		</Card.Content>
	</Card.Root>

	<!-- Shared Variables (collapsible) -->
	<Collapsible.Root bind:open={sharedVariablesOpen}>
		<Card.Root>
			<Collapsible.Trigger>
				{#snippet child({ props })}
					<Card.Header class="cursor-pointer" {...props}>
						<div class="flex items-center justify-between">
							<div>
								<Card.Title>
									Variables partagées
									{#if shared?.variables && shared.variables.length > 0}
										<span class="ml-2 text-sm font-normal text-muted-foreground">
											({shared.variables.length})
										</span>
									{/if}
								</Card.Title>
								<Card.Description>Variables communes à toutes les variations</Card.Description>
							</div>
							<span
								class="text-muted-foreground transition-transform"
								class:rotate-180={sharedVariablesOpen}
							>
								&#9660;
							</span>
						</div>
					</Card.Header>
				{/snippet}
			</Collapsible.Trigger>
			<Collapsible.Content>
				<Card.Content class="space-y-4">
					<!-- Existing shared variables -->
					{#if shared?.variables && shared.variables.length > 0}
						<div class="space-y-2">
							{#each shared.variables as variable, index (index)}
								<div class="flex items-center gap-2 rounded-md border bg-muted/50 p-2 text-sm">
									<code class="rounded bg-background px-2 py-1 font-mono text-xs">
										{variable.name}
									</code>
									<span class="text-muted-foreground">=</span>
									<code class="flex-1 truncate font-mono text-xs">
										{variable.expression}
									</code>
									<Button
										type="button"
										variant="ghost"
										size="sm"
										onclick={() => removeSharedVariable(index)}
										class="h-8 w-8 p-0 text-destructive hover:text-destructive"
									>
										x
									</Button>
								</div>
							{/each}
						</div>
					{/if}

					<!-- Add shared variable form -->
					<div class="flex gap-2">
						<Input
							type="text"
							placeholder="nom"
							bind:value={newSharedVarName}
							class="h-9 w-24 font-mono text-xs"
						/>
						<span class="flex items-center text-muted-foreground">=</span>
						<Input
							type="text"
							placeholder={'expression (ex: {{1..10}})'}
							bind:value={newSharedVarExpression}
							class="h-9 flex-1 font-mono text-xs"
						/>
						<Button
							type="button"
							variant="outline"
							size="sm"
							onclick={addSharedVariable}
							disabled={!newSharedVarName.trim() || !newSharedVarExpression.trim()}
						>
							+
						</Button>
					</div>

					<p class="text-xs text-muted-foreground">
						Ces variables sont resolues avant celles des variations. Les variations peuvent les
						surcharger.
					</p>
				</Card.Content>
			</Collapsible.Content>
		</Card.Root>
	</Collapsible.Root>

	<!-- Resources (collapsible) -->
	<Collapsible.Root bind:open={resourcesOpen}>
		<Card.Root>
			<Collapsible.Trigger>
				{#snippet child({ props })}
					<Card.Header class="cursor-pointer" {...props}>
						<div class="flex items-center justify-between">
							<div>
								<Card.Title>
									Ressources complementaires
									{#if resources.length > 0}
										<span class="ml-2 text-sm font-normal text-muted-foreground">
											({resources.length})
										</span>
									{/if}
								</Card.Title>
								<Card.Description>
									Ajoutez des liens vers des vidéos, documents PDF, fichiers GeoGebra ou autres
									ressources utiles.
								</Card.Description>
							</div>
							<span
								class="text-muted-foreground transition-transform"
								class:rotate-180={resourcesOpen}
							>
								&#9660;
							</span>
						</div>
					</Card.Header>
				{/snippet}
			</Collapsible.Trigger>
			<Collapsible.Content>
				<Card.Content>
					<ExerciseResourceEditor bind:resources />
				</Card.Content>
			</Collapsible.Content>
		</Card.Root>
	</Collapsible.Root>

	<!-- Advanced: Generic Functions (collapsible) -->
	<Collapsible.Root bind:open={genericFunctionsOpen}>
		<Card.Root>
			<Collapsible.Trigger>
				{#snippet child({ props })}
					<Card.Header class="cursor-pointer" {...props}>
						<div class="flex items-center justify-between">
							<div>
								<Card.Title>
									Fonctions génériques
									{#if genericFunctions.length > 0}
										<span class="ml-2 text-sm font-normal text-muted-foreground">
											({genericFunctions.length})
										</span>
									{/if}
								</Card.Title>
								<Card.Description>
									Définissez quels identifiants doivent être reconnus comme des fonctions dans les
									expressions mathématiques. Utile pour les dérivées (<code class="text-xs"
										>P'(x)</code
									>) et fonctions personnalisées.
								</Card.Description>
							</div>
							<span
								class="text-muted-foreground transition-transform"
								class:rotate-180={genericFunctionsOpen}
							>
								&#9660;
							</span>
						</div>
					</Card.Header>
				{/snippet}
			</Collapsible.Trigger>
			<Collapsible.Content>
				<Card.Content>
					<GenericFunctionInput bind:value={genericFunctions} />
				</Card.Content>
			</Collapsible.Content>
		</Card.Root>
	</Collapsible.Root>

	<!-- Actions -->
	<div class="flex justify-end gap-4">
		<Button type="button" variant="outline" href="/dashboard/teacher/contenu/exercices"
			>{lore.actions.cancel}</Button
		>
		<Button type="submit" disabled={submitting}>
			{submitting
				? 'Enregistrement…'
				: exercise
					? 'Mettre à jour'
					: `Créer la ${lore.learning.exercise}`}
		</Button>
	</div>
</form>

<!-- Floating Action Button (FAB) for save - always visible -->
<button
	type="button"
	onclick={() => {
		const form = document.querySelector('form');
		if (form) form.requestSubmit();
	}}
	disabled={submitting}
	title={isDirty ? 'Modifications non sauvegardees - Ctrl+S' : 'Enregistrer - Ctrl+S'}
	class="fixed right-6 bottom-6 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-lg transition-all hover:bg-primary/90 hover:shadow-xl focus:ring-2 focus:ring-primary focus:ring-offset-2 focus:outline-none disabled:opacity-50"
>
	{#if submitting}
		<Loader2 class="h-6 w-6 animate-spin" />
	{:else}
		<Save class="h-6 w-6" />
	{/if}
	<!-- Dirty indicator dot -->
	{#if isDirty && !submitting}
		<span
			class="absolute -top-1 -right-1 h-4 w-4 rounded-full border-2 border-background bg-orange-500"
		></span>
	{/if}
</button>

<!-- LaTeX Import Dialog (only for new exercises) -->
{#if !exercise}
	<LaTeXImportDialog bind:open={latexImportOpen} onImport={handleLatexImport} />
{/if}
