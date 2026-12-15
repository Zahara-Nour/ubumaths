<!--
	Correction simple (`/dev/correction-simple`)
	============================================

	Banc d'essai du chantier `corrections-modeles` (décision « une seule carte »,
	2026-12-15) : pour quelques énoncés à plusieurs lignes, le dos d'une flash-card
	sans réponse (lignes à case seules) et la carte d'une liste de résultats, juste
	et faux (lignes à case, « Ta réponse » = valeurs seules).
-->

<script lang="ts">
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import CorrectionCard from '#lib/components/questions/CorrectionCard.svelte';
	import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
	import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
	import type { TestAnswerResult } from '#lib/types/test.ts';

	// Types
	interface Case {
		title: string;
		statement: string;
		blanks: { expectedAnswer: string; type?: string }[];
		wrong: string[];
	}

	// Constantes
	const CASES: Case[] = [
		{
			title: 'Problème : contexte puis phrase à trou',
			statement: "Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.",
			blanks: [{ expectedAnswer: '36' }],
			wrong: ['30']
		},
		{
			title: 'Deux cases sur deux lignes, texte entre elles',
			statement:
				'Un rectangle mesure 4 cm sur 3 cm.\n\nSon périmètre vaut $?$ cm.\n\nOn double sa largeur.\n\nSon aire vaut alors $?$ cm².',
			blanks: [{ expectedAnswer: '14' }, { expectedAnswer: '24' }],
			wrong: ['14', '20']
		},
		{
			title: 'Case dans un tableau',
			statement:
				'Complète le tableau de proportionnalité.\n\n| Kilos | 1 | 3 |\n|---|---|---|\n| Prix (€) | 2 | $?$ |',
			blanks: [{ expectedAnswer: '6' }],
			wrong: ['5']
		},
		{
			title: 'Énoncé d’une seule ligne (inchangé)',
			statement: 'Le nombre $?$ est [_].',
			blanks: [{ expectedAnswer: '4' }, { expectedAnswer: 'pair', type: 'text' }],
			wrong: ['4', 'impair']
		}
	];

	// Functions
	function instanceOf(c: Case): QuestionInstance | null {
		const template = {
			id: 'banc',
			type: 'fill_in_blanks',
			level: 1,
			grades: ['6'],
			title: c.title,
			variations: [{ statement: c.statement, blanks: c.blanks, variables: [] }]
		} as unknown as QuestionTemplate;
		const r = generateInstance(template, 1);
		return r.success ? r.instance : null;
	}

	function resultOf(instance: QuestionInstance, values: string[], index: number): TestAnswerResult {
		const isCorrect = values.every((v, i) => v === instance.blanks?.[i]?.expectedAnswer);
		return {
			index,
			instance,
			userAnswer: { value: values, isCorrect, timeSpent: 5, attempts: 1, submittedAt: '' },
			isCorrect,
			timeSpent: 5,
			attempts: 1
		};
	}

	const rows = CASES.map((c) => ({ c, instance: instanceOf(c) }));
</script>

<div class="container mx-auto max-w-6xl space-y-10 p-6">
	<h1 class="text-2xl font-bold">Correction simple</h1>
	{#each rows as { c, instance }, i (c.title)}
		<section class="space-y-3" data-testid="banc-{i}">
			<h2 class="text-lg font-semibold">{c.title}</h2>
			{#if instance}
				<div class="grid gap-6 lg:grid-cols-3">
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Flash-card, dos (sans réponse)</p>
						<FlashCard {instance} interactive={false} startFlipped size="md" />
					</div>
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Liste de résultats, juste</p>
						<CorrectionCard
							answerResult={resultOf(
								instance,
								c.blanks.map((b) => b.expectedAnswer),
								0
							)}
							size="md"
						/>
					</div>
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Liste de résultats, faux</p>
						<CorrectionCard answerResult={resultOf(instance, c.wrong, 1)} size="md" />
					</div>
				</div>
			{:else}
				<p class="text-destructive">Énoncé non généré.</p>
			{/if}
		</section>
	{/each}
</div>
