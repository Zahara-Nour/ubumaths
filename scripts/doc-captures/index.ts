/**
 * `pnpm doc:captures [<doc>…] [--essai] [--port <n>]` : refaire les images de la doc
 * ==================================================================================
 *
 * Lit les captures déclarées dans `docs/systeme/`, `docs/pratiques/` et
 * `docs/adr/` (`<!-- capture: <page> [compte=…] [zone=…] [format=…] -->` juste
 * au-dessus de l'image), ouvre chaque page sur le serveur de dev de CE worktree
 * et réécrit l'image en webp, à côté de la doc.
 *
 * Toujours sur la base locale avec les comptes fictifs : refus si rien ne le
 * prouve (même garde que `pnpm voir --compte`). Ne lance jamais de serveur.
 * Doc : docs/pratiques/captures-de-la-doc.md.
 */

import { mkdirSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { chromium, devices, type BrowserContext } from 'playwright';
import sharp from 'sharp';
import {
	CapturesError,
	duplicateImages,
	parseArgs,
	parseDocCaptures,
	selectDocs,
	statusProblem,
	type CaptureSpec
} from './logique';
import {
	DESKTOP,
	NAVIGATION_TIMEOUT,
	assertLocalBase,
	keepOnServer,
	launchBrowser,
	login,
	waitUntilLoaded
} from '../voir/navigateur';
import { VoirError, isLoginRedirect, pickPort, resolveTarget } from '../voir/logique';
import { listDevServers, worktreeRoot } from '../voir/serveurs';

// Constantes

/** Dossiers de docs qui peuvent porter des captures (ceux dont la page Documentation affiche les images). */
const DOC_DIRS = ['systeme', 'pratiques', 'adr'];
const WEBP_QUALITY = 80;
/** Le téléphone en double densité : texte net, image raisonnable (780 px de large). */
const PHONE_SCALE = 2;
const ZONE_TIMEOUT = 5_000;
/**
 * Ce qui n'a rien à faire sur une image de la doc : outils du serveur de dev, boutons
 * flottants, Mathoux, bandeau des notifications. Marqués `data-hors-capture` dans leur composant.
 */
const HIDDEN = '[data-hors-capture] { display: none !important; }';

// Functions

function listDocs(docsDir: string): string[] {
	const found: string[] = [];
	const walk = (relative: string): void => {
		for (const name of readdirSync(join(docsDir, relative)).sort()) {
			const path = relative === '' ? name : `${relative}/${name}`;
			if (statSync(join(docsDir, path)).isDirectory()) walk(path);
			else if (name.endsWith('.md')) found.push(path);
		}
	};
	for (const dir of DOC_DIRS) walk(dir);
	return found;
}

function describe(capture: CaptureSpec): string {
	const options = [
		capture.account ? `compte ${capture.account}` : 'sans compte',
		capture.format === 'ordi' ? 'ordinateur' : 'téléphone',
		...(capture.zone ? [`zone ${capture.zone}`] : [])
	];
	return `docs/${capture.image} ← ${capture.page} (${options.join(', ')})`;
}

async function newContext(
	browser: Awaited<ReturnType<typeof launchBrowser>>,
	capture: CaptureSpec,
	origin: string
): Promise<BrowserContext> {
	// Chromium dans les deux formats : WebKit de Playwright peut faire tomber la session
	// graphique du Mac mini (docs/pratiques/tache-de-nuit.md)
	const { defaultBrowserType: _ignored, ...phone } = devices['iPhone 15'];
	// Navigateur d'un prof français : dates des champs en jj/mm/aaaa, heures de Paris
	const french = { locale: 'fr-FR', timezoneId: 'Europe/Paris' };
	const context = await browser.newContext(
		capture.format === 'ordi'
			? { viewport: DESKTOP, ...french }
			: { ...phone, deviceScaleFactor: PHONE_SCALE, ...french }
	);
	context.setDefaultNavigationTimeout(NAVIGATION_TIMEOUT);
	await keepOnServer(context, origin);
	if (capture.account) {
		const loginPage = await context.newPage();
		await login(loginPage, origin, capture.account);
		await loginPage.close();
	}
	return context;
}

/** Photographie une capture ; rend le poids de l'image écrite, ou lève le motif du refus. */
async function shoot(
	context: BrowserContext,
	capture: CaptureSpec,
	url: string,
	docsDir: string
): Promise<number> {
	const page = await context.newPage();
	const exceptions: string[] = [];
	page.on('pageerror', (error) => exceptions.push(error.message));
	try {
		const response = await page.goto(url, { waitUntil: 'load' });
		const problem = response ? statusProblem(response.status(), capture.status) : null;
		if (problem) throw new CapturesError(problem);
		await waitUntilLoaded(page);
		if (isLoginRedirect(url, page.url()))
			throw new CapturesError('la page renvoie vers la connexion (compte= manquant ?)');
		if (exceptions.length > 0) throw new CapturesError(`erreur dans la page : ${exceptions[0]}`);
		await page.addStyleTag({ content: HIDDEN });
		let png: Buffer;
		if (capture.zone) {
			const zone = page.locator(capture.zone).first();
			try {
				await zone.waitFor({ state: 'visible', timeout: ZONE_TIMEOUT });
			} catch {
				throw new CapturesError(`zone « ${capture.zone} » absente de la page`);
			}
			png = await zone.screenshot({ scale: 'device' });
		} else png = await page.screenshot({ scale: 'device' });
		const target = join(docsDir, capture.image);
		mkdirSync(dirname(target), { recursive: true });
		const { size } = await sharp(png).webp({ quality: WEBP_QUALITY }).toFile(target);
		return size;
	} finally {
		await page.close();
	}
}

async function run(): Promise<number> {
	const options = parseArgs(process.argv.slice(2));
	const root = worktreeRoot();
	const docsDir = join(root, 'docs');
	const docs = selectDocs(listDocs(docsDir), options.docs);

	const captures: CaptureSpec[] = [];
	const errors: string[] = [];
	for (const doc of docs) {
		const parsed = parseDocCaptures(doc, readFileSync(join(docsDir, doc), 'utf8'));
		captures.push(...parsed.captures);
		errors.push(...parsed.errors);
	}
	// Doublons cherchés sur toutes les docs, même quand une seule est demandée
	const all =
		options.docs.length === 0
			? captures
			: listDocs(docsDir).flatMap(
					(doc) => parseDocCaptures(doc, readFileSync(join(docsDir, doc), 'utf8')).captures
				);
	errors.push(...duplicateImages(all));
	if (errors.length > 0) {
		console.error(
			`⛔ Déclarations fautives, aucune image refaite :\n${errors.map((e) => `  - ${e}`).join('\n')}`
		);
		return 1;
	}
	if (captures.length === 0) {
		console.log('Aucune capture déclarée dans ces docs.');
		return 0;
	}
	if (options.dryRun) {
		console.log(`${captures.length} capture(s) déclarée(s) :`);
		for (const capture of captures) console.log(`  - ${describe(capture)}`);
		return 0;
	}

	const servers = listDevServers();
	const port = pickPort(servers, root, options.port);
	assertLocalBase(root, servers, port, 'Captures refusées');
	const origin = `http://localhost:${port}`;

	// Le Chromium complet, pas la version allégée de Playwright : elle seule écrit les champs de
	// date dans la langue demandée (jj/mm/aaaa) ; la langue du contexte n'y suffit pas
	const browser = await launchBrowser(chromium, 'chromium', {
		channel: 'chromium',
		args: ['--lang=fr-FR']
	});
	const contexts = new Map<string, BrowserContext>();
	let failures = 0;
	try {
		for (const capture of captures) {
			const key = `${capture.account ?? '-'}|${capture.format}`;
			try {
				let context = contexts.get(key);
				if (!context) {
					context = await newContext(browser, capture, origin);
					contexts.set(key, context);
				}
				const size = await shoot(context, capture, resolveTarget(capture.page, port), docsDir);
				console.log(`✅ ${describe(capture)} — ${Math.round(size / 1024)} Ko`);
			} catch (error) {
				// Toute erreur (délai de Playwright, navigation coupée…) est l'échec de CETTE
				// capture : les suivantes continuent, et le message dit laquelle
				failures++;
				console.error(
					`⛔ ${describe(capture)} — ${error instanceof Error ? error.message.split('\n')[0] : String(error)} (${capture.doc}:${capture.line})`
				);
			}
		}
	} finally {
		await browser.close();
	}
	console.log(`${captures.length - failures} image(s) refaite(s), ${failures} en échec.`);
	return failures > 0 ? 1 : 0;
}

try {
	process.exitCode = await run();
} catch (error) {
	if (error instanceof CapturesError || error instanceof VoirError) {
		console.error(`⛔ ${error.message}`);
		process.exit(1);
	}
	throw error;
}
