import { writeFile } from 'node:fs/promises';
import type { Locator } from '@playwright/test';

/** L'aperçu, pour le relire à l'œil (la CSP interdit `fetch` sur une adresse `blob:`). */
export async function savePreview(preview: Locator, path: string) {
	const url = await preview.evaluate((node) => {
		const img = node as HTMLImageElement;
		const canvas = document.createElement('canvas');
		canvas.width = img.naturalWidth;
		canvas.height = img.naturalHeight;
		canvas.getContext('2d')?.drawImage(img, 0, 0);
		return canvas.toDataURL('image/png');
	});
	await writeFile(path, Buffer.from(url.split(',')[1], 'base64'));
}
