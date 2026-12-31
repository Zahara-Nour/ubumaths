<script lang="ts">
	/**
	 * ExerciseBankBackup — la carte « Exercices » de la page de sauvegarde des banques.
	 *
	 * Même ordre que `QuestionBankBackup` : ce que contient la sauvegarde, le bouton qui la
	 * télécharge, la restauration, puis le bilan. Le JSON seul et le SQL restent offerts, en
	 * retrait : seule l'archive .zip porte les images.
	 */
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import TypedConfirmDialog from '#lib/components/admin/TypedConfirmDialog.svelte';
	import {
		Download,
		Upload,
		FileArchive,
		Loader2,
		AlertCircle,
		CheckCircle2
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

	interface Props {
		/** Comptes de la banque, lus par le serveur */
		stats: BackupStats;
		/** Nombre d'images du compartiment ; `null` si le stockage n'a pas pu être lu */
		imageCount: number | null;
	}

	type RestoredTable = keyof RestoreResult['stats'];

	// Mot à retaper avant une restauration ; revérifié par le serveur (assertTypedConfirmation)
	const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

	const conflictItems = [
		{ value: 'skip', label: 'Garder ce qui existe' },
		{ value: 'replace', label: 'Remplacer par la sauvegarde' }
	];

	/** Lignes du bilan, dans l'ordre d'affichage ; une ligne sans rien n'est pas montrée */
	const RESULT_LINES: { table: RestoredTable; label: string }[] = [
		{ table: 'exercise_templates', label: 'Modèles d’exercice' },
		{ table: 'exercise_favorites', label: 'Favoris' },
		{ table: 'exercise_share_tokens', label: 'Liens de partage' }
	];

	let { stats: initialStats, imageCount }: Props = $props();

	// svelte-ignore state_referenced_locally
	let stats = $state<BackupStats>(initialStats);

	let downloading = $state<'zip' | 'json' | 'sql' | null>(null);
	/** Avancement de la lecture ou de la remise des images */
	let imageStep = $state<{ label: string; done: number; total: number } | null>(null);

	let fileInput = $state<HTMLInputElement | null>(null);
	let importFile = $state<File | null>(null);
	let importing = $state(false);
	let conflictStrategy = $state<'skip' | 'replace'>('skip');
	let reassignOrphans = $state(false);

	let restoreResult = $state<RestoreResult | null>(null);
	let imageSummary = $state<ImageRestoreSummary | null>(null);

	const busy = $derived(downloading !== null || importing);

	/** Ce que la sauvegarde contient en plus des exercices, catégories vides omises */
	const extras = $derived(
		[
			{ count: stats.exercise_templates, label: 'modèles d’exercice' },
			{ count: stats.exercise_favorites, label: 'favoris' },
			{ count: stats.exercise_share_tokens, label: 'liens de partage' }
		].filter((extra) => extra.count > 0)
	);

	const resultLines = $derived(
		restoreResult === null
			? []
			: RESULT_LINES.map((line) => ({
					label: line.label,
					counts: restoreResult!.stats[line.table]
				})).filter(
					({ counts }) => counts.imported + counts.skipped + counts.replaced + counts.failed > 0
				)
	);

	async function refreshStats() {
		try {
			const response = await fetch('/api/admin/exercises/backup-stats');
			// Le nombre d'images, lui, vient du chargement de la page : il ne bouge qu'en la rouvrant
			if (response.ok) stats = await response.json();
		} catch {
			// Les comptes affichés restent ceux d'avant : le bilan dit déjà ce qui a changé
		}
	}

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

	// Sauvegarde complète : le JSON des exercices et leurs images, dans une archive
	async function downloadArchive() {
		downloading = 'zip';
		try {
			const response = await fetch('/api/admin/exercises/backup?format=json');
			if (!response.ok) throw new Error('Impossible de lire les exercices');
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
			toaster.success(`Sauvegarde téléchargée (${images.length} images)`);
		} catch (err) {
			toaster.error(err instanceof Error && err.message ? err.message : 'Sauvegarde impossible');
		} finally {
			downloading = null;
			imageStep = null;
		}
	}

	// Les exercices seuls, sans images : JSON (se restaure ici) ou SQL (pour un outil de base)
	async function downloadPlain(format: 'json' | 'sql') {
		downloading = format;
		try {
			const response = await fetch(`/api/admin/exercises/backup?format=${format}`);
			if (!response.ok) throw new Error('Téléchargement impossible');

			const disposition = response.headers.get('Content-Disposition');
			const filename =
				disposition?.match(/filename="(.+)"/)?.[1] ?? `chiphre-exercises-backup.${format}`;
			downloadBlob(await response.blob(), filename);
			toaster.success(`Fichier ${format.toUpperCase()} téléchargé`);
		} catch {
			toaster.error(`Le fichier ${format.toUpperCase()} n’a pas pu être téléchargé`);
		} finally {
			downloading = null;
		}
	}

	/** Archive .zip (avec images) ou fichier .json (exercices seuls), sans égard à la casse */
	function isArchive(file: File): boolean {
		return file.name.toLowerCase().endsWith('.zip');
	}

	function chooseFile(event: Event) {
		const target = event.target as HTMLInputElement;
		const file = target.files?.[0];
		if (!file) return;
		// Le sélecteur laisse passer « tous les fichiers » : refuser ici, avant le mot à retaper
		if (!isArchive(file) && !file.name.toLowerCase().endsWith('.json')) {
			toaster.error('Seuls une archive .zip ou un fichier .json sont acceptés');
			target.value = '';
			return;
		}
		importFile = file;
		restoreResult = null;
		imageSummary = null;
	}

	function clearFile() {
		importFile = null;
		restoreResult = null;
		imageSummary = null;
		if (fileInput) fileInput.value = '';
	}

	// Appelée par TypedConfirmDialog : une erreur dure la garde ouverte, un bilan avec des
	// échecs par exercice la ferme et se lit dans le bilan.
	async function restore() {
		if (!importFile) return;

		importing = true;
		restoreResult = null;
		imageSummary = null;

		try {
			// Une archive porte aussi les images ; un fichier JSON, les exercices seuls
			let backup: unknown;
			let images: ArchiveImage[] = [];
			if (isArchive(importFile)) {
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

				// Échec dur (400 mot manquant, 413 trop gros, 500) ; 207 = fini avec des échecs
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

			if (!result.success) toaster.warning('Restauration terminée avec des échecs');
			await refreshStats();
		} finally {
			importing = false;
			imageStep = null;
		}
	}
</script>

<Card.Root data-testid="exercise-bank-backup">
	<Card.Header>
		<Card.Title class="flex items-center gap-2">
			<FileArchive class="h-5 w-5" />
			Exercices
		</Card.Title>
		<Card.Description>
			Tous les exercices, privés compris, avec leurs versions, leur rangement et leurs images. Une
			restauration ne supprime jamais rien.
		</Card.Description>
	</Card.Header>
	<Card.Content class="space-y-6">
		<p class="text-sm" data-testid="exercise-bank-counts">
			La sauvegarde contiendra <strong>{stats.exercises} exercices</strong
			>{#each extras as extra (extra.label)}, <strong>{extra.count} {extra.label}</strong>{/each}
			et
			<strong
				>{imageCount === null
					? 'les images (nombre illisible pour l’instant)'
					: `${imageCount} images`}</strong
			>.
		</p>

		<div class="space-y-2">
			<Button onclick={downloadArchive} disabled={busy}>
				{#if downloading === 'zip'}
					<Loader2 class="mr-2 h-4 w-4 animate-spin" />
				{:else}
					<Download class="mr-2 h-4 w-4" />
				{/if}
				Télécharger la sauvegarde
			</Button>
			<p class="text-sm text-muted-foreground">
				Autres formats, sans les images :
				<button
					type="button"
					class="font-medium text-primary underline-offset-4 hover:underline disabled:opacity-50"
					onclick={() => downloadPlain('json')}
					disabled={busy}>JSON</button
				>
				(se restaure ici),
				<button
					type="button"
					class="font-medium text-primary underline-offset-4 hover:underline disabled:opacity-50"
					onclick={() => downloadPlain('sql')}
					disabled={busy}>SQL</button
				>
				(pour un outil de base de données).
			</p>
		</div>

		{#if imageStep}
			<p class="text-sm text-muted-foreground" role="status">
				{imageStep.label}{#if imageStep.total > 0}&nbsp;: {imageStep.done} / {imageStep.total}{/if}
			</p>
		{/if}

		<div class="space-y-4 border-t pt-4">
			<h3 class="font-medium">Restaurer une sauvegarde</h3>

			<input
				bind:this={fileInput}
				type="file"
				accept=".zip,.json"
				class="hidden"
				aria-label="Sauvegarde des exercices"
				onchange={chooseFile}
				data-testid="exercise-backup-input"
			/>

			{#if importFile}
				<div class="space-y-1 text-sm">
					<p class="font-medium">{importFile.name}</p>
					<p class="text-muted-foreground">{(importFile.size / 1024).toFixed(1)} Ko</p>
				</div>

				<div>
					<Label>Pour les exercices qui existent déjà</Label>
					<MySelect type="single" bind:value={conflictStrategy} items={conflictItems} />
				</div>

				<MyCheckbox
					bind:checked={reassignOrphans}
					label="Donner à mon compte les exercices dont l’auteur n’existe plus"
				/>

				{#if conflictStrategy === 'replace'}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Les exercices qui existent déjà seront remplacés</Alert.Title>
						<Alert.Description>
							Leur contenu redevient celui de la sauvegarde. Ce qui a été modifié depuis est perdu.
						</Alert.Description>
					</Alert.Root>
				{/if}

				<div class="flex flex-wrap gap-2">
					<TypedConfirmDialog
						expected={RESTORE_CONFIRM_KEYWORD}
						onConfirm={restore}
						title="Restaurer les exercices"
						description={conflictStrategy === 'replace'
							? 'Les exercices du fichier reviennent ; ceux qui existent déjà sont remplacés par la sauvegarde.'
							: 'Les exercices absents reviennent ; ceux qui existent déjà ne sont pas touchés.'}
						confirmLabel="Restaurer"
						successMessage="Restauration finie : voir le bilan"
					>
						{#snippet trigger(props)}
							<Button {...props} disabled={busy}>
								{#if importing}
									<Loader2 class="mr-2 h-4 w-4 animate-spin" />
								{:else}
									<Upload class="mr-2 h-4 w-4" />
								{/if}
								Restaurer
							</Button>
						{/snippet}
					</TypedConfirmDialog>
					<Button variant="ghost" onclick={clearFile} disabled={busy}>Changer de fichier</Button>
				</div>
			{:else}
				<p class="text-sm text-muted-foreground">
					Archive <code>.zip</code> téléchargée depuis cette page, ou fichier
					<code>.json</code> des exercices seuls.
				</p>
				<Button variant="outline" onclick={() => fileInput?.click()} disabled={busy}>
					<Upload class="mr-2 h-4 w-4" />
					Choisir une sauvegarde
				</Button>
			{/if}
		</div>

		{#if restoreResult}
			<div class="space-y-3 border-t pt-4" data-testid="exercise-restore-result">
				<h3 class="flex items-center gap-2 font-medium">
					{#if restoreResult.success}
						<CheckCircle2 class="h-5 w-5 text-success" />
						Bilan de la restauration
					{:else}
						<AlertCircle class="h-5 w-5 text-warning" />
						Bilan de la restauration, avec des échecs
					{/if}
				</h3>

				<div class="flex flex-wrap gap-2">
					<Badge variant="default">{restoreResult.stats.exercises.imported} restaurés</Badge>
					<Badge variant="secondary">{restoreResult.stats.exercises.skipped} gardés</Badge>
					<Badge variant="outline">{restoreResult.stats.exercises.replaced} remplacés</Badge>
					{#if restoreResult.stats.exercises.failed > 0}
						<Badge variant="destructive">{restoreResult.stats.exercises.failed} en échec</Badge>
					{/if}
				</div>

				{#each resultLines as line (line.label)}
					<p class="text-sm">
						{line.label} : {line.counts.imported} restaurés, {line.counts.skipped} gardés,
						{line.counts.replaced} remplacés, {line.counts.failed} en échec.
					</p>
				{/each}

				{#if imageSummary}
					<p class="text-sm" data-testid="exercise-image-summary">
						Images : {imageSummary.restored} remises, {imageSummary.kept} déjà en place, {imageSummary
							.failed.length} en échec.
					</p>
					{#if imageSummary.failed.length > 0}
						<Alert.Root variant="destructive">
							<AlertCircle class="h-4 w-4" />
							<Alert.Title>Images non remises ({imageSummary.failed.length})</Alert.Title>
							<Alert.Description>
								<ul class="mt-2 max-h-40 list-inside list-disc overflow-y-auto text-sm">
									{#each imageSummary.failed as failure (failure.path)}
										<li><span class="font-mono text-xs">{failure.path}</span> : {failure.error}</li>
									{/each}
								</ul>
							</Alert.Description>
						</Alert.Root>
					{/if}
				{/if}

				{#if restoreResult.errors.length > 0}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Non restaurés ({restoreResult.errors.length})</Alert.Title>
						<Alert.Description>
							<ul class="mt-2 max-h-40 list-inside list-disc overflow-y-auto text-sm">
								{#each restoreResult.errors.slice(0, 10) as error, i (i)}
									<li>
										<span class="font-mono">{error.table}</span>
										{#if error.record_id}
											<span class="text-muted-foreground">({error.record_id.slice(0, 8)}…)</span>
										{/if}
										: {error.error}
									</li>
								{/each}
								{#if restoreResult.errors.length > 10}
									<li class="text-muted-foreground">
										… et {restoreResult.errors.length - 10} autres
									</li>
								{/if}
							</ul>
						</Alert.Description>
					</Alert.Root>
				{/if}
			</div>
		{/if}
	</Card.Content>
</Card.Root>
