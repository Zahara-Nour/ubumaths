<!--
	LaunchSheet — feuille de lancement d'une série de travail libre
	===============================================================
	Notion choisie : affiner par sous-notion (« Tout » par défaut), choisir la
	forme (Saisie par défaut), puis « C'est parti ! ». Une notion de moins de
	4 modèles donne une série plus courte : la feuille le dit.
-->
<script lang="ts">
	import * as Sheet from '#lib/components/ui/sheet/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { CatalogueNotion } from '#lib/questions/catalogue.ts';
	import type { QuestionTemplate } from '#lib/questions/types.ts';
	import {
		FREE_PRACTICE_LENGTH,
		FREE_PRACTICE_MODES,
		freePracticeLength,
		type FreePracticeMode
	} from '#lib/questions/free-practice.ts';

	interface Props {
		open: boolean;
		notion: CatalogueNotion | null;
		branchName: string;
		/** « vu en classe il y a 5 jours », « pas encore vu en classe » ; absent : rien */
		seenNote?: string | null;
		onlaunch: (templates: QuestionTemplate[], mode: FreePracticeMode) => void;
	}

	let { open = $bindable(), notion, branchName, seenNote = null, onlaunch }: Props = $props();

	// Sous-notion choisie (`null` : toute la notion) et forme : réglables, remises
	// à « Tout » et à la Saisie dès qu'une autre notion s'ouvre
	// Identifiant (valeur simple) : une notion relue identique ne remet rien à zéro
	let notionId = $derived(notion?.id ?? null);
	let chosenRubricId = $derived.by<string | null>(() => {
		void notionId;
		return null;
	});
	let chosenMode = $derived.by<FreePracticeMode>(() => {
		void notionId;
		return 'typing';
	});

	let subnotions = $derived(notion ? notion.rubrics.filter((r) => r.id !== null) : []);
	let templates = $derived.by(() => {
		if (!notion) return [];
		const rubrics = chosenRubricId
			? notion.rubrics.filter((r) => r.id === chosenRubricId)
			: notion.rubrics;
		return rubrics.flatMap((r) => r.templates);
	});
	let questionCount = $derived(freePracticeLength(templates.length));

	function plural(n: number, word: string): string {
		return `${n} ${word}${n > 1 ? 's' : ''}`;
	}

	function handleLaunch() {
		if (templates.length > 0) onlaunch(templates, chosenMode);
	}
</script>

<Sheet.Root bind:open>
	<Sheet.Content side="bottom" class="mx-auto max-h-[85vh] max-w-xl overflow-y-auto rounded-t-2xl">
		{#if notion}
			<Sheet.Header class="pb-0">
				<p class="text-sm text-muted-foreground">
					{branchName}{seenNote ? ` · ${seenNote}` : ''}
				</p>
				<Sheet.Title class="text-2xl">{notion.name}</Sheet.Title>
				<Sheet.Description>
					{plural(questionCount, 'question')} · {plural(templates.length, 'modèle')}
					publié{templates.length > 1 ? 's' : ''}
				</Sheet.Description>
			</Sheet.Header>

			<div class="space-y-4 px-4 pb-6">
				{#if questionCount < FREE_PRACTICE_LENGTH}
					<p
						class="rounded-lg px-3 py-2 text-sm"
						style:background="color-mix(in srgb, var(--color-warning) 14%, transparent)"
					>
						Peu de questions sur ce thème pour l'instant : la série n'en a que {questionCount}.
					</p>
				{/if}

				{#if subnotions.length > 0}
					<div role="group" aria-label="Affiner" class="flex flex-wrap gap-2">
						<Button
							size="sm"
							variant={chosenRubricId === null ? 'default' : 'outline'}
							aria-pressed={chosenRubricId === null}
							class="rounded-full"
							onclick={() => (chosenRubricId = null)}>Tout</Button
						>
						{#each subnotions as rubric (rubric.id)}
							<Button
								size="sm"
								variant={chosenRubricId === rubric.id ? 'default' : 'outline'}
								aria-pressed={chosenRubricId === rubric.id}
								class="rounded-full"
								onclick={() => (chosenRubricId = rubric.id)}>{rubric.name}</Button
							>
						{/each}
					</div>
				{/if}

				<div role="group" aria-label="Forme" class="flex flex-wrap gap-2">
					{#each FREE_PRACTICE_MODES as option (option.mode)}
						<Button
							size="sm"
							variant={chosenMode === option.mode ? 'default' : 'outline'}
							aria-pressed={chosenMode === option.mode}
							class="rounded-full"
							onclick={() => (chosenMode = option.mode)}>{option.label}</Button
						>
					{/each}
				</div>

				<Button size="lg" class="w-full text-base" onclick={handleLaunch}>C'est parti !</Button>
			</div>
		{/if}
	</Sheet.Content>
</Sheet.Root>
