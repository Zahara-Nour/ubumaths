import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Case à unité : durée en jours, semaines, mois, années (outil 69, chantier `outil-duree-composee`)
 * ===============================================================================================
 *
 * Un brouillon dont la case attend une durée composée, joué dans l'aperçu admin : l'élève tape
 * au VRAI clavier (les raccourcis de MathLive changent « semaine » en `sema\in e`, « année » en
 * `a\cap é`…), valide, et le verdict affiché est lu :
 * - « 2 j 5 h », « 6 semaines 3 j », « 3 années 5 mois » → justes ;
 * - « 41 mois » pour 3 ans 5 mois → juste ; « 5 j 3 h » pour 53 h → faux ;
 * - « 1 j 29 h » → ½ point, forme à améliorer (« Écris plutôt 2 j 5 h. ») ;
 * - « 1 mois 3 j » → refusé, « on ne mélange pas mois et jours ».
 *
 * Captures à l'œil : `.captures/verifs/case-duree-longue/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/case-duree-longue';
const { openPreview, validate, previewText, shootThemes } = brouillons('Verifs duree', SHOTS);

/** Un brouillon à une case durée : `attendu` en syntaxe maison (`{2[j]}{5[h]}`) */
async function ouvrir(page: Page, titre: string, attendu: string): Promise<void> {
	await openPreview(page, titre, 'Convertis.\n\n$53~\\unit{h} = ?$', {
		blanks: [{ unit: { expected: true }, expectedAnswer: attendu }]
	});
}

/** Tape au clavier dans la case de réponse visible, et rend ce que la case a reçu */
async function taper(page: Page, texte: string): Promise<string> {
	const champ = page.locator('math-field:visible').first();
	await champ.scrollIntoViewIfNeeded();
	const box = await champ.boundingBox();
	if (!box) throw new Error('case de réponse introuvable');
	await champ.click({ position: { x: Math.max(5, box.width - 15), y: box.height / 2 } });
	await page.waitForTimeout(500);
	await page.keyboard.type(texte, { delay: 80 });
	return champ.evaluate((el) => {
		const field = el as HTMLElement & { getPromptValue?: (id: string) => string; value: string };
		return field.getPromptValue?.('0') ?? field.value;
	});
}

/** `badge` : le verdict de la carte ; `message` : la remarque ou le refus affiché */
const CAS: {
	titre: string;
	attendu: string;
	frappe: string;
	badge: 'Juste' | 'Faux' | '½ point';
	message?: RegExp;
}[] = [
	{ titre: 'jours', attendu: '{2[j]}{5[h]}', frappe: '2 j 5 h', badge: 'Juste' },
	{ titre: 'semaines', attendu: '{6[semaine]}{3[j]}', frappe: '6 semaines 3 j', badge: 'Juste' },
	{ titre: 'annees', attendu: '{3[an]}{5[mois]}', frappe: '3 années 5 mois', badge: 'Juste' },
	{ titre: 'minutes', attendu: '{2[h]}{15[min]}', frappe: '2 h 15 minutes', badge: 'Juste' },
	{
		titre: 'annees-semaines',
		attendu: '379[j]',
		frappe: '1 an 2 semaines',
		badge: 'Faux',
		message: /Une année n'a pas toujours le même nombre de semaines/
	},
	{ titre: 'mois-seuls', attendu: '{3[an]}{5[mois]}', frappe: '41 mois', badge: 'Juste' },
	{
		titre: 'normaliser',
		attendu: '{2[j]}{5[h]}',
		frappe: '1 j 29 h',
		badge: '½ point',
		message: /Écris plutôt 2 j 5 h/
	},
	{
		titre: 'melange',
		attendu: '33[j]',
		frappe: '1 mois 3 j',
		badge: 'Faux',
		message: /on ne mélange pas mois et jours/
	},
	{ titre: 'faux', attendu: '{2[j]}{5[h]}', frappe: '5 j 3 h', badge: 'Faux' }
];

for (const cas of CAS) {
	test(`${cas.frappe} pour ${cas.attendu}`, async ({ page }) => {
		await ouvrir(page, cas.titre, cas.attendu);
		const recu = await taper(page, cas.frappe);
		test.info().annotations.push({ type: 'saisie', description: `${cas.frappe} → ${recu}` });
		await validate(page);
		const carte = page.getByText('Question 1', { exact: true }).locator('xpath=../..');
		await expect(carte.getByText(cas.badge, { exact: true })).toBeVisible({ timeout: 10_000 });
		const texte = await previewText(page);
		expect(texte).not.toContain('Unité inconnue');
		if (cas.message) expect(texte).toMatch(cas.message);
		await shootThemes(page, carte, cas.titre);
	});
}
