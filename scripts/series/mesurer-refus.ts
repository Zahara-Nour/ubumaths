#!/usr/bin/env tsx
/**
 * Mesure : quels modèles publiés une série d'automatismes refuse-t-elle ?
 * ======================================================================
 *
 * Chaque modèle publié de la base LOCALE (`.env.local`) est figé seul en série
 * (`buildSerie`), graines 1 à 6. Pour chaque refus : le message, et les blocs de l'énoncé
 * tiré (```figure-a-completer, ```operation…) qui l'expliquent souvent. Écrit un JSON.
 * Lecture seule. Outils 24 et 112 (lots `corrige-pdf`, `serie-gestes-ecole`).
 *
 * Usage : pnpm tsx scripts/series/mesurer-refus.ts <sortie.json>
 */
import { createClient } from '@supabase/supabase-js';
import { config } from 'dotenv';
import { writeFileSync } from 'node:fs';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { buildSerie } from '#lib/worksheets/serie-automatismes.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import type { Database } from '#lib/types/database.ts';

type Ligne = Database['public']['Tables']['question_templates']['Row'];

const GRAINES = [1, 2, 3, 4, 5, 6];
const OUVERTURE_DE_BLOC = /^\s*>?\s*```([a-z-]+)/gm;

const sortie = process.argv[2];
if (!sortie) throw new Error('Usage : pnpm tsx scripts/series/mesurer-refus.ts <sortie.json>');

config({ path: '.env.local', override: true, quiet: true });
const url = process.env.PUBLIC_SUPABASE_URL;
const cle = process.env.SUPABASE_SERVICE_ROLE_KEY;
if (!url || !cle) {
	throw new Error('PUBLIC_SUPABASE_URL et SUPABASE_SERVICE_ROLE_KEY requis (.env.local)');
}
const hote = new URL(url).hostname;
if (hote !== '127.0.0.1' && hote !== 'localhost') throw new Error(`base locale attendue : ${hote}`);
const supabase = createClient<Database>(url, cle);

const lignes: Ligne[] = [];
for (let debut = 0; ; debut += 1000) {
	const { data, error } = await supabase
		.from('question_templates')
		.select('*')
		.eq('status', 'published')
		.range(debut, debut + 999);
	if (error) throw new Error(`lecture des modèles : ${error.message}`);
	lignes.push(...data);
	if (data.length < 1000) break;
}

/** Les types de blocs de l'énoncé tiré avec cette graine */
function blocsDe(modele: QuestionTemplate, graine: number): string {
	const genere = generateInstance(modele, graine);
	if (!genere.success) return '';
	const types = [...genere.instance.statement.matchAll(OUVERTURE_DE_BLOC)].map((m) => m[1]);
	return [...new Set(types)].sort().join('+');
}

const resultats = lignes.map((ligne) => {
	const modele = toQuestionTemplate(ligne);
	const modeles = new Map([[modele.id, modele]]);
	for (const graine of GRAINES) {
		try {
			buildSerie(modeles, [{ templateId: modele.id, seed: graine }]);
		} catch (e) {
			const erreur = (e instanceof Error ? e.message : String(e)).replace(modele.id, '');
			return { id: modele.id, title: ligne.title, erreur, blocs: blocsDe(modele, graine) };
		}
	}
	return { id: modele.id, title: ligne.title, erreur: null, blocs: '' };
});

writeFileSync(sortie, JSON.stringify(resultats, null, 1));
console.log(
	`${lignes.length} modèles publiés, ${resultats.filter((r) => r.erreur).length} refusés`
);
