<!--
@component
La piste du Grand Prix, projetée au tableau : un couloir par écurie (ou par
cavalier), cheval aux couleurs de sa casaque, foulées sur la ligne, poteau
d'arrivée, commentaire du speaker. Aucun prénom : noms d'écuries ou de course.
-->
<script lang="ts">
	import { laneLetter, laneName, progressOf, leaderOf } from '#lib/grand-prix/display.ts';
	import type { RaceFormat, RaceStanding } from '#lib/grand-prix/rules.ts';
	import Horse from './Horse.svelte';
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
	}

	let { format, teams, riders, galloping, commentary, chrono, countdown }: Props = $props();

	const leader = $derived(leaderOf(teams));
</script>

<div class="relative flex h-full flex-col">
	<div class="gp-sky relative flex flex-[0_0_18%] items-start justify-between p-3">
		<span class="rounded-full bg-white/90 px-3 py-1 font-black text-slate-900 tabular-nums">
			{chrono}
		</span>
		<span class="gp-display rounded-full bg-white/90 px-3 py-1 text-slate-900">Grand Prix</span>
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
	.gp-sky {
		background: linear-gradient(transparent 70%, #7fb47c 70%), linear-gradient(#8fd0f0, #e3f4fb);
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
	}
</style>
