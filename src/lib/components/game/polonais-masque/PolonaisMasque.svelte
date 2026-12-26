<!--
@component
Cache-cache, partie solo contre l'ordinateur (lot 2, docs/archive/wip/qui-est-ce-progress.md).
Sans compte : la partie est gardée dans le navigateur (D9) et reprise après un rechargement.
-->
<script lang="ts">
	import { onDestroy, onMount, tick, type Snippet } from 'svelte';

	import MySelect from '#lib/components/MySelect.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		cardName,
		cardReveal,
		COMPUTER,
		computerPlays,
		DEFAULT_PACK,
		isDuelPackId,
		newSoloGame,
		parseSoloSave,
		questionFact,
		questionFromKey,
		questionKey,
		questionsOf,
		questionText,
		rewardText,
		PACK_IDS,
		PACK_WORDS,
		PACKS,
		serializeSoloSave,
		SOLO_STORAGE_KEY,
		STUDENT,
		studentAnswers,
		studentAsks,
		studentEndsTurn,
		trap,
		untrap,
		guess,
		wrongTraps,
		type CacheCacheReward,
		type ComputerLevel,
		type DuelPackId,
		type GameState,
		type MoveResult,
		type PackId
	} from '#lib/games/polonais-masque/index.ts';
	import CardFace from './CardFace.svelte';
	import CardGrid from './CardGrid.svelte';
	import EndReport from './EndReport.svelte';

	// ============================================================================
	// Types
	// ============================================================================

	interface Props {
		/**
		 * Sous le choix de l'adversaire : « Défier un camarade » (lot 3c), avec le pack choisi (lot 4c),
		 * s'il se joue en duel (tous, les courbes depuis le lot 7c)
		 */
		challenge?: Snippet<[DuelPackId]>;
		/** Lot 6 : ce qu'il faut savoir du compte pour la gidouille ; null pour un visiteur */
		player?: { role: string; hasSchool: boolean; canPlay: boolean } | null;
	}

	/** La gidouille d'une victoire (lot 6, D43) */
	type RewardState =
		| { state: 'none' }
		| { state: 'sending' }
		| { state: 'done'; reward: CacheCacheReward }
		| { state: 'failed' };

	// ============================================================================
	// Constantes
	// ============================================================================

	const COMPUTER_DELAY_MS = 900;

	/** `the` et `to` : le nom dans la phrase (« le Galopin », « au Galopin »). */
	const LEVELS: {
		value: ComputerLevel;
		name: string;
		the: string;
		to: string;
		description: string;
	}[] = [
		{
			value: 'galopin',
			name: 'Le Galopin',
			the: 'le Galopin',
			to: 'au Galopin',
			description: 'Il pose ses questions un peu au hasard. Pour commencer.'
		},
		{
			value: 'czar',
			name: 'Le Czar',
			the: 'le Czar',
			to: 'au Czar',
			description: 'Chacune de ses questions coupe la grille au plus juste. Redoutable.'
		}
	];

	// ============================================================================
	// Variables
	// ============================================================================

	let { challenge, player = null }: Props = $props();

	/** Faux tant que la sauvegarde n'est pas lue : rien à toucher avant (un clic l'écraserait). */
	let loaded = $state(false);
	let root = $state<HTMLElement | undefined>(undefined);
	let level = $state<ComputerLevel | null>(null);
	/** Le pack choisi pour la prochaine partie (D29) ; une partie en cours garde le sien. */
	let packChoice = $state<PackId>(DEFAULT_PACK);
	let game = $state<GameState | null>(null);
	let thinking = $state(false);
	let questionChoice = $state<string | undefined>(undefined);
	let guessChoice = $state<string | undefined>(undefined);
	let computerTimer: ReturnType<typeof setTimeout> | undefined;
	let reward = $state<RewardState>({ state: 'none' });
	/** Le pack et l'adversaire de la victoire envoyée (pour « Réessayer ») */
	let wonGame: { pack: PackId; level: ComputerLevel } | null = null;

	const opponentLevel = $derived(LEVELS.find((l) => l.value === level));
	const opponent = $derived(opponentLevel?.name ?? '');
	const opponentThe = $derived(opponentLevel?.the ?? '');
	const opponentTo = $derived(opponentLevel?.to ?? '');
	const pack = $derived(game?.pack ?? packChoice);
	/** « nombre » ou « figure », et ce qui s'accorde avec */
	const words = $derived(PACK_WORDS[pack]);
	const the = $derived(words.feminine ? 'la' : 'le');
	const questionItems = $derived(
		questionsOf(pack).map((question) => ({
			value: questionKey(question),
			label: questionText(question)
		}))
	);
	const trapped = $derived(new Set(game?.trap[STUDENT].map((m) => m.card) ?? []));
	const finished = $derived(game?.phase === 'finished');
	const wrongTrapList = $derived(game && finished ? wrongTraps(game, STUDENT) : []);
	const wrongCards = $derived(new Set(wrongTrapList.map((w) => w.card)));
	const lastExchange = $derived(game?.exchanges.at(-1) ?? null);
	const computerLeft = $derived(game ? game.grid.length - game.trap[COMPUTER].length : 0);
	const guessItems = $derived(
		(game?.grid ?? []).map((card) => ({
			value: String(card),
			label: `Est-ce ${cardName(pack, game?.grid ?? [], card)} ?`
		}))
	);
	/** La dernière réponse de l'élève était fausse : l'ordinateur rejoue (D3). */
	const studentWasWrong = $derived(
		lastExchange !== null &&
			lastExchange.asker === COMPUTER &&
			lastExchange.given !== lastExchange.truth &&
			game?.turn === COMPUTER &&
			game.phase !== 'finished'
	);
	const correctionText = $derived(
		game !== null && studentWasWrong && lastExchange !== null
			? `Tu as répondu ${yesNo(lastExchange.given)}, mais ${questionFact(game.secrets[STUDENT], lastExchange.question)}. ${opponent} rejoue.`
			: ''
	);
	const outcomeText = $derived.by(() => {
		if (game === null || game.outcome === null) return '';
		const hidden = cardReveal(game.pack, game.grid, game.secrets[COMPUTER]);
		if (game.outcome.winner === STUDENT) return `Tu as trouvé sa carte cachée : c'était ${hidden}.`;
		if (game.outcome.reason === 'wrong_guess') {
			const good = words.feminine ? 'la bonne' : 'le bon';
			return `Ce n'était pas ${good} ${words.noun} : sa carte cachée était ${hidden}.`;
		}
		const mine = cardReveal(game.pack, game.grid, game.secrets[STUDENT]);
		return `${opponent} a trouvé ta carte cachée, ${mine}. La sienne était ${hidden}.`;
	});
	/** La seule phrase lue par le lecteur d'écran à chaque changement de tour. */
	const announcement = $derived.by(() => {
		if (game === null) return '';
		if (game.outcome !== null) {
			return `${game.outcome.winner === STUDENT ? 'Gagné !' : 'Perdu…'} ${outcomeText}`;
		}
		if (game.turn === STUDENT && game.phase === 'asking') return 'À toi de jouer.';
		if (game.phase === 'trapping' && lastExchange !== null) {
			return `${opponent} répond : ${yesNo(lastExchange.truth)}.`;
		}
		const correction = correctionText === '' ? '' : `${correctionText} `;
		if (game.phase === 'answering' && game.pendingQuestion !== null) {
			return `${correction}${opponent} te demande : ${questionText(game.pendingQuestion)}`;
		}
		return `${correction}${opponent} réfléchit.`;
	});

	// ============================================================================
	// Functions
	// ============================================================================

	function persist() {
		if (game === null || level === null) return;
		try {
			localStorage.setItem(
				SOLO_STORAGE_KEY,
				serializeSoloSave({ version: 1, level, state: $state.snapshot(game) as GameState })
			);
		} catch {
			// stockage plein ou interdit : la partie continue sans sauvegarde
		}
	}

	function apply(result: MoveResult): boolean {
		if (!result.ok) return false;
		const wasOver = game?.outcome != null;
		game = result.state;
		if (!wasOver && game.outcome?.winner === STUDENT && level !== null) {
			wonGame = { pack: game.pack, level };
			void sendWin();
		}
		persist();
		if (game.turn === COMPUTER && game.phase === 'asking') scheduleComputer();
		void tick().then(focusPanelIfLost);
		return true;
	}

	/**
	 * Le bouton touché disparaît quand le tour change : le focus tomberait sur la page. On le pose
	 * alors sur le titre du panneau, pour le clavier et le lecteur d'écran.
	 */
	function focusPanelIfLost() {
		const active = document.activeElement;
		if (active !== null && active !== document.body && active.isConnected) return;
		root?.querySelector<HTMLElement>('h2[tabindex="-1"]')?.focus();
	}

	/** Une seule minuterie à la fois : une carte touchée pendant qu'il réfléchit ne la relance pas. */
	function scheduleComputer() {
		if (computerTimer !== undefined) return;
		thinking = true;
		computerTimer = setTimeout(() => {
			computerTimer = undefined;
			thinking = false;
			if (game === null || level === null) return;
			apply(computerPlays(game, level, Math.random));
		}, COMPUTER_DELAY_MS);
	}

	function stopComputer() {
		clearTimeout(computerTimer);
		computerTimer = undefined;
		thinking = false;
	}

	/**
	 * Lot 6 (D40) : une victoire d'élève part au serveur, qui verse la gidouille du jour. Un
	 * visiteur, un prof, un élève sans consentement : rien n'est envoyé.
	 */
	async function sendWin() {
		if (wonGame === null || player?.role !== 'student' || !player.canPlay) return;
		if (!player.hasSchool) {
			reward = { state: 'done', reward: 'sans_ecole' };
			return;
		}
		reward = { state: 'sending' };
		try {
			const response = await fetch('/api/games/polonais-masque/solo/win', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(wonGame)
			});
			const data: unknown = response.ok ? await response.json() : null;
			const value =
				typeof data === 'object' && data !== null && 'reward' in data ? data.reward : null;
			reward =
				value === 'versee' || value === 'deja_gagnee' || value === 'sans_ecole'
					? { state: 'done', reward: value }
					: { state: 'failed' };
		} catch {
			reward = { state: 'failed' };
		}
	}

	function start(chosen: ComputerLevel) {
		stopComputer();
		reward = { state: 'none' };
		wonGame = null;
		level = chosen;
		questionChoice = undefined;
		guessChoice = undefined;
		apply({ ok: true, state: newSoloGame(Math.random, game?.pack ?? packChoice) });
	}

	function backToLevels() {
		stopComputer();
		reward = { state: 'none' };
		wonGame = null;
		if (game !== null) packChoice = game.pack;
		game = null;
		level = null;
		try {
			localStorage.removeItem(SOLO_STORAGE_KEY);
		} catch {
			// rien à effacer
		}
		void tick().then(focusPanelIfLost);
	}

	function handleAsk() {
		if (game === null || questionChoice === undefined) return;
		const question = questionFromKey(questionChoice, game.pack);
		if (question === undefined) return;
		if (apply(studentAsks(game, question))) questionChoice = undefined;
	}

	function handleGuess() {
		if (game === null || guessChoice === undefined) return;
		apply(guess(game, STUDENT, Number(guessChoice)));
	}

	function handleToggle(card: number) {
		if (game === null) return;
		apply(trapped.has(card) ? untrap(game, STUDENT, card) : trap(game, STUDENT, card));
	}

	function handleEndTurn() {
		if (game === null) return;
		apply(studentEndsTurn(game));
	}

	function handleAnswer(value: boolean) {
		if (game === null) return;
		apply(studentAnswers(game, value));
	}

	function yesNo(value: boolean): string {
		return value ? 'oui' : 'non';
	}

	function readSave() {
		let raw: string | null = null;
		try {
			raw = localStorage.getItem(SOLO_STORAGE_KEY);
		} catch {
			return;
		}
		const save = parseSoloSave(raw);
		if (save === null) return;
		level = save.level;
		game = save.state;
		if (game.turn === COMPUTER && game.phase === 'asking') scheduleComputer();
	}

	onMount(() => {
		readSave();
		loaded = true;
	});

	onDestroy(() => clearTimeout(computerTimer));
</script>

<div bind:this={root}>
	<p role="status" class="sr-only">{announcement}</p>
	{#if !loaded}
		<p class="text-muted-foreground">Chargement de la partie…</p>
	{:else if game === null || level === null}
		<section class="space-y-4" aria-labelledby="choix-adversaire">
			<h2 id="choix-cartes" class="text-xl font-semibold">Choisis tes cartes</h2>
			<div class="flex flex-wrap gap-2" role="group" aria-labelledby="choix-cartes">
				{#each PACK_IDS as id (id)}
					<Button
						variant={packChoice === id ? 'default' : 'outline'}
						aria-pressed={packChoice === id}
						onclick={() => (packChoice = id)}>{PACKS[id].title}</Button
					>
				{/each}
			</div>
			<h2 id="choix-adversaire" class="pt-2 text-xl font-semibold" tabindex="-1">
				Choisis ton adversaire
			</h2>
			<div class="grid gap-4 sm:grid-cols-2">
				{#each LEVELS as choice (choice.value)}
					<button
						type="button"
						class="rounded-xl border-2 border-border bg-card p-5 text-left transition-colors hover:border-primary focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none"
						onclick={() => start(choice.value)}
					>
						<span class="block text-lg font-semibold">{choice.name}</span>
						<span class="mt-1 block text-sm text-muted-foreground">{choice.description}</span>
					</button>
				{/each}
			</div>
			<!-- Tous les packs se jouent en duel depuis le lot 5c ; un pack neuf, solo seulement, n'a pas de défi -->
			{#if isDuelPackId(packChoice)}
				{@render challenge?.(packChoice)}
			{/if}
		</section>
	{:else}
		<div class="space-y-4">
			<div
				class="flex flex-wrap items-center justify-between gap-x-3 gap-y-1 rounded-lg bg-muted/50 px-3 py-2"
			>
				<p>
					Ta carte cachée :
					<strong
						class="ml-1 inline-flex items-center rounded bg-primary px-2 py-1 align-middle text-lg text-primary-foreground tabular-nums"
						><CardFace
							pack={game.pack}
							card={game.secrets[STUDENT]}
							grid={game.grid}
							small
						/></strong
					>
				</p>
				<p class="text-sm text-muted-foreground">
					Il reste {computerLeft}
					{computerLeft > 1 ? words.nouns : words.noun}
					{opponentTo}.
				</p>
			</div>

			<section class="space-y-3 rounded-lg border border-border p-4">
				{#if correctionText !== ''}
					<p class="rounded-md border-l-4 border-destructive bg-destructive/10 p-2">
						{correctionText}
					</p>
				{/if}
				{#if game.outcome !== null}
					<h2 class="text-xl font-semibold" tabindex="-1">
						{game.outcome.winner === STUDENT ? 'Gagné !' : 'Perdu…'}
					</h2>
					<p>{outcomeText}</p>
					{#if game.outcome.winner === STUDENT}
						<div aria-live="polite" class="text-sm text-muted-foreground">
							{#if player === null}
								<p>
									<a href="/auth/login" class="text-primary underline-offset-4 hover:underline"
										>Connecte-toi</a
									> pour gagner des gidouilles.
								</p>
							{:else if player.role === 'student' && !player.canPlay}
								<p>Consentement parental requis pour gagner des gidouilles.</p>
							{:else if reward.state === 'sending'}
								<p>Enregistrement de ta victoire…</p>
							{:else if reward.state === 'done'}
								<p class={reward.reward === 'versee' ? 'text-foreground' : ''}>
									{rewardText(reward.reward)}
								</p>
							{:else if reward.state === 'failed'}
								<p class="text-destructive">{rewardText('echec')}</p>
								<Button variant="outline" size="sm" onclick={sendWin}>Réessayer</Button>
							{/if}
						</div>
					{/if}
					<div class="flex flex-wrap gap-2">
						<Button onclick={() => level && start(level)}>Rejouer contre {opponentThe}</Button>
						<Button variant="outline" onclick={backToLevels}>Changer d'adversaire</Button>
					</div>
				{:else if game.turn === STUDENT && game.phase === 'asking'}
					<h2 class="font-semibold" tabindex="-1">À toi de jouer</h2>
					<div class="flex flex-col gap-2 sm:flex-row">
						<div class="min-w-0 sm:flex-1">
							<MySelect
								items={questionItems}
								bind:value={questionChoice}
								placeholder="Choisis une question"
								triggerAriaLabel={questionChoice
									? `Question choisie : ${questionItems.find((i) => i.value === questionChoice)?.label}`
									: 'Choisis une question'}
							/>
						</div>
						<Button onclick={handleAsk} disabled={questionChoice === undefined}>Demander</Button>
					</div>
					<p class="pt-1 text-sm text-muted-foreground">
						Ou devine-la, si tu penses l'avoir trouvée (une erreur et tu perds) :
					</p>
					<div class="flex gap-2">
						<div class="min-w-0 flex-1">
							<MySelect
								items={guessItems}
								bind:value={guessChoice}
								placeholder="Est-ce … ?"
								triggerAriaLabel={guessChoice
									? `Est-ce ${cardName(game.pack, game.grid, Number(guessChoice))} ?`
									: `Est-ce … ? Choisis ${the} ${words.noun} à deviner`}
							/>
						</div>
						<Button variant="outline" onclick={handleGuess} disabled={guessChoice === undefined}
							>Deviner</Button
						>
					</div>
				{:else if game.turn === STUDENT && game.phase === 'trapping' && lastExchange !== null}
					<h2 class="font-semibold" tabindex="-1">
						{opponent} répond : <span class="uppercase">{yesNo(lastExchange.truth)}</span>
					</h2>
					<p class="text-sm text-muted-foreground">{questionText(lastExchange.question)}</p>
					<p>
						Passe à la trappe les {words.nouns} qui ne peuvent plus être sa carte cachée, puis :
					</p>
					<Button onclick={handleEndTurn}>Fin de mon tour</Button>
				{:else if game.turn === COMPUTER && game.phase === 'answering' && game.pendingQuestion !== null}
					<h2 class="font-semibold" tabindex="-1">{opponent} te demande :</h2>
					<p class="text-lg">
						{questionText(game.pendingQuestion)}
						<span class="text-sm text-muted-foreground"
							>({words.feminine ? 'ta' : 'ton'}
							{words.noun} :
							<CardFace
								pack={game.pack}
								card={game.secrets[STUDENT]}
								grid={game.grid}
								small
							/>)</span
						>
					</p>
					<div class="flex gap-2">
						<Button class="min-w-24" onclick={() => handleAnswer(true)}>Oui</Button>
						<Button class="min-w-24" variant="outline" onclick={() => handleAnswer(false)}
							>Non</Button
						>
					</div>
				{:else}
					<h2 class="font-normal text-muted-foreground" tabindex="-1">
						{opponent} réfléchit{thinking ? '…' : '.'}
					</h2>
				{/if}
			</section>

			{#if PACKS[game.pack].note}
				<p class="text-sm text-muted-foreground">{PACKS[game.pack].note}</p>
			{/if}

			<CardGrid
				pack={game.pack}
				grid={game.grid}
				{trapped}
				revealed={finished ? game.secrets[COMPUTER] : null}
				wrong={wrongCards}
				ontoggle={handleToggle}
			/>

			{#if finished}
				<EndReport
					pack={game.pack}
					grid={game.grid}
					wrongTraps={wrongTrapList}
					wrongAnswers={game.exchanges.filter((e) => e.asker === COMPUTER && e.given !== e.truth)}
					mySecret={game.secrets[STUDENT]}
				/>
			{/if}

			{#if game.exchanges.length > 0}
				<section aria-labelledby="historique-titre">
					<h3 id="historique-titre" class="mb-2 font-semibold">Questions posées</h3>
					<ol class="space-y-1 text-sm">
						{#each game.exchanges as exchange, i (i)}
							<li class="flex flex-wrap gap-x-2">
								<span class="font-medium">{exchange.asker === STUDENT ? 'Toi' : opponent} :</span>
								<span>{questionText(exchange.question)}</span>
								<span class="font-semibold">{yesNo(exchange.given)}</span>
								{#if exchange.given !== exchange.truth}
									<span class="font-medium">(faux : c'était {yesNo(exchange.truth)})</span>
								{/if}
							</li>
						{/each}
					</ol>
				</section>
			{/if}

			{#if !finished}
				<Button variant="ghost" size="sm" onclick={backToLevels}>Abandonner la partie</Button>
			{/if}
		</div>
	{/if}
</div>
