<!--
	ReportProblemPanel
	==================
	Signaler un problème en deux gestes (chantier `un-souci`, phase 0 validée par David le
	2026-12-23) : une phrase facultative, trois choix, et chaque choix envoie aussitôt. Le
	reste part tout seul : page, version du site, navigateur, écran, dernières actions ; les
	erreurs sont jointes par le serveur, pour l'admin seul.

	En haut de l'écran : en bas, le clavier du téléphone cacherait les choix. Un envoi raté
	laisse le panneau ouvert et la phrase intacte.

	L'image de la page est cochée d'avance et se retire d'un geste. ⚠️ Elle ne part que si elle a été
	montrée : pas encore prête à l'appui, le signalement part sans elle. Elle est envoyée APRÈS le
	signalement, qui ne dépend donc jamais d'elle.
-->

<script lang="ts">
	import { refreshAll } from '$app/navigation';
	import { page } from '$app/state';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		BUG_REPORT_CHOICES,
		type BugReportCategory,
		type CreateBugReportRequest
	} from '#lib/types/bug-reports.ts';
	import { getFreezeDetectionContext } from '#lib/utils/freezeDetection.ts';
	import { getRawVersion } from '#lib/utils/version.ts';
	import { problemReport } from './problem-report.svelte.ts';
	import { reportPageTitle } from './report-page-title.ts';

	// Constantes
	const MAX_NOTE = 5000;

	// Variables
	let note = $state('');
	let sending = $state(false);
	let failure = $state<string | null>(null);
	let content = $state<HTMLElement | null>(null);
	let withImage = $state(true);
	/** L'image montrée, et son adresse d'affichage */
	let preview = $state.raw<{ blob: Blob; url: string } | null>(null);

	/** Ce qui part de l'exercice affiché, dit à l'élève */
	const workSent = $derived.by(() => {
		const { work } = problemReport;
		if (work.length === 0) return '';
		const answer = work.some((w) => w.answer);
		if (work.some((w) => w.correction))
			return answer ? 'l’exercice, ta réponse et sa correction,' : 'l’exercice et sa correction,';
		return answer ? 'l’exercice et ta réponse en cours,' : 'l’exercice,';
	});

	// Aperçu de l'image, dès qu'elle est prête ; cochée de nouveau à chaque ouverture
	$effect(() => {
		const image = problemReport.image;
		let url: string | null = null;
		let gone = false;
		withImage = true;
		void image?.then((blob) => {
			if (gone || !blob) return;
			url = URL.createObjectURL(blob);
			preview = { blob, url };
		});
		return () => {
			gone = true;
			if (url) URL.revokeObjectURL(url);
			preview = null;
		};
	});

	// Functions

	/** Jamais d'erreur montrée : le signalement, lui, est arrivé. */
	async function sendImage(reportId: string, blob: Blob) {
		try {
			const body = new FormData();
			body.append('image', new File([blob], 'page.jpg', { type: blob.type }));
			await fetch(`/api/bug-reports/${reportId}/screenshot`, { method: 'POST', body });
		} catch {
			// Connexion coupée entre les deux envois : signalement sans image
		}
	}

	async function createdReportId(response: Response): Promise<string | null> {
		const body: { report?: { id?: string } } | null = await response.json().catch(() => null);
		return body?.report?.id ?? null;
	}

	/** Lu au moment de l'envoi, jamais avant : la page change sans que ce composant soit recréé. */
	function buildReport(category: BugReportCategory): CreateBugReportRequest {
		return {
			category,
			description: note.trim(),
			pageTitle: reportPageTitle(document.title, page.route.id),
			pageUrl: location.href.slice(0, 20_000),
			userAgent: navigator.userAgent.slice(0, 500),
			viewportSize: `${Math.round(window.innerWidth)}x${Math.round(window.innerHeight)}`,
			sessionContext: {
				...getFreezeDetectionContext(),
				capturedAt: new Date().toISOString(),
				appVersion: getRawVersion(),
				work: problemReport.work.length > 0 ? problemReport.work : undefined,
				pageStatus: page.status >= 400 ? page.status : undefined
			}
		};
	}

	function failureMessage(status: number | null): string {
		if (status === null)
			return 'Pas de connexion. Ta phrase est gardée : réessaie dans un instant.';
		if (status === 401) return 'Session expirée : reconnecte-toi, puis réessaie.';
		if (status === 429) return 'Beaucoup de signalements déjà envoyés. Réessaie dans une heure.';
		return 'L’envoi a échoué. Ta phrase est gardée : réessaie.';
	}

	async function send(category: BugReportCategory) {
		if (sending) return;
		sending = true;
		failure = null;
		// Relevée maintenant : le panneau fermé peut être rouvert sur une autre page
		const image = withImage ? preview?.blob : undefined;
		try {
			const response = await fetch('/api/bug-reports', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(buildReport(category))
			});
			if (!response.ok) {
				failure = failureMessage(response.status);
				return;
			}
			const reportId = image && (await createdReportId(response));
			if (image && reportId) void sendImage(reportId, image);
			note = '';
			problemReport.open = false;
			toaster.success('Merci, c’est envoyé !');
			// « Mes signalements » : le nouveau apparaît dans la liste
			if (page.url.pathname === '/dashboard/bug-reports') void refreshAll();
		} catch {
			failure = failureMessage(null);
		} finally {
			sending = false;
		}
	}
</script>

<Dialog.Root
	bind:open={problemReport.open}
	onOpenChange={() => {
		// Rouvert plus tard : l'ancien échec ne s'affiche plus (la phrase, elle, reste)
		failure = null;
	}}
>
	<Dialog.Content
		bind:ref={content}
		data-capture="exclude"
		class="top-4 max-h-[calc(100dvh-2rem)] translate-y-0 overflow-y-auto"
		onOpenAutoFocus={(event) => {
			// Pas de focus dans la case : le clavier du téléphone s'ouvrirait tout seul
			event.preventDefault();
			content?.focus();
		}}
	>
		<Dialog.Header>
			<Dialog.Title>Un souci sur cette page ?</Dialog.Title>
			<Dialog.Description>Choisis : c’est envoyé aussitôt.</Dialog.Description>
		</Dialog.Header>

		<div class="space-y-2">
			<Label for="problem-note">Une précision (facultatif)</Label>
			<Textarea
				id="problem-note"
				bind:value={note}
				maxlength={MAX_NOTE}
				rows={2}
				disabled={sending}
			/>
		</div>

		<div class="grid gap-2">
			{#each BUG_REPORT_CHOICES as choice (choice.category)}
				<Button
					variant="outline"
					class="h-12 text-base"
					disabled={sending}
					onclick={() => send(choice.category)}
				>
					{choice.label}
				</Button>
			{/each}
		</div>

		{#if preview}
			<div class="flex items-center gap-3">
				<MyCheckbox
					bind:checked={withImage}
					disabled={sending}
					label="Joindre l’image de la page"
				/>
				{#if withImage}
					<img
						src={preview.url}
						alt="Ce qui sera envoyé : la page telle qu’elle est à l’écran"
						class="max-h-28 max-w-[45%] rounded border border-border"
					/>
				{/if}
			</div>
		{/if}

		<p role="status" class="text-sm text-muted-foreground">
			{#if sending}Envoi…{/if}
		</p>
		{#if failure}
			<p role="alert" class="text-sm font-medium text-destructive">{failure}</p>
		{/if}

		<p class="text-xs text-muted-foreground">
			Partent aussi : ton nom, la page,
			{#if preview && withImage}son image telle que tu la vois,{/if}
			{workSent}
			tes derniers clics, ton navigateur et la taille de ton écran. Jamais tes mots de passe.
		</p>
	</Dialog.Content>
</Dialog.Root>
