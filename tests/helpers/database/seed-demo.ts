/**
 * Question de démonstration du seed local, à retirer avant un rejeu de migration de données
 * ========================================================================================
 *
 * `supabase/seed/dev_question_demo.sql` crée, dans toute pile locale (celle des tests
 * comprise), un modèle déjà rangé dans l'arbre des notions. La migration
 * `20261011200000_rangements_modeles_exercices` refuse de remplir s'il existe déjà un
 * rangement (« rangements déjà présents ») : un test qui la rejoue retire d'abord ce
 * modèle, dans sa transaction annulée (écart L196, qui a remis le seed en marche).
 */
import type { Client } from 'pg';

/** Le modèle de démonstration du seed (identifiant figé dans `dev_question_demo.sql`) */
export const SEED_DEMO_TEMPLATE_ID = '55555555-5555-4555-8555-555555555555';

/** Retire le modèle de démonstration (à appeler dans une transaction annulée ensuite). */
export async function removeSeedDemoTemplate(pg: Client): Promise<void> {
	await pg.query('delete from public.question_templates where id = $1', [SEED_DEMO_TEMPLATE_ID]);
}
