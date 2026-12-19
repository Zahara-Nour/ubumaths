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
