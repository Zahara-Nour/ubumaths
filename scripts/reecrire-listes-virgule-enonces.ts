/**
 * Listes à virgule → point-virgule dans les énoncés EN BASE (ADR 0059, V345)
 * ==========================================================================
 *
 * ⚠️ SIMULATION PAR DÉFAUT : rien n'est écrit sans `--ecrire`.
 *
 * Depuis l'ADR 0059, une virgule nue entre deux chiffres d'une formule `$…$` en
 * français est décimale : `$\{1,2,3\}$` s'afficherait « {1,2,3} » serré, comme
 * un décimal. Les listes de la prod (inventaire du 2026-12-21,
 * `scripts/inventaire-virgules-enonces.ts`) passent au « ; », convention
 * française : `$\{1;2;3\}$`, `$(1;6)$`, `$[0;1)$`. Le « ; » s'affiche déjà bien
 * avec le code en prod : ce script se lance AVANT le `deploy:prod` qui livre le
 * rendu de l'ADR 0059.
 *
 * Remplacements EXACTS de formules `$…$` entières, comptés : un décompte qui
 * diffère de l'inventaire arrête le script avant toute écriture. Sauvegarde
 * (`data/migration-output/backups/`), écriture seulement si `updated_at` n'a pas
 * bougé depuis la lecture, relecture champ par champ, idempotent.
 *
 * Usage :
 *   pnpm exec tsx --env-file=.env scripts/reecrire-listes-virgule-enonces.ts            (simulation)
 *   pnpm exec tsx --env-file=.env scripts/reecrire-listes-virgule-enonces.ts --ecrire   (écrit)
 */
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import type { Json } from '#lib/types/database.ts';
import { createScriptClient, hasFlag } from './relecture/common';

// ============================================================================
// TYPES
// ============================================================================

type Table = 'exercise_versions' | 'question_templates';

interface Target {
	readonly table: Table;
	readonly id: string;
	/** Formule `$…$` entière → sa réécriture, et le nombre d'occurrences attendu */
	readonly formulas: readonly (readonly [string, string, number])[];
}

type Row = Record<string, unknown> & { id: string; updated_at: string | null };

// ============================================================================
// CONSTANTS
// ============================================================================

const BACKUP_DIR = 'data/migration-output/backups';
const FIELDS = ['variations', 'shared'] as const;

/** L'inventaire de prod du 2026-12-21 (les `f(0,31)` des sujets de bac sont des décimaux) */
const TARGETS: readonly Target[] = [
	// exercice « Deux dés : somme et produit »
	{
		table: 'exercise_versions',
		id: 'ff42def8-f6ef-4b10-aa2b-145f8ed93185',
		formulas: [
			['$(1,6)$', '$(1;6)$', 1],
			['$(6,1)$', '$(6;1)$', 1],
			['$(2,3)$', '$(2;3)$', 1],
			['$(3,2)$', '$(3;2)$', 1],
			['$(2,6)$', '$(2;6)$', 1],
			['$(6,2)$', '$(6;2)$', 1],
			['$(3,4)$', '$(3;4)$', 1],
			['$(4,3)$', '$(4;3)$', 1],
			['$(1,4)$', '$(1;4)$', 1],
			['$(4,1)$', '$(4;1)$', 1]
		]
	},
	// exercice « Vocabulaire des probabilités »
	{
		table: 'exercise_versions',
		id: 'cbf17f1a-7cb0-4402-b7ef-7c179316b6cd',
		formulas: [
			['$\\Omega=\\{1,2,3,4,5,6\\}$', '$\\Omega=\\{1;2;3;4;5;6\\}$', 2],
			['$A=\\{2,4,6\\}$', '$A=\\{2;4;6\\}$', 2],
			['$B=\\{4,5,6\\}$', '$B=\\{4;5;6\\}$', 2],
			['$\\overline{A}=\\{1,3,5\\}$', '$\\overline{A}=\\{1;3;5\\}$', 2],
			['$A\\cap B=\\{4,6\\}$', '$A\\cap B=\\{4;6\\}$', 2],
			['$A\\cup B=\\{2,4,5,6\\}$', '$A\\cup B=\\{2;4;5;6\\}$', 2]
		]
	},
	// exercice « Notations et vocabulaire »
	{
		table: 'exercise_versions',
		id: 'd3d76852-66c4-4844-a84e-53ff0659e750',
		formulas: [['$\\Omega=\\{1,2,3,4,5,6\\}$', '$\\Omega=\\{1;2;3;4;5;6\\}$', 1]]
	},
	// exercice « Simuler et estimer une espérance »
	{
		table: 'exercise_versions',
		id: '291d7806-42c5-4d74-97ed-d7f952e2f165',
		formulas: [['$[0,1)$', '$[0;1)$', 3]]
	},
	// exercice « Déterminer une loi »
	{
		table: 'exercise_versions',
		id: '3a1a4f6a-9665-447d-b262-d77e35bb9acf',
		formulas: [
			['$(1,1)$', '$(1;1)$', 1],
			['$(1,2)$', '$(1;2)$', 1],
			['$(1,3)$', '$(1;3)$', 1],
			['$(1,4)$', '$(1;4)$', 1],
			['$(1,5)$', '$(1;5)$', 1],
			['$(1,6)$', '$(1;6)$', 1]
		]
	},
	// modèle « Entiers naturels, entiers relatifs »
	{
		table: 'question_templates',
		id: 'be39c27d-41f6-41ba-821d-70c25dd50a5e',
		formulas: [['$\\ldots,-2,-1,0,1,2,\\ldots$', '$\\ldots;-2;-1;0;1;2;\\ldots$', 3]]
	}
];

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Les occurrences comptées par règle */
function rewrite(value: unknown, target: Target, counts: number[]): unknown {
	if (typeof value === 'string') {
		let text = value;
		target.formulas.forEach(([before, after], index) => {
			const found = text.split(before).length - 1;
			if (found === 0) return;
			counts[index] += found;
			text = text.split(before).join(after);
		});
		return text;
	}
	if (Array.isArray(value)) return value.map((item) => rewrite(item, target, counts));
	if (value !== null && typeof value === 'object') {
		return Object.fromEntries(
			Object.entries(value).map(([key, item]) => [key, rewrite(item, target, counts)])
		);
	}
	return value;
}

// ============================================================================
// MAIN
// ============================================================================

const write = hasFlag('--ecrire');
const { supabase, target: base } = createScriptClient(write);
console.log(`Base : ${base} · ${write ? 'ÉCRITURE' : 'simulation'}`);

const planned: { target: Target; row: Row; update: Record<string, Json> }[] = [];
let done = 0;
for (const target of TARGETS) {
	const { data, error } = await supabase
		.from(target.table)
		.select(['id', 'updated_at', ...FIELDS].join(', '))
		.eq('id', target.id)
		.maybeSingle();
	if (error) throw error;
	if (!data) throw new Error(`${target.table} ${target.id} : introuvable`);
	const row = data as unknown as Row;
	const counts = target.formulas.map(() => 0);
	const update: Record<string, Json> = {};
	for (const field of FIELDS) {
		const after = rewrite(row[field], target, counts);
		if (!isDeepStrictEqual(after, row[field])) update[field] = after as Json;
	}
	const total = counts.reduce((sum, n) => sum + n, 0);
	if (total === 0) {
		console.log(`= ${target.id.slice(0, 8)} déjà réécrit`);
		done++;
		continue;
	}
	target.formulas.forEach(([before, after, expected], index) => {
		console.log(`  ${target.id.slice(0, 8)} « ${before} » → « ${after} » : ${counts[index]}`);
		if (counts[index] !== expected) {
			throw new Error(
				`${target.id} : « ${before} » trouvé ${counts[index]} fois, ${expected} attendu(s)`
			);
		}
	});
	planned.push({ target, row, update });
}
console.log(
	`${planned.length} ligne(s) à réécrire, ${done} déjà réécrite(s), sur ${TARGETS.length}`
);

if (write && planned.length > 0) {
	mkdirSync(BACKUP_DIR, { recursive: true });
	const stamp = new Date().toISOString().replace(/[:.]/g, '-');
	const backup = join(BACKUP_DIR, `listes-virgule-${stamp}.json`);
	writeFileSync(
		backup,
		JSON.stringify(
			planned.map(({ target, row }) => ({ table: target.table, row })),
			null,
			2
		)
	);
	console.log(`Sauvegarde : ${backup}`);

	for (const { target, row, update } of planned) {
		const query = supabase.from(target.table).update(update).eq('id', row.id);
		// Ligne modifiée depuis la lecture : rien n'est écrasé (0 ligne, arrêt ci-dessous)
		const { data, error } = await (
			row.updated_at === null
				? query.is('updated_at', null)
				: query.eq('updated_at', row.updated_at)
		).select(['id', ...FIELDS].join(', '));
		if (error) throw error;
		// Zéro ligne : modifiée depuis la lecture (ou refus RLS, silencieux)
		if (!data || data.length !== 1) {
			throw new Error(`${row.id} : ${data?.length ?? 0} ligne(s) écrite(s) ; relancer le script`);
		}
		const written = data[0] as unknown as Row;
		for (const field of FIELDS) {
			const expected = field in update ? update[field] : row[field];
			if (!isDeepStrictEqual(written[field], expected)) {
				throw new Error(`${row.id} : ${field} relu différent de l'écriture`);
			}
		}
		console.log(`✅ ${target.table} ${row.id.slice(0, 8)} réécrit`);
	}
}
