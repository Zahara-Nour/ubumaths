<!--
@component
Tableau de la bataille en cours : plaine enneigée et palais de glace, le Czar,
sa barre de vie, le sablier, la phrase du Czar en bas. Sous 25 % de PV, il est
furieux (ciel d'orage, neige plus forte, barre rayée). Chaque coup juste fait
trembler le Czar et jaillir un « −1 » ou une étoile (`booms`). Aucun nom, aucune
erreur montrée (décision de David du 2026-12-13).
-->
<script lang="ts">
	import { clockLabel, hpFraction, isFurious, type Boom } from '#lib/czar/display.ts';
	import CzarFigure from './CzarFigure.svelte';
	import Hourglass from './Hourglass.svelte';

	interface Props {
		hp: number;
		maxHp: number;
		secondsLeft: number;
		durationSeconds: number;
		line: string;
		countdown: string | null;
		/** Change à chaque coup : le Czar tremble */
		shake: number;
		booms: readonly Boom[];
	}

	let { hp, maxHp, secondsLeft, durationSeconds, line, countdown, shake, booms }: Props = $props();

	const uid = $props.id();
	const furious = $derived(isFurious(hp, maxHp));
	const TREES = [40, 110, 170, 1380, 1450, 1530];
</script>

<div class="cz-snowfield relative h-full w-full overflow-hidden" class:cz-furious={furious}>
	<svg
		class="absolute inset-0 h-full w-full"
		viewBox="0 0 1600 1000"
		preserveAspectRatio="xMidYMax slice"
		aria-hidden="true"
	>
		<defs>
			<linearGradient id="sky-{uid}" x1="0" y1="0" x2="0" y2="1">
				<stop offset="0" stop-color={furious ? '#5d7487' : '#a9d3e8'} />
				<stop offset="1" stop-color={furious ? '#b9c9d3' : '#eaf5fa'} />
			</linearGradient>
			<linearGradient id="ice-{uid}" x1="0" y1="0" x2="1" y2="0">
				<stop offset="0" stop-color="#d9eef8" />
				<stop offset="1" stop-color="#9fcde3" />
			</linearGradient>
		</defs>
		<rect width="1600" height="1000" fill="url(#sky-{uid})" />
		<g opacity=".75">
			<path d="M1060 520 V330 L1085 250 L1110 330 V520Z" fill="url(#ice-{uid})" />
			<path d="M1130 520 V280 L1165 170 L1200 280 V520Z" fill="url(#ice-{uid})" />
			<path d="M1220 520 V340 L1245 260 L1270 340 V520Z" fill="url(#ice-{uid})" />
			<path d="M1040 520 H1290 V470 H1040Z" fill="#cfe6f2" />
			<path d="M1165 170 L1200 280 H1180Z" fill="#fff" opacity=".6" />
		</g>
		<path
			d="M0 560 C260 500 520 540 800 520 C1080 500 1340 530 1600 500 V1000 H0Z"
			fill="#dcecf4"
		/>
		<g fill="#1d3b33">
			{#each TREES as x, i (x)}
				<path d="M{x} {600 + (i % 2) * 20} l40 -150 l40 150Z" />
				<path d="M{x + 10} {540 + (i % 2) * 20} l30 -120 l30 120Z" />
			{/each}
		</g>
		<path
			d="M0 700 C300 650 600 690 900 670 C1200 650 1400 690 1600 660 V1000 H0Z"
			fill="#f6fbfd"
		/>
		<path
			d="M0 700 C300 650 600 690 900 670 C1200 650 1400 690 1600 660 V690 C1400 720 1200 680 900 700 C600 720 300 680 0 730Z"
			fill="#c6dde9"
		/>
	</svg>
	<div class="cz-snow z-[1]"></div>

	<!-- Sablier -->
	<div class="absolute top-[3%] left-[3%] z-[3] w-[16%] text-center">
		<div class="mx-auto w-full max-w-[90px]">
			<Hourglass fraction={durationSeconds > 0 ? secondsLeft / durationSeconds : 0} />
		</div>
		<div
			class="cz-display text-[clamp(18px,2.8vw,40px)] text-[var(--cz-ink)] tabular-nums"
			role="timer"
			aria-label="Temps restant : {clockLabel(secondsLeft)}"
		>
			{clockLabel(secondsLeft)}
		</div>
		<div class="text-[clamp(10px,1.1vw,14px)] font-extrabold text-[var(--cz-ink-2)]">restantes</div>
	</div>

	<!-- Barre de vie -->
	<div class="absolute top-[3%] right-[3%] left-[22%] z-[3]">
		<div class="flex items-baseline justify-between gap-2 text-[clamp(12px,1.5vw,20px)] font-black">
			<span class="cz-display text-[clamp(14px,1.9vw,28px)]">Czar Alexis</span>
			<span aria-live="off">{hp} / {maxHp} PV</span>
		</div>
		<div
			class="cz-bar mt-1 h-[clamp(14px,2.4vw,28px)]"
			role="meter"
			aria-label="Points de vie du Czar"
			aria-valuemin={0}
			aria-valuemax={maxHp}
			aria-valuenow={hp}
		>
			<i style:width="{100 * hpFraction(hp, maxHp)}%"></i>
		</div>
	</div>

	<!-- Le Czar -->
	<div class="absolute bottom-[9%] left-1/2 z-[2] h-[76%] -translate-x-[46%]">
		{#key shake}
			<div class="cz-shake h-full">
				<CzarFigure mood={furious ? 'furious' : 'calm'} />
			</div>
		{/key}
	</div>

	{#each booms as boom (boom.id)}
		<div class="cz-boom" style:left="{boom.x}%" style:top="{boom.y}%" aria-hidden="true">
			{#if boom.star}
				<svg viewBox="0 0 40 40" class="w-[clamp(26px,4vw,52px)]">
					<path
						d="m20 1 5 13 14 1-11 9 4 14-12-8-12 8 4-14L1 15l14-1Z"
						fill="#fff"
						stroke="#e0442b"
						stroke-width="3"
						stroke-linejoin="round"
					/>
				</svg>
			{:else}
				−1
			{/if}
		</div>
	{/each}

	<!-- Phrase du Czar -->
	<div
		class="absolute inset-x-0 bottom-0 z-[3] flex min-h-10 items-center gap-2 bg-[#123548ee] px-3 py-2 text-[clamp(12px,1.4vw,18px)] font-extrabold text-white"
		role="status"
	>
		<svg
			viewBox="0 0 24 24"
			fill="none"
			stroke="currentColor"
			stroke-width="2"
			class="size-5 shrink-0 text-[var(--cz-ice)]"
			aria-hidden="true"
		>
			<path d="M3 10v4h4l5 4V6L7 10Z" /><path d="M16 9a4 4 0 0 1 0 6" />
		</svg>
		{line}
	</div>

	{#if countdown}
		<div class="pointer-events-none absolute inset-0 z-[9] grid place-items-center">
			{#key countdown}
				<div class="cz-countdown cz-display">{countdown}</div>
			{/key}
		</div>
	{/if}
</div>

<style>
	.cz-shake {
		animation: cz-shake 0.25s;
	}
	@keyframes cz-shake {
		25% {
			transform: translateX(-1.5%) rotate(-1deg);
		}
		75% {
			transform: translateX(1.5%) rotate(1deg);
		}
	}
	.cz-boom {
		position: absolute;
		z-index: 4;
		pointer-events: none;
		font:
			900 clamp(14px, 2vw, 28px) system-ui,
			sans-serif;
		color: var(--cz-red);
		text-shadow: 0 2px 0 #fff;
		animation: cz-boom 0.9s ease-out forwards;
	}
	@keyframes cz-boom {
		0% {
			transform: scale(0.4);
			opacity: 0;
		}
		20% {
			transform: scale(1.1);
			opacity: 1;
		}
		to {
			transform: translateY(-36px) scale(0.9);
			opacity: 0;
		}
	}
	.cz-countdown {
		font-size: clamp(60px, 14vw, 170px);
		color: #fff;
		text-shadow:
			0 6px 0 #123548,
			0 0 30px #0008;
		animation: cz-countdown 0.9s ease-out both;
	}
	@keyframes cz-countdown {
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
		.cz-shake,
		.cz-boom,
		.cz-countdown {
			animation: none;
		}
		.cz-boom {
			display: none;
		}
	}
</style>
