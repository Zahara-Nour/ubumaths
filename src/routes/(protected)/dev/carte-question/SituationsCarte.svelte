<!--
	Situations de la carte unique (chantier `corrections-modeles`, 3c)
	=================================================================

	Une carte par situation de la phase 0 de 3c, côte à côte, pour juger le verso
	à l'écran : résultat attendu seul (sans réponse), correction simple (avec
	réponse), bouton « Correction » / « Réponse », réponse déjà enregistrée.
-->
<script lang="ts">
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import type { QuestionInstance } from '#lib/questions/types.ts';
	import type { StudentAnswer } from '#lib/utils/answer-validator.ts';
	import { resolvedMarkdown } from '#lib/ubumark/index.ts';

	// Types
	interface Situation {
		id: string;
		title: string;
		instance: QuestionInstance;
		interactive?: boolean;
		answer?: StudentAnswer;
	}

	// Constantes
	function instance(overrides: Partial<QuestionInstance>): QuestionInstance {
		return {
			templateId: 'banc-carte-unique',
			statement: resolvedMarkdown('Calcule. $$3 \\times 4 = \\placeholder[0]{}$$'),
			blanks: [{ expectedAnswer: '12', expectedAnswerLatex: '12', type: 'math' }],
			correction: {
				steps: [
					resolvedMarkdown(
						'On récite la table de 3 : [3 fois 4, c’est 4 + 4 + 4]{.detail}, donc 12.'
					)
				]
			},
			grades: ['6'],
			level: 1,
			generatedAt: '2026-12-15T00:00:00.000Z',
			...overrides
		} as QuestionInstance;
	}

	const calc = instance({});
	const sentence = instance({
		statement: resolvedMarkdown('Un triangle qui a trois côtés égaux est {{blank:0}}.'),
		blanks: [{ expectedAnswer: 'équilatéral', type: 'text' }],
		correction: {
			steps: [resolvedMarkdown('Trois côtés égaux : c’est la définition du triangle équilatéral.')]
		}
	});
	const twoBlanks = instance({
		statement: resolvedMarkdown(
			'Complète.\n\n$7 + \\placeholder[0]{} = 10$\n\n$\\placeholder[1]{} \\times 2 = 8$'
		),
		blanks: [
			{ expectedAnswer: '3', expectedAnswerLatex: '3', type: 'math' },
			{ expectedAnswer: '4', expectedAnswerLatex: '4', type: 'math' }
		]
	});
	const choice = instance({
		statement: resolvedMarkdown('Quel nombre est pair ?\n\n```choix\ncase: 0\n- 7\n- 12\n- 9\n```'),
		blanks: [
			{
				expectedAnswer: '1',
				type: 'choice',
				choice: { choices: ['7', '12', '9'], order: [2, 1, 0], multiple: false }
			}
		],
		correction: { steps: [resolvedMarkdown('12 se termine par 2 : il est pair.')] }
	});
	const generated = instance({
		statement: resolvedMarkdown('Réduis. $$2x + 3x = \\placeholder[0]{}$$'),
		blanks: [{ expectedAnswer: '5x', expectedAnswerLatex: '5x', type: 'math' }],
		correction: {
			_renderedSteps: [
				{ id: 1, rule: 'banc', title: 'On regroupe les termes en x', expressionLatex: '2x+3x=5x' }
			]
		}
	});

	const SITUATIONS: Situation[] = [
		{ id: 'flash-calcul', title: '1. Flash-card, calcul, sans réponse', instance: calc },
		{
			id: 'saisie-calcul',
			title: '2. Saisie, calcul : tape 13 puis « Valider »',
			instance: calc,
			interactive: true
		},
		{
			id: 'enregistree-calcul',
			title: '2 et 8. Réponse enregistrée, calcul faux (13)',
			instance: calc,
			answer: { values: ['13'], latex: ['13'] }
		},
		{
			id: 'enregistree-phrase',
			title: '2 et 8. Réponse enregistrée, phrase à trou fausse',
			instance: sentence,
			answer: { values: ['isocèle'] }
		},
		{
			id: 'sans-correction',
			title: '4. Sans correction écrite (deux cases)',
			instance: { ...twoBlanks, correction: undefined }
		},
		{ id: 'generee', title: '5. Correction générée seule', instance: generated },
		{ id: 'qcm', title: '6. QCM, sans réponse', instance: choice },
		{
			id: 'qcm-enregistre',
			title: '6. QCM, réponse enregistrée fausse',
			instance: choice,
			// Indice d'ORIGINE des choix cochés : 2 = « 9 » (`choice-case.ts`)
			answer: { values: ['2'] }
		}
	];
</script>

<section class="space-y-4" data-testid="situations-carte">
	<h2 class="text-2xl font-semibold">Situations de la carte (3c)</h2>
	<div class="grid gap-6 md:grid-cols-2">
		{#each SITUATIONS as situation (situation.id)}
			<div class="space-y-2" data-situation={situation.id}>
				<h3 class="font-medium">{situation.title}</h3>
				<FlashCard
					instance={situation.instance}
					interactive={situation.interactive ?? false}
					answer={situation.answer}
					flipOnSubmit={situation.interactive ?? false}
					startFlipped={!situation.interactive}
					size="sm"
				/>
			</div>
		{/each}
	</div>
</section>
