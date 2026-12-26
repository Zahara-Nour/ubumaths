/**
 * Lecture du lien d'inscription d'une classe
 * ==========================================
 *
 * `/auth/register?code=…` : la page montre le nom de la classe et celui de l'école, pour que
 * l'élève vérifie qu'il a le bon lien (chantier `lien-inscription-classe`).
 *
 * Question d'accès tranchée par David le 2026-12-08 : toute personne qui a le code d'une classe
 * **aux inscriptions ouvertes** lit, sans compte, le nom de la classe et celui de l'école. Une
 * classe fermée, archivée ou un code inconnu rendent le même `invalid`, sans rien révéler.
 *
 * - Plafond par réseau (`checkClassSignupLinkRateLimitByIP`, fermé en cas de panne) : la page
 *   ne sert pas à essayer des codes au hasard.
 * - Le code est résolu par `resolve_open_class_by_code` avec le client service (la fonction
 *   n'est accordée qu'à `service_role`), comme l'action d'inscription.
 */
import { z } from 'zod';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { checkClassSignupLinkRateLimitByIP } from '#lib/server/rateLimiter.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

export type ClassSignupLink =
	| { status: 'valid'; code: string; className: string; schoolName: string | null }
	| { status: 'invalid' }
	| { status: 'limited'; message: string }
	| { status: 'error' };

// Constantes

const logger = createServerLogger('server/class-signup-link.ts');

/** Mêmes bornes que le champ du formulaire (`registerFormSchema`) */
const linkCodeSchema = z.string().trim().min(1).max(64);

// Functions

function schoolNameOf(schools: unknown): string | null {
	if (schools === null || typeof schools !== 'object') return null;
	const name: unknown = (schools as { name?: unknown }).name;
	return typeof name === 'string' && name.trim() !== '' ? name : null;
}

/**
 * Ce que la page d'inscription montre pour le code de son adresse. Un code mal formé ne
 * consomme pas le plafond et ne touche pas la base.
 */
export async function lookupClassSignupLink(rawCode: string, ip: string): Promise<ClassSignupLink> {
	const parsed = linkCodeSchema.safeParse(rawCode);
	if (!parsed.success) return { status: 'invalid' };
	const code = parsed.data;

	const limit = await checkClassSignupLinkRateLimitByIP(ip);
	if (!limit.allowed) {
		return {
			status: 'limited',
			message: limit.message ?? 'Trop de tentatives. Réessayer plus tard.'
		};
	}

	const service = createServiceRoleClient();
	const { data: classId, error: rpcError } = await service.rpc('resolve_open_class_by_code', {
		p_code: code
	});
	if (rpcError) {
		logger.error('resolve_open_class_by_code failed:', rpcError.message);
		return { status: 'error' };
	}
	if (!classId) return { status: 'invalid' };

	const { data: classRow, error: classError } = await service
		.from('classes')
		.select('name, schools(name)')
		.eq('id', classId)
		.maybeSingle();
	if (classError) {
		logger.error('Lecture de la classe du lien impossible:', classError.message);
		return { status: 'error' };
	}
	if (!classRow) return { status: 'invalid' };

	return {
		status: 'valid',
		code,
		className: classRow.name,
		schoolName: schoolNameOf(classRow.schools)
	};
}
