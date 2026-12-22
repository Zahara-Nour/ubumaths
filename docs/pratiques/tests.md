---
rubrique: claude
couvre:
  - vitest.base.config.ts
  - vitest.integration.config.ts
  - vitest.definer-guard.config.ts
  - vitest-setup-client.ts
  - vitest-setup-server.ts
  - playwright.config.ts
  - playwright.verifs.config.ts
  - 'tests/helpers/**'
  - 'e2e/verifs/helpers/**'
verifie: 2026-12-08
---

# Les tests

Doc unique du système de tests : où ranger un test, quel runner l'exécute, ce qui tourne où,
comment écrire un test d'intégration contre la base. Les scripts pnpm sont résumés dans
[commandes.md](commandes.md) ; le workflow TDD collaboratif est dans
[CLAUDE.md §Planning](../../CLAUDE.md).

---

## En clair

### Ce que ça fait

Un test est un petit programme qui vérifie qu'une partie du site fait ce qu'elle doit : une
fonction rend le bon résultat, un élève ne voit pas les données d'un autre, un bouton mène à la
bonne page. Chiphre en a plusieurs milliers, de quatre sortes :

1. **les tests rapides**, rangés à côté du code qu'ils vérifient : un calcul, une correction de
   réponse, l'affichage d'un composant ;
2. **les tests contre la base de données** (plus de 700) : ils jouent un vrai prof, un vrai élève
   fictif, et vérifient les règles d'accès ; ce sont eux qui protègent les données des élèves ;
3. **les vérifications à l'écran** (plus de 130 fichiers) : un navigateur ouvre une page, clique,
   tape, et regarde le résultat, sur ordinateur et téléphone ;
4. **les preuves des écarts** : un test par défaut connu, rouge tant qu'il n'est pas réparé.

Les vérifications automatiques de chaque PR (la « CI ») jouent les tests rapides à chaque fois,
et ceux de la base quand la PR touche au code qu'ils couvrent ; toute la suite de la base tourne
aussi chaque nuit. Les vérifications à l'écran et les preuves des écarts ne tournent pas en CI :
la tâche de nuit du Mac mini les rejoue.

Exemple : une fonction de la base qui passait outre les règles d'accès a été « vérifiée » par un
test sans élève connecté ; la fonction sortait avant de faire son travail, le test était vert, et
elle est partie cassée en ligne. Depuis, un test d'accès se joue toujours avec un compte connecté,
et avec un second compte qui doit être refusé.

### Comment s'en servir

**David** :

- valide en français, avant que Claude ne code, ce que la fonctionnalité doit faire : le cas
  normal, le cas limite, le cas d'erreur ; c'est ce que les tests vérifieront ;
- ne vérifie à la main que ce que Claude ne peut pas voir : un vrai iPhone, le vidéoprojecteur,
  le site en ligne avec un vrai compte, un courriel reçu pour de vrai. Ces vérifications sont
  listées dans un seul fichier, avec ce que Claude a déjà vu.

**Claude** :

- écrit les tests d'abord, les voit échouer, puis écrit le code qui les fait passer ;
- range chaque test à sa place (à côté du code s'il le peut) et ne lance en local que ceux qu'il
  touche : la suite complète, c'est la CI ;
- teste toute règle d'accès contre la vraie base, avec un compte connecté et un compte refusé ;
- regarde lui-même à l'écran ce qu'il livre avant de demander quoi que ce soit à David.

### Les décisions et pourquoi

- **Tests d'abord, sur une description validée** : un test écrit après le code a tendance à
  vérifier ce que le code fait, bug compris.
- **Un test à côté de son code** : on le trouve, on le met à jour avec lui.
- **Aucun test ne lit la doc** (2026-10-08) : un changement de doc part sans CI ; un test qui
  en dépendrait casserait en silence. Ce qu'un test doit lire en est une copie figée.
- **Un test sans aucune vérification échoue** : un test qui ne vérifie rien passerait toujours.
- **Vérifier soi-même avant de demander** (David, 2026-11-23) : David est presque toujours à
  distance ; chaque vérification à la main lui coûte un déplacement.

### Ce qu'on pourrait améliorer

- **Rien ne mesure quelle part du code est testée** : l'outil n'est pas installé.
- **Pas de tests d'accessibilité ni de comparaison d'images** (une figure de géométrie qui
  changerait d'aspect), ni de mesure de vitesse du moteur de calcul : idées notées, jamais
  lancées.
- **Quelques tests sautés ou à écrire** : une dizaine de fonctionnalités de géométrie et de
  résolution d'équations notées « à faire », deux tests de la base mis de côté, deux vieux
  scripts que plus rien ne lance.

## 1. Où vivent les tests

**Règle d'or : un test unitaire vit à côté de son code, dans un dossier `__tests__/`.**
`tests/` est réservé à ce qui ne peut pas être co-localisé : besoin d'une vraie base Supabase,
ou infra partagée entre tests. Les parcours navigateur vivent dans `e2e/`.

```
src/<module>/__tests__/
├── foo.test.ts              → unitaire node    (projet vitest « server »)
└── Bar.svelte.test.ts       → unitaire browser (projet vitest « client »)
scripts/**/__tests__/*.test.ts → projet « server » aussi

tests/
├── integration/             ← Supabase local ; environ 725 fichiers *.test.ts à plat (pas de sous-dossier par domaine)
│   ├── database/            ← triggers PL/pgSQL (10 fichiers *.test.ts, plus 2 scripts .sql orphelins, §6)
│   ├── fixtures/            ← copies figées lues par la suite (seeds de l'arbre des notions, liste blanche DEFINER)
│   └── global-setup.ts      ← refuse hors pile de test, puis supprime les profs seedés avant la suite
├── helpers/                 ← infra partagée (§4)
├── ecarts/                  ← preuves du registre des écarts (projet `ecarts`, §2)
├── fixtures/                ← copies figées lues par des tests (lexique/, relecture/, mathast/, lois/, nuit/…)
├── seed-test-data.ts        ← seed / nettoyage pour les e2e, lancés à la main (`npx tsx …`),
└── cleanup-test-data.ts       aucun script pnpm ni config ne les appelle

e2e/<rôle>/*.spec.ts         ← Playwright : auth/, exercises/, navadra/, public/, student/, teacher/ (+ helpers/)
e2e/verifs/*.spec.ts         ← lignes de docs/wip/verifications-manuelles.md automatisées (+ sonde.spec.ts)
eslint-rules/*.test.js       ← tests des règles ESLint maison
```

### Où ranger un nouveau test ?

1. Pilote l'app complète dans un navigateur → `e2e/<rôle>/*.spec.ts`.
2. A besoin d'une vraie base (RLS, RPC, trigger, policy, course) → `tests/integration/*.test.ts`
   (`tests/integration/database/` pour un trigger pur).
3. Composant Svelte ou store rune (besoin d'un DOM) → `src/<module>/__tests__/*.svelte.test.ts`.
4. Logique pure, fonction serveur, handler avec client mocké → `src/<module>/__tests__/*.test.ts`.
5. Règle ESLint maison → `eslint-rules/*.test.js`.

En cas de doute : « est-ce que ça peut vivre à côté de son code ? » Si oui, `__tests__/`.

_Vérifié le 2026-12-08._

---

## 2. Quel runner pour quoi — le suffixe route

| Suffixe / fichier                             | Runner                                                    | Config                           | Lancement                                                                                                   |
| --------------------------------------------- | --------------------------------------------------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `src/**`, `scripts/**` `*.test.ts`            | vitest projet **`server`** (node)                         | `vite.config.ts`                 | `pnpm test:server <chemin>`                                                                                 |
| `src/**/*.svelte.test.ts`                     | vitest projet **`client`** (Chromium)                     | `vite.config.ts`                 | `pnpm test:client <chemin>`                                                                                 |
| `src/**/*-real.svelte.test.ts`                | projet `client`, **exclu en CI** (Pyodide réel)           | `vite.config.ts`                 | nightly, ou `pnpm test:client` en local                                                                     |
| `tests/integration/**/*.test.ts`              | vitest **`integration`** (node, séquentiel)               | `vitest.integration.config.ts`   | `pnpm test:integration`                                                                                     |
| `tests/ecarts/**/*.test.ts`                   | vitest projet **`ecarts`**, **hors CI** (rouges attendus) | `vite.config.ts`                 | `pnpm ecarts rejouer` ([registre](registre-des-ecarts.md)) ; le projet n'existe que sous `ECARTS_PREUVES=1` |
| `garde-fonctions-security-definer.test.ts`    | vitest **`definer-guard`** (seul)                         | `vitest.definer-guard.config.ts` | `pnpm test:definer-guard`                                                                                   |
| `e2e/**/*.spec.ts`                            | Playwright (chromium, firefox, webkit)                    | `playwright.config.ts`           | `pnpm test:e2e`                                                                                             |
| `e2e/verifs/*.spec.ts`                        | Playwright (6 navigateurs), serveur de dev                | `playwright.verifs.config.ts`    | `pnpm test:verifs` (`VERIFS_PORT`, `VERIFS_URL`)                                                            |
| `eslint-rules/require-zod-validation.test.js` | node                                                      | —                                | `pnpm test:lint-rules`                                                                                      |

Détails qui comptent :

- **`vitest.base.config.ts`** est partagé : `expect.requireAssertions: true` partout → **un test
  sans aucun `expect` échoue**. `dbTestConfig` (intégration, definer-guard) : node, timeouts 30 s,
  `pool: 'forks'`, `maxWorkers: 1` (un fichier à la fois, un processus neuf par fichier).
- **Exclusion `*-real`** : `vite.config.ts` ne les exclut que si `CI` est posé et
  `RUN_PYODIDE_REAL` absent. En local, `pnpm test:client` sans chemin les lance donc (lents :
  ils téléchargent Pyodide).
- **Le projet `client`** exclut `src/lib/server/**` ; setup : `vitest-setup-client.ts`. Le projet
  `server` : `vitest-setup-server.ts`. Les deux en `silent: 'passed-only'` (logs des seuls tests en échec).
- **`definer-guard`** n'a ni plugin sveltekit ni `global-setup` : il lit le catalogue Postgres
  (pile de test en local, port 55322) et n'a besoin que d'une base migrée.
- **`pnpm test:changed`** (= `pnpm test`) : `vitest run --changed` sur les projets de
  `vite.config.ts` (server + client), jamais l'intégration.
- **Couverture** : le bloc `coverage` de `vite.config.ts` est **inerte** — `@vitest/coverage-v8`
  n'est pas installé, aucun script ni job ne la lance.
- **Alias** : les helpers s'importent par `#tests/helpers/index.ts` (import de sous-chemin, cf. [svelte-typescript.md](svelte-typescript.md#imports-lib-et-tests)), jamais
  `'tests/helpers'`. La suite d'intégration importe en relatif (`../helpers/database/…`).

_Vérifié le 2026-12-08._

---

## 3. Ce qui tourne où

| Où                                                      | Ce qui tourne                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Local**                                               | Ce que tu lances : tests **ciblés** (contrainte RAM, cf. CLAUDE.md). Intégration sur la pile de test, sous le verrou `supabase-test`.                                                                                                                                                                                                               |
| **Toute PR + push sur `main`** (`quality.yml`)          | `test-server` (**4 shards**), `test-client` (**2 shards**, hors `*-real`), `definer-guard` (Supabase `db start` + `pnpm test:definer-guard`) ; plus Lint (dont `check:await-render`), Type Check, Types des tests (cliquet), Build, Audit. Tous agrégés par **CI Summary**.                                                                         |
| **PR filtrées par `paths`** (`nightly-integration.yml`) | **Integration tests (shard N/4)** : `pnpm test:integration --shard=N/4`, une pile Supabase complète par morceau (1 seul morceau quand l'intégration ciblée ne garde que quelques tests), + job **Integration paths filter** (`pnpm check:integration-paths`).                                                                                       |
| **Nuit**                                                | Intégration (cron `17 2 * * *`, 02:17 UTC, `nightly-integration.yml`) ; Pyodide réel (cron `0 3 * * *`, `nightly-pyodide.yml`, `RUN_PYODIDE_REAL=1`, `vitest run --project client src/**/*-real.svelte.test.ts`).                                                                                                                                   |
| **Jamais en CI**                                        | `pnpm test:e2e` (build + preview, lancé à la demande — le `pnpm build` du `webServer` prend le verrou gros process) ; `pnpm test:verifs` (serveur de dev, ou la prod avec `VERIFS_URL=https://chiph.re` : une ligne de vérification manuelle par test, un test rouge = bug ou ligne périmée, jamais un attendu à changer) ; `pnpm test:lint-rules`. |

**`e2e/verifs/carnet.spec.ts` écrit dans la base locale** (décor du carnet de liaison :
une classe remise à zéro, consentement, inactivité, limites de débit effacées ; garde : jamais
avec `VERIFS_URL`). La lancer sous le verrou `supabase` (celui de la base de dev, que le serveur de dev utilise), serveur de dev déjà démarré :
`VERIFS_PORT=<port> bash scripts/with-db-lock.sh pnpm test:verifs carnet`. Les courriels sont lus
dans `.captures/courriels/`, les captures d'écran (téléphone, clair et sombre) écrites dans
`.captures/verifs/carnet/`.

**Élèves partagés entre fichiers de `test:verifs`** : un verrou par groupe d'élèves
(`e2e/verifs/helpers/verrou.ts`), rangé pour toute la machine dans
`~/.local/state/verifs/verrous/` (`VERIFS_VERROUS` pour un autre dossier). Deux worktrees, ou un
worktree et la tâche de nuit, jouent sur la même base locale : le second attend (30 min au plus),
un verrou de plus de 30 min est repris.

**Navigateurs de `pnpm test:verifs`** (`e2e/verifs/projets.ts`) : sans `--project`, l'ordinateur
Chrome seul (le jour) ; `--project <nom>` pour un autre (`ordi-safari`, `ordi-firefox`, `iphone`,
`android`, `firefox-390`, motif `ordi-*` admis) ; `pnpm test:verifs:tout` pour tous (environ 15 min : non vérifié le 2026-12-08).
Un moteur absent arrête tout avec la ligne `pnpm exec playwright install …`. Un test sans sens au
téléphone (raccourci `Ctrl+…`, clic droit, poignée) porte l'étiquette `@bureau` : sauté sur
`iphone`, `android`, `firefox-390`. Firefox à 390 px ne joue que les graphiques, les constructions
et `@clavier-mathlive`. Le carnet ne tourne que sur `ordi-chrome` (décor partagé de la base).
Au téléphone, les outils communs font les gestes de l'élève : `calc` déplie « Mes objets »
(`showCards`, sauf `leavePanelAlone`). Firefox sur macOS 27 démarre avec un dossier personnel à
lui (`CFFIXED_USER_HOME`), sinon il s'arrête (« Could not find profile folder »). Captures « à
l'œil » au format iPhone : `pnpm test:verifs:captures --project iphone`.

**Pièges de `pnpm test:verifs`** (relevés par le chantier `ecarts-verifs`, clos le 2026-11-26) :

- **Ne jamais changer l'attendu d'un test de `e2e/verifs/`** pour le faire passer : un rouge est un
  écart à inscrire au registre (`pnpm ecarts ajouter`), tranché par David.
- **Lancer soi-même son serveur de dev** avant `test:verifs` (`VERIFS_PORT=<port>` s'il n'est pas
  sur 5176) : le serveur lancé par Playwright meurt avec un lot arrêté.
- **Le filtre porte sur le chemin entier**, dossier du worktree compris : dans
  `ubumaths-wt-ecarts-calc-plein-ecran`, `pnpm test:verifs calc-plein-ecran` joue TOUTE la suite.
  Donner le chemin du fichier : `pnpm test:verifs e2e/verifs/calc-plein-ecran.spec`.
- **Plusieurs lots en parallèle** (agents) : `--output=<dossier à soi>` et `--workers=1` ou `2`,
  sinon `ENOENT` et délais dépassés.
- **L'énoncé d'un exercice est présent deux fois dans la page** (une copie cachée) : compter avec
  `:visible`.
- **Un test qui ouvre un modèle de questions lit le modèle EN BASE**, pas le fichier du dépôt : un
  modèle corrigé en prod reste à l'ancienne dans la base locale tant qu'il n'y est pas réécrit, et
  un `pnpm db:neuf` le remet à l'ancienne.
- **La capture WebKit d'une carte retournée sort en miroir** (artefact de `page.screenshot`, pas un
  défaut de la page) : la retourner pour la lire, ou lire la vidéo.
- **Un seul professeur par base** : le second compte capable d'assigner est l'admin. Le prof de la
  base locale n'a pas d'école : ce qui dépend de l'école (périodes) ne s'y vérifie pas.

Relevés ensuite par le chantier `verifs-auto` (clos le 2026-12-08) et le tri des nuits :

- **Attendre `networkidle`** après un `goto`, et après une connexion, avant le premier clic ; un
  lien redessiné se suit par son `href` (ou `locator('visible=true')`), pas par un clic sur une
  référence périmée.
- **Après un changement de thème**, lire les éléments en un seul coup (`evaluateAll`), sinon on
  mélange deux rendus.
- **Gestes à deux doigts** (pincer, glisser) : `Fingers` par CDP, Android seulement.
- **Décor partagé** entre tests d'un fichier : `serial` ; élèves partagés entre fichiers : sous
  verrou. **Brouillons créés par un fichier parallèle** : titre préfixé du projet et du
  `parallelIndex`, sinon l'`afterAll` d'un worker efface ceux des autres.
- **Décor daté de la base locale** (essais, Mathoux qui dorment…) : le test se saute avec sa raison
  et la date du remplissage quand la base dit que le décor a passé
  (`e2e/verifs/helpers/decor-date.ts`) ; la garde ignore ce que les tests voisins ont posé depuis
  le début du lancement. `pnpm db:neuf` (David) le remet au jour.
- **`test.fail()` juste avant l'assertion de l'écart**, pas en tête du test : le reste du parcours
  doit rester vérifié.
- **`--output` efface les captures du dossier** : un dossier par lancement ET par projet.
- **Ne pas lire le résultat dès que le bouton change** : une boucle `requestAnimationFrame` note son
  image suivante un peu après ; attendre l'état final (course de #1649). De même, attendre que la
  liste soit rechargée avant de naviguer après une action qui la rafraîchit (WebKit voit la
  navigation interrompue).
- **Noms de fichiers téléchargés sous WebKit** : en NFD, comparer après `.normalize('NFC')`.
- ⛔ **Jamais les projets WebKit (`iphone`, `ipad`, `ordi-safari`) dans un `test:verifs` de jour** :
  Playwright #43066, WindowServer garde chaque image capturée tant que l'écran dort, jusqu'à
  planter la session graphique. WebKit tourne la nuit seulement, sous garde
  ([tache-de-nuit.md](tache-de-nuit.md)).
- **Un rouge de la nuit qui disparaît seul** n'est classé « charge » qu'après mesure : deux rouges
  dits de charge (#1649, #2347) étaient des courses du test.

**Intégration : PR ou nightly ? Les deux.** Le workflow `nightly-integration.yml` se déclenche
(1) chaque nuit, (2) sur toute PR qui touche un fichier de son filtre `paths` (`supabase/**`,
`tests/integration/**`, `tests/helpers/**`, configs vitest, `package.json`, et la fermeture des
imports de la suite dans `src/lib` et `src/routes`), (3) à la main. Il **ne tourne pas** sur un
push sur `main`, ni sur une PR hors filtre. Il **n'est pas** dans CI Summary et ne doit pas
devenir un check obligatoire : filtré, il ferait attendre pour toujours les PR hors filtre. Le
cron rattrape ce que le filtre laisserait passer.

Le filtre suit la suite : `pnpm check:integration-paths` (`scripts/check-integration-paths.ts`)
recalcule les fichiers atteints et échoue sur un fichier non couvert ou un motif mort. ⚠️ Chez
GitHub, `?` et `+` portent sur le caractère **précédent** et `[]` est une classe : un `+server.ts`
s'écrit `*server.ts` dans le filtre. Ne pas vérifier un motif avec minimatch.

**Tests de migration de données : la nuit, pas sur les PR.** Un test qui rejoue une migration
ne faisant que ranger, taguer ou corriger du contenu (copie de la prod, rejeu du fichier,
rollback) porte la mention `@migration-de-donnees` dans son en-tête. Sur une PR, il ne tourne que
si la PR le touche ou touche sa migration ; tous tournent si elle touche une migration qui n'est
ni un rangement ni un contenu, un autre fichier de `supabase/`, ou l'outillage de la suite
(`tests/helpers/**`, `tests/integration/fixtures/**`, global-setup, configs vitest, lockfile ;
`scripts/ci-integration-exclusions.sh`) ; la nuit et à la main, il tourne toujours. Un nouveau
test de ce genre copie la mention de son gabarit. ⛔ Jamais la mention sur un test dont la
migration pose une règle d'accès, une fonction, un trigger ou une colonne : la garde
`pnpm check:migrations-de-donnees` (job `paths-filter`) la refuse. Sans mention, le test tourne
sur chaque PR : c'est plus lent, jamais dangereux.

**PR de code : seuls les tests touchés.** Sur une PR qui ne modifie que `src/`, de la doc (`docs/`,
`.md` de la racine) et des tests d'intégration, le job `portee` (étape « Tests touchés »,
`scripts/ci-integration-touches.ts`) ne garde que les tests dont les imports atteignent un fichier
modifié, plus les tests d'intégration que la PR ajoute ou modifie. Les fichiers chargés en lot
(`import.meta.glob`, jusque sous `docs/`) comptent comme atteints par les tests qui atteignent
leur chargeur. Aucun test atteint : les checks finissent en ✅ sans démarrer Supabase. Jusqu'à 40
tests, un seul morceau ; au-delà, 4. **Suite complète** dès qu'un fichier est hors de ces trois
zones (`.claude/`, `scripts/`, `supabase/`, racine…), qu'un fichier de `src/` est supprimé ou
renommé, qu'il est atteint par le global-setup, que c'est `src/env.ts`, ou que le calcul échoue.
Mesure (#2964, 2 tests retenus) : 3 min de bout en bout au lieu de 6 à 7 ; il reste 1 min 30 de
démarrage de Supabase pour 10 s de tests.

**Passage déjà vert : pas relancé.** Le job `portee` calcule une empreinte
(`scripts/ci-integration-empreinte.sh` : fichiers du filtre `paths` lus sur le commit de merge,
plus la portée retenue). Si un passage vert de la même empreinte est en cache
(`integration-vert-v1-<empreinte>`, écrit par le job `memoriser`), les morceaux finissent en ✅
sans relancer les tests et renvoient au run d'origine. Un push qui touche un fichier suivi, ou
`main` qui avance sur l'un d'eux, change l'empreinte. Un passage rouge ou annulé n'est pas gardé.
⚠️ Un test instable passé vert une fois reste vert pour cette empreinte : le cron est le filet.
« Re-run all jobs » saute aussi : pour forcer, lancement à la main (`workflow_dispatch`). La nuit
et à la main, toute la suite tourne toujours, sans lire ni écrire ce cache.

Le **gate de régression** quotidien reste `test-server` (rapide, déterministe).

_Vérifié le 2026-12-08._

---

## 4. Écrire un test d'intégration

### Lancer

```bash
pnpm test:integration    # suite entière (~13 min, non vérifié le 2026-12-08) : démarre et met à jour la pile de TEST toute seule
pnpm test:integration tests/integration/mon-test.test.ts   # un seul fichier, sous verrou
pnpm test:integration:watch
pnpm db:test:stop        # arrêter la pile de test (elle reste allumée après les tests, ~0,7 Go : non vérifié le 2026-12-08)
pnpm db:test:reset       # la reconstruire de zéro
```

**Pile de test, pas la base de dev.** En local, la suite tourne sur une pile Supabase à part
(`project_id` `ubumaths-test`, ports `5532x`), construite comme celle de la CI : migrations de la
branche + seed simple, jamais de contenu de la prod. Aucun `pnpm db:start` à faire : la commande
la démarre si elle est arrêtée, puis la met d'accord avec la branche avant les tests
(`scripts/pile-de-test/`) :

- migrations de la branche qui lui manquent : jouées ;
- migration d'une autre branche, migration **modifiée depuis son passage**, seed, `config.toml` ou
  version de la CLI changés : pile **reconstruite de zéro** (environ 1 min), avec un message qui dit
  pourquoi. Corriger une migration puis relancer les tests suffit donc : pas de reset à la main ;
- migration en échec : les tests ne sont pas lancés, le fichier et l'erreur sont affichés.

La base de dev (ports `5432x`) n'est jamais touchée : le prof de dev et les classes du seed-riche
restent, le serveur de dev continue de tourner pendant la suite. Lancée sans le lanceur
(`vitest --config vitest.integration.config.ts`), la suite **refuse** de tourner.

**Code serveur importé par un test.** Il vise la pile de test, quoi que dise
`.svelte-kit/generated` : `vitest.integration.config.ts` impose l'adresse (`$app/env/public` et
`process.env.PUBLIC_SUPABASE_URL`), gardé par `tests/integration/pile-de-test-adresse.test.ts`. Ne
jamais poser `PUBLIC_SUPABASE_URL` dans l'environnement d'une commande vite ou vitest : SvelteKit
l'écrit sur disque, et le serveur de dev du worktree changerait de base.

**Verrou `supabase-test`** : `test:integration`, `test:integration:watch`, `test:definer-guard`,
`db:test:stop` et `db:test:reset` passent par `scripts/pile-de-test.sh` (`flock` via
`scripts/lib/lock.py`). Une seule pile de test pour tous les worktrees : une seule suite à la
fois. Le second arrivant sort en **exit 2** en nommant le détenteur — ça s'attend, ça ne se
contourne pas. Les `db:*` de la base de dev ont leur propre verrou (`supabase`) : ils ne bloquent
plus les tests, et inversement.

`global-setup.ts` supprime tous les comptes `teacher` avant la suite (le trigger
`enforce_single_teacher` n'en admet qu'un). En local il vérifie d'abord que la base visée est la
pile de test, et refuse sinon : il ne supprime jamais rien dans la base de dev.

### Les helpers réels (`tests/helpers/database/`)

| Fichier                   | Ce qu'il fournit                                                                                                                                                                                                                                             |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `trigger-test-helpers.ts` | `createServiceRoleClient()` (contourne la RLS : préparer, vérifier), `createTestSupabaseClient()` (anon), `cleanupAllTestData()`, `cleanupTestData()`, `generateTestEmail()` (`<uuid>@test.com`), `waitForCondition()`, `insertTestProfile/Class/Exercise()` |
| `test-data-factory.ts`    | `TestData.profile() / .class() / .exercise() / .gameCombat() / .privateMessage() / .errorLog()` — builders (`withRole`, `withEmail`, `withFullName`, `withGidouilles`, `withName`, `archived`…) puis `.create()`                                             |
| `supabase-client.ts`      | `createAuthenticatedClient(email, password = DEFAULT_TEST_PASSWORD)` : vrai `signInWithPassword`, donc `auth.uid()` réel                                                                                                                                     |
| `postgres-client.ts`      | `getPostgresClient()` (connexion `pg` directe, port de `SUPABASE_DB_PORT`, 54322 par défaut : schéma `auth`, catalogue, transactions), `insertAuthUser()`, `deleteAuthUser()`, `closePostgresClient()`                                                       |
| `migration-rollback.ts`   | `extractRollback(migrationPath)` : extrait et **exécute** le rollback écrit en commentaire (`-- ROLLBACK:BEGIN` … `-- ROLLBACK:END`) d'une migration de données                                                                                              |
| `later-migrations.ts`     | `undoLaterMigrations(pg)` : joue, dans la transaction du test, le rollback des migrations de données **postérieures** (liste `LATER`, la plus récente d'abord) avant de rejouer celui d'une ancienne migration                                               |
| `prod-copies.ts`          | `insertProdCopies()` : copies minimales de modèles / exercices de prod avec leurs vrais identifiants                                                                                                                                                         |
| `classification-paths.ts` | `readNodePaths()`, `nodeIdByPath()` : nœuds de l'arbre des notions par chemin                                                                                                                                                                                |

Hors `database/` : `tests/helpers/competence-referentiel.helpers.ts` (référentiel de compétences,
endpoint skill-attempts). Les **mocks** (`tests/helpers/supabase/`, `tests/helpers/fixtures/`,
réexportés par `tests/helpers/index.ts` ; aussi `supabase-helpers.ts`, `message-helpers.ts`)
servent aux tests **unitaires** de handlers, pas à l'intégration.

### Le schéma type

```ts
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';

describe('un élève ne lit pas la copie d’un autre', () => {
	const admin = createServiceRoleClient();
	beforeAll(async () => {
		await cleanupAllTestData(); /* TestData…create() */
	});
	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('rend zéro ligne pour la copie d’autrui', async () => {
		const eleve = await createAuthenticatedClient(eleveA.email); // auth.uid() = eleveA
		const { data, error } = await eleve.from('…').select('*').eq('student_id', eleveB.id);
		expect(error).toBeNull();
		expect(data).toEqual([]); // refus RLS = zéro ligne, pas une erreur
	});
});
```

`TestData.profile().create()` crée la ligne `auth.users` (par `insertAuthUser`, mot de passe
`DEFAULT_TEST_PASSWORD`) puis attend le profil créé par trigger : le compte est donc connectable
par `createAuthenticatedClient`.

### Les pièges

- ⛔ **Jamais de smoke-test avec `auth.uid()` NULL** pour valider une RLS ou une fonction
  `SECURITY DEFINER` : le client service role (ou anon) fait sortir la garde **avant** la vraie
  requête → faux positif. Une RPC cassée est déjà partie en prod ainsi. Toujours un client
  **authentifié** (`createAuthenticatedClient`), et un cas « autrui » qui doit être refusé.
- **La RLS échoue en silence** (zéro ligne, pas d'erreur ; `.delete()` refusé sans erreur ;
  jointure `!inner` qui efface la ligne parente ; policies permissives en OU) : asserter les
  lignes rendues, jamais seulement `error === null`. Tout est dans
  [rls-echecs-silencieux.md](rls-echecs-silencieux.md).
- **Preuve rouge** : un test de migration doit **échouer sans la migration** (CLAUDE.md
  §Migrations, condition 2). Pour une migration de données, `extractRollback` rejoue le rollback
  documenté : on vérifie l'état avant / après. Quand une migration de données plus récente
  s'appuie sur ce qu'une ancienne a créé, le test de l'ancienne rejoue d'abord le rollback de la
  récente (`undoLaterMigrations`, à compléter à chaque nouvelle migration de ce genre), et ses
  vérifications d'état final se **chaînent** : son état « après » doit être l'état « avant » de la
  récente (exemple : `scission-points-programme.test.ts` et la passe lycée).
- **Nouvelle fonction `SECURITY DEFINER`** exécutable par `authenticated` ou `anon` : le garde-fou
  `tests/integration/garde-fonctions-security-definer.test.ts` exige une entrée justifiée dans
  `tests/integration/fixtures/fonctions-definer-verifiees.ts` et un `search_path` finissant par
  `pg_temp`. Il tourne sur **toutes** les PR. Mode d'emploi :
  [rls-echecs-silencieux.md § Nouvelle fonction SECURITY DEFINER](rls-echecs-silencieux.md).
- **Base partagée, séquentielle** : nettoyer avant et après (`cleanupAllTestData`), emails en
  `@test.com` (c'est ce que le nettoyage purge). Une transaction ouverte par un test (`pg`) se
  termine par `ROLLBACK`, jamais `COMMIT`.
- **`db:types` génère depuis les migrations de la branche** (sur cette même pile de test) : après
  une migration, `pnpm db:types` type la nouvelle RPC, sans attendre la prod (cf. CLAUDE.md §Base de données).
- **Sign-in local en erreur vide** : GoTrue dégradé → dans la suite d'intégration, `pnpm db:test:stop` puis relancer les tests ; sur le serveur de dev, `pnpm db:stop` puis `pnpm db:start`.

_Vérifié le 2026-12-08._

---

## 5. Règles

- **TDD collaboratif** (spécification en français validée → tests rouges → implémentation) :
  [CLAUDE.md §Planning](../../CLAUDE.md). Tests d'intégration **obligatoires** pour toute RLS,
  fonction `SECURITY DEFINER`, trigger ou policy (CLAUDE.md §Base de données).
- **Aucun test ne lit `docs/`** : un commit 100 % doc part sans CI, un test qui en dépendrait
  casserait en silence (2026-10-08). Un fichier lu par un test est une **copie figée** sous
  `tests/fixtures/` (lexique, relecture) ou `tests/integration/fixtures/` (seeds), mise à jour avec la
  migration ou le code qui la justifie. Garde : `src/lib/__tests__/tests-sans-lecture-de-docs.test.ts`.
  Les données de travail lues par des tests vivent sous `data/` (`scripts/corrections/__tests__/corrections.test.ts`
  valide `data/corrections/**` — d'où le déclenchement de la CI sur ce dossier).
- **Tests ciblés > suite complète** en local (`pnpm test:server <chemin>`), la CI fait le reste.

### Pièges vitest 4 / vitest-browser-svelte 3

- Contexte navigateur : `import { page } from 'vitest/browser'`.
- **Mock appelé avec `new`** (`Worker`, `Audio`, classe mockée) : `function` ou `class`, **jamais
  une flèche** (« is not a constructor » — et un test d'erreur peut alors passer pour une autre raison).

  ```ts
  globalThis.Worker = vi.fn().mockImplementation(function (url: URL) {
  	return new MockWorker(url);
  }) as unknown as typeof Worker;
  ```

- Options de test en 2ᵉ argument (`it('nom', { timeout: 30000 }, fn)`) ou un nombre en 3ᵉ ; un
  objet en 3ᵉ argument fait échouer tout le fichier.
- **`render` est asynchrone** : toujours `await render(…)`, `await unmount()`, `await rerender(…)`.
  Un `render` sans `await` monte quand même le composant : aucun test ne rougit. Garde AST
  `pnpm check:await-render` (`scripts/check-await-render.ts`), lancée par le job Lint et par
  `pnpm lint:fast` quand un test client a changé.
- **`$app/navigation` (SvelteKit 3)** : `vi.mock('$app/navigation', async (importOriginal) => …)`
  ne se termine jamais, et le fichier figé bloque toute la suite client. Mock partagé
  `appNavigationMock({ goto })` de `tests/helpers/app-navigation-mock.ts`.
- **Tests navigateur et `$app/env/public`** : il lit `globalThis.__sveltekit_dev`, que pose la page
  de kit et pas vitest → posé dans `vitest-setup-client.ts`.
- **Reproduire la suite client de la CI** : `CI=true pnpm exec vitest run --project=client` (sans
  `CI`, les tests Pyodide réels `*-real` tournent aussi).
- **MathLive** : `await import('mathlive')` dans les tests client (l'import statique produit des
  erreurs SSR au démontage).

_Vérifié le 2026-12-08._

---

## 6. Tests ignorés ou bloqués

- **Suite d'intégration** : deux `it.skip` (`competence-referentiel.test.ts`,
  `database/assignment-triggers.test.ts`) et un `it.skipIf(modeles.length < 2)`
  (`migrations-contenu-publie.test.ts`). `draw-vip-cards-race-conditions.test.ts`, longtemps
  annoncé « BLOCKED » (pas de client authentifié), est **actif** : il utilise
  `createAuthenticatedClient`.
- **Unitaires** : 10 `it.todo` (fonctionnalités non écrites) dans
  `src/lib/geometry-core/dsl/__tests__/builtins-angle.test.ts` (4),
  `src/lib/geometry-core/dsl/__tests__/builtins-transporte.test.ts` (3),
  `src/lib/mathAST/solve/__tests__/trig-periodic.test.ts` (3) ; plus les écarts connus de
  `src/lib/ubumark/__tests__/tableur/tableur-synchro-atelier.test.ts` (liste `ECARTS`).
- **e2e** : `e2e/navadra/challenge-types.spec.ts` a un `test.skip` inconditionnel (saisie
  MathLive, « Phase 2 ») ; les specs `e2e/student/assessments/` et `e2e/teacher/assessments/`
  se sautent quand la base n'a pas les données attendues (`test.skip(condition, …)`).
- `tests/integration/database/*.sql` (`test_academic_periods_migrations.sql`,
  `test_minesweeper_reference_times.sql`) : scripts SQL qu'aucun runner ni fichier n'appelle.

_Vérifié le 2026-12-08._

---

## 7. Backlog (non systématisé)

Accessibilité (`axe-core` dans les e2e, agent `accessibility-tester`), régression visuelle
(snapshots Playwright pour `GeometryCanvas`), benchmarks (`vitest bench` sur `mathAST`,
`geometry-core`).

_Vérifié le 2026-12-08._

---

## Vérifier à l'écran soi-même avant de demander à David

David est presque toujours à distance et veut le moins possible de vérifications à la main
(2026-11-23). Avant le merge, la session regarde elle-même ce qu'elle livre. Les trois moyens ont
été essayés à distance le 2026-11-23 :

| Moyen                           | Pour quoi                                                                                            | Comment                                                                                                                              |
| ------------------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `pnpm voir <page> [--compte …]` | le rendu d'une page (format iPhone, moteur de Safari), les erreurs de console, les requêtes en échec | [voir-une-page.md](voir-une-page.md)                                                                                                 |
| `pnpm test:verifs`              | un parcours : cliquer, taper, lire un courriel capturé ; le test reste et se rejoue                  | `e2e/verifs/`, `VERIFS_PORT=<port du worktree>`                                                                                      |
| Claude dans Chrome              | un geste ponctuel dans un vrai Chrome, la prod publique                                              | `https://chiph.re`, ou le lien de `pnpm lien` ; **jamais `localhost`** ([pourquoi](tester-sur-un-autre-appareil.md#les-deux-pièges)) |

Les pages connectées se vérifient en local, avec les comptes fictifs (`pnpm voir --compte`,
`pnpm test:verifs`).

**Un composant seul, joué par ses vrais gestes** (une case « figure », sans page qui la montre) :
un test navigateur jetable (`*.svelte.test.ts`, rendu de `FlashCard`, touchers par `dispatchEvent`)
exporte `document.documentElement.outerHTML` par `console.warn`, en morceaux de 6 000 caractères
(la capture `page.screenshot` du navigateur de test est cassée) ; on recolle les morceaux du
journal de `pnpm test:client`, on retire les `<script>`, puis Playwright fait l'image du fichier,
**avec une feuille qui met les animations à 0 s** (sinon l'image sort pâle, prise pendant le
fondu). Le test jetable se retire avant la PR (chantier `outil-compas-arcs`, 2026-11-29).

Reste à David, et à lui seul : le vrai iPhone (clavier, barres de Safari, zones de sécurité), le
vidéoprojecteur, la prod avec un vrai compte (la session n'entre aucun mot de passe réel), un
courriel reçu sur une vraie adresse. Seules ces vérifications deviennent une ligne de
`docs/wip/verifications-manuelles.md`, et la ligne dit ce que la session a déjà vu.

_Vérifié le 2026-12-08._

Revérifiée en entier le 2026-12-08 (`verifie:`).
