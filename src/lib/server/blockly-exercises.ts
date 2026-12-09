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

export interface SolutionExercice {
	solution: unknown;
	configuration: ConfigurationExercice;
}

export type ResultatEcriture = { ok: true } | { ok: false; raison: 'erreur' | 'aucune-ligne' };

// ============================================================================
// CONSTANTES
// ============================================================================

export const NIVEAUX_BLOCS = ['ecole', 'college', 'lycee'] as const;

/** Un programme (état sérialisé Blockly) : même borne que la colonne en base. */
export const PROGRAMME_CARACTERES_MAX = 200_000;

/** Corps d'un « Vérifier » : un programme et un peu d'enveloppe. */
export const CORPS_VERIFIER_MAX = PROGRAMME_CARACTERES_MAX + 1_000;

/** Corps d'une création ou modification : départ, solution, configuration. */
export const CORPS_EXERCICE_MAX = 1_000_000;

export const TITRE_MAX = 200;
export const CONSIGNE_MAX = 10_000;
export const LISTE_MAX = 100;

/** Colonnes lues pour l'élève (rien de la solution : elle n'est pas dans cette table). */
export const COLONNES_EXERCICE =
	'id, author_id, title, instructions, level, is_public, starter, created_at, updated_at';

// ============================================================================
// SCHÉMAS
// ============================================================================

/** État sérialisé Blockly : un objet, borné en taille (le moteur refuse les blocs inconnus). */
export const programmeSchema = z
	.record(z.string(), z.unknown())
	.refine(
		(etat) => JSON.stringify(etat).length <= PROGRAMME_CARACTERES_MAX,
		'Programme trop gros.'
	);

export const exerciceBlocsSchema = z.object({
	title: z.string().trim().min(1, 'Donne un titre.').max(TITRE_MAX),
	instructions: z.string().max(CONSIGNE_MAX),
	level: z.enum(NIVEAUX_BLOCS),
	is_public: z.boolean(),
	starter: programmeSchema,
	solution: programmeSchema,
	configuration: configurationSchema
});

export type ExerciceBlocsSaisi = z.infer<typeof exerciceBlocsSchema>;

export const verifierSchema = z.object({ programme: programmeSchema });

export const listeSchema = z.object({
	mine: z.enum(['true', 'false']).optional(),
	level: z.enum(NIVEAUX_BLOCS).optional(),
	limit: z.coerce.number().int().min(1).max(LISTE_MAX).default(50),
	offset: z.coerce.number().int().min(0).max(100_000).default(0)
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Lit le corps JSON d'une requête, borné en taille AVANT l'analyse : 413 au-delà, 400 s'il
 * n'est pas du JSON.
 */
export async function lireCorpsJson(request: Request, caracteresMax: number): Promise<unknown> {
	const texte = await request.text();
	if (texte.length > caracteresMax) throw error(413, 'Envoi trop gros.');
	try {
		return JSON.parse(texte) as unknown;
	} catch {
		throw error(400, 'Corps de requête illisible (JSON attendu).');
	}
}

/** Messages Zod en une ligne, pour un 400. */
export function messageZod(issues: readonly z.core.$ZodIssue[]): string {
	return issues.map((issue) => `${issue.path.join('.') || 'corps'} : ${issue.message}`).join(' ; ');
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
 * Écrit (ou remplace) la solution d'un exercice. La RLS échoue en silence : seule une ligne
 * rendue par `.select()` prouve l'écriture.
 */
export async function enregistrerSolution(
	client: Client,
	exerciceId: string,
	solution: SolutionExercice
): Promise<ResultatEcriture> {
	const { data, error: erreur } = await client
		.from('blockly_exercise_solutions')
		.upsert(
			{
				exercise_id: exerciceId,
				solution: solution.solution as JsonRequis,
				configuration: solution.configuration as JsonRequis,
				updated_at: new Date().toISOString()
			},
			{ onConflict: 'exercise_id' }
		)
		.select('exercise_id');
	if (erreur) return { ok: false, raison: 'erreur' };
	if (!data || data.length === 0) return { ok: false, raison: 'aucune-ligne' };
	return { ok: true };
}
