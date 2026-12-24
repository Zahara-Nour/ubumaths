<!--
	CustomFlashCard Component
	=========================

	Displays custom SRS flashcards (non-template) with flip functionality.

	Features:
	- Front/back flip animation
	- Markdown rendering with KaTeX support
	- Similar UX to FlashCard but simplified for custom content
	- FlipCard-style height management

	Props:
	- frontContent: TemplateMarkdown (front side)
	- backContent: TemplateMarkdown (back side)
	- onFlip: Callback when flipped
	- size: 'sm' | 'md' | 'lg'
-->

<script lang="ts">
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { RotateCw } from '@lucide/svelte';
	import { cn } from '#lib/utils.ts';
	import type { TemplateMarkdown } from '#lib/ubumark/index.ts';

	interface Props {
		frontContent: TemplateMarkdown;
		backContent: TemplateMarkdown;
		onFlip?: (isFlipped: boolean) => void;
		size?: 'sm' | 'md' | 'lg';
	}

	let { frontContent, backContent, onFlip, size = 'md' }: Props = $props();

	// State
	let isFlipped = $state(false);
	let frontHeight = $state(0);
	let backHeight = $state(0);
	let maxViewportHeight = $state(0);

	// Element references : la fiche de chaque face, pas la face, dont la hauteur est
	// imposée (même défaut que CorrectionCard : fin coupée au lieu de défiler)
	let frontElement: HTMLElement | null = $state(null);
	let backElement: HTMLElement | null = $state(null);

	// Derived
	const currentHeight = $derived(
		Math.min(Math.max(frontHeight, backHeight), maxViewportHeight || 10000)
	);
	const isScrollable = $derived(Math.max(frontHeight, backHeight) > maxViewportHeight);

	// Markdown content (already TemplateMarkdown strings)
	const frontMarkdown = $derived(frontContent);
	const backMarkdown = $derived(backContent);

	// Calculate max viewport height
	$effect(() => {
		if (typeof window !== 'undefined') {
			maxViewportHeight = window.innerHeight * 0.8;
		}
	});

	// Measure heights
	$effect(() => {
		if (!frontElement || !backElement) return;

		const observer = new ResizeObserver((entries) => {
			for (const entry of entries) {
				// Hauteur bordure et marges internes comprises (la fiche a un padding)
				const height = (entry.target as HTMLElement).offsetHeight;
				if (entry.target === frontElement) {
					frontHeight = height;
				} else if (entry.target === backElement) {
					backHeight = height;
				}
			}
		});

		observer.observe(frontElement);
		observer.observe(backElement);

		return () => observer.disconnect();
	});

	/**
	 * Handle flip
	 */
	function handleFlip() {
		isFlipped = !isFlipped;
		onFlip?.(isFlipped);
	}

	/**
	 * Size classes
	 */
	const sizeClasses = {
		sm: 'max-w-md',
		md: 'max-w-2xl',
		lg: 'max-w-4xl'
	};
</script>

<div class={cn('custom-flash-card-wrapper mx-auto w-full', sizeClasses[size])}>
	<div
		class="flip-container"
		class:flipped={isFlipped}
		style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'}; perspective: 1000px;"
	>
		<div
			class="flip-inner"
			data-capture-flip
			class:flipped={isFlipped}
			style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
		>
			<!-- FRONT FACE -->
			<div
				class={cn('flip-face flip-front', isScrollable && 'scrollable')}
				data-capture-face={isFlipped ? 'hidden' : 'shown'}
				style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
			>
				<Card.Root bind:ref={frontElement} class="min-h-full shrink-0">
					<Card.Header>
						<Card.Title>Question</Card.Title>
					</Card.Header>

					<Card.Content class="space-y-4">
						<div class="content-section rounded-lg border bg-card p-4">
							<MarkdownRenderer content={frontMarkdown} />
						</div>
					</Card.Content>
				</Card.Root>

				<!-- Flip Button -->
				<button
					class="flip-button"
					onclick={handleFlip}
					aria-label="Voir la réponse"
					title="Voir la réponse"
				>
					<RotateCw class="h-5 w-5" />
				</button>
			</div>

			<!-- BACK FACE -->
			<div
				class={cn('flip-face flip-back', isScrollable && 'scrollable')}
				data-capture-face={isFlipped ? 'shown' : 'hidden'}
				style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
			>
				<Card.Root bind:ref={backElement} class="min-h-full shrink-0">
					<Card.Header>
						<Card.Title>Réponse</Card.Title>
					</Card.Header>

					<Card.Content class="space-y-4">
						<div class="content-section rounded-lg border bg-card p-4">
							<MarkdownRenderer content={backMarkdown} />
						</div>
					</Card.Content>
				</Card.Root>

				<!-- Flip Button (Back) -->
				<button
					class="flip-button"
					onclick={handleFlip}
					aria-label="Retour à la question"
					title="Retour à la question"
				>
					<RotateCw class="h-5 w-5" />
				</button>
			</div>
		</div>
	</div>
</div>

<style>
	/* Flip Container */
	.flip-container {
		position: relative;
		width: 100%;
		perspective: 1000px;
	}

	.flip-inner {
		position: relative;
		width: 100%;
		transform-style: preserve-3d;
		transition:
			transform 0.6s cubic-bezier(0.33, 1, 0.68, 1),
			height 0.6s cubic-bezier(0.33, 1, 0.68, 1);
	}

	.flip-inner.flipped {
		transform: rotateY(180deg);
	}

	.flip-face {
		position: absolute;
		width: 100%;
		backface-visibility: hidden;
		-webkit-backface-visibility: hidden;
		box-sizing: border-box;
		overflow: hidden;
		display: flex;
		flex-direction: column;
	}

	.flip-front {
		transform: rotateY(0deg);
	}

	.flip-back {
		transform: rotateY(180deg);
	}

	.flip-face.scrollable {
		overflow-y: auto;
		scrollbar-width: thin;
		scrollbar-color: var(--color-muted) transparent;
	}

	.flip-face.scrollable::-webkit-scrollbar {
		width: 8px;
	}

	.flip-face.scrollable::-webkit-scrollbar-track {
		background: transparent;
	}

	.flip-face.scrollable::-webkit-scrollbar-thumb {
		background: var(--color-muted);
		border-radius: 4px;
	}

	/* Flip Button */
	.flip-button {
		position: absolute;
		bottom: calc(1rem * var(--font-scale, 1));
		right: calc(1rem * var(--font-scale, 1));
		z-index: 10;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: calc(3rem * var(--font-scale, 1));
		height: calc(3rem * var(--font-scale, 1));
		border-radius: 50%;
		background: var(--color-primary);
		color: var(--color-primary-foreground);
		border: none;
		cursor: pointer;
		box-shadow:
			0 4px 6px rgba(0, 0, 0, 0.1),
			0 2px 4px rgba(0, 0, 0, 0.06);
		transition: all 0.3s ease;
	}

	.flip-button:hover {
		transform: scale(1.1) rotate(180deg);
		box-shadow:
			0 10px 15px rgba(0, 0, 0, 0.1),
			0 4px 6px rgba(0, 0, 0, 0.05);
	}

	.flip-button:active {
		transform: scale(1.05) rotate(180deg);
	}

	/* Content Section */
	.content-section {
		animation: fadeIn 0.3s ease-in-out;
	}

	@keyframes fadeIn {
		from {
			opacity: 0;
			transform: translateY(10px);
		}
		to {
			opacity: 1;
			transform: translateY(0);
		}
	}

	/* Responsive */
	@media (max-width: 640px) {
		.flip-button {
			width: calc(2.5rem * var(--font-scale, 1));
			height: calc(2.5rem * var(--font-scale, 1));
			bottom: calc(0.75rem * var(--font-scale, 1));
			right: calc(0.75rem * var(--font-scale, 1));
		}
	}
</style>
