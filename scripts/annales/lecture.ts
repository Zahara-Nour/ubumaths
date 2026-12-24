/**
 * Annales du bac : lecture des fichiers `data/annales-bac/<année>/`
 * =================================================================
 *
 * Un exercice = trois fichiers de même base : `.md` (énoncé), `.sol.md` (correction), `.json`
 * (classement). La base dit le sujet et le numéro :
 * `2025-05-amerique-du-nord-j2-secours-ex1`. Règle d'écriture : `data/annales-bac/README.md`.
 */
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { z } from 'zod';

// ============================================================================
// Types
// ============================================================================

export interface Sujet {
	year: number;
	month: number;
	centre: string;
	day: number;
	variant: 'secours' | null;
}

export interface Annale extends Classement {
	base: string;
	sujet: Sujet;
	numero: number;
	statement: string;
	solution: string;
}

export type Classement = z.infer<typeof classementSchema>;

// ============================================================================
// Constantes
// ============================================================================

/** Centre tel qu'il s'affiche (`exam_papers.centre`), par morceau du nom de fichier */
export const CENTRES: Record<string, string> = {
	'amerique-du-nord': 'Amérique du Nord',
	'amerique-du-sud': 'Amérique du Sud',
	asie: 'Asie',
	caledonie: 'Nouvelle-Calédonie',
	'centres-etrangers': 'Centres étrangers',
	metropole: 'Métropole',
	polynesie: 'Polynésie'
};

const BASE_REGEX = /^(\d{4})-(\d{2})-([a-z-]+)-j([123])(-secours)?-ex(\d{1,2})$/;

export const classementSchema = z
	.object({
		title: z.string().trim().min(1).max(60),
		category: z.enum(['technique', 'application', 'synthese', 'recherche']),
		format: z.enum(['classic', 'mcq', 'true_false']),
		themes: z
			.array(z.string().regex(/^[a-z0-9-]{1,60}$/))
			.min(1)
			.max(12),
		points: z
			.array(z.string().regex(/^(TSPE|TCOMP|1SPE)-\d{3}$/))
			.min(1)
			.max(20),
		tags: z.array(z.enum(['python', 'tableur'])).max(2),
		official: z.string().max(40).nullable(),
		notes: z.array(z.string().max(1000)).max(20)
	})
	.strict()
	.refine((c) => new Set(c.points).size === c.points.length, 'point en double')
	.refine((c) => new Set(c.themes).size === c.themes.length, 'thème en double');

// ============================================================================
// Lecture
// ============================================================================

/** `2025-06-asie-j1-ex2` → sujet et numéro d'exercice */
export function lireBase(base: string): { sujet: Sujet; numero: number } {
	const m = BASE_REGEX.exec(base);
	if (!m) throw new Error(`${base} : nom de fichier inattendu`);
	const centre = CENTRES[m[3]];
	if (!centre) throw new Error(`${base} : centre « ${m[3]} » inconnu`);
	return {
		sujet: {
			year: Number(m[1]),
			month: Number(m[2]),
			centre,
			day: Number(m[4]),
			variant: m[5] ? 'secours' : null
		},
		numero: Number(m[6])
	};
}

function lireTexte(chemin: string): string {
	const texte = readFileSync(chemin, 'utf8').trim();
	if (texte === '') throw new Error(`${chemin} : fichier vide`);
	return texte;
}

/** Toutes les annales d'un dossier, dans l'ordre des noms. Un fichier manquant ou mal formé arrête tout. */
export function lireAnnales(dossier: string): Annale[] {
	const fichiers = readdirSync(dossier).filter((f) => /\.(md|json)$/.test(f));
	const bases = [...new Set(fichiers.map((f) => f.replace(/(\.sol)?\.md$|\.json$/, '')))].sort();
	const annales = bases.map((base): Annale => {
		const { sujet, numero } = lireBase(base);
		const brut: unknown = JSON.parse(lireTexte(join(dossier, `${base}.json`)));
		const lu = classementSchema.safeParse(brut);
		if (!lu.success) {
			const { path, message } = lu.error.issues[0];
			throw new Error(`${base}.json : ${path.join('.')} ${message}`);
		}
		return {
			...lu.data,
			base,
			sujet,
			numero,
			statement: lireTexte(join(dossier, `${base}.md`)),
			solution: lireTexte(join(dossier, `${base}.sol.md`))
		};
	});
	const titres = new Map<string, string>();
	for (const a of annales) {
		const autre = titres.get(a.title.toLowerCase());
		if (autre) throw new Error(`Même titre « ${a.title} » : ${autre} et ${a.base}`);
		titres.set(a.title.toLowerCase(), a.base);
	}
	return annales;
}
