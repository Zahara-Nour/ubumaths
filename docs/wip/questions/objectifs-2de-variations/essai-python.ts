/**
 * Joue dans un vrai navigateur les questions « programme Python » d'un lot, sans rien écrire en base :
 * la solution, des variantes justes, puis des programmes faux, dans la carte « Contrôle blanc » de l'aperçu admin.
 * Ces questions n'ont pas de specs : le programme n'est jugé que par le navigateur.
 *
 * Variante de `../essai-python-du-lot.ts` pour les solutions en `while`. Même cadre que `photos-du-lot.ts`.
 *
 *   pnpm exec tsx docs/wip/questions/objectifs-2de-variations/essai-python.ts <dossier du lot> <dossier de sortie> <port> [filtre]
 */
import { mkdirSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { chromium, type Page } from '@playwright/test';
import { createClient } from '@supabase/supabase-js';
import { generateInstance } from '../../../../src/lib/questions/generator/instance-generator';
import { readExpectedPythonAnswer } from '../../../../src/lib/questions/python/python-answer';
import type { QuestionTemplate } from '../../../../src/lib/questions/types';
import { login } from '../../../../scripts/voir/navigateur';
import { ACCOUNTS } from '../../../../scripts/voir/logique';

const [dossier, sortie, port, filtre = ''] = process.argv.slice(2);
const origine = `http://localhost:${port}`;
const PAGES = 3;
mkdirSync(sortie, { recursive: true });

interface Essai {
	nom: string;
	instance: unknown;
	code: string;
	attendu: 'juste' | 'faux';
}

/** Programmes à jouer, tirés de la solution de l'auteur, qui contient une ligne `while <condition>:` */
function programmes(solution: string): [string, string, Essai['attendu']][] {
	const boucle = solution.match(/while (\w+) (<=|>=|<|>) (\w+):/);
	if (!boucle) throw new Error('solution sans « while a < b: »');
	const [ligne, a, signe, b] = boucle;
	const voisin = signe.length === 2 ? signe[0] : `${signe}=`;
	const contraire = { '<': '>=', '<=': '>', '>': '<=', '>=': '<' }[signe];
	return [
		['solution', solution, 'juste'],
		['condition retournée', solution.replace(ligne, `while not ${a} ${contraire} ${b}:`), 'juste'],
		['inégalité voisine', solution.replace(ligne, `while ${a} ${voisin} ${b}:`), 'faux'],
		['un seul tour', solution.replace(ligne, `if ${a} ${signe} ${b}:`), 'faux'],
		['renvoie zéro', solution.replace(/return \w+/, 'return 0'), 'faux']
	];
}

const file: Essai[] = [];
for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json') && n.includes(filtre))) {
	const modele = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
	modele.variations.forEach((v: { statement: string }, i: number) => {
		if (!v.statement.includes('python-a-ecrire')) return;
		const seul = { ...modele, id: modele.id ?? crypto.randomUUID(), variations: [v] };
		const r = generateInstance(seul as QuestionTemplate, 7 + i);
		if (!r.success) throw new Error(`${f} variation ${i + 1} : ${JSON.stringify(r)}`);
		const attendu = readExpectedPythonAnswer(r.instance.blanks?.[0]?.expectedAnswer ?? '');
		if (!attendu) throw new Error(`${f} variation ${i + 1} : pas de solution Python`);
		for (const [nom, code, verdict] of programmes(attendu.solution))
			file.push({
				nom: `${f.replace('.json', '')} v${i + 1} ${nom}`,
				instance: r.instance,
				code,
				attendu: verdict
			});
	});
}

const env = readFileSync('.env.local', 'utf8');
const lire = (cle: RegExp) =>
	env
		.match(cle)?.[1]
		.trim()
		.replace(/^["']|["']$/g, '') ?? '';
const url = lire(/^PUBLIC_SUPABASE_URL=(.*)$/m);
if (!/127\.0\.0\.1|localhost/.test(url)) throw new Error('base non locale : arrêt');
const base = createClient(url, lire(/^PUBLIC_SUPABASE_(?:ANON|PUBLISHABLE)_KEY=(.*)$/m));
const compte = ACCOUNTS.admin[0];
await base.auth.signInWithPassword({ email: compte.email, password: compte.password });
const { data } = await base.from('question_templates').select('id').limit(1).single();
if (!data) throw new Error('aucun modèle dans la base locale');

const navigateur = await chromium.launch();
const contexte = await navigateur.newContext({ viewport: { width: 390, height: 1800 } });
const premiere = await contexte.newPage();
await login(premiere, origine, 'admin');

const bilan: { ligne: string; ok: boolean }[] = [];
async function travailler(page: Page): Promise<void> {
	let courant: Essai | undefined;
	await page.route('**/api/questions/generate/**', (route) =>
		route.fulfill({ json: { success: true, instance: courant?.instance } })
	);
	for (courant = file.shift(); courant; courant = file.shift()) {
		let obtenu = '?';
		let message = '';
		try {
			await page.goto(`${origine}/dashboard/admin/questions/${data!.id}/preview`);
			const cadre = page.locator('[role="tabpanel"]:visible');
			await cadre.waitFor();
			await page.getByRole('tab', { name: 'Contrôle blanc' }).click();
			const editeur = cadre.locator('[data-python-case] .cm-content');
			await editeur.click();
			await page.keyboard.press('ControlOrMeta+a');
			await editeur.evaluate((e, code) => {
				const clipboardData = new DataTransfer();
				clipboardData.setData('text/plain', code);
				e.dispatchEvent(
					new ClipboardEvent('paste', { clipboardData, bubbles: true, cancelable: true })
				);
			}, courant.code);
			const ecrit = (await editeur.locator('.cm-line').allInnerTexts()).join('\n').trimEnd();
			if (ecrit !== courant.code.trimEnd()) throw new Error(`éditeur : ${JSON.stringify(ecrit)}`);
			await cadre.getByRole('button', { name: 'Valider' }).click();
			const pastille = cadre.getByText(/Question 1\s+\S+/).first();
			await pastille.waitFor({ timeout: 40_000 });
			await page.waitForTimeout(300);
			const texte = await cadre.innerText();
			obtenu = texte.match(/Question 1\s+(\S+)/)?.[1].toLowerCase() ?? '?';
			const rouge = cadre.locator('[data-python-case] .text-destructive');
			if (await rouge.count()) message = await rouge.first().innerText();
		} catch (e) {
			obtenu = `ÉCHEC ${String(e).split('\n')[0].slice(0, 160)}`;
		}
		const image = `${courant.nom.replace(/[^\p{L}\p{N}]+/gu, '-')}.png`;
		await page.screenshot({ path: join(sortie, image) });
		bilan.push({
			ligne: `${courant.nom} : attendu ${courant.attendu}, obtenu ${obtenu}${message ? ` (${message})` : ''}`,
			ok: obtenu === courant.attendu
		});
	}
}
await Promise.all([
	travailler(premiere),
	...Array.from({ length: PAGES - 1 }, async () => travailler(await contexte.newPage()))
]);
await navigateur.close();
console.log(`${bilan.length} programmes joués, ${bilan.filter((b) => !b.ok).length} à regarder`);
for (const b of bilan.sort((x, y) => x.ligne.localeCompare(y.ligne)))
	console.log(b.ok ? '✅' : '❌', b.ligne);
