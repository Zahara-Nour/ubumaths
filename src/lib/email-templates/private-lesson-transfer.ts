/**
 * Courriel final du passage en cours particulier
 * ==============================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S3 : l'élève avait
 * déjà un compte, le parent vient de donner son accord. Il porte le lien du carnet de liaison
 * (D10). La demande d'accord, elle, est le courriel d'invitation (`isTransfer`).
 *
 * L'identifiant n'y figure PAS : si l'adresse du parent a été mal tapée, un inconnu qui l'aurait
 * demanderait « mot de passe oublié » et entrerait dans le compte. L'élève le connaît déjà. Le
 * deviner (prénom + 3 chiffres) est freiné par `checkPasswordResetRateLimitByEmail`.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { PRIVATE_LESSON_SIGNATURE_TEXT, wrapPrivateLessonEmail } from './private-lesson-layout';
import { carnetHtml, carnetText, type CarnetPart } from './private-lesson-welcome';

// Types

export type PrivateLessonTransferDoneData = CarnetPart;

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

export function getPrivateLessonTransferDoneText(data: PrivateLessonTransferDoneData): string {
	return `Bonjour,

${introSentence(data)}

${accountSentence(data)}
${carnetText(data)}
${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom échappé. */
export function getPrivateLessonTransferDoneHtml(data: PrivateLessonTransferDoneData): string {
	return wrapPrivateLessonEmail(
		`Les cours particuliers de ${escapeHtml(data.childFirstname)}`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        <p>${escapeHtml(accountSentence(data))}</p>
        ${carnetHtml(data)}`
	);
}
