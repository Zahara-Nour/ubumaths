/**
 * Lien d'inscription d'une classe
 * ===============================
 *
 * `/auth/register?code=<code de la classe>` : l'élève qui l'ouvre voit le nom de la classe et
 * de l'école, et n'a pas à recopier le code. Chantier `lien-inscription-classe`.
 *
 * Module pur : la page des classes du prof (copier le lien, QR code) et ses tests l'importent.
 */

// Constantes

/** Le paramètre de l'adresse qui porte le code */
export const CLASS_SIGNUP_CODE_PARAM = 'code';

// Functions

/** Le chemin du lien d'inscription d'une classe (sans origine) */
export function classSignupPath(joinCode: string): string {
	return `/auth/register${classSignupQuery(joinCode)}`;
}

/** `?code=…`, pour garder la classe en passant de l'écran de l'élève à celui du parent */
export function classSignupQuery(joinCode: string): string {
	return `?${CLASS_SIGNUP_CODE_PARAM}=${encodeURIComponent(joinCode)}`;
}
