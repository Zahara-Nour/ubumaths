<!--
	RiddleForm Component
	====================
	Form for creating and editing math riddles/enigmas

	Features:
	- Title, genre, difficulty inputs
	- Rich text editors for statement and correction (ubumark)
	- Image upload (optional)
	- Automatic validation configuration (Phase 2)
	- Draft/published status
	- Preview mode

	Props:
	- riddle: DbRiddle | null - Existing riddle for edit mode
	- onSubmit: (data) => void - Callback for form submission
	- onCancel: () => void - Callback for cancel action
	- loading: boolean - Form submission state
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import type {
		DbRiddle,
		CreateRiddleData,
		RiddleDifficulty,
		AnswerConfig
	} from '#lib/types/riddle.ts';
	import { calculateGidouilles } from '#lib/types/riddle.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import RichTextEditor from '#lib/components/rich-text/RichTextEditor.svelte';
	import AnswerConfigEditor from '#lib/components/riddles/AnswerConfigEditor.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { Lightbulb, Image as ImageIcon, Save, X } from '@lucide/svelte';

	// Props
	interface Props {
		riddle?: DbRiddle | null;
		onSubmit: (data: CreateRiddleData) => void;
		onCancel: () => void;
		loading?: boolean;
	}

	const DIFFICULTY_ITEMS: { value: string; label: string }[] = [
		{ value: '1', label: 'Facile (1)' },
		{ value: '2', label: 'Moyen (2)' },
		{ value: '3', label: 'Difficile (3)' }
	];

	const STATUS_ITEMS = [
		{ value: 'draft', label: 'Brouillon' },
		{ value: 'published', label: 'Publiée' }
	];

	let { riddle = null, onSubmit, onCancel, loading = false }: Props = $props();

	// Snapshot of the initial riddle prop for $state initializers below.
	// svelte-ignore state_referenced_locally
	const initialRiddle = riddle;

	/** Valeur de la liste « Difficulté » → difficulté (1 par défaut). */
	function toDifficulty(value: string): RiddleDifficulty {
		if (value === '2') return 2;
		if (value === '3') return 3;
		return 1;
	}

	// ============================================================================
	// FORM STATE
	// ============================================================================

	let title = $state(initialRiddle?.title || '');
	let genre = $state(initialRiddle?.genre || '');
	let difficulty = $state<RiddleDifficulty>(initialRiddle?.difficulty || 1);
	// Énoncé et correction sont écrits en ubumark (chantier cahier-ubumark) : la liaison
	// `markdownValue` ne sert qu'à activer le bouton ; le texte envoyé est lu dans chaque
	// éditeur à l'envoi (`editorText`), la liaison attendant 150 ms après la dernière frappe.
	let statement = $state(initialRiddle?.statement || '');
	let correction = $state(initialRiddle?.correction || '');
	let statementEditor: ReturnType<typeof RichTextEditor> | null = $state(null);
	let correctionEditor: ReturnType<typeof RichTextEditor> | null = $state(null);
	let imageUrl = $state(initialRiddle?.image_url || '');
	let answerConfig = $state<AnswerConfig | null>(initialRiddle?.answer || null);
	let status = $state<'draft' | 'published'>(initialRiddle?.status || 'draft');

	// Genre suggestions (common math topics)
	const genreSuggestions = [
		'Logique',
		'Géométrie',
		'Algèbre',
		'Arithmétique',
		'Probabilités',
		'Calcul',
		'Énigme classique',
		'Problème ouvert'
	];

	// ============================================================================
	// COMPUTED
	// ============================================================================

	const isValid = $derived(
		title.trim().length > 0 && statement.trim().length > 0 && correction.trim().length > 0
	);

	const gidouillesPreview = $derived({
		first: calculateGidouilles(difficulty, 1),
		second: calculateGidouilles(difficulty, 2),
		third: calculateGidouilles(difficulty, 3)
	});

	// ============================================================================
	// HANDLERS
	// ============================================================================

	/**
	 * Le texte d'un éditeur à l'envoi, ou `fallback` (le contenu chargé) tant que
	 * l'éditeur n'est pas créé : `getMarkdown()` rendrait alors `''`, et un clic
	 * sur « Enregistrer » pendant le chargement effacerait l'énoncé.
	 */
	function editorText(ref: ReturnType<typeof RichTextEditor> | null, fallback: string): string {
		return ref?.isReady() ? ref.getMarkdown() : fallback;
	}

	function handleSubmit() {
		if (!isValid || loading) return;

		// `isValid` lit la liaison (150 ms de retard) : un champ vidé juste avant le
		// clic n'est vu qu'ici.
		const sentStatement = editorText(statementEditor, statement).trim();
		const sentCorrection = editorText(correctionEditor, correction).trim();
		if (!sentStatement || !sentCorrection) return;

		const data: CreateRiddleData = {
			title: title.trim(),
			genre: genre.trim() || undefined,
			difficulty,
			statement: sentStatement,
			correction: sentCorrection,
			image_url: imageUrl.trim() || undefined,
			answer: answerConfig || undefined,
			status
		};

		onSubmit(data);
	}
</script>

<form
	onsubmit={(e) => {
		e.preventDefault();
		handleSubmit();
	}}
	class="space-y-6"
>
	<!-- Header Card -->
	<Card.Root>
		<Card.Header>
			<div class="flex items-center gap-2">
				<Lightbulb class="h-5 w-5 text-primary" />
				<Card.Title>{riddle ? 'Modifier' : 'Créer'} une énigme</Card.Title>
			</div>
			<Card.Description>
				{riddle
					? 'Modifiez les informations de cette énigme'
					: `Créez une nouvelle énigme mathématique pour vos ${lore.entities.student}s`}
			</Card.Description>
		</Card.Header>

		<Card.Content class="space-y-4">
			<!-- Title -->
			<div class="space-y-2">
				<Label for="title">Titre de l'énigme *</Label>
				<Input id="title" bind:value={title} maxlength={100} required />
				<p class="text-xs text-muted-foreground">{title.length}/100 caractères</p>
			</div>

			<!-- Genre and Difficulty Row -->
			<div class="grid gap-4 sm:grid-cols-2">
				<!-- Genre -->
				<div class="space-y-2">
					<Label for="genre">Genre (optionnel)</Label>
					<Input id="genre" bind:value={genre} list="genre-suggestions" />
					<datalist id="genre-suggestions">
						{#each genreSuggestions as suggestion (suggestion)}
							<option value={suggestion}></option>
						{/each}
					</datalist>
				</div>

				<!-- Difficulty -->
				<div class="space-y-2">
					<Label>Difficulté *</Label>
					<MySelect
						type="single"
						value={String(difficulty)}
						items={DIFFICULTY_ITEMS}
						onValueChange={(value) => (difficulty = toDifficulty(value))}
						triggerAriaLabel="Difficulté : {DIFFICULTY_ITEMS[difficulty - 1].label}"
					/>
				</div>
			</div>

			<!-- Gidouilles Preview -->
			<div class="rounded-lg border bg-muted/50 p-3">
				<p class="mb-2 text-sm font-medium">Récompenses (gidouilles dégressives):</p>
				<div class="flex flex-wrap gap-2">
					<Badge variant="outline" class="bg-green-50 dark:bg-green-950">
						1ère tentative: {gidouillesPreview.first}
					</Badge>
					<Badge variant="outline" class="bg-yellow-50 dark:bg-yellow-950">
						2ème tentative: {gidouillesPreview.second}
					</Badge>
					<Badge variant="outline" class="bg-orange-50 dark:bg-orange-950">
						3ème+ tentatives: {gidouillesPreview.third}
					</Badge>
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Statement Card -->
	<Card.Root>
		<Card.Header>
			<Card.Title>Énoncé *</Card.Title>
			<Card.Description>
				Le problème ou la question posée aux {lore.entities.student}s (supporte le rich text et
				LaTeX)
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<RichTextEditor bind:this={statementEditor} bind:markdownValue={statement} />
		</Card.Content>
	</Card.Root>

	<!-- Correction Card -->
	<Card.Root>
		<Card.Header>
			<Card.Title>Correction *</Card.Title>
			<Card.Description>
				La solution et l'explication (visible uniquement par les {lore.entities.teacher}s)
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<RichTextEditor bind:this={correctionEditor} bind:markdownValue={correction} />
		</Card.Content>
	</Card.Root>

	<!-- Optional Image Card -->
	<Card.Root>
		<Card.Header>
			<div class="flex items-center gap-2">
				<ImageIcon class="h-4 w-4" />
				<Card.Title class="text-base">Image (optionnel)</Card.Title>
			</div>
			<Card.Description>Ajoutez une image pour illustrer votre énigme</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-2">
			<Label for="image-url">URL de l'image</Label>
			<Input id="image-url" bind:value={imageUrl} type="url" />
			{#if imageUrl}
				<div class="mt-3">
					<p class="mb-2 text-sm font-medium">Aperçu:</p>
					<img
						src={imageUrl}
						alt="Aperçu de l'énigme : {title || 'énigme sans titre'}"
						class="max-h-48 rounded-lg border"
						onerror={() => (imageUrl = '')}
					/>
				</div>
			{/if}
		</Card.Content>
	</Card.Root>

	<!-- Validation Automatique Card -->
	<AnswerConfigEditor config={answerConfig} onChange={(config) => (answerConfig = config)} />

	<!-- Status and Actions -->
	<Card.Root>
		<Card.Content class="pt-6">
			<div class="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
				<!-- Status -->
				<div class="space-y-2">
					<Label>Statut</Label>
					<MySelect
						type="single"
						value={status}
						items={STATUS_ITEMS}
						onValueChange={(value) => (status = value === 'published' ? 'published' : 'draft')}
						triggerClass="select-trigger h-10 w-[200px] rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
						triggerAriaLabel="Statut : {status === 'published' ? 'Publiée' : 'Brouillon'}"
					/>
				</div>

				<!-- Action Buttons -->
				<div class="flex gap-2">
					<Button type="button" variant="outline" onclick={onCancel} disabled={loading}>
						<X class="mr-2 h-4 w-4" />
						Annuler
					</Button>
					<Button type="submit" disabled={!isValid || loading}>
						<Save class="mr-2 h-4 w-4" />
						{loading ? 'Enregistrement...' : riddle ? 'Enregistrer' : "Créer l'énigme"}
					</Button>
				</div>
			</div>
		</Card.Content>
	</Card.Root>
</form>
