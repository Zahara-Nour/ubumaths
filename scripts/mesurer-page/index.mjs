/**
 * Chronomètre l'affichage d'une page comme un téléphone sur réseau lent, cache vide.
 *
 *   node scripts/mesurer-page/index.mjs <url|fichier.txt>… [--passes 3] [--profil moyen|lent] [--detail]
 *
 * Un fichier `.txt` donne une adresse par ligne. Rend la médiane des passes : FCP, LCP (et
 * l'élément mesuré), JS téléchargé, et la fenêtre de chaque appel `/api/…`. Les mesures de
 * visite et les rapports d'erreur sont coupés : utilisable sur la prod.
 */
import { readFileSync } from 'node:fs';
import { chromium } from '@playwright/test';

const PROFILS = {
	moyen: { mbps: 4, latence: 80, cpu: 4 },
	lent: { mbps: 1.5, latence: 150, cpu: 4 }
};

const args = process.argv.slice(2);
function option(nom, defaut) {
	const i = args.indexOf(nom);
	return i === -1 ? defaut : args.splice(i, 2)[1];
}
const passes = Number(option('--passes', '3'));
const profil = PROFILS[option('--profil', 'moyen')];
const detail = args.includes('--detail');
const urls = args
	.filter((a) => !a.startsWith('--'))
	.flatMap((a) => (a.endsWith('.txt') ? readFileSync(a, 'utf8').split('\n').filter(Boolean) : [a]));
if (!profil || urls.length === 0 || !(passes > 0)) {
	console.error('Usage : <url|fichier.txt>… [--passes 3] [--profil moyen|lent] [--detail]');
	process.exit(1);
}

const mediane = (xs) => [...xs].sort((a, b) => a - b)[Math.floor(xs.length / 2)];

async function mesurer(browser, url) {
	const context = await browser.newContext({
		viewport: { width: 390, height: 844 },
		deviceScaleFactor: 3,
		isMobile: true,
		hasTouch: true,
		ignoreHTTPSErrors: true,
		serviceWorkers: 'block'
	});
	const page = await context.newPage();
	const cdp = await context.newCDPSession(page);
	await cdp.send('Network.enable');
	await cdp.send('Network.setBlockedURLs', {
		urls: ['*/api/web-vitals*', '*/api/errors*', '*/api/log*', '*/_vercel/*']
	});
	await cdp.send('Network.emulateNetworkConditions', {
		offline: false,
		latency: profil.latence,
		downloadThroughput: (profil.mbps * 1e6) / 8,
		uploadThroughput: (profil.mbps * 1e6) / 8
	});
	await cdp.send('Emulation.setCPUThrottlingRate', { rate: profil.cpu });

	const requetes = new Map();
	let t0 = null;
	cdp.on('Network.requestWillBeSent', (e) => {
		t0 ??= e.timestamp;
		requetes.set(e.requestId, { url: e.request.url, type: e.type, debut: e.timestamp, octets: 0 });
	});
	cdp.on('Network.loadingFinished', (e) => {
		const r = requetes.get(e.requestId);
		if (r) Object.assign(r, { fin: e.timestamp, octets: e.encodedDataLength });
	});
	await page.addInitScript(() => {
		navigator.sendBeacon = () => true;
		window.__lcp = [];
		new PerformanceObserver((liste) => {
			for (const e of liste.getEntries()) {
				const texte = (e.element?.textContent ?? '').trim().slice(0, 50);
				window.__lcp.push({
					t: Math.round(e.startTime),
					quoi: `${e.element?.tagName ?? '?'} ${texte}`
				});
			}
		}).observe({ type: 'largest-contentful-paint', buffered: true });
	});

	await page.goto(url, { waitUntil: 'networkidle', timeout: 60_000 });
	await page.waitForTimeout(500);
	const { fcp, lcp } = await page.evaluate(() => ({
		fcp: performance.getEntriesByName('first-contentful-paint')[0]?.startTime ?? 0,
		lcp: window.__lcp
	}));
	await context.close();

	const dernier = lcp.at(-1) ?? { t: 0, quoi: '?' };
	// Seules comptent les ressources demandées avant que le contenu principal soit là
	const avant = [...requetes.values()]
		.filter((r) => r.fin && (r.debut - t0) * 1000 <= dernier.t && r.url.startsWith('http'))
		.map((r) => ({
			url: r.url.replace(/^https?:\/\/[^/]+/, '').slice(0, 90),
			type: r.type,
			debut: Math.round((r.debut - t0) * 1000),
			fin: Math.round((r.fin - t0) * 1000),
			ko: Math.round(r.octets / 1024)
		}));
	const js = avant.filter((r) => r.type === 'Script');
	// Tout le JS de l'ouverture : la page ne répond aux gestes qu'une fois celui-ci arrivé
	const toutJs = [...requetes.values()].filter((r) => r.fin && r.type === 'Script');
	return {
		fcp: Math.round(fcp),
		lcp: dernier.t,
		etapes: lcp,
		jsKo: js.reduce((somme, r) => somme + r.ko, 0),
		jsN: js.length,
		toutJsKo: Math.round(toutJs.reduce((somme, r) => somme + r.octets, 0) / 1024),
		toutJsFin: Math.round(Math.max(0, ...toutJs.map((r) => (r.fin - t0) * 1000))),
		avant
	};
}

const browser = await chromium.launch();
try {
	for (const url of urls) {
		const r = [];
		for (let i = 0; i < passes; i++) r.push(await mesurer(browser, url));
		const lcpMedian = mediane(r.map((x) => x.lcp));
		const milieu = r.find((x) => x.lcp === lcpMedian);
		console.log(`\n${new URL(url).searchParams.get('mode') ?? url}`);
		console.log(
			`  FCP ${mediane(r.map((x) => x.fcp))} ms · LCP ${lcpMedian} ms (passes : ${r.map((x) => x.lcp).join(', ')}) · JS ${milieu.jsKo} Ko en ${milieu.jsN} fichiers`
		);
		console.log(`  Tout le JS : ${milieu.toutJsKo} Ko, arrivé à ${milieu.toutJsFin} ms`);
		for (const e of milieu.etapes) console.log(`  LCP à ${e.t} : ${e.quoi}`);
		for (const a of milieu.avant) {
			if (a.url.startsWith('/api/') || a.type === 'Document')
				console.log(`  ${a.debut} → ${a.fin} ms, ${a.ko} Ko, ${a.url}`);
		}
		if (detail) {
			for (const a of milieu.avant.sort((x, y) => y.ko - x.ko).slice(0, 25))
				console.log(`    ${a.ko} Ko ${a.type} ${a.debut} → ${a.fin} ${a.url}`);
		}
	}
} finally {
	await browser.close();
}
