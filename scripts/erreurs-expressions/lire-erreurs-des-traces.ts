/**
 * Erreurs des élèves lues dans les traces (chantier `erreurs-expressions`, lot 1)
 * ===============================================================================
 *
 * LECTURE SEULE — n'écrit jamais en base.
 *
 * Parcourt les traces de séries ratées (`skill_attempts` : Saisie, Contrôle blanc,
 * Course aux nombres) et les réponses fausses des contrôles (`test_answers`), garde
 * les cases fausses et les écrit par modèle : attendu du tirage, réponse tapée,
 * mois, type déjà reconnu (cf. `erreurs-des-traces.ts`).
 *
 * Aucun identifiant d'élève, de trace ni de copie n'est LU (colonnes non
 * demandées), donc aucun n'est écrit. Le fichier de sortie porte des réponses
 * d'élèves : le script refuse un `--out` dans le dépôt.
 *
 * Usage :
 *   pnpm tsx scripts/erreurs-expressions/lire-erreurs-des-traces.ts --out <fichier.json> [--expressions]
 *
 *   --expressions   seulement les cases qui attendent une expression (attendu avec une lettre)
 */
import { writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { argValue, createScriptClient, hasFlag } from '../relecture/common';
import {
	groupByTemplate,
	isInsideRepository,
	wrongBlanksOfControl,
	wrongBlanksOfTrace,
	type ControlAnswerRow,
	type TraceRow,
	type WrongBlank
} from './erreurs-des-traces';

/** Racine du dépôt (public) : la sortie n'y est jamais écrite */
const REPOSITORY_ROOT = resolve(import.meta.dirname, '../..');

/** Lignes par lecture (le plafond de PostgREST) */
const PAGE = 1000;

/** Modèles par lecture (l'adresse porte chaque identifiant) */
const TEMPLATE_BATCH = 100;

/** Lieux de série où l'élève tape sa réponse */
const ANSWERED_PLACES = ['typing', 'mock_test', 'number_race'];

/** Modèles affichés dans le résumé */
const SUMMARY_LENGTH = 15;

/**
 * Toutes les lignes d'une lecture paginée, jusqu'au compte exact de la base (une
 * page plus courte que prévu ne suffit pas à dire que la lecture est finie)
 */
async function readAll<T>(
	page: (
		from: number,
		to: number
	) => PromiseLike<{ data: T[] | null; error: unknown; count: number | null }>
): Promise<T[]> {
	const rows: T[] = [];
	for (;;) {
		const { data, error, count } = await page(rows.length, rows.length + PAGE - 1);
		if (error) throw error;
		rows.push(...(data ?? []));
		if ((data ?? []).length === 0 || count === null || rows.length >= count) return rows;
	}
}

async function main(): Promise<number> {
	const out = argValue('--out');
	if (!out) {
		console.error('Usage : … --out <fichier.json> [--expressions]');
		return 2;
	}
	if (isInsideRepository(out, REPOSITORY_ROOT)) {
		console.error(
			'⛔ --out dans le dépôt : la sortie porte des réponses d’élèves, écrire ailleurs.'
		);
		return 2;
	}
	const { supabase, target } = createScriptClient(false);
	console.log(`🔍 LECTURE — base ${target}`);

	// Colonnes sans identifiant d'élève ni de copie ; l'ordre (date, puis id) n'est pas lu
	const traces: TraceRow[] = await readAll((from, to) =>
		supabase
			.from('skill_attempts')
			.select(
				'template_id, success, seed, answer_parts, part_verdicts, created_at, answered_as_choice',
				{ count: 'exact' }
			)
			.eq('success', false)
			.not('template_id', 'is', null)
			.not('answer_parts', 'is', null)
			.in('place', ANSWERED_PLACES)
			.order('created_at')
			.order('id')
			.range(from, to)
	);
	const controls: ControlAnswerRow[] = await readAll((from, to) =>
		supabase
			.from('test_answers')
			.select('template_id, question_instance, user_answer, status, is_correct, created_at', {
				count: 'exact'
			})
			// Anciennes réponses : pas de statut, seulement juste ou faux
			.or('status.eq.incorrect,and(status.is.null,is_correct.eq.false)')
			.not('template_id', 'is', null)
			.order('id')
			.range(from, to)
	);

	const ids = [
		...new Set(
			[...traces, ...controls].flatMap((row) => (row.template_id ? [row.template_id] : []))
		)
	];
	const templates = new Map<string, QuestionTemplate>();
	for (let start = 0; start < ids.length; start += TEMPLATE_BATCH) {
		const { data, error } = await supabase
			.from('question_templates')
			.select('*')
			.in('id', ids.slice(start, start + TEMPLATE_BATCH));
		if (error) throw error;
		for (const line of data ?? []) templates.set(line.id, toQuestionTemplate(line));
	}

	const blanks: WrongBlank[] = [];
	let unreadable = 0;
	for (const trace of traces) {
		const template = trace.template_id ? templates.get(trace.template_id) : undefined;
		const rows = template ? wrongBlanksOfTrace(trace, template) : null;
		if (rows) blanks.push(...rows);
		else unreadable++;
	}
	for (const control of controls) {
		const rows = wrongBlanksOfControl(control);
		if (rows) blanks.push(...rows);
		else unreadable++;
	}

	const infos = new Map(
		[...templates].map(([id, t]) => [id, { title: t.title ?? '', grades: t.grades ?? [] }])
	);
	const groups = groupByTemplate(blanks, infos, { expressionsOnly: hasFlag('--expressions') });
	writeFileSync(out, JSON.stringify(groups, null, 1));

	const total = groups.reduce((n, g) => n + g.total, 0);
	const recognized = groups.reduce(
		(n, g) => n + g.errors.reduce((m, e) => m + (e.kind ? e.count : 0), 0),
		0
	);
	console.log(
		`${traces.length} trace(s) de série ratée(s) · ${controls.length} réponse(s) fausse(s) de contrôle · ` +
			`${unreadable} illisible(s)`
	);
	console.log(
		`${total} case(s) fausse(s)${hasFlag('--expressions') ? ' en expression' : ''} dans ${groups.length} modèle(s) · ` +
			`${blanks.filter((b) => b.expression).length} en expression · ${recognized} avec un type déjà reconnu`
	);
	for (const group of groups.slice(0, SUMMARY_LENGTH)) {
		console.log(`  ${String(group.total).padStart(4)}  ${group.id}  ${group.title}`);
	}
	console.log(`→ ${out} (réponses d'élèves : hors du dépôt, ne pas commiter)`);
	return 0;
}

main().then(
	(code) => process.exit(code),
	(error) => {
		console.error(error);
		process.exit(1);
	}
);
