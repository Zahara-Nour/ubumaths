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
	import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '#lib/questions/types.ts';
	import type { TestAnswerResult } from '#lib/types/test.ts';

	// Types
	interface Case {
		title: string;
		statement: string;
		blanks: TemplateBlank[];
		wrong: string[];
		/** Réponse juste à taper, si ce n'est pas l'attendue */
		right?: string[];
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
			blanks: [{ expectedAnswer: '4' }, { expectedAnswer: 'pair' }],
			wrong: ['4', 'impair']
		},
		{
			title: 'Case à arrondir : l’arrondi montré, pas la fraction (V435)',
			statement: 'Arrondis au millième.\n\n$P(X=2)=?$',
			blanks: [{ expectedAnswer: '{{eval:972/3125}}', precision: { type: 'decimal', digits: 3 } }],
			wrong: ['0{,}5'],
			right: ['0{,}311']
		},
		{
			title: 'Vecteur de l’espace : message à trois coordonnées (V436)',
			statement: 'Donne un vecteur directeur de la droite.\n\n$\\vec{u}=?$',
			blanks: [{ expectedAnswer: '(1;2;3)', answerKind: 'vecteur' }],
			wrong: ['5']
		},
		{
			title: 'Puissance d’un sinus : sans parenthèses « inutiles » (V437)',
			statement: '$F(x)=?$',
			blanks: [{ expectedAnswer: '\\frac{\\sin^3(x)}{3}' }],
			wrong: ['\\frac{(\\sin x)^3}{3}']
		},
		{
			title: 'Case choix : message de la mauvaise option (outil 124)',
			statement:
				'$H$ est le projeté orthogonal de $M$ sur la droite $d$ de vecteur directeur $\\vec{u}$ si et seulement si…\n\n```choix\n- $H \\in d$ et $\\overrightarrow{MH} \\cdot \\vec{u} = 0$\n- $H \\in d$ et $\\overrightarrow{MH}$ colinéaire à $\\vec{u}$\n- $\\overrightarrow{MH} \\cdot \\vec{u} = 0$\n```',
			blanks: [
				{
					expectedAnswer: '0',
					expectedErrors: [
						{
							answer: '1',
							message:
								'Colinéaire à $\\vec{u}$ voudrait dire que $(MH)$ est parallèle à $d$, pas orthogonale.'
						}
					]
				}
			],
			wrong: ['1']
		},
		{
			title: 'Case choix à plusieurs réponses : un message par mauvaise option cochée',
			statement:
				'Quels nombres sont premiers ?\n\n```choix\nplusieurs: oui\n- 2\n- 9\n- 11\n- 15\n```',
			blanks: [
				{
					expectedAnswer: '0;2',
					expectedErrors: [
						{ answer: '1', message: '$9 = 3 \\times 3$ : 9 est divisible par 3.' },
						{ answer: '3', message: '$15 = 3 \\times 5$ : 15 est divisible par 3 et par 5.' }
					]
				}
			],
			wrong: ['0;1;3']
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
							answerResult={resultOf(instance, c.right ?? c.blanks.map((b) => b.expectedAnswer), 0)}
							size="md"
						/>
					</div>
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Liste de résultats, autre réponse</p>
						<CorrectionCard answerResult={resultOf(instance, c.wrong, 1)} size="md" />
					</div>
				</div>
			{:else}
				<p class="text-destructive">Énoncé non généré.</p>
			{/if}
		</section>
	{/each}
</div>
