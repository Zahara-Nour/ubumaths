/**
 * Joue dans un vrai navigateur les questions « programme Python » d'un lot, sans rien écrire en base :
 * la solution, des variantes justes, puis des programmes faux, dans la carte « Contrôle blanc » de l'aperçu admin.
 * Ces questions n'ont pas de specs : le programme n'est jugé que par le navigateur.
 *
 * Variantes écrites à la main pour les objectifs 10 et 11 (2de) ; même cadre que `../essai-python-du-lot.ts`.
 *
 *   pnpm exec tsx docs/wip/questions/objectifs-2de-probabilites/essai-python.ts <dossier du lot> <dossier de sortie> <port> [filtre]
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

/** Remplacements à faire dans la solution, par modèle et variation : [nom, [avant, après][], verdict] */
type Variante = [string, [string, string][], Essai['attendu']];
const SINON = '    else:\n        return ';
const VARIANTES: Record<string, Variante[][]> = {
	O10a: [
		[
			['sans else', [[`${SINON}-1`, '    return -1']], 'juste'],
			['borne stricte', [['de >= m', 'de > m']], 'faux'],
			['sens inverse', [['de >= m', 'de <= m']], 'faux'],
			['perte oubliée', [['return -1', 'return 0']], 'faux'],
			['toujours gagné', [['de >= m', 'True']], 'faux'],
			['toujours perdu', [['de >= m', 'False']], 'faux']
		],
		[
			['borne stricte', [['x <= r', 'x < r + 1']], 'juste'],
			['borne oubliée', [['x <= r', 'x < r']], 'faux'],
			['couleurs échangées', [['x <= r', 'x > r']], 'faux'],
			['numéros des vertes', [['x <= r', 'x <= v']], 'faux'],
			['toujours rouge', [['x <= r', 'True']], 'faux'],
			['toujours verte', [['x <= r', 'False']], 'faux']
		],
		[
			['différence nulle', [['a == b', 'a - b == 0']], 'juste'],
			['différents', [['a == b', 'a != b']], 'faux'],
			['plus petit ou égal', [['a == b', 'a <= b']], 'faux'],
			['toujours gagné', [['a == b', 'True']], 'faux'],
			['toujours perdu', [['a == b', 'False']], 'faux']
		]
	],
	O10b: [
		[
			['inférieur ou égal', [['u < p', 'u <= p']], 'juste'],
			['sans else', [[`${SINON}0`, '    return 0']], 'juste'],
			['sens inverse', [['u < p', 'u > p']], 'faux'],
			['une chance sur deux', [['u < p', 'u < 0.5']], 'faux'],
			['toujours réussi', [['u < p', 'True']], 'faux'],
			['toujours manqué', [['u < p', 'False']], 'faux']
		],
		[
			['inférieur ou égal', [['u < p', 'u <= p']], 'juste'],
			['sens inverse', [['u < p', 'u > p']], 'faux'],
			['points oubliés', [['return m', 'return 1']], 'faux'],
			['toujours réussi', [['u < p', 'True']], 'faux'],
			['toujours manqué', [['u < p', 'False']], 'faux']
		]
	],
	O11a: [
		[
			['compteur court', [['s = s + 1', 's += 1']], 'juste'],
			['borne stricte', [['>=', '>']], 'faux'],
			['effectif', [['return s / n', 'return s']], 'faux'],
			['retour dans la boucle', [['    return s / n', '        return s / n']], 'faux']
		],
		[
			['avec and', [['a + b == 2', 'a == 1 and b == 1']], 'juste'],
			['au moins un', [['a + b == 2', 'a + b >= 1']], 'faux'],
			['effectif', [['return s / n', 'return s']], 'faux']
		]
	],
	O11b: [
		[
			['compteur court', [['e = e + 1', 'e += 1']], 'juste'],
			['variable intermédiaire', [['if somme() ==', 't = somme()\n        if t ==']], 'juste'],
			['parenthèses oubliées', [['if somme() ==', 'if somme ==']], 'faux'],
			['effectif', [['return e / n', 'return e']], 'faux']
		],
		[
			['avec un test', [['s = s + tir()', 'if tir() == 1:\n            s = s + 1']], 'juste'],
			['deux appels', [['s = s + tir()', 'if tir() == 1:\n            s = s + tir()']], 'faux'],
			['effectif', [['return s / n', 'return s']], 'faux']
		]
	]
};

function programmes(
	solution: string,
	cle: string,
	i: number
): [string, string, Essai['attendu']][] {
	const liste: [string, string, Essai['attendu']][] = [['solution', solution, 'juste']];
	for (const [nom, echanges, verdict] of VARIANTES[cle][i]) {
		let code = solution;
		for (const [avant, apres] of echanges) {
			if (!code.includes(avant)) throw new Error(`${cle} v${i + 1} ${nom} : « ${avant} » absent`);
			code = code.replace(avant, apres);
		}
		liste.push([nom, code, verdict]);
	}
	return liste;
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
		for (const [nom, code, verdict] of programmes(attendu.solution, f.split('-')[0], i))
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
			// Une ligne vide se lit « \n » : on l'ôte, sinon elle compte double.
			const lignes = await editeur.locator('.cm-line').allInnerTexts();
			const ecrit = lignes
				.map((l) => l.replace(/\n$/, ''))
				.join('\n')
				.trimEnd();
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
