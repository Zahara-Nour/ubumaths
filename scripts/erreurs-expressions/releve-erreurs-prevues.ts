/**
 * Relevé des erreurs prévues qui portent sur une expression (chantier `erreurs-expressions`)
 * =========================================================================================
 *
 * LECTURE SEULE — n'écrit jamais en base.
 *
 * Tire une instance par variation de chaque modèle qui porte des erreurs prévues, et
 * écrit pour chaque case : l'attendu résolu, chaque erreur prévue résolue et son nom.
 * Une case est « en expression » quand son attendu résolu garde une lettre (hors
 * commandes LaTeX et texte).
 *
 * Usage :
 *   pnpm tsx scripts/erreurs-expressions/releve-erreurs-prevues.ts --out <fichier.json>
 */
import { writeFileSync } from 'node:fs';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import type { Tables } from '#lib/types/database.ts';
import { argValue, createScriptClient } from '../relecture/common';

interface Row {
	id: string;
	title: string;
	grades: unknown;
	status: string;
	variation: number;
	statement: string;
	expected: string;
	expression: boolean;
	errors: { label?: string; answer: string; message: string }[];
}

/** Lignes par lecture (le plafond de PostgREST) */
const PAGE = 1000;
const SEED = 12345;

/** L'écriture garde-t-elle une lettre, une fois retirés commandes LaTeX et texte ? */
function hasLetter(latex: string): boolean {
	const bare = latex
		.replace(/\\(?:text|mathrm|operatorname)\{[^}]*\}/g, '')
		.replace(/\\[a-zA-Z]+/g, '');
	return /[a-zA-Z]/.test(bare);
}

async function main(): Promise<number> {
	const out = argValue('--out');
	if (!out) {
		console.error('Usage : … --out <fichier.json>');
		return 2;
	}
	const { supabase, target } = createScriptClient(false);
	console.log(`🔍 LECTURE — base ${target}`);

	const data: Tables<'question_templates'>[] = [];
	for (let debut = 0; ; debut += PAGE) {
		const { data: page, error } = await supabase
			.from('question_templates')
			.select('*')
			.order('id')
			.range(debut, debut + PAGE - 1);
		if (error) throw error;
		data.push(...(page ?? []));
		if ((page ?? []).length < PAGE) break;
	}

	const rows: Row[] = [];
	let failures = 0;
	/** Modèles publiés dont une case au moins attend une expression, avec ou sans erreurs prévues */
	const expressionTemplates = new Set<string>();
	for (const line of data) {
		const template = toQuestionTemplate(line) as QuestionTemplate;
		const variations = template.variations ?? [];
		variations.forEach((variation, index) => {
			const result = generateInstance({ ...template, variations: [variation] }, SEED);
			if (!result.success || !result.instance) {
				failures++;
				return;
			}
			const instance = result.instance;
			const expectsExpression = (instance.blanks ?? []).some(
				(blank) =>
					blank.type === 'math' && hasLetter(blank.expectedAnswerLatex ?? blank.expectedAnswer)
			);
			if (expectsExpression && line.status === 'published') expressionTemplates.add(line.id);
			for (const blank of instance.blanks ?? []) {
				if (!blank.expectedErrors?.length) continue;
				const expected = blank.expectedAnswerLatex ?? blank.expectedAnswer;
				rows.push({
					id: line.id.slice(0, 8),
					title: line.title ?? '',
					grades: line.grades,
					status: line.status ?? '',
					variation: index,
					statement: String(instance.statement).slice(0, 300),
					expected,
					expression: blank.type === 'math' && hasLetter(expected),
					errors: blank.expectedErrors.map((error) => ({
						label: error.label,
						answer: error.answerLatex || error.answer,
						message: error.message
					}))
				});
			}
		});
	}

	writeFileSync(out, JSON.stringify(rows, null, 1));
	const expr = rows.filter((row) => row.expression);
	console.log(
		`${data.length} modèles lus · ${rows.length} cases avec erreurs prévues (${new Set(rows.map((r) => r.id)).size} modèles) · ` +
			`${expr.length} en expression (${new Set(expr.map((r) => r.id)).size} modèles, ` +
			`${expr.reduce((n, r) => n + r.errors.length, 0)} erreurs) · ${failures} tirage(s) en échec`
	);
	console.log(`${expressionTemplates.size} modèles publiés attendent une expression dans une case`);
	return 0;
}

main().then(
	(code) => process.exit(code),
	(error) => {
		console.error(error);
		process.exit(1);
	}
);
