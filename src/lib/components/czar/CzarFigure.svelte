<!--
@component
Le Czar Alexis, debout, en manteau impérial bleu glace et toque blanche, un
sablier à la main (maquette validée le 2026-12-13). `mood` : `calm`, `furious`
(sourcils froncés, joues rouges, fumée), `beaten` (penché, sablier tombé),
`proud` (sablier vide levé : la classe n'a pas eu le temps). Jamais menaçant :
il n'attaque personne (ADR 0056, point 7). Décoratif sauf si `label` est donné.
-->
<script lang="ts">
	import { cn } from '#lib/utils.ts';
	import type { CzarMood } from '#lib/czar/display.ts';

	let {
		mood = 'calm',
		label,
		class: className
	}: {
		mood?: CzarMood;
		/** Texte lu par un lecteur d'écran ; absent : décoratif */
		label?: string;
		class?: string;
	} = $props();

	const uid = $props.id();
	const BUTTONS_Y = [118, 140, 206, 232];

	const brow = $derived(
		mood === 'furious'
			? 'M78 50 96 56M122 50 104 56'
			: mood === 'beaten'
				? 'M80 54 95 50M120 54 105 50'
				: 'M79 53 96 52M104 52 121 53'
	);
	const mouth = $derived(mood === 'proud' ? 'M93 88 C98 91 102 91 107 88' : 'M93 89 H107');
</script>

{#snippet glass(x: number, y: number, scale: number, empty: boolean)}
	<g transform="translate({x} {y}) scale({scale})">
		<rect x="0" y="0" width="36" height="6" rx="2" fill="#8a5a1c" />
		<rect x="0" y="46" width="36" height="6" rx="2" fill="#8a5a1c" />
		<path d="M4 6 H32 L19 26 L32 46 H4 L17 26Z" fill="#e6f4fb" stroke="#9fcde3" stroke-width="2" />
		{#if empty}
			<path d="M5 44 H31 L18 30Z" fill="#e9b43a" />
		{:else}
			<path d="M7 8 H29 L18 22Z" fill="#e9b43a" />
			<path d="M11 44 H25 L18 38Z" fill="#e9b43a" />
		{/if}
	</g>
{/snippet}

<svg
	viewBox="0 0 210 310"
	class={cn('block h-full w-auto overflow-visible', className)}
	role={label ? 'img' : undefined}
	aria-label={label}
	aria-hidden={label ? undefined : 'true'}
>
	<defs>
		<linearGradient id="czar-coat-{uid}" x1="0" y1="0" x2="1" y2="0">
			<stop offset="0" stop-color="#4f93ba" />
			<stop offset=".6" stop-color="#3a7aa1" />
			<stop offset="1" stop-color="#2c6488" />
		</linearGradient>
	</defs>
	<g transform={mood === 'beaten' ? 'rotate(-7 100 300)' : undefined}>
		<ellipse cx="100" cy="300" rx="92" ry="9" fill="#123548" opacity=".18" />
		<path
			d="M100 88 C60 92 46 120 40 160 L14 298 H186 L160 160 C154 120 140 92 100 88Z"
			fill="url(#czar-coat-{uid})"
		/>
		<path
			d="M100 88 C80 90 66 100 58 120 L44 298 H14 L40 160 C46 120 60 92 100 88Z"
			fill="#fff"
			opacity=".12"
		/>
		<path d="M14 288 H186 V302 H14Z" fill="#f4f8fb" />
		<path d="M14 298 H186 V302 H14Z" fill="#c9dde8" />
		<path d="M93 96 H107 V292 H93Z" fill="#f4f8fb" />
		<path d="M103 96 H107 V292 H103Z" fill="#c9dde8" />
		<rect x="44" y="176" width="112" height="12" rx="3" fill="#e9b43a" />
		<rect x="92" y="173" width="16" height="18" rx="3" fill="#c48f1e" />
		{#each BUTTONS_Y as y (y)}
			<circle cx="88" cy={y} r="3.2" fill="#e9b43a" />
			<circle cx="112" cy={y} r="3.2" fill="#e9b43a" />
		{/each}
		<path
			d="M62 96 C70 88 86 84 100 84 C114 84 130 88 138 96 L136 108 C120 100 80 100 64 108Z"
			fill="#f4f8fb"
		/>
		<!-- Bras gauche (côté spectateur) -->
		<path
			d="M54 112 C40 130 34 150 36 166"
			stroke="#3a7aa1"
			stroke-width="16"
			stroke-linecap="round"
			fill="none"
		/>
		<circle cx="36" cy="170" r="9" fill="#fff" />
		<!-- Bras du sablier -->
		{#if mood === 'proud'}
			<path
				d="M146 112 C168 100 176 80 178 58"
				stroke="#3a7aa1"
				stroke-width="16"
				stroke-linecap="round"
				fill="none"
			/>
			<circle cx="178" cy="56" r="9" fill="#fff" />
			{@render glass(166, 10, 0.9, true)}
		{:else if mood === 'beaten'}
			<path
				d="M146 116 C160 140 162 170 156 196"
				stroke="#3a7aa1"
				stroke-width="16"
				stroke-linecap="round"
				fill="none"
			/>
			<circle cx="156" cy="200" r="9" fill="#fff" />
			<g transform="rotate(80 186 278)">{@render glass(170, 252, 0.75, false)}</g>
		{:else}
			<path
				d="M146 112 C166 124 174 142 172 160"
				stroke="#3a7aa1"
				stroke-width="16"
				stroke-linecap="round"
				fill="none"
			/>
			<circle cx="172" cy="164" r="9" fill="#fff" />
			{@render glass(158, 150, 0.9, false)}
		{/if}
		<!-- Visage -->
		<ellipse cx="100" cy="62" rx="24" ry="26" fill="#f0c6a0" />
		<path d="M100 36 C124 36 124 62 124 62 C124 50 112 44 100 44Z" fill="#d9a983" opacity=".5" />
		<path
			d="M76 66 C76 100 88 112 100 114 C112 112 124 100 124 66 C118 78 110 82 100 82 C90 82 82 78 76 66Z"
			fill="#3a2a22"
		/>
		<path
			d="M90 78 C96 74 104 74 110 78"
			stroke="#3a2a22"
			stroke-width="5"
			stroke-linecap="round"
			fill="none"
		/>
		<path d={mouth} stroke="#7a3b2c" stroke-width="2.5" stroke-linecap="round" fill="none" />
		{#if mood === 'furious'}
			<circle cx="84" cy="70" r="5" fill="#e0442b" opacity=".45" />
			<circle cx="116" cy="70" r="5" fill="#e0442b" opacity=".45" />
		{/if}
		<ellipse cx="90" cy="63" rx="5" ry="4" fill="#fff" />
		<ellipse cx="110" cy="63" rx="5" ry="4" fill="#fff" />
		<circle cx="90" cy="63.5" r="2.6" fill="#14222b" />
		<circle cx="110" cy="63.5" r="2.6" fill="#14222b" />
		<path d={brow} stroke="#2a1d17" stroke-width="4" stroke-linecap="round" fill="none" />
		<!-- Toque de fourrure -->
		<path
			d="M72 44 C70 24 82 14 100 14 C118 14 130 24 128 44 C120 40 80 40 72 44Z"
			fill="#f4f8fb"
		/>
		<path d="M100 14 C118 14 130 24 128 44 C122 42 112 41 104 41Z" fill="#c9dde8" />
		<path d="M70 40 C84 36 116 36 130 40 L130 48 C116 44 84 44 70 48Z" fill="#e3eef4" />
		{#if mood === 'furious'}
			<g fill="#fff" opacity=".85">
				<circle cx="66" cy="20" r="6" />
				<circle cx="58" cy="10" r="4" />
				<circle cx="134" cy="20" r="6" />
				<circle cx="142" cy="10" r="4" />
			</g>
		{/if}
	</g>
</svg>
