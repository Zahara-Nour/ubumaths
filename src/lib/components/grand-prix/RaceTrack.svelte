<!--
@component
La piste du Grand Prix, projetée au tableau : un couloir par écurie (ou par
cavalier), cheval aux couleurs de sa casaque, foulées sur la ligne, poteau
d'arrivée, commentaire du speaker, foule des tribunes (`crowd`). Aucun prénom :
noms d'écuries ou de course.
-->
<script lang="ts">
	import { laneLetter, laneName, progressOf, leaderOf } from '#lib/grand-prix/display.ts';
	import type { CrowdScene } from '#lib/grand-prix/race-crowd.ts';
	import type { RaceFormat, RaceStanding } from '#lib/grand-prix/rules.ts';
	import Horse from './Horse.svelte';
	import RaceCrowd from './RaceCrowd.svelte';
	import SilkBadge from './SilkBadge.svelte';

	interface Props {
		format: RaceFormat;
		teams: readonly RaceStanding[];
		riders: ReadonlyArray<{ teamIndex: number; raceName: string }>;
		/** Couloirs dont le cheval galope en ce moment (foulée récente) */
		galloping: ReadonlySet<number>;
		commentary: string;
		chrono: string;
		/** Compte à rebours du départ (3, 2, 1, « Partez ! ») ; null : aucun */
		countdown: string | null;
		/** Foule des tribunes ; null : tribunes vides */
		crowd: CrowdScene | null;
	}

	let { format, teams, riders, galloping, commentary, chrono, countdown, crowd }: Props = $props();

	// Constantes
	const CONFETTI_COLORS = [
		'#e4472f',
		'#2f6fe4',
		'#f2c230',
		'#8a4fd6',
		'#13a39a',
		'#e85a9b',
		'#f08a24',
		'#ffffff'
	];

	const leader = $derived(leaderOf(teams));
	/** Confettis au-dessus de la tribune gagnante (écuries) ou de tout le stade */
	const confetti = $derived.by(() => {
		if (!crowd?.confetti) return [];
		const count = crowd.stands.length;
		const position = crowd.stands.findIndex((s) => s.teamIndex === crowd.confettiTeam);
		const [from, width] =
			crowd.confettiTeam === null || position < 0
				? [0, 100]
				: [(position / count) * 100, 100 / count];
		return Array.from({ length: 36 }, (_, i) => ({
			left: `${(from + noise(i + 300) * width).toFixed(1)}%`,
			color: CONFETTI_COLORS[i % CONFETTI_COLORS.length],
			delay: `${(noise(i + 400) * 2.4).toFixed(2)}s`
		}));
	});

	// Functions
	function noise(i: number): number {
		const x = Math.sin(i * 12.9898) * 43758.5453;
		return x - Math.floor(x);
	}
</script>

<div class="relative flex h-full flex-col">
	<div class="relative flex flex-[0_0_26%] flex-col">
		<div class="gp-roof relative z-30 flex items-start justify-between px-3 pt-1.5 pb-3">
			<span class="rounded-full bg-white/90 px-3 py-0.5 font-black text-slate-900 tabular-nums">
				{chrono}
			</span>
			<span class="gp-display rounded-full bg-white/90 px-3 py-0.5 text-slate-900">Grand Prix</span>
		</div>
		<div class="relative min-h-0 flex-1">
			{#if crowd}
				<RaceCrowd scene={crowd} />
			{/if}
		</div>
	</div>

	<div class="gp-track relative flex flex-1 flex-col">
		<div class="gp-finish" aria-hidden="true"></div>
		<span class="gp-post">Arrivée</span>
		{#each teams as team (team.teamIndex)}
			{@const progress = progressOf(team)}
			<div class="gp-lane relative flex-1">
				<span
					class="absolute top-1 left-1 z-10 flex items-center gap-1 rounded-md bg-[#0d3a2bd9] py-0.5 pr-2 pl-0.5 text-sm font-black whitespace-nowrap text-white"
				>
					<SilkBadge index={team.teamIndex} class="size-5" />
					{laneLetter(team.teamIndex)}
					<span class="hidden sm:inline">· {laneName(format, team.teamIndex, riders)}</span>
					<span class="font-bold tabular-nums opacity-80">
						{Math.min(team.strides, team.finishLine ?? 0)}/{team.finishLine ?? '–'}
					</span>
				</span>
				<div
					class="gp-horse absolute bottom-[4%]"
					class:gp-lead={team.teamIndex === leader}
					style="left: calc(6% + (86% - var(--gp-horse-w)) * {progress.toFixed(4)})"
				>
					<Horse
						index={team.teamIndex}
						gait={galloping.has(team.teamIndex) ? 'run' : 'idle'}
						label="Cheval {laneName(format, team.teamIndex, riders)}, {team.strides} foulées"
					/>
				</div>
			</div>
		{/each}
	</div>

	<p
		class="flex min-h-10 items-center gap-2 bg-[#0d3a2b] px-3 py-2 font-extrabold text-white"
		aria-live="polite"
	>
		<span aria-hidden="true">📣</span>
		{commentary}
	</p>

	{#if confetti.length > 0}
		<div class="pointer-events-none absolute inset-0 z-10 overflow-hidden" aria-hidden="true">
			{#each confetti as piece, i (i)}
				<i
					class="gp-confetti"
					style:left={piece.left}
					style:background={piece.color}
					style:animation-delay={piece.delay}
				></i>
			{/each}
		</div>
	{/if}

	<div class="sr-only" aria-live="assertive">{countdown ?? ''}</div>
	{#if countdown}
		<div
			class="pointer-events-none absolute inset-0 z-20 grid place-items-center"
			aria-hidden="true"
		>
			{#key countdown}
				<span class="gp-display gp-countdown text-[clamp(60px,14vw,170px)] text-white">
					{countdown}
				</span>
			{/key}
		</div>
	{/if}
</div>

<style>
	.gp-roof {
		background:
			radial-gradient(circle at 10px 0, #fff 8px, transparent 9px) 0 100% / 20px 10px repeat-x,
			#0d3a2b;
	}
	.gp-confetti {
		position: absolute;
		top: -12px;
		width: 0.6%;
		min-width: 6px;
		aspect-ratio: 2 / 3;
		border-radius: 2px;
		animation: gp-fall 2.4s linear infinite;
	}
	@keyframes gp-fall {
		to {
			transform: translateY(110vh) rotate(540deg);
		}
	}
	.gp-track {
		--gp-horse-w: clamp(56px, 10.5%, 120px);
		background: repeating-linear-gradient(90deg, #3f8f3a 0 7%, #47993f 7% 14%);
		border-block: 6px solid #fff;
	}
	.gp-lane + .gp-lane {
		border-top: 2px dashed #ffffff55;
	}
	.gp-finish {
		position: absolute;
		top: -6px;
		bottom: -6px;
		left: 92%;
		width: 1.6%;
		background: repeating-conic-gradient(#111 0 25%, #fff 0 50%) 0 0 / 10px 10px;
	}
	.gp-post {
		position: absolute;
		bottom: 100%;
		left: 92%;
		transform: translateX(-30%);
		background: #d6402a;
		color: #fff;
		font-weight: 900;
		font-size: 12px;
		padding: 2px 6px;
		border-radius: 4px;
	}
	.gp-horse {
		width: var(--gp-horse-w);
		transition: left 0.6s ease-out;
	}
	.gp-lead::after {
		content: '';
		position: absolute;
		left: 46%;
		top: -14%;
		width: 10px;
		height: 10px;
		background: #f6b81c;
		transform: rotate(45deg);
		border-radius: 2px;
		box-shadow: 0 0 0 2px #fff;
	}
	.gp-countdown {
		text-shadow:
			0 6px 0 #0d3a2b,
			0 0 30px #0008;
		animation: gp-cd 0.9s ease-out both;
	}
	@keyframes gp-cd {
		from {
			transform: scale(1.8);
			opacity: 0;
		}
		30% {
			transform: scale(1);
			opacity: 1;
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.gp-horse {
			transition: none;
		}
		.gp-countdown {
			animation: none;
		}
		.gp-confetti {
			display: none;
		}
	}
</style>
