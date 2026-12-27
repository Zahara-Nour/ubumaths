/**
 * Adresses envoyées à l'analytique de Vercel ou écrites au journal des
 * erreurs : le jeton d'un lien personnel n'en sort jamais.
 *
 * Un lien du carnet de liaison (ADR 0040) donne, à qui le détient, le suivi
 * d'un élève mineur : son jeton est un secret. L'analytique reçoit
 * `/carnet/[token]` à la place, jamais le jeton.
 *
 * Même chose pour le lien d'invitation de cours particulier
 * (`/auth/register/invitation/<jeton>`) : il crée le compte d'un enfant ; et pour le lien qui
 * confirme l'adresse d'un élève (`/auth/confirm-email/<jeton>`) ou qui choisit son mot de passe
 * (`/auth/reset-password/parent?u=<compte>&t=<jeton>`).
 *
 * Et pour le lien de consentement parental (`/consent/<jeton>`) : il accorde
 * ou refuse le consentement pour un élève mineur.
 *
 * Et pour les liens de partage d'un cours (`/cours/<jeton>`) et d'un cahier
 * (`/cahier/<jeton>`) : ils ouvrent le contenu d'une classe sans compte (L215).
 * Les sous-pages (`/fiche/<id>`, `/document/<id>`) restent lisibles.
 *
 * Et pour l'abonnement d'agenda du professeur (`/agenda/<jeton>`) : il donne les heures de ses
 * cours particuliers et le nom des classes.
 *
 * Et pour le code de classe du lien d'inscription (`/auth/register?code=<code>`,
 * `/auth/register/parent?code=<code>`) : il fait entrer dans une classe ouverte
 * (L280). Lui est un paramètre, pas un morceau du chemin.
 */

// Constantes

/** `/carnet/<jeton>` et `/carnet/confirmer/<jeton>` ; jeton en base64url. */
const SECRET_PATH = /\/carnet\/(confirmer\/)?[A-Za-z0-9_-]+/g;

/** `/auth/register/invitation/<jeton>` ; jeton en base64url. */
const INVITATION_PATH = /\/auth\/register\/invitation\/[A-Za-z0-9_-]+/g;

/** `/auth/confirm-email/<jeton>` ; jeton en base64url. */
const CONFIRM_EMAIL_PATH = /\/auth\/confirm-email\/[A-Za-z0-9_-]+/g;

/** `/auth/reset-password/parent?u=…&t=…` : compte et jeton sont dans les paramètres. */
const PASSWORD_LINK = /(\/auth\/reset-password\/parent)\?[^\s#"'<>]*/g;

/** `/consent/<jeton>` ; jeton UUID. `/consent/success` reste lisible. */
const CONSENT_PATH =
	/\/consent\/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}/g;

/** `/agenda/<jeton>` ; jeton en base64url. */
const CALENDAR_PATH = /\/agenda\/[A-Za-z0-9_-]{16,}/g;

/**
 * `/cours/<jeton>` et `/cahier/<jeton>` ; jeton alphanumérique de 16 à 64
 * caractères. Un identifiant UUID (`/dashboard/student/cours/<uuid>`) a des
 * tirets : il n'atteint jamais 16 caractères d'affilée et reste lisible.
 */
const SHARE_PATH = /\/(cours|cahier)\/[A-Za-z0-9]{16,}/g;

/**
 * `?code=<code>` de `/auth/register` et `/auth/register/parent`, où qu'il soit parmi les
 * paramètres. Ces deux pages seulement : le `?code=` de `/python` porte un programme.
 */
const CLASS_CODE_PARAM = /(\/auth\/register(?:\/parent)?\/?\?(?:[^\s?#"'<>]*&)?code=)[^\s&#"'<>]+/g;

// Functions

export function redactSecretUrl(url: string): string {
	return url
		.replace(SECRET_PATH, (_m, confirmer: string | undefined) =>
			confirmer ? '/carnet/confirmer/[token]' : '/carnet/[token]'
		)
		.replace(INVITATION_PATH, '/auth/register/invitation/[token]')
		.replace(CONFIRM_EMAIL_PATH, '/auth/confirm-email/[token]')
		.replace(PASSWORD_LINK, '$1')
		.replace(CONSENT_PATH, '/consent/[token]')
		.replace(CALENDAR_PATH, '/agenda/[token]')
		.replace(SHARE_PATH, (_m, page: string) => `/${page}/[token]`)
		.replace(CLASS_CODE_PARAM, '$1[code]');
}

/** À passer en `beforeSend` à Analytics et à Speed Insights. */
export function redactAnalyticsEvent<T extends { url: string }>(event: T): T {
	return { ...event, url: redactSecretUrl(event.url) };
}
