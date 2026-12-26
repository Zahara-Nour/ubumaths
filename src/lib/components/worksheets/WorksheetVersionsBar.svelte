<!--
	Versions d'une fiche dans sa page d'édition (ADR 0050, PR 1b)
	==============================================================
	Une seule version : ni menu ni numéro (A8), seulement « Nouvelle version ».
	À partir de deux : menu des versions (numéro, état, note, affectations), « Nouvelle version »
	(recopie de la dernière, refusée tant qu'elle est en préparation, Q10), « Marquer prête » /
	« Repasser en préparation » (refusé si une affectation l'utilise, Q11), note, suppression
	(refusée si une affectation l'utilise, si c'est la seule, ou si un élève a signalé une erreur
	sur un de ses exercices), « Dupliquer cette version » (fiche neuve à partir d'elle, Q15).
	Bandeau : qui voit la version affichée.

	Changer de version = changer `?version=` dans l'adresse : la page recharge son contenu.
-->
<script lang="ts">
	import { goto, refreshAll } from '$app/navigation';
	import MySelect from '#lib/components/MySelect.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { VERSION_PARAM, latestOf } from '#lib/exercises/edited-version.ts';
	import {
		History,
		Plus,
		Pencil,
		Trash2,
		Loader2,
		Info,
		CircleCheck,
		Undo2,
		Copy
	} from '@lucide/svelte';

	// ============================================================================
	// TYPES
	// ============================================================================

	interface VersionAssignment {
		id: string;
		status: string;
		created_at: string;
		label: string;
	}

	interface Version {
		id: string;
		number: number;
		note: string | null;
		status: 'preparing' | 'ready';
		created_at: string;
		assignments: VersionAssignment[];
		reports: number;
	}

	interface Props {
		worksheetId: string;
		/** État de rédaction de la fiche : une version prête ne se modifie que dans un brouillon */
		worksheetStatus: string;
		versions: Version[];
		editedVersionId: string;
	}

	// ============================================================================
	// CONSTANTES
	// ============================================================================

	const NOTE_MAX = 500;

	// ============================================================================
	// VARIABLES
	// ============================================================================

	let { worksheetId, worksheetStatus, versions, editedVersionId }: Props = $props();

	let edited = $derived(versions.find((v) => v.id === editedVersionId) ?? null);
	let latest = $derived(latestOf(versions));
	// Une seule version, prête : le bouton seul. En préparation, il faut pouvoir la marquer prête.
	let single = $derived(versions.length < 2 && latest?.status !== 'preparing');
	let otherPreparing = $derived(
		versions.some((v) => v.id !== editedVersionId && v.status === 'preparing')
	);
	let latestPreparing = $derived(latest?.status === 'preparing');
	let usedByAssignments = $derived((edited?.assignments.length ?? 0) > 0);

	let items = $derived(
		[...versions]
			.sort((a, b) => b.number - a.number)
			.map((v) => ({ value: String(v.number), label: versionLabel(v) }))
	);

	let deleteBlockedReason = $derived.by(() => {
		if (!edited) return 'Aucune version affichée';
		if (versions.length < 2) return 'C’est la seule version';
		if (usedByAssignments) return 'Une affectation utilise cette version';
		if (edited.reports > 0) return 'Des élèves ont signalé une erreur sur cette version';
		return null;
	});

	let newDialogOpen = $state(false);
	let noteDialogOpen = $state(false);
	let deleteDialogOpen = $state(false);
	let noteDraft = $state('');
	let busy = $state(false);

	// ============================================================================
	// FONCTIONS
	// ============================================================================

	function versionLabel(v: Version): string {
		const parts = [`v${v.number}`];
		parts.push(v.status === 'preparing' ? 'en préparation' : 'prête');
		if (v.note) parts.push(v.note);
		const n = v.assignments.length;
		if (n > 0) parts.push(n === 1 ? '1 affectation' : `${n} affectations`);
		return parts.join(' · ');
	}

	/** « Version 2, créée le 3 décembre 2026, en préparation » */
	function versionSummary(v: Version): string {
		const state = v.status === 'preparing' ? 'en préparation' : 'prête';
		return `Version ${v.number}, créée le ${formatDate(v.created_at)}, ${state}`;
	}

	function formatDate(iso: string): string {
		return new Date(iso).toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'long',
			year: 'numeric'
		});
	}

	/** Ouvre une version : l'adresse change, la page recharge son contenu */
	async function openVersion(number: string) {
		// L'adresse réelle : elle porte aussi les filtres du sélecteur d'exercices
		const url = new URL(window.location.href);
		url.searchParams.set(VERSION_PARAM, number);
		await goto(url, { refreshAll: true });
	}

	async function errorMessage(response: Response, fallback: string): Promise<string> {
		const body = (await response.json().catch(() => null)) as { message?: string } | null;
		return body?.message ?? fallback;
	}

	function openNewDialog() {
		noteDraft = '';
		newDialogOpen = true;
	}

	function openNoteDialog() {
		noteDraft = edited?.note ?? '';
		noteDialogOpen = true;
	}

	/** Q15 : une fiche neuve en v1, à partir de la version affichée (A9) ; ouverte aussitôt */
	async function duplicateVersion() {
		if (!edited) return;
		busy = true;
		try {
			const response = await fetch(
				`/api/worksheets/${worksheetId}/duplicate?version=${encodeURIComponent(edited.id)}`,
				{ method: 'POST' }
			);
			if (!response.ok) {
				toaster.error(await errorMessage(response, 'Impossible de dupliquer cette version'));
				return;
			}
			const { worksheet } = (await response.json()) as { worksheet: { id: string } };
			toaster.success(`Fiche dupliquée à partir de la v${edited.number}`);
			await goto(`/dashboard/teacher/contenu/worksheets/${worksheet.id}`);
		} catch {
			toaster.error('Erreur réseau');
		} finally {
			busy = false;
		}
	}

	async function createVersion() {
		busy = true;
		try {
			const response = await fetch(`/api/worksheets/${worksheetId}/versions`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ note: noteDraft })
			});
			if (!response.ok) {
				toaster.error(await errorMessage(response, 'Impossible de créer la nouvelle version'));
				return;
			}
			const { version } = (await response.json()) as { version: { number: number } };
			newDialogOpen = false;
			toaster.success(`Version ${version.number} créée, en préparation`);
			await openVersion(String(version.number));
		} catch {
			toaster.error('Erreur réseau');
		} finally {
			busy = false;
		}
	}

	async function patchVersion(
		body: { note?: string; status?: 'preparing' | 'ready' },
		success: string,
		fallback: string
	): Promise<boolean> {
		if (!edited) return false;
		busy = true;
		try {
			const response = await fetch(`/api/worksheets/${worksheetId}/versions/${edited.id}`, {
				method: 'PATCH',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(body)
			});
			if (!response.ok) {
				toaster.error(await errorMessage(response, fallback));
				return false;
			}
			toaster.success(success);
			await refreshAll();
			return true;
		} catch {
			toaster.error('Erreur réseau');
			return false;
		} finally {
			busy = false;
		}
	}

	async function saveNote() {
		if (
			await patchVersion({ note: noteDraft }, 'Note enregistrée', 'Impossible de modifier la note')
		) {
			noteDialogOpen = false;
		}
	}

	async function toggleReady() {
		if (!edited) return;
		if (edited.status === 'preparing') {
			await patchVersion(
				{ status: 'ready' },
				`Version ${edited.number} prête`,
				'Impossible de marquer la version prête'
			);
		} else {
			await patchVersion(
				{ status: 'preparing' },
				`Version ${edited.number} repassée en préparation`,
				'Impossible de repasser la version en préparation'
			);
		}
	}

	async function deleteVersion() {
		if (!edited) return;
		busy = true;
		try {
			const response = await fetch(`/api/worksheets/${worksheetId}/versions/${edited.id}`, {
				method: 'DELETE'
			});
			if (!response.ok) {
				toaster.error(await errorMessage(response, 'Impossible de supprimer la version'));
				return;
			}
			deleteDialogOpen = false;
			toaster.success(`Version ${edited.number} supprimée`);
			// Sans `?version` : la dernière restante
			// L'adresse réelle : elle porte aussi les filtres du sélecteur d'exercices
			const url = new URL(window.location.href);
			url.searchParams.delete(VERSION_PARAM);
			await goto(url, { refreshAll: true });
		} catch {
			toaster.error('Erreur réseau');
		} finally {
			busy = false;
		}
	}
</script>

{#if single}
	<!-- Une seule version : ni menu ni numéro (A8) -->
	<div class="mb-4 flex flex-wrap items-center justify-end gap-2">
		<Button
			variant="outline"
			size="sm"
			onclick={openNewDialog}
			title="Retoucher la fiche pour une autre classe sans changer ce que voient les élèves qui l’ont déjà"
		>
			<History class="mr-1 h-4 w-4" />
			Nouvelle version
		</Button>
	</div>
{:else}
	<section
		class="mb-6 space-y-3 rounded-lg border border-border bg-card p-4"
		aria-label="Versions de la fiche"
	>
		<div class="flex flex-wrap items-center gap-2">
			<!-- Petit écran : le menu prend sa ligne, les boutons passent dessous -->
			<div class="flex min-w-0 basis-full items-center gap-2 sm:max-w-md sm:flex-1 sm:basis-0">
				<History class="h-5 w-5 shrink-0 text-primary" aria-hidden="true" />
				<MySelect
					type="single"
					value={edited ? String(edited.number) : undefined}
					{items}
					onValueChange={openVersion}
					triggerAriaLabel="Version affichée"
					class="w-full"
				/>
			</div>
			<Button
				variant="outline"
				size="sm"
				onclick={openNewDialog}
				disabled={latestPreparing}
				title={latestPreparing
					? `La v${latest?.number} est encore en préparation`
					: 'Recopier la dernière version pour la retoucher'}
			>
				<Plus class="mr-1 h-4 w-4" />
				Nouvelle version
			</Button>
			{#if edited}
				<Button
					variant="ghost"
					size="sm"
					onclick={toggleReady}
					disabled={busy || (edited.status === 'ready' && (usedByAssignments || otherPreparing))}
					title={edited.status === 'preparing'
						? 'Rendre cette version affectable'
						: usedByAssignments
							? 'Une affectation utilise cette version'
							: otherPreparing
								? 'Une autre version est déjà en préparation'
								: 'La remettre en préparation'}
				>
					{#if edited.status === 'preparing'}
						<CircleCheck class="mr-1 h-4 w-4" />
						Marquer prête
					{:else}
						<Undo2 class="mr-1 h-4 w-4" />
						En préparation
					{/if}
				</Button>
			{/if}
			<Button variant="ghost" size="sm" onclick={openNoteDialog} disabled={!edited}>
				<Pencil class="mr-1 h-4 w-4" />
				Note
			</Button>
			<Button
				variant="ghost"
				size="sm"
				onclick={duplicateVersion}
				disabled={busy || !edited}
				title="Une fiche neuve, à partir de cette version"
			>
				<Copy class="mr-1 h-4 w-4" />
				Dupliquer cette version
			</Button>
			<Button
				variant="ghost"
				size="sm"
				onclick={() => (deleteDialogOpen = true)}
				disabled={deleteBlockedReason !== null}
				title={deleteBlockedReason ?? 'Supprimer cette version'}
			>
				<Trash2 class="mr-1 h-4 w-4" />
				Supprimer
			</Button>
		</div>

		{#if edited}
			<p class="text-sm text-muted-foreground">
				{versionSummary(edited)}{#if edited.note}&nbsp;·&nbsp;<span class="text-foreground"
						>{edited.note}</span
					>{/if}
			</p>

			{#if edited.status === 'preparing'}
				<p class="flex gap-2 rounded-md bg-muted p-3 text-sm" role="note">
					<Info class="mt-0.5 h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
					<span>
						En préparation : aucune classe ne la voit. Une nouvelle affectation prend la dernière
						version prête ; marque celle-ci prête quand tu as fini.
					</span>
				</p>
			{:else if usedByAssignments}
				<p class="flex gap-2 rounded-md bg-muted p-3 text-sm" role="note">
					<Info class="mt-0.5 h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
					<span>
						Utilisée par :
						{#each edited.assignments as a, i (a.id)}{i > 0 ? ' ; ' : ''}<span class="font-medium"
								>{a.label}</span
							>&nbsp;(affectation du {formatDate(a.created_at)}){/each}.
						{worksheetStatus === 'draft'
							? 'Tes modifications se verront chez ces élèves.'
							: 'Pour la retoucher sans changer ce qu’ils voient, crée une nouvelle version.'}
					</span>
				</p>
			{/if}
		{/if}
	</section>
{/if}

<Dialog.Root bind:open={newDialogOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Nouvelle version</Dialog.Title>
			<Dialog.Description>
				Recopie de la dernière version{latest && !single ? ` (v${latest.number})` : ''} : sections, exercices,
				points, consignes. Tu modifies la copie, en préparation ; les élèves qui ont déjà la fiche gardent
				leur version.
			</Dialog.Description>
		</Dialog.Header>
		<label class="space-y-1 text-sm">
			<span class="font-medium">Note (facultative)</span>
			<Textarea
				bind:value={noteDraft}
				maxlength={NOTE_MAX}
				rows={3}
				placeholder="Exercice 4 retiré après la 2de 3"
			/>
		</label>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (newDialogOpen = false)} disabled={busy}>
				Annuler
			</Button>
			<Button onclick={createVersion} disabled={busy}>
				{#if busy}<Loader2 class="mr-1 h-4 w-4 animate-spin" />{/if}
				Créer la version
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

<Dialog.Root bind:open={noteDialogOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Note de la version {edited?.number ?? ''}</Dialog.Title>
			<Dialog.Description
				>Vide : la version n’a pas de note. Les élèves ne la voient jamais.</Dialog.Description
			>
		</Dialog.Header>
		<Textarea bind:value={noteDraft} maxlength={NOTE_MAX} rows={3} aria-label="Note" />
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (noteDialogOpen = false)} disabled={busy}>
				Annuler
			</Button>
			<Button onclick={saveNote} disabled={busy}>
				{#if busy}<Loader2 class="mr-1 h-4 w-4 animate-spin" />{/if}
				Enregistrer
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

<Dialog.Root bind:open={deleteDialogOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Supprimer la version {edited?.number ?? ''} ?</Dialog.Title>
			<Dialog.Description>
				Ses sections et ses exercices seront perdus. Aucune affectation ne l’utilise.
			</Dialog.Description>
		</Dialog.Header>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (deleteDialogOpen = false)} disabled={busy}>
				Annuler
			</Button>
			<Button variant="destructive" onclick={deleteVersion} disabled={busy}>
				{#if busy}<Loader2 class="mr-1 h-4 w-4 animate-spin" />{/if}
				Supprimer
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
