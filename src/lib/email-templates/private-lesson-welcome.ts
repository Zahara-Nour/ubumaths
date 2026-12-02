/**
 * Courriel final de l'invitation de cours particulier
 * ===================================================
 *
 * Chantier `invitation-cours-particulier` (docs/archive/wip/invitation-cours-particulier-progress.md),
 * PR 3. Le parent vient de créer l'espace de son enfant par le lien reçu : ce courriel lui
 * redit l'identifiant et l'adresse de connexion (phase 0, « Écran final »). Le mot de passe
 * n'y figure jamais : le parent vient de le choisir. Habillage commun : `private-lesson-layout.ts`.
 *
 * Prénom et identifiant échappés en HTML (le prénom vient d'un formulaire de l'admin).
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

export interface PrivateLessonWelcomeEmailData {
	childFirstname: string;
	loginId: string;
}

// Functions

export function getPrivateLessonWelcomeSubject(data: PrivateLessonWelcomeEmailData): string {
	return `L'espace de ${data.childFirstname} est prêt sur Chiphre`;
}

/** Page de connexion : l'enfant y tape son identifiant. */
export function getPrivateLessonLoginLink(): string {
	return `${getSiteUrl()}/auth/login`;
}

function introSentence(data: PrivateLessonWelcomeEmailData): string {
	return `L'espace de ${data.childFirstname} sur Chiphre est créé. Voici de quoi vous connecter.`;
}

function forgottenPasswordSentence(data: PrivateLessonWelcomeEmailData): string {
	return `Si ${data.childFirstname} oublie son mot de passe : sur la page de connexion, « Mot de passe oublié » avec l'identifiant ${data.loginId}. Le lien vous arrivera à cette adresse.`;
}

export function getPrivateLessonWelcomeEmailText(data: PrivateLessonWelcomeEmailData): string {
	return `Bonjour,

${introSentence(data)}

Identifiant : ${data.loginId}
Mot de passe : celui que vous venez de choisir.
Adresse de connexion : ${getPrivateLessonLoginLink()}

${forgottenPasswordSentence(data)}

${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom et identifiant échappés. */
export function getPrivateLessonWelcomeEmailHtml(data: PrivateLessonWelcomeEmailData): string {
	const firstname = escapeHtml(data.childFirstname);
	const loginId = escapeHtml(data.loginId);
	const loginLink = getPrivateLessonLoginLink();

	return wrapPrivateLessonEmail(
		`L'espace de ${firstname} est prêt`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        <div style="text-align: center; margin: 24px 0; padding: 16px; background-color: #f9f7f3; border-radius: 8px;">
          <p style="margin: 0; ${PRIVATE_LESSON_STYLES.muted}">Identifiant de connexion</p>
          <p style="margin: 4px 0 0; font-family: monospace; font-size: 28px; font-weight: bold; letter-spacing: 0.05em; color: #1f1d1a;">${loginId}</p>
          <p style="margin: 8px 0 0; ${PRIVATE_LESSON_STYLES.muted}">Mot de passe : celui que vous venez de choisir.</p>
        </div>
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(loginLink, 'Se connecter')}
          <p style="${PRIVATE_LESSON_STYLES.faint} margin-top: 8px;">${escapeHtml(loginLink)}</p>
        </div>
        <hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(forgottenPasswordSentence(data))}</p>`
	);
}
