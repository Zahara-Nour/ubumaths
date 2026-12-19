<!--
@component
Le Polonais masqué, partie solo contre l'ordinateur (lot 2, docs/wip/qui-est-ce-progress.md).
Sans compte : la partie est gardée dans le navigateur (D9) et reprise après un rechargement.
-->
<script lang="ts">
	import { onDestroy, onMount } from 'svelte';

	import MySelect from '#lib/components/MySelect.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		COMPUTER,
		computerPlays,
		newSoloGame,
		parseSoloSave,
		questionFact,
		questionFromKey,
		questionKey,
		questionText,
		QUESTIONS_2_99,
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
		type ComputerLevel,
		type GameState,
		type MoveResult
	} from '#lib/games/polonais-masque/index.ts';
	import CardGrid from './CardGrid.svelte';
	import EndReport from './EndReport.svelte';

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

	const QUESTION_ITEMS = QUESTIONS_2_99.map((question) => ({
		value: questionKey(question),
		label: questionText(question)
	}));

	// ============================================================================
	// Variables
	// ============================================================================

	let level = $state<ComputerLevel | null>(null);
	let game = $state<GameState | null>(null);
	let thinking = $state(false);
	let questionChoice = $state<string | undefined>(undefined);
	let guessChoice = $state<string | undefined>(undefined);
	let computerTimer: ReturnType<typeof setTimeout> | undefined;

	const opponentLevel = $derived(LEVELS.find((l) => l.value === level));
	const opponent = $derived(opponentLevel?.name ?? '');
	const opponentThe = $derived(opponentLevel?.the ?? '');
	const opponentTo = $derived(opponentLevel?.to ?? '');
	const trapped = $derived(new Set(game?.trap[STUDENT].map((m) => m.card) ?? []));
	const finished = $derived(game?.phase === 'finished');
	const wrongTrapList = $derived(game && finished ? wrongTraps(game, STUDENT) : []);
	const wrongCards = $derived(new Set(wrongTrapList.map((w) => w.card)));
	const lastExchange = $derived(game?.exchanges.at(-1) ?? null);
	const computerLeft = $derived(game ? game.grid.length - game.trap[COMPUTER].length : 0);
	const guessItems = $derived(
		(game?.grid ?? []).map((card) => ({ value: String(card), label: `Est-ce ${card} ?` }))
	);
	/** La dernière réponse de l'élève était fausse : l'ordinateur rejoue (D3). */
	const studentWasWrong = $derived(
		lastExchange !== null &&
			lastExchange.asker === COMPUTER &&
			lastExchange.given !== lastExchange.truth &&
			game?.turn === COMPUTER &&
			game.phase !== 'finished'
	);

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
		game = result.state;
		persist();
		if (game.turn === COMPUTER && game.phase === 'asking') scheduleComputer();
		return true;
	}

	function scheduleComputer() {
		clearTimeout(computerTimer);
		thinking = true;
		computerTimer = setTimeout(() => {
			thinking = false;
			if (game === null || level === null) return;
			apply(computerPlays(game, level, Math.random));
		}, COMPUTER_DELAY_MS);
	}

	function start(chosen: ComputerLevel) {
		clearTimeout(computerTimer);
		thinking = false;
		level = chosen;
		questionChoice = undefined;
		guessChoice = undefined;
		apply({ ok: true, state: newSoloGame(Math.random) });
	}

	function backToLevels() {
		clearTimeout(computerTimer);
		thinking = false;
		game = null;
		level = null;
		try {
			localStorage.removeItem(SOLO_STORAGE_KEY);
		} catch {
			// rien à effacer
		}
	}

	function handleAsk() {
		if (game === null || questionChoice === undefined) return;
		const question = questionFromKey(questionChoice);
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

	onMount(() => {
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
	});

	onDestroy(() => clearTimeout(computerTimer));
</script>

{#if game === null || level === null}
	<section class="space-y-4" aria-labelledby="choix-adversaire">
		<h2 id="choix-adversaire" class="text-xl font-semibold">Choisis ton adversaire</h2>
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
	</section>
{:else}
	<div class="space-y-4">
		<div
			class="flex flex-wrap items-center justify-between gap-x-3 gap-y-1 rounded-lg bg-muted/50 px-3 py-2"
		>
			<p>
				Ton Polonais :
				<strong
					class="ml-1 rounded bg-primary px-2 py-0.5 text-lg text-primary-foreground tabular-nums"
					>{game.secrets[STUDENT]}</strong
				>
			</p>
			<p class="text-sm text-muted-foreground">
				Il reste {computerLeft} nombre{computerLeft > 1 ? 's' : ''}
				{opponentTo}.
			</p>
		</div>

		<section class="space-y-3 rounded-lg border border-border p-4" aria-live="polite">
			{#if studentWasWrong && lastExchange !== null}
				<p class="rounded-md bg-destructive/10 p-2 text-destructive">
					Tu as répondu {yesNo(lastExchange.given)}, mais {questionFact(
						game.secrets[STUDENT],
						lastExchange.question
					)}. {opponent} rejoue.
				</p>
			{/if}
			{#if game.outcome !== null}
				{@const won = game.outcome.winner === STUDENT}
				<h2 class="text-xl font-semibold">{won ? 'Gagné !' : 'Perdu…'}</h2>
				<p>
					{#if won}
						Tu as démasqué le Polonais : c'était {game.secrets[COMPUTER]}.
					{:else if game.outcome.reason === 'wrong_guess' && game.outcome.winner === COMPUTER}
						Ce n'était pas le bon nombre : le Polonais était {game.secrets[COMPUTER]}.
					{:else}
						{opponent} a démasqué ton Polonais, {game.secrets[STUDENT]}. Le sien était {game
							.secrets[COMPUTER]}.
					{/if}
				</p>
				<div class="flex flex-wrap gap-2">
					<Button onclick={() => level && start(level)}>Rejouer contre {opponentThe}</Button>
					<Button variant="outline" onclick={backToLevels}>Changer d'adversaire</Button>
				</div>
			{:else if game.turn === STUDENT && game.phase === 'asking'}
				<h2 class="font-semibold">À toi de jouer</h2>
				<div class="flex flex-col gap-2 sm:flex-row">
					<div class="min-w-0 sm:flex-1">
						<MySelect
							items={QUESTION_ITEMS}
							bind:value={questionChoice}
							placeholder="Choisis une question"
							triggerAriaLabel={questionChoice
								? `Question choisie : ${QUESTION_ITEMS.find((i) => i.value === questionChoice)?.label}`
								: 'Choisis une question'}
						/>
					</div>
					<Button onclick={handleAsk} disabled={questionChoice === undefined}>Demander</Button>
				</div>
				<p class="pt-1 text-sm text-muted-foreground">
					Ou démasque-le, si tu penses l'avoir trouvé (un nombre faux et tu perds) :
				</p>
				<div class="flex gap-2">
					<div class="min-w-0 flex-1">
						<MySelect
							items={guessItems}
							bind:value={guessChoice}
							placeholder="Est-ce … ?"
							triggerAriaLabel={guessChoice
								? `Est-ce ${guessChoice} ?`
								: 'Choisis le nombre à démasquer'}
						/>
					</div>
					<Button variant="outline" onclick={handleGuess} disabled={guessChoice === undefined}
						>Démasquer</Button
					>
				</div>
			{:else if game.turn === STUDENT && game.phase === 'trapping' && lastExchange !== null}
				<h2 class="font-semibold">
					{opponent} répond : <span class="uppercase">{yesNo(lastExchange.truth)}</span>
				</h2>
				<p class="text-sm text-muted-foreground">{questionText(lastExchange.question)}</p>
				<p>Passe à la trappe les nombres qui ne peuvent plus être le Polonais, puis :</p>
				<Button onclick={handleEndTurn}>Fin de mon tour</Button>
			{:else if game.turn === COMPUTER && game.phase === 'answering' && game.pendingQuestion !== null}
				<h2 class="font-semibold">{opponent} te demande :</h2>
				<p class="text-lg">
					{questionText(game.pendingQuestion)}
					<span class="text-sm text-muted-foreground">(ton nombre : {game.secrets[STUDENT]})</span>
				</p>
				<div class="flex gap-2">
					<Button class="min-w-24" onclick={() => handleAnswer(true)}>Oui</Button>
					<Button class="min-w-24" variant="outline" onclick={() => handleAnswer(false)}>Non</Button
					>
				</div>
			{:else}
				<p class="text-muted-foreground">{opponent} réfléchit{thinking ? '…' : '.'}</p>
			{/if}
		</section>

		<CardGrid
			grid={game.grid}
			{trapped}
			revealed={finished ? game.secrets[COMPUTER] : null}
			wrong={wrongCards}
			ontoggle={handleToggle}
		/>

		{#if finished}
			<EndReport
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
								<span class="text-destructive">(faux : c'était {yesNo(exchange.truth)})</span>
							{/if}
						</li>
					{/each}
				</ol>
			</section>
		{/if}
	</div>
{/if}
