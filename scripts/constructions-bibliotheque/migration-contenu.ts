/**
 * Migration de contenu des constructions classiques (chantier constructions-bibliotheque)
 * ======================================================================================
 *
 * Décision de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md § 6) :
 * les constructions de la bibliothèque arrivent en prod par une migration, comme les
 * modèles de questions, EN BROUILLON (`is_public = false`) ; David les publie une par une
 * dans l'éditeur.
 *
 * Source : `src/lib/constructions-library/classiques.ts`. Le SQL est rejouable : identifiants
 * fixes, `on conflict (id) do nothing` (une construction déjà retouchée par le prof n'est
 * jamais écrasée).
 *
 * Usage :
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts <fichier.sql>   # écrit
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts                # affiche
 *
 * `scripts/__tests__/constructions-bibliotheque-migration.test.ts` vérifie que la migration
 * commitée est bien celle que ce script génère.
 */

import { writeFileSync } from 'node:fs';
import {
	CLASSIC_CONSTRUCTIONS,
	type ClassicConstruction
} from '../../src/lib/constructions-library/classiques.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const DOLLAR_TAG = '$dsl$';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Littéral SQL entre apostrophes (les apostrophes sont doublées). */
function quote(value: string): string {
	return `'${value.replaceAll("'", "''")}'`;
}

/** Script entre dollars : aucun échappement, lisible tel quel dans la migration. */
function dollarQuote(value: string): string {
	if (value.includes(DOLLAR_TAG)) {
		throw new Error(`Un script contient ${DOLLAR_TAG} : changer de délimiteur.`);
	}
	return `${DOLLAR_TAG}${value}${DOLLAR_TAG}`;
}

function valuesRow(c: ClassicConstruction): string {
	return [
		`\t(${quote(c.id)}, ${quote(c.title)},`,
		`\t\t${quote(c.description)},`,
		`\t\t'dsl', ${dollarQuote(c.dsl)},`,
		`\t\t'{}'::jsonb, false, ${quote(c.grade)}, ${c.group === null ? 'null' : quote(c.group)}, ${c.rank})`
	].join('\n');
}

/** Le texte complet de la migration. */
export function buildMigration(constructions: readonly ClassicConstruction[]): string {
	const ids = constructions.map((c) => `--   ${quote(c.id)}`).join(',\n');
	const sommaire = constructions
		.map((c) => `--   ${String(c.rank).padStart(3)} ${c.grade.padEnd(3)} « ${c.title} »`)
		.join('\n');
	return `-- ============================================================================
-- Bibliothèque de constructions : ${constructions.length} constructions classiques, EN BROUILLON
-- ============================================================================
-- Chantier constructions-bibliotheque, PR 2 du lot 1 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 4 et § 6).
--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/classiques.ts — ne pas éditer à la main.
--
-- Rang, niveau, titre :
${sommaire}
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change. Les lignes sont des BROUILLONS (is_public = false) : lues
-- par le prof seul, comme tout brouillon ; personne ne gagne d'accès. Le prof les
-- publie une par une dans l'éditeur (décision de David, 2026-12-09). Aucune donnée d'élève.
--
-- ── ADDITIVE ET REJOUABLE ───────────────────────────────────────────────────
-- Insertion seule. Identifiants fixes et « on conflict (id) do nothing » : rejouée,
-- elle n'ajoute rien et n'écrase jamais une construction que le prof a retouchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- ⚠️ Supprime ces constructions, même publiées ou retouchées depuis par le prof.
-- delete from public.constructions where id in (
${ids}
-- );
-- ============================================================================

insert into public.constructions
	(id, title, description, format, dsl_script, script, is_public, grade, group_label, rank)
values
${constructions.map(valuesRow).join(',\n')}
on conflict (id) do nothing;
`;
}

// ============================================================================
// EXÉCUTION
// ============================================================================

if (import.meta.url === `file://${process.argv[1]}`) {
	const sql = buildMigration(CLASSIC_CONSTRUCTIONS);
	const target = process.argv[2];
	if (target) {
		writeFileSync(target, sql);
		console.log(`✅ ${CLASSIC_CONSTRUCTIONS.length} constructions écrites dans ${target}`);
	} else {
		process.stdout.write(sql);
	}
}
