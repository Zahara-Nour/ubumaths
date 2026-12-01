import { sql } from './carnet';

/**
 * Décor daté de la base locale
 * ============================
 *
 * `pnpm db:seed-riche` (dans `pnpm db:neuf`) écrit un décor aux dates RELATIVES au jour du
 * remplissage : un tournoi en cours, une séance de la semaine, un parent en attente… Quelques
 * jours plus tard, ce décor a passé : la page dit vrai (« Aucun tournoi en cours »), le test
 * qui l'attend serait rouge sans que l'appli ait rien (nuit du 2026-12-01, base remplie le
 * 2026-11-23).
 *
 * Un test qui lit un tel décor vérifie D'ABORD, en base, que le décor est encore là
 * (`decorHolds`) ; sinon il se dit sauté, avec la raison et la date du remplissage
 * (`staleDecorReason`), au lieu d'un faux rouge (David, 2026-12-01). Le décor encore là, une
 * page qui ne le montre pas reste rouge.
 */

/** Jour du remplissage : la création des élèves fictifs (`eleve02@local.test`) */
export async function seedDate(): Promise<string> {
	const rows = await sql<{ day: string }>(
		`select to_char(created_at at time zone 'Europe/Paris', 'YYYY-MM-DD') as day
		   from auth.users where email = 'eleve02@local.test'`
	);
	return rows[0]?.day ?? 'date inconnue';
}

/** Vrai si la requête (une ligne, une colonne booléenne `ok`) dit que le décor est encore là */
export async function decorHolds(query: string, values: unknown[] = []): Promise<boolean> {
	const rows = await sql<{ ok: boolean }>(query, values);
	return rows[0]?.ok === true;
}

/** La raison d'un saut pour décor passé, lisible dans le bilan de la nuit */
export async function staleDecorReason(fact: string): Promise<string> {
	return `décor passé : ${fact} (base locale remplie le ${await seedDate()}) — relancer pnpm db:neuf`;
}
