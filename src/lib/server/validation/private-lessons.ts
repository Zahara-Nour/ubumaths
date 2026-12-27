/**
 * Invitations de cours particulier : entrées de la page admin
 * ==========================================================
 *
 * Chantier `invitation-cours-particulier` (docs/wip/invitation-cours-particulier-progress.md),
 * PR 2. Mêmes règles de prénom et d'adresse du parent que l'inscription par le parent
 * (`parentRegisterFormSchema`) : le prénom devient l'identifiant de l'enfant (PR 3).
 *
 * PR 3 : le formulaire de la page du parent (`/auth/register/invitation/[token]`).
 */
import { z } from 'zod';
import { uuidSchema } from './common';
import {
	childFirstnameSchema,
	enforcePasswordPolicy,
	parentContactEmailSchema,
	studentEmailSchema
} from './auth';
import { gradeCodeSchema } from './grades';
import { CLASS_NAME_MAX } from '#lib/utils/private-lesson-class-name.ts';

/**
 * Même forme que la contrainte `private_lesson_invitations_parent_email` : une adresse que
 * Zod accepte et que la base refuserait ferait échouer l'envoi en 500.
 */
const DB_EMAIL_PATTERN = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;

/** Choix « Nouvelle classe » de « Inviter un élève ». */
export const NEW_CLASS_CHOICE = 'new';

const parentEmailField = parentContactEmailSchema.pipe(
	z.string().regex(DB_EMAIL_PATTERN, 'Adresse email invalide')
);

/** Nouvelle classe → null ; sinon l'id d'une classe de l'école (vérifié par le serveur). */
const targetClassField = z
	.string()
	.max(36, 'Classe invalide')
	.refine((value) => value === NEW_CLASS_CHOICE || uuidSchema.safeParse(value).success, {
		message: 'Classe invalide'
	})
	.transform((value) => (value === NEW_CLASS_CHOICE ? null : value));

/**
 * Nom de la classe neuve, facultatif : vide ou absent → null, le serveur prend « Jade 4e ».
 * Lettres, chiffres et ponctuation simple : le nom s'affiche partout, jusque dans le salon.
 */
const classNameField = z
	.string()
	.max(200, 'Nom de la classe trop long')
	.optional()
	.transform((value) => value?.normalize('NFC').trim().replace(/\s+/g, ' ') || null)
	.pipe(
		z
			.string()
			.max(CLASS_NAME_MAX, 'Nom de la classe trop long')
			.regex(
				/^[\p{L}\p{M}\p{N} '’.+-]+$/u,
				'Nom de la classe : lettres, chiffres, espaces, tirets et apostrophes seulement'
			)
			.nullable()
	);

/** Adresse de l'élève, facultative (D5) : champ vide ou absent → null. */
const optionalStudentEmailField = z
	.string()
	.trim()
	.max(254, 'Adresse trop longue')
	.optional()
	.transform((value) => value || null)
	.pipe(studentEmailSchema.nullable());

/** « Inviter un élève » : prénom, adresse du parent, niveau (décision 4), classe (D8). */
export const privateLessonInvitationCreateSchema = z.object({
	firstname: childFirstnameSchema,
	parentEmail: parentEmailField,
	grade: gradeCodeSchema,
	targetClassId: targetClassField,
	className: classNameField
});

/** « Passer en cours particulier », sur la fiche d'un élève qui a déjà un compte (S3). */
export const privateLessonTransferCreateSchema = z.object({
	parentEmail: parentEmailField,
	grade: gradeCodeSchema,
	targetClassId: targetClassField,
	className: classNameField,
	studentEmail: optionalStudentEmailField
});

/** « Renvoyer » et « Annuler » : l'invitation visée. */
export const privateLessonInvitationIdSchema = z.object({
	id: uuidSchema
});

/** Case cochée : MyCheckbox envoie `true` dans un champ caché. */
function requiredCheckbox(message: string) {
	return z
		.string()
		.max(8)
		.optional()
		.transform((v) => v === 'true' || v === 'on' || v === '1')
		.refine((v) => v === true, { message });
}

/** Jeton du lien, tel que l'écrit `newToken` (32 octets en base64url : 43 caractères). */
export const privateLessonTokenSchema = z.string().regex(/^[A-Za-z0-9_-]{43}$/);

/**
 * Page du parent : mot de passe de l'enfant (deux fois), adresse de l'élève (facultative), CGU et accord du parent, le même à
 * tout âge (chantier `parcours-inscription`, D9). Le prénom n'est pas un champ : il vient de l'invitation.
 */
export const privateLessonRedeemFormSchema = z
	.object({
		password: z.string().min(8, 'Le mot de passe doit contenir au moins 8 caractères').max(72),
		confirmPassword: z.string().min(1, 'Confirmation du mot de passe requise').max(72),
		studentEmail: optionalStudentEmailField,
		acceptTerms: requiredCheckbox(
			'Acceptation des CGU et de la politique de confidentialité requise'
		),
		consent: requiredCheckbox('Votre accord est nécessaire pour créer le compte')
	})
	.refine((d) => d.password === d.confirmPassword, {
		message: 'Les mots de passe ne correspondent pas',
		path: ['confirmPassword']
	})
	.superRefine((d, ctx) => enforcePasswordPolicy(d.password, ctx));

/** Page du parent, passage d'un compte existant : l'accord seul. */
export const privateLessonTransferConsentSchema = z.object({
	consent: requiredCheckbox('Votre accord est nécessaire')
});

export type PrivateLessonInvitationCreateInput = z.infer<
	typeof privateLessonInvitationCreateSchema
>;
