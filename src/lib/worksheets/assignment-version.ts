/**
 * Version d'une affectation, vue par le prof (ADR 0050, A4, A7, A8, Q13)
 * ======================================================================
 *
 * Ce que l'écran des affectations dit de la version de la fiche :
 * - le menu du formulaire ne propose que les versions PRÊTES, la plus récente d'abord, et
 *   n'apparaît qu'à partir de deux (A8) ;
 * - une carte d'affectation porte son numéro (« v1 ») dès que la fiche a deux versions, et la
 *   version prête plus récente qu'elle peut prendre (« Passer à la v2 »).
 *
 * @module worksheets/assignment-version
 */

// ============================================================================
// TYPES
// ============================================================================

/** Ce que l'écran lit d'une version de fiche */
export interface AssignableVersion {
	id: string;
	number: number;
	note: string | null;
	status: 'preparing' | 'ready';
}

export interface VersionItem {
	value: string;
	label: string;
}

/** La version d'une affectation sur sa carte ; `null` : fiche à une seule version, rien à dire */
export interface AssignmentVersionBadge {
	number: number;
	/** La version prête la plus récente, si elle est plus récente que celle de l'affectation */
	newer: { id: string; number: number } | null;
}

// ============================================================================
// FONCTIONS
// ============================================================================

/** Les versions prêtes, la plus récente d'abord */
function readyVersions(versions: readonly AssignableVersion[]): AssignableVersion[] {
	return versions.filter((v) => v.status === 'ready').sort((a, b) => b.number - a.number);
}

/** « v2 · exercice 4 retiré » */
export function versionLabel(version: Pick<AssignableVersion, 'number' | 'note'>): string {
	const note = version.note?.trim();
	const number = `v${version.number}`;
	if (!note) return number;
	// Une note qui commence déjà par son numéro (« v2 : exercice 4 retiré ») se lit seule
	return new RegExp(`^${number}\\b`).test(note) ? note : `${number} · ${note}`;
}

/** Choix du menu de version : vide (pas de menu) sous deux versions prêtes */
export function assignableVersionItems(versions: readonly AssignableVersion[]): VersionItem[] {
	const ready = readyVersions(versions);
	if (ready.length < 2) return [];
	return ready.map((v) => ({ value: v.id, label: versionLabel(v) }));
}

/** La version prête la plus récente : celle d'une affectation neuve par défaut (Q1) */
export function latestReadyVersionId(versions: readonly AssignableVersion[]): string | null {
	return readyVersions(versions)[0]?.id ?? null;
}

/** Le badge de version d'une carte d'affectation */
export function assignmentVersionBadge(
	versions: readonly AssignableVersion[],
	assignmentVersionId: string
): AssignmentVersionBadge | null {
	if (versions.length < 2) return null;
	const own = versions.find((v) => v.id === assignmentVersionId);
	if (!own) return null;
	const latest = readyVersions(versions)[0];
	return {
		number: own.number,
		newer: latest && latest.number > own.number ? { id: latest.id, number: latest.number } : null
	};
}

/** « 28 élèves verront la nouvelle composition à leur prochaine ouverture » (A7) */
export function switchVersionMessage(students: number | null): string {
	if (students === null)
		return 'Les élèves verront la nouvelle composition à leur prochaine ouverture.';
	if (students === 0) return 'Aucun élève n’a encore cette fiche.';
	if (students === 1) return '1 élève verra la nouvelle composition à sa prochaine ouverture.';
	return `${students} élèves verront la nouvelle composition à leur prochaine ouverture.`;
}
