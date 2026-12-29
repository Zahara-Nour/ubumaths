/**
 * Relève les instances générées par l'API pour tous les modèles d'un dossier (ids LOCAUX), 30 graines
 * chacun : indices et messages d'erreur avec leurs valeurs, que les aperçus ne montrent pas.
 *   pnpm tsx docs/wip/questions/objectifs-tspe-grands-nombres/instances.ts <port> <dossier> <fichier .txt>
 */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { webkit } from 'playwright';
import {
	assertLocalBase,
	keepOnServer,
	launchBrowser,
	login
} from '../../../../scripts/voir/navigateur';
import { listDevServers, worktreeRoot } from '../../../../scripts/voir/serveurs';

const [port, dossier, sortie] = process.argv.slice(2);
const origin = `http://localhost:${port}`;
assertLocalBase(worktreeRoot(), listDevServers(), Number(port), 'refusé');
const browser = await launchBrowser(webkit, 'webkit');
const context = await browser.newContext();
await keepOnServer(context, origin);
const page = await context.newPage();
await login(page, origin, 'admin');
const textes = new Set<string>();
let indices = 0;
let messages = 0;
const lire = (o: unknown, cle = ''): void => {
	if (typeof o === 'string') {
		if (!o.includes('$') || textes.has(o)) return;
		textes.add(o);
		if (cle === 'hint') indices++;
		if (cle === 'message') messages++;
	} else if (o && typeof o === 'object')
		for (const [k, v] of Object.entries(o)) lire(v, Array.isArray(o) ? cle : k);
};
for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json'))) {
	const { id } = JSON.parse(readFileSync(`${dossier}/${f}`, 'utf8')) as { id: string };
	// Texte et non fonction : tsx y glisserait un `__name` inconnu de la page
	const lot = await page.evaluate(`(async () => {
		const un = async (seed) => {
			const r = await fetch('/api/questions/generate/${id}', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ seed })
			});
			if (!r.ok) throw new Error('${id} graine ' + seed + ' : ' + r.status);
			return r.json();
		};
		const tout = [];
		for (let s = 1; s <= 30; s += 6)
			tout.push(...(await Promise.all([0, 1, 2, 3, 4, 5].map((k) => un(s + k)))));
		return tout;
	})()`);
	lire(lot);
}
writeFileSync(sortie, [...textes].join('\n'));
console.log(
	`${dossier.split('/').pop()} : ${textes.size} textes, dont ${indices} indices et ${messages} messages`
);
await browser.close();
