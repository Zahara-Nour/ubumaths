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
	import type { StudentAnswer } from '#lib/utils/answer-validator.ts';
	import {
		REAL_CASES,
		drawOf,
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
	const inventedCount = REAL_CASES.filter((c) => c.invented).length;
	const params = page.url.searchParams;
	const askedGroup = params.get('famille');
	const askedKind = params.get('sorte');
	const askedMode = params.get('mode');
	// Une sorte demandée seule : toutes les familles, pour qu'elle soit trouvée
	let group = $state(
		askedGroup && GROUP_ITEMS.some((i) => i.value === askedGroup)
			? askedGroup
			: askedKind
				? ALL
				: 'Choix'
	);
	let kind = $state(askedKind && REAL_CASES.some((c) => c.id === askedKind) ? askedKind : ALL);
	let mode = $state(askedMode && MODE_ITEMS.some((i) => i.value === askedMode) ? askedMode : ALL);
	// Saisie : retournable seulement après « Valider », comme dans `TypingSeries` ; une carte
	// retirée par un filtre repart vierge à son retour, son « validé » aussi (`keepShown`)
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

	/** Après un filtre : « validé » gardé seulement pour les cartes encore montées */
	function keepShown() {
		const keys = new Set(shown.flatMap((item) => situationsOf(item).map((s) => s.key)));
		submitted = Object.fromEntries(Object.entries(submitted).filter(([key]) => keys.has(key)));
	}

	function changeGroup() {
		kind = ALL;
		keepShown();
	}
</script>

<section class="space-y-6" data-testid="banc-carte">
	<div class="space-y-2">
		<h2 class="text-2xl font-semibold">Banc de la carte : vrais modèles</h2>
		<p class="text-sm text-muted-foreground">
			{REAL_CASES.filter((c) => !c.invented).length} modèles publiés, un par sorte de case, tirés toujours
			de la même façon{#if inventedCount > 0}, et {inventedCount}
				{inventedCount > 1 ? 'modèles inventés pour des sortes' : 'modèle inventé pour une sorte'} qu’aucun
				modèle publié n’a encore{/if}. Chaque carte porte son nom : « sorte · mode ».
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
			onValueChange={keepShown}
			fitContent
		/>
		<MySelect
			triggerAriaLabel="Mode"
			type="single"
			items={MODE_ITEMS}
			bind:value={mode}
			onValueChange={keepShown}
			fitContent
		/>
	</div>

	{#each shown as item (item.id)}
		{@const draw = drawOf(item)}
		<article class="space-y-3 border-t pt-4" data-cas={item.id}>
			<header>
				<h3 class="text-lg font-semibold">{item.group} · {item.kind}</h3>
				<p class="text-sm text-muted-foreground">
					{item.invented ? 'Modèle inventé, pas en prod' : 'Modèle'} « {templateOf(item.id).title} » ({item.id})
					· réponse fausse jouée : {item.wrongNote}
				</p>
			</header>
			{#if 'error' in draw}
				<p class="text-sm text-destructive">Tirage impossible : {draw.error}</p>
			{:else}
				{@const instance = draw.instance}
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
	{:else}
		<p class="text-sm text-muted-foreground">Aucune carte pour ces filtres.</p>
	{/each}
</section>
