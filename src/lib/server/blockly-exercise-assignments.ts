/**
 * Exercices Blocs donnés : affectations, essais, résultats
 * ========================================================
 *
 * Migration `20261209183516_blocs_affectations_essais.sql` (accès tranché par David le
 * 2026-12-09, journal `blockly-playground` § 11) :
 *   - `blockly_exercise_assignments` : le prof donne un exercice à une classe ou à un élève ;
 *     l'élève lit ses affectations (classe où il est actif, ou à son nom) ;
 *   - `blockly_exercise_attempts` : chaque « Vérifier » d'un exercice donné ; écrit par le
 *     serveur SEUL (client service), après sa propre vérification ; lu par l'élève (les siens)
 *     et par le prof.
 *
 * Ce module ne crée aucun client : l'appelant fournit celui de la session, ou le client
 * service pour écrire un essai (route `verifier`, dans `ALLOWED_SERVICE_ROLE_PATHS`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';

import type { VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';
import type { Database } from '#lib/types/database.ts';
import type { JsonRequis } from '#lib/types/database-helpers.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

export type LigneAffectation = Database['public']['Tables']['blockly_exercise_assignments']['Row'];

/** Ce qu'il faut d'une affectation pour enregistrer un essai. */
export type AffectationPourEssai = Pick<LigneAffectation, 'id' | 'due_date' | 'max_attempts'>;

/** Un essai tel que l'élève (ou le prof) le relit. */
export interface EssaiLu {
	id: string;
	numero: number;
	affectationId: string | null;
	programme: unknown;
	verdict: unknown;
	reussi: boolean;
	enRetard: boolean;
	exerciceModifieLe: string;
	le: string;
}

/** Ce que rend l'enregistrement d'un essai. */
export type ResultatEssai =
	| { ok: true; essai: { numero: number; max: number | null; enRetard: boolean } }
	| { ok: false; raison: 'epuise'; max: number }
	| { ok: false; raison: 'concurrence' }
	| { ok: false; raison: 'panne'; cause: unknown };

export type StatutEleve = 'reussi' | 'pas_encore' | 'pas_commence';

/** Une ligne du tableau des résultats du prof. */
export interface LigneResultat {
	eleveId: string;
	prenom: string;
	nom: string;
	/** Classes (de l'affectation) où l'élève figure ; vide pour une affectation à son nom. */
	classes: string[];
	statut: StatutEleve;
	essais: number;
	dernierEssai: string | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const ESSAIS_MAX_AFFECTATION = 100;

/** Essais relus d'un coup (les plus récents d'abord). */
export const ESSAIS_LUS_MAX = 100;

const COLONNES_ESSAI =
	'id, attempt_number, assignment_id, program, verdict, is_correct, is_late, exercise_updated_at, created_at';

// ============================================================================
// SCHÉMAS
// ============================================================================

export const affectationSchema = z
	.object({
		classId: z.uuid().optional(),
		studentId: z.uuid().optional(),
		dueDate: z.iso.datetime({ offset: true }).nullable().optional(),
		maxAttempts: z.number().int().min(1).max(ESSAIS_MAX_AFFECTATION).nullable().optional()
	})
	.strict()
	.refine((corps) => (corps.classId === undefined) !== (corps.studentId === undefined), {
		message: 'Choisis une classe ou un élève, pas les deux.'
	});

export type AffectationSaisie = z.infer<typeof affectationSchema>;

export const essaisQuerySchema = z.object({ eleve: z.uuid().optional() });

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Enregistre un essai par le client SERVICE, sur une affectation que la RLS de l'élève vient
 * de lui rendre. Le numéro suit le nombre d'essais déjà faits sur cette affectation ; deux
 * « Vérifier » simultanés se heurtent à la contrainte unique (23505 → `concurrence`), et le
 * nombre d'essais n'est donc jamais dépassé.
 */
export async function enregistrerEssai(
	service: Client,
	entree: {
		exerciceId: string;
		exerciceModifieLe: string;
		affectation: AffectationPourEssai;
		eleveId: string;
		programme: unknown;
		verdict: VerdictExercice;
		maintenant?: Date;
	}
): Promise<ResultatEssai> {
	const { exerciceId, affectation, eleveId } = entree;
	const dejaFaits = await compterEssais(service, affectation.id, eleveId);
	if (dejaFaits === null) return { ok: false, raison: 'panne', cause: 'comptage impossible' };
	if (affectation.max_attempts !== null && dejaFaits >= affectation.max_attempts) {
		return { ok: false, raison: 'epuise', max: affectation.max_attempts };
	}

	const maintenant = entree.maintenant ?? new Date();
	const enRetard =
		affectation.due_date !== null && maintenant.getTime() > Date.parse(affectation.due_date);
	const numero = dejaFaits + 1;
	const { error: erreur } = await service.from('blockly_exercise_attempts').insert({
		exercise_id: exerciceId,
		assignment_id: affectation.id,
		student_id: eleveId,
		attempt_number: numero,
		program: entree.programme as JsonRequis,
		verdict: entree.verdict as unknown as JsonRequis,
		is_correct: entree.verdict.reussi,
		is_late: enRetard,
		exercise_updated_at: entree.exerciceModifieLe
	});
	if (erreur) {
		if (erreur.code === '23505') return { ok: false, raison: 'concurrence' };
		return { ok: false, raison: 'panne', cause: erreur };
	}
	return { ok: true, essai: { numero, max: affectation.max_attempts, enRetard } };
}

/** Nombre d'essais déjà faits par l'élève sur une affectation ; `null` en cas de panne. */
export async function compterEssais(
	client: Client,
	affectationId: string,
	eleveId: string
): Promise<number | null> {
	const { count, error: erreur } = await client
		.from('blockly_exercise_attempts')
		.select('id', { count: 'exact', head: true })
		.eq('assignment_id', affectationId)
		.eq('student_id', eleveId);
	if (erreur || count === null) return null;
	return count;
}

/**
 * Les essais d'un élève sur un exercice, les plus récents d'abord, lus sous la RLS de la
 * personne (l'élève : les siens ; le prof : ceux de tout élève).
 */
export async function lireEssais(
	client: Client,
	exerciceId: string,
	eleveId: string
): Promise<{ essais: EssaiLu[]; erreur: unknown }> {
	const { data, error: erreur } = await client
		.from('blockly_exercise_attempts')
		.select(COLONNES_ESSAI)
		.eq('exercise_id', exerciceId)
		.eq('student_id', eleveId)
		.order('created_at', { ascending: false })
		.order('id', { ascending: true })
		.limit(ESSAIS_LUS_MAX);
	if (erreur) return { essais: [], erreur };
	return {
		essais: (data ?? []).map((ligne) => ({
			id: ligne.id,
			numero: ligne.attempt_number,
			affectationId: ligne.assignment_id,
			programme: ligne.program,
			verdict: ligne.verdict,
			reussi: ligne.is_correct,
			enRetard: ligne.is_late,
			exerciceModifieLe: ligne.exercise_updated_at,
			le: ligne.created_at
		})),
		erreur: null
	};
}

/**
 * Statut d'un élève sur un exercice : « Réussi » acquis pour de bon dès un essai réussi
 * (Q4), « Pas encore » s'il a essayé, « Pas commencé » sinon.
 */
export function statutEleve(essais: readonly { reussi: boolean }[]): StatutEleve {
	if (essais.some((essai) => essai.reussi)) return 'reussi';
	return essais.length > 0 ? 'pas_encore' : 'pas_commence';
}

/**
 * Le tableau des résultats d'un exercice donné, sous la RLS du PROF : élèves des affectations
 * (membres ACTIFS des classes, élèves à leur nom) et élèves qui ont des essais (un essai garde
 * l'élève au tableau même après le retrait de l'affectation ou sa sortie de classe).
 */
export async function lireResultats(
	client: Client,
	exerciceId: string
): Promise<{ lignes: LigneResultat[]; erreur: unknown }> {
	const affectations = await client
		.from('blockly_exercise_assignments')
		.select('class_id, student_id, classes(name)')
		.eq('exercise_id', exerciceId);
	if (affectations.error) return { lignes: [], erreur: affectations.error };

	const classesParEleve = new Map<string, Set<string>>();
	const ajouter = (eleveId: string, classe?: string) => {
		const classes = classesParEleve.get(eleveId) ?? new Set<string>();
		if (classe) classes.add(classe);
		classesParEleve.set(eleveId, classes);
	};

	const nomsDeClasses = new Map<string, string>();
	for (const affectation of affectations.data ?? []) {
		if (affectation.student_id) ajouter(affectation.student_id);
		if (affectation.class_id) {
			nomsDeClasses.set(affectation.class_id, affectation.classes?.name ?? '');
		}
	}
	const classIds = [...nomsDeClasses.keys()];
	if (classIds.length > 0) {
		const membres = await client
			.from('class_members')
			.select('class_id, student_id')
			.in('class_id', classIds)
			.eq('status', 'active');
		if (membres.error) return { lignes: [], erreur: membres.error };
		for (const membre of membres.data ?? []) {
			ajouter(membre.student_id, nomsDeClasses.get(membre.class_id));
		}
	}

	const essais = await client
		.from('blockly_exercise_attempts')
		.select('student_id, is_correct, created_at')
		.eq('exercise_id', exerciceId);
	if (essais.error) return { lignes: [], erreur: essais.error };
	const essaisParEleve = new Map<string, { reussi: boolean; le: string }[]>();
	for (const essai of essais.data ?? []) {
		ajouter(essai.student_id);
		const liste = essaisParEleve.get(essai.student_id) ?? [];
		liste.push({ reussi: essai.is_correct, le: essai.created_at });
		essaisParEleve.set(essai.student_id, liste);
	}

	const eleveIds = [...classesParEleve.keys()];
	if (eleveIds.length === 0) return { lignes: [], erreur: null };
	const profils = await client
		.from('profiles')
		.select('id, firstname, lastname')
		.in('id', eleveIds);
	if (profils.error) return { lignes: [], erreur: profils.error };
	const profilParId = new Map((profils.data ?? []).map((profil) => [profil.id, profil]));

	const lignes = eleveIds.map((eleveId): LigneResultat => {
		const siens = essaisParEleve.get(eleveId) ?? [];
		const profil = profilParId.get(eleveId);
		return {
			eleveId,
			prenom: profil?.firstname ?? '',
			nom: profil?.lastname ?? '',
			classes: [...(classesParEleve.get(eleveId) ?? [])].sort(),
			statut: statutEleve(siens),
			essais: siens.length,
			dernierEssai: siens.reduce<string | null>(
				(dernier, essai) => (dernier === null || essai.le > dernier ? essai.le : dernier),
				null
			)
		};
	});
	lignes.sort(
		(a, b) =>
			a.nom.localeCompare(b.nom, 'fr') ||
			a.prenom.localeCompare(b.prenom, 'fr') ||
			a.eleveId.localeCompare(b.eleveId)
	);
	return { lignes, erreur: null };
}
