/**
 * Admin → Cours particuliers
 * ==========================
 *
 * Chantier `invitation-cours-particulier` (docs/wip/invitation-cours-particulier-progress.md),
 * PR 2 ; chantier `parcours-inscription` : tous les âges, choix de la classe. L'admin invite un
 * élève (prénom, adresse du parent, niveau, classe neuve ou existante) ;
 * le parent reçoit un lien de 7 jours qui crée l'espace de l'enfant (page du lien : PR 3).
 *
 * SÉCURITÉ : `requireAdmin` d'abord, à chaque chargement et chaque action. Lectures
 * et écritures des invitations en service role APRÈS la garde : la base n'ouvre aux comptes
 * connectés ni l'écriture, ni le nom de la classe.
 * L'école visée est TOUJOURS celle du réglage `is_private_lessons` (décision 3), relue par
 * le serveur : le formulaire n'en envoie aucune.
 */
import { error, fail } from '@sveltejs/kit';
import type { Actions, PageServerLoad } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { sendPrivateLessonInvitationEmail } from '#lib/server/email/brevo.ts';
import {
	NEW_CLASS_CHOICE,
	privateLessonInvitationCreateSchema,
	privateLessonInvitationIdSchema
} from '#lib/server/validation/private-lessons.ts';
import {
	cancelInvitation,
	createInvitation,
	getPrivateLessonsSchool,
	INVITATION_MAX_SENDS,
	listOpenInvitations,
	listPrivateLessonClasses,
	resendInvitation,
	type RefusalReason
} from '#lib/server/private-lessons/invitations.ts';
import { checkPrivateLessonInvitationRateLimit } from '#lib/server/rateLimiter.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes

const logger = createServerLogger('(protected)/dashboard/admin/cours-particuliers/+page.server');

const NO_SCHOOL_MESSAGE = 'Aucune école n’est réglée pour les cours particuliers.';
const NO_YEAR_MESSAGE =
	'L’école des cours particuliers n’a pas d’année scolaire en cours : créez-la avant d’inviter.';

const REFUSALS: Record<RefusalReason, string> = {
	not_found: 'Invitation introuvable.',
	ended: 'Cette invitation a déjà servi ou a été annulée.',
	in_use: 'Le parent est en train de créer le compte : réessayez dans quelques minutes.',
	busy: 'L’invitation vient de changer : réessayez.',
	cap: `Déjà ${INVITATION_MAX_SENDS} courriels pour cette invitation : annulez-la et créez-en une nouvelle.`,
	class_unavailable: 'Cette classe n’est plus disponible : rechargez la page.',
	class_name_taken:
		'Ce nom de classe est déjà pris : ajoutez un repère, par exemple « Jade 4e mardi ».',
	duplicate:
		'Une invitation est déjà en attente pour cet élève à cette adresse : utilisez « Renvoyer ».'
};

// Functions

/** L'école des cours particuliers, prête à recevoir une invitation ; sinon un refus. */
async function schoolReadyForSending(service: ReturnType<typeof createServiceRoleClient>) {
	const school = await getPrivateLessonsSchool(service);
	if (!school) return { ok: false as const, response: fail(409, { message: NO_SCHOOL_MESSAGE }) };
	if (!school.hasSchoolYear) {
		return { ok: false as const, response: fail(409, { message: NO_YEAR_MESSAGE }) };
	}
	return { ok: true as const, school };
}

function sentMessage(firstname: string, emailSent: boolean): string {
	return emailSent
		? `Invitation envoyée pour ${firstname}.`
		: `Le courriel pour ${firstname} n’est pas parti. Réessayez avec « Renvoyer ».`;
}

export const load: PageServerLoad = async ({ locals }) => {
	const { supabase } = await requireAdmin(locals);
	const service = createServiceRoleClient();

	try {
		const school = await getPrivateLessonsSchool(supabase);
		const [invitations, classes] = school
			? await Promise.all([
					listOpenInvitations(service, school.id),
					listPrivateLessonClasses(service, school.id)
				])
			: [[], []];
		return { school, invitations, classes, maxSends: INVITATION_MAX_SENDS };
	} catch (err) {
		logger.error('Chargement des invitations :', err);
		throw error(500, 'Invitations illisibles');
	}
};

export const actions: Actions = {
	invite: async ({ request, locals }) => {
		const { adminUserId } = await requireAdmin(locals);

		const formData = await request.formData();
		const parsed = privateLessonInvitationCreateSchema.safeParse({
			// Champ absent → chaîne vide : message en français de Zod, pas « Invalid input ».
			firstname: formData.get('firstname') ?? '',
			parentEmail: formData.get('parentEmail') ?? '',
			grade: formData.get('grade') ?? '',
			targetClassId: formData.get('targetClassId') ?? NEW_CLASS_CHOICE,
			className: formData.get('className') ?? undefined
		});
		if (!parsed.success) {
			return fail(400, { message: parsed.error.issues[0].message });
		}

		// Chaque essai envoie un courriel : limite avant toute écriture (décision 9).
		const limit = await checkPrivateLessonInvitationRateLimit(adminUserId);
		if (!limit.allowed) return fail(429, { message: limit.message });

		const service = createServiceRoleClient();
		try {
			const ready = await schoolReadyForSending(service);
			if (!ready.ok) return ready.response;

			const outcome = await createInvitation(service, sendPrivateLessonInvitationEmail, {
				school: ready.school,
				firstname: parsed.data.firstname,
				parentEmail: parsed.data.parentEmail,
				grade: parsed.data.grade,
				targetClassId: parsed.data.targetClassId,
				className: parsed.data.className,
				createdBy: adminUserId
			});
			if (!outcome.ok) return fail(409, { message: REFUSALS[outcome.reason] });
			return {
				success: true,
				emailSent: outcome.emailSent,
				message: sentMessage(outcome.invitation.firstname, outcome.emailSent)
			};
		} catch (err) {
			logger.error('Invitation non créée :', err);
			return fail(500, { message: 'Invitation non créée. Réessayez dans un instant.' });
		}
	},

	resend: async ({ request, locals }) => {
		const { adminUserId } = await requireAdmin(locals);

		const formData = await request.formData();
		const parsed = privateLessonInvitationIdSchema.safeParse({ id: formData.get('id') });
		if (!parsed.success) return fail(400, { message: 'Invitation invalide.' });

		const limit = await checkPrivateLessonInvitationRateLimit(adminUserId);
		if (!limit.allowed) return fail(429, { message: limit.message });

		const service = createServiceRoleClient();
		try {
			const ready = await schoolReadyForSending(service);
			if (!ready.ok) return ready.response;

			const outcome = await resendInvitation(service, sendPrivateLessonInvitationEmail, {
				id: parsed.data.id,
				school: ready.school
			});
			if (!outcome.ok) return fail(409, { message: REFUSALS[outcome.reason] });
			return {
				success: true,
				emailSent: outcome.emailSent,
				message: sentMessage(outcome.invitation.firstname, outcome.emailSent)
			};
		} catch (err) {
			logger.error('Invitation non renvoyée :', err);
			return fail(500, { message: 'Invitation non renvoyée. Réessayez dans un instant.' });
		}
	},

	cancel: async ({ request, locals }) => {
		await requireAdmin(locals);

		const formData = await request.formData();
		const parsed = privateLessonInvitationIdSchema.safeParse({ id: formData.get('id') });
		if (!parsed.success) return fail(400, { message: 'Invitation invalide.' });

		const service = createServiceRoleClient();
		try {
			const school = await getPrivateLessonsSchool(service);
			if (!school) return fail(409, { message: NO_SCHOOL_MESSAGE });

			const outcome = await cancelInvitation(service, { id: parsed.data.id, schoolId: school.id });
			if (!outcome.ok) return fail(409, { message: REFUSALS[outcome.reason] });
			return { success: true, emailSent: false, message: 'Invitation annulée.' };
		} catch (err) {
			logger.error('Invitation non annulée :', err);
			return fail(500, { message: 'Invitation non annulée. Réessayez dans un instant.' });
		}
	}
};
