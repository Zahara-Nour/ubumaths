<script lang="ts">
	/**
	 * Tuile d'un modèle du panier Automaths
	 *
	 * Décision de David (2026-09-29) : la tuile EST la flash-card de la question
	 * (non interactive, avec son bouton de retournement), sous le titre du
	 * modèle. Modèle retiré (plus publié, ADR 0035 Q7) : la tuile le dit et
	 * propose de le retirer du panier. En dessous : la durée et le nombre de répétitions,
	 * toujours visibles ; leurs boutons − / + n'apparaissent qu'au survol (ou au
	 * focus clavier, ou toujours sur écran tactile). Un clic sur la tuile ne fait
	 * rien : tout est déjà dans la flash-card. Sous la durée : la marque « Durée
	 * sans doute trop courte » à cette durée (prof, chantier `durees-trop-courtes`),
	 * puis la durée observée chez ses élèves, à appliquer (chantier `durees-ajustees`).
	 * Plus de répétitions que de questions différentes (chantier `idees-format`) :
	 * la tuile le dit et propose d'abaisser (une série ne répète jamais une question).
	 * Prof seulement : le choix des variations de la ligne (idée 2), sur la carte.
	 * Chantier `automaths` (2026-11-26) : niveaux et flèches des variations au-dessus
	 * de la carte (`TileCard`, variations choisies seulement) ; corbeille « Retirer
	 * de ma série » entre la durée et les répétitions, sans confirmation.
	 * PR A2 : le prof choisit les variations (et le QCM) sur la carte même, plus de
	 * fenêtre de `VariationPicker` ici.
	 * Répétitions à 0 (David, 2026-12-09) : la tuile reste, atténuée, avec « 0 question :
	 * ignorée » ; seule la corbeille la retire.
	 */
	import { Button } from '#lib/components/ui/button/index.ts';
	import TileCard from '#lib/components/questions/TileCard.svelte';
	import { CATALOGUE_TILE_CARD_HEIGHT } from '#lib/components/questions/tile-card.ts';
	import { Clock, CopyX, Minus, Plus, Repeat, Trash2 } from '@lucide/svelte';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import { convertLegacyLatexToMarkdown } from '#lib/utils/latex-syntax-adapter.ts';
	import { MAX_QUESTION_DELAY_SECONDS, type SeriesItem } from '#lib/validation/series.ts';
	import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
	import type { QuestionTiming } from '#lib/types/evaluation-breakdown.ts';
	import TooShortMark from '#lib/components/series/TooShortMark.svelte';
	import ObservedDelayHint from '#lib/components/series/ObservedDelayHint.svelte';

	// Bornes et pas de la durée (secondes)
	const DELAY_STEP = 5;
	const DELAY_MIN = 5;
	// Celle de la série enregistrée (écart L92)
	const DELAY_MAX = MAX_QUESTION_DELAY_SECONDS;
	const QUANTITY_MAX = 99;

	// Boutons révélés au survol, au focus clavier, et toujours sur écran tactile
	const revealOnHover =
		'opacity-0 transition-opacity duration-200 group-hover:opacity-100 group-focus-within:opacity-100 [@media(hover:none)]:opacity-100';

	let {
		item,
		template,
		instance,
		onIncrementQuantity,
		onDecrementQuantity,
		onUpdateQuantity,
		onUpdateDelay,
		onRemove,
		onUpdateVariations,
		onUpdateChoiceVariations,
		tooShort = null,
		observedDelay = null,
		distinctMax = null
	}: {
		item: SeriesItem;
		/** Absent : le modèle n'est plus publié */
		template?: QuestionTemplate;
		instance?: QuestionInstance;
		onIncrementQuantity: (templateId: string) => void;
		onDecrementQuantity: (templateId: string) => void;
		onUpdateQuantity: (templateId: string, quantity: number) => void;
		onUpdateDelay: (templateId: string, delay: number) => void;
		onRemove: (templateId: string) => void;
		/** Choix des variations (prof seulement) ; absent : rien */
		onUpdateVariations?: (templateId: string, variations: number[] | undefined) => void;
		/** Variations en QCM (prof seulement, idée 4) ; absent : pas de case « En QCM » */
		onUpdateChoiceVariations?: (templateId: string, choiceVariations: number[] | undefined) => void;
		/** Durée courante signalée trop courte (prof seulement) ; null : rien */
		tooShort?: QuestionTiming | null;
		/** Durée observée à suggérer (prof seulement) ; null : rien */
		observedDelay?: number | null;
		/** Questions différentes du modèle, quand la quantité les dépasse ; null : rien */
		distinctMax?: number | null;
	} = $props();

	const titleId = $props.id();

	/** Ligne mise de côté : elle n'entre ni dans le test, ni dans le lien, ni dans la série */
	let isIgnored = $derived(item.quantity === 0);

	function handleIncrementDelay() {
		const newDelay = item.delay + DELAY_STEP;
		if (newDelay <= DELAY_MAX) onUpdateDelay(item.templateId, newDelay);
	}

	function handleDecrementDelay() {
		const newDelay = item.delay - DELAY_STEP;
		if (newDelay >= DELAY_MIN) onUpdateDelay(item.templateId, newDelay);
	}
</script>

<!-- Groupe nommé par le titre : les boutons de toutes les tuiles portent le même nom -->
<div
	class="group flex flex-col gap-3"
	role="group"
	aria-labelledby={template ? titleId : undefined}
	aria-label={template ? undefined : 'Modèle retiré'}
>
	<!-- Intitulé : titre et difficulté du modèle -->
	{#if template}
		<div class="flex items-start justify-between gap-2 text-sm font-medium">
			<div id={titleId}>
				<MarkdownRenderer content={convertLegacyLatexToMarkdown(template.title)} />
			</div>
			<span class="shrink-0 text-xs text-muted-foreground" title="Difficulté">{template.level}</span
			>
		</div>
	{:else}
		<p class="text-sm font-medium text-muted-foreground">Modèle retiré</p>
	{/if}

	<!-- La flash-card elle-même (atténuée quand la ligne est mise de côté) -->
	<div class="transition-opacity" class:opacity-40={isIgnored}>
		{#if !template}
			<div
				class="flex flex-col items-center gap-3 rounded-xl border border-dashed p-6 text-center text-sm text-muted-foreground"
				role="status"
				data-modele-retire
			>
				Ce modèle n'est plus publié : il sera sauté.
				<Button size="sm" variant="outline" onclick={() => onRemove(item.templateId)}>
					Retirer de ma série
				</Button>
			</div>
		{:else if instance}
			<TileCard
				{template}
				preview={instance}
				variations={item.variations}
				height={CATALOGUE_TILE_CARD_HEIGHT}
				onvariationschange={onUpdateVariations
					? (variations) => onUpdateVariations(item.templateId, variations)
					: undefined}
				choiceVariations={item.choiceVariations}
				onchoicechange={onUpdateChoiceVariations
					? (choiceVariations) => onUpdateChoiceVariations(item.templateId, choiceVariations)
					: undefined}
			/>
		{:else}
			<div
				class="rounded-xl border p-6 text-center text-sm text-muted-foreground italic"
				role="status"
			>
				Aperçu indisponible
			</div>
		{/if}
	</div>

	<!-- Réglages : valeurs toujours visibles, boutons au survol -->
	<div class="flex items-center justify-between gap-2">
		<!-- Durée -->
		<div class="flex items-center gap-1 rounded-full bg-muted px-2 py-1 shadow-sm">
			<Button
				size="icon"
				variant="ghost"
				class="h-6 w-6 {revealOnHover}"
				onclick={handleDecrementDelay}
				disabled={item.delay <= DELAY_MIN}
				aria-label="Diminuer la durée"
			>
				<Minus class="h-3 w-3" />
			</Button>
			<span class="flex items-center gap-1 text-sm font-medium" title="Durée par question">
				<Clock class="h-3.5 w-3.5 text-muted-foreground" aria-hidden="true" />
				{item.delay} s
			</span>
			<Button
				size="icon"
				variant="ghost"
				class="h-6 w-6 {revealOnHover}"
				onclick={handleIncrementDelay}
				disabled={item.delay >= DELAY_MAX}
				aria-label="Augmenter la durée"
			>
				<Plus class="h-3 w-3" />
			</Button>
		</div>

		<!-- Retrait de la ligne, sans confirmation (modèle retiré : le bouton de l'encadré) -->
		{#if template}
			<Button
				size="icon"
				variant="ghost"
				class="h-8 w-8 shrink-0 text-muted-foreground hover:text-destructive"
				onclick={() => onRemove(item.templateId)}
				aria-label="Retirer de ma série"
				title="Retirer de ma série"
				data-retirer
			>
				<Trash2 class="h-4 w-4" aria-hidden="true" />
			</Button>
		{/if}

		<!-- Répétitions -->
		<div class="flex items-center gap-1 rounded-full bg-primary px-2 py-1 shadow-md">
			<Button
				size="icon"
				variant="ghost"
				class="h-6 w-6 text-primary-foreground hover:bg-primary-foreground/20 {revealOnHover}"
				onclick={() => onDecrementQuantity(item.templateId)}
				disabled={item.quantity <= 0}
				aria-label="Diminuer le nombre de répétitions"
			>
				<Minus class="h-3 w-3" />
			</Button>
			<span
				class="flex min-w-[2.5rem] items-center justify-center gap-1 font-bold text-primary-foreground"
				title="Nombre de répétitions"
			>
				<Repeat class="h-3.5 w-3.5" aria-hidden="true" />
				{item.quantity}
			</span>
			<Button
				size="icon"
				variant="ghost"
				class="h-6 w-6 text-primary-foreground hover:bg-primary-foreground/20 {revealOnHover}"
				onclick={() => onIncrementQuantity(item.templateId)}
				disabled={item.quantity >= QUANTITY_MAX}
				aria-label="Augmenter le nombre de répétitions"
			>
				<Plus class="h-3 w-3" />
			</Button>
		</div>
	</div>

	{#if isIgnored && template}
		<p class="text-sm text-muted-foreground" role="status" data-ligne-ignoree>
			0 question : ignorée
		</p>
	{/if}

	{#if distinctMax !== null}
		<!-- Couleur d'accent sur l'icône seule : le texte garde son contraste -->
		<p
			class="flex flex-wrap items-center gap-x-2 gap-y-1 text-sm"
			role="status"
			data-trop-de-repetitions
		>
			<CopyX class="h-4 w-4 shrink-0 text-warning" aria-hidden="true" />
			<span>
				{distinctMax === 1
					? "Ce modèle n'a qu'une question."
					: `Ce modèle n'a que ${distinctMax} questions différentes.`}
			</span>
			<Button
				type="button"
				size="sm"
				variant="outline"
				class="h-7 px-2"
				aria-label="Passer à {distinctMax} {distinctMax === 1 ? 'répétition' : 'répétitions'}"
				onclick={() => onUpdateQuantity(item.templateId, distinctMax)}
			>
				Passer à {distinctMax}
			</Button>
		</p>
	{/if}

	<TooShortMark timing={tooShort} />
	<ObservedDelayHint
		seconds={observedDelay}
		onapply={(seconds) => onUpdateDelay(item.templateId, seconds)}
	/>
</div>
