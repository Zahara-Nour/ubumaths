/**
 * Inventaire des formules `$…$` à virgule nue entre deux chiffres (LECTURE SEULE)
 * ==============================================================================
 *
 * ADR 0059 (V345) : en français, une virgule nue entre deux chiffres d'une formule
 * d'énoncé est décimale. Une liste écrite à la virgule (`\{1,2,3\}`, `(1,6)`,
 * `[0,1)`) s'affiche donc serrée : elle s'écrit au « ; ». Ce script relève, dans
 * la base de `.env`, les formules concernées et sépare les listes probables des
 * décimaux. Il n'écrit rien.
 *
 * Usage : pnpm exec tsx --env-file=.env scripts/inventaire-virgules-enonces.ts
 */
import { createScriptClient } from './relecture/common';

// ============================================================================
// TYPES
// ============================================================================

interface Source {
	readonly table: 'exercise_versions' | 'question_templates';
	readonly fields: readonly string[];
	readonly label: string;
}

interface Hit {
	readonly table: string;
	readonly id: string;
	readonly title: string;
	readonly formula: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SOURCES: readonly Source[] = [
	{ table: 'exercise_versions', fields: ['variations', 'shared'], label: 'exercice' },
	{ table: 'question_templates', fields: ['variations', 'shared'], label: 'modèle' }
];

/** Formule `$…$` ou `$$…$$` */
const FORMULA = /\$\$?([^$]+)\$\$?/g;

/** Virgule nue entre deux chiffres */
const BARE_COMMA = /\d,\d/;

/** Liste probable : ensemble `\{…,…\}`, couple ou intervalle de nombres, suite `1,2,3` */
const LIST_PATTERNS = [
	/\\\{[^}]*\d,\d/,
	/[([\]]\s*-?\d+(?:[.,]\d+)?\s*,\s*-?\d+(?:[.,]\d+)?\s*[)\][]/,
	/\d,\d+,\d/
];

// ============================================================================
// FONCTIONS
// ============================================================================

function formulasOf(value: unknown): string[] {
	const text = JSON.stringify(value ?? null)
		.replace(/\\\\/g, '\\')
		.replace(/\\n/g, '\n');
	return [...text.matchAll(FORMULA)].map((m) => m[1]).filter((f) => BARE_COMMA.test(f));
}

const isList = (formula: string): boolean => LIST_PATTERNS.some((p) => p.test(formula));

async function main(): Promise<void> {
	const { supabase, target } = createScriptClient(false);
	console.log(`Base lue : ${target} (lecture seule)\n`);
	const lists: Hit[] = [];
	let decimals = 0;

	for (const source of SOURCES) {
		const select =
			source.table === 'exercise_versions'
				? 'id, variations, shared, exercises(title)'
				: 'id, variations, shared, title';
		const { data, error } = await supabase.from(source.table).select(select);
		if (error) throw new Error(`${source.table} : ${error.message}`);
		for (const row of (data ?? []) as unknown as Record<string, unknown>[]) {
			const title =
				source.table === 'exercise_versions'
					? String((row.exercises as { title?: string } | null)?.title ?? '?')
					: String(row.title ?? '?');
			for (const field of source.fields) {
				for (const formula of formulasOf(row[field])) {
					if (isList(formula)) {
						lists.push({ table: source.label, id: String(row.id), title, formula });
					} else {
						decimals++;
						if (process.argv.includes('--decimaux'))
							console.log(`  décimal « ${title} » : $${formula}$`);
					}
				}
			}
		}
	}

	console.log(`Formules décimales (rien à faire, le rendu les lit) : ${decimals}`);
	console.log(`Listes probables à écrire au « ; » : ${lists.length}\n`);
	for (const hit of lists) {
		console.log(`- ${hit.table} « ${hit.title} » (${hit.id}) : $${hit.formula}$`);
	}
}

main().catch((error: unknown) => {
	console.error(error instanceof Error ? error.message : error);
	process.exit(1);
});
