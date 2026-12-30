<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Separator } from '#lib/components/ui/separator/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import TypedConfirmDialog from '#lib/components/admin/TypedConfirmDialog.svelte';
	import QuestionBankBackup from '#lib/components/admin/QuestionBankBackup.svelte';
	import {
		Download,
		Upload,
		Database,
		FileArchive,
		FileJson,
		FileCode,
		Loader2,
		AlertCircle,
		CheckCircle2,
		RefreshCw
	} from '@lucide/svelte';
	import { mergeRestoreResults, splitBackup } from '#lib/utils/backup-batches.ts';
	import { buildBankArchive, readBankArchive, type ArchiveImage } from '#lib/utils/bank-archive.ts';
	import {
		fetchBankImages,
		fileTimestamp,
		restoreBankImages,
		type ImageRestoreSummary
	} from '#lib/utils/bank-backup-client.ts';
	import type { BackupStats, RestoreResult } from '#lib/server/validation/backup.ts';

	let { data } = $props();
	// svelte-ignore state_referenced_locally
	const initialData = data;

	// Typed-confirmation keyword for the (destructive) restore; re-enforced
	// server-side via assertTypedConfirmation.
	const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

	// Export state
	let exportingJson = $state(false);
	let exportingSql = $state(false);
	let exportingZip = $state(false);
	/** Avancement de la lecture ou de la remise des images */
	let imageStep = $state<{ label: string; done: number; total: number } | null>(null);

	// Import state
	let importFile = $state<File | null>(null);
	let importing = $state(false);
	let dragOver = $state(false);

	// Restore options
	let conflictStrategy = $state<'skip' | 'replace'>('skip');
	let reassignOrphans = $state(false);

	// Result state
	let restoreResult = $state<RestoreResult | null>(null);
	let imageSummary = $state<ImageRestoreSummary | null>(null);

	// Stats from server
	let stats = $state<BackupStats>(initialData.stats);

	// Items for conflict strategy select
	const conflictItems = [
		{ value: 'skip', label: 'Ignorer les conflits' },
		{ value: 'replace', label: 'Remplacer les existants' }
	];

	// Refresh stats
	async function refreshStats() {
		try {
			const response = await fetch('/api/admin/exercises/backup-stats');
			if (response.ok) {
				stats = await response.json();
				toaster.success('Statistiques mises à jour');
			}
		} catch {
			toaster.error('Erreur lors de la mise à jour');
		}
	}

	// Helper to download a blob as a file
	function downloadBlob(blob: Blob, filename: string) {
		const url = URL.createObjectURL(blob);
		const a = document.createElement('a');
		a.href = url;
		a.download = filename;
		document.body.appendChild(a);
		a.click();
		document.body.removeChild(a);
		URL.revokeObjectURL(url);
	}

	// Export JSON
	async function exportJson() {
		exportingJson = true;
		try {
			const response = await fetch('/api/admin/exercises/backup?format=json');
			if (!response.ok) {
				throw new Error('Impossible d’exporter la sauvegarde');
			}

			// Get filename from Content-Disposition header
			const disposition = response.headers.get('Content-Disposition');
			const filenameMatch = disposition?.match(/filename="(.+)"/);
			const filename = filenameMatch?.[1] ?? 'chiphre-exercises-backup.json';

			// Download file
			const blob = await response.blob();
			downloadBlob(blob, filename);

			toaster.success('Export JSON téléchargé');
		} catch {
			toaster.error("Erreur lors de l'export JSON");
		} finally {
			exportingJson = false;
		}
	}

	// Sauvegarde complète : le JSON des exercices et leurs images, dans une archive
	async function exportZip() {
		exportingZip = true;
		try {
			const response = await fetch('/api/admin/exercises/backup?format=json');
			if (!response.ok) throw new Error('Impossible d’exporter la sauvegarde');
			const backup: { data?: { exercises?: unknown[] } } = await response.json();

			const images = await fetchBankImages('exercises', (done, total) => {
				imageStep = { label: 'Lecture des images', done, total };
			});
			imageStep = { label: 'Assemblage de l’archive', done: 0, total: 0 };
			const blob = await buildBankArchive(
				'exercises',
				backup,
				backup.data?.exercises?.length ?? 0,
				images
			);
			downloadBlob(blob, `chiphre-exercises-backup-${fileTimestamp()}.zip`);
			toaster.success(`Sauvegarde complète téléchargée (${images.length} images)`);
		} catch (err) {
			toaster.error(err instanceof Error && err.message ? err.message : 'Sauvegarde impossible');
		} finally {
			exportingZip = false;
			imageStep = null;
		}
	}

	// Export SQL
	async function exportSql() {
		exportingSql = true;
		try {
			const response = await fetch('/api/admin/exercises/backup?format=sql');
			if (!response.ok) {
				throw new Error('Impossible d’exporter la sauvegarde');
			}

			// Get filename from Content-Disposition header
			const disposition = response.headers.get('Content-Disposition');
			const filenameMatch = disposition?.match(/filename="(.+)"/);
			const filename = filenameMatch?.[1] ?? 'chiphre-exercises-backup.sql';

			// Download file
			const blob = await response.blob();
			downloadBlob(blob, filename);

			toaster.success('Export SQL téléchargé');
		} catch {
			toaster.error("Erreur lors de l'export SQL");
		} finally {
			exportingSql = false;
		}
	}

	// Handle file drop
	function handleDrop(event: DragEvent) {
		event.preventDefault();
		dragOver = false;

		const files = event.dataTransfer?.files;
		if (files && files.length > 0) {
			const file = files[0];
			if (file.name.endsWith('.json') || file.name.endsWith('.zip')) {
				importFile = file;
				restoreResult = null;
				imageSummary = null;
			} else {
				toaster.error('Seuls les fichiers JSON et les archives .zip sont acceptés');
			}
		}
	}

	// Handle file input change
	function handleFileChange(event: Event) {
		const target = event.target as HTMLInputElement;
		const files = target.files;
		if (files && files.length > 0) {
			importFile = files[0];
			restoreResult = null;
			imageSummary = null;
		}
	}

	// Restore from backup. Invoked by the TypedConfirmDialog (callback mode);
	// it echoes the 'RESTAURER' keyword in the body (re-enforced server-side).
	// Throws on hard failure so the dialog stays open + toasts; resolves on a
	// completed restore (the dialog closes + shows the success toast). Partial
	// success (errors per record) still resolves and is surfaced via restoreResult.
	async function restore() {
		if (!importFile) return;

		importing = true;
		restoreResult = null;
		imageSummary = null;

		try {
			// Une archive porte aussi les images ; un fichier JSON, les exercices seuls
			let backup: unknown;
			let images: ArchiveImage[] = [];
			if (importFile.name.endsWith('.zip')) {
				const archive = await readBankArchive(importFile, 'exercises');
				backup = archive.data;
				images = archive.images;
			} else {
				backup = JSON.parse(await importFile.text());
			}

			// Un envoi après l'autre : les liens de partage suivent leurs exercices
			const results: RestoreResult[] = [];
			for (const batch of splitBackup(backup)) {
				const response = await fetch('/api/admin/exercises/backup', {
					method: 'POST',
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify({
						confirm: RESTORE_CONFIRM_KEYWORD,
						backup: batch,
						options: {
							conflict_strategy: conflictStrategy,
							reassign_orphans_to_admin: reassignOrphans
						}
					})
				});

				// Hard failure (e.g. 400 missing/invalid confirm, 413 too large, 500).
				if (!response.ok && response.status !== 207) {
					const errBody = await response.json().catch(() => ({}));
					throw new Error(errBody.message || 'Erreur lors de la restauration');
				}

				results.push(await response.json());
				// Affiché au fur et à mesure : une panne au milieu laisse voir ce qui est déjà revenu
				restoreResult = mergeRestoreResults(results);
			}

			const result = mergeRestoreResults(results);

			if (images.length > 0) {
				imageSummary = await restoreBankImages(
					'exercises',
					images,
					RESTORE_CONFIRM_KEYWORD,
					(done, total) => {
						imageStep = { label: 'Remise des images', done, total };
					}
				);
				if (imageSummary.failed.length > 0) toaster.warning('Des images n’ont pas pu être remises');
			}

			if (result.success) {
				await refreshStats();
			} else {
				// Completed with per-record errors: surface them, don't treat as a
				// hard failure (the dialog still resolves/closes).
				toaster.warning('Restauration terminée avec des erreurs');
				await refreshStats();
			}
		} finally {
			importing = false;
			imageStep = null;
		}
	}

	// Clear import state
	function clearImport() {
		importFile = null;
		restoreResult = null;
		imageSummary = null;
	}

	// Compute total stats from result
	function getTotalStats(result: RestoreResult) {
		const s = result.stats;
		return {
			imported:
				s.exercises.imported +
				s.exercise_templates.imported +
				s.exercise_favorites.imported +
				s.exercise_share_tokens.imported,
			skipped:
				s.exercises.skipped +
				s.exercise_templates.skipped +
				s.exercise_favorites.skipped +
				s.exercise_share_tokens.skipped,
			replaced:
				s.exercises.replaced +
				s.exercise_templates.replaced +
				s.exercise_favorites.replaced +
				s.exercise_share_tokens.replaced,
			failed:
				s.exercises.failed +
				s.exercise_templates.failed +
				s.exercise_favorites.failed +
				s.exercise_share_tokens.failed
		};
	}
</script>

<svelte:head>
	<title>Backup {lore.learning.exercise}s - Admin</title>
</svelte:head>

<div class="container mx-auto max-w-4xl space-y-6 p-6">
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-2xl font-bold">Backup & Restauration des {lore.learning.exercise}s</h1>
			<p class="text-muted-foreground">
				Sauvegardez et restaurez les données de {lore.learning.exercise}s
			</p>
		</div>
		<Button variant="outline" size="sm" onclick={refreshStats}>
			<RefreshCw class="mr-2 h-4 w-4" />
			Actualiser
		</Button>
	</div>

	<!-- Statistics Overview -->
	<div class="grid grid-cols-2 gap-4 sm:grid-cols-4">
		<Card.Root>
			<Card.Content class="pt-4">
				<div class="text-center">
					<div class="text-2xl font-bold">{stats.exercises}</div>
					<div class="text-sm text-muted-foreground">{lore.learning.exercise}s</div>
				</div>
			</Card.Content>
		</Card.Root>
		<Card.Root>
			<Card.Content class="pt-4">
				<div class="text-center">
					<div class="text-2xl font-bold">{stats.exercise_templates}</div>
					<div class="text-sm text-muted-foreground">Templates</div>
				</div>
			</Card.Content>
		</Card.Root>
		<Card.Root>
			<Card.Content class="pt-4">
				<div class="text-center">
					<div class="text-2xl font-bold">{stats.exercise_favorites}</div>
					<div class="text-sm text-muted-foreground">Favoris</div>
				</div>
			</Card.Content>
		</Card.Root>
		<Card.Root>
			<Card.Content class="pt-4">
				<div class="text-center">
					<div class="text-2xl font-bold">{stats.exercise_share_tokens}</div>
					<div class="text-sm text-muted-foreground">Tokens partage</div>
				</div>
			</Card.Content>
		</Card.Root>
	</div>

	<!-- Export Section -->
	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Download class="h-5 w-5" />
				Exporter un backup
			</Card.Title>
			<Card.Description>
				La sauvegarde complète (.zip) contient les {lore.learning.exercise}s et leurs
				{data.exerciseImageCount ?? ''} images ; elle se restaure ici, comme le JSON seul. Le SQL est
				pour backup technique.
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<div class="flex flex-wrap gap-4">
				<Button onclick={exportZip} disabled={exportingJson || exportingSql || exportingZip}>
					{#if exportingZip}
						<Loader2 class="mr-2 h-4 w-4 animate-spin" />
					{:else}
						<FileArchive class="mr-2 h-4 w-4" />
					{/if}
					Télécharger la sauvegarde complète
				</Button>
				<Button
					variant="outline"
					onclick={exportJson}
					disabled={exportingJson || exportingSql || exportingZip}
				>
					{#if exportingJson}
						<Loader2 class="mr-2 h-4 w-4 animate-spin" />
					{:else}
						<FileJson class="mr-2 h-4 w-4" />
					{/if}
					Télécharger JSON
				</Button>
				<Button
					variant="outline"
					onclick={exportSql}
					disabled={exportingJson || exportingSql || exportingZip}
				>
					{#if exportingSql}
						<Loader2 class="mr-2 h-4 w-4 animate-spin" />
					{:else}
						<FileCode class="mr-2 h-4 w-4" />
					{/if}
					Télécharger SQL
				</Button>
			</div>
			{#if imageStep}
				<p class="mt-4 text-sm text-muted-foreground" role="status">
					{imageStep.label}{#if imageStep.total > 0}&nbsp;: {imageStep.done} / {imageStep.total}{/if}
				</p>
			{/if}
			<p class="mt-4 text-sm text-muted-foreground">
				<Database class="mr-1 inline h-4 w-4" />
				Total: {stats.total} enregistrements dans 4 tables
			</p>
		</Card.Content>
	</Card.Root>

	<!-- Import Section -->
	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Upload class="h-5 w-5" />
				Restaurer depuis un backup
			</Card.Title>
			<Card.Description>
				Importez une sauvegarde complète (.zip) ou un fichier JSON pour restaurer les
				{lore.learning.exercise}s. Les images absentes du stockage sont remises, les autres ne sont
				pas touchées.
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-4">
			<!-- Drop zone -->
			<div
				class="rounded-lg border-2 border-dashed p-8 text-center transition-colors {dragOver
					? 'border-primary bg-primary/5'
					: 'border-muted-foreground/25'}"
				ondragover={(e) => {
					e.preventDefault();
					dragOver = true;
				}}
				ondragleave={() => (dragOver = false)}
				ondrop={handleDrop}
				role="button"
				tabindex="0"
				aria-label="Zone de dépôt pour une sauvegarde (.zip ou .json)"
				onkeydown={(e) => {
					if (e.key === 'Enter' || e.key === ' ') {
						document.getElementById('file-input')?.click();
					}
				}}
			>
				{#if importFile}
					<div class="space-y-2">
						<FileJson class="mx-auto h-12 w-12 text-success" />
						<p class="font-medium">{importFile.name}</p>
						<p class="text-sm text-muted-foreground">
							{(importFile.size / 1024).toFixed(1)} Ko
						</p>
						<Button variant="ghost" size="sm" onclick={clearImport}>Changer de fichier</Button>
					</div>
				{:else}
					<div class="space-y-2">
						<Upload class="mx-auto h-12 w-12 text-muted-foreground" />
						<p class="text-muted-foreground">
							Glissez une sauvegarde (.zip ou .json) ici ou
							<label class="cursor-pointer text-primary underline">
								parcourez
								<input
									id="file-input"
									type="file"
									accept=".json,.zip"
									class="hidden"
									onchange={handleFileChange}
								/>
							</label>
						</p>
					</div>
				{/if}
			</div>

			<!-- Options -->
			{#if importFile}
				<Separator />

				<div class="space-y-4">
					<div>
						<Label>Stratégie en cas de conflit d'ID</Label>
						<MySelect type="single" bind:value={conflictStrategy} items={conflictItems} />
					</div>

					<MyCheckbox
						bind:checked={reassignOrphans}
						label="Réassigner les {lore.learning.exercise}s orphelines à l'admin actuel"
					/>

					<p class="text-sm text-muted-foreground">
						Les {lore.learning.exercise}s dont le créateur n'existe plus seront réassignées à votre
						compte si cette option est activée.
					</p>
				</div>

				<TypedConfirmDialog
					expected={RESTORE_CONFIRM_KEYWORD}
					onConfirm={restore}
					title="Restaurer depuis le backup"
					description="Cette opération va importer les {lore.learning
						.exercise}s du fichier selon la stratégie de conflit choisie. Selon la stratégie « Remplacer », des données existantes peuvent être écrasées."
					confirmLabel="Restaurer"
					successMessage="Restauration terminée avec succès"
				>
					{#snippet trigger(props)}
						<Button {...props} disabled={importing} class="w-full">
							{#if importing}
								<Loader2 class="mr-2 h-4 w-4 animate-spin" />
								Restauration en cours...
							{:else}
								<Upload class="mr-2 h-4 w-4" />
								Restaurer
							{/if}
						</Button>
					{/snippet}
				</TypedConfirmDialog>
			{/if}
		</Card.Content>
	</Card.Root>

	<!-- Restore Result -->
	{#if restoreResult}
		{@const totals = getTotalStats(restoreResult)}
		<Card.Root>
			<Card.Header>
				<Card.Title class="flex items-center gap-2">
					{#if restoreResult.success}
						<CheckCircle2 class="h-5 w-5 text-success" />
						Restauration réussie
					{:else}
						<AlertCircle class="h-5 w-5 text-warning" />
						Restauration terminée avec des erreurs
					{/if}
				</Card.Title>
			</Card.Header>
			<Card.Content class="space-y-4">
				<!-- Summary badges -->
				<div class="flex flex-wrap gap-2">
					<Badge variant="default">{totals.imported} importes</Badge>
					<Badge variant="secondary">{totals.skipped} ignores</Badge>
					<Badge variant="outline">{totals.replaced} remplaces</Badge>
					{#if totals.failed > 0}
						<Badge variant="destructive">{totals.failed} echecs</Badge>
					{/if}
				</div>

				<!-- Details per table -->
				<div class="grid gap-2 text-sm">
					<div class="flex justify-between">
						<span>{lore.learning.exercise}s:</span>
						<span>
							{restoreResult.stats.exercises.imported} /
							{restoreResult.stats.exercises.skipped} /
							{restoreResult.stats.exercises.replaced} /
							{restoreResult.stats.exercises.failed}
						</span>
					</div>
					<div class="flex justify-between">
						<span>Templates:</span>
						<span>
							{restoreResult.stats.exercise_templates.imported} /
							{restoreResult.stats.exercise_templates.skipped} /
							{restoreResult.stats.exercise_templates.replaced} /
							{restoreResult.stats.exercise_templates.failed}
						</span>
					</div>
					<div class="flex justify-between">
						<span>Favoris:</span>
						<span>
							{restoreResult.stats.exercise_favorites.imported} /
							{restoreResult.stats.exercise_favorites.skipped} /
							{restoreResult.stats.exercise_favorites.replaced} /
							{restoreResult.stats.exercise_favorites.failed}
						</span>
					</div>
					<div class="flex justify-between">
						<span>Tokens:</span>
						<span>
							{restoreResult.stats.exercise_share_tokens.imported} /
							{restoreResult.stats.exercise_share_tokens.skipped} /
							{restoreResult.stats.exercise_share_tokens.replaced} /
							{restoreResult.stats.exercise_share_tokens.failed}
						</span>
					</div>
				</div>
				<p class="text-xs text-muted-foreground">Format: importés / ignorés / remplacés / échecs</p>

				{#if imageSummary}
					<p class="text-sm" data-testid="exercise-image-summary">
						Images : {imageSummary.restored} remises, {imageSummary.kept} déjà en place, {imageSummary
							.failed.length} en échec.
					</p>
					{#if imageSummary.failed.length > 0}
						<ul class="max-h-40 list-inside list-disc overflow-y-auto text-sm text-destructive">
							{#each imageSummary.failed as failure (failure.path)}
								<li><span class="font-mono text-xs">{failure.path}</span> : {failure.error}</li>
							{/each}
						</ul>
					{/if}
				{/if}

				<!-- Errors -->
				{#if restoreResult.errors.length > 0}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Erreurs ({restoreResult.errors.length})</Alert.Title>
						<Alert.Description>
							<ul class="mt-2 max-h-40 list-inside list-disc overflow-y-auto text-sm">
								{#each restoreResult.errors.slice(0, 10) as error, i (i)}
									<li>
										<span class="font-mono">{error.table}</span>
										{#if error.record_id}
											<span class="text-muted-foreground">({error.record_id.slice(0, 8)}...)</span>
										{/if}
										: {error.error}
									</li>
								{/each}
								{#if restoreResult.errors.length > 10}
									<li class="text-muted-foreground">
										... et {restoreResult.errors.length - 10} autres erreurs
									</li>
								{/if}
							</ul>
						</Alert.Description>
					</Alert.Root>
				{/if}
			</Card.Content>
		</Card.Root>
	{/if}
	<QuestionBankBackup stats={data.questionStats} imageCount={data.questionImageCount} />
</div>
