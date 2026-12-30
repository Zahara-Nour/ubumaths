/**
 * Images des banques : chemins acceptés, contenu confronté à l'extension.
 *
 * @vitest-environment node
 */
import { describe, it, expect } from 'vitest';
import {
	contentMatchesExtension,
	imageBankSchema,
	imagePathSchema,
	storedPathSchema
} from '#lib/server/admin/backup-images.ts';

const PNG = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a]);
const WEBP = new Uint8Array([0x52, 0x49, 0x46, 0x46, 0, 0, 0, 0, 0x57, 0x45, 0x42, 0x50]);
const text = (s: string) => new TextEncoder().encode(s);

describe('chemin d’image', () => {
	it.each([
		'entiers/reperage/droite_graduee-10_en_10-0-600.webp',
		'97c1d5e4-5fa0-44ce-be83-ed5467f3a424/6mj7h7hh-1.png',
		'image.PNG',
		'dossier/figure (2).jpeg'
	])('accepte %s', (path) => {
		expect(imagePathSchema.safeParse(path).success).toBe(true);
	});

	it.each([
		['remontée de dossier', '../secret.png'],
		['remontée au milieu', 'a/../../b.png'],
		['segment point', 'a/./b.png'],
		['chemin absolu', '/a.png'],
		['segment vide', 'a//b.png'],
		['barre inverse', 'a\\b.png'],
		['fichier caché', '.env.png'],
		['octet nul', 'a\u0000.png'],
		['extension inconnue', 'script.html'],
		['sans extension', 'image'],
		['vide', '']
	])('refuse : %s', (_label, path) => {
		expect(imagePathSchema.safeParse(path).success).toBe(false);
	});

	it('refuse un chemin trop long', () => {
		expect(imagePathSchema.safeParse(`${'a/'.repeat(300)}b.png`).success).toBe(false);
	});
});

describe('chemin d’un fichier à sauvegarder', () => {
	it.each(['dossier/photo été.avif', 'notes+v2.txt', 'a/b/c.png', 'sans-extension'])(
		'accepte %s : tout ce que le compartiment contient se sauvegarde',
		(path) => {
			expect(storedPathSchema.safeParse(path).success).toBe(true);
		}
	);

	it.each([
		'../secret.png',
		'a/../b.png',
		'a/./b.png',
		'/a.png',
		'a//b.png',
		'a\\b.png',
		'a\u0000b',
		''
	])('refuse %s', (path) => {
		expect(storedPathSchema.safeParse(path).success).toBe(false);
	});
});

describe('banque d’images', () => {
	it('ne connaît que les deux banques', () => {
		expect(imageBankSchema.safeParse('exercises').success).toBe(true);
		expect(imageBankSchema.safeParse('questions').success).toBe(true);
		expect(imageBankSchema.safeParse('chat-attachments').success).toBe(false);
		expect(imageBankSchema.safeParse('message-attachments').success).toBe(false);
	});
});

describe('contenu confronté à l’extension', () => {
	it('reconnaît un PNG et un WebP', () => {
		expect(contentMatchesExtension('a.png', PNG)).toBe(true);
		expect(contentMatchesExtension('a.webp', WEBP)).toBe(true);
	});

	it('refuse une page HTML déguisée en PNG', () => {
		expect(contentMatchesExtension('a.png', text('<html><script>1</script></html>'))).toBe(false);
	});

	it('refuse un PNG déguisé en WebP', () => {
		expect(contentMatchesExtension('a.webp', PNG)).toBe(false);
	});

	it('accepte un SVG qui en est un, pas un texte quelconque', () => {
		expect(contentMatchesExtension('a.svg', text('<?xml version="1.0"?><svg></svg>'))).toBe(true);
		expect(contentMatchesExtension('a.svg', text('bonjour'))).toBe(false);
	});

	it('refuse un fichier vide', () => {
		expect(contentMatchesExtension('a.png', new Uint8Array())).toBe(false);
	});
});
