<!--
	Tableau projeté du Grand Prix de Phynances (prof de la course)
	==============================================================
	Avant le départ : code, QR, cavaliers par écurie. En course : la piste, mise à
	jour par les annonces du serveur (canal privé). À l'arrivée : photo-finish,
	podium, questions difficiles. Jamais un prénom. Phase 0 de la PR 3 validée
	par David le 2026-12-10 (docs/wip/course-chevaux-progress.md). Ambiance sonore
	(sabots au pas à l'arrivée d'un élève, bips, sabots, hourras, fond de foule,
	clameur), foule des tribunes, commentaire et fête de l'arrivée :
	race-board-show.svelte.ts, commun avec la démonstration (/dev/grand-prix-demo).
-->
<script lang="ts">
	import { onMount, untrack } from 'svelte';
	import { Volume2, VolumeX } from '@lucide/svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import RaceLobby from '#lib/components/grand-prix/RaceLobby.svelte';
	import RaceTrack from '#lib/components/grand-prix/RaceTrack.svelte';
	import RacePodium from '#lib/components/grand-prix/RacePodium.svelte';
	import RaceQuestionsReview from '#lib/components/grand-prix/RaceQuestionsReview.svelte';
	import '#lib/components/grand-prix/grand-prix.css';
	import { raceFailureMessage, withStrides } from '#lib/grand-prix/display.ts';
	import { openRaceChannel } from '#lib/grand-prix/race-channel.ts';
	import { RaceBoardShow } from '#lib/grand-prix/race-board-show.svelte.ts';
	import type { RaceEvents, RaceStanding } from '#lib/grand-prix/rules.ts';
	import type { RaceBoard } from '#lib/server/grand-prix/race.ts';
	import type { PageData } from './$types';

	// Constantes
	const SERIES_HREF = '/dashboard/teacher/series';
	/** Relecture de l'état pendant l'attente et la course : une annonce perdue se rattrape */
	const REFRESH_MS = 12_000;
	const STATUS_RANK = { lobby: 0, running: 1, finished: 2 } as const;
	/** Commentaire, foule, son, galop, compte à rebours, fête de l'arrivée */
	const show = new RaceBoardShow();

	let { data }: { data: PageData } = $props();

	// Variables
	// Copie locale : les annonces la font avancer sans recharger la page
	let board = $state<RaceBoard>(untrack(() => structuredClone(data.board)));
	let view = $state<'race' | 'review'>('race');
	let reviewOrder = $state<'hardest' | 'race'>('hardest');
	let now = $state(Date.now());
	let busy = $state(false);
	let confirming = $state<'stop' | 'abandon' | null>(null);
	let abandoned = $state(false);
	/** Session perdue déjà signalée : un seul toast, pas un par relecture */
	let signedOutWarned = false;
	let boardElement = $state<HTMLElement>();
	untrack(() => show.setLeader(data.board.teams));

	const laneCount = $derived(board.teams.length);
	const chrono = $derived.by(() => {
		if (!board.startedAt) return '0:00';
		const seconds = Math.max(0, Math.floor((now - Date.parse(board.startedAt)) / 1000));
		return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
	});

	// Functions
	const flagLabel = $derived(
		`${board.flagCount} signalement${board.flagCount > 1 ? 's' : ''} de question`
	);
	function resetCrowd() {
		show.resetCrowd(
			board.format,
			board.teams.map((t) => t.teamIndex)
		);
	}

	function onJoined(payload: RaceEvents['rider_joined']) {
		if (board.riders.some((r) => r.raceName === payload.raceName)) return;
		board.riders = [...board.riders, { teamIndex: payload.teamIndex, raceName: payload.raceName }];
		if (board.status === 'lobby' && !abandoned) show.joined();
	}

	function applyStart(teams: Array<{ teamIndex: number; finishLine: number }>) {
		if (board.status !== 'lobby') return;
		board.status = 'running';
		board.startedAt = new Date().toISOString();
		// Écuries vides retirées au départ, lignes figées
		board.teams = teams
			.map((t) => ({
				teamIndex: t.teamIndex,
				finishLine: t.finishLine,
				strides: board.teams.find((b) => b.teamIndex === t.teamIndex)?.strides ?? 0
			}))
			.sort((a, b) => a.teamIndex - b.teamIndex);
		show.start(
			board.format,
			board.teams.map((t) => t.teamIndex),
			() => board.status === 'running'
		);
	}

	function onStrides(payload: RaceEvents['strides']) {
		if (board.status !== 'running') return;
		const before = board.teams.find((t) => t.teamIndex === payload.teamIndex)?.strides ?? 0;
		board.teams = withStrides(board.teams, payload.teamIndex, payload.strides);
		if (payload.strides <= before) return;
		show.stride(board, board.teams, payload.teamIndex);
	}

	function applyFinish(winnerTeam: number | null, standings: RaceStanding[]) {
		const before = board.status;
		board.status = 'finished';
		board.winnerTeam = winnerTeam;
		board.teams = [...standings].sort((a, b) => a.teamIndex - b.teamIndex);
		show.finish(board, winnerTeam, before);
	}

	/** Relit la course (page revenue au premier plan, annonce perdue, refus 409) */
	async function refresh() {
		const response = await fetch(`/api/grand-prix/${board.raceId}`);
		if (response.status === 404) {
			abandoned = true;
			return;
		}
		if (response.status === 401) {
			if (!signedOutWarned) toaster.error(raceFailureMessage(401, null, 'prof'));
			signedOutWarned = true;
			return;
		}
		if (!response.ok) return;
		const fresh = (await response.json()) as RaceBoard;
		// Réponse en retard (une annonce est arrivée entre-temps) : ne jamais reculer
		if (STATUS_RANK[fresh.status] < STATUS_RANK[board.status]) return;
		// Cavaliers arrivés sans annonce reçue : un seul bruit d'arrivée pour eux tous
		const newcomers = fresh.riders.some(
			(f) => !board.riders.some((r) => r.raceName === f.raceName)
		);
		const riders = [
			...fresh.riders,
			...board.riders.filter((r) => !fresh.riders.some((f) => f.raceName === r.raceName))
		];
		board = {
			...fresh,
			riders,
			flagCount: Math.max(fresh.flagCount, board.flagCount),
			teams: fresh.teams.map((t) => ({
				...t,
				strides: Math.max(
					t.strides,
					board.teams.find((b) => b.teamIndex === t.teamIndex)?.strides ?? 0
				)
			}))
		};
		// Départ manqué (annonce perdue, page rechargée) : la foule arrive avec la relecture
		if (board.status === 'running' && !show.hasCrowd) resetCrowd();
		if (newcomers && board.status === 'lobby' && !abandoned) show.joined();
	}

	async function post(path: string, method: 'POST' | 'DELETE' = 'POST'): Promise<unknown> {
		busy = true;
		try {
			const response = await fetch(`/api/grand-prix/${board.raceId}${path}`, { method });
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				toaster.error(raceFailureMessage(response.status, body, 'prof'));
				await refresh();
				return null;
			}
			return body;
		} finally {
			busy = false;
		}
	}

	async function start() {
		show.unlock();
		const body = await post('/start');
		if (body && typeof body === 'object' && 'teams' in body && Array.isArray(body.teams)) {
			applyStart(body.teams as Array<{ teamIndex: number; finishLine: number }>);
		}
	}

	async function stop() {
		confirming = null;
		const body = await post('/stop');
		if (body && typeof body === 'object' && 'standings' in body && Array.isArray(body.standings)) {
			const winner =
				'winnerTeam' in body && typeof body.winnerTeam === 'number' ? body.winnerTeam : null;
			applyFinish(winner, body.standings as RaceStanding[]);
		}
	}

	async function abandon() {
		confirming = null;
		const body = await post('', 'DELETE');
		if (body) {
			toaster.success('Course abandonnée');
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

	// Fond de foule : seulement pendant la course, sur la piste
	const crowdWanted = $derived(board.status === 'running' && !abandoned && view === 'race');
	$effect(() => {
		show.setCrowdNoise(crowdWanted);
	});
	// Course abandonnée pendant le compte à rebours : les sons en attente se taisent
	$effect(() => {
		if (abandoned) show.silence();
	});

	onMount(() => {
		show.mount(window);
		if (board.status === 'running') resetCrowd();
		const user = page.data.supabase;
		let leave: (() => void) | null = null;
		let closed = false;
		openRaceChannel(user, data.userId, board.raceId, {
			rider_joined: onJoined,
			started: (p) => applyStart(p.teams),
			strides: onStrides,
			finished: (p) => applyFinish(p.winnerTeam, p.standings),
			abandoned: () => (abandoned = true),
			// Compteur discret (B2) : jamais en arrière (annonces dans le désordre)
			flagged: (p) => (board.flagCount = Math.max(board.flagCount, p.flagCount))
		})
			.then((close) => {
				if (closed) close();
				else leave = close;
				// Ce qui a pu arriver avant la jonction
				return refresh();
			})
			.catch(() => toaster.error('Le tableau ne reçoit plus la course : rechargez la page.'));

		const clock = setInterval(() => (now = Date.now()), 1000);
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
			document.removeEventListener('visibilitychange', onVisible);
			window.removeEventListener('online', onOnline);
			show.unmount();
		};
	});
</script>

<svelte:head>
	<title>Grand Prix de Phynances — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-[1400px] space-y-3 p-4">
	<BackLink href={SERIES_HREF} label="Quitter le tableau" kind="quit" />
	<div class="flex flex-wrap items-center gap-2">
		<h1 class="mr-auto text-2xl font-bold">
			Grand Prix de Phynances
			<span class="block text-base font-normal text-muted-foreground">
				{board.title} · {board.className}
				{#if board.flagCount > 0}
					· <span title="Détail dans la page des rapports de bug">{flagLabel}</span>
				{/if}
			</span>
		</h1>
		<Button
			variant="outline"
			aria-pressed={show.soundEnabled}
			title={show.soundEnabled ? 'Couper le son' : 'Activer le son'}
			onclick={() => show.toggleSound()}
		>
			{#if show.soundEnabled}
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
					Arrêter la course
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

	<section
		bind:this={boardElement}
		aria-label="Tableau de la course"
		class="gp-scene relative aspect-[16/10] w-full overflow-hidden rounded-xl [&:fullscreen]:aspect-auto [&:fullscreen]:rounded-none"
	>
		{#if abandoned}
			<div class="grid h-full place-items-center p-6 text-center">
				<div class="space-y-4">
					<div class="gp-display text-4xl">Course annulée</div>
					<Button class="gp-button-gold" href={SERIES_HREF}>Retour aux séries</Button>
				</div>
			</div>
		{:else if view === 'review'}
			<RaceQuestionsReview
				questionsUrl={`/api/grand-prix/${board.raceId}/questions`}
				order={reviewOrder}
				onOrderChange={(o) => (reviewOrder = o)}
				onBack={() => (view = 'race')}
			/>
		{:else if board.status === 'lobby'}
			<RaceLobby
				format={board.format}
				joinCode={board.joinCode}
				{laneCount}
				riders={board.riders}
				starting={busy}
				onStart={start}
			/>
		{:else if board.status === 'running' || show.celebrating}
			<RaceTrack
				format={board.format}
				teams={board.teams}
				riders={board.riders}
				galloping={show.galloping}
				commentary={show.commentary}
				{chrono}
				countdown={show.countdown}
				crowd={show.crowd}
			/>
		{:else}
			<RacePodium
				format={board.format}
				teams={board.teams}
				riders={board.riders}
				winnerTeam={board.winnerTeam}
				newRaceHref={SERIES_HREF}
				onHardest={() => {
					reviewOrder = 'hardest';
					view = 'review';
				}}
				onAllQuestions={() => {
					reviewOrder = 'race';
					view = 'review';
				}}
			/>
		{/if}
	</section>
</div>
