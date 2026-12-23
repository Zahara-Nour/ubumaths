import { expect, test, type Page } from '@playwright/test';
import { MODELES_RAYER } from '../../src/lib/server/games/comptes-modele';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * Comptes de Mère Ubu (chantier `regles-reponses`, PR 3, ADR 0060) : une grille vérifiée,
 * fausse puis juste, laisse deux traces sur le modèle de même sorte.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs comptes-reponse-enregistree --project=ordi-chrome
 *
 * Les traces écrites par le test sont effacées ; la gidouille du jour et la date de révision
 * du modèle, elles, restent.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const STUDENT = 'eleve01@local.test';
const MODELE = MODELES_RAYER.entiers.petite;
let startedAt = '';
/** Vrai si le test a posé le modèle : lui seul le retire */
let modelePose = false;

test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'écrit en base : un seul navigateur');
});

const traces = () =>
	sql<{ id: string; success: boolean; template_id: string }>(
		`select a.id::text, a.success, a.template_id::text from skill_attempts a
		   join profiles p on p.id = a.student_id
		  where p.email = $1 and a.place = 'recreation' and a.created_at >= $2::timestamptz
		  order by a.created_at`,
		[STUDENT, startedAt]
	);

test.afterAll(async () => {
	if (!startedAt) return;
	const ids = (await traces()).map((t) => t.id);
	await sql('delete from skill_attempts where id::text = any($1)', [ids]);
	if (!modelePose) return;
	await sql('delete from srs_card_stats where card_reference_id = $1', [MODELE]);
	await sql('delete from question_templates where id = $1', [MODELE]);
});

/** Les cases à rayer du registre 1, tirées comme dans la page */
async function solution(page: Page): Promise<string[]> {
	const { grilleDe } = await import('../../src/lib/games/comptes/comptes');
	const grille = grilleDe({ kind: 'registre', numero: 1 });
	if (grille === null) throw new Error('registre 1 introuvable');
	await expect(page.getByRole('button', { name: /^ligne 1, colonne 1 :/ })).toBeVisible();
	return grille.rayees.flatMap((ligne, l) =>
		ligne.flatMap((r, c) => (r ? [`ligne ${l + 1}, colonne ${c + 1} :`] : []))
	);
}

test('une grille fausse puis juste : deux réponses enregistrées', async ({ page }) => {
	assertLocalServerEnv();
	// La base locale a ses propres identifiants : une copie du modèle, sous celui de la prod
	const poses = await sql<{ id: string }>(
		`insert into question_templates
		 select (jsonb_populate_record(q, jsonb_build_object('id', $1::text, 'status', 'published'))).*
		   from question_templates q where q.title = 'Grille à rayer : des entiers (petite grille)' limit 1
		 on conflict (id) do nothing returning id::text`,
		[MODELE]
	);
	modelePose = poses.length === 1;
	[{ now: startedAt }] = await sql<{ now: string }>('select now()::text as now');
	await login(page, STUDENT, 'local-eleve');
	await page.goto('/games/comptes');
	await page.waitForLoadState('networkidle');

	const [premiere, ...suite] = await solution(page);
	const toucher = (nom: string) =>
		page.getByRole('button', { name: new RegExp(`^${nom}`) }).click();
	const verifier = page.getByRole('button', { name: 'Vérifier' });

	await toucher(premiere);
	await verifier.click();
	await expect(page.getByText(/ne donnen?t pas (son|leur) total/)).toBeVisible();
	await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([false]);

	for (const nom of suite) await toucher(nom);
	await verifier.click();
	await expect(page.getByText('Les comptes tombent juste.')).toBeVisible();
	await expect(page.getByText(/gidouille/i).last()).toBeVisible();
	await expect.poll(async () => (await traces()).map((t) => t.success)).toEqual([false, true]);
	expect(new Set((await traces()).map((t) => t.template_id))).toEqual(new Set([MODELE]));
	await page.screenshot({ path: '.captures/verifs/comptes-reponse-enregistree.png' });
});
