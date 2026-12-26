<!--
	Résultat attendu (`/dev/resultat-attendu`)
	==========================================

	Banc d'essai du chantier `corrections-modeles` (étape 3b, R4) : pour chaque
	sorte d'énoncé, l'énoncé (recto d'une flash-card) et le résultat attendu
	(`ExpectedResultView`) : une case, plusieurs cases, QCM, QCM mêlé à des cases,
	figure, construction, tableau de signes, figure de travail.
-->

<script lang="ts">
	import '#lib/questions/construction/positions-setup.ts';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import ExpectedResultView from '#lib/components/questions/ExpectedResultView.svelte';
	import { buildExpectedResult } from '#lib/questions/expected-result.ts';
	import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
	import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';

	// Types
	interface Case {
		title: string;
		statement: string;
		/** Absent : cases déduites de l'énoncé (figure, construction, tableau) */
		blanks?: { expectedAnswer: string; type?: string }[];
	}

	// Constantes
	const CASES: Case[] = [
		{
			title: 'Calcul seul sur sa ligne',
			statement: 'Calcule.\n\n$$3+5=?$$',
			blanks: [{ expectedAnswer: '8' }]
		},
		{
			title: 'Problème : contexte puis phrase à trou',
			statement: "Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.",
			blanks: [{ expectedAnswer: '36' }]
		},
		{
			title: 'Case de texte',
			statement: 'Un triangle à trois côtés égaux est [_].',
			blanks: [{ expectedAnswer: 'équilatéral', type: 'text' }]
		},
		{
			title: 'Deux cases sur deux lignes',
			statement:
				'Un rectangle mesure 4 cm sur 3 cm.\n\nSon périmètre vaut $?$ cm.\n\nSon aire vaut $?$ cm².',
			blanks: [{ expectedAnswer: '14' }, { expectedAnswer: '12' }]
		},
		{
			title: 'QCM, un bon choix (mélangé)',
			statement: 'Quel nombre est pair ?\n\n```choix\n- 9\n- 12\n- 7\n```',
			blanks: [{ expectedAnswer: '1' }]
		},
		{
			title: 'QCM, plusieurs bons choix',
			statement:
				'Quels nombres sont premiers ?\n\n```choix\nplusieurs: oui\nmelanger: non\n- 2\n- 4\n- 7\n- 9\n```',
			blanks: [{ expectedAnswer: '0;2' }]
		},
		{
			title: 'Case et QCM dans le même énoncé',
			statement:
				'La solution de $2x+1=7$ est $x=?$.\n\nCette solution est :\n\n```choix\nmelanger: non\n- paire\n- impaire\n```',
			blanks: [{ expectedAnswer: '3' }, { expectedAnswer: '1' }]
		},
		{
			title: 'Figure à compléter',
			statement: [
				'Trace la droite qui passe par les points A et B.',
				'',
				'```figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'outils: droite',
				'verifier: droite_par A ; B',
				'---',
				'A = point(1, 2)',
				'B = point(7, 2)',
				'```'
			].join('\n')
		},
		{
			title: 'Épure : parallèle au compas',
			statement: [
				'Trace la parallèle à (KL) passant par A.',
				'',
				'```figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite q = parallele(A, d)',
				'gestes: 3',
				'tracer: c = cercle(A, rayon=distance(K, L))',
				'tracer: k = cercle(L, rayon=distance(K, A))',
				'tracer: P = intersection(c, k, 1)',
				'tracer: q = droite(A, P)',
				'---',
				'K = point(2, 2)',
				'L = point(6, 3)',
				'd = droite(K, L)',
				'A = point(3, 5)',
				'```'
			].join('\n')
		},
		{
			title: 'Épure : bissectrice',
			statement: [
				'Trace la bissectrice de l’angle AOB.',
				'',
				'```figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite d = bissectrice(A, O, B)',
				'gestes: 4',
				'tracer: c = cercle(O, passant=A)',
				'tracer: P = intersection(c, v, 2)',
				'tracer: k = cercle(A, passant=O)',
				'tracer: m = cercle(P, passant=O)',
				'tracer: Q = intersection(k, m, 1)',
				'tracer: R = intersection(k, m, 2)',
				'tracer: d = droite(Q, R)',
				'---',
				'O = point(1, 1)',
				'A = point(6, 1)',
				'B = point(4, 7)',
				'u = demidroite(O, A)',
				'v = demidroite(O, B)',
				'```'
			].join('\n')
		},
		{
			title: 'Monnaie à construire',
			statement: 'Paie le ballon à 35 €.\n\n```monnaie\nconstruire: 35\n```'
		},
		{
			title: 'Tableau de signes à compléter',
			statement: [
				'Complète le tableau de signes de $(x+3)(x-2)$.',
				'',
				'```variation',
				'variable: x',
				'domain: -inf, ?-3, 2, +inf',
				'',
				'sign: (x+3)(x-2)',
				'  -inf,-3: ?+',
				'  -3: ?z',
				'  -3,2: -',
				'  2: z',
				'  2,+inf: ?+',
				'```'
			].join('\n')
		},
		{
			title: 'Calcul avec une figure de travail (absente du résultat)',
			statement: [
				'Calcule $3+5=?$.',
				'',
				'```figure-de-travail',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'outils: droite',
				'---',
				'A = point(1, 2)',
				'```'
			].join('\n'),
			blanks: [{ expectedAnswer: '8' }]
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
			variations: [{ statement: c.statement, ...(c.blanks && { blanks: c.blanks }), variables: [] }]
		} as unknown as QuestionTemplate;
		const r = generateInstance(template, 1);
		return r.success ? r.instance : null;
	}

	const rows = CASES.map((c) => ({ c, instance: instanceOf(c) }));
</script>

<div class="container mx-auto max-w-5xl space-y-10 p-6">
	<h1 class="text-2xl font-bold">Résultat attendu</h1>
	{#each rows as { c, instance }, i (c.title)}
		<section class="space-y-3" data-testid="banc-{i}">
			<h2 class="text-lg font-semibold">{c.title}</h2>
			{#if instance}
				<div class="grid gap-6 md:grid-cols-2">
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Énoncé</p>
						<FlashCard {instance} interactive={false} size="md" />
					</div>
					<div>
						<p class="mb-2 text-sm text-muted-foreground">Résultat attendu</p>
						<div class="rounded-lg border p-4">
							<ExpectedResultView result={buildExpectedResult(instance)} />
						</div>
					</div>
				</div>
			{:else}
				<p class="text-destructive">Énoncé non généré.</p>
			{/if}
		</section>
	{/each}
</div>
