<!--
@component
Cheval du Grand Prix, vu de côté, casaque et lettre de son couloir (maquette
validée le 2026-12-10). `gait` : `idle` (respire), `run` (galop), `trip`
(trébuche). Les animations s'arrêtent si l'élève a demandé moins de mouvement.
-->
<script lang="ts">
	import { laneLetter, silkOf } from '#lib/grand-prix/display.ts';
	import { cn } from '#lib/utils.ts';
	import SilkPattern from './SilkPattern.svelte';

	let {
		index,
		gait = 'idle',
		label,
		class: className
	}: {
		index: number;
		gait?: 'idle' | 'run' | 'trip';
		/** Texte lu par un lecteur d'écran ; absent : décoratif */
		label?: string;
		class?: string;
	} = $props();

	const uid = $props.id();
	const silk = $derived(silkOf(index));
	const letter = $derived(laneLetter(index));
	const fill = $derived(`url(#horse-silk-${uid})`);
</script>

<svg
	viewBox="0 0 140 100"
	class={cn('horse block w-full overflow-visible', gait, className)}
	role={label ? 'img' : undefined}
	aria-label={label}
	aria-hidden={label ? undefined : 'true'}
>
	<defs><SilkPattern id="horse-silk-{uid}" {silk} /></defs>
	<ellipse cx="70" cy="95" rx="44" ry="4" fill="#0003" />
	<g class="bod">
		<path d="M33 40C17 37 9 50 12 72C18 61 23 53 34 48Z" fill={silk.mane} />
		<g class="lg lf2" style="transform-origin:93px 55px">
			<path d="M89 52h9l-1 23 3 14h-8l-3-14z" fill={silk.dark} />
			<rect x="91" y="87" width="9" height="4" rx="1" fill="#222" />
		</g>
		<g class="lg lh2" style="transform-origin:44px 54px">
			<path d="M39 50h10l-2 21 4 18h-8l-4-18z" fill={silk.dark} />
			<rect x="43" y="87" width="9" height="4" rx="1" fill="#222" />
		</g>
		<path
			d="M33 45C33 30 52 28 70 30C86 31 97 32 101 41C104 53 96 61 82 61H48C38 61 33 55 33 45Z"
			fill={silk.coat}
		/>
		<path d="M36 50C44 58 70 60 98 52" stroke="#0002" stroke-width="5" fill="none" />
		<path
			d="M89 37 103 14C107 7 116 7 121 12L135 26C138 31 134 35 129 34L116 31 106 52Z"
			fill={silk.coat}
		/>
		<path d="M91 36 104 12 109 13 97 42Z" fill={silk.mane} />
		<path d="M108 11 110 2 115 10Z" fill={silk.coat} />
		<circle cx="119" cy="19" r="2" fill="#141414" />
		<g class="lg lf1" style="transform-origin:93px 55px">
			<path d="M90 52h10l-1 23 3 14h-8l-3-14z" fill={silk.coat} />
			<rect x="92" y="87" width="10" height="4" rx="1" fill="#222" />
		</g>
		<g class="lg lh1" style="transform-origin:44px 54px">
			<path d="M40 49h11l-2 22 4 18h-8l-4-18z" fill={silk.coat} />
			<rect x="44" y="87" width="10" height="4" rx="1" fill="#222" />
		</g>
		<rect
			x="53"
			y="33"
			width="27"
			height="21"
			rx="3"
			fill={silk.color}
			stroke="#fff"
			stroke-width="2"
		/>
		<text
			x="66.5"
			y="48.5"
			text-anchor="middle"
			font-family="Nunito, system-ui, sans-serif"
			font-weight="900"
			font-size="14"
			fill={silk.text}>{letter}</text
		>
		<path
			d="M71 34 78 45 73 50"
			stroke="#f4f4f4"
			stroke-width="5"
			fill="none"
			stroke-linecap="round"
			stroke-linejoin="round"
		/>
		<path d="M62 35C61 25 69 17 80 14L87 20C79 24 73 30 73 37Z" {fill} stroke="#0003" />
		<path d="M80 19 95 27" stroke={fill} stroke-width="5" stroke-linecap="round" />
		<path d="M95 27 111 23" stroke="#3a2a1a" stroke-width="1.3" />
		<circle cx="86" cy="11" r="6.5" {fill} stroke="#0003" />
		<path d="M86 6C91 6 94 9 95 12H86Z" fill="#0005" />
	</g>
</svg>

<style>
	.run :global(.lh1) {
		animation: gal 0.42s linear infinite;
	}
	.run :global(.lf1) {
		animation: gal 0.42s linear -0.1s infinite;
	}
	.run :global(.lh2) {
		animation: gal 0.42s linear -0.21s infinite;
	}
	.run :global(.lf2) {
		animation: gal 0.42s linear -0.31s infinite;
	}
	.run .bod {
		animation: bob 0.21s ease-in-out infinite alternate;
	}
	.idle .bod {
		animation: breath 2.4s ease-in-out infinite alternate;
	}
	.trip .bod {
		transform-origin: 70px 90px;
		animation: trip 0.5s ease-out forwards;
	}
	@keyframes gal {
		0%,
		100% {
			transform: rotate(26deg);
		}
		50% {
			transform: rotate(-30deg);
		}
	}
	@keyframes bob {
		to {
			transform: translateY(-3px);
		}
	}
	@keyframes breath {
		to {
			transform: translateY(-1px);
		}
	}
	@keyframes trip {
		to {
			transform: rotate(16deg) translateY(4px);
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.horse :global(.lg),
		.horse .bod {
			animation: none !important;
		}
	}
</style>
