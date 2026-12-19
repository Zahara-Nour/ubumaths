<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { goto, replaceState } from '$app/navigation';
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import {
		ShoppingCart,
		Trash2,
		ArrowLeft,
		FileDown,
		Rocket,
		Save,
		Share2,
		AlertCircle
	} from '@lucide/svelte';
	import IconActionButton from '#lib/components/IconActionButton.svelte';
	import { questionCart } from '#lib/stores/questionCart.svelte.ts';
	import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
	import { enterBrowserFullscreen } from '#lib/utils/browser-fullscreen.ts';
	import CartQuestionCard from '#lib/components/CartQuestionCard.svelte';
	import TestModeDialog from '#lib/components/test/TestModeDialog.svelte';
	import GrandPrixLaunchDialog from '#lib/components/grand-prix/GrandPrixLaunchDialog.svelte';
	import CzarLaunchDialog from '#lib/components/czar/CzarLaunchDialog.svelte';
	import { isCourseCard } from '#lib/questions/course-card.ts';
	import SaveSeriesDialog from '#lib/components/series/SaveSeriesDialog.svelte';
	import SeriesLinkShare from '#lib/components/series/SeriesLinkShare.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		MAX_SERIES_QUESTIONS,
		SERIES_LINK_PARAM,
		deleteSeriesLink,
		encodeSeriesParam,
		hasSeriesLink,
		parseSeriesLink,
		type SeriesItem
	} from '#lib/validation/series.ts';
	import { templatePreview } from '#lib/questions/catalogue.ts';
	import {
		allowedVariations,
		distinctLimit,
		variationExample
	} from '#lib/questions/series-draw.ts';
	import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
	import { fetchDurationSignals } from '#lib/utils/duration-signals.ts';
	import {
		observedSuggestion,
		tooShortAt,
		type DurationSignalsResponse
	} from '#lib/types/duration-signals.ts';
	import type { TestMode } from '#lib/types/test.ts';
	import type { QuestionTemplate } from '#lib/questions/types.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	// Prof et admin enregistrent le panier comme série (C18)
	let isTeacher = $derived(data.userRole === 'teacher' || data.userRole === 'admin');

	// Modèles : cache de l'onglet, lu une fois (le serveur ne les envoie plus)
	onMount(() => {
		void questionTemplatesCache.fetchTemplates();
	});

	// Reactive cart state
	let cartItems = $derived(questionCart.allItems);
	/** Lignes qui comptent (au moins une répétition) : test, lien, enregistrement */
	let activeItems = $derived(questionCart.activeItems);
	let isEmpty = $derived(cartItems.length === 0);
	let totalInstances = $derived(questionCart.totalInstances);
	/** Lignes à 0 répétition : gardées, mises de côté */
	let ignoredCount = $derived(cartItems.length - activeItems.length);
	/** Résumé de la barre d'actions : « 10 questions · 2 modèles · 1 à 0 » */
	let summary = $derived(
		[
			`${totalInstances} question${totalInstances > 1 ? 's' : ''}`,
			`${activeItems.length} modèle${activeItems.length > 1 ? 's' : ''}`,
			...(ignoredCount > 0 ? [`${ignoredCount} à 0`] : [])
		].join(' · ')
	);
	/** Raison commune des actions indisponibles quand toutes les lignes sont à 0 */
	let noQuestionReason = $derived(
		activeItems.length === 0 ? 'Toutes les questions sont à 0 répétition' : null
	);
	/**
	 * Grand Prix et bataille contre le Czar : les cartes de cours en sont retirées ; s'il ne reste rien, la carte
	 * est indisponible ; de même au-delà de 500 questions (borne d'une série enregistrée).
	 * Modèle absent du cache : on laisse le serveur trancher.
	 */
	let classGameDisabledReason = $derived.by(() => {
		if (totalInstances > MAX_SERIES_QUESTIONS) {
			return `Trop de questions pour un jeu en classe : ${MAX_SERIES_QUESTIONS} au plus`;
		}
		const onlyCourseCards =
			activeItems.length > 0 &&
			activeItems.every((item) => {
				const template = questionTemplatesCache.templates.find((t) => t.id === item.templateId);
				return template !== undefined && isCourseCard(template);
			});
		return onlyCourseCards ? 'Que des cartes de cours : elles ne se corrigent pas' : null;
	});

	// Durées trop courtes (chantier `durees-trop-courtes`) et durées observées
	// (chantier `durees-ajustees`) chez les élèves du prof
	let durationSignals = $state<DurationSignalsResponse | null>(null);
	let signalTemplateIds = $derived(
		isTeacher ? [...new Set(cartItems.map((i) => i.templateId))].sort().join(',') : ''
	);

	// Relu quand les modèles du panier changent (pas la durée : l'entrée se choisit ici)
	$effect(() => {
		const ids = signalTemplateIds;
		if (!ids) {
			durationSignals = null;
			return;
		}
		// Pas de marque périmée pendant la lecture
		durationSignals = null;
		let cancelled = false;
		void fetchDurationSignals(ids.split(',')).then((signals) => {
			if (!cancelled) durationSignals = signals;
		});
		return () => {
			cancelled = true;
		};
	});

	// Test dialog state
	let testDialogOpen = $state(false);
	/** Fenêtre du Grand Prix (prof seulement, chantier `grand-prix-panier`) */
	let grandPrixOpen = $state(false);
	/** Fenêtre de la bataille contre le Czar (prof seulement, ADR 0056) */
	let czarOpen = $state(false);
	let saveSeriesDialogOpen = $state(false);
	let shareDialogOpen = $state(false);

	// Série reçue par un lien `?modeles=…` alors que le panier n'est pas vide (Q45)
	let incomingSeries = $state<SeriesItem[] | null>(null);
	let incomingDialogOpen = $state(false);
	// Lien de série abîmé : message affiché, panier inchangé
	let linkError = $state<string | null>(null);

	/**
	 * Modèle et aperçu de chaque ligne du panier (graine fixe, calculé une fois
	 * par modèle : changer une quantité ne relance aucun calcul). Modèle absent
	 * de la liste des publiés : retiré (Q7). Variations choisies (idée 2) :
	 * l'aperçu montre un exemple de la première d'entre elles, recalculé quand
	 * le panier change (pas de cache : un tirage court, graine fixe).
	 */
	let cartItemsWithInstances = $derived(
		cartItems.map((item) => {
			const template = questionTemplatesCache.getTemplateById(item.templateId);
			return {
				item,
				template,
				instance: template ? (previewOf(template, item.variations) ?? undefined) : undefined
			};
		})
	);

	/** Aperçu d'une ligne : celui du modèle, ou un exemple de la 1re variation choisie */
	function previewOf(template: QuestionTemplate, variations: readonly number[] | undefined) {
		if (!variations) return templatePreview(template);
		return variationExample(template, allowedVariations(template, variations)[0], generateInstance);
	}

	/** Questions différentes d'un modèle (variations choisies), quand la quantité les dépasse */
	function distinctMaxOf(
		template: QuestionTemplate | undefined,
		quantity: number,
		variations: readonly number[] | undefined
	) {
		return template ? distinctLimit(template, quantity, generateInstance, variations) : null;
	}

	function handleUpdateVariations(templateId: string, variations: number[] | undefined) {
		questionCart.setVariations(templateId, variations);
	}

	function handleUpdateChoiceVariations(
		templateId: string,
		choiceVariations: number[] | undefined
	) {
		questionCart.setChoiceVariations(templateId, choiceVariations);
	}

	function handleUpdateQuantity(templateId: string, quantity: number) {
		questionCart.updateQuantity(templateId, quantity);
	}

	function handleIncrementQuantity(templateId: string) {
		questionCart.incrementQuantity(templateId);
	}

	/** Une question de moins ; à 0 la ligne reste (la corbeille la retire) */
	function handleDecrementQuantity(templateId: string) {
		questionCart.decrementQuantity(templateId);
	}

	function handleUpdateDelay(templateId: string, delay: number) {
		questionCart.updateDelay(templateId, delay);
	}

	function handleRemove(templateId: string) {
		questionCart.removeFromCart(templateId);
	}

	/**
	 * Clear entire cart with confirmation
	 */
	function handleClearCart() {
		if (confirm('Vider ta série ? Cette action est irréversible.')) {
			questionCart.clearCart();
		}
	}

	/**
	 * Go back to question selection
	 */
	function handleBackToSelection() {
		goto('/automaths/catalogue').then(() => {});
	}

	/**
	 * Open test mode dialog
	 */
	function handleStartTest() {
		testDialogOpen = true;
	}

	function handleGrandPrix() {
		testDialogOpen = false;
		grandPrixOpen = true;
	}

	function handleCzar() {
		testDialogOpen = false;
		czarOpen = true;
	}

	/**
	 * Handle test mode selection and navigate to test page
	 */
	function handleTestModeSelect(mode: TestMode, timeLimit?: number) {
		const params = new URLSearchParams({
			mode,
			[SERIES_LINK_PARAM]: encodeSeriesParam(activeItems)
		});

		// Add time limit for course mode
		if (timeLimit !== undefined) {
			params.set('time', String(timeLimit));
		}

		// Plein écran du navigateur : seulement dans ce clic (geste exigé) ; « En classe »
		// a le sien (diaporama, réglage « Plein écran au lancement »)
		if (mode !== 'display') enterBrowserFullscreen();

		// Navigate to test page
		goto(`/automaths/test?${params.toString()}`).then(() => {});
	}

	/**
	 * Placeholder actions (to be implemented)
	 */
	function handleExportPDF() {
		alert(
			'Export PDF - Fonctionnalité à venir !\n\nCette fonction générera un document PDF avec toutes les questions sélectionnées pour impression.'
		);
	}

	function handleOpenSaveSeries() {
		saveSeriesDialogOpen = true;
	}

	function handleSeriesSaved() {
		goto('/dashboard/teacher/series').then(() => {});
	}

	/**
	 * Retire la composition de l'URL : un rechargement ne redemande rien (Q45)
	 */
	function clearSeriesParam() {
		const url = new URL(page.url.href);
		deleteSeriesLink(url.searchParams);
		replaceState(`${url.pathname}${url.search}${url.hash}`, page.state);
	}

	/** Remplacer / Ajouter / Annuler : le choix fait, l'URL est nettoyée */
	function resolveIncomingSeries(choice: 'replace' | 'add' | 'cancel') {
		if (incomingSeries && choice === 'replace') {
			questionCart.replaceWith(incomingSeries);
			toaster.success('Série chargée dans « Ma série »');
		} else if (incomingSeries && choice === 'add') {
			questionCart.mergeItems(incomingSeries);
			toaster.success('Questions ajoutées à ta série');
		}
		incomingSeries = null;
		incomingDialogOpen = false;
		clearSeriesParam();
	}

	/** Fermer la fenêtre (Échap, clic dehors) vaut Annuler */
	function handleIncomingOpenChange(open: boolean) {
		if (!open && incomingSeries) resolveIncomingSeries('cancel');
	}

	/**
	 * Lien de série `/automaths/panier?modeles=…` (Q45) : panier vide → la
	 * série y est mise ; sinon on demande. Lien abîmé, ou ancien lien
	 * `?categories=…` (plus relu) → message, panier intact.
	 */
	onMount(async () => {
		if (!hasSeriesLink(page.url.searchParams)) return;

		// Au premier affichage, le routeur de SvelteKit n'est pas forcément prêt
		// (`replaceState` lève alors en dev) : on nettoie l'URL juste après
		const clearSoon = () => setTimeout(clearSeriesParam, 0);

		const parsed = parseSeriesLink(page.url.searchParams);
		if (!parsed.success) {
			linkError = parsed.error;
			clearSoon();
			return;
		}
		if (questionCart.totalItems === 0) {
			questionCart.replaceWith(parsed.lines);
			toaster.success('Série chargée dans « Ma série »');
			clearSoon();
			return;
		}
		incomingSeries = parsed.lines;
		incomingDialogOpen = true;
	});
</script>

<svelte:head>
	<title>Ma série - Automaths | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-6xl px-4 py-8">
	<!-- Header -->
	<div class="mb-8 flex items-center justify-between">
		<div>
			<BackLink href="/automaths/catalogue" label="Retour au catalogue" />
			<div>
				<h1 class="flex items-center gap-3 text-3xl font-bold tracking-tight">
					<ShoppingCart class="h-8 w-8" />
					Ma série
				</h1>
			</div>
		</div>
	</div>

	{#if linkError}
		<div
			role="alert"
			class="mb-6 flex items-start gap-3 rounded-lg border border-destructive/50 bg-destructive/10 p-4 text-sm"
		>
			<AlertCircle class="mt-0.5 h-4 w-4 shrink-0 text-destructive" />
			<p>{linkError} Ta série n'a pas été modifiée.</p>
		</div>
	{/if}

	{#if isEmpty}
		<!-- Empty state -->
		<Card.Root class="border-dashed">
			<Card.Content class="flex min-h-96 items-center justify-center p-12">
				<div class="text-center">
					<ShoppingCart class="mx-auto mb-4 h-16 w-16 text-muted-foreground/50" />
					<h2 class="text-xl font-semibold text-muted-foreground">Ta série est vide</h2>
					<p class="mt-2 text-sm text-muted-foreground">
						Ajoute des questions depuis la page Automaths pour commencer.
					</p>
					<Button onclick={handleBackToSelection} class="mt-6">
						<ArrowLeft class="mr-2 h-4 w-4" />
						Parcourir les questions
					</Button>
				</div>
			</Card.Content>
		</Card.Root>
	{:else}
		<!-- Cart content -->
		<div class="space-y-6">
			<!-- Barre d'actions (David, 2026-12-09) : icônes seules, nom et description en
			     infobulle ; « Commencer » seul en couleur d'accent. Le partage ouvre une
			     fenêtre. Enregistrer, partager et commencer attendent les modèles (un
			     ancien panier attend encore les siens : ils seraient oubliés). -->
			<div
				class="flex flex-wrap items-center justify-between gap-3 rounded-xl border bg-card px-4 py-2"
				role="toolbar"
				aria-label="Actions de ma série"
			>
				<p class="text-sm text-muted-foreground" data-resume-serie>
					{summary}
				</p>
				<div class="flex items-center gap-1">
					{#if questionTemplatesCache.isLoaded}
						{#if isTeacher}
							<IconActionButton
								label="Enregistrer comme série"
								description="Pour en faire un contrôle pour vos {lore.entities.class}s"
								icon={Save}
								onclick={handleOpenSaveSeries}
								disabledReason={noQuestionReason}
							/>
						{/if}
						<IconActionButton
							label="Export PDF"
							description="Imprimer les questions"
							icon={FileDown}
							onclick={handleExportPDF}
							disabledReason={noQuestionReason}
						/>
						<IconActionButton
							label="Partager"
							description="Lien ou QR code de la série"
							icon={Share2}
							onclick={() => (shareDialogOpen = true)}
							disabledReason={noQuestionReason}
						/>
					{/if}
					<IconActionButton
						label="Vider ma série"
						description="Retirer toutes les questions"
						icon={Trash2}
						onclick={handleClearCart}
					/>
					{#if questionTemplatesCache.isLoaded}
						<span class="mx-1 h-6 w-px bg-border" aria-hidden="true"></span>
						<IconActionButton
							label="Commencer"
							description="Révision ou quiz"
							icon={Rocket}
							variant="default"
							onclick={handleStartTest}
							disabledReason={noQuestionReason}
						/>
					{/if}
				</div>
			</div>

			<!-- Questions grid -->
			{#if !questionTemplatesCache.isLoaded}
				<p class="text-muted-foreground" role={questionTemplatesCache.error ? 'alert' : undefined}>
					{questionTemplatesCache.error
						? 'Impossible de charger les aperçus : vérifie ta connexion, puis recharge la page.'
						: 'Chargement des aperçus…'}
				</p>
			{:else}
				<div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
					{#each cartItemsWithInstances as { item, template, instance } (item.templateId)}
						<CartQuestionCard
							{item}
							{template}
							{instance}
							onIncrementQuantity={handleIncrementQuantity}
							onDecrementQuantity={handleDecrementQuantity}
							onUpdateQuantity={handleUpdateQuantity}
							onUpdateDelay={handleUpdateDelay}
							distinctMax={distinctMaxOf(template, item.quantity, item.variations)}
							onUpdateVariations={isTeacher ? handleUpdateVariations : undefined}
							onUpdateChoiceVariations={isTeacher ? handleUpdateChoiceVariations : undefined}
							onRemove={handleRemove}
							tooShort={tooShortAt(durationSignals?.signals, item.templateId, item.delay)}
							observedDelay={observedSuggestion(
								durationSignals?.observed,
								item.templateId,
								item.delay
							)}
						/>
					{/each}
				</div>
			{/if}
		</div>
	{/if}
</div>

<!-- Lien de série reçu alors que le panier n'est pas vide (Q45) -->
<Dialog.Root bind:open={incomingDialogOpen} onOpenChange={handleIncomingOpenChange}>
	<Dialog.Content class="max-w-md">
		<Dialog.Header>
			<Dialog.Title>Remplacer ta série par celle du lien ?</Dialog.Title>
			<Dialog.Description>
				{#if incomingSeries}
					Ce lien contient {incomingSeries.length} modèle{incomingSeries.length > 1 ? 's' : ''}
					de questions. Tu peux aussi les ajouter à ta série actuelle.
				{/if}
			</Dialog.Description>
		</Dialog.Header>
		<Dialog.Footer class="gap-2">
			<Button variant="ghost" onclick={() => resolveIncomingSeries('cancel')}>Annuler</Button>
			<Button variant="outline" onclick={() => resolveIncomingSeries('add')}>Ajouter</Button>
			<Button onclick={() => resolveIncomingSeries('replace')}>Remplacer</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

<!-- Partage : lien (avec ou sans forme) et QR code -->
<Dialog.Root bind:open={shareDialogOpen}>
	<Dialog.Content class="max-w-2xl">
		<Dialog.Header>
			<Dialog.Title>Partager cette série</Dialog.Title>
			<Dialog.Description>
				Sans forme, le lien met la série dans « Ma série » de qui l'ouvre ; avec une forme, il la
				lance directement.
			</Dialog.Description>
		</Dialog.Header>
		<SeriesLinkShare items={activeItems} canMakeQr={isTeacher} />
	</Dialog.Content>
</Dialog.Root>

<!-- Test Mode Dialog -->
<TestModeDialog
	bind:open={testDialogOpen}
	onSelect={handleTestModeSelect}
	onGrandPrix={data.grandPrixClasses ? handleGrandPrix : undefined}
	onCzar={data.grandPrixClasses ? handleCzar : undefined}
	{classGameDisabledReason}
/>

{#if data.grandPrixClasses}
	<GrandPrixLaunchDialog
		bind:open={grandPrixOpen}
		source={{ kind: 'cart', items: activeItems }}
		classes={data.grandPrixClasses}
	/>
	<CzarLaunchDialog
		bind:open={czarOpen}
		source={{ kind: 'cart', items: activeItems }}
		classes={data.grandPrixClasses}
	/>
{/if}

{#if isTeacher}
	<SaveSeriesDialog
		bind:open={saveSeriesDialogOpen}
		items={activeItems}
		nodes={data.nodes}
		placementNames={data.placementNames}
		onSaved={handleSeriesSaved}
	/>
{/if}
