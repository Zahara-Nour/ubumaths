/**
 * Habillage des courriels de cours particulier
 * ============================================
 *
 * Courriel d'invitation et courriel final de l'invitation de cours particulier
 * (`private-lesson-invitation.ts`, `private-lesson-welcome.ts`) : bandeau crème avec la
 * spirale et « Chiphre », titre à empattements, bouton orange, signature de M. Le Jolly
 * (maquette B choisie par David le 2026-12-02).
 *
 * Mise en page par tableaux et styles en ligne : les messageries ignorent les feuilles de
 * style. Le logo est une image hébergée sur le site ; si la messagerie bloque les images,
 * le texte « Chiphre » et le bouton restent lisibles.
 */

import { getSiteUrl } from './parental-consent';

// Constantes

const CREAM = '#f9f7f3';
const INK = '#1f1d1a';
const TEXT = '#3a3632';
const MUTED = '#6b6560';
/** Orange cuivré : texte blanc à 4,9 : 1 (David, 2026-12-02, maquette B). */
const ORANGE = '#b85309';
const SERIF = "Georgia, 'Times New Roman', serif";

/** Signature de la version texte. */
export const PRIVATE_LESSON_SIGNATURE_TEXT = `Cordialement,
M. Le Jolly
Professeur de mathématiques · chiph.re`;

/** Styles réutilisés par le corps des deux courriels. */
export const PRIVATE_LESSON_STYLES = {
	muted: `color: ${MUTED}; font-size: 14px;`,
	faint: 'color: #9a938b; font-size: 13px;',
	rule: 'border: none; border-top: 1px solid #e7e2da; margin: 28px 0;'
} as const;

// Functions

/** Logo spirale sur fond transparent, 108 px (affiché en 36 px). */
export function getPrivateLessonLogoUrl(): string {
	return `${getSiteUrl()}/images/email/logo-chiphre.png`;
}

/** Bouton orange ; `label` doit être déjà échappé. */
export function privateLessonButton(href: string, label: string): string {
	return `<a href="${href}" style="display: inline-block; background-color: ${ORANGE}; color: #ffffff; text-decoration: none; padding: 15px 30px; border-radius: 8px; font-weight: bold; font-size: 17px;">${label}</a>`;
}

/**
 * Page complète du courriel. Outlook de bureau (moteur de Word) ignore `max-width` : un
 * cadre de 600 px entre commentaires conditionnels, lu par lui seul, l'empêche d'étirer
 * le courriel sur toute la fenêtre ; les autres messageries ne voient que des commentaires.
 * `titleHtml` et `bodyHtml` doivent être déjà échappés : l'habillage n'insère aucune donnée.
 */
export function wrapPrivateLessonEmail(titleHtml: string, bodyHtml: string): string {
	const site = getSiteUrl();
	return `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="margin: 0; padding: 24px 12px; background-color: #ece8e1;">
  <!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 12px; font-family: Arial, sans-serif; color: ${TEXT}; line-height: 1.6;">
    <tr>
      <td style="background-color: ${CREAM}; border-radius: 12px 12px 0 0; border-bottom: 3px solid ${ORANGE}; padding: 20px 24px;">
        <img src="${getPrivateLessonLogoUrl()}" width="36" height="36" alt="" style="vertical-align: middle; border: 0;">
        <span style="font-family: ${SERIF}; font-weight: bold; font-size: 28px; color: ${INK}; vertical-align: middle; margin-left: 8px;">Chiphre</span>
      </td>
    </tr>
    <tr>
      <td style="padding: 28px 32px 8px;">
        <h1 style="font-family: ${SERIF}; color: ${INK}; font-size: 26px; line-height: 1.3; margin: 0 0 16px;">${titleHtml}</h1>
        ${bodyHtml}
        <p style="font-size: 15px; margin: 24px 0 28px;">
          Cordialement,<br>
          <strong>M. Le Jolly</strong><br>
          <span style="color: ${MUTED};">Professeur de mathématiques · <a href="${site}" style="color: ${ORANGE};">chiph.re</a></span>
        </p>
      </td>
    </tr>
  </table>
  <!--[if mso]></td></tr></table><![endif]-->
</body>
</html>`;
}
