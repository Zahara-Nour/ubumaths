<!--
	Banc étendu de la carte unique (chantier `corrections-modeles`)
	==============================================================

	De vrais modèles publiés (`cas-reels.ts`), un par sorte de case, chacun dans les
	trois modes de la carte : Flash-card (retournée à la main, sans réponse), Saisie
	(on répond, « Valider » la retourne) et Résultat d'un contrôle (réponse enregistrée,
	ouverte sur le verso : juste, fausse typique, en partie juste, sans réponse).

	Filtres par famille, par sorte et par mode ; d'emblée par l'adresse pour `pnpm voir` :
	`?famille=Gestes&sorte=d0f7d7a8&mode=controle`.
-->
<script lang="ts">
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { page } from '$app/state';
	import type { QuestionInstance } from '#lib/questions/types.ts';
	import type { StudentAnswer } from '#lib/utils/answer-validator.ts';
	import {
		REAL_CASES,
		instanceOf,
		recordedAnswer,
		recordedStates,
		templateOf,
		type CaseGroup,
		type RealCase,
		type RecordedState
	} from './cas-reels.ts';

	// Types
	type Mode = 'flash' | 'saisie' | 'controle';

	interface Situation {
		key: string;
		label: string;
		mode: Mode;
		answer?: StudentAnswer;
	}

	// Constantes
	const ALL = 'toutes';
	const GROUPS: CaseGroup[] = ['Choix', 'Cases', 'Calcul', 'Gestes'];
	const GROUP_ITEMS = [
		{ value: ALL, label: 'Toutes les familles' },
		...GROUPS.map((g) => ({ value: g, label: g }))
	];
	const MODE_ITEMS = [
		{ value: ALL, label: 'Tous les modes' },
		{ value: 'flash', label: 'Flash-card' },
		{ value: 'saisie', label: 'Saisie' },
		{ value: 'controle', label: 'Résultat d’un contrôle' }
	];
	const STATE_LABELS: Record<RecordedState, string> = {
		juste: 'Contrôle · juste',
		fausse: 'Contrôle · fausse',
		partielle: 'Contrôle · en partie juste',
		vide: 'Contrôle · sans réponse'
	};

	// Variables
	const params = page.url.searchParams;
	let group = $state(params.get('famille') ?? 'Choix');
	let kind = $state(params.get('sorte') ?? ALL);
	let mode = $state(params.get('mode') ?? ALL);
	// Saisie : retournable seulement après « Valider », comme dans `TypingSeries`
	let submitted = $state<Record<string, boolean>>({});

	const kindItems = $derived([
		{ value: ALL, label: 'Toutes les sortes' },
		...REAL_CASES.filter((c) => group === ALL || c.group === group).map((c) => ({
			value: c.id,
			label: c.kind
		}))
	]);
	const shown = $derived(
		REAL_CASES.filter(
			(c) => (group === ALL || c.group === group) && (kind === ALL || c.id === kind)
		)
	);
	const instances = $derived(
		new Map<string, QuestionInstance>(shown.map((c) => [c.id, instanceOf(c)]))
	);

	// Functions
	function situationsOf(item: RealCase): Situation[] {
		const all: Situation[] = [
			{ key: `${item.id}-flash`, label: 'Flash-card', mode: 'flash' },
			{ key: `${item.id}-saisie`, label: 'Saisie', mode: 'saisie' },
			...recordedStates(item).map((state) => ({
				key: `${item.id}-${state}`,
				label: STATE_LABELS[state],
				mode: 'controle' as const,
				answer: recordedAnswer(item, state)
			}))
		];
		return all.filter((s) => mode === ALL || s.mode === mode);
	}

	function changeGroup() {
		kind = ALL;
	}
</script>

<section class="space-y-6" data-testid="banc-carte">
	<div class="space-y-2">
		<h2 class="text-2xl font-semibold">Banc de la carte : vrais modèles</h2>
		<p class="text-sm text-muted-foreground">
			{REAL_CASES.length} modèles publiés, un par sorte de case, tirés toujours de la même façon. Chaque
			carte porte son nom : « sorte · mode ».
		</p>
	</div>

	<div class="flex flex-wrap gap-3">
		<MySelect
			triggerAriaLabel="Famille"
			type="single"
			items={GROUP_ITEMS}
			bind:value={group}
			onValueChange={changeGroup}
			fitContent
		/>
		<MySelect
			triggerAriaLabel="Sorte de question"
			type="single"
			items={kindItems}
			bind:value={kind}
			fitContent
		/>
		<MySelect
			triggerAriaLabel="Mode"
			type="single"
			items={MODE_ITEMS}
			bind:value={mode}
			fitContent
		/>
	</div>

	{#each shown as item (item.id)}
		{@const instance = instances.get(item.id)}
		<article class="space-y-3 border-t pt-4" data-cas={item.id}>
			<header>
				<h3 class="text-lg font-semibold">{item.group} · {item.kind}</h3>
				<p class="text-sm text-muted-foreground">
					Modèle « {templateOf(item.id).title} » ({item.id}) · réponse fausse jouée : {item.wrongNote}
				</p>
			</header>
			{#if instance}
				<div class="grid gap-6 md:grid-cols-2 xl:grid-cols-3">
					{#each situationsOf(item) as situation (situation.key)}
						<div class="space-y-2" data-situation={situation.key}>
							<h4 class="text-sm font-medium">{item.kind} · {situation.label}</h4>
							<FlashCard
								{instance}
								interactive={situation.mode === 'saisie'}
								answer={situation.answer}
								flipOnSubmit={situation.mode === 'saisie'}
								startFlipped={situation.mode === 'controle'}
								flippable={situation.mode !== 'saisie' || submitted[situation.key] === true}
								onAnswerSubmit={() => (submitted[situation.key] = true)}
								size="sm"
							/>
						</div>
					{/each}
				</div>
			{/if}
		</article>
	{/each}
</section>
