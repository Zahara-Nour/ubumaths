/**
 * Courriel d'invitation de cours particulier
 * ==========================================
 *
 * Chantier `invitation-cours-particulier` (docs/archive/wip/invitation-cours-particulier-progress.md),
 * PR 2. L'admin invite un élève, quel que soit son âge : le parent reçoit un lien (7 jours,
 * usage unique) qui crée le compte et la classe de l'enfant, et recueille CGU et
 * accord en une fois (décision 1 ; même texte à tout âge, chantier `parcours-inscription`, D9). Habillage commun : `private-lesson-layout.ts`.
 *
 * L'adresse du parent n'apparaît pas dans le courriel ; le prénom est échappé en HTML (il
 * vient d'un formulaire, même si Zod n'y laisse que lettres, espaces, tirets, apostrophes).
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { getSiteUrl } from './parental-consent';
import {
	PRIVATE_LESSON_SIGNATURE_TEXT,
	PRIVATE_LESSON_STYLES,
	privateLessonButton,
	wrapPrivateLessonEmail
} from './private-lesson-layout';

// Types

export interface PrivateLessonInvitationEmailData {
	childFirstname: string;
	/** Toujours Akadada ; n'est plus écrit dans le courriel (David, 2026-12-02). */
	schoolName: string;
	/** Jeton en clair : seule son empreinte est en base. */
	token: string;
	expiresAt: Date;
}

// Functions

export function getPrivateLessonInvitationSubject(data: PrivateLessonInvitationEmailData): string {
	return `Créez l'espace de ${data.childFirstname} sur Chiphre`;
}

/** Page du parent (PR 3) : `/auth/register/invitation/<jeton>`. */
export function getPrivateLessonInvitationLink(token: string): string {
	return `${getSiteUrl()}/auth/register/invitation/${encodeURIComponent(token)}`;
}

function formatDate(date: Date): string {
	return date.toLocaleDateString('fr-FR', {
		weekday: 'long',
		day: 'numeric',
		month: 'long',
		year: 'numeric',
		timeZone: 'Europe/Paris'
	});
}

function introSentence(data: PrivateLessonInvitationEmailData): string {
	return `Pour les cours particuliers de ${data.childFirstname}, voici le lien qui crée son espace sur Chiphre, la plateforme éducative personnelle de M. Le Jolly pour l'enseignement des Mathématiques.`;
}

function stepsSentence(data: PrivateLessonInvitationEmailData): string {
	return `Sur la page du lien, vous choisissez le mot de passe de ${data.childFirstname}, puis vous acceptez les conditions d'utilisation et donnez votre accord. Son identifiant de connexion s'affiche à la fin ; vous le recevez aussi par courriel, avec le lien de votre carnet de liaison.`;
}

const NOT_ME_SENTENCE =
	"Si vous n'attendiez pas cette invitation, ignorez ce courriel : sans votre clic, aucun compte n'est créé.";

export function getPrivateLessonInvitationEmailText(
	data: PrivateLessonInvitationEmailData
): string {
	return `Bonjour,

${introSentence(data)}

${stepsSentence(data)}

Créer l'espace de ${data.childFirstname} :
${getPrivateLessonInvitationLink(data.token)}

Ce lien sert une seule fois et expire le ${formatDate(data.expiresAt)}.

${NOT_ME_SENTENCE}

${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom échappé. */
export function getPrivateLessonInvitationEmailHtml(
	data: PrivateLessonInvitationEmailData
): string {
	const firstname = escapeHtml(data.childFirstname);
	const link = getPrivateLessonInvitationLink(data.token);

	return wrapPrivateLessonEmail(
		`L'espace de ${firstname} sur Chiphre`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        <p>${escapeHtml(stepsSentence(data))}</p>
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(link, `Créer l'espace de ${firstname}`)}
        </div>
        <p style="${PRIVATE_LESSON_STYLES.muted} text-align: center;">
          Ce lien sert une seule fois et expire le <strong>${escapeHtml(formatDate(data.expiresAt))}</strong>.
        </p>
        <hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p style="${PRIVATE_LESSON_STYLES.faint}">${escapeHtml(NOT_ME_SENTENCE)}</p>`
	);
}
