---
couvre:
  - src/hooks.server.ts
  - src/hooks.client.ts
  - src/app.d.ts
  - src/app.html
  - src/lib/utils/mathlive-styles.ts
  - src/routes/+layout.server.ts
  - src/routes/+layout.ts
  - 'src/routes/(protected)/+layout.server.ts'
verifie: 2026-12-08
---

# Architecture générale

> Revérifiée en entier le 2026-12-08 (`verifie:`).

## À quoi ça sert

Vue d'ensemble pour s'orienter : où vit quoi, comment une requête traverse l'application
(hooks → layouts → page ou endpoint), ce qui se joue entre SSR et hydratation (dont la contrainte
Safari TDZ), et le motif « UI optimiste + envoi groupé ». **Chaque module de `src/lib` a sa doc** :
la carte module → doc est dans [docs/README.md](../README.md#module-de-srclib--sa-doc) — ce
document n'en redécrit aucun. Vocabulaire : [CONTEXT.md](../../CONTEXT.md). Règles : [CLAUDE.md](../../CLAUDE.md).

## Carte du code

```
src/
├── hooks.server.ts     # handle = sequence(...) : peuple event.locals, une fois par requête
├── hooks.client.ts     # surveillance d'erreurs, Web Vitals, détection de gel, lecture des formules (navigateur)
├── app.d.ts            # App.Locals : supabase, safeGetSession, user, profile, requestId, adminSupabase… ; App.Error.detail, App.Error.connexionPerdue
├── routes/
│   ├── +error.svelte       # page d'erreur de tout le site, préchargée partout (cf. page-erreur.md)
│   ├── +layout.server.ts   # racine serveur : renvoie user/profile (lus dans locals), cookies sb-*
│   ├── +layout.ts          # racine universelle : crée le client Supabase (imports DYNAMIQUES, cf. TDZ)
│   ├── (public)/           # pages sans authentification
│   ├── (protected)/        # authentification requise
│   ├── api/                # endpoints +server.ts
│   └── sitemap.xml/        # +server.ts du plan du site
└── lib/
    ├── components/         # ui/ = Shadcn ; MySelect, MyCheckbox…
    ├── server/             # code serveur seulement → serveur.md
    ├── stores/             # état partagé (.svelte.ts, runes), dont le temps réel → realtime.md
    ├── types/              # database.ts (généré) + database-helpers.ts (types dérivés)
    ├── utils/
    └── <module>/           # mathAST, questions, geometry-core, srs, games… → docs/README.md
```

Ordre dans un fichier : Imports → Types → Constantes → Variables → Functions → Components.

## Une requête, de bout en bout

### 1. Les hooks serveur

`src/hooks.server.ts` enchaîne, dans cet ordre : `requestIdHandle` → `maintenanceHandle` (avant
Supabase, pour fonctionner base gelée) → `supabaseHandle` (`src/lib/server/supabase.ts` :
`locals.supabase`, `locals.safeGetSession` vérifié par `getUser()`) → `redirectHandle`
(`src/lib/server/redirectHandle.ts` : anciennes adresses, dont `/login` et `/cas`) →
`userProfileHandle` (`src/lib/server/userProfileHandle.ts` : `locals.user`, `locals.profile` ;
base ou auth indisponible → 503 sans déconnexion) → `accountStatusHandle` (compte non
approuvé : 403 sur API et écritures) → `passwordChangeHandle` (mot de passe provisoire à
changer) → `studentPresenceHandle` (présence de l'élève, une fois par jour, pages seulement :
retour après une pause fêté par le Palotin) → `adminElevationHandle` → `reservedAreasHandle` (`/dev`
admin seul, `/aide-ecriture` prof seul) →
`csrfHandle` → `securityHeadersHandle` → `errorMonitoringHandle`. Détail de chaque maillon :
[auth.md](auth.md#la-chaîne-de-handles) · ce que les hooks font pour tous les endpoints :
[serveur.md](serveur.md#17-ce-que-les-hooks-font-pour-tous).

**`locals` est la source unique d'identité** : les `load` et les endpoints lisent
`locals.user` / `locals.profile`, sans refaire la vérification.

### 2. Les groupes de routes

Les parenthèses créent des groupes de layout SvelteKit, absents de l'URL
(`(protected)/dashboard/+page.svelte` → `/dashboard`).

| Groupe         | Garde                                                                                                     |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| `(public)/`    | aucune                                                                                                    |
| `(protected)/` | `src/routes/(protected)/+layout.server.ts`, avant toute route enfant                                      |
| `api/`         | par endpoint : `requireAuth` / `requireRole` / `requireRoles` (`src/lib/server/middleware/auth.ts`) + Zod |

La garde de `(protected)/` : `requireUserOrRedirect(user)` (`src/lib/server/auth.ts`, redirige vers
`/auth/login`), profil obligatoire (sinon 500 + `logError`), puis **refus par défaut** sur
`profile.status` (`pending` → `/auth/pending-approval` ; tout autre statut que `approved` →
`signOut()` + `/auth/login?error=…`). Elle renvoie aussi l'état du consentement
(`getConsentStatus`). Les rôles plus fins se vérifient dans la page ou l'endpoint. Statuts,
rôles et élévation : [auth.md](auth.md).

### 3. Les endpoints

Conventions (garde de rôle, validation Zod, choix du client Supabase, erreurs, limites de
débit, journalisation) : [serveur.md](serveur.md#1-conventions-dun-endpoint-et-dune-action).
`GET` lit ; `POST` / `PATCH` / `DELETE` écrivent. Zod : [qualite.md](../pratiques/qualite.md#input-validation-with-zod).

## SSR et hydratation

Deux `load` racine, dans l'ordre :

1. **`src/routes/+layout.server.ts`** (serveur) : renvoie `user` et `profile` tels que les hooks
   les ont posés dans `locals`, les seuls cookies `sb-*`, et le catalogue des cartes VIP si une
   session existe.
2. **`src/routes/+layout.ts`** (universel : SSR puis navigateur) : crée le client Supabase
   (`createServerClient` à partir des cookies en SSR, `createBrowserClient` dans le navigateur),
   `depends('supabase:auth')`. Les composants utilisent ce client (`data.supabase`). Dans le
   navigateur, il vérifie d'abord à qui appartiennent les données de travail de l'élève gardées
   dans `localStorage` (`enforceWorkDataOwner`, `src/lib/utils/work-data.ts`) : celles d'un autre
   compte sont effacées et la page rechargée ([conformite/rgpd.md](conformite/rgpd.md)).

**Flux d'auth réactif** : `onAuthStateChange` ne consomme **jamais** la session du rappel (non
vérifiée) ; il appelle `invalidate('supabase:auth')`, qui relance le `load` racine et la
vérification serveur. `SIGNED_IN` du même utilisateur (HMR, retour sur l'onglet) est ignoré, et
`TOKEN_REFRESHED` n'invalide que toutes les 30 min au plus (`REFRESH_INTERVAL_MS`), via
`sessionStorage`, et jamais quand une nouvelle version de l'appli a été déployée depuis le
chargement de l'onglet ([coquille-et-caches.md](coquille-et-caches.md#onglet-resté-ouvert-pendant-un-déploiement)).
Si l'import de `$app/navigation` échoue (fichier supprimé par un déploiement), la connexion ou la
déconnexion recharge la page entière.

### ⚠️ Safari/WebKit TDZ — le chunk du layout racine

Le chunk du layout racine doit rester **< 100 Ko**, sinon iPad/Safari lève
`Cannot access 'universal' before initialization`.

- `@supabase/ssr` et `$app/navigation` sont importés **dynamiquement** dans
  `src/routes/+layout.ts` (`await import(...)`). Jamais d'import statique lourd dans ce fichier.
- Garde CI : `.github/workflows/quality.yml`, après le build, refuse un `nodes/0.*.js` de plus de
  `102400` octets.

Détail : [safari-webkit-tdz.md](../pratiques/safari-webkit-tdz.md).

### Premier affichage : préchargement et CSS

- **Seul le CSS est préchargé.** Le premier handle de `src/hooks.server.ts` passe
  `preload: ({ type }) => type === 'css'` à `resolve` : sans lui, l'en-tête HTTP `Link` de
  chaque page préchargeait aussi ~94 chunks JS (189 Ko brotli sur l'accueil) qui disputaient la
  bande passante aux CSS bloquantes (FCP p75 de l'accueil 3,4 s pour un TTFB de 0,5 s, octobre
  2026). Le JS arrive ensuite en cascade d'imports : hydratation un peu plus tardive, mesurée à
  +0,1 à +0,3 s en labo pour un FCP divisé par 3 à 7 sur réseau lent.
- **Le CSS de MathLive n'est plus chargé sur toutes les pages.** `src/app.html` ne le référence
  plus ; `src/lib/utils/mathlive-styles.ts` importe `mathlive/static.css` depuis le paquet (à
  jour, haché, immuable), et chaque composant qui rend des maths importe ce module. Les polices
  KaTeX restent déclarées dans le document, comme `<math-field>` l'exige à son montage. Le
  plugin Vite `mathliveFontDisplay` (`vite.config.ts`) corrige le `font-display:"swap"` entre
  guillemets que MathLive écrit (invalide : le texte restait invisible jusqu'à 3 s).
- **Un seul script inline dans `src/app.html`**, avant `%sveltekit.head%` : il lit le réglage
  `easyReading` du navigateur et pose la classe `lecture-facilitee` sur `<html>` avant le premier
  affichage (sinon le texte passait d'Inter à Luciole au chargement). Cf.
  [coquille-et-caches.md](coquille-et-caches.md) § Réglage « Lecture facilitée ».
- **Cache de `static/`** : règles `headers` de `vercel.json` (polices 30 j, images, sons et CSS
  1 j, avec `stale-while-revalidate`) ; ces fichiers étaient revalidés à chaque visite.

## Motif : UI optimiste + envoi groupé

Pour les mises à jour fréquentes (compteurs, quantités) : la mise à jour s'applique tout de suite
à l'écran, les clics s'**accumulent** pendant 500 ms, puis un seul envoi part ; en cas d'échec,
on retire le delta accumulé et on affiche un toast d'erreur. Référence vivante :
`src/routes/(protected)/dashboard/teacher/gamification/rewards/+page.svelte`
(`debouncedUpdateStudent`, `debouncedUpdateStudentBonus`, `debouncedUpdateClass`, cache prof
`updateGidouillesOptimistic`). UI optimiste seule (sans regroupement), avec retour arrière :
`src/routes/(protected)/dashboard/student/inventory/+page.svelte`.

Réactivité : **événement → handler → mise à jour du state → mise à jour du DOM** ; `$effect`
réservé aux effets de bord ([svelte-typescript.md](../pratiques/svelte-typescript.md)).

## Systèmes volumineux (pointeurs)

- **Questions** (`src/lib/questions/`, API publique `src/lib/questions/index.ts` :
  `generateInstance`, `resolveVariables`… ; génération dans `src/lib/questions/generator/`) →
  [questions.md](questions.md). Agent : `pedagogy-expert`.
- **mathAST** (`src/lib/mathAST/`) → [mathast/](mathast/README.md). Invariants structurels
  stricts ; agent : `mathast-expert`.

## Serveur de développement

Jamais dans le dépôt principal : dans un worktree, `pnpm dev --port 5176 --strictPort` (5176 et suivants ; 5173 est celui de David, jamais). Règles et autres commandes : [CLAUDE.md](../../CLAUDE.md), [commandes.md](../pratiques/commandes.md).

## Décisions

- Branche `production` et mise en prod manuelle : [ADR 0021](../adr/0021-branche-production-mise-en-prod-manuelle.md).
- Autres décisions d'architecture : [docs/adr/](../adr/).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
