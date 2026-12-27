/**
 * Courriel « Mot de passe oublié » d'un compte à identifiant, au parent ou à l'élève
 * =================================================================================
 *
 * L'adresse du compte est fictive : le lien part à l'adresse personnelle de l'élève s'il en a
 * confirmé une, sinon à celle du parent, confirmée (R1). Il ouvre une page où l'on choisit le
 * mot de passe sans être connecté au compte (R2) ; `pour=eleve` n'y change que les mots. Le jeton est le nôtre (`createChildResetToken`), valable 1 heure.
 */

import { escapeHtml } from '#lib/utils/html-escape.ts';
import { getSiteUrl } from './parental-consent';

// Types

export interface ChildPasswordResetEmailData {
	childFirstname: string;
	loginId: string;
	userId: string;
	token: string;
	/** À qui l'on écrit : vouvoiement du parent, tutoiement de l'élève. */
	recipient: 'student' | 'parent';
}

interface Wording {
	title: string;
	intro: (firstname: string, loginId: string) => string;
	action: string;
	ignore: string;
}

// Constantes

const WORDING: Record<ChildPasswordResetEmailData['recipient'], Wording> = {
	parent: {
		title: 'Nouveau mot de passe pour',
		intro: (firstname, loginId) =>
			`Un nouveau mot de passe a été demandé pour ${firstname} (identifiant : ${loginId}) sur Chiphre.`,
		action: 'Choisir le nouveau mot de passe',
		ignore:
			"Si vous n'êtes pas à l'origine de cette demande, ignorez ce courriel : le mot de passe actuel reste valable."
	},
	student: {
		title: 'Ton nouveau mot de passe,',
		intro: (_firstname, loginId) =>
			`Un nouveau mot de passe a été demandé pour ton compte Chiphre (identifiant : ${loginId}).`,
		action: 'Choisir mon nouveau mot de passe',
		ignore: "Si tu n'as rien demandé, ignore ce courriel : ton mot de passe actuel reste valable."
	}
};

// Functions

export function getChildPasswordResetLink(
	userId: string,
	token: string,
	recipient: ChildPasswordResetEmailData['recipient'] = 'parent'
): string {
	const query = new URLSearchParams({ u: userId, t: token });
	if (recipient === 'student') query.set('pour', 'eleve');
	return `${getSiteUrl()}/auth/reset-password/parent?${query.toString()}`;
}

export function getChildPasswordResetSubject(data: ChildPasswordResetEmailData): string {
	return data.recipient === 'student'
		? 'Ton nouveau mot de passe sur Chiphre'
		: `Nouveau mot de passe pour ${data.childFirstname} sur Chiphre`;
}

export function getChildPasswordResetEmailText(data: ChildPasswordResetEmailData): string {
	const words = WORDING[data.recipient];
	return `Bonjour,

${words.intro(data.childFirstname, data.loginId)}

${words.action} :
${getChildPasswordResetLink(data.userId, data.token, data.recipient)}

Ce lien est valable 1 heure et ne sert qu'une fois.

${words.ignore}

Cordialement,
L'équipe Chiphre`;
}

/** Version HTML : le prénom saisi est échappé. */
export function getChildPasswordResetEmailHtml(data: ChildPasswordResetEmailData): string {
	const words = WORDING[data.recipient];
	const firstname = escapeHtml(data.childFirstname);
	const loginId = escapeHtml(data.loginId);
	const link = escapeHtml(getChildPasswordResetLink(data.userId, data.token, data.recipient));

	return `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">
  <div style="background-color: #f8fafc; border-radius: 8px; padding: 20px; margin-bottom: 20px;">
    <h1 style="color: #1e40af; margin-top: 0;">${words.title} ${firstname}</h1>
    <p>Bonjour,</p>
    <p>${words.intro(`<strong>${firstname}</strong>`, `<strong>${loginId}</strong>`)}</p>
  </div>

  <div style="text-align: center; margin: 30px 0;">
    <a href="${link}" style="display: inline-block; background-color: #2563eb; color: white; text-decoration: none; padding: 15px 30px; border-radius: 8px; font-weight: bold; font-size: 1.1em;">
      ${words.action}
    </a>
  </div>

  <p style="color: #64748b; font-size: 0.9em; text-align: center;">
    Ce lien est valable <strong>1 heure</strong> et ne sert qu'une fois.
  </p>

  <hr style="border: none; border-top: 1px solid #e2e8f0; margin: 30px 0;">

  <p style="color: #94a3b8; font-size: 0.85em;">
    ${words.ignore}
  </p>

  <p style="color: #64748b; font-size: 0.9em;">
    Cordialement,<br>
    L'équipe Chiphre
  </p>
</body>
</html>`;
}
