/**
 * Courriel à l'ANCIENNE adresse d'un compte : elle vient d'être remplacée
 * =======================================================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S4. Si la nouvelle
 * adresse a été mal tapée, un inconnu a pu la confirmer : c'est le seul avertissement. L'ancienne
 * adresse peut être celle d'un parent : ni tutoiement ni vouvoiement de l'élève. La nouvelle
 * adresse n'est pas dite.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import {
	PRIVATE_LESSON_SIGNATURE_TEXT,
	PRIVATE_LESSON_STYLES,
	wrapPrivateLessonEmail
} from './private-lesson-layout';

// Types

export interface StudentEmailReplacedData {
	firstname: string;
}

// Constantes

const EFFECT = `Celle-ci n'ouvre plus le compte et n'en recevra plus les courriels. Le mot de passe n'a pas changé.`;
const WARNING = `Ce changement est une surprise ? Prévenir tout de suite le professeur : il peut remettre l'ancienne adresse et donner un nouveau mot de passe.`;

// Functions

export function getStudentEmailReplacedSubject(): string {
	return `Chiphre : l'adresse du compte a changé`;
}

function introSentence(data: StudentEmailReplacedData): string {
	return data.firstname
		? `L'adresse du compte Chiphre de ${data.firstname} vient de changer.`
		: `L'adresse de ce compte Chiphre vient de changer.`;
}

export function getStudentEmailReplacedEmailText(data: StudentEmailReplacedData): string {
	return `Bonjour,

${introSentence(data)} ${EFFECT}

${WARNING}

${PRIVATE_LESSON_SIGNATURE_TEXT}`;
}

/** Version HTML : prénom échappé. */
export function getStudentEmailReplacedEmailHtml(data: StudentEmailReplacedData): string {
	return wrapPrivateLessonEmail(
		`L'adresse du compte a changé`,
		`<p>Bonjour,</p>
        <p>${escapeHtml(introSentence(data))} ${escapeHtml(EFFECT)}</p>
        <hr style="${PRIVATE_LESSON_STYLES.rule}">
        <p>${escapeHtml(WARNING)}</p>`
	);
}
