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
		/** Carte présentée côté verso (listes de résultats, 3d) ; sinon côté énoncé */
		startFlipped?: boolean;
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

	// Les cartes 3 à 8 s'ouvrent sur le verso : c'est lui qu'on juge
	const SITUATIONS: Situation[] = [
		{
			id: 'flash-calcul',
			title: '1. Flash-card, calcul : retourne la carte',
			instance: calc
		},
		{
			id: 'saisie-calcul',
			title: '2. Saisie, calcul : tape 13 (ou 12) puis « Valider »',
			instance: calc,
			interactive: true
		},
		{
			id: 'enregistree-calcul',
			title: '3. Résultat d’un contrôle, calcul faux (13) — verso',
			instance: calc,
			answer: { values: ['13'], latex: ['13'] },
			startFlipped: true
		},
		{
			id: 'enregistree-phrase',
			title: '4. Résultat d’un contrôle, phrase à trou fausse — verso',
			instance: sentence,
			answer: { values: ['isocèle'] },
			startFlipped: true
		},
		{
			id: 'sans-correction',
			title: '5. Sans correction écrite, deux cases — verso',
			instance: { ...twoBlanks, correction: undefined },
			startFlipped: true
		},
		{
			id: 'generee',
			title: '6. Correction générée seule — verso',
			instance: generated,
			startFlipped: true
		},
		{ id: 'qcm', title: '7. QCM, sans réponse — verso', instance: choice, startFlipped: true },
		{
			id: 'qcm-enregistre',
			title: '8. Résultat d’un contrôle, QCM faux — verso',
			instance: choice,
			// Indice d'ORIGINE des choix cochés : 2 = « 9 » (`choice-case.ts`)
			answer: { values: ['2'] },
			startFlipped: true
		}
	];

	// Variables
	// Saisie : retournable seulement après « Valider », comme dans `TypingSeries`
	let submitted = $state<Record<string, boolean>>({});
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
					startFlipped={situation.startFlipped ?? false}
					flippable={!situation.interactive || submitted[situation.id] === true}
					onAnswerSubmit={() => (submitted[situation.id] = true)}
					size="sm"
				/>
			</div>
		{/each}
	</div>
</section>
