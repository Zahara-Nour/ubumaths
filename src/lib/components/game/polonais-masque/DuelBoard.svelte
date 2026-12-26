<!--
@component
Cache-cache, duel par lien (lot 3c, docs/archive/wip/qui-est-ce-progress.md).
Invitation (« Léa te défie »), attente du créateur (lien, Copier, Partager sur téléphone),
partie, fin. Chaque coup passe par l'API (lot 3b) ; la page de l'autre relit la partie à
l'annonce `moved`, toutes les 30 s (D21) et quand le délai de 5 minutes est passé.
La carte cachée de l'autre n'arrive qu'en fin de partie (D8).
-->
<script lang="ts">
	import { onMount, tick, untrack } from 'svelte';
	import { goto } from '$app/navigation';

	import MySelect from '#lib/components/MySelect.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		cardName,
		PACK_WORDS,
		PACKS,
		questionFromKey,
		questionKey,
		questionsOf,
		questionText,
		rewardText,
		type TrapMark
	} from '#lib/games/polonais-masque/index.ts';
	import {
		answerCorrection,
		askerCorrection,
		countdownText,
		endText,
		isMyMove,
		wrongAnswersOf
	} from '#lib/games/polonais-masque/duel-display.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { DuelView, InvitationView } from '#lib/server/polonais-masque/duel.ts';
	import CardFace from './CardFace.svelte';
	import CardGrid from './CardGrid.svelte';
	import EndReport from './EndReport.svelte';
	import { duelPath, GAME_PATH } from '#lib/games/polonais-masque/paths.ts';

	// ============================================================================
	// Types
	// ============================================================================

	interface Props {
		initial: DuelView | InvitationView;
		/** Consentement parental valide (D24) : sinon ni accepter, ni jouer */
		canPlay: boolean;
		/** Rejoint le canal du duel ; rend de quoi le quitter */
		subscribe: (onMoved: (version: number) => void) => Promise<() => void>;
		/** Navigation (injectée par les tests) */
		navigate?: (href: string) => unknown;
	}

	type Move =
		| { type: 'ask'; question: string }
		| { type: 'answer'; value: boolean }
		| { type: 'end_turn' }
		| { type: 'guess'; card: number }
		| { type: 'resign' };

	// ============================================================================
	// Constantes
	// ============================================================================

	const API = '/api/games/polonais-masque/duel';
	/** D21 : relecture de celui qui attend */
	const POLL_MS = 30_000;
	/** Délai passé : relecture (la fin n'est constatée qu'à la lecture), 3 s au plus souvent */
	const LATE_REFRESH_MS = 3_000;
	const CONSENT = 'Consentement parental requis pour jouer aux jeux. Voir avec l’enseignant.';
	const UNAVAILABLE = 'Le serveur ne répond pas. Réessaie dans un instant.';

	// ============================================================================
	// Variables
	// ============================================================================

	let { initial, canPlay, subscribe, navigate = goto }: Props = $props();

	let current = $state<DuelView | InvitationView>(untrack(() => structuredClone(initial)));
	/** Refus du serveur qui met fin à la page (invitation expirée, prise, autre école…) */
	let failure = $state<{ message: string; canRetry: boolean } | null>(null);
	let root = $state<HTMLElement | undefined>(undefined);
	let sending = $state(false);
	let questionChoice = $state<string | undefined>(undefined);
	let guessChoice = $state<string | undefined>(undefined);
	let confirmResign = $state(false);
	let resignButton = $state<HTMLElement | null>(null);
	let keepPlayingButton = $state<HTMLElement | null>(null);
	let now = $state(new Date());
	let link = $state('');
	let canShare = $state(false);
	/** Trappe touchée, pas encore envoyée (null : rien en attente) */
	let trapPending: number[] | null = null;
	/** Un seul envoi de trappe à la fois : le serveur les reçoit dans l'ordre */
	let trapSending = false;
	/** Change à chaque toucher : une lecture partie avant ne remplace pas la trappe affichée */
	let trapEdits = 0;
	/** Horloge du serveur moins celle de l'appareil (en-tête `Date` des réponses) */
	let clockOffset = 0;
	/** Dernier palier du compte à rebours annoncé (60, 30, 10 s) */
	let countdownStage = $state<number | null>(null);
	let countdownAnnouncement = $state('');
	let lastLateRefresh = 0;

	const view = $derived(current.kind === 'duel' ? current : null);
	/** Le pack de la partie (lot 4c) : questions, cartes lues, « Nouveau défi » */
	const pack = $derived(current.pack);
	const questionItems = $derived(
		questionsOf(pack).map((question) => ({
			value: questionKey(question),
			label: questionText(question)
		}))
	);
	/** Le créateur attend encore, mais son lien a expiré (D13) */
	const invitationExpired = $derived(
		view?.status === 'waiting' &&
			view.expiresAt !== null &&
			Date.parse(view.expiresAt) <= now.getTime()
	);
	const name = $derived(view?.opponentFirstName ?? 'Ton camarade');
	const trapped = $derived(new Set(view?.trap.map((m) => m.card) ?? []));
	const finished = $derived(view?.status === 'finished');
	const end = $derived(view && view.end ? endText(view) : null);
	const wrongCards = $derived(new Set(view?.end?.wrongTraps.map((w) => w.card) ?? []));
	const myMove = $derived(view !== null && isMyMove(view));
	const lastExchange = $derived(view?.exchanges.at(-1) ?? null);
	const countdown = $derived(view ? countdownText(view, now) : null);
	const myCorrection = $derived(view ? answerCorrection(view) : '');
	const theirCorrection = $derived(view ? askerCorrection(view) : '');
	/** « nombre », « figure » ou « courbe » dans les phrases (lot 5c) */
	const words = $derived(PACK_WORDS[pack]);
	const the = $derived(words.feminine ? 'la' : 'le');
	/** Une figure se désigne par sa lettre, jamais par son nom, qui soufflerait les réponses (D34) */
	const guessItems = $derived(
		(view?.grid ?? []).map((card) => ({
			value: String(card),
			label: `Est-ce ${cardName(pack, view?.grid ?? [], card)} ?`
		}))
	);

	/** La seule phrase lue par le lecteur d'écran à chaque changement */
	const announcement = $derived.by(() => {
		if (failure) return failure.message;
		if (current.kind === 'invitation') return `${current.creatorFirstName} te défie.`;
		if (view === null) return '';
		if (view.status === 'waiting') return 'En attente d’un camarade.';
		if (end) return `${end.won ? 'Gagné !' : 'Perdu…'} ${end.text}`;
		if (myMove && view.phase === 'asking') return `${myCorrection} À toi de jouer.`.trim();
		if (myMove && view.phase === 'answering' && view.pendingQuestion) {
			return `${name} te demande : ${questionText(view.pendingQuestion)}`;
		}
		if (myMove && view.phase === 'trapping' && lastExchange) {
			return `${name} répond ${yesNo(lastExchange.truth)} à « ${questionText(lastExchange.question)} ». ${theirCorrection}`.trim();
		}
		return `${myCorrection} ${name} réfléchit.`.trim();
	});

	// ============================================================================
	// Functions
	// ============================================================================

	function yesNo(value: boolean): string {
		return value ? 'oui' : 'non';
	}

	/**
	 * Affiche une vue rendue par le serveur. Ignorée si elle est plus ancienne que celle
	 * affichée (réponse en retard), ou si c'est l'invitation d'une partie déjà rejointe.
	 * `editsAtStart` : le compteur de trappe au départ de la requête ; si l'élève a touché la
	 * trappe depuis, ou si un envoi est en cours, la trappe affichée est gardée.
	 */
	function show(received: DuelView | InvitationView, editsAtStart: number) {
		if (received.kind === 'invitation' && current.kind === 'duel') return;
		if (received.kind === 'duel' && current.kind === 'duel' && received.version < current.version) {
			return;
		}
		const keepTrap =
			received.kind === 'duel' &&
			current.kind === 'duel' &&
			(editsAtStart !== trapEdits || trapSending || trapPending !== null);
		const next: DuelView | InvitationView =
			keepTrap && received.kind === 'duel' && current.kind === 'duel'
				? { ...received, trap: current.trap }
				: received;
		const wasMyMove = myMove;
		// Relecture identique (sondage, retour d'onglet) : rien ne bouge, le focus non plus
		const changed =
			next.kind !== current.kind ||
			(next.kind === 'duel' && current.kind === 'duel' && next.version !== current.version);
		current = next;
		if (next.kind === 'duel' && isMyMove(next) !== wasMyMove) {
			questionChoice = undefined;
			guessChoice = undefined;
		}
		if (changed) void tick().then(focusPanelIfLost);
	}

	/** Le bouton touché a disparu : le focus va au titre du panneau (clavier, lecteur d'écran) */
	function focusPanelIfLost() {
		const active = document.activeElement;
		if (active !== null && active !== document.body && active.isConnected) return;
		root?.querySelector<HTMLElement>('h2[tabindex="-1"]')?.focus();
	}

	async function errorOf(response: Response): Promise<{ message: string; code?: string }> {
		try {
			const body = (await response.json()) as { error?: unknown; code?: unknown };
			return {
				message: typeof body.error === 'string' ? body.error : UNAVAILABLE,
				code: typeof body.code === 'string' ? body.code : undefined
			};
		} catch {
			return { message: UNAVAILABLE };
		}
	}

	function readClock(response: Response) {
		const date = response.headers.get('date');
		const server = date ? Date.parse(date) : NaN;
		if (!Number.isNaN(server)) clockOffset = server - Date.now();
	}

	async function refresh() {
		if (failure) return;
		const edits = trapEdits;
		const response = await fetch(`${API}/${current.duelId}`);
		readClock(response);
		if (response.ok) {
			const body = (await response.json().catch(() => null)) as DuelView | InvitationView | null;
			if (body) show(body, edits);
			return;
		}
		// Invitation prise, expirée, ou introuvable : rien d'autre à faire sur cette page
		if ([404, 409, 410].includes(response.status) && current.kind === 'invitation') {
			failure = { message: (await errorOf(response)).message, canRetry: response.status === 410 };
			void tick().then(focusPanelIfLost);
		}
	}

	async function accept() {
		if (sending || !canPlay) return;
		sending = true;
		try {
			const response = await fetch(`${API}/${current.duelId}/join`, { method: 'POST' });
			if (response.ok) {
				show((await response.json()) as DuelView, trapEdits);
				return;
			}
			const { message, code } = await errorOf(response);
			if (response.status === 409 && code === 'too_many_duels') toaster.error(message);
			else {
				failure = { message, canRetry: response.status === 410 };
				void tick().then(focusPanelIfLost);
			}
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			sending = false;
			void tick().then(focusPanelIfLost);
		}
	}

	async function play(move: Move) {
		if (sending || view === null) return;
		sending = true;
		const edits = trapEdits;
		try {
			const response = await fetch(`${API}/${view.duelId}/move`, {
				method: 'POST',
				headers: { 'content-type': 'application/json' },
				body: JSON.stringify({ ...move, version: view.version })
			});
			readClock(response);
			if (response.ok) {
				show((await response.json()) as DuelView, edits);
				return;
			}
			const { message, code } = await errorOf(response);
			// La partie a bougé, ou ce n'est plus le moment : la page relit, sans alerte…
			if (response.status === 409 && code !== 'too_long') {
				// …sauf pour l'abandon, qui doit savoir qu'il n'a pas eu lieu
				if (move.type === 'resign') toaster.error('La partie a bougé : tu n’as pas abandonné.');
				await refresh();
				return;
			}
			toaster.error(message);
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			sending = false;
			void tick().then(focusPanelIfLost);
		}
	}

	/** D26 : la trappe se touche à tout moment de la partie, même au tour de l'autre */
	function toggle(card: number) {
		if (view === null || view.status !== 'playing') return;
		const cards = trapped.has(card)
			? view.trap.filter((m) => m.card !== card).map((m) => m.card)
			: [...view.trap.map((m) => m.card), card];
		// Tout de suite à l'écran ; le serveur date la carte et rend la trappe qui fait foi
		const optimistic: TrapMark[] = cards.map(
			(c) => view.trap.find((m) => m.card === c) ?? { card: c, afterExchange: null }
		);
		current = { ...view, trap: optimistic };
		trapEdits++;
		trapPending = cards;
		if (!trapSending) void sendTrap();
	}

	/** Envoie la trappe, un envoi à la fois ; un toucher pendant l'envoi part juste après */
	async function sendTrap() {
		trapSending = true;
		try {
			while (trapPending !== null && current.kind === 'duel') {
				const cards = trapPending;
				const edits = trapEdits;
				trapPending = null;
				const response = await fetch(`${API}/${current.duelId}/trap`, {
					method: 'PUT',
					headers: { 'content-type': 'application/json' },
					body: JSON.stringify({ cards })
				});
				if (!response.ok) {
					toaster.error((await errorOf(response)).message);
					// La trappe du serveur fait foi : plus rien en attente, puis relecture
					trapPending = null;
					trapSending = false;
					await refresh();
					return;
				}
				const fresh = (await response.json()) as DuelView;
				// Rien touché depuis cet envoi : la trappe datée par le serveur remplace l'optimiste
				if (
					edits === trapEdits &&
					trapPending === null &&
					current.kind === 'duel' &&
					fresh.version >= current.version
				) {
					current = fresh;
				}
			}
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			trapSending = false;
		}
	}

	function announceCountdown() {
		const left = view?.deadline ? Date.parse(view.deadline) - now.getTime() : Infinity;
		const stage = [10_000, 30_000, 60_000].find((limit) => left <= limit && left > 0) ?? null;
		if (stage === countdownStage) return;
		countdownStage = stage;
		if (stage !== null && countdown) countdownAnnouncement = countdown;
	}

	/** Abandon en deux temps : le focus va au choix le plus sûr, puis revient */
	async function askResign() {
		confirmResign = true;
		await tick();
		keepPlayingButton?.focus();
	}

	async function keepPlaying() {
		confirmResign = false;
		await tick();
		resignButton?.focus();
	}

	function handleAsk() {
		if (questionChoice === undefined || !questionFromKey(questionChoice, pack)) return;
		void play({ type: 'ask', question: questionChoice });
	}

	function handleGuess() {
		if (guessChoice === undefined) return;
		void play({ type: 'guess', card: Number(guessChoice) });
	}

	async function newChallenge() {
		if (sending) return;
		sending = true;
		try {
			// Le nouveau défi garde le pack de la partie
			const response = await fetch(API, {
				method: 'POST',
				headers: { 'content-type': 'application/json' },
				body: JSON.stringify({ pack })
			});
			if (response.ok) {
				const { duelId } = (await response.json()) as { duelId: string };
				failure = null;
				await navigate(duelPath(duelId));
				return;
			}
			toaster.error((await errorOf(response)).message);
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			sending = false;
			void tick().then(focusPanelIfLost);
		}
	}

	async function copyLink() {
		try {
			await navigator.clipboard.writeText(link);
			toaster.success('Lien copié');
		} catch {
			toaster.error('Copie impossible : sélectionne le lien pour le copier.');
		}
	}

	async function shareLink() {
		try {
			await navigator.share({ title: 'Cache-cache', text: 'Je te défie !', url: link });
		} catch {
			// partage annulé
		}
	}

	/**
	 * Le canal n'admet que les deux joueurs : il s'ouvre quand l'élève l'est devenu
	 * (dès l'arrivée, ou après « Accepter »), jamais sur l'invitation.
	 */
	const isPlayer = $derived(current.kind === 'duel');
	$effect(() => {
		if (!isPlayer) return;
		let closed = false;
		let leave: (() => void) | undefined;
		untrack(() => subscribe(() => refresh().catch(() => {})))
			.then((close) => {
				if (closed) close();
				else leave = close;
			})
			.catch(() => {
				// Canal raté : la relecture toutes les 30 s prend le relais
			});
		return () => {
			closed = true;
			leave?.();
		};
	});

	onMount(() => {
		link = `${location.origin}${duelPath(current.duelId)}`;
		// D25 : le menu de partage du téléphone ; sur ordinateur, « Copier » seulement
		canShare = typeof navigator.share === 'function' && matchMedia('(pointer: coarse)').matches;

		const onVisible = () => {
			if (document.visibilityState === 'visible') refresh().catch(() => {});
		};
		const onOnline = () => refresh().catch(() => {});
		document.addEventListener('visibilitychange', onVisible);
		window.addEventListener('online', onOnline);

		const poll = setInterval(() => {
			if (!finished && !failure && !invitationExpired && document.visibilityState === 'visible') {
				refresh().catch(() => {});
			}
		}, POLL_MS);
		const clock = setInterval(() => {
			now = new Date(Date.now() + clockOffset);
			announceCountdown();
			// 5 minutes passées : seule une lecture constate la fin (D12)
			if (
				view?.status === 'playing' &&
				view.deadline &&
				now.getTime() > Date.parse(view.deadline) + 2_000 &&
				now.getTime() - lastLateRefresh > LATE_REFRESH_MS
			) {
				lastLateRefresh = now.getTime();
				refresh().catch(() => {});
			}
		}, 1000);

		return () => {
			clearInterval(poll);
			clearInterval(clock);
			document.removeEventListener('visibilitychange', onVisible);
			window.removeEventListener('online', onOnline);
		};
	});
</script>

<div bind:this={root} class="space-y-4">
	<p role="status" class="sr-only">{announcement}</p>
	<!-- D21 : le compte à rebours n'est lu qu'à 60, 30 et 10 s, jamais chaque seconde -->
	<p role="status" class="sr-only">{countdownAnnouncement}</p>

	{#if failure}
		<section class="space-y-3 rounded-lg border border-border p-4">
			<h2 class="font-semibold" tabindex="-1">{failure.message}</h2>
			<div class="flex flex-wrap gap-2">
				{#if failure.canRetry && canPlay}
					<Button onclick={newChallenge} disabled={sending}>Nouveau défi</Button>
				{/if}
				<Button variant="outline" href={GAME_PATH}>Retour au jeu</Button>
			</div>
		</section>
	{:else if current.kind === 'invitation'}
		<section class="space-y-3 rounded-lg border border-border p-4">
			<h2 class="text-xl font-semibold" tabindex="-1">{current.creatorFirstName} te défie</h2>
			<p class="font-medium">Cartes : {PACKS[pack].title}</p>
			<p class="text-muted-foreground">
				Chacun cache une carte parmi les mêmes 24 : le premier qui trouve celle de l’autre gagne.
			</p>
			<!-- D24 : grisé mais atteignable, pour que la raison soit lue -->
			<Button
				onclick={accept}
				disabled={sending}
				aria-disabled={!canPlay}
				aria-describedby={canPlay ? undefined : 'duel-consentement'}>Accepter</Button
			>
			{#if !canPlay}
				<p id="duel-consentement" class="text-sm text-muted-foreground">{CONSENT}</p>
			{/if}
		</section>
	{:else if invitationExpired}
		<section class="space-y-3 rounded-lg border border-border p-4">
			<h2 class="font-semibold" tabindex="-1">Ce défi a expiré.</h2>
			<p class="text-muted-foreground">Personne ne l’a accepté dans l’heure.</p>
			<div class="flex flex-wrap gap-2">
				{#if canPlay}
					<Button onclick={newChallenge} disabled={sending}>Nouveau défi</Button>
				{/if}
				<Button variant="outline" href={GAME_PATH}>Retour au jeu</Button>
			</div>
		</section>
	{:else if view !== null && view.status === 'waiting'}
		<section class="space-y-3 rounded-lg border border-border p-4">
			<h2 class="text-xl font-semibold" tabindex="-1">En attente d’un camarade</h2>
			<p class="font-medium">Cartes : {PACKS[pack].title}</p>
			<p>Envoie ce lien à un camarade de ton école. La partie commence dès qu’il accepte.</p>
			<div class="flex flex-col gap-2 sm:flex-row">
				<input
					class="min-w-0 flex-1 rounded-md border border-input bg-background px-3 py-2 text-sm"
					readonly
					value={link}
					aria-label="Lien du défi"
					onfocus={(e) => e.currentTarget.select()}
				/>
				<div class="flex gap-2">
					<Button onclick={copyLink}>Copier le lien</Button>
					{#if canShare}
						<Button variant="outline" onclick={shareLink}>Partager</Button>
					{/if}
				</div>
			</div>
			{#if view.expiresAt}
				<p class="text-sm text-muted-foreground">
					Le lien est valable jusqu’à {new Date(view.expiresAt).toLocaleTimeString('fr-FR', {
						hour: '2-digit',
						minute: '2-digit'
					})}.
				</p>
			{/if}
		</section>
	{:else if view !== null}
		<div
			class="flex flex-wrap items-center justify-between gap-x-3 gap-y-1 rounded-lg bg-muted/50 px-3 py-2"
		>
			<p>
				Ta carte cachée :
				<strong
					class="ml-1 inline-flex items-center rounded bg-primary px-2 py-0.5 align-middle text-lg text-primary-foreground tabular-nums"
					><CardFace {pack} card={view.mySecret} grid={view.grid} small /></strong
				>
			</p>
			<p class="text-sm text-muted-foreground">Contre {name}</p>
		</div>

		{#if countdown}
			<p
				role="timer"
				class="rounded-md border-l-4 border-primary bg-primary/10 p-2 font-medium tabular-nums"
			>
				{countdown}
			</p>
		{/if}

		<section class="space-y-3 rounded-lg border border-border p-4">
			{#if myCorrection !== ''}
				<p class="rounded-md border-l-4 border-destructive bg-destructive/10 p-2">{myCorrection}</p>
			{/if}
			{#if end}
				<h2 class="text-xl font-semibold" tabindex="-1">{end.won ? 'Gagné !' : 'Perdu…'}</h2>
				<p>{end.text}</p>
				{#if view.end?.reward}
					<p class="text-muted-foreground">{rewardText(view.end.reward)}</p>
				{/if}
				<div class="flex flex-wrap gap-2">
					{#if canPlay}
						<Button onclick={newChallenge} disabled={sending}>Nouveau défi</Button>
					{/if}
					<Button variant="outline" href={GAME_PATH}>Retour au jeu</Button>
				</div>
			{:else if myMove && view.phase === 'asking'}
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
					<Button onclick={handleAsk} disabled={questionChoice === undefined || sending}
						>Demander</Button
					>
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
								? `Est-ce ${cardName(pack, view.grid, Number(guessChoice))} ?`
								: `Est-ce … ? Choisis ${the} ${words.noun} à deviner`}
						/>
					</div>
					<Button
						variant="outline"
						onclick={handleGuess}
						disabled={guessChoice === undefined || sending}>Deviner</Button
					>
				</div>
			{:else if myMove && view.phase === 'trapping' && lastExchange !== null}
				<h2 class="font-semibold" tabindex="-1">
					{name} répond : <span class="uppercase">{yesNo(lastExchange.truth)}</span>
				</h2>
				<p class="text-sm text-muted-foreground">{questionText(lastExchange.question)}</p>
				{#if theirCorrection !== ''}
					<p class="rounded-md border-l-4 border-primary bg-primary/10 p-2">{theirCorrection}</p>
				{/if}
				<p>
					Passe à la trappe les {words.nouns} qui ne peuvent plus être sa carte cachée, puis :
				</p>
				<Button onclick={() => play({ type: 'end_turn' })} disabled={sending}
					>Fin de mon tour</Button
				>
			{:else if myMove && view.phase === 'answering' && view.pendingQuestion !== null}
				<h2 class="font-semibold" tabindex="-1">{name} te demande :</h2>
				<p class="text-lg">
					{questionText(view.pendingQuestion)}
					<span class="text-sm text-muted-foreground"
						>({words.feminine ? 'ta' : 'ton'}
						{words.noun} :
						<CardFace {pack} card={view.mySecret} grid={view.grid} small />)</span
					>
				</p>
				<div class="flex gap-2">
					<Button
						class="min-w-24"
						onclick={() => play({ type: 'answer', value: true })}
						disabled={sending}>Oui</Button
					>
					<Button
						class="min-w-24"
						variant="outline"
						onclick={() => play({ type: 'answer', value: false })}
						disabled={sending}>Non</Button
					>
				</div>
			{:else}
				<h2 class="font-normal text-muted-foreground" tabindex="-1">{name} réfléchit…</h2>
				<p class="text-sm text-muted-foreground">
					En attendant, tu peux passer des {words.nouns} à la trappe.
				</p>
			{/if}
		</section>

		{#if PACKS[pack].note}
			<p class="text-sm text-muted-foreground">{PACKS[pack].note}</p>
		{/if}

		<CardGrid
			{pack}
			grid={view.grid}
			{trapped}
			revealed={view.end?.opponentSecret ?? null}
			wrong={wrongCards}
			ontoggle={toggle}
		/>

		{#if view.end}
			<EndReport
				{pack}
				grid={view.grid}
				wrongTraps={view.end.wrongTraps}
				wrongAnswers={wrongAnswersOf(view)}
				mySecret={view.mySecret}
			/>
		{/if}

		{#if view.exchanges.length > 0}
			<section aria-labelledby="historique-titre">
				<h3 id="historique-titre" class="mb-2 font-semibold">Questions posées</h3>
				<ol class="space-y-1 text-sm">
					{#each view.exchanges as exchange, i (i)}
						<li class="flex flex-wrap gap-x-2">
							<span class="font-medium">{exchange.asker === view.me ? 'Toi' : name} :</span>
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
			{#if confirmResign}
				<div
					class="flex flex-wrap items-center gap-2"
					role="group"
					aria-labelledby="duel-abandon-question"
				>
					<p id="duel-abandon-question" class="text-sm">Abandonner donne la partie à {name}.</p>
					<Button
						variant="destructive"
						size="sm"
						onclick={() => {
							confirmResign = false;
							void play({ type: 'resign' });
						}}>Oui, abandonner</Button
					>
					<Button variant="ghost" size="sm" bind:ref={keepPlayingButton} onclick={keepPlaying}
						>Continuer la partie</Button
					>
				</div>
			{:else}
				<Button variant="ghost" size="sm" bind:ref={resignButton} onclick={askResign}
					>Abandonner la partie</Button
				>
			{/if}
		{/if}
	{/if}
</div>
