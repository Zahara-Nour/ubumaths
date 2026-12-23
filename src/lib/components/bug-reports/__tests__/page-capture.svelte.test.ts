/**
 * Image de la page d'un signalement : pages exclues, textes tapés lisibles, mots de passe masqués, vraie page intacte.
 */

import { afterEach, describe, expect, it } from 'vitest';
import { page as screen } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import { createRawSnippet } from 'svelte';
import FlipCard from '#lib/components/FlipCard.svelte';
import MyPasswordInput from '#lib/components/MyPasswordInput.svelte';
import { canCapturePage, capturePage, maskSecrets } from '../page-capture.ts';

/** Toutes les pages du site, sous leur forme générique */
const routeIds = Object.keys(import.meta.glob('/src/routes/**/+page.svelte')).map((path) =>
	path.replace('/src/routes', '').replace('/+page.svelte', '')
);

afterEach(() => {
	document.body.replaceChildren();
});

describe('pages sans image', () => {
	it('messagerie, chat, tuteur, modération : aucune page n’échappe', () => {
		const talk = routeIds.filter((id) =>
			/\/(messages|chat|tuteur|pere-ubu|moderation|notifications|reports|trade)(\/|$)/.test(id)
		);
		expect(talk.length).toBeGreaterThan(8);
		expect(talk.filter((id) => canCapturePage(id))).toEqual([]);
	});

	it('exercices, tableau de bord, page inconnue : image permise', () => {
		expect(canCapturePage('/(public)/automaths/test')).toBe(true);
		expect(canCapturePage('/(protected)/dashboard/student/chatterie')).toBe(true);
		expect(canCapturePage(null)).toBe(true);
	});
});

describe('conversations posées dans une autre page', () => {
	const sources = import.meta.glob<string>(
		['/src/lib/components/ChatBot.svelte', '/src/lib/components/tutor/TutorChat.svelte'],
		{ query: '?raw', import: 'default', eager: true }
	);

	it('le tuteur et le Père Ubu s’excluent de l’image', () => {
		expect(Object.keys(sources)).toHaveLength(2);
		for (const source of Object.values(sources)) {
			expect(source).toContain('data-capture="exclude"');
		}
	});
});

describe('textes tapés et mots de passe', () => {
	it('les textes tapés restent, les mots de passe non', () => {
		const copy = document.createElement('div');
		copy.innerHTML = `<input value="nombre"><textarea>ma phrase</textarea>
			<div contenteditable="true">une note</div><input type="password" value="abc12">`;
		maskSecrets(copy);
		const [text, password] = copy.querySelectorAll('input');
		expect(text.value).toBe('nombre');
		expect(copy.querySelector('textarea')?.value).toBe('ma phrase');
		expect(copy.querySelector('[contenteditable]')?.textContent).toBe('une note');
		expect(password.value).toBe('•••••');
	});

	it('mot de passe affiché par le bouton « œil » : masqué quand même', async () => {
		await render(MyPasswordInput, { id: 'mdp', value: 'abc12' });
		await screen.getByRole('button').click();
		const shown = document.querySelector<HTMLInputElement>('#mdp');
		expect(shown?.type).toBe('text');
		const copy = document.createElement('div');
		copy.append(shown!.cloneNode(true));
		maskSecrets(copy);
		expect(copy.querySelector('input')?.value).toBe('•••••');
	});
});

it('toute carte à deux faces dit laquelle est montrée', () => {
	const sources = import.meta.glob<string>('/src/**/*.svelte', {
		query: '?raw',
		import: 'default',
		eager: true
	});
	// Retournée par une rotation d'un demi-tour ET deux faces : pas une simple icône qui tourne
	const cards = Object.entries(sources).filter(
		([, source]) => source.includes('backface-visibility') && source.includes('rotateY(180deg)')
	);
	expect(cards.length).toBeGreaterThanOrEqual(5);
	const silent = cards.filter(([, s]) => (s.match(/data-capture-face=/g) ?? []).length < 2);
	expect(silent.map(([path]) => path)).toEqual([]);
});

describe('capture', () => {
	async function darkPixels(blob: Blob): Promise<number> {
		const bitmap = await createImageBitmap(blob);
		const canvas = new OffscreenCanvas(bitmap.width, bitmap.height);
		const context = canvas.getContext('2d')!;
		context.drawImage(bitmap, 0, 0);
		const { data } = context.getImageData(0, 0, bitmap.width, bitmap.height);
		let count = 0;
		for (let i = 0; i < data.length; i += 4) if (data[i] < 60 && data[i + 1] < 60) count++;
		return count;
	}

	it('un JPEG de l’écran visible ; la vraie page garde son texte', async () => {
		document.body.innerHTML =
			'<div style="height:3000px"><input style="font-size:40px;width:300px" value="MMMMMM"></div>';
		const blob = await capturePage();
		expect(blob?.type).toBe('image/jpeg');
		const bitmap = await createImageBitmap(blob!);
		expect(bitmap.width / bitmap.height).toBeCloseTo(innerWidth / innerHeight, 1);
		expect(document.querySelector('input')?.value).toBe('MMMMMM');
	});

	it('un texte tapé se lit sur l’image, un mot de passe affiché non', async () => {
		const style = 'font:bold 60px sans-serif;width:400px;border:0;color:#000;background:#fff';
		document.body.innerHTML = `<input style="${style}" value="MMMMMM">`;
		const typed = await darkPixels((await capturePage())!);
		document.body.innerHTML = `<input data-secret style="${style}" value="MMMMMM">`;
		const secret = await darkPixels((await capturePage())!);
		expect(typed).toBeGreaterThan(0);
		expect(secret).toBeLessThan(typed / 2);
	});

	it('le panneau du signalement n’est pas sur l’image', async () => {
		const block = 'position:fixed;inset:0;background:#000';
		document.body.innerHTML = `<p>page</p><div data-slot="dialog-overlay" style="${block}"></div>
			<div data-capture="exclude" style="${block}"></div>`;
		const blob = (await capturePage())!;
		const bitmap = await createImageBitmap(blob);
		expect(await darkPixels(blob)).toBeLessThan((bitmap.width * bitmap.height) / 10);
	});

	// Recto rouge puis vert, verso bleu puis jaune : la face ET son sens se lisent aux couleurs
	const face = (left: string, right: string) =>
		createRawSnippet(() => ({
			render: () =>
				`<div style="display:flex;height:200px"><div style="flex:1;background:${left}"></div><div style="flex:1;background:${right}"></div></div>`
		}));

	it.each([
		['recto', false, ['rouge', 'vert']],
		['verso', true, ['bleu', 'jaune']]
	])('carte à deux faces, %s : la face montrée, à l’endroit', async (_face, flipped, expected) => {
		const { container } = await render(FlipCard, {
			flipped,
			front: face('#f00', '#0f0'),
			back: face('#00f', '#ff0')
		});
		const box = container.querySelector('.flip-card')!.getBoundingClientRect();
		const bitmap = await createImageBitmap((await capturePage())!);
		const canvas = new OffscreenCanvas(bitmap.width, bitmap.height);
		const context = canvas.getContext('2d')!;
		context.drawImage(bitmap, 0, 0);
		const ratio = bitmap.width / innerWidth;
		const colorAt = (part: number) => {
			const x = (box.left + box.width * part) * ratio;
			const y = (box.top + box.height / 2) * ratio;
			const [r, g, b] = context.getImageData(x, y, 1, 1).data;
			if (b > 128) return 'bleu';
			if (r > 128) return g > 128 ? 'jaune' : 'rouge';
			return g > 128 ? 'vert' : 'autre';
		};
		expect([colorAt(0.25), colorAt(0.75)]).toEqual(expected);
	});
});
