<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	/**
	 * Le champ de définition d'une carte : `f(x) =` puis un champ MathLive.
	 *
	 * Phase 0 `/grapheur` §1 C5 à C10. La frappe met l'objet à jour d'elle-même,
	 * 0,3 s après la dernière touche — comme le grapheur, et sans bouton. Une
	 * définition illisible porte son erreur (message de la carte) ; on ne garde
	 * pas « l'ancienne courbe » à côté : une seule vérité.
	 */
	import { flushSync, onMount } from 'svelte';
	import { convertLatexToMarkup } from 'mathlive';
	import { on } from 'svelte/events';
	import type { MathfieldElement } from 'mathlive';
	import MathField from '#lib/components/MathField.svelte';
	import { useAtelier } from '#lib/atelier/context.ts';
	import { definitionFromField, fieldLatexOf, withDecimalCommas } from '#lib/atelier/mathfield.ts';
	import { internalDefinition, typedLetterOf } from '#lib/atelier/letter.ts';
	import {
		intervalWord,
		ONLY_FUNCTIONS,
		readInterval,
		splitInterval
	} from '#lib/atelier/interval.ts';
	import { parseDefinition } from '#lib/atelier/parse.ts';
	import { commaRefusalLatex } from '#lib/mathAST/cli/core/decimal-comma.ts';
	import { cardWordAtCaret, denominatorOf } from '#lib/atelier/natural-input.ts';
	import { leaveNumberExponent, typesCharacter } from '#lib/atelier/leave-exponent.ts';
	import { tidyDecimalCommas } from '#lib/atelier/tidy-decimal.ts';
	import { withSinonWord } from '#lib/atelier/piecewise.ts';
	import { displayName } from '#lib/atelier/names.ts';
	import type { AtelierObject } from '#lib/atelier/types.ts';
	import { isConstruction } from '#lib/atelier/construction.ts';
	import { restingLinesOf } from '#lib/atelier/piece-lines.ts';

	interface Props {
		object: AtelierObject;
		/**
		 * Quand la frappe est rangée : 0,3 s après la dernière touche (`typing`),
		 * ou seulement à Entrée et à la sortie du champ (`validate`, carte d'une
		 * fonction, lot 3 de la refonte : décision de David du 2026-10-18).
		 */
		commit?: 'typing' | 'validate';
		/** Le préfixe `f(x) =` : la carte d'une fonction l'écrit elle-même, nom compris. */
		showPrefix?: boolean;
		/** Prendre le focus au montage : par défaut, une carte neuve (C9). */
		autofocus?: boolean;
	}

	let {
		object,
		commit = 'typing',
		showPrefix = true,
		autofocus = object.definition === ''
	}: Props = $props();

	const uid = $props.id();

	/** Délai après la dernière touche — celui du grapheur (`FunctionInput`). */
	const TYPING_DELAY_MS = 300;

	const atelier = useAtelier();

	let element = $state<MathfieldElement>();

	/**
	 * La lettre de l'élève (`f(t)`). Le champ montre et reçoit `t` ; l'atelier
	 * range en x (`letter.ts`).
	 */
	const letter = $derived(typedLetterOf(atelier, object));

	/** Pourquoi la dernière frappe n'a pas été rangée (`f(t) = t + x`), ou `null`. */
	let refusal = $state<string | null>(null);

	/** Ce qu'affiche le champ, en LaTeX. */
	// svelte-ignore state_referenced_locally
	let latex = $state(fieldLatexOf(object, atelier.functionNames, typedLetterOf(atelier, object)));

	/**
	 * La dernière définition que CE champ a écrite dans l'atelier.
	 *
	 * Sert à distinguer « la définition a changé parce que j'ai tapé » (on ne
	 * touche à rien : le curseur de l'élève resterait sinon renvoyé au début) de
	 * « elle a changé ailleurs », dans Calcul (C8 : le champ suit).
	 */
	// svelte-ignore state_referenced_locally
	let lastWritten = object.definition;

	/**
	 * La lettre que montre le champ. ⚠️ Elle peut changer SANS que la définition
	 * rangée change : Calcul `f(s) = s^2` après `f(t) = t^2` range toujours x^2,
	 * et le champ restait en t (revue de #905).
	 */
	// svelte-ignore state_referenced_locally
	let lastLetter = letter;

	/** L'ensemble rangé (`sur [0;1]`) que montre le champ : changé ailleurs, le champ suit. */
	// svelte-ignore state_referenced_locally
	let lastInterval = intervalOf(object);

	let timer: ReturnType<typeof setTimeout> | null = null;

	/**
	 * L'élève a-t-il tapé depuis la dernière écriture ?
	 *
	 * ⚠️ Sans lui, ouvrir puis fermer une carte réécrivait la définition : le
	 * champ montre une TRADUCTION en LaTeX (`sqrt(x)` → `\sqrt{x}`), différente
	 * du texte rangé, et la fermeture l'écrivait comme si on l'avait tapée
	 * (revue du lot 2a, A).
	 */
	let dirty = $state(false);

	/** Le champ a-t-il le focus ? Sans lui, une fonction par morceaux s'écrit en lignes. */
	let focused = $state(false);

	/**
	 * Au repos, une fonction par morceaux : un morceau par ligne, derrière
	 * l'accolade (chantier `carte-morceaux-lignes`, David, 2026-11-29). Jamais
	 * pendant la modification, ni après un refus : les lignes de l'ANCIENNE
	 * définition feraient croire que la saisie est rangée.
	 */
	const resting = $derived.by(() => {
		if (commit !== 'validate' || focused || dirty || refusal !== null) return null;
		const lines = restingLinesOf(object, atelier.functionNames, letter);
		if (lines === null) return null;
		// LaTeX regénéré par `toLatex` depuis l'arbre (`piece-lines.ts`), jamais le texte rangé
		return { ...lines, markup: convertLatexToMarkup(lines.latex, { defaultMode: 'inline-math' }) };
	});

	const prefix = $derived(
		object.kind === 'function'
			? `${object.name}(${letter}) =`
			: object.kind === 'sequence'
				? // Une récurrence donne le terme SUIVANT (décision S3)
					object.mode === 'recurrence'
					? `${object.name}(n+1) =`
					: `${object.name}(n) =`
				: // Une courbe se nomme avec « : » (G5) : le champ porte l'équation entière ;
					// une construction (`d = (AB)`, lot 2) avec « = »
					object.kind === 'curve' && !isConstruction(object)
					? `${object.name} :`
					: `${object.name} =`
	);

	/** `sur ℝ` : un ensemble qui ne restreint rien. */
	function isWholeLine(written: string, shownLetter: string): boolean {
		const read = readInterval(written, shownLetter);
		return read.ok && read.domain === null;
	}

	function intervalOf(o: AtelierObject): string | undefined {
		return o.kind === 'function' ? o.interval : undefined;
	}

	/**
	 * Mesuré dans Chromium (`intervalle-champ.svelte.test.ts`) : avec `smartFence`,
	 * taper `[0;1[` écrit `\left\lbrack0;1\left\lbrack\right\rbrack\right\rbrack`,
	 * illisible. Coupé dès que le champ d'une fonction contient le « sur » d'un
	 * intervalle (suivi d'un ensemble, ou en fin de saisie) — comme
	 * les cases « intervalles » des questions —, rendu sinon (les parenthèses se
	 * referment). Jugé à chaque touche, AVANT MathLive (`keydown` en capture) :
	 * l'événement `input` arrive trop tard, après plusieurs frappes rapides.
	 */
	function updateSmartFence() {
		// La MÊME règle que le découpage (`intervalWord`), « sur » en fin de saisie compris
		if (element && object.kind === 'function') {
			element.smartFence = intervalWord(element.value, 'latex', true) === null;
		}
	}

	/** `x\,+\,1` → `x + 1` : une espace LaTeX ordinaire, que la lecture ignore (`\cos\,x` → `\cos x`). */
	function withoutTypedSpaces(typed: string): string {
		return typed.replace(/\\,/g, ' ');
	}

	/** Écrire maintenant ce qui a été tapé. */
	function flush() {
		if (timer !== null) clearTimeout(timer);
		timer = null;
		if (!dirty) return;
		dirty = false;
		// `f(x) = x^2 sur [0;+∞[` : l'ensemble est lu à part (`interval.ts`)
		// L'espace tapée d'une fonction (`x\,+\,1`) se voit dans le champ, sans être rangée
		// La virgule entre deux chiffres est décimale dans TOUTE carte (ADR 0046) : jamais
		// de liste de types ici, c'est ce qui avait oublié les valeurs et les courbes (V360)
		const decimal = withDecimalCommas(latex);
		const shown = object.kind === 'function' ? withSinonWord(withoutTypedSpaces(decimal)) : decimal;
		// `max(1,2)` vaudrait 1,2 sans rien dire : refusé, comme dans la console
		const ambiguous = commaRefusalLatex(shown);
		if (ambiguous !== null) {
			refusal = ambiguous;
			return;
		}
		const { body, written } = splitInterval(shown, 'latex');
		if (written !== null && object.kind !== 'function') {
			refusal = ONLY_FUNCTIONS;
			return;
		}
		const typed = definitionFromField(object.kind, body);
		const internal =
			object.kind === 'function'
				? internalDefinition(typed, letter, object.name, 'keyboard', atelier.functionNames)
				: ({ ok: true, definition: typed } as const);
		// Rien n'est rangé : renommer t → x changerait le sens en silence
		refusal = internal.ok ? null : internal.message;
		if (!internal.ok) return;
		const definition = internal.definition;
		// À la validation, une saisie illisible ne remplace pas la définition qui
		// marche : l'erreur se dit sur le champ, Échap revient à l'ancienne (lot 3)
		if (commit === 'validate') {
			const unreadable = parseDefinition(
				object.kind,
				definition,
				'keyboard',
				atelier.functionNames
			).error;
			if (unreadable !== undefined) {
				// Le message redit la saisie : `1,2`, comme tapé, pas le `1{,}2` du LaTeX
				refusal = unreadable.replaceAll('{,}', ',');
				return;
			}
		}
		// `sur ℝ` ne range rien : sans cette lecture, chaque frappe relançait un update
		const wanted =
			written !== null && isWholeLine(written, letter) ? undefined : (written ?? undefined);
		if (definition === object.definition && wanted === intervalOf(object)) return;
		// I6 : effacer « sur … » retire l'intervalle (`null`). Une validation = une
		// étape d'Annuler / Rétablir (lot 5)
		const updated = atelier.step(`modifier ${displayName(object.name)}`, () =>
			atelier.update(
				object.name,
				definition,
				'keyboard',
				undefined,
				object.kind === 'function' ? written : undefined
			)
		);
		// Ensemble illisible, vide, hors du domaine (I3) : rien n'est rangé
		if (!updated.ok) {
			refusal = updated.message;
			return;
		}
		lastWritten = definition;
		lastInterval = intervalOf(updated.object);
	}

	/** La virgule réécrite relance `input` : l'écho est ignoré. */
	let rewriting = false;

	/**
	 * Pendant la frappe, comme la console : `1,5/2` prend tout le nombre (V360).
	 * Aussi AVANT chaque touche (`keydown`) : à une frappe rapide, `input` arrive
	 * après le `/` (mesuré).
	 */
	function rewriteCommas() {
		if (!element) return;
		rewriting = true;
		tidyDecimalCommas(element);
		rewriting = false;
	}

	function handleInput() {
		if (rewriting) return;
		rewriteCommas();
		if (element) latex = element.value;
		dirty = true;
		if (commit === 'validate') return;
		if (timer !== null) clearTimeout(timer);
		timer = setTimeout(flush, TYPING_DELAY_MS);
	}

	/** `x^12+1` : un nombre reste en haut, la suite redescend (V359, comme la console) */
	function leaveFinishedExponent(event: KeyboardEvent) {
		if (!element || event.isComposing || !typesCharacter(event)) return;
		leaveNumberExponent(element, event.key);
	}

	/**
	 * L'espace après « pour », « sur » (et « ou », « et » après « pour ») fait du
	 * mot un MOT (`\text{ pour }`), comme dans la console : MathLive ignore
	 * l'espace et collait sinon les lettres à ce qui précède (`xpourx>2`, en
	 * italique, comme un produit) jusqu'à la validation. Carte d'une fonction
	 * seulement, au niveau 0 (pas dans une fraction ni un exposant).
	 */
	function finishWordOnSpace(event: KeyboardEvent) {
		if (!element || event.key !== ' ' || event.isComposing) return;
		if (event.ctrlKey || event.metaKey || event.altKey) return;
		// Une sélection (revue) : l'espace la remplace, le mot à gauche n'est pas touché
		if (!element.selectionIsCollapsed) return;
		leaveSimpleDenominator();
		if ((element.getElementInfo(element.position)?.depth ?? 0) > 0) return;
		const found = cardWordAtCaret(element.getValue(0, element.position, 'latex'));
		if (found === null) return;
		event.preventDefault();
		const end = element.position;
		element.selection = { ranges: [[end - found.atoms, end]] };
		element.insert(found.latex, {
			insertionMode: 'replaceSelection',
			selectionMode: 'after',
			format: 'latex',
			mode: 'math'
		});
		// Mesuré : le curseur reste sinon en mode texte, `x>2` partait dans le mot
		element.executeCommand(['switchMode', 'math']);
		latex = element.value;
		handleInput();
		updateSmartFence();
	}

	/**
	 * `1/x pour x > 0` : l'espace tapée au bout d'un dénominateur simple (des
	 * chiffres, une lettre) sort d'abord de la fraction, comme dans la console
	 * (`NaturalField`) — sinon elle s'y écrit (mesuré : `\frac{1}{x\,pour…}`).
	 */
	function leaveSimpleDenominator() {
		if (!element) return;
		const here = element.getElementInfo(element.position);
		const next = element.getElementInfo(element.position + 1);
		if (here?.depth !== 1 || next?.depth !== 0 || !/^\\d?frac/.test(next.latex ?? '')) return;
		const denominator = denominatorOf(next.latex ?? '');
		if (/^(?:\d+|[A-Za-z])$/.test(denominator ?? '')) element.position = element.position + 1;
	}

	/**
	 * Clic, tape ou Tab sur les lignes : la carte repasse sur une ligne, le
	 * curseur à la fin (Q2). ⚠️ Le champ est montré PUIS focalisé dans le même
	 * geste (`flushSync`) : sur iPhone, un focus hors du geste n'ouvre pas le clavier.
	 */
	function startEditing() {
		if (!element || focused) return;
		flushSync(() => {
			focused = true;
		});
		// Après `flushSync` seulement : caché (`display: none`), le champ refuse le focus
		element.focus();
		element.position = element.lastOffset;
	}

	/** Revenir à la définition rangée : la frappe en cours est oubliée. */
	function restore() {
		dirty = false;
		refusal = null;
		latex = fieldLatexOf(object, atelier.functionNames, letter);
		if (element) element.value = latex;
		updateSmartFence();
	}

	/**
	 * Ranger ce que le champ montre À CET INSTANT. ⚠️ Lu sur l'élément : à une
	 * frappe rapide suivie d'Entrée, la valeur liée (`latex`) et `dirty`
	 * peuvent ne pas avoir encore suivi (mesuré dans les tests au vrai clavier).
	 */
	function commitNow() {
		if (element && element.value !== latex) {
			latex = element.value;
			dirty = true;
		}
		flush();
	}

	/**
	 * Entrée range ; Échap, en mode `validate`, rétablit. Échap est TOUJOURS
	 * pris au champ (`preventDefault`) : sinon MathLive passe en saisie LaTeX
	 * (revue de #1488). Il n'est arrêté (`stopPropagation`) que quand il y a
	 * quelque chose à rétablir — sinon il fermerait aussi la console (lot 2) ;
	 * sans frappe en cours, il continue son chemin.
	 */
	function handleKeydown(event: KeyboardEvent) {
		if (commit !== 'validate') return;
		// Entrée range ; Ctrl+Entrée reste le raccourci de la console (lot 2)
		if (event.key === 'Enter' && !event.ctrlKey && !event.metaKey) {
			commitNow();
			return;
		}
		if (event.key !== 'Escape') return;
		event.preventDefault();
		if (!dirty && refusal === null) return;
		event.stopPropagation();
		restore();
	}

	// C8 : modifiée ailleurs, la définition est recopiée dans le champ
	$effect(() => {
		const definition = object.definition;
		const shownLetter = letter;
		const interval = intervalOf(object);
		if (definition === lastWritten && shownLetter === lastLetter && interval === lastInterval) {
			return;
		}
		lastWritten = definition;
		lastLetter = shownLetter;
		lastInterval = interval;
		// La version venue d'ailleurs l'emporte sur une frappe encore en attente
		if (timer !== null) clearTimeout(timer);
		timer = null;
		dirty = false;
		refusal = null;
		latex = fieldLatexOf(object, atelier.functionNames, shownLetter);
		updateSmartFence();
		// ⚠️ `MathField` ne recopie pas une valeur VIDE (`if (value)`) ; on ne
		// touche pas à ce composant partagé avec les réponses aux questions
		if (latex === '' && element) element.value = '';
	});

	onMount(() => {
		// L'espace tapée dans une VALEUR fait la grandeur (lot C des grandeurs :
		// « 5 m » est 5 mètres, « 5m » le produit) : MathLive l'ignore sinon
		// Une FONCTION aussi : l'espace se voit, comme dans la console (David, 2026-11-28) ;
		// la définition rangée n'en garde rien (`flush`)
		if ((object.kind === 'value' || object.kind === 'function') && element) {
			Object.assign(element, { mathModeSpace: '\\,' });
		}
		// Pas de menu ☰ (ni au clic droit) : mode texte ou LaTeX, couleur, style,
		// matrice donnent des définitions que l'atelier ne lit pas (David, 2026-10-15)
		if (element) element.menuItems = [];
		updateSmartFence();
		// Le clavier virtuel de MathLive ne passe pas par `keydown` : `beforeinput`
		// et `input` aussi (non mesuré au clavier virtuel, revue du lot 1)
		const stops = element
			? (['keydown', 'beforeinput', 'input'] as const).map((type) =>
					on(element!, type, updateSmartFence, { capture: true })
				)
			: [];
		if (element) {
			// Il sort de l'exposant après UN chiffre (`x^12` → « x¹2 ») : `leaveFinishedExponent`,
			// AVANT `finishWordOnSpace` (« sur », « pour » ne se lisent qu'au niveau 0)
			element.smartSuperscript = false;
			stops.push(on(element, 'keydown', rewriteCommas, { capture: true }));
			stops.push(on(element, 'keydown', leaveFinishedExponent, { capture: true }));
		}
		// Mode `validate` : Entrée et la sortie du champ rangent (lot 3). Lus sur
		// la touche et sur `blur` plutôt que sur le `change` de MathLive, qui ne
		// part pas toujours (champ vide au départ : mesuré)
		if (element && object.kind === 'function') {
			stops.push(on(element, 'keydown', finishWordOnSpace, { capture: true }));
		}
		if (element && commit === 'validate') {
			stops.push(on(element, 'keydown', handleKeydown, { capture: true }));
			stops.push(on(element, 'focus', () => (focused = true)));
			// Ranger D'ABORD : un refus (`refusal`) doit être posé avant que les lignes
			// ne reviennent ; `finally` : une exception ne laisse pas le champ montré
			stops.push(
				on(element, 'blur', () => {
					try {
						commitNow();
					} finally {
						focused = false;
					}
				})
			);
		}
		const stopWatching = () => stops.forEach((stop) => stop());
		// C9 : une carte neuve est prête à taper
		if (autofocus) element?.focus();
		// ⚠️ Ce qui a été tapé juste avant de fermer la carte n'est pas perdu : lu
		// sur l'élément, comme à Entrée — la valeur liée peut avoir une frappe de retard
		return () => {
			stopWatching();
			commitNow();
		};
	});
</script>

{#if resting}
	<!-- Au repos : un morceau par ligne. Le champ reste monté (caché) : sa frappe, ses
	     écouteurs et la sortie qui range ne changent pas -->
	<button
		type="button"
		class="lignes"
		aria-label={`Modifier la définition de ${object.name} : ${resting.spoken}`}
		onclick={startEditing}
		onfocus={startEditing}
	>
		{#if showPrefix}
			<span class="prefixe" aria-hidden="true">{prefix}</span>
		{/if}
		<!-- `data-latex` : ce que lisent les vérifications automatisées (`e2e/verifs/`) -->
		<span class="morceaux" aria-hidden="true" data-latex={resting.latex}>
			<!-- eslint-disable-next-line svelte/no-at-html-tags -- LaTeX regénéré par toLatex, voir `resting` -->
			{@html resting.markup}
		</span>
	</button>
{/if}
<div class="champ" class:cache={resting !== null}>
	{#if showPrefix}
		<span class="prefixe" aria-hidden="true">{prefix}</span>
	{/if}
	<MathField
		bind:value={latex}
		bind:element
		oninput={handleInput}
		aria-label={`Définition de ${object.name}`}
		aria-invalid={refusal !== null}
		aria-describedby={refusal !== null ? `${uid}-refus` : undefined}
		virtual-keyboard-mode="manual"
		class="saisie"
	/>
</div>
{#if refusal}
	<p class="refus" id="{uid}-refus" role="alert">{refusal}</p>
{/if}

<style>
	/* Le bouton ☰ : MathLive le laisse affiché même quand son menu est vide */
	.champ :global(math-field::part(menu-toggle)) {
		display: none;
	}
	.refus {
		margin: 0.25rem 0 0;
		font-size: 0.875rem;
		color: var(--color-destructive);
	}
	/* Dans une carte, le champ et le refus sont côte à côte (`.membre`, flex) : le refus
	   passe SOUS le champ, sur toute la largeur, sinon il déborde de la carte et se coupe.
	   `contain` : sa longueur ne compte pas dans la largeur du champ */
	:global(.membre:has(> .refus)) {
		flex-wrap: wrap;
	}
	:global(.membre) > .refus {
		flex: 1 0 100%;
		order: 1;
		contain: inline-size;
	}
	.champ.cache {
		display: none;
	}
	.lignes {
		display: flex;
		align-items: center;
		gap: 0.375rem;
		max-width: 100%;
		/* Une ligne trop longue pour l'écran défile dans la carte, sans en déborder */
		overflow-x: auto;
		padding: 0.125rem 0.375rem;
		border: 1px solid transparent;
		border-radius: 0.375rem;
		font-size: 1rem;
		text-align: left;
		cursor: text;
	}
	.lignes:hover {
		border-color: var(--color-border);
	}
	.champ {
		display: flex;
		align-items: center;
		gap: 0.375rem;
	}
	.prefixe {
		font-family: var(--font-serif, serif);
		font-style: italic;
		white-space: nowrap;
	}
	.champ :global(.saisie:focus-within) {
		outline: 2px solid var(--color-ring, currentColor);
		outline-offset: 1px;
	}
	.champ :global(.saisie) {
		flex: 1;
		min-width: 0;
		font-size: 1rem;
		border: 1px solid var(--color-border);
		border-radius: 0.375rem;
		padding: 0.125rem 0.375rem;
		background: var(--color-background);
	}
</style>
