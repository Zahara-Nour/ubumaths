/**
 * Défaire, dans la transaction d'un test, les migrations de données POSTÉRIEURES à celle qu'il rejoue
 * ===================================================================================================
 *
 * Le test d'une ancienne migration rejoue son rollback sur la base locale, qui porte aussi les
 * migrations venues après elle. Quand l'une d'elles s'appuie sur ce que l'ancienne a créé (un point
 * rangé sur une sous-notion créée par le nettoyage de l'arbre, par exemple), l'ancien rollback refuse,
 * à juste titre. Le test joue donc d'abord le rollback documenté de ces migrations postérieures, dans
 * la même transaction (qu'il annule ensuite) : il retrouve l'état que son rollback attend.
 */
import type { Client } from 'pg';
import { extractRollback } from './migration-rollback';

/** La passe des points du lycée (étape a). */
export const PASSE_LYCEE = 'supabase/migrations/20261022180000_passe_points_lycee.sql';
/** Libellés et points neufs de la passe lycée (étape e, PR 2), venus après l'étape a. */
export const PASSE_LYCEE_LIBELLES =
	'supabase/migrations/20261023220000_passe_lycee_libelles_points.sql';
/** Sous-notion « Statistiques > Représenter des données > choisir une représentation » (5-079) et lot 6 de la 5e. */
export const QUESTIONS_5_LOT6 =
	'supabase/migrations/20261101190200_questions_5_lot6_rangement_tags.sql';
/** Sous-notions « limites usuelles » (×2) et « Limites de suites > croissances comparées », lot 2 de terminale spé. */
export const QUESTIONS_TSPE_LOT2 =
	'supabase/migrations/20261101224702_questions_tspe_lot2_rangement_tags.sql';
/** Sous-notion « Algorithmique > Variables et instructions > blocs personnalisés » (3-050), lots 7 et 8 de la 3e. */
export const QUESTIONS_3_LOTS7_8 =
	'supabase/migrations/20261102070008_questions_3_lots7_8_rangement_tags.sql';
/** Sous-notions « Généralités sur les suites > sommes de termes » et « Modèles d'évolution > emprunt », lot 5 de 1re spé. */
export const QUESTIONS_1SPE_APPRO5 =
	'supabase/migrations/20261103233226_questions_1spe_approfondissements_5_rangement_tags.sql';
/** Sous-notion « Géométrie > Géométrie repérée > parabole », lot 8 de 1re spé. */
export const QUESTIONS_1SPE_APPRO8 =
	'supabase/migrations/20261105195513_questions_1spe_approfondissements_8_rangement_tags.sql';
/** Point 2-496 (automatismes de 2de, rang 51 : les points de 2de suivants descendent d'un rang), chantier automatismes-1spe. */
export const AUTOMATISMES_1SPE_POINT_2_496 =
	'supabase/migrations/20261106162749_automatismes_1spe_point_application_numerique.sql';
/** Sous-notion « Suites > Suites récurrentes > récurrence linéaire d'ordre 2 », lot 11 de terminale spé (approfondissements). */
export const QUESTIONS_TSPE_APPRO11 =
	'supabase/migrations/20261114021510_questions_tspe_approfondissements_11_rangement_tags.sql';
/** Sous-notion « Probabilités > Autres lois > loi de Poisson », lot 15 de terminale spé (approfondissements). */
export const QUESTIONS_TSPE_APPRO15 =
	'supabase/migrations/20261114111511_questions_tspe_approfondissements_15_rangement_tags.sql';
/** Sous-notion « Grandeurs et mesures > Aires > aires sur quadrillage », lot 8b du CM1. */
export const QUESTIONS_CM1_LOT8B =
	'supabase/migrations/20261118071618_questions_cm1_lot8b_rangement_tags.sql';
/** Notion « Géométrie > Agrandissement et réduction », chantier idees-3e-thales. */
export const NOTION_AGRANDISSEMENT =
	'supabase/migrations/20261127110709_notion_agrandissement_et_reduction.sql';
/** Points 2-497 à 2-500, automatismes de probabilités de 2de, chantier idees-2de-probabilites. */
export const POINTS_2DE_PROBABILITES =
	'supabase/migrations/20261129104855_idees_2de_probabilites_points_automatismes.sql';
/** Points 2-501 à 2-503 et 1SPE-438, renvois du bloc « calcul », chantier automatismes-lycee-calcul. */
export const AUTOMATISMES_LYCEE_CALCUL =
	'supabase/migrations/20261130101520_automatismes_lycee_calcul_points_et_renvois.sql';
/** Renvoi 2-375 du bloc « proportions et pourcentages », chantier automatismes-lycee-proportions. */
export const AUTOMATISMES_LYCEE_PROPORTIONS =
	'supabase/migrations/20261130192051_automatismes_lycee_proportions_renvoi.sql';
/** Renvois 2-366, 2-368, 2-478 du bloc « évolutions et variations », chantier automatismes-lycee-evolutions. */
export const AUTOMATISMES_LYCEE_EVOLUTIONS =
	'supabase/migrations/20261201005115_automatismes_lycee_evolutions_renvois.sql';
/** Renvois 2-338, 2-453, 2-350, 2-473, 2-439, 2-442 du bloc « fonctions », chantier automatismes-lycee-fonctions. */
export const AUTOMATISMES_LYCEE_FONCTIONS =
	'supabase/migrations/20261201100514_automatismes_lycee_fonctions_renvois.sql';
/** Renvois 2-249, 2-250 du bloc « géométrie », chantier automatismes-lycee-geometrie. */
export const AUTOMATISMES_LYCEE_GEOMETRIE =
	'supabase/migrations/20261201143242_automatismes_lycee_geometrie_renvois.sql';
/** Renvois 2-371, 2-479 du bloc « statistiques », chantier automatismes-lycee-statistiques. */
export const AUTOMATISMES_LYCEE_STATISTIQUES =
	'supabase/migrations/20261201191229_automatismes_lycee_statistiques_renvois.sql';
/** Renvois 1SPE-340, 4-049, 2-390, 2-383 du bloc « probabilités », chantier automatismes-lycee-probabilites. */
export const AUTOMATISMES_LYCEE_PROBABILITES =
	'supabase/migrations/20261201233723_automatismes_lycee_probabilites_renvois.sql';
/** Points TCOMP-221, 334-338 sur « limites usuelles », 354 sur « positivité et inégalités », chantier questions-tcomp (lot 0b). */
export const QUESTIONS_TCOMP_0B =
	'supabase/migrations/20261211102140_questions_tcomp_0b_points_et_retags.sql';
/** Points 1GEN-065 à 067 (probabilité conditionnelle), les suivants de 1_GEN glissent : écart D56. */
export const POINTS_1GEN_PROBABILITES_CONDITIONNELLES =
	'supabase/migrations/20261220085603_points_1gen_probabilites_conditionnelles.sql';
/**
 * « Algèbre > Calcul littéral > écriture simplifiée » fusionnée dans « réduction » (archivée), point
 * 3-012 re-rattaché à « réduction », chantier series-5e-calcul-litteral.
 */
export const FUSION_ECRITURE_SIMPLIFIEE =
	'supabase/migrations/20261221081901_questions_5_calcul_litteral_rangement_fusion_ecriture_simplifiee.sql';
/**
 * Retrait de `exercises.topic`, `exercises.grades` et `exercise_classifications.is_primary` (ADR 0058) :
 * les migrations de rangement antérieures écrivent encore `is_primary`.
 */
export const RETRAIT_ANCIENS_CHAMPS =
	'supabase/migrations/20261224174100_exercices_retrait_anciens_champs.sql';
/**
 * Retrait de la colonne vide `exercises.variables` (écart L247) : les rollbacks antérieurs remettent
 * des fonctions qui la lisent.
 */
export const RETRAIT_COLONNE_VARIABLES =
	'supabase/migrations/20261225070839_exercices_retrait_colonne_variables.sql';
/**
 * Du plus récent au plus ancien. Une migration qui change l'arbre APRÈS coup (nœud archivé, point
 * re-rattaché) va AUSSI dans `TREE_CHANGES` (plus bas), pour les tests qui rejouent une migration
 * plus ancienne.
 */
const LATER = [
	RETRAIT_COLONNE_VARIABLES,
	RETRAIT_ANCIENS_CHAMPS,
	FUSION_ECRITURE_SIMPLIFIEE,
	POINTS_1GEN_PROBABILITES_CONDITIONNELLES,
	QUESTIONS_TCOMP_0B,
	AUTOMATISMES_LYCEE_PROBABILITES,
	AUTOMATISMES_LYCEE_STATISTIQUES,
	AUTOMATISMES_LYCEE_GEOMETRIE,
	AUTOMATISMES_LYCEE_FONCTIONS,
	AUTOMATISMES_LYCEE_EVOLUTIONS,
	AUTOMATISMES_LYCEE_PROPORTIONS,
	AUTOMATISMES_LYCEE_CALCUL,
	POINTS_2DE_PROBABILITES,
	NOTION_AGRANDISSEMENT,
	QUESTIONS_CM1_LOT8B,
	QUESTIONS_TSPE_APPRO15,
	QUESTIONS_TSPE_APPRO11,
	AUTOMATISMES_1SPE_POINT_2_496,
	QUESTIONS_1SPE_APPRO8,
	QUESTIONS_1SPE_APPRO5,
	QUESTIONS_3_LOTS7_8,
	QUESTIONS_TSPE_LOT2,
	QUESTIONS_5_LOT6,
	PASSE_LYCEE_LIBELLES,
	PASSE_LYCEE
];

/** Défait les migrations postérieures à `after` (toutes si absent), de la plus récente à la plus ancienne. */
export async function undoLaterMigrations(pg: Client, after?: string): Promise<void> {
	const end = after ? LATER.indexOf(after) : LATER.length;
	if (end < 0) throw new Error(`migration inconnue de LATER : ${after}`);
	for (const migration of LATER.slice(0, end)) {
		await pg.query(extractRollback(migration));
	}
}

/**
 * Migrations qui changent l'arbre APRÈS coup (nœud archivé, point re-rattaché), dans l'ordre
 * chronologique, et celle qui retire les colonnes que les rangements d'exercices écrivaient. La pile
 * de test les porte toutes : le test d'une migration plus ANCIENNE ne retrouverait plus le nœud, le
 * point ou la colonne de son époque. Chacune doit avoir un rollback qui passe sur
 * une base sans les contenus (forme de la CI), prouvé par son propre test. Chacune va AUSSI dans
 * `LATER` (plus haut), pour les tests qui défont toutes les migrations postérieures.
 */
const TREE_CHANGES = [FUSION_ECRITURE_SIMPLIFIEE, RETRAIT_ANCIENS_CHAMPS];

/**
 * Horodatage (14 chiffres) d'une migration ; `null` hors de `supabase/migrations/` (migration
 * synthétique d'un test). Un chemin de `supabase/migrations/` sans horodatage reconnu lève : il ne
 * doit pas passer en silence pour une migration synthétique.
 */
function timestampOf(migration: string): string | null {
	if (!migration.includes('supabase/migrations')) return null;
	const match = /^supabase\/migrations\/(\d{14})_[^/]+\.sql$/.exec(migration);
	if (!match) throw new Error(`migration sans horodatage reconnu : ${migration}`);
	return match[1];
}

/**
 * Remet l'arbre dans l'état de l'époque de `migration`, dans la transaction ouverte (que le test
 * annule) : joue, de la plus récente à la plus ancienne, le rollback documenté des migrations de
 * `TREE_CHANGES` POSTÉRIEURES à elle. Migration hors de `supabase/migrations/` (synthétique) ou
 * plus récente : rien.
 */
export async function treeOfItsTime(pg: Client, migration: string): Promise<void> {
	const own = timestampOf(migration);
	if (own === null) return;
	const later = TREE_CHANGES.filter((m) => {
		const theirs = timestampOf(m);
		if (theirs === null) throw new Error(`TREE_CHANGES hors de supabase/migrations : ${m}`);
		return theirs > own;
	});
	for (const m of [...later].reverse()) await pg.query(extractRollback(m));
}
