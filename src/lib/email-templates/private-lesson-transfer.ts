/**
 * Courriel final du passage en cours particulier
 * ==============================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S3 : l'élève avait
 * déjà un compte, le parent vient de donner son accord. Il porte le lien du carnet de liaison
 * (D10). La demande d'accord, elle, est le courriel d'invitation (`isTransfer`).
 *
 * L'identifiant y figure (le parent d'un cours particulier est toujours informé, David,
 * 2026-12-28), SAUF si l'élève n'a pas d'adresse confirmée : « mot de passe oublié » écrirait alors
 * à ce parent, et si son adresse a été mal tapée, un inconnu entrerait dans le compte. Le deviner
 * (prénom + 3 chiffres) est freiné par `checkPasswordResetRateLimitByEmail`.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { PRIVATE_LESSON_SIGNATURE_TEXT, wrapPrivateLessonEmail } from './private-lesson-layout';
import {
	carnetHtml,
	carnetText,
	getPrivateLessonLoginLink,
	loginIdBox,
	type CarnetPart
} from './private-lesson-welcome';

// Types

export type PrivateLessonTransferDoneData = CarnetPart & {
	/** Null : à ne pas dire (voir l'en-tête), ou pas encore créé. */
	loginId: string | null;
};

// Functions

export function getPrivateLessonTransferDoneSubject(data: PrivateLessonTransferDoneData): string {
	return `Chiphre : ${data.childFirstname} est en cours particulier`;
}

function introSentence(data: PrivateLessonTransferDoneData): string {
	return `Merci, votre accord est enregistré : ${data.childFirstname} utilise maintenant Chiphre pour ses cours particuliers.`;
}

function accountSentence(data: PrivateLessonTransferDoneData): string {
	return `Rien à refaire pour se connecter : ${data.childFirstname} garde son compte, son travail et son mot de passe.`;
}

function loginSentence(data: PrivateLessonTransferDoneData): string {
	return `Pour se connecter, ${data.childFirstname} utilise au choix cet identifiant ou son adresse habituelle. Mot de passe oublié, ou jamais choisi (connexion par Google auparavant) : « Mot de passe oublié » sur la page de connexion. Le lien arrive à l'adresse de ${data.childFirstname}.`;
}

function loginText(data: PrivateLessonTransferDoneData): string {
	if (!data.loginId) return '';
	return `
Identifiant : ${data.loginId}
Adresse de connexion : ${getPrivateLessonLoginLink()}

${loginSentence(data)}
`;
}

function loginHtml(data: PrivateLessonTransferDoneData): string {
	if (!data.loginId) return '';
	return `${loginIdBox(data.loginId, 'Mot de passe : inchangé, s’il y en avait un.')}
        <p>${escapeHtml(loginSentence(data))}</p>`;
}

export function getPrivateLessonTransferDoneText(data: PrivateLessonTransferDoneData): string {
	return `Bonjour,

${introSentence(data)}

${accountSentence(data)}
${loginText(data)}${carnetText(data)}
${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom échappé. */
export function getPrivateLessonTransferDoneHtml(data: PrivateLessonTransferDoneData): string {
	return wrapPrivateLessonEmail(
		`Les cours particuliers de ${escapeHtml(data.childFirstname)}`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        <p>${escapeHtml(accountSentence(data))}</p>
        ${loginHtml(data)}
        ${carnetHtml(data)}`
	);
}
