/**
 * Les Épures d'Achras — la campagne et l'épure du jour, tirées des modèles publiés
 * ================================================================================
 *
 * Une épure de la campagne = une variation d'un modèle du lot 1 et une graine fixe : la même
 * figure pour tous. Le contenu reste celui de la base : corriger un modèle corrige l'épure ;
 * un modèle dépublié (ou une variation retirée) rend ses épures indisponibles, sans bloquer
 * les suivantes.
 *
 * L'épure du jour (phase 0 validée par David le 2026-12-24) : les modèles PUBLIÉS de
 * `MODELES_DU_JOUR` se suivent, un par jour ; à chaque tour, une autre variation, et une graine
 * tirée de la date. Publier ou dépublier un modèle change l'épure du jour en cours.
 *
 * Lecture au client anonyme : un modèle publié est déjà lisible de tous.
 *
 * Identifiants des modèles : `scripts/questions/epures-lot1/`, `epures-lot2/` et `epures-lot3/`.
 *
 * @module server/games/epures-modeles
 */

import { createHash } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { Epure, FigureEpure } from '#lib/games/epures/epures.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
// Avant tout tirage : la figure et la solution de l'auteur se vérifient à la génération
import '#lib/questions/construction/positions-setup.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface EpureDuModele extends Epure {
	templateId: string;
}

export interface EpureDuJour extends FigureEpure {
	templateId: string;
	/** Change dès que la figure change : l'envoi de l'élève la rappelle */
	empreinte: string;
}

interface Place {
	templateId: string;
	/** Rang de la variation dans le modèle */
	variation: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/games/epures-modeles');

/** Les modèles dans l'ordre de la campagne, et leur nombre de variations */
export const MODELES_EPURES: readonly { id: string; variations: number }[] = [
	{ id: '815ffa21-d6e3-4d67-a0b7-40f9a9fc8812', variations: 3 }, // médiatrice, 1 à 3
	{ id: '4ad75841-9ebc-49fd-923c-a7715c738c8c', variations: 3 }, // milieu, 4 à 6
	{ id: 'e244ad54-d294-4676-8af6-63392fd7315e', variations: 3 }, // triangle équilatéral, 7 à 9
	{ id: '227cdcce-8eb3-459d-85ee-4820eae97cb5', variations: 3 }, // bissectrice, 10 à 12
	{ id: '08c43f21-1cf8-4007-a6db-34cd017c0730', variations: 2 }, // perpendiculaire, 13 et 14
	{ id: '705ac6e1-a617-40c0-ab4b-f2bb59c32c66', variations: 3 }, // hauteur, 15 à 17
	{ id: '2575b031-1c02-41a3-8698-e10cb7df902c', variations: 3 } // parallèle, 18 à 20
];

const PLACES: readonly Place[] = MODELES_EPURES.flatMap(({ id, variations }) =>
	Array.from({ length: variations }, (_, variation) => ({ templateId: id, variation }))
);

/** Graine de l'épure n : fixe, la figure ne change jamais */
const GRAINE = 8_100;

/**
 * Les constructions de l'épure du jour, dans l'ordre où elles tombent (faciles et longues
 * mêlées, les figures du lot 3 jamais à moins de trois jours) : lots 1 à 3. Un modèle encore en brouillon est sauté jusqu'à sa publication.
 */
export const MODELES_DU_JOUR: readonly string[] = [
	'815ffa21-d6e3-4d67-a0b7-40f9a9fc8812', // médiatrice
	'705ac6e1-a617-40c0-ab4b-f2bb59c32c66', // hauteur
	'b5044663-ee81-446b-8ee3-1669fce4cdee', // centre d'un cercle
	'3f736f73-25ad-4b44-aa64-b8cad9fef47f', // hexagone inscrit
	'4ad75841-9ebc-49fd-923c-a7715c738c8c', // milieu
	'2575b031-1c02-41a3-8698-e10cb7df902c', // parallèle
	'752bb254-12e4-46b7-acf2-16a73249268c', // tangente, centre donné
	'f656b992-36d1-4440-ba77-dc6aade06548', // carré de côté donné
	'e244ad54-d294-4676-8af6-63392fd7315e', // triangle équilatéral
	'08c43f21-1cf8-4007-a6db-34cd017c0730', // perpendiculaire
	'847cadc6-658c-4a57-9551-c10cdee0e8d0', // triangle équilatéral inscrit
	'654a7604-7eea-4e2b-b7cf-77adb7c5bfe7', // tangente, centre inconnu
	'227cdcce-8eb3-459d-85ee-4820eae97cb5', // bissectrice
	'd452031a-2fa9-4833-9e75-7bd7fdcc8647' // carré inscrit
];

/** Graine du jour : la même base plus le nombre de jours depuis 1970, loin de la campagne */
const GRAINE_DU_JOUR = 1_000_000;
const JOUR_MS = 86_400_000;

const BLOC = '```figure-a-completer';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Une variation d'un modèle, tirée avec une graine ; null si le modèle ne donne pas d'épure */
function tirerEpure(
	template: QuestionTemplate,
	rangVariation: number,
	graine: number,
	nom: string
): FigureEpure | null {
	const variation = template.variations[rangVariation];
	if (!variation) return null;
	const tirage = generateInstance({ ...template, variations: [variation] }, graine);
	if (!tirage.success) {
		logger.error(`${nom} : tirage impossible`, tirage.errors);
		return null;
	}
	const { statement, blanks, capitalPairs } = tirage.instance;
	const source = blanks?.[0]?.construction?.source;
	const budget = source ? readConstructionHeader(source).spec.epure?.budget : undefined;
	const texte = String(statement);
	const debut = texte.indexOf(BLOC);
	if (!source || budget === undefined || debut < 0) {
		logger.error(`${nom} : le modèle n’est plus une épure`);
		return null;
	}
	return {
		enonce: texte.slice(0, debut).trim(),
		source,
		budget,
		...(capitalPairs && { capitalPairs })
	};
}

/** L'épure n° `numero` tirée de son modèle ; null si le modèle ne la donne plus */
export function epureDuModele(template: QuestionTemplate, numero: number): EpureDuModele | null {
	const place = PLACES[numero - 1];
	if (!place || template.id !== place.templateId) return null;
	const figure = tirerEpure(template, place.variation, GRAINE + numero, `Épure ${numero}`);
	return figure && { ...figure, numero, templateId: place.templateId };
}

/** Nombre de jours depuis 1970 d'une date `AAAA-MM-JJ` ; null si elle n'existe pas */
export function rangDuJour(date: string): number | null {
	const instant = new Date(`${date}T00:00:00Z`);
	if (Number.isNaN(instant.getTime()) || instant.toISOString().slice(0, 10) !== date) return null;
	return instant.getTime() / JOUR_MS;
}

async function modelesPublies(
	client: SupabaseClient<Database>,
	ids: readonly string[]
): Promise<Map<string, QuestionTemplate>> {
	const { data, error } = await client
		.from('question_templates')
		.select('*')
		.in('id', [...ids])
		.eq('status', 'published');
	if (error) throw new Error(`Modèles des Épures illisibles : ${error.message}`);
	return new Map((data as QuestionTemplateRow[]).map((r) => [r.id, toQuestionTemplate(r)]));
}

/** Une épure, relue en base ; null si elle n'existe pas ou plus */
export async function lireEpure(
	client: SupabaseClient<Database>,
	numero: number
): Promise<EpureDuModele | null> {
	const place = PLACES[numero - 1];
	if (!place) return null;
	const modeles = await modelesPublies(client, [place.templateId]);
	const modele = modeles.get(place.templateId);
	return modele ? epureDuModele(modele, numero) : null;
}

/** Les épures jouables de la campagne, dans l'ordre ; celles qui manquent sont indisponibles */
export async function lireEpures(client: SupabaseClient<Database>): Promise<Epure[]> {
	const modeles = await modelesPublies(
		client,
		MODELES_EPURES.map((m) => m.id)
	);
	return PLACES.flatMap(({ templateId }, i) => {
		const modele = modeles.get(templateId);
		const epure = modele ? epureDuModele(modele, i + 1) : null;
		if (epure === null) return [];
		const { templateId: _modele, ...jouable } = epure;
		return [jouable];
	});
}

/**
 * L'épure du jour, la même pour tous ; null si la date est impossible ou si aucun modèle publié
 * ne donne d'épure. Un modèle publié qui n'en donne plus laisse sa place au suivant.
 */
export async function lireEpureDuJour(
	client: SupabaseClient<Database>,
	date: string
): Promise<EpureDuJour | null> {
	const rang = rangDuJour(date);
	if (rang === null) return null;
	const modeles = await modelesPublies(client, MODELES_DU_JOUR);
	const publies = MODELES_DU_JOUR.flatMap((id) => modeles.get(id) ?? []);
	const tour = Math.floor(rang / publies.length);
	for (let pas = 0; pas < publies.length; pas++) {
		const modele = publies[(rang + pas) % publies.length];
		const figure = tirerEpure(
			modele,
			tour % modele.variations.length,
			GRAINE_DU_JOUR + rang,
			`Épure du ${date}`
		);
		if (figure !== null) {
			const empreinte = createHash('sha256').update(figure.source).digest('hex').slice(0, 16);
			return { ...figure, templateId: modele.id, empreinte };
		}
	}
	return null;
}
