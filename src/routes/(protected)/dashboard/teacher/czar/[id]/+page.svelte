<!--
	Tableau projeté de la bataille contre le Czar (prof de la bataille)
	===================================================================
	Avant le départ : adresse, code, QR, un bouclier par inscrit. En bataille : le
	Czar, sa barre de vie et le sablier, mis à jour par les annonces du serveur
	(canal privé). À la fin : victoire ou ce qui manquait, puis questions
	difficiles. Jamais un prénom, jamais une erreur montrée. Phase 0 de la PR 4
	validée par David le 2026-12-13 (docs/wip/boss-progress.md). Ambiance sonore
	(tambours, coups, tonnerre, tic-tac, fanfare ou ricanement) : czar-sounds.ts,
	czar-audio.ts ; même réglage « Son » que le Grand Prix (docs/archive/czar-son-progress.md).
-->
<script lang="ts">
	import { onMount, untrack } from 'svelte';
	import { goto } from '$app/navigation';
	import { Volume2, VolumeX } from '@lucide/svelte';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import CzarLobby from '#lib/components/czar/CzarLobby.svelte';
	import CzarBattlefield from '#lib/components/czar/CzarBattlefield.svelte';
	import CzarEnd from '#lib/components/czar/CzarEnd.svelte';
	import RaceQuestionsReview from '#lib/components/grand-prix/RaceQuestionsReview.svelte';
	import '#lib/components/czar/czar.css';
	import {
		CZAR_LINES,
		CZAR_STATUS_RANK,
		czarFailureMessage,
		isFurious,
		lineAfterHit,
		secondsLeft,
		type Boom
	} from '#lib/czar/display.ts';
	import { openCzarChannel } from '#lib/czar/czar-channel.ts';
	import { createCzarAudio, type CzarAudio } from '#lib/czar/czar-audio.ts';
	import { ambienceOf, createCzarSoundDirector } from '#lib/czar/czar-sounds.ts';
	// Un seul réglage « Son » pour les deux jeux du tableau (phase 0 du 2026-12-19)
	import {
		browserStorage,
		readSoundEnabled,
		writeSoundEnabled
	} from '#lib/grand-prix/race-sounds.ts';
	import { CZAR_GRACE_SECONDS, type CzarResult } from '#lib/czar/rules.ts';
	import type { CzarBoard } from '#lib/server/czar/battle.ts';
	import type { PageData } from './$types';

	// Constantes
	const SERIES_HREF = '/dashboard/teacher/series';
	const COUNTDOWN = ['3', '2', '1', 'En garde !'];
	/** Relecture de l'état pendant l'attente et la bataille : une annonce perdue se rattrape */
	const REFRESH_MS = 12_000;
	const BOOM_MS = 900;
	/** Coups montrés en même temps, au plus (toute une classe qui répond juste) */
	const MAX_BOOMS = 12;
	/** Fin constatée par la relecture : elle ne sonne que si elle vient d'arriver */
	const RECENT_FINISH_MS = 15_000;
	const soundDirector = createCzarSoundDirector();

	let { data }: { data: PageData } = $props();

	// Variables
	// Copie locale : les annonces la font avancer sans recharger la page
	let board = $state<CzarBoard>(untrack(() => structuredClone(data.board)));
	let view = $state<'battle' | 'review'>('battle');
	let reviewOrder = $state<'hardest' | 'race'>('hardest');
	let countdown = $state<string | null>(null);
	let line = $state<string>(
		untrack(() => (data.board.status === 'lobby' ? CZAR_LINES.lobby : CZAR_LINES.start))
	);
	let now = $state(Date.now());
	let busy = $state(false);
	let confirming = $state<'stop' | 'abandon' | null>(null);
	let abandoned = $state(false);
	let shake = $state(0);
	let booms = $state<Boom[]>([]);
	let boomId = 0;
	/** Session perdue déjà signalée : un seul toast, pas un par relecture */
	let signedOutWarned = false;
	/** Fin du sablier déjà relue (une fois par seconde au plus) */
	let lastEndRefresh = 0;
	let boardElement = $state<HTMLElement>();
	/** Son du tableau : actif par défaut, réglage retenu (localStorage) */
	let soundEnabled = $state(true);
	let audio: CzarAudio | null = null;
	/** Minuteurs d'animation, annulés au démontage */
	const timers = new Set<ReturnType<typeof setTimeout>>();

	const left = $derived(secondsLeft(board.endsAt, now));
	const flagLabel = $derived(
		`${board.flagCount} signalement${board.flagCount > 1 ? 's' : ''} de question`
	);
	const elapsedSeconds = $derived(
		board.startedAt && board.finishedAt
			? Math.max(0, (Date.parse(board.finishedAt) - Date.parse(board.startedAt)) / 1000)
			: null
	);

	// Functions
	function later(action: () => void, ms: number) {
		const timer = setTimeout(() => {
			timers.delete(timer);
			action();
		}, ms);
		timers.add(timer);
	}

	function playCountdown() {
		// Bataille finie pendant le compte à rebours : il s'arrête
		COUNTDOWN.forEach((step, i) =>
			later(() => {
				if (board.status === 'running') countdown = step;
			}, i * 900)
		);
		later(() => (countdown = null), COUNTDOWN.length * 900);
	}

	function applyStart(maxHp: number, endsAt: string) {
		if (board.status !== 'lobby') return;
		board.status = 'running';
		board.maxHp = maxHp;
		board.hp = maxHp;
		board.endsAt = endsAt;
		board.startedAt = new Date().toISOString();
		line = CZAR_LINES.start;
		// « 3 » tout de suite : le fond ne démarre pas avant le compte à rebours
		countdown = COUNTDOWN[0];
		playCountdown();
		audio?.play(soundDirector.start());
	}

	function onHit(hp: number) {
		if (board.status !== 'running' || board.hp === null || board.maxHp === null) return;
		// Annonces dans le désordre : les PV ne remontent jamais
		if (hp >= board.hp) return;
		const said = lineAfterHit(board.hp, hp, board.maxHp, Math.random());
		const before = board.hp;
		board.hp = hp;
		if (said) line = said;
		shake += 1;
		const boom: Boom = {
			id: ++boomId,
			x: 40 + Math.random() * 20,
			y: 28 + Math.random() * 42,
			star: Math.random() < 0.5
		};
		booms = [...booms, boom].slice(-MAX_BOOMS);
		audio?.play(soundDirector.hit(boom.star, Date.now()));
		audio?.play(soundDirector.threshold(before, hp, board.maxHp));
		later(() => (booms = booms.filter((b) => b.id !== boom.id)), BOOM_MS);
	}

	function applyFinish(result: CzarResult, hp: number) {
		if (board.status === 'finished') return;
		board.status = 'finished';
		board.result = result;
		board.hp = hp;
		board.finishedAt = new Date().toISOString();
		countdown = null;
		confirming = null;
		booms = [];
		soundFinish(result);
		// Heure de fin du serveur (durée de la victoire) : l'horloge du PC projeté peut dériver
		refresh().catch(() => {});
	}

	/** Fin de la bataille : les sons en attente (compte à rebours) se taisent, puis la fin sonne */
	function soundFinish(result: CzarResult) {
		audio?.cancelPending();
		audio?.play(soundDirector.finish(result));
	}

	/** Fin toute récente : une page rouverte longtemps après la fin ne ricane pas */
	function justFinished(finishedAt: string | null): boolean {
		return finishedAt !== null && Date.now() - Date.parse(finishedAt) < RECENT_FINISH_MS;
	}

	/** Relit la bataille (page revenue au premier plan, annonce perdue, sablier vide) */
	async function refresh() {
		const response = await fetch(`/api/czar/${board.battleId}`);
		if (response.status === 404) {
			abandoned = true;
			return;
		}
		if (response.status === 401) {
			if (!signedOutWarned) toaster.error(czarFailureMessage(401, null, 'prof'));
			signedOutWarned = true;
			return;
		}
		if (!response.ok) return;
		const fresh = (await response.json()) as CzarBoard;
		// Réponse en retard (une annonce est arrivée entre-temps) : ne jamais reculer
		if (CZAR_STATUS_RANK[fresh.status] < CZAR_STATUS_RANK[board.status]) return;
		const startedHere = board.status === 'lobby' && fresh.status === 'running';
		const wasFurious = board.status === 'running' ? isFurious(board.hp, board.maxHp) : null;
		// Sablier vide : la relecture termine la bataille, sans forcément d'annonce
		const finishedHere = board.status === 'running' && fresh.status === 'finished';
		const hpBefore = board.status === 'running' ? board.hp : null;
		board = {
			...fresh,
			fighterCount: Math.max(fresh.fighterCount, board.fighterCount),
			flagCount: Math.max(fresh.flagCount, board.flagCount),
			hp:
				fresh.status === 'running' && fresh.hp !== null && board.hp !== null
					? Math.min(fresh.hp, board.hp)
					: fresh.hp
		};
		if (startedHere) line = CZAR_LINES.start;
		// Seuil des 25 % franchi pendant une annonce perdue : la phrase suit quand même
		else if (wasFurious === false && isFurious(board.hp, board.maxHp)) line = CZAR_LINES.furious;
		if (finishedHere && board.result && justFinished(board.finishedAt)) soundFinish(board.result);
		else if (
			board.status === 'running' &&
			hpBefore !== null &&
			board.hp !== null &&
			board.maxHp !== null &&
			board.hp < hpBefore
		) {
			audio?.play(soundDirector.threshold(hpBefore, board.hp, board.maxHp));
		}
	}

	async function post(path: string, method: 'POST' | 'DELETE' = 'POST'): Promise<unknown> {
		busy = true;
		try {
			const response = await fetch(`/api/czar/${board.battleId}${path}`, { method });
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				toaster.error(czarFailureMessage(response.status, body, 'prof'));
				await refresh();
				return null;
			}
			return body ?? {};
		} finally {
			busy = false;
		}
	}

	function toggleSound() {
		soundEnabled = !soundEnabled;
		writeSoundEnabled(browserStorage(), soundEnabled);
		audio?.unlock();
		audio?.setEnabled(soundEnabled);
	}

	async function start() {
		audio?.unlock();
		const body = await post('/start');
		if (
			body &&
			typeof body === 'object' &&
			'maxHp' in body &&
			typeof body.maxHp === 'number' &&
			'endsAt' in body &&
			typeof body.endsAt === 'string'
		) {
			applyStart(body.maxHp, body.endsAt);
		}
	}

	async function stop() {
		confirming = null;
		const body = await post('/stop');
		if (
			body &&
			typeof body === 'object' &&
			'result' in body &&
			(body.result === 'victory' || body.result === 'defeat') &&
			'hp' in body &&
			typeof body.hp === 'number'
		) {
			applyFinish(body.result, body.hp);
		}
	}

	async function abandon() {
		confirming = null;
		const body = await post('', 'DELETE');
		if (body) {
			toaster.success('Bataille abandonnée');
			await goto(SERIES_HREF);
		}
	}

	function toggleFullscreen() {
		if (document.fullscreenElement) {
			document.exitFullscreen().catch(() => {});
		} else {
			boardElement?.requestFullscreen?.().catch(() => {});
		}
	}

	function tick() {
		now = Date.now();
		// Tic-tac des dernières secondes, après le compte à rebours
		if (board.status === 'running' && board.endsAt && countdown === null && !abandoned) {
			audio?.play(soundDirector.clock(secondsLeft(board.endsAt, now)));
		}
		// Sablier vide : le serveur termine la bataille à la relecture (+ 2 s de tolérance)
		if (
			board.status === 'running' &&
			board.endsAt &&
			now > Date.parse(board.endsAt) + CZAR_GRACE_SECONDS * 1000 &&
			now - lastEndRefresh > 3000
		) {
			lastEndRefresh = now;
			refresh().catch(() => {});
		}
	}

	function onFighterJoined(count: number) {
		if (count > board.fighterCount) audio?.play(soundDirector.joined(Date.now()));
		board.fighterCount = Math.max(board.fighterCount, count);
	}

	// Fond de vent et de tambours : pendant la bataille, sur le champ de bataille
	const ambience = $derived(
		abandoned || view !== 'battle'
			? 'off'
			: ambienceOf(board.status, board.hp, board.maxHp, countdown)
	);
	$effect(() => {
		const value = ambience;
		audio?.setAmbience(value);
	});
	// Bataille abandonnée pendant le compte à rebours : les sons en attente se taisent
	$effect(() => {
		if (abandoned) audio?.cancelPending();
	});

	onMount(() => {
		soundEnabled = readSoundEnabled(browserStorage());
		audio = createCzarAudio();
		audio.setEnabled(soundEnabled);
		audio.setAmbience(ambience);
		// Page rechargée en pleine bataille : le premier clic, quel qu'il soit, rend le son
		const unlockAudio = () => audio?.unlock();
		window.addEventListener('pointerdown', unlockAudio);
		window.addEventListener('keydown', unlockAudio);
		let leave: (() => void) | null = null;
		let closed = false;
		openCzarChannel(page.data.supabase, data.userId, board.battleId, {
			fighter_joined: (p) => onFighterJoined(p.fighterCount),
			started: (p) => applyStart(p.maxHp, p.endsAt),
			hit: (p) => onHit(p.hp),
			finished: (p) => applyFinish(p.result, p.hp),
			abandoned: () => (abandoned = true),
			// Compteur discret : jamais en arrière (annonces dans le désordre)
			flagged: (p) => (board.flagCount = Math.max(board.flagCount, p.flagCount))
		})
			.then((close) => {
				if (closed) close();
				else leave = close;
				// Ce qui a pu arriver avant la jonction
				return refresh();
			})
			.catch(() => toaster.error('Le tableau ne reçoit plus la bataille : rechargez la page.'));

		const clock = setInterval(tick, 500);
		const onVisible = () => {
			if (document.visibilityState === 'visible') refresh().catch(() => {});
		};
		const onOnline = () => refresh().catch(() => {});
		document.addEventListener('visibilitychange', onVisible);
		window.addEventListener('online', onOnline);
		const poll = setInterval(() => {
			if (!abandoned && board.status !== 'finished' && document.visibilityState === 'visible') {
				refresh().catch(() => {});
			}
		}, REFRESH_MS);
		return () => {
			closed = true;
			leave?.();
			clearInterval(clock);
			clearInterval(poll);
			for (const timer of timers) clearTimeout(timer);
			timers.clear();
			document.removeEventListener('visibilitychange', onVisible);
			window.removeEventListener('online', onOnline);
			window.removeEventListener('pointerdown', unlockAudio);
			window.removeEventListener('keydown', unlockAudio);
			audio?.dispose();
			audio = null;
		};
	});
</script>

<svelte:head>
	<title>Bataille contre le Czar — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-[1400px] space-y-3 p-4">
	<BackLink href={SERIES_HREF} label="Quitter le tableau" kind="quit" />
	<div class="flex flex-wrap items-center gap-2">
		<h1 class="mr-auto text-2xl font-bold">
			Bataille contre le Czar
			<span class="block text-base font-normal text-muted-foreground">
				{board.title} · {board.className}
				{#if board.flagCount > 0}
					· <span title="Détail dans la page des rapports de bug">{flagLabel}</span>
				{/if}
			</span>
		</h1>
		<Button
			variant="outline"
			aria-pressed={soundEnabled}
			title={soundEnabled ? 'Couper le son' : 'Activer le son'}
			onclick={toggleSound}
		>
			{#if soundEnabled}
				<Volume2 class="size-4" aria-hidden="true" /> Son
			{:else}
				<VolumeX class="size-4" aria-hidden="true" /> Son coupé
			{/if}
		</Button>
		<Button variant="outline" onclick={toggleFullscreen}>Plein écran</Button>
		{#if board.status === 'running'}
			{#if confirming === 'stop'}
				<Button variant="destructive" disabled={busy} onclick={stop}>Confirmer l'arrêt</Button>
				<Button variant="ghost" onclick={() => (confirming = null)}>Non</Button>
			{:else}
				<Button variant="outline" disabled={busy} onclick={() => (confirming = 'stop')}>
					Arrêter la bataille
				</Button>
			{/if}
		{/if}
		{#if board.status !== 'finished'}
			{#if confirming === 'abandon'}
				<Button variant="destructive" disabled={busy} onclick={abandon}>Confirmer l'abandon</Button>
				<Button variant="ghost" onclick={() => (confirming = null)}>Non</Button>
			{:else}
				<Button variant="ghost" disabled={busy} onclick={() => (confirming = 'abandon')}>
					Abandonner
				</Button>
			{/if}
		{/if}
	</div>
	{#if confirming === 'stop'}
		<p class="text-sm text-muted-foreground">
			La bataille s'arrête comme si le sablier était vide : s'il reste des PV au Czar, c'est une
			défaite, puis le retour sur les questions difficiles.
		</p>
	{:else if confirming === 'abandon'}
		<p class="text-sm text-muted-foreground">
			La bataille est effacée, sans bilan ni retour sur les questions.
		</p>
	{/if}

	<section
		bind:this={boardElement}
		aria-label="Tableau de la bataille"
		class="cz-scene relative aspect-[16/10] w-full overflow-hidden rounded-xl [&:fullscreen]:aspect-auto [&:fullscreen]:rounded-none"
	>
		{#if abandoned}
			<div class="grid h-full place-items-center p-6 text-center">
				<div class="space-y-4">
					<div class="cz-display text-4xl">Bataille annulée</div>
					<Button class="cz-button-red" href={SERIES_HREF}>Retour aux séries</Button>
				</div>
			</div>
		{:else if view === 'review'}
			<RaceQuestionsReview
				questionsUrl={`/api/czar/${board.battleId}/questions`}
				gameNoun="bataille"
				backLabel="Revenir au Czar"
				order={reviewOrder}
				onOrderChange={(o) => (reviewOrder = o)}
				onBack={() => (view = 'battle')}
			/>
		{:else if board.status === 'lobby'}
			<CzarLobby
				joinCode={board.joinCode}
				fighterCount={board.fighterCount}
				hitsPerStudent={board.hitsPerStudent}
				starting={busy}
				onStart={start}
			/>
		{:else if board.status === 'running' && board.hp !== null && board.maxHp !== null}
			<CzarBattlefield
				hp={board.hp}
				maxHp={board.maxHp}
				secondsLeft={left}
				durationSeconds={board.durationSeconds}
				{line}
				{countdown}
				{shake}
				{booms}
			/>
		{:else if board.status === 'finished' && board.result && board.maxHp !== null}
			<CzarEnd
				result={board.result}
				hp={board.hp ?? 0}
				maxHp={board.maxHp}
				{elapsedSeconds}
				fighterCount={board.fighterCount}
				newBattleHref={SERIES_HREF}
				onHardest={() => {
					reviewOrder = 'hardest';
					view = 'review';
				}}
				onAllQuestions={() => {
					reviewOrder = 'race';
					view = 'review';
				}}
			/>
		{:else}
			<p class="grid h-full place-items-center" aria-busy="true">Chargement de la bataille…</p>
		{/if}
	</section>
</div>
