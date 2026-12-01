/**
 * Un rangement ordinaire pour les tests de la mémoire des objets : tableau et
 * tables sans Svelte, entrées des colonnes relues à chaque lecture.
 */

import { listEntriesOf, type ObjectStore } from '../object-memory';

export function plainStore(): ObjectStore {
	return {
		items: [],
		revision: 0,
		cells: new Map(),
		titles: new Map(),
		cellValues: new Map(),
		get listEntries() {
			return listEntriesOf(this.items);
		}
	};
}
