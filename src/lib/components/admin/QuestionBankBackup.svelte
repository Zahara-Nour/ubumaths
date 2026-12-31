<script lang="ts">
	/**
	 * Sauvegarde et restauration de la banque de modèles de questions (page admin).
	 *
	 * Sauvegarder : la page lit la banque par pages, puis les images, et assemble une archive
	 * `.zip`. Restaurer : elle lit l'archive, montre ce qui se passerait, puis envoie les modèles
	 * par lots et les images une à une. Rien n'est jamais supprimé.
	 */

	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import TypedConfirmDialog from '#lib/components/admin/TypedConfirmDialog.svelte';
	import { invalidateAll } from '$app/navigation';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		AlertCircle,
		CheckCircle2,
		Download,
		FileArchive,
		Loader2,
		Upload
	} from '@lucide/svelte';
	import {
		assembleQuestionBackup,
		buildBankArchive,
		mergeQuestionResults,
		questionBackupDefect,
		questionRecords,
		readBankArchive,
		splitQuestionBackup,
		type BankArchive
	} from '#lib/utils/bank-archive.ts';
	import {
		downloadBlob,
		fetchBankImages,
		fetchQuestionPages,
		fileTimestamp,
		restoreBankImages,
		type ImageRestoreSummary
	} from '#lib/utils/bank-backup-client.ts';
	import type {
		QuestionBackupStats,
		QuestionRestorePreview,
		QuestionRestoreResult
	} from '#lib/utils/question-backup-format.ts';

	interface Props {
		stats: QuestionBackupStats;
		/** Fichiers du compartiment d'images des questions */
		imageCount: number | null;
	}

	interface Step {
		label: string;
		done: number;
		total: number;
	}

	let { stats, imageCount }: Props = $props();

	const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

	const conflictItems = [
		{ value: 'skip', label: 'Garder ce qui existe' },
		{ value: 'replace', label: 'Remplacer par la sauvegarde' }
	];

	// Sauvegarde
	let saving = $state(false);
	let step = $state<Step | null>(null);

	// Restauration
	let fileInput = $state<HTMLInputElement | null>(null);
	let archiveName = $state('');
	let archive = $state.raw<BankArchive | null>(null);
	let reading = $state(false);
	let preview = $state<QuestionRestorePreview | null>(null);
	let conflictStrategy = $state<'skip' | 'replace'>('skip');
	let restoring = $state(false);
	let result = $state<QuestionRestoreResult | null>(null);
	let imageSummary = $state<ImageRestoreSummary | null>(null);

	const busy = $derived(saving || reading || restoring);
	const fileRecords = $derived(archive ? (questionRecords(archive.data)?.length ?? 0) : 0);
	const percent = $derived(step && step.total > 0 ? Math.round((step.done / step.total) * 100) : 0);

	function errorMessage(err: unknown, fallback: string): string {
		return err instanceof Error && err.message ? err.message : fallback;
	}

	async function save() {
		saving = true;
		try {
			step = { label: 'Lecture des modèles', done: 0, total: stats.question_templates };
			const pages = await fetchQuestionPages(stats.question_templates, (done, total) => {
				step = { label: 'Lecture des modèles', done, total };
			});
			const backup = assembleQuestionBackup(pages);

			step = { label: 'Lecture des images', done: 0, total: imageCount ?? 0 };
			const images = await fetchBankImages('questions', (done, total) => {
				step = { label: 'Lecture des images', done, total };
			});

			step = { label: 'Assemblage de l’archive', done: 0, total: 0 };
			const blob = await buildBankArchive(
				'questions',
				backup,
				backup.data.question_templates.length,
				images
			);
			downloadBlob(blob, `chiphre-modeles-questions-${fileTimestamp()}.zip`);
			toaster.success(
				`Sauvegarde téléchargée : ${backup.data.question_templates.length} modèles, ${images.length} images`
			);
		} catch (err) {
			toaster.error(errorMessage(err, 'Sauvegarde impossible'));
		} finally {
			saving = false;
			step = null;
		}
	}

	async function chooseFile(event: Event) {
		const input = event.currentTarget as HTMLInputElement;
		const file = input.files?.[0];
		input.value = '';
		if (!file) return;

		archive = null;
		preview = null;
		result = null;
		imageSummary = null;
		archiveName = file.name;
		reading = true;
		try {
			const read = await readBankArchive(file, 'questions');
			const records = questionRecords(read.data);
			const defect = questionBackupDefect(read.data);
			if (!records || defect) throw new Error(`Archive refusée, rien n’a été écrit : ${defect}`);

			const ids = records.map((r) => r.id).filter((id): id is string => typeof id === 'string');
			const response = await fetch('/api/admin/questions/backup/preview', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ ids })
			});
			if (!response.ok) throw new Error('Archive refusée : ses modèles ne sont pas reconnus');
			preview = await response.json();
			archive = read;
		} catch (err) {
			archiveName = '';
			toaster.error(errorMessage(err, 'Archive illisible'));
		} finally {
			reading = false;
		}
	}

	function clearFile() {
		archive = null;
		archiveName = '';
		preview = null;
		result = null;
		imageSummary = null;
	}

	// Appelée par le dialogue de confirmation : une panne franche garde le dialogue ouvert
	async function restore() {
		if (!archive) return;
		const current = archive;
		restoring = true;
		result = null;
		imageSummary = null;
		try {
			const batches = splitQuestionBackup(current.data);
			const results: QuestionRestoreResult[] = [];
			let sent = 0;
			step = { label: 'Restauration des modèles', done: 0, total: fileRecords };
			for (const batch of batches) {
				const response = await fetch('/api/admin/questions/backup', {
					method: 'POST',
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify({
						confirm: RESTORE_CONFIRM_KEYWORD,
						backup: batch,
						options: { conflict_strategy: conflictStrategy }
					})
				});
				if (!response.ok && response.status !== 207) {
					const body = await response.json().catch(() => ({}));
					throw new Error(body.message || 'Erreur lors de la restauration');
				}
				const batchResult: QuestionRestoreResult = await response.json();
				// Lot refusé en bloc (fichier invalide) : on s'arrête là, sans écrire la suite
				if (batchResult.errors.some((e) => e.record_id === '')) {
					throw new Error(batchResult.errors[0].error);
				}
				results.push(batchResult);
				// Affiché au fur et à mesure : une panne au milieu laisse voir ce qui est déjà revenu
				result = mergeQuestionResults(results);
				sent += questionRecords(batch)?.length ?? 0;
				step = { label: 'Restauration des modèles', done: sent, total: fileRecords };
			}

			step = { label: 'Remise des images', done: 0, total: current.images.length };
			imageSummary = await restoreBankImages(
				'questions',
				current.images,
				RESTORE_CONFIRM_KEYWORD,
				(done, total) => {
					step = { label: 'Remise des images', done, total };
				}
			);

			const merged = mergeQuestionResults(results);
			if (!merged.success || merged.warnings.length > 0 || imageSummary.failed.length > 0) {
				toaster.warning('Restauration terminée, avec des points à relire dans le bilan');
			}

			// Le fichier a servi : le bilan reste, l'aperçu (devenu faux) s'en va, les comptes se relisent
			archive = null;
			archiveName = '';
			preview = null;
			await invalidateAll();
		} finally {
			restoring = false;
			step = null;
		}
	}
</script>

<Card.Root data-testid="question-bank-backup">
	<Card.Header>
		<Card.Title class="flex items-center gap-2">
			<FileArchive class="h-5 w-5" />
			Modèles de questions
		</Card.Title>
		<Card.Description>
			Tous les modèles, brouillons compris, avec leur rangement, leurs points du programme et leurs
			images. Une restauration ne supprime jamais rien.
		</Card.Description>
	</Card.Header>
	<Card.Content class="space-y-6">
		<p class="text-sm" data-testid="question-bank-counts">
			La sauvegarde contiendra <strong>{stats.question_templates} modèles</strong>
			({stats.published} publiés),
			<strong>{stats.question_template_points} rattachements</strong>
			aux points du programme et
			<strong
				>{imageCount === null
					? 'les images (nombre illisible pour l’instant)'
					: `${imageCount} images`}</strong
			>.
		</p>

		<Button onclick={save} disabled={busy}>
			{#if saving}
				<Loader2 class="mr-2 h-4 w-4 animate-spin" />
			{:else}
				<Download class="mr-2 h-4 w-4" />
			{/if}
			Télécharger la sauvegarde
		</Button>

		{#if step}
			<div class="space-y-1" role="status">
				<p class="text-sm text-muted-foreground">
					{step.label}{#if step.total > 0}&nbsp;: {step.done} / {step.total}{/if}
				</p>
				{#if step.total > 0}
					<Progress value={percent} />
				{/if}
			</div>
		{/if}

		<div class="space-y-4 border-t pt-4">
			<h3 class="font-medium">Restaurer une sauvegarde</h3>

			{#if archive && preview}
				<div class="space-y-1 text-sm" data-testid="question-restore-preview">
					<p class="font-medium">{archiveName}</p>
					<p>
						{fileRecords} modèles et {archive.images.length} images dans le fichier.
					</p>
					<p>
						{preview.present} existent déjà ({preview.present_published} publiés), {preview.absent}
						reviendront.
					</p>
				</div>

				<div>
					<Label>Pour les modèles qui existent déjà</Label>
					<MySelect type="single" bind:value={conflictStrategy} items={conflictItems} />
				</div>

				{#if conflictStrategy === 'replace' && preview.present > 0}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>
							{preview.present} modèles seront remplacés, dont {preview.present_published} publiés
						</Alert.Title>
						<Alert.Description>
							Leur contenu et leur rangement redeviennent ceux de la sauvegarde, y compris pour les
							élèves. Ce qui a été modifié depuis est perdu.
						</Alert.Description>
					</Alert.Root>
				{/if}

				<div class="flex flex-wrap gap-2">
					<TypedConfirmDialog
						expected={RESTORE_CONFIRM_KEYWORD}
						onConfirm={restore}
						title="Restaurer les modèles de questions"
						description={conflictStrategy === 'replace'
							? `${preview.present} modèles seront remplacés (${preview.present_published} publiés) et ${preview.absent} reviendront.`
							: `${preview.absent} modèles reviendront ; les ${preview.present} qui existent déjà ne seront pas touchés.`}
						confirmLabel="Restaurer"
						successMessage="Restauration finie : voir le bilan"
					>
						{#snippet trigger(props)}
							<Button {...props} disabled={busy}>
								{#if restoring}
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
					Archive <code>.zip</code> téléchargée depuis cette page.
				</p>
				<input
					bind:this={fileInput}
					type="file"
					accept=".zip"
					class="hidden"
					aria-label="Archive de sauvegarde des modèles de questions"
					onchange={chooseFile}
					data-testid="question-archive-input"
				/>
				<Button variant="outline" onclick={() => fileInput?.click()} disabled={busy}>
					<Upload class="mr-2 h-4 w-4" />
					Choisir une archive
				</Button>
				{#if reading}
					<p class="text-sm text-muted-foreground" role="status">
						<Loader2 class="mr-1 inline h-4 w-4 animate-spin" />
						Lecture de {archiveName}…
					</p>
				{/if}
			{/if}
		</div>

		{#if result}
			<div class="space-y-3 border-t pt-4" data-testid="question-restore-result">
				<h3 class="flex items-center gap-2 font-medium">
					{#if result.success}
						<CheckCircle2 class="h-5 w-5 text-success" />
						Bilan de la restauration
					{:else}
						<AlertCircle class="h-5 w-5 text-warning" />
						Bilan de la restauration, avec des échecs
					{/if}
				</h3>
				<div class="flex flex-wrap gap-2">
					<Badge variant="default">{result.stats.question_templates.imported} restaurés</Badge>
					<Badge variant="secondary">{result.stats.question_templates.skipped} gardés</Badge>
					<Badge variant="outline">{result.stats.question_templates.replaced} remplacés</Badge>
					{#if result.stats.question_templates.failed > 0}
						<Badge variant="destructive">{result.stats.question_templates.failed} en échec</Badge>
					{/if}
				</div>
				<p class="text-sm">
					Points du programme : {result.stats.points.restored} remis, {result.stats.points.removed}
					retirés, {result.stats.points.failed} non remis.
				</p>
				{#if imageSummary}
					<p class="text-sm">
						Images : {imageSummary.restored} remises, {imageSummary.kept} déjà en place, {imageSummary
							.failed.length} en échec.
					</p>
				{/if}

				{#if result.errors.length > 0}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Modèles non restaurés ({result.errors.length})</Alert.Title>
						<Alert.Description>
							<ul class="mt-2 max-h-48 list-inside list-disc overflow-y-auto text-sm">
								{#each result.errors as failure, i (i)}
									<li>
										{#if failure.title}<strong>{failure.title}</strong>
											<span class="font-mono text-xs">({failure.record_id.slice(0, 8)})</span> :
										{/if}
										{failure.error}
									</li>
								{/each}
							</ul>
						</Alert.Description>
					</Alert.Root>
				{/if}

				{#if result.warnings.length > 0}
					<Alert.Root>
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Revenus, mais pas tout à fait ({result.warnings.length})</Alert.Title>
						<Alert.Description>
							<ul class="mt-2 max-h-48 list-inside list-disc overflow-y-auto text-sm">
								{#each result.warnings as warning, i (i)}
									<li>
										<strong>{warning.title}</strong>
										<span class="font-mono text-xs">({warning.record_id.slice(0, 8)})</span> :
										{warning.message}
									</li>
								{/each}
							</ul>
						</Alert.Description>
					</Alert.Root>
				{/if}

				{#if imageSummary && imageSummary.failed.length > 0}
					<Alert.Root variant="destructive">
						<AlertCircle class="h-4 w-4" />
						<Alert.Title>Images non remises ({imageSummary.failed.length})</Alert.Title>
						<Alert.Description>
							<ul class="mt-2 max-h-48 list-inside list-disc overflow-y-auto text-sm">
								{#each imageSummary.failed as failure (failure.path)}
									<li><span class="font-mono text-xs">{failure.path}</span> : {failure.error}</li>
								{/each}
							</ul>
						</Alert.Description>
					</Alert.Root>
				{/if}
			</div>
		{/if}
	</Card.Content>
</Card.Root>
