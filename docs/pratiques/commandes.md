---
couvre:
  - scripts/gros-process.sh
  - scripts/with-db-lock.sh
  - scripts/check-changed.sh
  - scripts/release.ts
verifie: 2026-12-08
---

# Scripts pnpm — référence

Les commandes `pnpm <script>` de `package.json`, par usage. Revérifiée en entier le 2026-12-08 (`verifie:`).

> Ports : **5176 et suivants** (Claude, un par worktree : si `--strictPort` échoue, prendre le suivant), **5173** (David — jamais), **54321** (Supabase local). `pnpm dev` refuse de démarrer dans le dépôt principal (`scripts/garde-dev-depot-principal.sh`) : pas de serveur de dev hors worktree.
> pnpm 12 : pas d'option `-s` (« unexpected argument »).

## Verrous (Mac mini, 24 Go)

- **Gros process** (`scripts/gros-process.sh`) : `check`, `check:incremental`, `build`, `lint`, `types:cliquet` passent sous **un seul verrou**. Un second sort en **exit 2** en nommant le détenteur : on attend, on ne contourne pas. Pas de verrou en CI ni sur Vercel.
- **Base de dev** (verrou `supabase`, `scripts/with-db-lock.sh`) : `db:start`, `db:stop`, `db:reset`, `db:neuf`, `db:a-jour`, `db:seed-riche`, `db:dev-accounts`.
- **Pile de test** (verrou `supabase-test`, `scripts/pile-de-test.sh`) : `test:integration` (et `:watch`), `test:definer-guard`, `db:test:stop`, `db:test:reset`, `db:types`, `db:types:verifier`. Les tests ne touchent pas la base de dev.
- Mesures (durée, mémoire) : [mesures-mac-mini.md](mesures-mac-mini.md).

_Vérifié le 2026-12-08._

---

## Développement

| Commande            | Effet                                                                             | Notes                                                                       |
| ------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `pnpm dev`          | Serveur Vite (HMR), après la garde « pas dans le dépôt principal » et `db:a-jour` | **`pnpm dev --port 5176 --strictPort`**, dans un worktree — voir ci-dessous |
| `pnpm build`        | Build de production (`vite build`), verrouillé                                    | Identique au build Vercel ; 64 s (non remesuré)                             |
| `pnpm analyze`      | Build + analyse du bundle (`ANALYZE=1`)                                           |                                                                             |
| `pnpm preview`      | Sert le build en local                                                            | Après `pnpm build`                                                          |
| `pnpm kill:servers` | Tue les serveurs restés ouverts                                                   | ⛔ Jamais depuis un worktree : tue 5173 et Supabase                         |
| `pnpm extern:sync`  | Synchronise `extern/` (sources externes en lecture)                               | Local seulement                                                             |

> ⚠️ **Pas de `--` devant le port** : `pnpm dev -- --port 5176` démarre sur **5173**, le port de David (le hook `garde-commandes.py` le refuse). `--strictPort` fait échouer si 5176 est pris, au lieu de dériver en silence.

_Vérifié le 2026-12-08._

---

## Qualité — types, lint, format

| Commande                        | Effet                                                               | Notes                                                                                                               |
| ------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `pnpm check:incremental`        | `svelte-check --tsgo`, même scope que la CI — **le quotidien**      | ~18 s (~20 s à froid, `FRESH=1`), `--tsgo` depuis le 2026-10-10 ; rejoue le résultat si rien n'a changé (`FORCE=1`) |
| `pnpm check`                    | **Le check CI** (`tsconfig.check.json`, heap 8 Go), verrouillé      | 82 s (non remesuré)                                                                                                 |
| `pnpm check:watch`              | `svelte-check` en watch                                             |                                                                                                                     |
| `pnpm check:changed`            | Check des fichiers modifiés (`scripts/check-changed.sh`)            | `check:staged` : fichiers stagés                                                                                    |
| `pnpm lint:fast`                | Toutes les règles de niveau erreur, sans types                      | ~2,5 s ; lancé au `pre-push` (`--push` : commits poussés seuls, sans les non suivis)                                |
| `pnpm lint`                     | ESLint complet avec cache, verrouillé                               | 530 s à froid → **en arrière-plan**                                                                                 |
| `pnpm lint:all`                 | `eslint .` avec cache, sans verrou                                  | Préférer `pnpm lint`                                                                                                |
| `pnpm format "<chemins>"`       | `prettier --write`                                                  | `format:all` : tout le dépôt (lourd)                                                                                |
| `pnpm format:check`             | Prettier `--check` sur les fichiers suivis                          | Lancé au `pre-push` ; `format:check:all` : tout                                                                     |
| `pnpm svelte:autofix <fichier>` | Autofixer Svelte (MCP en CLI)                                       | **Après chaque `.svelte` créé ou modifié**                                                                          |
| `pnpm check:css-tokens`         | Interdit `hsl(var(--x))`                                            | [css-color-tokens.md](css-color-tokens.md)                                                                          |
| `pnpm check:barrels`            | Exports de barils orphelins                                         |                                                                                                                     |
| `pnpm check:await-render`       | Tout `render` de vitest-browser-svelte est attendu                  |                                                                                                                     |
| `pnpm check:ubumark <dossier>`  | Rend à l'écran les formules et blocs ubumark des `.md` d'un dossier |                                                                                                                     |
| `pnpm check:integration-paths`  | Le filtre `paths` du nightly couvre-t-il la suite d'intégration ?   | ~5 s                                                                                                                |
| `pnpm docs:check-links`         | Liens internes des docs                                             |                                                                                                                     |
| `pnpm docs:check-refs`          | Renvois des docs vers le code (fichiers, scripts pnpm)              | `--strict` : exit 1 s'il reste un renvoi mort                                                                       |
| `pnpm docs:check-a-jour`        | Garde « code modifié ⇒ doc modifiée »                               | `--depuis origin/main`, `--couverture` (jouées au pre-push)                                                         |
| `pnpm docs:a-reverifier`        | Docs dont le code a changé après leur date `verifie:`               | `--max N`, `--json` (tâche de nuit) ; signale seulement, sortie 0                                                   |
| `pnpm logs:cliquet`             | Cliquet des `console.*` du code serveur, par fichier                | `--maj` abaisse la référence après une migration vers `createServerLogger` (hausse : `--accepter-hausse`)           |

> Déconseillés : `npx tsc --noEmit` et `svelte-check` classique (sans `--incremental` ni `--tsgo`) meurent sur le tas par défaut de Node (~4 Go, exit 134) ; le hook `garde-commandes.py` les refuse.

_Vérifié le 2026-12-08._

---

## Tests

| Commande                     | Effet                                                           | Notes                                            |
| ---------------------------- | --------------------------------------------------------------- | ------------------------------------------------ |
| `pnpm test:server <chemin>`  | Tests serveur (env node)                                        | Toujours ciblés en local                         |
| `pnpm test:client <chemin>`  | Tests navigateur (`*.svelte.test.ts`)                           | Chromium / Playwright                            |
| `pnpm test:integration`      | Intégration, sur la pile de test (démarrée seule)               | ~180 s (non remesuré) ; `test:integration:watch` |
| `pnpm ecarts`                | Registre des écarts : liste, `rejouer`, `ajouter`               | [registre-des-ecarts.md](registre-des-ecarts.md) |
| `pnpm nuit`                  | Bilan de la tâche de nuit (`--lancer` la joue)                  | [tache-de-nuit.md](tache-de-nuit.md)             |
| `pnpm test:definer-guard`    | Garde des fonctions `SECURITY DEFINER`                          | Verrou Supabase                                  |
| `pnpm test` / `test:changed` | Vitest sur les fichiers modifiés                                |                                                  |
| `pnpm test:e2e`              | Playwright end-to-end                                           |                                                  |
| `pnpm test:verifs` (`:tout`) | Vérifications à l'écran (`e2e/verifs`) ; `:captures` : captures | [tests.md](tests.md)                             |
| `pnpm test:lint-rules`       | Règles ESLint maison                                            |                                                  |

Architecture des tests : [tests.md](tests.md).

_Vérifié le 2026-12-08._

---

## Base de données (Supabase)

| Commande                              | Effet                                                                                        | Notes                                                                                        |
| ------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `pnpm db:start` / `db:stop`           | Supabase local (Docker)                                                                      |                                                                                              |
| `pnpm db:reset`                       | Recrée la base locale en rejouant les migrations (baseline comprise)                         | Verrouillé                                                                                   |
| `pnpm db:a-jour`                      | Base de dev : joue les migrations en attente, sans rien effacer                              | Auto avant `pnpm dev`                                                                        |
| `pnpm db:test:stop` / `db:test:reset` | Pile de test : l'arrêter / la reconstruire                                                   |                                                                                              |
| `pnpm db:seed-riche`                  | Contenu de la prod + 30 élèves fictifs (`eleveNN@local.test`)                                | Après `db:reset`                                                                             |
| `pnpm db:neuf`                        | Remise à neuf : `db:reset` puis `db:seed-riche`, sous un seul verrou                         | Rare ; demande « oui » (`--oui`)                                                             |
| `pnpm db:dev-accounts`                | Comptes de dev locaux                                                                        |                                                                                              |
| `pnpm db:migrate`                     | `supabase db push` vers la base **EU de production**                                         | Conditions : CLAUDE.md §Migrations                                                           |
| `pnpm db:types`                       | Régénère `src/lib/types/database.ts` depuis les **migrations de la branche** (pile de test)  | À commiter avec la migration ; `pnpm db:types:verifier` compare sans écrire (garde de la CI) |
| `pnpm db:types:prod`                  | Compare le schéma de la **prod** au `database.ts` du dépôt (lecture seule, rien n'est écrit) | Depuis le dépôt principal ; joué par `pnpm deploy:prod` avant la version                     |
| `pnpm db:link` / `db:status`          | Lie le projet / compte les profils manquants                                                 |                                                                                              |

Pratiques : [base-de-donnees.md](base-de-donnees.md) · schéma : [../systeme/base-de-donnees.md](../systeme/base-de-donnees.md).

_Vérifié le 2026-12-08._

---

## CI, mise en prod, maintenance

| Commande                                                   | Effet                                                         | Notes                                                                                                                                                                                                                                                                                                                                   |
| ---------------------------------------------------------- | ------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pnpm ci` / `ci:list` / `ci:status` / `ci:fail` / `ci:web` | Suivre, lister, résumer, lire les échecs, ouvrir la CI GitHub | `ci:fail` : logs des seules étapes rouges                                                                                                                                                                                                                                                                                               |
| `pnpm deploy:status` / `status`                            | État du dernier commit de main (CI + Vercel)                  |                                                                                                                                                                                                                                                                                                                                         |
| **`pnpm deploy:prod`**                                     | **Version (CHANGELOG, tag) + avance la branche `production`** | ⛔ **Uniquement sur demande explicite de David** (ADR 0021) ; `--essai` montre ce qui partirait ; `--relancer-ci` relance une fois un échec de CI ; `--migration-apres <horodatage>` laisse une migration destructive pour après ; `--sans-controle-types` saute le contrôle « prod = dépôt » ; `--verifier` revérifie le site en ligne |
| `pnpm release` (`:patch`, `:minor`, `:major`)              | Crée une version seule (`scripts/release.ts`)                 | Appelé par `deploy:prod` ; 1.0.0 = `release:major`, à la main                                                                                                                                                                                                                                                                           |
| `pnpm maintenance:on` / `:off` / `:status`                 | Mode maintenance de la prod (503)                             | Redéploie le dernier déploiement prod                                                                                                                                                                                                                                                                                                   |
| `pnpm vercel:env`                                          | Variables d'env de production (lecture)                       |                                                                                                                                                                                                                                                                                                                                         |
| `pnpm env:pull` / `env:pull:prod`                          | `.env.local` depuis Vercel                                    | ⚠️ vraies clés, ⚠️ secrets de prod                                                                                                                                                                                                                                                                                                      |

`pnpm release` décide le niveau (`feat` → mineur, le reste → patch) puis délègue CHANGELOG, commit et tag à `commit-and-tag-version`, qui sous 1.0.0 rétrograde chaque niveau d'un cran.

_Vérifié le 2026-12-08._

---

## Contenus : questions, relecture, corrections, fiches

| Commande                                                                       | Effet                                                              |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------ |
| `pnpm question:specs`                                                          | Contrôle d'un modèle (`--file` source ou `--template` en base)     |
| `pnpm corrections:generate` / `:check` / `:preview` / `:import` / `:retouches` | Chaîne des corrections (`data/corrections/`)                       |
| `pnpm fiche:verifier`                                                          | Vérifie une fiche PDF ([fiches-exercices.md](fiches-exercices.md)) |
| `pnpm math`                                                                    | Terminal de calcul ([pnpm-math.md](../systeme/pnpm-math.md))       |
| `pnpm openapi:generate`                                                        | Spec OpenAPI                                                       |

Historique (migration de données ponctuelle, à ne relancer qu'en connaissance de cause) : `migrate:sanitize`. Les scripts de l'import TinyMath ont été retirés (import terminé).

## Jeux

`pnpm game:setup-assets` · `game:import-challenges` (navadra) · `game:seed-spells`.

_Vérifié le 2026-12-08._

---

## Autres commandes

| Commande                                                                                                                | Effet                                                                                                                                                                                                                                                          |
| ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pnpm types:cliquet`                                                                                                    | Cliquet des types des tests (`--maj` après corrections), verrouillé                                                                                                                                                                                            |
| `pnpm check:migrations` / `migration:horodatage`                                                                        | Horodatages des migrations (`--pr <n>` avant merge d'une PR de migration) / le prochain horodatage                                                                                                                                                             |
| `pnpm check:migrations-de-donnees`                                                                                      | Garde des tests marqués `@migration-de-donnees`                                                                                                                                                                                                                |
| `pnpm migrer:diese`                                                                                                     | Convertit les imports `$lib/` d'une branche ancienne en `#lib/` (`--essai`)                                                                                                                                                                                    |
| `pnpm db:doc`                                                                                                           | Régénère `docs/systeme/base-de-donnees-tables.md` depuis `database.ts`                                                                                                                                                                                         |
| `pnpm garde:donnees`                                                                                                    | Garde « aucun secret ni adresse réelle » (pre-commit et CI)                                                                                                                                                                                                    |
| `pnpm pr:merger [<n>]`                                                                                                  | Attend la CI, merge, range ([git-workflow.md](git-workflow.md))                                                                                                                                                                                                |
| `pnpm durees`                                                                                                           | Durées CI / PR / mise en prod / Mac mini face à la référence                                                                                                                                                                                                   |
| `pnpm voir <page>` · `pnpm lien` · `pnpm prevenir` · `pnpm retours` · `pnpm doc:captures`                               | [voir-une-page.md](voir-une-page.md) · [captures-de-la-doc.md](captures-de-la-doc.md) · [tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md) · [prevenir-david.md](prevenir-david.md) · [signaler-depuis-la-page.md](signaler-depuis-la-page.md) |
| `pnpm outils`                                                                                                           | Lots des outils manquants (réserver, lancer)                                                                                                                                                                                                                   |
| `pnpm verifs:captures-page`                                                                                             | Page à cocher des captures de `test:verifs:captures`                                                                                                                                                                                                           |
| `pnpm evaluation:verifier` / `:creer` / `:traduire`                                                                     | Évaluations ([evaluations.md](evaluations.md))                                                                                                                                                                                                                 |
| `pnpm surveillance:installer` / `:essai` / `:historique` / `:worktrees` · `menage` · `machine:bilan` · `disque:liberer` | Surveillance et entretien du Mac mini ([alertes-machine.md](alertes-machine.md))                                                                                                                                                                               |
| `pnpm corrections:marquage-espaces` · `constructions:reecrire` · `srs:rejouer-fiches`                                   | Écritures ponctuelles en base : simulation par défaut, `--publier` sur demande de David                                                                                                                                                                        |

_Vérifié le 2026-12-08._
