/**
 * Service Worker for UbuMaths PWA caching
 *
 * Caches files from:
 * - /typst/ on our own origin (Typst bundle, WASM, default fonts; versioned paths, D59)
 * - cdn.jsdelivr.net (Pyodide, MathLive)
 * - cdn.plot.ly (Plotly.js)
 * - unpkg.com (MathLive fallback)
 *
 * Strategy: Cache-first for CDN resources
 * This dramatically improves reload times and enables offline usage
 * for the calculator, Python playground, and other tools.
 */

const CACHE_NAME = 'ubumaths-cache-v3';

// Hosts to cache (CDNs with versioned URLs)
const CACHEABLE_HOSTS = [
	'cdn.jsdelivr.net', // Pyodide, MathLive
	'cdn.plot.ly', // Plotly.js
	'unpkg.com' // MathLive fallback
];

// Install: skip waiting to activate immediately
self.addEventListener('install', () => {
	self.skipWaiting();
});

// Activate: clean up old caches and claim clients
self.addEventListener('activate', (event) => {
	event.waitUntil(
		caches
			.keys()
			.then((keys) =>
				Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
			)
			.then(() => self.clients.claim())
	);
});

// Typst served by Chiphre: versioned paths (`src/lib/typst/compiler/typst-assets.ts`)
const CACHEABLE_OWN_PREFIX = '/typst/';

// Fetch: cache-first for CDN resources
self.addEventListener('fetch', (event) => {
	const url = new URL(event.request.url);
	const isOwnTypst =
		url.origin === self.location.origin && url.pathname.startsWith(CACHEABLE_OWN_PREFIX);

	// Only handle cacheable CDN hosts and our own Typst files
	if (!CACHEABLE_HOSTS.includes(url.host) && !isOwnTypst) {
		return;
	}

	// Only cache GET requests
	if (event.request.method !== 'GET') {
		return;
	}

	event.respondWith(
		caches.open(CACHE_NAME).then(async (cache) => {
			// Try cache first (ignoreVary to match regardless of Accept-Encoding etc.)
			const cached = await cache.match(event.request, { ignoreVary: true });
			if (cached) {
				console.log('[SW] Cache hit:', url.pathname);
				return cached;
			}

			// Fetch from network and cache the response
			console.log('[SW] Cache miss, fetching:', url.pathname);
			try {
				const response = await fetch(event.request);
				if (response.ok) {
					// Clone response before caching (response can only be used once)
					cache.put(event.request, response.clone());
				}
				return response;
			} catch (error) {
				// Network failed and no cache - return error
				console.error('[SW] Fetch failed:', url.href, error);
				throw error;
			}
		})
	);
});
