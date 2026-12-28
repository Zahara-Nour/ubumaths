/**
 * Courriel final de l'invitation de cours particulier
 * ===================================================
 *
 * Chantier `invitation-cours-particulier` (docs/archive/wip/invitation-cours-particulier-progress.md),
 * PR 3. Le parent vient de créer l'espace de son enfant par le lien reçu : ce courriel lui
 * redit l'identifiant et l'adresse de connexion (phase 0, « Écran final »). Le mot de passe
 * n'y figure jamais : le parent vient de le choisir. Il porte aussi le lien du carnet de liaison
 * (chantier `parcours-inscription`, D10) : c'est le seul courriel que le parent reçoit. Habillage commun : `private-lesson-layout.ts`.
 *
 * Prénom et identifiant échappés en HTML (le prénom vient d'un formulaire de l'admin).
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { formatExpiry, getCarnetLink, getCarnetLostLink } from './carnet';
import { getSiteUrl } from './parental-consent';
import {
	PRIVATE_LESSON_SIGNATURE_TEXT,
	PRIVATE_LESSON_STYLES,
	privateLessonButton,
	wrapPrivateLessonEmail
} from './private-lesson-layout';

// Types

/** Ce que montre le bloc du carnet, commun au courriel du passage (`private-lesson-transfer.ts`). */
export type CarnetPart = Pick<PrivateLessonWelcomeEmailData, 'childFirstname' | 'carnet'>;

export interface PrivateLessonWelcomeEmailData {
	childFirstname: string;
	loginId: string;
	/** Le parent a donné une adresse pour l'enfant : elle ne sert qu'une fois confirmée. */
	studentEmailGiven: boolean;
	/** Lien du carnet de liaison ; null s'il n'a pas pu être émis (il partira la nuit suivante). */
	carnet: { token: string; expiresAt: Date } | null;
}

// Functions

export function getPrivateLessonWelcomeSubject(data: PrivateLessonWelcomeEmailData): string {
	return `Chiphre : l'espace de ${data.childFirstname} est prêt`;
}

/** Page de connexion : l'enfant y tape son identifiant. */
export function getPrivateLessonLoginLink(): string {
	return `${getSiteUrl()}/auth/login`;
}

function introSentence(data: PrivateLessonWelcomeEmailData): string {
	return `L'espace de ${data.childFirstname} sur Chiphre est créé. Voici de quoi vous connecter.`;
}

function forgottenPasswordSentence(data: PrivateLessonWelcomeEmailData): string {
	const start = `Si ${data.childFirstname} oublie son mot de passe : sur la page de connexion, « Mot de passe oublié » avec l'identifiant ${data.loginId}. Le lien vous arrivera à cette adresse`;
	return data.studentEmailGiven
		? `${start}, ou à celle de ${data.childFirstname} une fois qu'elle est confirmée.`
		: `${start}.`;
}

function carnetSentence(data: CarnetPart): string {
	return `Votre carnet de liaison est une page à vous, sans compte ni mot de passe, pour suivre le travail de ${data.childFirstname} : régularité, révisions en retard, évaluations faites ou non (sans les notes).`;
}

function carnetKeepSentence(expiresAt: Date): string {
	return `Gardez ce courriel : ce lien vous est personnel et sert jusqu'au ${formatExpiry(expiresAt)}.`;
}

export function carnetText(data: CarnetPart): string {
	if (!data.carnet) return '';
	return `
${carnetSentence(data)}

Ouvrir le carnet de ${data.childFirstname} :
${getCarnetLink(data.carnet.token)}

${carnetKeepSentence(data.carnet.expiresAt)} Lien perdu : ${getCarnetLostLink()}
`;
}

/** Bloc du carnet : prénom et liens échappés. */
export function carnetHtml(data: CarnetPart): string {
	if (!data.carnet) return '';
	const link = escapeHtml(getCarnetLink(data.carnet.token));
	const lost = escapeHtml(getCarnetLostLink());
	return `<hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p>${escapeHtml(carnetSentence(data))}</p>
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(link, `Ouvrir le carnet de ${escapeHtml(data.childFirstname)}`)}
        </div>
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(carnetKeepSentence(data.carnet.expiresAt))} <a href="${lost}">Lien perdu&nbsp;?</a></p>`;
}

export function getPrivateLessonWelcomeEmailText(data: PrivateLessonWelcomeEmailData): string {
	return `Bonjour,

${introSentence(data)}

Identifiant : ${data.loginId}
Mot de passe : celui que vous venez de choisir.
Adresse de connexion : ${getPrivateLessonLoginLink()}

${forgottenPasswordSentence(data)}
${carnetText(data)}
${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Encadré de l'identifiant, commun aux courriels ; tout est échappé. */
export function loginIdBox(loginId: string, passwordNote: string): string {
	return `<div style="text-align: center; margin: 24px 0; padding: 16px; background-color: #f9f7f3; border-radius: 8px;">
          <p style="margin: 0; ${PRIVATE_LESSON_STYLES.muted}">Identifiant de connexion</p>
          <p style="margin: 4px 0 0; font-family: monospace; font-size: 28px; font-weight: bold; letter-spacing: 0.05em; color: #1f1d1a;">${escapeHtml(loginId)}</p>
          <p style="margin: 8px 0 0; ${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(passwordNote)}</p>
        </div>`;
}

/** Version HTML : prénom et identifiant échappés. */
export function getPrivateLessonWelcomeEmailHtml(data: PrivateLessonWelcomeEmailData): string {
	const firstname = escapeHtml(data.childFirstname);
	const loginLink = getPrivateLessonLoginLink();

	return wrapPrivateLessonEmail(
		`L'espace de ${firstname} est prêt`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        ${loginIdBox(data.loginId, 'Mot de passe : celui que vous venez de choisir.')}
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(loginLink, 'Se connecter')}
          <p style="${PRIVATE_LESSON_STYLES.faint} margin-top: 8px;">${escapeHtml(loginLink)}</p>
        </div>
        <hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(forgottenPasswordSentence(data))}</p>
        ${carnetHtml(data)}`
	);
}
