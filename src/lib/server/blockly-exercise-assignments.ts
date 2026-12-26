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

/** Une affectation lue pour choisir celle d'un essai (à son nom, ou à sa classe). */
type AffectationCandidate = AffectationPourEssai & Pick<LigneAffectation, 'student_id'>;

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
	| { ok: false; raison: 'trop_gros' }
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

/**
 * Plafond caché quand le prof ne fixe pas de nombre d'essais (David, 2026-12-09) : sans lui,
 * seul le CHECK de 10 000 essais arrêtait un élève, au prix du disque.
 */
export const ESSAIS_PLAFOND_CACHE = 200;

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
	.superRefine((corps, contexte) => {
		const classe = corps.classId !== undefined;
		const eleve = corps.studentId !== undefined;
		if (classe && eleve) {
			contexte.addIssue({
				code: 'custom',
				message: 'Choisis une classe ou un élève, pas les deux.'
			});
		} else if (!classe && !eleve) {
			contexte.addIssue({ code: 'custom', message: 'Choisis une classe ou un élève.' });
		}
		// Ouvrir à une classe : pas de date limite, l'échéance est celle du cahier de texte
		// (mon-travail PR 4, Q21)
		if (classe && corps.dueDate) {
			contexte.addIssue({
				code: 'custom',
				message: 'Pas de date limite pour une classe : l’échéance se donne dans le cahier de texte.'
			});
		}
	});

export type AffectationSaisie = z.infer<typeof affectationSchema>;

export const essaisQuerySchema = z.object({ eleve: z.uuid().optional() });

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Le nombre d'essais permis sur une affectation : celui du prof, sinon le plafond caché. */
export function plafondEssais(affectation: Pick<LigneAffectation, 'max_attempts'>): number {
	return affectation.max_attempts ?? ESSAIS_PLAFOND_CACHE;
}

/**
 * L'affectation de l'élève sur un exercice, lue sous SA RLS (à son nom, ou à une classe où il
 * est actif) : celle demandée (`affectationId`), sinon celle à son nom, sinon la plus ancienne
 * de ses classes (David, 2026-12-09). `null` : l'exercice ne lui est pas donné.
 *
 * À n'appeler qu'avec le client d'un ÉLÈVE : la RLS du prof lui rend toutes les affectations.
 */
export async function trouverAffectation(
	client: Client,
	exerciceId: string,
	eleveId: string,
	affectationId?: string
): Promise<{ affectation: AffectationCandidate | null; erreur: unknown }> {
	let requete = client
		.from('blockly_exercise_assignments')
		.select('id, due_date, max_attempts, student_id')
		.eq('exercise_id', exerciceId);
	if (affectationId !== undefined) requete = requete.eq('id', affectationId);
	const { data, error: erreur } = await requete
		.order('created_at', { ascending: true })
		.order('id', { ascending: true });
	if (erreur) return { affectation: null, erreur };
	const lignes = data ?? [];
	const affectation = lignes.find((ligne) => ligne.student_id === eleveId) ?? lignes[0] ?? null;
	return { affectation, erreur: null };
}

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
	const plafond = plafondEssais(affectation);
	if (dejaFaits >= plafond) return { ok: false, raison: 'epuise', max: plafond };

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
		// CHECK de la table (verdict trop lourd, numéro hors bornes) : l'essai, pas la base.
		if (erreur.code === '23514') return { ok: false, raison: 'trop_gros' };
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
 * L'élève a-t-il un essai réussi sur l'exercice (« Réussi » acquis pour de bon, Q4) ? Compté
 * en base : les essais relus sont bornés (`ESSAIS_LUS_MAX`). `null` en cas de panne.
 */
export async function aReussi(
	client: Client,
	exerciceId: string,
	eleveId: string
): Promise<boolean | null> {
	const { count, error: erreur } = await client
		.from('blockly_exercise_attempts')
		.select('id', { count: 'exact', head: true })
		.eq('exercise_id', exerciceId)
		.eq('student_id', eleveId)
		.eq('is_correct', true);
	if (erreur || count === null) return null;
	return count > 0;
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
 * Statut d'un élève sur un exercice, d'après ses totaux d'essais : « Réussi » acquis pour de
 * bon dès un essai réussi (Q4), « Pas encore » s'il a essayé, « Pas commencé » sinon.
 */
export function statutEleve(total: { essais: number; reussi: boolean } | undefined): StatutEleve {
	if (total === undefined || total.essais === 0) return 'pas_commence';
	return total.reussi ? 'reussi' : 'pas_encore';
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

	// Totaux agrégés en base, une ligne par élève : relire les essais un à un serait coupé à
	// 1 000 lignes par PostgREST (`max_rows`).
	const totaux = await client.rpc('blockly_exercise_attempt_totals', {
		p_exercise_id: exerciceId
	});
	if (totaux.error) return { lignes: [], erreur: totaux.error };
	const totalParEleve = new Map<string, { essais: number; reussi: boolean; dernier: string }>();
	for (const total of totaux.data ?? []) {
		ajouter(total.student_id);
		totalParEleve.set(total.student_id, {
			essais: total.attempts,
			reussi: total.any_correct,
			dernier: total.last_attempt_at
		});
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
		const total = totalParEleve.get(eleveId);
		const profil = profilParId.get(eleveId);
		return {
			eleveId,
			prenom: profil?.firstname ?? '',
			nom: profil?.lastname ?? '',
			classes: [...(classesParEleve.get(eleveId) ?? [])].sort(),
			statut: statutEleve(total),
			essais: total?.essais ?? 0,
			dernierEssai: total?.dernier ?? null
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
