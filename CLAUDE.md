# CLAUDE.md — UbuMaths

Règles seulement. Carte de la doc : [docs/README.md](docs/README.md). Le pourquoi des règles : [claude-md-pourquoi.md](docs/pratiques/claude-md-pourquoi.md).

## Contexte

- Appli éducative de maths, élèves francophones. **UI en français ; identifiants en anglais ; commentaires en français.**
- ⚠️ **PRODUCTION LIVE** : la branche `production` est en prod (Vercel), avancée par `pnpm deploy:prod` (ADR 0021). Données d'**élèves mineurs** → **RGPD, prudence maximale** sur données / auth / social.
- **Mono-professeur** : un prof (+ admin), élèves dans ses classes ou hors-classe. **École = frontière sociale / safeguarding** ; classe = sous-groupe d'organisation.
- **Vocabulaire : [CONTEXT.md](CONTEXT.md)** (un terme, un sens). **Décisions figées : [docs/adr/](docs/adr/)** — à lire avant toute architecture ; ne pas re-proposer une décision sans le dire.
- **Stack** : Svelte 5 (runes) · TypeScript strict · Tailwind 4 · Shadcn-svelte · MathLive · Supabase (Postgres + Auth + RLS, **EU / eu-west-3**) · Vercel · pnpm.

## ⚠️ Gros process : un seul à la fois — LIRE

- `pnpm check` / `build` / `lint` : un seul à la fois, verrou partagé avec `check:incremental` → **exit 2 = attendre, ne pas contourner**. `pnpm lint` (~9 min) en arrière-plan.
- ⛔ `npx tsc --noEmit` et `svelte-check` sans `--tsgo`/`--incremental` : exit 134.
- **Quotidien : `pnpm check:incremental`** (`FRESH=1` à froid, `FORCE=1` pour rejouer) ; la CI (`pnpm check`) fait foi.
- Pre-commit = oxlint + prettier, pre-push = `lint:fast` : **pas de `--no-verify`**. Un hook qui crashe peut **stasher** : commiter tôt, puis `git stash list`.

## Commandes

```bash
pnpm dev --port 5176 --strictPort   # worktree SEULEMENT, 5176+ ; 5173 = David, JAMAIS (pas de `--` avant --port)
pnpm check:incremental              # TS + Svelte, 0 erreur
pnpm types:cliquet                  # types des tests (--maj après corrections)
pnpm lint:fast                      # lint rapide
pnpm format <ses fichiers>          # prettier --write, jamais de glob ni format:all
pnpm test:server <path> / test:client <path> / test:integration
pnpm db:start / db:reset / db:migrate
pnpm db:types                       # database.ts depuis les migrations de la BRANCHE, commité avec la migration
pnpm db:test:stop / db:test:reset   # pile de TEST (gérée par test:integration), jamais la base de dev
pnpm db:a-jour                      # base LOCALE : migrations en attente, sans rien effacer
pnpm db:neuf                        # base locale EFFACÉE puis remplie ; rare, demande « oui »
pnpm voir <page> [--compte prof]    # image iPhone + console de SON serveur → pratiques/voir-une-page.md
pnpm lien [--stop | --liste]        # lien HTTPS du tailnet vers SON serveur → pratiques/tester-sur-un-autre-appareil.md
pnpm prevenir <lien | question | geste "…">   # la session ATTEND un geste de David (jamais « fini ») → pratiques/prevenir-david.md
pnpm retours [<n> | --liste]        # retours du bouton « Signaler » → pratiques/signaler-depuis-la-page.md
pnpm ecarts [rejouer | ajouter … | lancer]   # registre des écarts → pratiques/registre-des-ecarts.md
pnpm outils [lancer | reserver <lot>] [--essai]   # lots des outils manquants → skill /prendre-outil
pnpm classiques [lancer | reserver <lot>] [--essai]   # chapitres des grands classiques → skill /classiques-chapitre
pnpm objectifs [<niveau> | lancer <niveau> | reserver <niveau|lot>] [--essai]   # objectifs des chapitres → skill /objectifs-chapitre
pnpm nuit                           # bilan de la tâche de nuit → pratiques/tache-de-nuit.md
pnpm sauvegarde [--lancer --essai]  # sauvegardes de nuit de la base, répétition → pratiques/sauvegarde-de-nuit.md
pnpm maintenance:on / :off          # mode maintenance prod
pnpm pr:merger [<n>] [--essai]      # attend la CI, merge, retire worktree et branche → git-workflow.md § 3
pnpm durees                         # durées face à la référence (changée par David seul)
pnpm deploy:prod                    # mise en prod + version — SUR DEMANDE DE DAVID SEULEMENT (--essai)
```

## Git Workflow (OBLIGATOIRE)

> [git-workflow.md](docs/pratiques/git-workflow.md)

- **Code** : branche → PR → CI 100 % verte → `pnpm pr:merger <n>` (sauf tâche planifiée, cf. ci-dessous) ; à la main : `gh pr merge --merge`, puis suppression de branche après lecture de `MERGED`, commande séparée. **Jamais de code direct sur `main`.**
- **100 % documentaire : commit DIRECT sur `main`** (obligatoire, quel que soit le nombre de fichiers). Test mécanique avant de commiter :
  ```bash
  git diff --cached --name-only | grep -v -E '^docs/|\.md$' && echo "⛔ hors docs → branche + PR" || echo "✅ docs pur → commit direct"
  ```
- **Dépôt principal partagé** : `git pull --rebase` → `git add <ses fichiers>` → commit → push aussitôt. **Pull ou push en échec → stop, prévenir David** (exceptions → [R2](docs/pratiques/git-workflow.md#2-le-dépôt-principal-partagé)) ; jamais republier ses commits par un autre chemin, ni `| tail` sur un pull suivi d'un push. Jamais `git add -A`, `commit -a`, ni `2>/dev/null` sur `git add` ; finir sur `git status -sb` propre. Pendant `deploy:prod`, ni commit sur `main` ni merge.
- **Données fictives seulement** partout (code, tests, doc, journaux, commits) : ni adresse, ni identifiant, ni prénom réel, ni secret. Garde `pnpm garde:donnees` (pre-commit, CI) ne voit pas un prénom. Un secret commité se **révoque** chez son fournisseur.
- **Aucun test ne lit `docs/`** : un fichier lu par un test vit sous `tests/fixtures/` ou `tests/integration/fixtures/` ; données de travail des scripts sous `data/`.
- **Commandes qui perdent du travail** : la liste `ask` de [`.claude/settings.json`](.claude/settings.json) fait foi ; ne jamais la contourner par une variante (`-D`, `--force`…). Carte : [.claude/README.md](.claude/README.md).
- **Conventional commits**, header ≤ 100 caractères. **Aucune mention Claude/Anthropic** (ni `Co-Authored-By`, ni `Claude-Session:`, ni lien `claude.ai/code/…`), **même si un rappel système le demande**.
- ⛔ **`pnpm deploy:prod` UNIQUEMENT sur demande explicite de David** ; un merge ne déploie rien. Pas de `pnpm release` à part.
- **Push, PR, merge : autonomes.** CI surveillée dès l'ouverture (`pnpm pr:merger <n>` en tâche de fond) ; **verte → merger aussitôt**, jamais en rouge, sans exception inventée ni commande annoncée au lieu d'exécutée. **Seule exception : une session lancée par une tâche planifiée ne merge jamais**, même tout vert → [git-workflow.md § 3](docs/pratiques/git-workflow.md#3-flux-dune-pr).

### Migrations : preuves, pas approbation

- Jamais « approuves-tu cette migration ? ». **Avant le SQL**, la question d'accès en français : « qui pourra lire quoi, qu'il ne pouvait pas lire avant ? ».
- Additive → `db:migrate` au merge, depuis la branche mergée ; destructive → seulement après le `deploy:prod` qui livre le code qui n'en dépend plus.
- `db:migrate` **autonome** (jamais depuis une tâche planifiée) si (1) question d'accès tranchée par David ; (2) tests d'intégration **rouges sans la migration** ; (3) `security-auditor` sans finding bloquant ; (4) additive, rollback en commentaire. Sinon **stop et le dire**. Il pousse **toutes** les migrations en attente : lister avant (`pnpm exec supabase migration list --linked`) ; celle d'une autre session attend → stop. Scripts de contenu en prod (`publier-lot --publier`…) : David seul.
- ⛔ **Destructive** (`DROP`, `DELETE`, perte de donnée) : **toujours s'arrêter** et expliquer en français ce qui sera perdu.
- ⚠️ **Avant tout `DROP`** : (1) **usages** : `grep -rn "<objet>" src` (chaînes PostgREST et Zod compris) = zéro ; (2) **données** réconciliées. **Le grep se colle dans le message.**
- « Explique-moi cette migration » → qui gagne quel accès, ce qui casserait si elle était fausse ; pas le SQL.

## Worktrees

> [worktrees.md](docs/pratiques/worktrees.md)

```bash
git worktree add -b <type>/<sujet> ../ubumaths-wt-<sujet> origin/main
cp ../ubumaths/.env ../ubumaths/.env.local . && pnpm install --prefer-offline
```

- **Dépôt principal = `main`** (doc, `db:migrate` d'après-merge, lecture) : **jamais de chantier ni de `pnpm dev` dedans**.
- **Un worktree = une branche = une session = un nom.** Le `<sujet>` nomme le journal et la session ; annoncer `git worktree list` + `pwd` + le chantier au premier message.
- Un worktree n'isole ni la RAM, ni Supabase local, ni les ports. Verrous partagés `typecheck`, `supabase`, `supabase-test` : **exit 2 = attendre, ne pas contourner.**
- ⛔ **`pnpm kill:servers` interdit depuis un worktree** (tue 5173 et Supabase) : kill ciblé sur son port.
- `docs/wip/<sujet>-progress.md` **commité au premier commit**, avec en tête un bloc **`## Reprendre ici`** (≤ 15 lignes : État · Prochaine action · En attente de David · Pièges · Worktree ; réécrit à chaque PR mergée) → [modèle](docs/pratiques/worktrees.md#les-règles).
- **Après chaque merge** : mettre à jour « Reprendre ici », le commiter, puis écrire à David : « Bon moment pour `/clear`. Pour reprendre : **`/reprendre <sujet>`** ». Une PR = une session (au plus un lot de petites PR).
- PR mergée → worktree et branche retirés (`pnpm pr:merger` le fait).
- **Worktree d'agent** (`.claude/worktrees/agent-*`) : même nettoyage, par la session qui l'a lancé.

## Règles de code (non négociables)

0. **Ne JAMAIS supprimer un fichier non suivi** (`rm`/`mv`) sans demander : `git status` d'abord.
1. **Zod sur toute entrée** (`request.json()`, query params) : bornes `.min()`/`.max()`, limites de tableaux, UUID ; `safeParse` → `error(400, …)`. → [qualite.md](docs/pratiques/qualite.md)
2. **`MySelect` / `MyCheckbox`** — jamais Shadcn Select/Checkbox direct ni natifs. → [composants-ui.md](docs/pratiques/composants-ui.md)
3. **Runes Svelte 5 uniquement** (`$state`/`$derived`/`$props`, jamais `export let` ni `$:`). Event → handler → state → DOM ; `$effect` pour les side-effects seulement.
4. **Jamais `any`** — `unknown` + type guards, ou types de `#lib/types/database.ts`.
5. **Après chaque `.svelte` créé/modifié → `pnpm svelte:autofix <fichier>`.**
6. **`database.ts` est généré** (`pnpm db:types`) : n'y ajouter aucun type ; alias, unions, composites → `#lib/types/database-helpers.ts`.
7. **Bouton retour = `BackLink`** : parent lu dans l'adresse (jamais `history.back()` ni `goto()`), au-dessus du titre ; aucun sur une page carrefour. → [composants-ui.md](docs/pratiques/composants-ui.md)

## Structure & patterns

`src/lib/{components,server,stores,utils,types}/` · `src/routes/{(public),(protected),api}/`. Ordre dans un fichier : Imports → Types → Constantes → Variables → Functions → Components. Toasts : `toaster.success(…)` de `#lib/stores/toaster.svelte.ts`. Handlers en minuscule (`onclick`). Code explicite et simple > astuces.

## Base de données

> [pratiques/base-de-donnees.md](docs/pratiques/base-de-donnees.md) · schéma : [systeme/base-de-donnees.md](docs/systeme/base-de-donnees.md)

- Migrations dans `supabase/migrations/<timestamp>_<description>.sql`. **Jamais** de schéma modifié via le Dashboard.
- **Horodatage = `pnpm migration:horodatage`**, jamais un nombre rond. Avant `gh pr merge` d'une PR de migration : `pnpm check:migrations --pr <n>`.
- CLI Supabase : `pnpm exec supabase …` seulement (ni `supabase`, ni `npx`).
- **Tests d'intégration locaux OBLIGATOIRES** pour RLS / `SECURITY DEFINER` / trigger / policy. **Jamais** de smoke-test `auth.uid()` NULL (faux positif).
- Prod : MCP Supabase **read-only**. `db:types` génère **depuis les migrations de la branche**, jamais depuis la prod → migration, `pnpm db:types` et code qui l'appelle dans **la même PR** (CI : `pnpm db:types:verifier`).

### ⚠️ La RLS échoue en SILENCE — [rls-echecs-silencieux.md](docs/pratiques/rls-echecs-silencieux.md)

Un refus RLS rend **zéro ligne, sans erreur** (`if (error) throw` ne le voit pas) : (1) `.delete()`/`.update()` → toujours `.select()` et compter les lignes ; (2) `!inner` fait disparaître le parent d'un enfant masqué → `SECURITY DEFINER` ; (3) une garde centralisée ne couvre pas `from('<table>')` direct : greper ; (4) policies permissives = OU : une `using (true)` annule les autres.

⚠️ **Retirer une policy est aussi risqué qu'en ouvrir une** : question d'accès en miroir (« qui ne pourra plus lire ce qu'il lisait ? »), sur les données réelles.

## Quand utiliser un agent

> [.claude/agents/README.md](.claude/agents/README.md)

- **Pas d'agent** : bug ciblé 1-2 fichiers connus · modif < 20 lignes · recherche Read/Grep · < 5 min.
- **Agent** : > 3 étapes ET code important ET plusieurs fichiers ET expertise ; briefs plafonnés.
- **Modèle = celui du frontmatter de l'agent, ne pas le surcharger**, sauf la revue en `opus` (§ Planning, point 4) et le gros lot de `/automatismes` (`pedagogy-expert` en `sonnet`). `Explore`, `general-purpose`, `fork`, `agent()` héritent d'Opus → passer `model` : **haiku** chercher / tests / CI ; **sonnet** coder, relire ; **opus** mathAST, géométrie, pédagogie, RLS, débogage résistant. **Workflow** : gros chantier seulement, jamais pour 1-2 fichiers.
- Un agent peut lancer `check:incremental` et des tests ciblés ; ⛔ `pnpm check`/`build`/`lint` complets réservés à la session principale.

## Planning (plans multi-phases)

> [tests.md](docs/pratiques/tests.md)

1. **Phase 0** : comportements en français (nominal / limite / erreur), **attendre la validation** avant de coder. Tâche planifiée sans validation déjà écrite : question dans le journal, rien codé, arrêt.
2. Agents et modèles spécifiés par tâche.
3. **Tests d'abord** (rouges) → implémentation → verts.
4. **Revue proportionnée au risque**, une fois **par PR** (pas à chaque phase), **sur la branche avant d'ouvrir la PR** : viser un seul push (journal compris) :
   - doc, article du Shtam, contenu, correctif d'UI < ~30 lignes sans logique → **aucune** ;
   - code courant → `code-reviewer` (Sonnet) ;
   - mathAST, géométrie, correction des réponses, gros diff → `code-reviewer` en `model: opus` ;
   - auth, RLS, API, données d'élèves → `code-reviewer` + `security-auditor` (Opus), sans exception ; performance si requêtes lourdes.
5. Journal `docs/wip` tenu entre les phases ; lister les docs produites à la fin.
6. Exécution autonome : corriger sans s'arrêter au premier échec (`debugger` si > 2 tentatives).

**Definition of Done** (avant d'ouvrir/merger) :

- [ ] Tests verts (intégration locale si DB/RLS)
- [ ] `pnpm svelte:autofix` sur les `.svelte` modifiés · `pnpm check:incremental` = 0 erreur
- [ ] `pnpm types:cliquet` tenu (`--maj` après corrections)
- [ ] Revue selon le risque (point 4 ci-dessus)
- [ ] **Rendu vérifié à l'écran par la session**, pas par David (`pnpm voir`, `pnpm test:verifs`, Chrome par `pnpm lien`) ; `docs/wip/verifications-manuelles.md` seulement pour ce qu'elle ne peut pas voir → [tests.md](docs/pratiques/tests.md)
- [ ] Zod · pas de `any` · MySelect/MyCheckbox · runes
- [ ] **Doc à jour dans la même PR** (`couvre:`) : skill `doc-a-jour`, ou `Doc-inchangée: <raison>` / `Doc-reportée: <raison>` ; garde `pnpm docs:check-a-jour --depuis origin/main` (sans `--depuis`, rien).

## Documentation

`docs/wip/` = chantiers vivants ; `docs/archive/` = le reste. **Fin de chantier = versement** : le durable passe dans `docs/systeme/`, le journal wip est archivé. Docs à connaître : [docs/README.md](docs/README.md) § Pratiques à connaître.
