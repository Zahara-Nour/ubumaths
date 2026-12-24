import { execFileSync } from 'node:child_process';
import { expect, test } from '@playwright/test';
import { sql } from './helpers/carnet';
import {
	createExercise,
	createWorksheet,
	pdfToPng,
	savePdf,
	TEACHER_ID,
	type FicheExercise
} from './helpers/fiches';
import { gotoSettled } from './helpers/pages';

/**
 * Le sens de `AB` dans le PDF d'une fiche ouverte par le lien du cahier (M82) — base LOCALE
 * =========================================================================================
 *
 * `~AB/2~` : une fraction « AB sur 2 » pour une longueur, « A fois B sur 2 » dans un exercice de
 * matrices. Classe, séance, jeton, fiche et exercices sont créés ici, et retirés à la fin.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

/** Les groupes de lettres des FORMULES (italique mathématique, `𝐴`), triés ; ni titres ni texte */
function formulaLetters(pdf: string): string[] {
	const xml = execFileSync('pdftotext', ['-bbox', pdf, '-'], { encoding: 'utf8' });
	return [...xml.matchAll(/<word [^>]*>([^<]*)<\/word>/g)]
		.map((match) => match[1])
		.filter((word) => /^[\u{1D400}-\u{1D7FF}]+$/u.test(word))
		.map((word) => word.normalize('NFKC'))
		.filter((word) => /^[A-Z]+$/.test(word))
		.sort();
}

test('exercice de matrices : AB est un produit, ailleurs une longueur', async ({
	page
}, testInfo) => {
	test.setTimeout(180_000);
	const tag = `${testInfo.project.name}-${testInfo.workerIndex}-${Date.now()}`;
	const token = `verifsab${tag}`.replace(/[^a-zA-Z0-9]/g, '').slice(0, 60);
	const exercises: FicheExercise[] = [];
	let worksheetId: string | null = null;
	let classId: string | null = null;
	try {
		exercises.push(await createExercise(`Verifs AB produit ${tag}`, 'Produit ~AB/2~ fin.', null));
		exercises.push(await createExercise(`Verifs AB longueur ${tag}`, 'Longueur ~AB/2~ fin.', null));
		await sql(
			`insert into exercise_theme_links (exercise_id, theme_id)
			 select $1, t.id from exercise_themes t join exercise_theme_groups g on g.id = t.group_id
			 where g.key = 'matrices' and t.archived_at is null order by t.position limit 1`,
			[exercises[0].id]
		);
		worksheetId = await createWorksheet({
			title: `Verifs sens AB ${tag}`,
			exercises: exercises.map((exercise) => ({ exercise }))
		});
		await sql(`update worksheets set status = 'published' where id = $1`, [worksheetId]);
		const classes = await sql<{ id: string }>(
			`insert into classes (name, join_code) values ($1, $2) returning id`,
			[`Verifs AB ${tag}`, `V${Date.now().toString(36).slice(-7)}`.toUpperCase()]
		);
		classId = classes[0].id;
		await sql(
			`insert into class_journal_entries (class_id, entry_date, is_published, lesson_content)
			 values ($1, current_date, true, $2)`,
			[classId, `<p>[[worksheet:${worksheetId}|Fiche]]</p>`]
		);
		await sql(
			`insert into class_journal_share_tokens (class_id, token, created_by, is_active)
			 values ($1, $2, $3, true)`,
			[classId, token, TEACHER_ID]
		);

		await gotoSettled(page, `/cahier/${token}/fiche/${worksheetId}`);
		const pdf = await savePdf(page, /Telecharger|Télécharger/, `sens-ab-${tag}.pdf`);
		pdfToPng(pdf, `sens-ab-${testInfo.project.name}`, 130);

		// Exercice 1 : A à côté de la fraction, B au numérateur ; exercice 2 : AB au numérateur
		expect(formulaLetters(pdf)).toEqual(['A', 'AB', 'B']);
	} finally {
		if (classId) await sql(`delete from classes where id = $1`, [classId]);
		if (worksheetId) await sql(`delete from worksheets where id = $1`, [worksheetId]);
		for (const { id } of exercises) await sql(`delete from exercises where id = $1`, [id]);
	}
});
