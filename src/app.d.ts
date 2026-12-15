// See https://svelte.dev/docs/kit/types#app.d.ts
// for information about these interfaces
import type { SupabaseClient, User } from '@supabase/supabase-js';
import { type MathfieldElementAttributes } from 'mathlive';
import type { Profile } from '#lib/types/database-helpers.ts';
import type { Database } from '#lib/types/database.ts';

declare global {
	namespace App {
		interface Error {
			message: string;
			/**
			 * Détail technique d'une erreur inattendue côté client (message d'origine et
			 * début de pile), replié sous « Détails techniques » par la page d'erreur :
			 * utile pour déboguer d'après une capture d'écran, sans l'imposer à l'élève.
			 */
			detail?: string;
			/**
			 * `fetch` sans réponse (coupure réseau) : posé par `handleError` côté client.
			 * La page d'erreur dit « Connexion perdue » au lieu de « 500 », et le
			 * `enhance` du projet garde la page et la saisie (`#lib/utils/connexion-perdue.ts`).
			 */
			connexionPerdue?: true;
		}
		interface Locals {
			supabase: SupabaseClient<Database>;
			/** `unavailable` : serveur d'authentification injoignable, la session n'est pas jugée */
			safeGetSession: () => Promise<{ user: User | null; unavailable?: boolean }>;
			user: User | null;
			profile: Profile | null;
			requestId: string;
			/**
			 * Admin-scoped Supabase client, present only when the request carries a
			 * valid admin elevation (Pattern 2). Queries through this client run with
			 * RLS evaluated as `auth.uid() = <admin>`. Set by adminElevationHandle.
			 */
			adminSupabase?: SupabaseClient<Database>;
			/**
			 * Admin elevation state for this request. `null`/absent → not elevated.
			 * `expiresAt` is a Unix epoch in milliseconds. Set by adminElevationHandle.
			 */
			adminElevation?: { active: boolean; adminUserId: string; expiresAt: number } | null;
		}
		interface PageData {
			user: User | null;
			profile: Profile | null;
		}
		// interface PageState {}
		// interface Platform {}
	}
}

// eslint-disable-next-line @typescript-eslint/no-unused-vars
declare namespace svelteHTML {
	interface IntrinsicElements {
		'math-field': MathfieldElementAttributes;
	}
}

export {};
