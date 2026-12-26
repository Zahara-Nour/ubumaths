/**
 * Ce qui compte pour un visiteur dans un plafond par adresse (L152).
 *
 * Une adresse IPv4 est comptée entière. Une adresse IPv6 est comptée par son préfixe /64 :
 * un abonné dispose de tout ce bloc et en change d'adresse à volonté, compter par adresse
 * exacte ne limiterait rien. Une IPv4 écrite en IPv6 (`::ffff:203.0.113.7`) compte comme
 * l'IPv4. Une valeur qui n'est pas une adresse est rendue telle quelle, en minuscules.
 *
 * Seulement pour les compteurs : une adresse gardée comme preuve (consentement parental,
 * suppression de compte) reste l'adresse exacte.
 *
 * @module lib/server/rate-limit-subject
 */

/** Nombre de groupes de 16 bits d'une adresse IPv6, et ceux qui font un /64. */
const IPV6_GROUPS = 8;
const PREFIX_GROUPS = 4;

/** IPv4 entière, ou préfixe /64 d'une IPv6 écrit sous une forme unique. */
export function rateLimitSubject(clientAddress: string): string {
	const address = clientAddress.toLowerCase();
	const mapped = address.match(/^::ffff:(\d+\.\d+\.\d+\.\d+)$/);
	if (mapped) return mapped[1];
	// Même IPv4 écrite en hexadécimal (`::ffff:cb00:7107`) : sinon toutes ces adresses
	// tomberaient dans le préfixe 0:0:0:0 et partageraient un seul compteur.
	const mappedHex = address.match(/^::ffff:([0-9a-f]{1,4}):([0-9a-f]{1,4})$/);
	if (mappedHex) {
		const [high, low] = [parseInt(mappedHex[1], 16), parseInt(mappedHex[2], 16)];
		return [high >> 8, high & 0xff, low >> 8, low & 0xff].join('.');
	}
	if (!address.includes(':')) return address;

	const [head, tail] = address.split('::');
	const headGroups = head ? head.split(':') : [];
	const tailGroups = tail ? tail.split(':') : [];
	const missing = Math.max(IPV6_GROUPS - headGroups.length - tailGroups.length, 0);
	const groups =
		tail === undefined
			? headGroups
			: [...headGroups, ...Array<string>(missing).fill('0'), ...tailGroups];
	return groups
		.slice(0, PREFIX_GROUPS)
		.map((group) => group.replace(/^0+(?=.)/, ''))
		.join(':');
}

/** Groupes de 16 bits qui font un /48. */
const WIDE_PREFIX_GROUPS = 3;

/**
 * Préfixe /48 d'un sujet IPv6 rendu par {@link rateLimitSubject}, pour le second compteur
 * des plafonds par adresse (L224) : un /48 (tunnel IPv6 gratuit) contient 65 536 blocs /64,
 * donc autant de compteurs /64. `null` pour une IPv4 ou une valeur qui n'est pas une adresse :
 * pas de second compteur.
 */
export function wideRateLimitSubject(subject: string): string | null {
	const groups = subject.split(':');
	if (groups.length !== PREFIX_GROUPS) return null;
	return groups.slice(0, WIDE_PREFIX_GROUPS).join(':');
}
