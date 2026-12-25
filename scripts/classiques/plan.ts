/**
 * Lecture du dossier d'un chapitre (`data/fiches/classiques-<lot>/`), sans base
 * =============================================================================
 *
 *   chapitre.json     niveau, thème, nœuds de l'arbre utiles, notions des fiches, exercices déjà
 *                     en base à marquer « grand classique »
 *   classiques/       fiche « Grands classiques » (facultative)
 *   plus-loin/        fiche « Pour aller plus loin » (facultative)
 *     plan.json       titres, sections, exercices et leur rangement (nœuds, thèmes, points ou note)
 *     md/ sol/ en/ sol-en/   <CLÉ>-guided.md, et <CLÉ>-autonomous.md si prévu
 *     generic.txt     « CLÉ: A,B » : lettres déclarées comme fonctions
 *
 * `plan.json` et ses dossiers gardent la disposition que lit `pnpm fiche:verifier`. Un exercice a
 * des `points` (au programme d'un niveau) OU une `note` (hors programme) : la base refuse les deux
 * ensemble. Dans « Pour aller plus loin », un exercice à `points` dit dans `explique` la notion
 * nouvelle que son énoncé explique entièrement : il reçoit « possible aussi en… » au niveau du
 * chapitre (David, 2026-12-24 : une fiche ne contient que ce qu'un élève du niveau peut faire
 * seul). Tests : `scripts/__tests__/classiques-plan.test.ts`.
 */

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { z } from 'zod';
import { GRADE_CODES } from '#lib/types/grades.ts';

// Constantes

export const TAG = 'grand classique';

/** Les fiches possibles d'un chapitre : dossier et catégorie de fiche */
const FICHES = [
	{ dossier: 'classiques', categorie: 'classics' },
	{ dossier: 'plus-loin', categorie: 'going_further' }
] as const;

// Schémas

// Sans guillemet droit : les titres passent dans un filtre `in` de PostgREST
const titreSchema = z
	.string()
	.trim()
	.min(1)
	.max(200)
	.refine((t) => !t.includes('"'), 'guillemet droit interdit, utiliser « »');
// Une clé devient un nom de fichier
const cleSchema = z.string().regex(/^[A-Za-z0-9_-]{1,40}$/, 'lettres, chiffres, - ou _');

const chapitreSchema = z
	.object({
		grade: z.enum(GRADE_CODES),
		noeuds: z.record(cleSchema, z.object({ id: z.uuid(), nom: z.string().min(1) }).strict()),
		notions: z.array(cleSchema).min(1).max(10),
		deja_en_base: z.array(z.object({ id: z.uuid(), titre: titreSchema }).strict()).max(20)
	})
	.strict();

const exerciceSchema = z
	.object({
		key: cleSchema,
		section: cleSchema,
		title: titreSchema,
		en_title: titreSchema,
		category: z.enum(['application', 'recherche']),
		/** Clés de `chapitre.json` ; le premier est le nœud principal */
		noeuds: z.array(cleSchema).min(1).max(8),
		/** Noms des thèmes d'exercice (ADR 0058) */
		themes: z.array(z.string().min(1).max(100)).min(1).max(8),
		points: z.array(z.string().min(1).max(40)).min(1).max(20).optional(),
		note: z.string().trim().min(1).max(1000).optional(),
		/** Notion de l'année suivante que l'énoncé explique avant de s'en servir */
		explique: z.string().trim().min(1).max(300).optional()
	})
	.strict();

const planSchema = z
	.object({
		fiche: titreSchema,
		fiche_en: titreSchema,
		sections: z
			.array(
				z
					.object({
						id: cleSchema,
						title: titreSchema,
						position: z.number().int().min(1).max(50),
						en: titreSchema
					})
					.strict()
			)
			.min(1)
			.max(10),
		exercises: z.array(exerciceSchema).min(1).max(50)
	})
	.strict();

// Types

export type Placement = { points: string[]; explique?: string } | { note: string };
export type Section = z.infer<typeof planSchema>['sections'][number];

export interface Variation {
	label: 'guided' | 'autonomous';
	statement_md: string;
	solution_md: string;
	hints: [];
	translations: { en: { statement_md: string; solution_md: string } };
}

export interface Exercice {
	cle: string;
	section: string;
	titre: string;
	titreEn: string;
	categorie: 'application' | 'recherche';
	noeuds: string[];
	themes: string[];
	placement: Placement;
	lettres: string[] | null;
	variations: Variation[];
}

export interface Fiche {
	categorie: (typeof FICHES)[number]['categorie'];
	titre: string;
	titreEn: string;
	sections: Section[];
	exercices: Exercice[];
}

export interface Chapitre extends z.infer<typeof chapitreSchema> {
	fiches: Fiche[];
}

export interface Predecesseur {
	grade: string;
	previous_grade: string;
}

// Functions

function lire(chemin: string): string {
	if (!existsSync(chemin)) throw new Error(`Fichier manquant : ${chemin}`);
	const texte = readFileSync(chemin, 'utf8').trim();
	if (!texte) throw new Error(`Fichier vide : ${chemin}`);
	return texte;
}

function lireJson<T>(chemin: string, schema: z.ZodType<T>): T {
	let brut: unknown;
	try {
		brut = JSON.parse(lire(chemin));
	} catch (e) {
		if (e instanceof SyntaxError) throw new Error(`${chemin} illisible : ${e.message}`);
		throw e;
	}
	const lu = schema.safeParse(brut);
	if (!lu.success) {
		const i = lu.error.issues[0];
		throw new Error(`${chemin} : ${i.path.join('.')} ${i.message}`);
	}
	return lu.data;
}

function premierDoublon(liste: string[]): string | undefined {
	const vus = liste.map((x) => x.toLowerCase());
	return liste.find((_, i) => vus.indexOf(vus[i]) !== i);
}

function lireVariation(base: string, cle: string, label: Variation['label']): Variation {
	const fichier = `${cle}-${label}.md`;
	return {
		label,
		statement_md: lire(join(base, 'md', fichier)),
		solution_md: lire(join(base, 'sol', fichier)),
		hints: [],
		translations: {
			en: {
				statement_md: lire(join(base, 'en', fichier)),
				solution_md: lire(join(base, 'sol-en', fichier))
			}
		}
	};
}

/** La variante autonome est facultative, mais entière : un seul de ses quatre fichiers l'exige */
function lireVariations(base: string, cle: string): Variation[] {
	const autonome = ['md', 'sol', 'en', 'sol-en'].some((d) =>
		existsSync(join(base, d, `${cle}-autonomous.md`))
	);
	const guidee = lireVariation(base, cle, 'guided');
	return autonome ? [guidee, lireVariation(base, cle, 'autonomous')] : [guidee];
}

/** `generic.txt` : « CLÉ: A,B » → lettres déclarées comme fonctions */
function lireLettres(base: string, cles: string[]): Map<string, string[]> {
	const lettres = new Map<string, string[]>();
	const fichier = join(base, 'generic.txt');
	if (!existsSync(fichier)) return lettres;
	for (const ligne of readFileSync(fichier, 'utf8').split('\n')) {
		const [cle, liste] = ligne.split(':').map((m) => m.trim());
		if (!cle || !liste) continue;
		if (!cles.includes(cle)) throw new Error(`${fichier} : clé « ${cle} » absente du plan`);
		lettres.set(
			cle,
			liste
				.split(',')
				.map((l) => l.trim())
				.filter(Boolean)
		);
	}
	return lettres;
}

function placementDe(e: z.infer<typeof exerciceSchema>, categorie: Fiche['categorie']): Placement {
	if (!e.points === !e.note)
		throw new Error(
			`${e.key} : des points du programme OU une note (hors programme), pas les deux`
		);
	const suivant = categorie === 'going_further' && e.points !== undefined;
	if (suivant && !e.explique)
		throw new Error(
			`${e.key} : « explique » manque — quelle notion nouvelle l'énoncé explique-t-il entièrement ? Sinon, l'exercice n'a pas sa place dans une fiche de ce niveau`
		);
	if (!suivant && e.explique)
		throw new Error(
			`${e.key} : « explique » ne sert qu'à « Pour aller plus loin », avec des points`
		);
	if (e.points) return { points: e.points, ...(e.explique && { explique: e.explique }) };
	return { note: e.note ?? '' };
}

function lireFiche(base: string, categorie: Fiche['categorie'], noeudsConnus: Set<string>): Fiche {
	const plan = lireJson(join(base, 'plan.json'), planSchema);
	const sectionDouble = premierDoublon(plan.sections.map((s) => s.id));
	if (sectionDouble) throw new Error(`${base} : section « ${sectionDouble} » en double`);
	const lettres = lireLettres(
		base,
		plan.exercises.map((e) => e.key)
	);
	const exercices = plan.exercises.map((e): Exercice => {
		if (!plan.sections.some((s) => s.id === e.section))
			throw new Error(`${e.key} : section « ${e.section} » absente du plan`);
		for (const n of e.noeuds)
			if (!noeudsConnus.has(n)) throw new Error(`${e.key} : nœud « ${n} » absent de chapitre.json`);
		const repete =
			premierDoublon(e.noeuds) ?? premierDoublon(e.themes) ?? premierDoublon(e.points ?? []);
		if (repete) throw new Error(`${e.key} : « ${repete} » en double`);
		return {
			cle: e.key,
			section: e.section,
			titre: e.title,
			titreEn: e.en_title,
			categorie: e.category,
			noeuds: e.noeuds,
			themes: e.themes,
			placement: placementDe(e, categorie),
			lettres: lettres.get(e.key) ?? null,
			variations: lireVariations(base, e.key)
		};
	});
	for (const s of plan.sections)
		if (!plan.exercises.some((e) => e.section === s.id))
			throw new Error(`${base} : section « ${s.title} » sans exercice`);
	return {
		categorie,
		titre: plan.fiche,
		titreEn: plan.fiche_en,
		sections: plan.sections.toSorted((a, b) => a.position - b.position),
		exercices
	};
}

/** Lit et vérifie tout le dossier ; lève une erreur en français au premier défaut. */
export function chargerChapitre(racine: string): Chapitre {
	const chapitre = lireJson(join(racine, 'chapitre.json'), chapitreSchema);
	const noeuds = new Set(Object.keys(chapitre.noeuds));
	for (const n of chapitre.notions)
		if (!noeuds.has(n)) throw new Error(`chapitre.json : notion « ${n} » absente des nœuds`);
	const fiches = FICHES.filter((f) => existsSync(join(racine, f.dossier))).map((f) =>
		lireFiche(join(racine, f.dossier), f.categorie, noeuds)
	);
	if (fiches.length === 0)
		throw new Error(`${racine} : aucune fiche (ni « classiques » ni « plus-loin »)`);
	const exercices = fiches.flatMap((f) => f.exercices);
	const cle = premierDoublon(exercices.map((e) => e.cle));
	if (cle) throw new Error(`Clé en double : ${cle}`);
	const titre = premierDoublon(exercices.map((e) => e.titre));
	if (titre) throw new Error(`Titre en double : ${titre}`);
	return { ...chapitre, fiches };
}

/** Tous les niveaux d'avant, de proche en proche (comme la vue `exercise_levels`) */
function niveauxAvant(grade: string, predecesseurs: Predecesseur[]): Set<string> {
	const avant = new Set<string>();
	const aVoir = [grade];
	for (let g = aVoir.pop(); g !== undefined; g = aVoir.pop())
		for (const p of predecesseurs)
			if (p.grade === g && !avant.has(p.previous_grade)) {
				avant.add(p.previous_grade);
				aVoir.push(p.previous_grade);
			}
	return avant;
}

/** Niveaux que la base calculera d'après les niveaux des points : les plus tardifs. */
export function niveauxDesPoints(points: string[], predecesseurs: Predecesseur[]): string[] {
	const depasses = new Set(points.flatMap((g) => [...niveauxAvant(g, predecesseurs)]));
	return GRADE_CODES.filter((g) => points.includes(g) && !depasses.has(g));
}

/** Pourquoi ces points ne vont pas dans cette fiche ; `null` : rien à redire. */
export function refusDeNiveau(
	categorie: Fiche['categorie'],
	grade: string,
	points: string[],
	predecesseurs: Predecesseur[]
): string | null {
	const connus = niveauxAvant(grade, predecesseurs).add(grade);
	const dehors = points.filter((g) => !connus.has(g));
	if (categorie === 'classics' && dehors.length > 0)
		return `point de ${dehors.join(', ')} : il dépasse le programme (${grade}), à mettre dans « Pour aller plus loin »`;
	if (categorie === 'going_further' && dehors.length === 0)
		return `tous ses points sont au programme (${grade}) ou avant : ce n'est pas « Pour aller plus loin »`;
	return null;
}

/** Ce que `createExercise` reçoit ; le niveau n'y est pas : la base le calcule d'après les points */
export function donneesExercice(chapitre: Chapitre, e: Exercice) {
	const note = 'note' in e.placement ? e.placement.note : null;
	const possibleAussi = note !== null || 'explique' in e.placement;
	return {
		title: e.titre,
		translations: { en: { title: e.titreEn } },
		category: e.categorie,
		extra_grades: possibleAussi ? [chapitre.grade] : [],
		off_programme: note !== null,
		off_programme_note: note,
		tags: [TAG],
		is_public: false,
		variations: e.variations,
		generic_functions: e.lettres
	};
}
