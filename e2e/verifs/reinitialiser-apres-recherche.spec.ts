import { expect, test } from '@playwright/test';
import { ADMIN, assertLocalServerEnv, login, sql } from './helpers/carnet';
import { gotoSettled, shoot } from './helpers/pages';

/**
 * Bouton « Réinitialiser le mot de passe » sur la fiche d'un élève trouvé par la recherche (V320)
 * ================================================================================================
 *
 * La recherche ne rendait pas le statut : la fiche d'un élève approuvé ne montrait jamais le
 * bouton. Base LOCALE, compte admin fictif ; le test ne clique pas le bouton (rien n'est écrit).
 * Capture : `.captures/verifs/pages/reinitialiser-fiche-eleve-recherche-*.png`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

test(
	'élève approuvé trouvé par la recherche : le bouton est là',
	{ tag: '@bureau' },
	async ({ page }, testInfo) => {
		const rows = await sql<{ email: string }>(
			`select email from public.profiles where role = 'student' and status = 'approved' and email like '%@local.test' order by email limit 1`
		);
		const email = rows[0]?.email ?? '';
		expect(email, 'un élève approuvé fictif en base locale').not.toBe('');

		await login(page, ADMIN.email, ADMIN.password);
		await gotoSettled(page, '/dashboard/admin/users');
		await page.getByPlaceholder('Min 3 caractères...').fill(email);
		await page
			.getByRole('button', { name: new RegExp(email.slice(0, 8)) })
			.first()
			.click();

		const bouton = page.getByRole('button', { name: 'Réinitialiser le mot de passe' });
		await expect(bouton).toBeVisible();
		await bouton.scrollIntoViewIfNeeded();
		await shoot(page, 'reinitialiser-fiche-eleve-recherche', testInfo.project.name);
	}
);
