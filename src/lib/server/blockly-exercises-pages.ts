/**
 * Pages des exercices Blocs (journal `blockly-playground`, PR 2c) : ce que leurs `load` partagent.
 *
 * Les pages lisent par l'API (`/api/blockly-exercises`, fetch de SvelteKit, cookies de la
 * personne) : la frontière d'accès reste celle de l'API et de la RLS, sans copie ici.
 */
import { error, redirect } from '@sveltejs/kit';

import type { ConfigurationExercice } from '#lib/shared/blockly/exercices/configuration.ts';
import type { NiveauExercice } from '#lib/shared/blockly/exercices/formulaire.ts';

import type { ConfigurationPublique } from './blockly-exercises.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import { requireRole } from './middleware/auth.ts';

const logger = createServerLogger('server/blockly-exercises-pages');

// ============================================================================
// TYPES
// ============================================================================

interface ExerciceCommun {
	id: string;
	title: string;
	instructions: string;
	level: NiveauExercice;
	is_public: boolean;
	starter: Record<string, unknown>;
	/** Archivé par son auteur : hors des listes, ne se donne plus. */
	archived_at: string | null;
	created_at: string;
	updated_at: string;
}

/** Ce que l'auteur reçoit : la solution et la configuration complète. */
export interface ExerciceDeLAuteur extends ExerciceCommun {
	author_id: string;
	solution: Record<string, unknown>;
	configuration: ConfigurationExercice;
}

/** Ce que les autres reçoivent : la configuration publique, sans auteur. */
export interface ExerciceDeLEleve extends ExerciceCommun {
	configuration: ConfigurationPublique;
}

export interface ResumeExercice {
	id: string;
	title: string;
	level: NiveauExercice;
	is_public: boolean;
	archived_at: string | null;
	created_at: string;
	updated_at: string;
}

/** Une affectation telle que l'API la rend au prof (`[id]/affectations`). */
export interface AffectationLue {
	id: string;
	classId: string | null;
	classe: string | null;
	studentId: string | null;
	eleve: string | null;
	dueDate: string | null;
	maxAttempts: number | null;
	le: string;
}

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Page réservée aux profs : connexion d'abord, puis 403 pour un autre rôle. */
export async function exigerProf(locals: App.Locals, url: URL): Promise<void> {
	if (!locals.user) {
		throw redirect(303, `/auth/login?redirectTo=${encodeURIComponent(url.pathname + url.search)}`);
	}
	await requireRole(locals, 'teacher');
}

/** Le visiteur est-il prof ? (boutons « Nouvel exercice », « Mes exercices ») */
export async function estProf(locals: App.Locals): Promise<boolean> {
	if (!locals.user) return false;
	const { data, error: erreur } = await locals.supabase
		.from('profiles')
		.select('role')
		.eq('id', locals.user.id)
		.maybeSingle();
	// Boutons de prof seulement : sans profil lisible, on les cache (journalisé, page servie)
	if (erreur) logger.error('Rôle illisible :', erreur);
	return data?.role === 'teacher';
}

/** Un exercice lu par l'API ; 404 tel quel, le reste en 500. */
export async function lireExercice(
	fetch: typeof globalThis.fetch,
	id: string
): Promise<ExerciceDeLAuteur | ExerciceDeLEleve> {
	const reponse = await fetch(`/api/blockly-exercises/${encodeURIComponent(id)}`);
	if (reponse.status === 404 || reponse.status === 400) throw error(404, 'Exercice introuvable');
	if (!reponse.ok) throw error(500, 'Impossible de charger l’exercice');
	const { exercice } = (await reponse.json()) as {
		exercice: ExerciceDeLAuteur | ExerciceDeLEleve;
	};
	return exercice;
}

export function estDeLAuteur(
	exercice: ExerciceDeLAuteur | ExerciceDeLEleve
): exercice is ExerciceDeLAuteur {
	return 'solution' in exercice;
}

/** Liste lue par l'API (`mine` : celle du prof). */
export async function lireListe(
	fetch: typeof globalThis.fetch,
	parametres: URLSearchParams
): Promise<{ exercices: ResumeExercice[]; total: number }> {
	const reponse = await fetch(`/api/blockly-exercises?${parametres}`);
	if (!reponse.ok)
		throw error(reponse.status === 403 ? 403 : 500, 'Impossible de charger les exercices');
	const { exercices, total } = (await reponse.json()) as {
		exercices: ResumeExercice[];
		total: number;
	};
	return { exercices, total };
}
