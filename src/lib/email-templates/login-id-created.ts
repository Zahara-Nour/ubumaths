/**
 * Courriel « voici l'identifiant » d'un compte ouvert avec une adresse
 * ===================================================================
 *
 * Chantier `identifiant-cours-particulier` (docs/wip/identifiant-cours-particulier-progress.md).
 * Même texte pour l'élève et pour son parent : ni tutoiement ni vouvoiement. Il ne dit pas
 * l'adresse de l'élève (le parent ne la lit pas), ni le mot de passe.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import {
	PRIVATE_LESSON_SIGNATURE_TEXT,
	PRIVATE_LESSON_STYLES,
	privateLessonButton,
	wrapPrivateLessonEmail
} from './private-lesson-layout';
import { getPrivateLessonLoginLink, loginIdBox } from './private-lesson-welcome';

// Types

export interface LoginIdCreatedData {
	firstname: string;
	loginId: string;
}

// Constantes

const CHOICE = `Pour se connecter, au choix : cet identifiant, ou l'adresse utilisée jusqu'ici. Le mot de passe ne change pas.`;

// Functions

export function getLoginIdCreatedSubject(data: LoginIdCreatedData): string {
	return `Chiphre : l'identifiant de ${data.firstname}`;
}

function introSentence(data: LoginIdCreatedData): string {
	return `Le compte Chiphre de ${data.firstname} a maintenant un identifiant, plus court à taper qu'une adresse.`;
}

export function getLoginIdCreatedText(data: LoginIdCreatedData): string {
	return `Bonjour,

${introSentence(data)}

Identifiant : ${data.loginId}
Adresse de connexion : ${getPrivateLessonLoginLink()}

${CHOICE}

${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom et identifiant échappés. */
export function getLoginIdCreatedHtml(data: LoginIdCreatedData): string {
	return wrapPrivateLessonEmail(
		`L'identifiant de ${escapeHtml(data.firstname)}`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))}</p>
        ${loginIdBox(data.loginId, 'Mot de passe : inchangé.')}
        <div style="text-align: center; margin: 28px 0;">
          ${privateLessonButton(getPrivateLessonLoginLink(), 'Se connecter')}
        </div>
        <p style="${PRIVATE_LESSON_STYLES.muted}">${escapeHtml(CHOICE)}</p>`
	);
}
