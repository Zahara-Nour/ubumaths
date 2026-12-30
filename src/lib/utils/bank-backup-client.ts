/**
 * Sauvegarde admin des banques, côté navigateur : les appels au serveur, un par un ou par petits
 * groupes, avec l'avancement. Les routes sont réservées à l'admin.
 */

import type { ArchiveBank, ArchiveImage } from '#lib/utils/bank-archive.ts';
import type { QuestionBackup } from '#lib/server/validation/question-backup.ts';

// ============================================================================
// TYPES
// ============================================================================

interface QuestionPage {
	format: QuestionBackup['format'];
	version: QuestionBackup['version'];
	records: unknown[];
	next: string | null;
}

export interface ImageRestoreSummary {
	restored: number;
	kept: number;
	failed: { path: string; error: string }[];
}

type Progress = (done: number, total: number) => void;

// ============================================================================
// CONSTANTES
// ============================================================================

/** Images lues ou remises en même temps */
const IMAGE_CONCURRENCY = 4;

/** Garde-fou d'une lecture par pages qui ne finirait pas */
const MAX_PAGES = 2000;

// ============================================================================
// FONCTIONS
// ============================================================================

async function messageOf(response: Response, fallback: string): Promise<string> {
	const body: unknown = await response.json().catch(() => null);
	if (typeof body === 'object' && body !== null && 'message' in body) {
		const { message } = body;
		if (typeof message === 'string' && message) return message;
	}
	return fallback;
}

async function forEachLimited<T>(items: T[], work: (item: T) => Promise<void>): Promise<void> {
	let next = 0;
	const runners = Array.from({ length: Math.min(IMAGE_CONCURRENCY, items.length) }, async () => {
		while (next < items.length) {
			const item = items[next++];
			await work(item);
		}
	});
	await Promise.all(runners);
}

/** Toutes les pages de la banque de modèles, dans l'ordre. */
export async function fetchQuestionPages(
	total: number,
	onProgress: Progress
): Promise<QuestionPage[]> {
	const pages: QuestionPage[] = [];
	let after: string | null = null;
	let done = 0;
	for (let i = 0; i < MAX_PAGES; i++) {
		const url: string = after
			? `/api/admin/questions/backup?after=${encodeURIComponent(after)}`
			: '/api/admin/questions/backup';
		const response = await fetch(url);
		if (!response.ok) throw new Error(await messageOf(response, 'Lecture des modèles impossible'));
		const page: QuestionPage = await response.json();
		pages.push(page);
		done += page.records.length;
		onProgress(done, Math.max(total, done));
		if (page.next === null) return pages;
		after = page.next;
	}
	throw new Error('Lecture des modèles interrompue : trop de pages');
}

/**
 * Toutes les images d'une banque. Une seule image illisible fait échouer la sauvegarde : un
 * fichier incomplet qui a l'air complet serait pire.
 */
export async function fetchBankImages(
	bank: ArchiveBank,
	onProgress: Progress
): Promise<ArchiveImage[]> {
	const listResponse = await fetch(`/api/admin/backup/images?bank=${bank}`);
	if (!listResponse.ok) {
		throw new Error(await messageOf(listResponse, 'Liste des images impossible'));
	}
	const { images: list }: { images: { path: string; size: number }[] } = await listResponse.json();

	const images: ArchiveImage[] = [];
	let done = 0;
	onProgress(0, list.length);
	await forEachLimited(list, async ({ path, size }) => {
		const response = await fetch(
			`/api/admin/backup/images/file?bank=${bank}&path=${encodeURIComponent(path)}`
		);
		if (!response.ok) throw new Error(`Image « ${path} » illisible : sauvegarde abandonnée`);
		const bytes = new Uint8Array(await response.arrayBuffer());
		if (bytes.length === 0 || (size > 0 && bytes.length !== size)) {
			throw new Error(`Image « ${path} » incomplète : sauvegarde abandonnée`);
		}
		images.push({ path, bytes });
		done += 1;
		onProgress(done, list.length);
	});
	return images.sort((a, b) => (a.path < b.path ? -1 : a.path > b.path ? 1 : 0));
}

/** Remet les images absentes du stockage ; celles qui y sont déjà ne sont pas touchées. */
export async function restoreBankImages(
	bank: ArchiveBank,
	images: ArchiveImage[],
	confirm: string,
	onProgress: Progress
): Promise<ImageRestoreSummary> {
	const summary: ImageRestoreSummary = { restored: 0, kept: 0, failed: [] };
	let done = 0;
	onProgress(0, images.length);
	await forEachLimited(images, async ({ path, bytes }) => {
		try {
			const form = new FormData();
			form.set('confirm', confirm);
			form.set('bank', bank);
			form.set('path', path);
			form.set('file', new File([bytes.slice()], path.split('/').pop() ?? 'image'));
			const response = await fetch('/api/admin/backup/images', { method: 'POST', body: form });
			if (!response.ok) {
				summary.failed.push({ path, error: await messageOf(response, 'Image non remise') });
			} else {
				const { outcome }: { outcome: 'restored' | 'kept' } = await response.json();
				if (outcome === 'restored') summary.restored += 1;
				else summary.kept += 1;
			}
		} catch {
			summary.failed.push({ path, error: 'Envoi impossible' });
		}
		done += 1;
		onProgress(done, images.length);
	});
	return summary;
}

/** Propose un fichier au téléchargement */
export function downloadBlob(blob: Blob, filename: string): void {
	const url = URL.createObjectURL(blob);
	const a = document.createElement('a');
	a.href = url;
	a.download = filename;
	document.body.appendChild(a);
	a.click();
	document.body.removeChild(a);
	URL.revokeObjectURL(url);
}

/** `2026-12-30T16-37-21` : pour un nom de fichier */
export function fileTimestamp(): string {
	return new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
}
