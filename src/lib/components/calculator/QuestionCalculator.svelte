<!--
	Bouton « Calculatrice » sous l'énoncé (K3 du chantier calculatrice)
	==================================================================

	Le modèle décide (décision 5, Q3) : `options.calculator` réglé par le prof,
	sinon rien (K3-L3). Une valeur fausse ou des applications retirées ne
	cassent pas la question (K3-L2, K3-E1). Masqué en production jusqu'à
	l'essai de David (Q2).

	Léger : le panneau (registre, champ, clavier) ne se charge qu'à la première
	ouverture. Ctrl + K ouvre et ferme (décision 8) ; une seule calculatrice
	répond, la dernière montée dont le bouton se voit.

	Copie (décision 7) : la valeur va dans le champ réponse où était le curseur
	(sinon la première case vide) de la carte `answerArea`. Sans champ réponse
	(QCM, carte de cours), la copie ne se propose pas (K3-L1).
-->
<script module lang="ts">
	/**
	 * Les calculatrices montées, dans l'ordre. Ctrl + K va à la dernière dont le
	 * bouton se voit : l'aperçu du prof garde ses onglets cachés montés.
	 */
	const mounted: { visible: () => boolean }[] = [];

	function shortcutOwner() {
		return mounted.findLast((entry) => entry.visible());
	}
</script>

<script lang="ts">
	import { onMount } from 'svelte';
	import { on } from 'svelte/events';
	import type { MathfieldElement } from 'mathlive';
	import CalculatorIcon from '@lucide/svelte/icons/calculator';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { questionApps, readCalculatorOption } from '#lib/calculator/question.ts';
	import { CALCULATOR_IN_QUESTIONS_OPEN } from '#lib/calculator/question-open.ts';
	import type QuestionCalculatorPanelType from './QuestionCalculatorPanel.svelte';

	// Types
	interface Props {
		/** `options` du modèle, recopiées par l'instance */
		options: unknown;
		/** La carte : on y cherche le champ réponse */
		answerArea: HTMLElement | undefined;
		/** Carte retournée (verso, correction) : la calculatrice se ferme et le bouton s'efface (K3-E2) */
		hidden?: boolean;
	}

	let { options, answerArea, hidden = false }: Props = $props();

	// Constantes
	/** Ordinateur, tablette à l'horizontale : panneau à droite (décision 8) */
	const WIDE_QUERY = '(min-width: 1024px)';

	// Variables
	let buttonElement = $state<HTMLElement>();
	const me = { visible: () => buttonElement?.checkVisibility() === true };
	let Panel = $state<typeof QuestionCalculatorPanelType | null>(null);
	let open = $state(false);
	let collapsed = $state(false);
	let wide = $state(false);
	let canCopy = $state(false);
	/** Le bouton est-il affiché ? Un onglet caché de l'aperçu le garde monté, sans taille */
	let buttonShown = $state(true);
	/** Le dernier champ réponse où était le curseur */
	let lastField: MathfieldElement | null = null;

	const option = $derived(readCalculatorOption(options));
	const apps = $derived(questionApps(option));
	const available = $derived(CALCULATOR_IN_QUESTIONS_OPEN && option !== null && apps.length > 0);
	// Verso, correction : cachée (K3-E2) ; revenue au recto, telle qu'elle était
	const visible = $derived(open && !hidden && buttonShown);

	// Le bouton disparaît (onglet caché, verso) : la calculatrice se cache avec lui
	$effect(() => {
		const element = buttonElement;
		if (!element) return;
		const observer = new ResizeObserver(([entry]) => {
			buttonShown = entry.contentRect.width > 0;
		});
		observer.observe(element);
		return () => observer.disconnect();
	});

	// Fonctions
	function isMathField(target: EventTarget | null): target is MathfieldElement {
		return target instanceof HTMLElement && target.tagName === 'MATH-FIELD';
	}

	/** Un champ où l'élève écrit : éditable, ou en lecture seule avec des cases (question à trous). */
	function isAnswerField(field: MathfieldElement): boolean {
		if (field.closest('.calculatrice-question')) return false;
		if (field.hasAttribute('disabled')) return false;
		if (!field.hasAttribute('read-only') && !field.readOnly) return true;
		return typeof field.getPrompts === 'function' && field.getPrompts({ locked: false }).length > 0;
	}

	function answerFields(): MathfieldElement[] {
		if (!answerArea) return [];
		return [...answerArea.querySelectorAll<MathfieldElement>('math-field')].filter(isAnswerField);
	}

	/** Le champ réponse : celui du curseur, sinon le premier. Case à trous : le curseur y va. */
	function targetField(): MathfieldElement | null {
		const fields = answerFields();
		if (lastField !== null && fields.includes(lastField)) return lastField;
		return fields[0] ?? null;
	}

	/** Le curseur est-il dans une case ? Sinon, la première case vide (ou la première) est choisie. */
	function selectPromptIfNeeded(field: MathfieldElement) {
		if (typeof field.getPrompts !== 'function') return;
		const prompts = field.getPrompts({ locked: false });
		if (prompts.length === 0) return;
		const [start] = field.selection.ranges[0] ?? [0];
		const inside = prompts.some((id) => {
			const range = field.getPromptRange(id);
			return range !== null && start >= range[0] && start <= range[1];
		});
		if (inside) return;
		const target = prompts.find((id) => (field.getPromptValue(id) ?? '') === '') ?? prompts[0];
		const range = field.getPromptRange(target);
		if (range) field.selection = { ranges: [range] };
	}

	function copyToAnswer(latex: string) {
		const field = targetField();
		if (field === null) return;
		field.focus();
		selectPromptIfNeeded(field);
		field.insert(latex, {
			insertionMode: 'replaceSelection',
			selectionMode: 'after',
			format: 'latex',
			feedback: false
		});
		lastField = field;
	}

	function refreshCanCopy() {
		if (open) canCopy = answerFields().length > 0;
	}

	async function show() {
		canCopy = answerFields().length > 0;
		if (Panel === null) {
			Panel = (await import('./QuestionCalculatorPanel.svelte')).default;
		}
		open = true;
		collapsed = false;
	}

	function toggle() {
		if (open && (wide || !collapsed)) open = false;
		else void show();
	}

	onMount(() => {
		mounted.push(me);
		const query = window.matchMedia(WIDE_QUERY);
		wide = query.matches;
		const stops = [
			on(query, 'change', () => (wide = query.matches)),
			on(document, 'focusin', (event) => {
				const target = event.target;
				if (isMathField(target) && answerArea?.contains(target) && isAnswerField(target)) {
					lastField = target;
				}
				refreshCanCopy();
			}),
			// « Valider » met la case en lecture seule : la copie ne se propose plus
			on(document, 'click', () => requestAnimationFrame(refreshCanCopy)),
			on(window, 'keydown', (event) => {
				if (!available || hidden || shortcutOwner() !== me) return;
				if ((event.ctrlKey || event.metaKey) && !event.altKey && event.key.toLowerCase() === 'k') {
					event.preventDefault();
					toggle();
				}
			})
		];
		return () => {
			stops.forEach((stop) => stop());
			mounted.splice(mounted.indexOf(me), 1);
		};
	});
</script>

{#if available && !hidden && option !== null}
	<div class="flex justify-center" bind:this={buttonElement}>
		<Button
			variant="outline"
			size="sm"
			aria-pressed={open}
			title="Calculatrice (Ctrl + K)"
			onclick={toggle}
			data-testid="calculator-button"
		>
			<CalculatorIcon class="size-4" aria-hidden="true" />
			Calculatrice
		</Button>
	</div>
{/if}

{#if Panel !== null && available && option !== null}
	<!-- Réglage changé (aperçu de l'éditeur) : une calculatrice neuve -->
	{#key `${option.preset}:${apps.join(',')}`}
		<Panel
			preset={option.preset}
			{apps}
			open={visible}
			{collapsed}
			{wide}
			{canCopy}
			oncopy={copyToAnswer}
			onclose={() => (open = false)}
			oncollapse={() => (collapsed = true)}
			onexpand={() => (collapsed = false)}
		/>
	{/key}
{/if}
