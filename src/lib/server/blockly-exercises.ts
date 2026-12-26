/**
 * Exercices Blocs : lecture et écriture en base
 * ==============================================
 *
 * Deux tables (migration `20261209152903_blocs_exercices.sql`, accès tranché par David le
 * 2026-12-09) :
 *   - `blockly_exercises` : titre, consigne, niveau, programme de départ ; public = lisible par
 *     tous, anon compris ; sinon l'auteur seul ;
 *   - `blockly_exercise_solutions` : solution et configuration (cas cachés compris) : l'auteur
 *     seul. Pour « Vérifier » et pour les cas visibles, le serveur la lit par le client SERVICE,
 *     et seulement pour un exercice que la requête de la personne a déjà rendu sous sa RLS.
 *
 * Ce module ne crée aucun client : l'appelant fournit celui de la session ou le client service,
 * et c'est lui qui figure dans `ALLOWED_SERVICE_ROLE_PATHS` (modèle de `riddle-solutions.ts`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import { error } from '@sveltejs/kit';
import { z } from 'zod';

import {
	configurationSchema,
	type ConfigurationExercice,
	type ExigencesExercice,
	type ValeurDeDepart
} from '#lib/shared/blockly/exercices/configuration.ts';
import {
	NIVEAUX_EXERCICE,
	TITRE_MAX as TITRE_MAX_FORMULAIRE
} from '#lib/shared/blockly/exercices/formulaire.ts';
import type { Database } from '#lib/types/database.ts';
import type { JsonRequis } from '#lib/types/database-helpers.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

export type LigneExerciceBlocs = Database['public']['Tables']['blockly_exercises']['Row'];

/** Cas visible tel que l'élève le voit avant de vérifier (« Lancer » en a besoin). */
export interface CasVisible {
	valeurs: Record<string, ValeurDeDepart>;
	affichages?: string[];
}

/** Ce que l'élève (ou anon) reçoit de la configuration : jamais un cas caché ni la solution. */
export interface ConfigurationPublique {
	mode: ConfigurationExercice['mode'];
	casVisibles: CasVisible[];
	casCaches: number;
	exigences: ExigencesExercice;
}

/** Ce que reçoit une personne qui n'est pas l'auteur : sans `author_id`. */
export type ExerciceBlocsPublic = Omit<LigneExerciceBlocs, 'author_id'>;

export interface SolutionExercice {
	solution: unknown;
	configuration: ConfigurationExercice;
}

export type ResultatEcriture =
	{ ok: true; id: string } | { ok: false; status: 400 | 403 | 404 | 500; cause: unknown };

// ============================================================================
// CONSTANTES
// ============================================================================

/** Niveaux d'un exercice : ceux du formulaire (une seule liste, partagée avec le navigateur). */
export const NIVEAUX_BLOCS = NIVEAUX_EXERCICE;

/**
 * Un programme (état sérialisé Blockly), en octets UTF-8 de son JSON. La colonne en base borne
 * à 200 000 octets le texte jsonb, que Postgres réécrit plus long (espace après `:` et `,`) :
 * la marge évite qu'un envoi accepté ici soit refusé par la base.
 */
export const PROGRAMME_OCTETS_MAX = 120_000;

/** La configuration (cas, affichages attendus, exigences) : 500 000 octets en base. */
export const CONFIGURATION_OCTETS_MAX = 300_000;

/** Corps d'un « Vérifier » : un programme et un peu d'enveloppe. */
export const CORPS_VERIFIER_MAX = PROGRAMME_OCTETS_MAX + 1_000;

/** Corps d'une création ou modification : départ, solution, configuration. */
export const CORPS_EXERCICE_MAX = 2 * PROGRAMME_OCTETS_MAX + CONFIGURATION_OCTETS_MAX + 30_000;

/** Celle du formulaire (une seule valeur, partagée avec le navigateur). */
export const TITRE_MAX = TITRE_MAX_FORMULAIRE;
export const CONSIGNE_MAX = 10_000;
export const LISTE_MAX = 100;

/** Colonnes de l'exercice (rien de la solution : elle n'est pas dans cette table). */
export const COLONNES_EXERCICE =
	'id, author_id, title, instructions, level, is_public, starter, archived_at, created_at, updated_at';

// ============================================================================
// SCHÉMAS
// ============================================================================

/**
 * Taille en octets du JSON d'une valeur ; `Infinity` si elle ne s'écrit pas (imbrication trop
 * profonde : `JSON.stringify` dépasse la pile), pour un 400 et non un 500.
 */
export function octetsJson(valeur: unknown): number {
	try {
		return new TextEncoder().encode(JSON.stringify(valeur) ?? '').length;
	} catch {
		return Infinity;
	}
}

/** État sérialisé Blockly : un objet, borné en taille (le moteur refuse les blocs inconnus). */
export const programmeSchema = z
	.record(z.string(), z.unknown())
	.refine((etat) => octetsJson(etat) <= PROGRAMME_OCTETS_MAX, 'Programme trop gros.');

export const exerciceBlocsSchema = z.object({
	title: z.string().trim().min(1, 'Donne un titre.').max(TITRE_MAX),
	instructions: z.string().max(CONSIGNE_MAX),
	level: z.enum(NIVEAUX_BLOCS),
	is_public: z.boolean(),
	starter: programmeSchema,
	solution: programmeSchema,
	configuration: configurationSchema.refine(
		(configuration) => octetsJson(configuration) <= CONFIGURATION_OCTETS_MAX,
		'Configuration trop grosse.'
	)
});

export type ExerciceBlocsSaisi = z.infer<typeof exerciceBlocsSchema>;

/** Archiver (`true`) ou désarchiver (`false`) un exercice (journal `blockly-suites` § 2, Q6 A). */
export const archivageSchema = z.object({ archive: z.boolean() }).strict();

/**
 * « Vérifier » : le programme, et sur un exercice donné l'affectation, pour que l'essai
 * s'enregistre (journal `blockly-playground` § 11, Q2).
 */
export const verifierSchema = z.object({
	programme: programmeSchema,
	affectationId: z.uuid().optional()
});

export const listeSchema = z.object({
	mine: z.enum(['true', 'false']).optional(),
	/** Avec `mine=true` : l'onglet « Archivés » de « Mes exercices ». */
	archived: z.enum(['true', 'false']).optional(),
	level: z.enum(NIVEAUX_BLOCS).optional(),
	limit: z.coerce.number().int().min(1).max(LISTE_MAX).default(50),
	offset: z.coerce.number().int().min(0).max(100_000).default(0)
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Lit le corps JSON d'une requête, borné en octets AVANT l'analyse et sans tout charger : la
 * lecture s'arrête dès le plafond dépassé (413). 400 s'il n'est pas du JSON.
 */
export async function lireCorpsJson(request: Request, octetsMax: number): Promise<unknown> {
	const annonce = Number(request.headers.get('content-length'));
	if (Number.isFinite(annonce) && annonce > octetsMax) throw error(413, 'Envoi trop gros.');

	const morceaux: Uint8Array[] = [];
	let total = 0;
	if (request.body) {
		const lecteur = request.body.getReader();
		for (;;) {
			const { done, value } = await lecteur.read();
			if (done) break;
			total += value.length;
			if (total > octetsMax) {
				await lecteur.cancel();
				throw error(413, 'Envoi trop gros.');
			}
			morceaux.push(value);
		}
	}
	const octets = new Uint8Array(total);
	let position = 0;
	for (const morceau of morceaux) {
		octets.set(morceau, position);
		position += morceau.length;
	}
	try {
		return JSON.parse(new TextDecoder().decode(octets)) as unknown;
	} catch {
		throw error(400, 'Corps de requête illisible (JSON attendu).');
	}
}

/** Messages Zod en une ligne, pour un 400. */
export function messageZod(issues: readonly z.core.$ZodIssue[]): string {
	return issues.map((issue) => `${issue.path.join('.') || 'corps'} : ${issue.message}`).join(' ; ');
}

/** L'exercice sans `author_id`, pour qui n'en est pas l'auteur. */
export function sansAuteur(exercice: LigneExerciceBlocs): ExerciceBlocsPublic {
	const { author_id: _auteur, ...reste } = exercice;
	return reste;
}

/** Ce que l'élève voit de la configuration : cas visibles (valeurs, lignes attendues), exigences. */
export function configurationPublique(configuration: ConfigurationExercice): ConfigurationPublique {
	const casVisibles: CasVisible[] = [];
	let casCaches = 0;
	for (const cas of configuration.cas) {
		if (cas.cache) {
			casCaches += 1;
			continue;
		}
		casVisibles.push(
			cas.affichages === undefined
				? { valeurs: cas.valeurs }
				: { valeurs: cas.valeurs, affichages: cas.affichages }
		);
	}
	return { mode: configuration.mode, casVisibles, casCaches, exigences: configuration.exigences };
}

/**
 * Lit la solution d'un exercice. `null` si aucune ligne n'est lisible (RLS) ou si la
 * configuration en base ne passe plus le schéma (jamais servie à moitié).
 */
export async function lireSolution(
	client: Client,
	exerciceId: string
): Promise<{ solution: SolutionExercice | null; erreur: unknown }> {
	const { data, error: erreur } = await client
		.from('blockly_exercise_solutions')
		.select('solution, configuration')
		.eq('exercise_id', exerciceId)
		.maybeSingle();
	if (erreur) return { solution: null, erreur };
	if (!data) return { solution: null, erreur: null };
	const configuration = configurationSchema.safeParse(data.configuration);
	if (!configuration.success) {
		return { solution: null, erreur: new Error('Configuration en base illisible.') };
	}
	return { solution: { solution: data.solution, configuration: configuration.data }, erreur: null };
}

/**
 * Crée (`exerciceId` absent) ou remplace un exercice ET sa solution, d'un coup :
 * `save_blockly_exercise` (SECURITY INVOKER, une transaction, la RLS de l'appelant). Le client
 * est celui de la session, jamais le client service.
 *
 * Erreurs : 42501 (RLS : pas prof) → 403 ; P0002 (pas à lui, ou absent) → 404 ;
 * 23514 (borne de la base) → 400 ; le reste → 500.
 */
export async function enregistrerExercice(
	client: Client,
	saisi: ExerciceBlocsSaisi,
	exerciceId?: string
): Promise<ResultatEcriture> {
	const { data, error: erreur } = await client.rpc('save_blockly_exercise', {
		p_title: saisi.title,
		p_instructions: saisi.instructions,
		p_level: saisi.level,
		p_is_public: saisi.is_public,
		p_starter: saisi.starter as JsonRequis,
		p_solution: saisi.solution as JsonRequis,
		p_configuration: saisi.configuration as JsonRequis,
		...(exerciceId !== undefined && { p_id: exerciceId })
	});
	if (erreur) {
		const status =
			erreur.code === '42501'
				? 403
				: erreur.code === 'P0002'
					? 404
					: erreur.code === '23514'
						? 400
						: 500;
		return { ok: false, status, cause: erreur };
	}
	if (typeof data !== 'string') return { ok: false, status: 500, cause: 'aucun identifiant rendu' };
	return { ok: true, id: data };
}
