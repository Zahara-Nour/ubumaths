<!--
	NotionCloud — nuage des notions d'une branche (travail libre)
	=============================================================
	Une bulle par notion, d'autant plus grosse qu'elle a de modèles publiés ;
	un toucher (ou Entrée, Espace) ouvre la feuille de lancement.
	« Vu en classe » (`showSeen`) : bulles vues au centre, vives, bordure orange
	d'autant plus épaisse que la séance est récente ; les autres pâles.
-->
<script lang="ts">
	import { packBubbles, wrapLabel } from './layout.ts';
	import { seenLabel, seenStrokeWidth } from '#lib/questions/seen-in-class.ts';

	interface CloudNotion {
		id: string;
		name: string;
		templateCount: number;
		/** Jours depuis la dernière séance qui l'a vue ; `null` : pas vue */
		seenDays?: number | null;
	}

	interface Props {
		notions: CloudNotion[];
		color: string;
		/** Montrer « vu en classe » (l'élève a au moins une notion vue) */
		showSeen?: boolean;
		onselect: (notionId: string) => void;
	}

	let { notions, color, showSeen = false, onselect }: Props = $props();

	const WIDTH = 360;
	const HEIGHT = 440;
	const MIN_RADIUS = 46;

	let bubbles = $derived(
		packBubbles(
			notions,
			(n) => n.templateCount,
			WIDTH,
			HEIGHT,
			MIN_RADIUS,
			// Vues en classe au centre, les plus récentes d'abord
			(n) => (showSeen ? (n.seenDays ?? Number.MAX_SAFE_INTEGER) : 0)
		)
	);

	function seenDaysOf(notion: CloudNotion): number | null {
		return showSeen ? (notion.seenDays ?? null) : null;
	}

	/** Taille du texte selon la bulle ; lignes coupées pour tenir dedans */
	function label(name: string, r: number) {
		const fontSize = Math.max(11.5, Math.min(15, r / 3.6));
		const maxChars = Math.max(8, Math.floor((1.6 * r) / (fontSize * 0.55)));
		return { fontSize, lines: wrapLabel(name, maxChars).slice(0, 4) };
	}

	function handleKeydown(event: KeyboardEvent, notionId: string) {
		if (event.key === 'Enter' || event.key === ' ') {
			event.preventDefault();
			onselect(notionId);
		}
	}
</script>

<svg
	viewBox="0 0 {WIDTH} {HEIGHT}"
	class="mx-auto block w-full max-w-[26rem]"
	role="group"
	aria-label="Notions de la branche"
>
	{#each bubbles as bubble (bubble.item.id)}
		{@const text = label(bubble.item.name, bubble.r)}
		{@const days = seenDaysOf(bubble.item)}
		<g
			class="cloud-bubble cursor-pointer outline-none"
			class:vivid={days !== null}
			class:faded={showSeen && days === null}
			role="button"
			tabindex="0"
			aria-label="{bubble.item.name}, {bubble.item.templateCount} modèle{bubble.item.templateCount >
			1
				? 's'
				: ''}{days !== null ? `, ${seenLabel(days).toLowerCase()}` : ''}"
			onclick={() => onselect(bubble.item.id)}
			onkeydown={(event) => handleKeydown(event, bubble.item.id)}
		>
			<circle
				cx={bubble.x}
				cy={bubble.y}
				r={days !== null ? bubble.r - seenStrokeWidth(days) / 2 : bubble.r}
				fill={color}
				stroke={days !== null ? 'var(--color-fig-orange)' : color}
				stroke-width={days !== null ? seenStrokeWidth(days) : 1.5}
			/>
			<text
				x={bubble.x}
				y={bubble.y}
				text-anchor="middle"
				class="fill-foreground font-semibold"
				style:font-size="{text.fontSize}px"
			>
				{#each text.lines as line, k (k)}
					<tspan x={bubble.x} dy={k === 0 ? `${0.35 - (text.lines.length - 1) * 0.6}em` : '1.2em'}
						>{line}</tspan
					>
				{/each}
			</text>
		</g>
	{/each}
</svg>

<style>
	.cloud-bubble circle {
		fill-opacity: 0.3;
	}
	.cloud-bubble:hover circle {
		fill-opacity: 0.5;
	}
	.cloud-bubble.vivid circle {
		fill-opacity: 0.65;
	}
	.cloud-bubble.vivid:hover circle {
		fill-opacity: 0.8;
	}
	.cloud-bubble.faded circle {
		fill-opacity: 0.14;
	}
	.cloud-bubble.faded:hover circle {
		fill-opacity: 0.3;
	}
	.cloud-bubble:focus-visible circle {
		stroke: var(--color-ring);
		stroke-width: 3;
	}
</style>
