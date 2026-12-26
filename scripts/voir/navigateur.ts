/**
 * Navigateur sans écran : ce que `pnpm voir` et `pnpm doc:captures` partagent
 * ===========================================================================
 *
 * Lancement du navigateur, connexion d'un compte fictif, attente de la fin du
 * chargement, page gardée sur le serveur local, refus de toute connexion hors
 * base locale. Se vérifie en lançant les commandes (docs/pratiques/voir-une-page.md,
 * docs/pratiques/captures-de-la-doc.md).
 */

import type { Browser, BrowserContext, BrowserType, LaunchOptions, Page } from 'playwright';
import {
	ACCOUNTS,
	VoirError,
	isLocalEnv,
	isSameServer,
	type AccountName,
	type DevServer
} from './logique';
import { readEnvFiles, readServerEnv } from './serveurs';

// Constantes

export const DESKTOP = { width: 1440, height: 900 };
export const NAVIGATION_TIMEOUT = 60_000;
/** Attente du calme réseau : une page qui interroge sans cesse n'est pas en faute. */
const IDLE_TIMEOUT = 10_000;
const LOGIN_TIMEOUT = 15_000;

// Functions

/**
 * Refuse si rien ne prouve que le serveur du port vise la base locale
 * (`.env.local` du worktree, aucune adresse distante ni dans ses fichiers
 * `.env` ni dans la commande qui l'a lancé).
 */
export function assertLocalBase(
	root: string,
	servers: DevServer[],
	port: number,
	refusal: string
): void {
	const serverEnv = readServerEnv(servers.find((server) => server.port === port)?.pid);
	if (serverEnv === null || !isLocalEnv(readEnvFiles(root), serverEnv))
		throw new VoirError(
			`${refusal} : rien ne prouve que le serveur de ce dossier vise la base locale ` +
				'(.env.local absent, ou une adresse de Supabase distante dans ses fichiers .env ou ' +
				'dans la commande qui l’a lancé). Jamais de connexion automatique hors base locale.'
		);
}

/** Lance le navigateur ; Playwright mis à jour sans lui : dire quoi lancer, pas une pile d'appels. */
export async function launchBrowser(
	engine: BrowserType,
	name: 'chromium' | 'webkit',
	options: LaunchOptions = {}
): Promise<Browser> {
	return engine.launch(options).catch((error: unknown) => {
		if (error instanceof Error && error.message.includes("Executable doesn't exist"))
			throw new VoirError(`Navigateur absent : pnpm exec playwright install ${name}`);
		throw error;
	});
}

/**
 * La page ne quitte pas le serveur local : une redirection vers un autre site
 * est coupée (les ressources externes d'une page locale, elles, se chargent).
 */
export async function keepOnServer(context: BrowserContext, origin: string): Promise<void> {
	await context.route('**/*', (route) => {
		const request = route.request();
		if (request.isNavigationRequest() && !isSameServer(request.url(), origin))
			return route.abort('blockedbyclient');
		return route.continue();
	});
}

/** Connexion par la page de connexion, comme un utilisateur. Rend `false` si elle est refusée. */
async function tryLogin(
	page: Page,
	origin: string,
	email: string,
	password: string
): Promise<boolean> {
	await page.goto(`${origin}/auth/login`);
	// Saisie avant l'hydratation = champs vidés ensuite : attendre la page prête.
	await page.waitForLoadState('networkidle');
	await page.locator('input[name="email"]').fill(email);
	await page.locator('input[type="password"]').fill(password);
	await page.locator('button[type="submit"]').click();
	try {
		await page.waitForURL((url) => !url.pathname.startsWith('/auth/login'), {
			timeout: LOGIN_TIMEOUT
		});
		return true;
	} catch {
		return false;
	}
}

/** Connecte le premier compte fictif qui existe dans la base locale ; rend son adresse. */
export async function login(page: Page, origin: string, name: AccountName): Promise<string> {
	for (const account of ACCOUNTS[name]) {
		if (await tryLogin(page, origin, account.email, account.password)) return account.email;
	}
	throw new VoirError(
		`Connexion refusée pour le compte ${name} (${ACCOUNTS[name].map((a) => a.email).join(', ')}) : ` +
			'la base locale a-t-elle ses comptes fictifs (pnpm db:neuf) ?'
	);
}

/** Calme réseau (10 s au plus), puis polices chargées. */
export async function waitUntilLoaded(page: Page): Promise<void> {
	try {
		await page.waitForLoadState('networkidle', { timeout: IDLE_TIMEOUT });
	} catch {
		// Page qui interroge en continu : on prend l'image quand même
	}
	await page.evaluate(() => document.fonts.ready.then(() => undefined));
}
