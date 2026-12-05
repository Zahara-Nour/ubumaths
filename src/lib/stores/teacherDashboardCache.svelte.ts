/**
 * Teacher Dashboard Cache Store
 * ===============================
 *
 * Centralized caching system for teacher dashboard with 4 separate caches:
 * 1. Student Basic Info (2h TTL)
 * 2A. Student Rewards (10min TTL + optimistic)
 * 2B. Student Warnings (10min TTL + optimistic, per period)
 * 3. Class Info (24h TTL)
 *
 * FEATURES:
 * - Automatic TTL-based expiration : une entrée déjà lue est relue toute seule à
 *   son échéance, l'écran garde l'ancienne valeur jusque-là (écart L141)
 * - Manual invalidation
 * - Optimistic UI updates
 * - Composite key for warnings (classId:periodId)
 * - Memory-efficient with auto-cleanup
 *
 * USAGE:
 * ```typescript
 * import { teacherCache } from '#lib/stores/teacherDashboardCache.svelte.ts';
 *
 * // Get rewards with auto-fetch
 * const rewards = await teacherCache.getStudentRewards(classId);
 *
 * // Optimistic update
 * teacherCache.updateGidouillesOptimistic(classId, studentId, +5);
 *
 * // Manual invalidation
 * teacherCache.invalidateRewards(classId);
 * ```
 */

import type {
	BasicStudent,
	StudentRewards,
	StudentWarningCounts,
	ClassInfo,
	CachedStudents,
	CachedRewards,
	CachedWarnings,
	CachedClass,
	CacheStats
} from '#lib/types/teacher-cache.ts';
import type { StudentVipCards } from '#lib/types/vip-card.ts';
import type { ClassWithData } from '#lib/server/students.ts';
import { createLogger } from '#lib/utils/logger.ts';
import { browser } from '$app/env';
import { SvelteMap } from 'svelte/reactivity';

// ============================================================================
// CACHE CLASS
// ============================================================================

export class TeacherDashboardCache {
	// Cache stores with SvelteMap for native reactivity (no $state needed)
	private studentsCache = new SvelteMap<string, CachedStudents>();
	private rewardsCache = new SvelteMap<string, CachedRewards>();
	private warningsCache = new SvelteMap<string, CachedWarnings>();
	private classesCache = new SvelteMap<string, CachedClass>();
	private periodsCache = new SvelteMap<
		string,
		{ currentPeriod: unknown | null; allPeriods: unknown[]; cachedAt: number }
	>();

	// TTL configurations (in milliseconds)
	private readonly STUDENTS_TTL = 2 * 60 * 60 * 1000; // 2 hours
	private readonly REWARDS_TTL = 10 * 60 * 1000; // 10 minutes
	private readonly WARNINGS_TTL = 10 * 60 * 1000; // 10 minutes
	private readonly CLASS_TTL = 24 * 60 * 60 * 1000; // 24 hours
	private readonly PERIODS_TTL = 60 * 60 * 1000; // 1 hour (quasi-static)

	/**
	 * Relecture à l'échéance (écart L141, même comportement que le cache élève,
	 * écart L43, suivi par David le 2026-11-28) : à la fin de sa durée de vie, une
	 * entrée déjà lue (élèves, récompenses, avertissements d'une période, classes)
	 * est relue toute seule. L'écran garde l'ancienne valeur jusqu'à l'arrivée de
	 * la nouvelle. Un onglet caché ne relit pas : il relit au retour sur l'onglet.
	 * Navigateur seulement (le singleton existe aussi au serveur, vide).
	 * Clés : 'students:<classId>', 'rewards:<classId>',
	 * 'warnings:<classId>:<periodId>', 'classes'.
	 */
	private refreshTimers = new Map<string, ReturnType<typeof setTimeout>>();

	/** Nouvel essai après une relecture en échec : 1 minute. */
	private readonly RETRY_DELAY = 60 * 1000;

	/** Relectures en cours (même clé) : une seule à la fois. */
	private refreshing = new Set<string>();

	/**
	 * Compteur d'écritures du cache des classes : une relecture n'est gardée que
	 * si aucune écriture n'a eu lieu pendant qu'elle lisait.
	 */
	private classesWrites = 0;

	/** Écouteur du retour sur l'onglet, retiré par `destroy()`. */
	private readonly onVisibilityChange = () => {
		if (document.visibilityState === 'visible') this.refreshExpired();
	};

	constructor() {
		if (browser) document.addEventListener('visibilitychange', this.onVisibilityChange);
	}

	// Monitoring (controlled by ENABLE_CACHE_MONITORING env variable)
	private readonly monitoringEnabled =
		browser && import.meta.env.VITE_ENABLE_CACHE_MONITORING === 'true';
	private readonly logger = createLogger('teacherDashboardCache.svelte.ts', 'trace');

	/**
	 * Conditional logging helper
	 * Only logs if monitoring is enabled
	 * @private
	 */
	private log(level: 'trace' | 'info' | 'warn' | 'error', message: string, ...args: unknown[]) {
		if (!this.monitoringEnabled) return;
		this.logger[level](message, ...args);
	}

	// ========================================================================
	// GETTERS (Async with auto-fetch)
	// ========================================================================

	/**
	 * Get student basic info for a class
	 * Auto-fetches if cache expired or missing
	 *
	 * Un échec de lecture n'est JAMAIS mis en cache (vaut aussi pour les
	 * récompenses et les avertissements) : la dernière valeur connue, même
	 * expirée, est rendue si elle existe, sinon du vide ; l'accès suivant relit.
	 *
	 * @param classId - The class ID
	 * @returns Promise resolving to array of basic student data
	 */
	async getStudentBasic(classId: string): Promise<BasicStudent[]> {
		const startTime = performance.now();
		const cached = this.studentsCache.get(classId);
		const now = Date.now();

		// Return cached data if fresh
		if (cached && now - cached.fetchedAt < this.STUDENTS_TTL) {
			const elapsed = (performance.now() - startTime).toFixed(2);
			this.log('info', `Cache HIT: Student basic for class ${classId} (${elapsed}ms)`);
			return cached.students;
		}

		const ttlExpired = cached ? 'TTL expired' : 'Not in cache';
		this.log(
			'info',
			`Cache MISS: Student basic for class ${classId} (${ttlExpired}) - Fetching...`
		);

		// Fetch from API
		const students = await this.fetchStudentBasic(classId);
		if (students === null) {
			// Échec : rien n'est stocké, l'accès suivant refera la lecture.
			// On rend la dernière valeur connue, même expirée, sinon du vide.
			return cached?.students ?? [];
		}
		this.studentsCache.set(classId, { students, fetchedAt: now });
		this.armRefresh(`students:${classId}`, now + this.STUDENTS_TTL);

		const elapsed = (performance.now() - startTime).toFixed(2);
		this.log(
			'info',
			`Fetched student basic for class ${classId}: ${students.length} students (${elapsed}ms)`
		);
		return students;
	}

	/**
	 * Get student rewards for a class
	 * Auto-fetches if cache expired or missing
	 *
	 * @param classId - The class ID
	 * @returns Promise resolving to Map of studentId → rewards
	 */
	async getStudentRewards(classId: string): Promise<Map<string, StudentRewards>> {
		const startTime = performance.now();
		const cached = this.rewardsCache.get(classId);
		const now = Date.now();

		// Return cached data if fresh
		if (cached && now - cached.fetchedAt < this.REWARDS_TTL) {
			const elapsed = (performance.now() - startTime).toFixed(2);
			this.log('info', `Cache HIT: Rewards for class ${classId} (${elapsed}ms)`);
			return cached.rewards;
		}

		const ttlExpired = cached ? 'TTL expired' : 'Not in cache';
		this.log('info', `Cache MISS: Rewards for class ${classId} (${ttlExpired}) - Fetching...`);

		// Fetch from API
		const rewards = await this.fetchStudentRewards(classId);
		if (rewards === null) {
			// Échec : rien n'est stocké (voir getStudentBasic)
			return cached?.rewards ?? new SvelteMap();
		}
		this.rewardsCache.set(classId, { rewards, fetchedAt: now });
		this.armRefresh(`rewards:${classId}`, now + this.REWARDS_TTL);

		const elapsed = (performance.now() - startTime).toFixed(2);
		this.log(
			'info',
			`Fetched rewards for class ${classId}: ${rewards.size} students (${elapsed}ms)`
		);
		return rewards;
	}

	/**
	 * Get student warnings for a class and academic period
	 * Auto-fetches if cache expired or missing
	 * Uses composite key: ${classId}:${periodId}
	 *
	 * Note: StudentWarningCounts includes warnings: Warning[] array
	 *
	 * @param classId - The class ID
	 * @param periodId - The academic period ID
	 * @returns Promise resolving to Map of studentId → warning counts (with warnings array)
	 */
	async getStudentWarnings(
		classId: string,
		periodId: string
	): Promise<Map<string, StudentWarningCounts>> {
		const startTime = performance.now();
		const key = `${classId}:${periodId}`;
		const cached = this.warningsCache.get(key);
		const now = Date.now();

		// Return cached data if fresh
		if (cached && now - cached.fetchedAt < this.WARNINGS_TTL) {
			const elapsed = (performance.now() - startTime).toFixed(2);
			this.log('info', `Cache HIT: Warnings for class:period ${key} (${elapsed}ms)`);
			return cached.warnings;
		}

		const ttlExpired = cached ? 'TTL expired' : 'Not in cache';
		this.log('info', `Cache MISS: Warnings for class:period ${key} (${ttlExpired}) - Fetching...`);

		// Fetch from API
		const warnings = await this.fetchStudentWarnings(classId, periodId);
		if (warnings === null) {
			// Échec : rien n'est stocké (voir getStudentBasic)
			return cached?.warnings ?? new SvelteMap();
		}
		this.warningsCache.set(key, { warnings, fetchedAt: now });
		this.armRefresh(`warnings:${key}`, now + this.WARNINGS_TTL);

		const elapsed = (performance.now() - startTime).toFixed(2);
		this.log(
			'info',
			`Fetched warnings for class:period ${key}: ${warnings.size} students (${elapsed}ms)`
		);
		return warnings;
	}

	// ========================================================================
	// SYNC GETTERS (for derived state)
	// ========================================================================

	/**
	 * Get cached rewards synchronously (for $derived)
	 * Dernière valeur connue, même arrivée à échéance (elle est alors en cours de
	 * relecture, écart L141) ; null seulement si rien n'a été lu.
	 *
	 * @param classId - The class ID
	 * @returns Cached rewards map or null
	 */
	getRewardsSync(classId: string): Map<string, StudentRewards> | null {
		return this.rewardsCache.get(classId)?.rewards ?? null;
	}

	/**
	 * Get the rewards SvelteMap for a class (REACTIVE - no TTL check)
	 *
	 * IMPORTANT: Returns the SvelteMap itself so components can call .get()
	 * directly in their $derived, allowing Svelte to track the reactive access.
	 *
	 * @param classId - The class ID
	 * @returns SvelteMap of rewards or null if not cached
	 */
	getRewardsMapReactive(classId: string): Map<string, StudentRewards> | null {
		const cached = this.rewardsCache.get(classId);
		return cached ? cached.rewards : null;
	}

	/**
	 * Get cached warnings synchronously (for $derived)
	 * Dernière valeur connue, même arrivée à échéance (voir getRewardsSync)
	 *
	 * Note: StudentWarningCounts includes warnings: Warning[] array
	 *
	 * @param classId - The class ID
	 * @param periodId - The academic period ID
	 * @returns Cached warnings map (counts + warnings array) or null
	 */
	getWarningsSync(classId: string, periodId: string): Map<string, StudentWarningCounts> | null {
		return this.warningsCache.get(`${classId}:${periodId}`)?.warnings ?? null;
	}

	/**
	 * Get cached students synchronously (for $derived)
	 * Dernière valeur connue, même arrivée à échéance (voir getRewardsSync) ;
	 * tableau vide si rien n'a été lu
	 *
	 * @param classId - The class ID
	 * @returns Cached students array or empty array
	 */
	getStudentsSync(classId: string): BasicStudent[] {
		return this.studentsCache.get(classId)?.students ?? [];
	}

	/**
	 * Check if students are cached for a class (for loading state detection)
	 * Vrai dès qu'une liste a été lue, même arrivée à échéance : elle reste à
	 * l'écran pendant sa relecture (écart L141), sans état de chargement.
	 *
	 * @param classId - The class ID
	 * @returns true if students have been read for this class
	 */
	hasStudentsCached(classId: string): boolean {
		return this.studentsCache.has(classId);
	}

	/**
	 * Get all cached classes synchronously (for $derived)
	 * Dernière liste connue, même arrivée à échéance (voir getRewardsSync) ;
	 * tableau vide si rien n'a été lu
	 *
	 * Converts ClassInfo (Cache 3) to ClassWithData format
	 *
	 * @returns Array of cached classes or empty array
	 */
	getAllClassesSync(): ClassWithData[] {
		const classes: ClassWithData[] = [];

		for (const [_classId, cached] of this.classesCache) {
			// Convert ClassInfo to ClassWithData format
			classes.push({
				id: cached.classInfo.id,
				name: cached.classInfo.name,
				description: cached.classInfo.description,
				join_code: cached.classInfo.join_code,
				is_active: cached.classInfo.is_active,
				created_at: cached.classInfo.created_at,
				updated_at: cached.classInfo.updated_at,
				google_classroom_course_id: cached.classInfo.google_classroom_course_id,
				student_count: cached.classInfo.student_count,
				schedules: cached.classInfo.schedules
			});
		}

		return classes;
	}

	// ========================================================================
	// OPTIMISTIC UPDATES
	// ========================================================================

	/**
	 * Update gidouilles optimistically (instant UI feedback)
	 *
	 * REACTIVITY: Creates new objects and uses .set() to trigger SvelteMap reactivity
	 *
	 * @param classId - The class ID
	 * @param studentId - The student ID
	 * @param delta - The change amount (positive or negative)
	 */
	updateGidouillesOptimistic(classId: string, studentId: string, delta: number): void {
		const cached = this.rewardsCache.get(classId);
		if (!cached) return;

		const rewards = cached.rewards.get(studentId);
		if (!rewards) return;

		// Create new rewards object to trigger reactivity
		const newGidouilles = Math.max(0, Math.round((rewards.gidouilles + delta) * 100) / 100);
		const updatedRewards: StudentRewards = {
			...rewards,
			gidouilles: newGidouilles
		};

		// Create new Map with updated student rewards
		const newRewardsMap = new SvelteMap(cached.rewards);
		newRewardsMap.set(studentId, updatedRewards);

		// Update cache with new object to trigger SvelteMap reactivity.
		// L'échéance repart de maintenant : sinon le gain disparaîtrait à
		// l'échéance de l'ancienne lecture (écart L44).
		this.rewardsCache.set(classId, {
			rewards: newRewardsMap,
			fetchedAt: Date.now()
		});
		this.armRefresh(`rewards:${classId}`, Date.now() + this.REWARDS_TTL);

		this.log(
			'trace',
			`[Cache] Optimistic gidouilles update: student ${studentId} → ${newGidouilles}`
		);
	}

	/**
	 * Update bonus optimistically (instant UI feedback)
	 *
	 * REACTIVITY: Creates new objects and uses .set() to trigger SvelteMap reactivity
	 *
	 * @param classId - The class ID
	 * @param studentId - The student ID
	 * @param delta - The change amount (positive or negative)
	 */
	updateBonusOptimistic(classId: string, studentId: string, delta: number): void {
		const cached = this.rewardsCache.get(classId);
		if (!cached) return;

		const rewards = cached.rewards.get(studentId);
		if (!rewards) return;

		// Create new rewards object to trigger reactivity
		const newBonus = Math.max(0, (rewards.bonus ?? 0) + delta);
		const updatedRewards: StudentRewards = {
			...rewards,
			bonus: newBonus
		};

		// Create new Map with updated student rewards
		const newRewardsMap = new SvelteMap(cached.rewards);
		newRewardsMap.set(studentId, updatedRewards);

		// Update cache with new object to trigger SvelteMap reactivity.
		// L'échéance repart de maintenant : sinon le gain disparaîtrait à
		// l'échéance de l'ancienne lecture (écart L44).
		this.rewardsCache.set(classId, {
			rewards: newRewardsMap,
			fetchedAt: Date.now()
		});
		this.armRefresh(`rewards:${classId}`, Date.now() + this.REWARDS_TTL);

		this.log('trace', `[Cache] Optimistic bonus update: student ${studentId} → ${newBonus}`);
	}

	/**
	 * Update VIP cards optimistically (instant UI feedback)
	 *
	 * REACTIVITY: SvelteMap is automatically reactive. Calling .set() will notify
	 * all $derived/$effect that read from this Map via .get()
	 *
	 * @param classId - The class ID
	 * @param studentId - The student ID
	 * @param vipCards - The new VIP cards object
	 */
	updateVipCardsOptimistic(classId: string, studentId: string, vipCards: StudentVipCards): void {
		const cached = this.rewardsCache.get(classId);
		if (!cached) return;

		const rewards = cached.rewards.get(studentId);
		if (!rewards) return;

		// Create new rewards object with updated VIP cards
		const updatedRewards: StudentRewards = {
			...rewards,
			vip_cards: vipCards
		};

		// Update the SvelteMap - this automatically triggers reactivity
		// for all $derived that read via .get(studentId)
		cached.rewards.set(studentId, updatedRewards);
		// L'échéance repart de maintenant (écart L44, voir updateGidouillesOptimistic)
		this.rewardsCache.set(classId, { ...cached, fetchedAt: Date.now() });
		this.armRefresh(`rewards:${classId}`, Date.now() + this.REWARDS_TTL);

		this.log('trace', `[Cache] Optimistic VIP cards update: student ${studentId}`);
	}

	/**
	 * Add a VIP card optimistically (instant UI feedback)
	 *
	 * @param classId - The class ID
	 * @param studentId - The student ID
	 * @param cardInstance - The new VIP card instance data
	 */
	addVipCardOptimistic(
		classId: string,
		studentId: string,
		cardInstance: { id: string; card_id: string; status: string; granted_at: string }
	): void {
		const cached = this.rewardsCache.get(classId);
		if (!cached) return;

		const rewards = cached.rewards.get(studentId);
		if (!rewards) return;

		// Add the new card to the existing vip_cards
		const currentCards = (rewards.vip_cards || {}) as StudentVipCards;
		const updatedCards: StudentVipCards = {
			...currentCards,
			[cardInstance.id]: {
				cardId: cardInstance.card_id,
				earnedAt: cardInstance.granted_at,
				usedAt: null
			}
		};

		// Update the rewards with the new cards
		const updatedRewards: StudentRewards = {
			...rewards,
			vip_cards: updatedCards
		};

		cached.rewards.set(studentId, updatedRewards);
		// L'échéance repart de maintenant (écart L44, voir updateGidouillesOptimistic)
		this.rewardsCache.set(classId, { ...cached, fetchedAt: Date.now() });
		this.armRefresh(`rewards:${classId}`, Date.now() + this.REWARDS_TTL);
		this.log(
			'trace',
			`[Cache] Optimistic VIP card add: student ${studentId}, card ${cardInstance.card_id}`
		);
	}

	/**
	 * Update warnings optimistically (instant UI feedback)
	 *
	 * REACTIVITY: Creates new Map and uses .set() to trigger SvelteMap reactivity
	 *
	 * @param classId - The class ID
	 * @param periodId - The academic period ID
	 * @param studentId - The student ID
	 * @param counts - The new warning counts
	 */
	updateWarningsOptimistic(
		classId: string,
		periodId: string,
		studentId: string,
		counts: StudentWarningCounts
	): void {
		const key = `${classId}:${periodId}`;
		const cached = this.warningsCache.get(key);
		if (!cached) return;

		// Update the EXISTING SvelteMap to trigger reactivity
		// (Don't create a new SvelteMap - mutate the existing one)
		cached.warnings.set(studentId, counts);
		// Entrée remplacée (même échéance) : une relecture partie avant ne l'écrase pas
		this.warningsCache.set(key, { ...cached });

		const total = counts.C + counts.M + counts.R + counts.T;
		this.log('trace', `[Cache] Optimistic warnings update: student ${studentId}, total: ${total}`);
	}

	// ========================================================================
	// INVALIDATION
	// ========================================================================

	/**
	 * Invalidate student basic cache for a class
	 *
	 * @param classId - The class ID
	 */
	invalidateStudents(classId: string): void {
		this.studentsCache.delete(classId);
		this.disarmRefresh(`students:${classId}`);
		this.log('trace', 'Cache invalidated: students for class:', classId);
	}

	/**
	 * Invalidate rewards cache for a class
	 *
	 * @param classId - The class ID
	 */
	invalidateRewards(classId: string): void {
		this.rewardsCache.delete(classId);
		this.disarmRefresh(`rewards:${classId}`);
		this.log('trace', 'Cache invalidated: rewards for class:', classId);
	}

	/**
	 * Invalidate warnings cache for a specific class and period
	 *
	 * @param classId - The class ID
	 * @param periodId - The academic period ID
	 */
	invalidateWarnings(classId: string, periodId: string): void {
		const key = `${classId}:${periodId}`;
		this.warningsCache.delete(key);
		this.disarmRefresh(`warnings:${key}`);
		this.log('trace', 'Cache invalidated: warnings for class:period:', key);
	}

	/**
	 * Invalidate all warnings for a class (all periods)
	 *
	 * @param classId - The class ID
	 */
	invalidateAllWarningsForClass(classId: string): void {
		const keys = Array.from(this.warningsCache.keys());
		const deleted = keys.filter((key) => {
			if (key.startsWith(`${classId}:`)) {
				this.warningsCache.delete(key);
				this.disarmRefresh(`warnings:${key}`);
				return true;
			}
			return false;
		});
		this.log(
			'trace',
			'[Cache] Invalidated all warnings for class:',
			classId,
			`(${deleted.length} periods)`
		);
	}

	/**
	 * Invalidate class info cache
	 *
	 * @param classId - The class ID
	 */
	invalidateClass(classId: string): void {
		this.classesCache.delete(classId);
		this.classesWrites++;
		if (this.classesCache.size === 0) this.disarmRefresh('classes');
		this.log('trace', 'Cache invalidated: class info for:', classId);
	}

	/**
	 * Clear all caches
	 */
	invalidateAll(): void {
		this.studentsCache.clear();
		this.rewardsCache.clear();
		this.warningsCache.clear();
		this.classesCache.clear();
		this.classesWrites++;
		for (const key of [...this.refreshTimers.keys()]) this.disarmRefresh(key);
		this.log('trace', 'Cache: All caches cleared');
	}

	/**
	 * Arrête les relectures programmées et l'écoute de l'onglet (tests, instance jetée)
	 */
	destroy(): void {
		for (const key of [...this.refreshTimers.keys()]) this.disarmRefresh(key);
		if (browser) document.removeEventListener('visibilitychange', this.onVisibilityChange);
	}

	// ========================================================================
	// RELECTURE À L'ÉCHÉANCE (écart L141)
	// ========================================================================

	/** Programme la relecture d'une entrée à son échéance (remplace la précédente). */
	private armRefresh(key: string, expiresAt: number): void {
		if (!browser) return;
		this.disarmRefresh(key);
		const delay = Math.max(0, expiresAt - Date.now());
		this.refreshTimers.set(
			key,
			setTimeout(() => {
				this.refreshTimers.delete(key);
				// Onglet caché : la relecture attend le retour sur l'onglet
				if (document.visibilityState === 'hidden') return;
				void this.refresh(key);
			}, delay)
		);
	}

	private disarmRefresh(key: string): void {
		const timer = this.refreshTimers.get(key);
		if (timer !== undefined) clearTimeout(timer);
		this.refreshTimers.delete(key);
	}

	/** Retour sur l'onglet : relit les entrées arrivées à échéance pendant l'absence. */
	private refreshExpired(): void {
		const now = Date.now();
		for (const [classId, cached] of this.studentsCache) {
			if (now - cached.fetchedAt >= this.STUDENTS_TTL) void this.refresh(`students:${classId}`);
		}
		for (const [classId, cached] of this.rewardsCache) {
			if (now - cached.fetchedAt >= this.REWARDS_TTL) void this.refresh(`rewards:${classId}`);
		}
		for (const [key, cached] of this.warningsCache) {
			if (now - cached.fetchedAt >= this.WARNINGS_TTL) void this.refresh(`warnings:${key}`);
		}
		for (const cached of this.classesCache.values()) {
			if (now - cached.fetchedAt >= this.CLASS_TTL) {
				void this.refresh('classes');
				break;
			}
		}
	}

	/**
	 * Relit une entrée. Un échec ne touche pas au cache : l'écran garde l'ancienne
	 * valeur, et un nouvel essai part dans une minute (onglet visible).
	 * Le résultat n'est gardé que si l'entrée n'a pas changé pendant la lecture
	 * (mise à jour optimiste, hydratation, lecture refaite, invalidation) : il ne
	 * doit jamais écraser une valeur plus récente.
	 */
	private async refresh(key: string): Promise<void> {
		if (this.refreshing.has(key)) return;
		this.refreshing.add(key);
		try {
			const kept = await this.refreshEntry(key);
			if (kept === 'failed') this.armRefresh(key, Date.now() + this.RETRY_DELAY);
			else if (kept === 'kept') this.log('trace', `[Cache] Relu à l'échéance : ${key}`);
		} finally {
			this.refreshing.delete(key);
			this.rearmIfOrphan(key);
		}
	}

	/**
	 * Relecture jetée (entrée changée pendant la lecture par une écriture qui ne
	 * réarme pas : avertissement optimiste, classe retirée) : l'entrée encore là
	 * retrouve une minuterie à son échéance, sinon elle ne serait plus relue.
	 */
	private rearmIfOrphan(key: string): void {
		if (this.refreshTimers.has(key)) return;
		const expiresAt = this.expiryOf(key);
		if (expiresAt !== null) this.armRefresh(key, expiresAt);
	}

	/** Échéance d'une entrée en cache, null si elle n'y est plus. */
	private expiryOf(key: string): number | null {
		if (key === 'classes') {
			let oldest: number | null = null;
			for (const cached of this.classesCache.values()) {
				if (oldest === null || cached.fetchedAt < oldest) oldest = cached.fetchedAt;
			}
			return oldest === null ? null : oldest + this.CLASS_TTL;
		}
		const [kind, ...rest] = key.split(':');
		const id = rest.join(':');
		if (kind === 'students') {
			const cached = this.studentsCache.get(id);
			return cached ? cached.fetchedAt + this.STUDENTS_TTL : null;
		}
		if (kind === 'rewards') {
			const cached = this.rewardsCache.get(id);
			return cached ? cached.fetchedAt + this.REWARDS_TTL : null;
		}
		const cached = this.warningsCache.get(id);
		return cached ? cached.fetchedAt + this.WARNINGS_TTL : null;
	}

	/** Lit et range une entrée ; dit si le résultat est gardé, écarté ou en échec. */
	private async refreshEntry(key: string): Promise<'kept' | 'dropped' | 'failed'> {
		const now = () => Date.now();
		if (key === 'classes') {
			if (this.classesCache.size === 0) return 'dropped';
			const writes = this.classesWrites;
			const classes = await this.fetchAllClasses();
			if (this.classesWrites !== writes) return 'dropped';
			if (classes === null) return 'failed';
			this.hydrateAllClasses(classes);
			return 'kept';
		}
		const [kind, ...rest] = key.split(':');
		const id = rest.join(':');
		if (kind === 'students') {
			const before = this.studentsCache.get(id);
			if (!before) return 'dropped';
			const students = await this.fetchStudentBasic(id);
			if (this.studentsCache.get(id) !== before) return 'dropped';
			if (students === null) return 'failed';
			this.studentsCache.set(id, { students, fetchedAt: now() });
			this.armRefresh(key, now() + this.STUDENTS_TTL);
			return 'kept';
		}
		if (kind === 'rewards') {
			const before = this.rewardsCache.get(id);
			if (!before) return 'dropped';
			const rewards = await this.fetchStudentRewards(id);
			if (this.rewardsCache.get(id) !== before) return 'dropped';
			if (rewards === null) return 'failed';
			this.rewardsCache.set(id, { rewards, fetchedAt: now() });
			this.armRefresh(key, now() + this.REWARDS_TTL);
			return 'kept';
		}
		// 'warnings:<classId>:<periodId>' : `id` est la clé du cache des avertissements
		const before = this.warningsCache.get(id);
		if (!before) return 'dropped';
		const [classId, periodId] = id.split(':');
		const warnings = await this.fetchStudentWarnings(classId, periodId);
		if (this.warningsCache.get(id) !== before) return 'dropped';
		if (warnings === null) return 'failed';
		this.warningsCache.set(id, { warnings, fetchedAt: now() });
		this.armRefresh(key, now() + this.WARNINGS_TTL);
		return 'kept';
	}

	// ========================================================================
	// API FETCH METHODS
	// ========================================================================

	/**
	 * Fetch student basic info from API
	 * Rend null en cas d'échec (réseau, HTTP), pour que l'appelant ne le stocke pas
	 * @private
	 */
	private async fetchStudentBasic(classId: string): Promise<BasicStudent[] | null> {
		try {
			const response = await fetch(`/api/classes/${classId}/students`, {
				credentials: 'include'
			});
			if (!response.ok) {
				throw new Error(`Impossible de charger les élèves : ${response.statusText}`);
			}
			const data = await response.json();
			return data.students || [];
		} catch (error) {
			console.error('[Cache] Error fetching student basic:', error);
			return null;
		}
	}

	/**
	 * Fetch student rewards from API
	 * Returns SvelteMap for reactive data, ou null en cas d'échec
	 * @private
	 */
	private async fetchStudentRewards(
		classId: string
	): Promise<SvelteMap<string, StudentRewards> | null> {
		try {
			const response = await fetch(`/api/classes/${classId}/gidouilles`, {
				credentials: 'include'
			});
			if (!response.ok) {
				throw new Error(`Impossible de charger les récompenses : ${response.statusText}`);
			}
			const data = await response.json();
			const rewardsMap = new SvelteMap<string, StudentRewards>();

			for (const item of data.gidouilles || []) {
				rewardsMap.set(item.student_id, {
					gidouilles: item.gidouilles || 0,
					bonus: item.bonus || 0,
					vip_cards: item.vip_cards || {}
				});
			}

			return rewardsMap;
		} catch (error) {
			console.error('[Cache] Error fetching rewards:', error);
			return null;
		}
	}

	/**
	 * Fetch student warnings from API
	 * Returns SvelteMap for reactive data, ou null en cas d'échec
	 * @private
	 */
	private async fetchStudentWarnings(
		classId: string,
		periodId: string
	): Promise<SvelteMap<string, StudentWarningCounts> | null> {
		try {
			const response = await fetch(`/api/classes/${classId}/warnings?period_id=${periodId}`, {
				credentials: 'include'
			});
			if (!response.ok) {
				throw new Error(`Impossible de charger les avertissements : ${response.statusText}`);
			}
			const data = await response.json();
			const warningsMap = new SvelteMap<string, StudentWarningCounts>();

			for (const [studentId, counts] of Object.entries(data.warnings || {})) {
				warningsMap.set(studentId, counts as StudentWarningCounts);
			}

			return warningsMap;
		} catch (error) {
			console.error('[Cache] Error fetching warnings:', error);
			return null;
		}
	}

	/**
	 * Lit toutes les classes du prof (`/api/teacher/classes`, comme
	 * TeacherDashboard) ; null en cas d'échec
	 */
	private async fetchAllClasses(): Promise<ClassWithData[] | null> {
		try {
			const response = await fetch('/api/teacher/classes', { credentials: 'include' });
			if (!response.ok) {
				throw new Error(`Impossible de charger les classes : ${response.statusText}`);
			}
			const data: unknown = await response.json();
			if (
				typeof data !== 'object' ||
				data === null ||
				!('classes' in data) ||
				!Array.isArray(data.classes)
			) {
				throw new Error('Réponse des classes mal formée');
			}
			return data.classes as ClassWithData[];
		} catch (error) {
			console.error('[Cache] Error fetching classes:', error);
			return null;
		}
	}

	// ========================================================================
	// HYDRATION METHODS (for pre-filling cache from load functions)
	// ========================================================================

	/**
	 * Hydrate student basic cache from load function data
	 *
	 * @param classId - The class ID
	 * @param students - Array of student data from load function
	 */
	hydrateStudents(classId: string, students: BasicStudent[]): void {
		this.studentsCache.set(classId, {
			students,
			fetchedAt: Date.now()
		});
		this.armRefresh(`students:${classId}`, Date.now() + this.STUDENTS_TTL);
		this.log(
			'trace',
			`[Cache] Hydrated students for class ${classId}: ${students.length} students`
		);
	}

	/**
	 * Hydrate rewards cache from load function data
	 *
	 * Uses SvelteMap for reactive rewards data
	 *
	 * @param classId - The class ID
	 * @param students - Array of students with gidouilles, bonus, and vip_cards
	 */
	hydrateRewards(
		classId: string,
		students: Array<{ id: string; gidouilles: number; bonus: number; vip_cards: StudentVipCards }>
	): void {
		const rewardsMap = new SvelteMap<string, StudentRewards>();

		for (const student of students) {
			rewardsMap.set(student.id, {
				gidouilles: student.gidouilles,
				bonus: student.bonus,
				vip_cards: student.vip_cards
			});
		}

		this.rewardsCache.set(classId, {
			rewards: rewardsMap,
			fetchedAt: Date.now()
		});
		this.armRefresh(`rewards:${classId}`, Date.now() + this.REWARDS_TTL);

		this.log('trace', `[Cache] Hydrated rewards for class ${classId}: ${students.length} students`);
	}

	/**
	 * Hydrate warnings cache from load function data
	 *
	 * Converts regular Map to SvelteMap for reactive warnings data
	 *
	 * @param classId - The class ID
	 * @param periodId - The academic period ID
	 * @param warningsMap - Map of studentId → warning counts
	 */
	hydrateWarnings(
		classId: string,
		periodId: string,
		warningsMap: Map<string, StudentWarningCounts>
	): void {
		const key = `${classId}:${periodId}`;

		// Convert regular Map to SvelteMap for reactivity
		const reactiveWarningsMap = new SvelteMap(warningsMap);

		this.warningsCache.set(key, {
			warnings: reactiveWarningsMap,
			fetchedAt: Date.now()
		});
		this.armRefresh(`warnings:${key}`, Date.now() + this.WARNINGS_TTL);

		this.log(
			'trace',
			`[Cache] Hydrated warnings for class:period ${key}: ${warningsMap.size} students`
		);
	}

	/**
	 * Hydrate class info cache
	 *
	 * @param classId - The class ID
	 * @param classInfo - Class information object
	 */
	hydrateClassInfo(classId: string, classInfo: ClassInfo): void {
		this.classesCache.set(classId, {
			classInfo,
			fetchedAt: Date.now()
		});
		this.classesWrites++;
		this.armRefresh('classes', Date.now() + this.CLASS_TTL);

		this.log('trace', `[Cache] Hydrated class info for class ${classId}`);
	}

	/**
	 * Hydrate cache with all teacher classes
	 *
	 * Accepts ClassWithData array and hydrates Cache 3 for each class
	 *
	 * La liste est COMPLÈTE : une classe en cache absente de la liste (supprimée,
	 * désactivée) est retirée. Ne pas appeler avec une liste issue d'une lecture
	 * en échec.
	 *
	 * @param classes - Array of class data to cache
	 */
	hydrateAllClasses(classes: ClassWithData[]): void {
		const ids = new Set(classes.map((c) => c.id));
		for (const cachedId of Array.from(this.classesCache.keys())) {
			if (!ids.has(cachedId)) this.classesCache.delete(cachedId);
		}
		this.classesWrites++;
		if (classes.length === 0) this.disarmRefresh('classes');
		for (const classData of classes) {
			this.hydrateClassInfo(classData.id, classData);
		}
		this.log('trace', `[Cache] Hydrated ${classes.length} classes`);
	}

	// ========================================================================
	// PERIODS CACHE
	// ========================================================================

	/**
	 * Set periods in cache (currentPeriod + allPeriods)
	 * Key: schoolId
	 */
	setPeriods(schoolId: string, currentPeriod: unknown | null, allPeriods: unknown[]): void {
		this.periodsCache.set(schoolId, {
			currentPeriod,
			allPeriods,
			cachedAt: Date.now()
		});
		this.log('trace', `[Cache] Periods stored for school ${schoolId}`);
	}

	/**
	 * Get periods from cache (sync, reactive, pure - no side effects)
	 * Returns null if not cached or expired
	 * Note: Does NOT delete expired entries to remain pure for $derived usage
	 */
	getPeriodsSync(
		schoolId: string
	): { currentPeriod: unknown | null; allPeriods: unknown[] } | null {
		const cached = this.periodsCache.get(schoolId);
		if (!cached) return null;

		// Check if expired (just return null, don't mutate cache here)
		if (Date.now() - cached.cachedAt > this.PERIODS_TTL) {
			this.log('trace', `[Cache] Periods expired for school ${schoolId}`);
			return null;
		}

		return {
			currentPeriod: cached.currentPeriod,
			allPeriods: cached.allPeriods
		};
	}

	/**
	 * Invalidate periods cache
	 */
	invalidatePeriods(schoolId: string): void {
		this.periodsCache.delete(schoolId);
		this.log('trace', `[Cache] Periods invalidated for school ${schoolId}`);
	}

	// ========================================================================
	// CACHE STATISTICS
	// ========================================================================

	/**
	 * Get cache statistics for monitoring
	 *
	 * @returns Cache statistics object
	 */
	getStats(): CacheStats {
		const totalEntries =
			this.studentsCache.size +
			this.rewardsCache.size +
			this.warningsCache.size +
			this.classesCache.size +
			this.periodsCache.size;

		// Estimate memory: ~1KB per entry (rough estimate)
		const estimatedBytes = totalEntries * 1024;
		const memoryEstimate =
			estimatedBytes < 1024 * 1024
				? `${Math.round(estimatedBytes / 1024)}KB`
				: `${(estimatedBytes / (1024 * 1024)).toFixed(2)}MB`;

		return {
			students: this.studentsCache.size,
			rewards: this.rewardsCache.size,
			warnings: this.warningsCache.size,
			classes: this.classesCache.size,
			periods: this.periodsCache.size,
			totalEntries,
			memoryEstimate
		};
	}

	/**
	 * Log cache statistics to console
	 */
	logStats(): void {
		const stats = this.getStats();
		this.log('trace', '[Cache] Statistics:', stats);
	}
}

// ============================================================================
// SINGLETON EXPORT
// ============================================================================

/**
 * Singleton instance of the teacher dashboard cache
 */
export const teacherCache = new TeacherDashboardCache();
