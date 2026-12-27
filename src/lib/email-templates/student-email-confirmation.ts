/**
 * Courriel à l'élève : confirmer son adresse personnelle
 * ======================================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S4. L'adresse a
 * été saisie par le parent ou par le professeur ; elle ne sert à rien avant ce clic. Le lien
 * ouvre une page avec un bouton (un antivirus qui ouvre le lien ne confirme rien). L'adresse
 * peut être mal tapée : le courriel ne dit ni l'identifiant ni le nom, seulement le prénom.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { formatExpiry } from './carnet';
import { getSiteUrl } from './parental-consent';
import {
	PRIVATE_LESSON_SIGNATURE_TEXT,
	PRIVATE_LESSON_STYLES,
	privateLessonButton,
	wrapPrivateLessonEmail
} from './private-lesson-layout';

// Types

export interface StudentEmailConfirmationData {
	firstname: string;
	/** Compte à identifiant : l'adresse s'ajoute ; sinon elle remplace celle du compte. */
	hasLoginId: boolean;
	token: string;
	expiresAt: Date;
}

// Constantes

const NOT_YOU = `Ce n'est pas toi ? Ignore ce courriel : sans clic, cette adresse ne servira à rien.`;

// Functions

export function getStudentEmailConfirmationLink(token: string): string {
	return `${getSiteUrl()}/auth/confirm-email/${encodeURIComponent(token)}`;
}

export function getStudentEmailConfirmationSubject(): string {
	return 'Chiphre : confirme ton adresse';
}

function introSentence(data: StudentEmailConfirmationData): string {
	const start = data.firstname ? `${data.firstname}, cette adresse` : 'Cette adresse';
	return `${start} a été donnée pour ton compte Chiphre. Confirme-la pour pouvoir t'en servir.`;
}

function effectSentence(data: StudentEmailConfirmationData): string {
	return data.hasLoginId
		? `Ensuite, tu pourras te connecter avec elle ou avec ton identifiant, au choix, et le lien « Mot de passe oublié » t'arrivera ici.`
		: `Ensuite, tu te connecteras avec elle à la place de l'ancienne, et le lien « Mot de passe oublié » t'arrivera ici.`;
}

function expirySentence(data: StudentEmailConfirmationData): string {
	return `Ce lien est valable jusqu'au ${formatExpiry(data.expiresAt)}.`;
}

export function getStudentEmailConfirmationEmailText(data: StudentEmailConfirmationData): string {
	return `Bonjour,

${introSentence(data)}

Confirmer mon adresse :
${getStudentEmailConfirmationLink(data.token)}

${effectSentence(data)}

${expirySentence(data)}

${NOT_YOU}

${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom échappé. */
export function getStudentEmailConfirmationEmailHtml(data: StudentEmailConfirmationData): string {
	const link = escapeHtml(getStudentEmailConfirmationLink(data.token));
	return wrapPrivateLessonEmail(
		'Confirme ton adresse',
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(link, 'Confirmer mon adresse')}
        </div>
        <p>${escapeHtml(effectSentence(data))}</p>
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(expirySentence(data))}</p>
        <hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(NOT_YOU)}</p>`
	);
}
