<script lang="ts">
	import { onMount } from 'svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { GRADES } from '#lib/types/grades.ts';
	import type { GradeCode } from '#lib/types/grades.ts';
	import { gradeMetBy, isTermVisibleTo, type MathTerm } from '#lib/dictionary/model.ts';
	import { pageSlugFor, termKey } from '#lib/dictionary/glossary-page.ts';
	import { resolve } from '$app/paths';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Separator } from '#lib/components/ui/separator/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import QrCodeButton from '#lib/components/qr/QrCodeButton.svelte';
	import { Search, BookOpen, RotateCcw } from '@lucide/svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();

	// ===== Constants =====

	const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');

	/** Grade levels relevant for filtering */
	const LEVEL_OPTIONS = [
		{ value: 'all', label: 'Tous les niveaux' },
		...(
			[
				'CP',
				'CE1',
				'CE2',
				'CM1',
				'CM2',
				'6',
				'5',
				'4',
				'3',
				'2',
				'1_GEN',
				'1_SPE',
				'1_TECHNO',
				'T_SPE',
				'T_EXP',
				'T_COMP',
				'T_TECHNO'
			] as const
		).map((code) => ({
			value: code,
			label: GRADES[code].displayName
		}))
	];

	// ===== State =====

	let searchQuery = $state('');
	let debouncedQuery = $state('');
	let debounceTimer: ReturnType<typeof setTimeout>;
	let selectedLevel = $state<string>('all');
	let selectedTags = $state<string[]>([]);

	// ===== Helpers =====

	function normalizeString(str: string): string {
		return str
			.normalize('NFD')
			.replace(/[\u0300-\u036f]/g, '')
			.toLowerCase();
	}

	function matchesSearch(term: MathTerm, query: string): boolean {
		const q = normalizeString(query);
		if (normalizeString(term.term).includes(q)) return true;
		if (term.definitions?.items.some((d) => normalizeString(d.content).includes(q))) return true;
		if (term.synonyms?.some((s) => normalizeString(s).includes(q))) return true;
		return false;
	}

	function getFirstLetter(term: string): string {
		return normalizeString(term).charAt(0).toUpperCase();
	}

	function toggleTag(tag: string) {
		if (selectedTags.includes(tag)) {
			selectedTags = selectedTags.filter((t) => t !== tag);
		} else {
			selectedTags = [...selectedTags, tag];
		}
	}

	function handleSearchInput(value: string) {
		searchQuery = value;
		clearTimeout(debounceTimer);
		debounceTimer = setTimeout(() => {
			debouncedQuery = value;
		}, 200);
	}

	function resetFilters() {
		searchQuery = '';
		debouncedQuery = '';
		clearTimeout(debounceTimer);
		selectedLevel = 'all';
		selectedTags = [];
	}

	/** Niveau affiché : celui où le lecteur du filtre rencontre le terme, sinon celui d'origine */
	function displayedGrade(term: MathTerm): GradeCode {
		if (selectedLevel === 'all') return term.grade;
		return gradeMetBy(term, selectedLevel as GradeCode) ?? term.grade;
	}

	/** Page du terme : celle du terme cité pour un renvoi nu, sinon la sienne */
	function termHref(term: MathTerm): string {
		const slug = pageSlugFor(term, data.entries, data.slugs);
		return slug
			? resolve(`glossaire/${slug}`)
			: `${resolve('glossaire')}?q=${encodeURIComponent(term.term)}`;
	}

	function scrollToLetter(letter: string) {
		document.getElementById(`letter-${letter}`)?.scrollIntoView({ behavior: 'smooth' });
	}

	// Lien « Voir dans le glossaire » d'un mot cliquable : `/glossaire?q=aire`
	onMount(() => {
		const query = new URLSearchParams(window.location.search).get('q');
		if (query) {
			searchQuery = query;
			debouncedQuery = query;
		}
	});

	// ===== Derived =====

	/** All unique tags sorted */
	let allTags = $derived(
		[...new Set(data.entries.flatMap((t) => t.tags))].sort((a, b) => a.localeCompare(b, 'fr'))
	);

	/** Whether any filter is active */
	let hasActiveFilters = $derived(
		searchQuery.length > 0 || selectedLevel !== 'all' || selectedTags.length > 0
	);

	/** Filtered and sorted terms */
	let filteredTerms = $derived.by(() => {
		let terms = [...data.entries];

		// Search filter (uses debounced query for performance)
		if (debouncedQuery.length > 0) {
			terms = terms.filter((t) => matchesSearch(t, debouncedQuery));
		}

		// Grade filter
		if (selectedLevel !== 'all') {
			const readerGrade = selectedLevel as GradeCode;
			terms = terms.filter((t) => isTermVisibleTo(t, readerGrade));
		}

		// Tag filter
		if (selectedTags.length > 0) {
			terms = terms.filter((t) => selectedTags.some((tag) => t.tags.includes(tag)));
		}

		// Sort alphabetically (normalized)
		terms.sort((a, b) => normalizeString(a.term).localeCompare(normalizeString(b.term), 'fr'));

		return terms;
	});

	/** Terms grouped by first letter */
	let groupedTerms = $derived.by(() => {
		const groups: Record<string, MathTerm[]> = {};
		for (const term of filteredTerms) {
			const letter = getFirstLetter(term.term);
			if (!groups[letter]) groups[letter] = [];
			groups[letter].push(term);
		}
		return groups;
	});

	/** Letters that have terms */
	let activeLetters = $derived(new Set(Object.keys(groupedTerms)));
</script>

<SeoHead
	title="Glossaire Mathématique | Chiphre"
	description="Glossaire de vocabulaire mathématique - Définitions, exemples et histoire des termes de la 6ème à la Terminale"
/>

<div class="mx-auto max-w-4xl p-4 md:p-6">
	<!-- Header -->
	<div class="mb-6 flex items-center gap-4">
		<div
			class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-emerald-500 to-teal-600 text-2xl"
		>
			<BookOpen class="h-6 w-6 text-white" />
		</div>
		<div>
			<h1 class="text-2xl font-bold text-foreground md:text-3xl">Glossaire Mathématique</h1>
			<p class="text-sm text-muted-foreground">
				{filteredTerms.length} terme{filteredTerms.length > 1 ? 's' : ''}
				{hasActiveFilters ? '(filtré)' : ''}
			</p>
		</div>
		<div class="ml-auto">
			<QrCodeButton url="/glossaire" label="Glossaire" />
		</div>
	</div>

	<Separator class="mb-6" />

	<!-- Search -->
	<div class="relative mb-4">
		<Search class="absolute top-1/2 left-3 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
		<Input
			type="text"
			placeholder="Rechercher un terme..."
			value={searchQuery}
			oninput={(e) => handleSearchInput(e.currentTarget.value)}
			class="pl-10"
		/>
	</div>

	<!-- Filters -->
	<div class="mb-4 flex flex-col gap-3 sm:flex-row sm:items-start">
		<!-- Level filter -->
		<div class="flex items-center gap-2">
			<span class="text-xs font-medium whitespace-nowrap text-muted-foreground">Niveau&nbsp;:</span>
			<MySelect type="single" bind:value={selectedLevel} items={LEVEL_OPTIONS} />
		</div>

		<!-- Reset button -->
		{#if hasActiveFilters}
			<Button variant="ghost" size="sm" onclick={resetFilters}>
				<RotateCcw class="mr-1 h-3 w-3" />
				Réinitialiser
			</Button>
		{/if}
	</div>

	<!-- Tag chips -->
	<div class="mb-4 flex flex-wrap gap-1.5">
		{#each allTags as tag (tag)}
			<button
				class="inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-medium transition-colors {selectedTags.includes(
					tag
				)
					? 'border-primary bg-primary text-primary-foreground'
					: 'border-border bg-background text-foreground hover:bg-muted'}"
				onclick={() => toggleTag(tag)}
				aria-pressed={selectedTags.includes(tag)}
			>
				{tag}
			</button>
		{/each}
	</div>

	<Separator class="mb-4" />

	<!-- Alphabetical index -->
	{#if !debouncedQuery}
		<div class="mb-4 flex flex-wrap justify-center gap-1">
			{#each ALPHABET as letter (letter)}
				<button
					class="flex h-8 w-8 items-center justify-center rounded text-sm font-medium transition-colors {activeLetters.has(
						letter
					)
						? 'text-primary hover:bg-primary/10'
						: 'cursor-default text-muted-foreground/30'}"
					onclick={() => scrollToLetter(letter)}
					disabled={!activeLetters.has(letter)}
					aria-label="Aller à la lettre {letter}"
				>
					{letter}
				</button>
			{/each}
		</div>
	{/if}

	<!-- Terms list -->
	{#if filteredTerms.length === 0}
		<div class="py-12 text-center">
			<BookOpen class="mx-auto mb-4 h-12 w-12 text-muted-foreground/50" />
			<p class="text-muted-foreground">Aucun terme trouvé</p>
			{#if hasActiveFilters}
				<Button variant="outline" size="sm" class="mt-4" onclick={resetFilters}>
					Réinitialiser les filtres
				</Button>
			{/if}
		</div>
	{:else}
		<div class="space-y-1">
			{#each Object.entries(groupedTerms) as [letter, terms] (letter)}
				<!-- Letter header -->
				<div id="letter-{letter}" class="sticky top-0 z-10 bg-background pt-4 pb-1">
					<h2 class="text-lg font-bold text-primary">{letter}</h2>
					<Separator />
				</div>

				<!-- Terms in this letter group -->
				{#each terms as term (termKey(term))}
					<a
						href={termHref(term)}
						class="flex w-full items-center gap-2 rounded-lg px-3 py-2.5 text-left text-foreground no-underline transition-colors hover:bg-muted/30"
					>
						<span class="font-medium">{term.term}</span>
						{#if term.sense}
							<span class="text-xs text-muted-foreground italic">({term.sense})</span>
						{/if}
						{#if term.derivedFrom}
							<span class="text-xs text-muted-foreground italic">→ {term.derivedFrom}</span>
						{:else}
							<div class="hidden flex-wrap gap-1 sm:flex">
								{#each term.tags.slice(0, 3) as tag (tag)}
									<Badge variant="outline" class="text-[10px]">{tag}</Badge>
								{/each}
							</div>
						{/if}
						<span class="ml-auto shrink-0 text-xs text-muted-foreground">
							{GRADES[displayedGrade(term)].displayName}
						</span>
					</a>
				{/each}
			{/each}
		</div>
	{/if}
</div>
