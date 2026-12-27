<!--
	ObjectiveTemplateList
	=====================

	Une des deux listes de modèles d'un objectif (« M'entraîner », « Me tester ») :
	chercher un modèle par ses mots, l'ajouter, le ranger, le retirer. Le prof voit
	les brouillons, marqués comme tels ; un modèle disparu reste signalé tant qu'il
	n'est pas retiré.

	La liste des modèles (`options`) peut manquer : les modèles choisis sont gardés,
	sans leur titre, et le reste de l'objectif s'enregistre.

	@module components/cours/teacher/ObjectiveTemplateList
-->
<script lang="ts">
	import { tick } from 'svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import {
		searchTemplateOptions,
		TEMPLATE_RESULTS_LIMIT,
		templateOptionDetail,
		type TemplateOption
	} from '#lib/questions/template-options.ts';
	import { convertLegacyLatexToMarkdown } from '#lib/utils/latex-syntax-adapter.ts';
	import { ChevronDown, ChevronUp, Plus, X } from '@lucide/svelte';

	// Types
	interface Props {
		title: string;
		hint: string;
		/** Modèles choisis, dans l'ordre */
		ids: string[];
		/** Tous les modèles ; `null` tant qu'ils ne sont pas lus */
		options: TemplateOption[] | null;
		/** La lecture des modèles a échoué */
		failed: boolean;
		/** « Me tester » : ne pas proposer les cartes de cours, que l'élève évalue lui-même */
		excludeCourseCards?: boolean;
		onRetry: () => void;
	}

	// Constantes
	/** Borne de la base (migration 20261227124450) */
	const MAX_TEMPLATES = 50;

	// Variables
	let {
		title,
		hint,
		ids = $bindable(),
		options,
		failed,
		excludeCourseCards = false,
		onRetry
	}: Props = $props();

	const uid = $props.id();
	let query = $state('');
	let root = $state<HTMLFieldSetElement>();

	const optionById = $derived(new Map((options ?? []).map((o) => [o.id, o])));
	const isFull = $derived(ids.length >= MAX_TEMPLATES);
	const results = $derived(
		options === null
			? null
			: searchTemplateOptions(options, query)?.filter(
					(o) => !ids.includes(o.id) && !(excludeCourseCards && o.courseCard)
				)
	);

	// Functions
	/** Nom lu d'un bouton : le rang distingue deux modèles de même titre. */
	function nameOf(id: string, index: number): string {
		const title = optionById.get(id)?.title.replaceAll('$', '');
		return `le modèle ${index + 1}${title ? ` : ${title}` : ''}`;
	}

	/**
	 * Le bouton pressé peut disparaître ou se désactiver : le focus va au premier
	 * voisin utilisable, sinon à la liste entière (jamais à la recherche, qui
	 * ouvrirait le clavier du téléphone).
	 */
	async function keepFocus(...selectors: string[]) {
		await tick();
		for (const selector of selectors) {
			const target = root?.querySelector<HTMLElement>(selector);
			if (target && !target.matches(':disabled')) return target.focus();
		}
		root?.focus();
	}

	function add(id: string, index: number) {
		if (isFull || ids.includes(id)) return;
		ids = [...ids, id];
		void keepFocus(`[data-add="${index}"]`, `[data-add="${index - 1}"]`);
	}

	function remove(id: string, index: number) {
		ids = ids.filter((other) => other !== id);
		void keepFocus(`[data-remove="${index}"]`, `[data-remove="${index - 1}"]`);
	}

	function move(index: number, delta: -1 | 1) {
		const next = [...ids];
		const to = index + delta;
		[next[index], next[to]] = [next[to], next[index]];
		ids = next;
		const [same, other] = delta === -1 ? ['up', 'down'] : ['down', 'up'];
		void keepFocus(`[data-${same}="${to}"]`, `[data-${other}="${to}"]`);
	}

	/** Entrée dans la recherche n'envoie pas l'objectif. */
	function handleKeydown(event: KeyboardEvent) {
		if (event.key === 'Enter') event.preventDefault();
	}
</script>

{#snippet template(option: TemplateOption)}
	<span class="min-w-0 flex-1 text-left">
		<span class="flex flex-wrap items-baseline gap-x-2 text-sm">
			<MarkdownRenderer content={convertLegacyLatexToMarkdown(option.title)} />
			{#if option.draft}
				<Badge variant="outline">brouillon</Badge>
			{/if}
		</span>
		<span class="block text-xs text-muted-foreground">{templateOptionDetail(option)}</span>
	</span>
{/snippet}

<fieldset
	bind:this={root}
	tabindex="-1"
	class="min-w-0 space-y-2 rounded-md border border-border p-3"
>
	<legend class="px-1 text-sm font-medium">{title} ({ids.length})</legend>
	<p class="text-xs text-muted-foreground">{hint}</p>

	{#if ids.length > 0}
		<ol class="divide-y" aria-label="{title} : modèles choisis">
			{#each ids as id, index (id)}
				{@const option = optionById.get(id)}
				<li class="flex items-center gap-1 py-1">
					{#if option}
						{@render template(option)}
					{:else}
						<span class="min-w-0 flex-1 text-sm text-muted-foreground">
							{options === null ? 'Titre indisponible' : 'Modèle supprimé : il ne compte pas.'}
						</span>
					{/if}
					<Button
						type="button"
						variant="ghost"
						size="icon-sm"
						disabled={index === 0}
						data-up={index}
						aria-label="Monter {nameOf(id, index)}"
						onclick={() => move(index, -1)}
					>
						<ChevronUp class="h-4 w-4" />
					</Button>
					<Button
						type="button"
						variant="ghost"
						size="icon-sm"
						disabled={index === ids.length - 1}
						data-down={index}
						aria-label="Descendre {nameOf(id, index)}"
						onclick={() => move(index, 1)}
					>
						<ChevronDown class="h-4 w-4" />
					</Button>
					<Button
						type="button"
						variant="ghost"
						size="icon-sm"
						data-remove={index}
						aria-label="Retirer {nameOf(id, index)}"
						onclick={() => remove(id, index)}
					>
						<X class="h-4 w-4" />
					</Button>
				</li>
			{/each}
		</ol>
	{/if}

	{#if failed}
		<p class="text-sm text-destructive" role="alert">
			Les modèles ne se chargent pas.
			<Button type="button" variant="link" class="h-auto p-0" onclick={onRetry}>Réessayer</Button>
		</p>
	{:else if options === null}
		<p class="text-sm text-muted-foreground">Chargement des modèles…</p>
	{:else if isFull}
		<p class="text-sm text-muted-foreground">{MAX_TEMPLATES} modèles au plus.</p>
	{:else}
		<Input
			id="{uid}-search"
			type="search"
			bind:value={query}
			placeholder="Chercher un modèle : titre, notion, classe"
			aria-label="{title} : chercher un modèle"
			autocomplete="off"
			onkeydown={handleKeydown}
		/>
		{#if results}
			{#if results.length === 0}
				<p class="text-sm text-muted-foreground">Aucun modèle à ajouter.</p>
			{:else}
				<ul
					class="max-h-56 divide-y overflow-y-auto rounded-md border"
					aria-label="{title} : modèles trouvés"
				>
					{#each results.slice(0, TEMPLATE_RESULTS_LIMIT) as option, index (option.id)}
						<li>
							<button
								type="button"
								class="flex w-full items-center gap-2 px-2 py-1.5 hover:bg-accent"
								data-add={index}
								onclick={() => add(option.id, index)}
							>
								<Plus class="h-4 w-4 shrink-0" aria-hidden="true" />
								<span class="sr-only">Ajouter</span>
								{@render template(option)}
							</button>
						</li>
					{/each}
				</ul>
				{#if results.length > TEMPLATE_RESULTS_LIMIT}
					<p class="text-xs text-muted-foreground">
						{results.length} modèles trouvés, les {TEMPLATE_RESULTS_LIMIT} premiers sont montrés : précise
						la recherche.
					</p>
				{/if}
			{/if}
		{/if}
	{/if}
</fieldset>
