# Chantier `runners-satures` — journal

## Reprendre ici

_Mis à jour le 2026-12-25, après la mise en prod de la v0.178.0._

- **État** : PR 1 à 8 mergées (#4446, #4452, #4463, #4472, #4497, #4499, #4544, #4576), toutes vues en vrai. PR 7 vérifiée par la v0.177.0, PR 8 par la v0.178.0 (2026-12-25) : Type Check repris de `main` et sauté, « CI Summary » vert, 6 shards serveur (237 à 379 s), 4 shards client (308 à 384 s), CI de la version 503 s contre 664 s le matin. Axes recomptés (dernière section) : 1, 2, 3, 5, 6, 7 faits ; 4 mesuré puis abandonné par David ; **8 mesuré, pas tranché**.
- **Prochaine action** : selon la réponse de David sur l'axe 8 : soit le faire (worktree neuf, une ligne dans `scripts/deploy-prod.sh`), soit clore : versement de la doc dans `docs/systeme/` et `docs/pratiques/`, archivage du journal.
- **En attente de David** : axe 4 abandonné par David le 2026-12-25. Axe 8, mesuré le 2026-12-25 (section « Axe 8 examiné ») : relire toutes les 10 s au lieu de 30 gagnerait 10 s en moyenne par mise en prod ; le faire, ou l'abandonner (ma recommandation : abandonner) ? Dit le 2026-12-25 : la référence des durées (`pnpm durees`) n'a pas de ligne pour « Server Tests (shard n/6) » ni « Client Tests (browser, shard n/4) » ; elle n'est changée que par lui.
- **Pièges en cours** : pas de `maintenance:on|off` pendant qu'une version est retenue par Vercel (non essayé) ; ne jamais relancer la CI d'une version dépassée ; un job de tests rouge « Calcul des tests liés en échec » se relance (si l'échec revient : étiquette `ci-complete` puis « Re-run all jobs », pas « Re-run failed jobs ») ; vitest nomme le projet navigateur `client (chromium)` ; un shard ne finit jamais avant son fichier de test le plus long ; `FICHIERS_LOURDS` est relevée à la main ; `main` ne lance que typecheck et build depuis le 2026-11-01 ; `deploy-prod.sh` lit le dernier run de `quality.yml` (ne jamais y ajouter de `schedule`) ; un rouge de `suite-entiere-main.yml` est rejoué au passage suivant, qui peut venir 2 à 7 heures plus tard (créneaux sautés par GitHub) ; un test qui lit les séries doit écrire `scripts/series/chapitres` en clair ; une autre session tient `ubumaths-wt-faille-parse5` : ne pas y toucher.
- **Worktree / branche** : aucun (retirés par `pnpm pr:merger 4576`). Une suite se fait dans un worktree neuf.

## La demande (David, 2026-12-22)

« Quand je veux faire un déploiement ça prend encore beaucoup trop de temps », puis : « je travaille avec plusieurs worktrees qui font leur propre CI, ce qui je crois sature les runners ».

## Mesures (2026-12-22)

34 mises en prod depuis le 08/12 (`~/.local/state/durees/mises-en-prod.csv`) :

| Étape                                 | Durée                                          |
| ------------------------------------- | ---------------------------------------------- |
| Contrôles du début (`--essai`)        | 12 s                                           |
| CI de la version                      | médiane 647 s (526 à 1724) ; référence : 420 s |
| Vercel                                | médiane 214 s (192 s réels sur la v0.168.0)    |
| Relectures toutes les 30 s (v0.168.0) | ~45 s                                          |

CI de la v0.168.0 (653 s), jobs les plus longs : tests client 1/2 644 s, tests serveur 4/4 577 s, tests client 2/2 553 s, Type Check 531 s (svelte-check 456 s). Les autres finissent avant 385 s.

Tests serveur de la v0.168.0, durée de vitest : shard 1 309 s, shard 2 288 s, shard 3 300 s, **shard 4 488 s** (`recalcul-equivalence` 123 s, trois `answer-complexity-corpus` à 90 s, `lots-ci` 55 s).

Runners, 2 807 jobs du 20 au 22/12 : 21 % ont attendu plus d'une minute, 5 % plus de cinq ; jusqu'à 30 jobs en même temps. Minutes de runner : CI des PR 60 % (tests serveur 3 329 min, client 2 123), CodeQL 15 %, intégration sur PR 12 % (71 PR sur 97 la déclenchent), CI de main 12 %. CodeQL : 82 jobs sur 95 coupés par le délai de 20 min.

Vercel (v0.168.0, 2 cœurs) : clone 19 s, build serveur 51 s, build client 55 s, fonction 32 s, déploiement 11 s.

## Axes (du plus rentable au moins rentable)

1. CodeQL hors des merges → **PR 1**.
2. Vercel construit pendant la CI de la version (−3 min) : pousser `production` après le tag, les Deployment Checks retiennent la bascule. Non vérifié : CI rouge puis relancée, `vercel-ignore-build.sh`. **Décision de David.**
3. Tests ciblés sur les PR, suite entière sur la version et la nuit. **Décision de David.**
4. Filtre `paths` des tests d'intégration sur PR : à examiner.
5. Shards serveur équilibrés → **PR 1**. (`student-answer-safety.render.test.ts`, rouge sur les v0.161.0 et v0.163.0, était déjà découpé en 12 paquets : rien à faire.)
6. Type Check : tsgo en CI (revient sur une décision figée) ou sauté sur le commit de version. **Décision de David.**
7. Tests client en 4 shards : seulement une fois la saturation levée.
8. `deploy:prod` : relire toutes les 10 s, ne plus attendre le job « CI Summary ».

## PR 1 (2026-12-22)

- `.github/workflows/codeql.yml` : chaque nuit à 03:47 UTC et à la main, délai 60 min ; plus de push.
- `scripts/lib/shards-equilibres.ts` + `vite.config.ts` (`test.sequence.sequencer`) : fichiers lourds répartis au shard le moins chargé, les autres par empreinte du chemin comme avant. Vérifié par quatre lancements `--shard=i/4` sur `scripts/__tests__` : 88 fichiers, aucun en double, les trois lourds dans trois shards différents.
- Doc : `docs/pratiques/environnement-de-dev.md`.

## Shards serveur après la PR 1 (CI de #4446)

Durée de vitest : shard 1 466 s, shard 2 377 s, shard 3 369 s, shard 4 475 s. Pas de gain : `student-answer-safety.render.test.ts` a pris 320 s à lui seul dans le shard 1 (182 s sur la v0.168.0), et ce runner était plus lent dans l'ensemble (somme des tests 1 963 s contre 1 630 s). Type Check : 362 s.

## PR 2 (2026-12-22)

- Le test du corpus de la liste blanche sort de `student-answer-safety.render.test.ts` : corps commun `student-answer-safety-corpus.ts`, quatre fichiers `student-answer-safety.corpus-part<N>.test.ts` de 3 paquets chacun (les 12 paquets d'avant, même partage des modèles). En local : 7 fichiers, 164 tests verts, 78 s.
- `FICHIERS_LOURDS` remise à jour avec les deux relevés.

## Shards serveur après la PR 2 (CI de #4452)

| Shard | Durée de vitest | Fichiers de 12 s et plus | Le reste |
| ----- | --------------- | ------------------------ | -------- |
| 1     | 393 s           | 276 s                    | 146 s    |
| 2     | 337 s           | 315 s                    | 113 s    |
| 3     | 313 s           | 261 s                    | 102 s    |
| 4     | 518 s           | 443 s                    | 203 s    |

Plus aucun fichier au-dessus de 132 s (`periodique-non-borne`). Le shard 4 est tombé sur un runner environ 1,5 fois plus lent : les mêmes morceaux de corpus y prennent 87 à 91 s contre 53 à 62 s ailleurs, et ses petits fichiers 203 s contre 102 à 146 s. À contenu égal il aurait fini vers 350 s. Jobs les plus longs de cette CI : tests client 1/2 (10 min 04), tests serveur 4/4 (9 min 22), tests client 2/2 (7 min 51), Type Check (7 min 04).

## Tests liés aux fichiers d'une PR (mesure pour la question des tests ciblés)

`vitest related <fichiers de code de la PR> --project server`, sur les 13 dernières PR mergées au 2026-12-22 (3 109 fichiers de test serveur en tout) :

| PR    | Fichiers de code | Tests serveur liés |
| ----- | ---------------- | ------------------ |
| #4443 | 7                | 9                  |
| #4442 | 9                | 10                 |
| #4441 | 1                | 0                  |
| #4440 | 4                | 4                  |
| #4439 | 28               | 164                |
| #4438 | 4                | 1                  |
| #4437 | 1                | 3                  |
| #4436 | 12               | 3                  |
| #4435 | 1                | 0                  |
| #4431 | 13               | 83                 |
| #4434 | 1                | 0                  |
| #4433 | 23               | 419                |
| #4432 | 1                | 0                  |

Au plus 13 % de la suite (#4433), le plus souvent moins de 1 %. Non mesuré : les fichiers lus sans import (JSON de `scripts/questions`, `data/`), que `vitest related` ne suit pas ; les tests client.

## Décisions de David (2026-12-22)

Aux trois recommandations, David a répondu « je te suis » :

1. **Tests ciblés sur les PR : oui, en premier.**
2. **Vercel pendant la CI de la version : oui, après un essai** des deux points non vérifiés (CI rouge puis relancée, `vercel-ignore-build.sh`) ; amende l'ADR 0021.
3. **Type Check : sauté sur le commit de version** (pas tsgo), en dernier, avec les tests client en 4 shards ; à condition que le commit de version ne change que le numéro de version (à confirmer dans le script).

Puis, à la question « où tourne la suite entière entre la PR et le déploiement ? », David a répondu **B** : en plus du commit de version, sur `main` toutes les 2 heures si `main` a bougé. (A = commit de version seul ; C = à chaque merge, écarté : c'est la situation d'avant le 2026-11-01.)

## PR 3 : tests ciblés sur les PR (phase 0 validée par David le 2026-12-22, seuil de 200 par projet)

**Nominal**

- PR de code : les tests serveur et client ne lancent que les fichiers de test liés par les imports aux fichiers changés (`vitest related`) ; un fichier de test modifié se lance lui-même.
- Les 4 + 2 jobs restent (checks exigés) : le shard 1 fait le travail, les autres s'arrêtent tout de suite, comme pour une PR de contenu.
- Inchangé : commit de version et lancement à la main (suite entière), PR de contenu.
- Suite entière sur `main` toutes les 2 heures si `main` a bougé (décision B).

**Limites**

- Suite entière dès que la PR touche un fichier que les imports ne suivent pas : tout ce qui n'est pas du code sous `src/` ou `scripts/` (JSON, `data/`, `tests/fixtures/`, `package.json`, lockfile, `vite.config.ts`, `.github/`, `supabase/`…).
- Suite entière, sur ses shards habituels, si plus de 200 fichiers de test sont liés.
- Aucun test lié : job vert, qui le dit dans son journal.
- Étiquette `ci-complete` sur la PR : suite entière.

**Erreur**

- Script de ciblage en échec ou dans le doute (diff illisible, pas un commit de merge) : suite entière, jamais zéro test.

**À mesurer avant de coder** : les tests client liés sur les 13 PR du § Tests liés ; s'ils se ciblent mal, ils restent en suite entière.

### Tests client liés (mesure du 2026-12-22)

Par l'API de vitest (`createVitest` avec `related`, puis `getRelevantTestSpecifications`), sans lancer de navigateur : ~16 s par PR. `vitest list` n'a pas d'option `--related`. Contrôle : la même mesure sur le projet `server` redonne les 9 tests de #4443. Fichiers de code = `.ts`, `.js`, `.svelte` sous `src/` ou `scripts/` encore présents sur `main` (d'où des nombres plus petits que dans le tableau du serveur). 693 fichiers de test client en tout.

| PR    | Fichiers de code | dont `.svelte` | Tests client liés |
| ----- | ---------------- | -------------- | ----------------- |
| #4443 | 7                | 0              | 0                 |
| #4442 | 4                | 0              | 0                 |
| #4440 | 3                | 2              | 112               |
| #4439 | 19               | 0              | 0                 |
| #4438 | 3                | 0              | 0                 |
| #4437 | 1                | 1              | 0                 |
| #4436 | 11               | 11             | 16                |
| #4431 | 12               | 5              | 1                 |
| #4433 | 23               | 0              | 226               |

#4441, #4435, #4434, #4432 : aucun fichier de code de ce type. Les tests client se ciblent donc aussi : 0 test sur 9 PR de 13, au plus un tiers de la suite (#4433). Un composant très partagé (#4440 : 2 `.svelte`, 112 tests) reste sous le seuil de 200.

### Réalisation de la PR 3 (2026-12-22)

- `scripts/ci-nature-changement.sh` : deuxième sortie `cible` (porte de la CI) ; `CI_COMPLETE=true` = étiquette `ci-complete`, lue par l'API dans `quality.yml`.
- `scripts/ci-tests-lies.ts` + `scripts/lib/tests-cibles.ts` : tests liés par les imports (API de vitest) **et** tests qui écrivent le nom d'un fichier changé (`git grep`). Ce second lien n'était pas dans la phase 0 : 163 tests serveur lisent des fichiers ou lancent des scripts sans les importer (`spawnSync`, `readFileSync`), que `related` ne voit pas.
- `scripts/ci-lancer-tests-cibles.sh` : shard 1 lance, les autres s'arrêtent ; TOUT ou échec → suite entière.
- `.github/workflows/suite-entiere-main.yml` + `scripts/ci-suite-entiere-utile.sh` : décision B. Workflow à part parce que `deploy-prod.sh` lit le dernier run de `quality.yml` et le check « CI Summary » du commit (lignes 264 à 277) : un run planifié dans `quality.yml` aurait pu passer pour la CI du commit de version. « Main a bougé » = du code a changé (les commits de doc ne comptent pas).
- Écart avec la phase 0 : les shards 2 à 4 ne s'arrêtent pas « tout de suite » mais après l'installation (~1 min 30), parce que le nombre de tests liés ne se connaît qu'avec vitest installé.
- Vérifié en local sur de vraies PR : #4443 serveur 9 tests, #4440 client 112, #4433 serveur TOUT, #4441 aucun. Cette PR touche `.github/` : sa propre CI tourne en suite entière, le chemin ciblé se verra sur la première PR de code suivante.
- Non vérifiable avant le merge : le `cron` (GitHub ne lance un workflow planifié que depuis `main`). À lancer à la main après le merge (`gh workflow run suite-entiere-main.yml`).

### Revue de la PR 3 (`code-reviewer`, 2026-12-22) : 5 défauts, tous corrigés avant l'ouverture

1. **Bloquant** : les fichiers de route (`+layout.svelte`…) étaient exclus de la recherche par nom, alors que 125 tests en lisent (`accueil-pied-de-page.test.ts` lit `src/routes/+layout.svelte`). Corrigé : nom seul pour tous, `dossier/nom` pour `index.*`, `types.*`…
2. Fichier supprimé ou renommé jamais cherché : `--no-renames` dans les trois scripts, noms cherchés sur tous les fichiers de code changés, supprimés compris.
3. Fichier chargé par tous les tests (`src/lib/zod-locale.ts`, importé par `vitest-setup-server.ts` ; modules importés par `vite.config.ts`) relié à aucun test : suite entière (« socle », même parcours que `getTestDependencies` de vitest).
4. `suite-entiere-main.yml` prenait un rouge pour référence : seuls les passages verts comptent, un rouge est rejoué toutes les 2 heures.
5. Liste vide indistinguable d'un script coupé : ligne `FIN` obligatoire, sinon suite entière.

Piège trouvé en corrigeant : en mode navigateur, vitest nomme le projet `client (chromium)`, pas `client`.

## Relevé du 2026-12-23 (lendemain de la PR 3)

- **Tests ciblés** : aucune PR en portée « cible » depuis #4463. #4464 et #4465 ne touchaient que `scripts/series/chapitres/*.json` (et de la doc) : la porte dit « pas suivi par les imports », suite entière (13 jobs, le plus long 614 s et 621 s). Or aucun test ne lit ces fichiers (`scripts/__tests__/series-chapitre.test.ts` écrit les siens dans un dossier temporaire) et aucun code ne les importe. Les branches `feat/series-*` font environ 150 des merges depuis le 2026-12-15 ; les 12 PR de séries regardées ne touchent que ce dossier et `docs/`. Question posée à David (bloc « Reprendre ici »).
- **Suite entière sur `main`** (cron `23 */2 * * *`) : 2 passages planifiés sur 6 créneaux entre 19:23 et 05:23 UTC. 23:20 UTC : vert, 7 jobs, le plus long 663 s (tests client 2/2). 06:17 UTC : tests sautés, aucun code changé depuis le dernier vert. Les autres créneaux n'ont laissé aucun run.
- **CodeQL** (cron `47 3 * * *`) : aucun run planifié à 07:00 UTC le 2026-12-23. Les anciens passages hebdomadaires partaient déjà avec des heures de retard (11:33, 20:28, 14:45 UTC). À revérifier.
- **Security Audit** : rouge sur #4466 et #4467 dans la nuit, avis critique GHSA-jg5c-8mvg-5wph sur pnpm 12.0 à 12.9 (publié le 2026-12-22). Trié « pas exploitable », corrigé par #4468 (pnpm 12.6.0 → 12.10.1), ligne ajoutée à l'historique de `docs/pratiques/failles-de-dependances.md`. Les PR ouvertes avant doivent fusionner `origin/main` pour repasser au vert.

## PR 4 (#4472) : fichiers de séries en CI allégée (2026-12-23)

Décision de David (2026-12-23) : oui, ranger `scripts/series/chapitres/*.json` dans la CI allégée des PR de contenu, avec le test de format.

- `scripts/ci-nature-changement.sh` : le motif des séries rejoint celui des modèles (contenu ; mêlé à du code : suite entière).
- `scripts/ci-tests-contenu.sh` : la liste prend aussi les tests qui écrivent `scripts/series/chapitres` (29 fichiers de tests en tout).
- `scripts/__tests__/series-chapitre.test.ts` : bloc « fichiers de séries du dépôt », chaque fichier (sous-dossiers compris) relu par `lireChapitre`, sans base. Vérifié : un `series_type` inconnu dans `5-volumes.json` le fait rougir. C'est la première vérification de ces fichiers en CI.
- Revue (`code-reviewer`) : ni bloquant ni défaut à corriger ; 4 détails, tous corrigés (lecture récursive, forme découpée du chemin `'series', 'chapitres'`, deux phrases de doc).
- Doc : `docs/pratiques/environnement-de-dev.md`, `docs/pratiques/git-workflow.md`.
- Cette PR touche `.github/` : elle-même passe par la suite entière.

## Relevé du 2026-12-23, fin de matinée (après la PR 4)

- **PR de séries en CI allégée** : vu sur #4492 (`scripts/series/chapitres/4-probabilites.json` et de la doc). La porte dit « contenu seul », 6 jobs sautés (Type Check, Build, Security Audit, garde SECURITY DEFINER, cliquet, tests client), shards serveur 2 à 4 en 3 à 6 s, shard 1 en 283 s (dont 250 s de tests qui lisent les modèles et les séries). Run vert en moins de 6 minutes, environ 400 s de runner, contre 13 jobs et plus de 10 minutes avant. #4474 (modèles seuls) est aussi classée « contenu seul ». #4489 (`feat/series-4e-probabilites`) est restée en suite entière, à raison : elle touchait `scripts/update-published-questions.ts`.
- **Portée « cible » vue en CI**, sur 3 PR de code de la matinée : `fix/ecarts-calculatrice-exposant` (31 tests serveur liés sur 3 120, 197 tests client sur 690), `fix/un-souci-textes-visibles`, `fix/ecarts-cartes-exposant`. Les autres PR de code regardées (une vingtaine) sont en « complet » pour une bonne raison (migration, `e2e/`, `package.json`, workflow, `database.ts`).
  - Tests serveur : 104 à 197 s par shard, contre 351 à 510 s en suite entière.
  - Minutes de runner du run : 2 037 s et 2 445 s, contre 4 206 s pour une PR voisine en suite entière (`feat/un-souci-image`), soit 40 à 50 % de moins.
  - **Attente de la PR : presque pas de gain.** Le job le plus long reste Type Check (525 à 672 s). Et sur 2 des 3 PR, le shard client 1 dure autant qu'en suite entière (674 s et 655 s) : c'est voulu par `ci-lancer-tests-cibles.sh` (« 200 au plus : le shard 1 les lance tous »), donc 197 fichiers client tournent sur un seul runner pendant que le shard 2 s'arrête au bout de 120 s. Piste à soumettre à David : au-delà d'un certain nombre de tests liés, les partager entre les shards.
- **Suite entière sur `main`** : toujours 2 passages planifiés seulement (23:20 et 06:17 UTC) à 11:06 UTC ; les créneaux de 06:23, 08:23 et 10:23 n'ont laissé aucun run, alors qu'une vingtaine de PR ont été mergées depuis 06:17. La deuxième nuit reste à compter.
- **CodeQL planifié** : le passage de 03:47 UTC est parti à 10:55 UTC, soit 7 heures de retard (run 51314655363). Vert en 1 618 s (27 min) : l'ancien délai de 20 min l'aurait coupé, celui de 60 min suffit.

## PR 5 : tests ciblés partagés entre les shards (2026-12-23)

Décision de David (2026-12-23, « je te suis » sur la recommandation) : en portée « cible », partager les tests liés entre les shards au-delà de 50.

- `scripts/ci-lancer-tests-cibles.sh` : `SEUIL_PARTAGE=50`. 50 au plus : inchangé (shard 1 seul). De 51 à 200 : chaque shard lance `vitest run --project <projet> --shard=k/n <fichiers liés>`. Plus de 200 : suite entière, inchangé.
- Vérifié avec le vrai vitest (6 fichiers nommés, `--shard=1/2` puis `2/2`, rapport JSON) : 3 fichiers chacun, sans doublon ni oubli. `vitest list --shard` ne dit rien d'utile : il affiche tous les fichiers sur chaque shard.
- Tests : 3 cas ajoutés à `scripts/__tests__/ci-lancer-tests-cibles.test.ts` (50 → shard 1 seul, 51 → partage, code de sortie), rouges avant le changement.
- La PR touche `quality.yml` (commentaire) : elle passe elle-même en suite entière ; le partage ne se verra que sur une PR suivante.

### Revue de la PR 5 (`code-reviewer`, 2026-12-23) : rien de bloquant

- Corrigé : les tests comparent la ligne de commande entière (avant, seuls le premier et le dernier fichier) ; le commentaire dit que 50 est un choix, pas une mesure.
- **Limite connue, non corrigée** (établie par lecture, pas reproduite) : chaque shard calcule sa propre liste. Si `ci-tests-lies.ts` échoue sur un seul shard, celui-ci lance sa part de la suite entière pendant que les autres lancent leur part des tests liés : des tests liés peuvent n'être lancés nulle part, jobs verts. Le même trou existe depuis la PR 3 à 50 tests au plus (shard 1 en échec → sa part de la suite entière, les autres ne font rien). Correction possible : calculer la liste une seule fois dans la porte de la CI et la passer aux shards. Filet actuel : la suite entière sur `main`. À soumettre à David.
- Vérifié par l'agent : le séquenceur maison répartit une liste filtrée de façon déterministe ; un shard vide sort en code 1 (rouge, pas vert) ; au-delà de 50 fichiers aucun shard ne peut être vide.
- Non vérifié : le projet `client (chromium)` avec `--shard` et des fichiers nommés (même code de vitest) : à voir sur la première PR concernée.

## PR 6 : calcul des tests liés en échec → job rouge (2026-12-23)

Limite relevée par la revue de la PR 5, soumise à David le 2026-12-23. Deux corrections proposées :

- A, calculer la liste une seule fois avant les shards. Mesuré : le calcul prend environ 70 s après 1 min d'installation (shard client 1 de `fix/ecarts-calculatrice-exposant`), et la porte de la CI n'installe rien : il faudrait un ou deux jobs de plus dans la file des runners, des tests qui démarrent 2 min plus tard, environ 80 lignes de workflow.
- B, finir en rouge quand le calcul échoue : quelques lignes, aucun job en plus.

**Décision de David (2026-12-23) : B** (« je suis tes recos »). Elle revient sur un point de la phase 0 de la PR 3 (« script en échec → suite entière »).

- `scripts/ci-lancer-tests-cibles.sh` : script en échec ou liste sans `FIN` → `::error`, code 1, rien de lancé ; le message dit de relancer le job, puis de poser `ci-complete` si l'échec revient. `TOUT` (plus de 200, socle touché) reste la suite entière : tous les shards le lisent de la même façon.
- Tests : les deux cas « échec » et « sans FIN » réécrits (rouges avant le changement), 10/10 verts.
- Supposé, non vérifié : le calcul donne la même liste sur tous les runners (même commit, même code).

### Revue de la PR 6 (`code-reviewer`, 2026-12-23) : rien de bloquant, 3 points corrigés

1. Le message d'erreur et la doc disaient seulement « étiquette `ci-complete` » : or « Re-run failed jobs » réutilise la sortie `cible=true` de la porte déjà verte. Ils disent maintenant « Re-run all jobs » ou un push.
2. Chemin vert divergent restant (antérieur à la PR) : second `mktemp` en échec, ou `grep` qui ne peut pas écrire, lus comme « aucun test lié ». Les deux finissent maintenant en rouge (`sed` au lieu de `grep … || true`).
3. Test ajouté : liste complète avec `FIN` mais script sorti en 1 → rouge.

## Relevé du 2026-12-23 au soir

- **Portée « cible » au-delà de 50 tests** : aucune PR concernée depuis la PR 5 (mergée à 16 h 51 UTC). Seule PR ouverte depuis : #4500, des modèles de questions (contenu).
- **`suite-entiere-main.yml`** : 3 passages programmés en 15 heures (22/12 23 h 20, 23/12 6 h 17 et 14 h 04 UTC), tous verts, pour un cron toutes les 2 heures. La deuxième nuit reste à compter le 24/12.

## Relevé du 2026-12-24 au matin (07:30 UTC)

- **Partage des tests ciblés (PR 5) vu en CI** : une seule PR en portée « cible » au-delà de 50 tests liés sur les 42 runs de PR depuis le merge de #4497, branche `fix/ecarts-fiches-corrections-2` (run 51409906714, vert). Les 42 runs : 16 en « plus de 200 tests liés », 4 avec 50 tests liés au plus ou aucun, 1 partagé, les autres hors portée « cible » (contenu, complet).
  - `--shard` avec des fichiers nommés marche sur le projet navigateur : 98 fichiers client liés, 49 lancés par shard (317 et 418 tests), sans doublon ni oubli. Côté serveur : 161 fichiers liés, 40 + 40 + 40 + 41.
  - Shards client : 229 s et 275 s, contre 655 à 674 s pour le shard 1 avant le partage (197 fichiers sur un seul runner). Shards serveur : 132 à 176 s.
  - Le job le plus long du run est Type Check (498 s) : l'attente de la PR ne tient plus qu'à lui (décision 3).
- **Suite entière sur `main`, deuxième nuit** (cron `23 */2 * * *`) : 3 passages sur les 10 créneaux de 12:23 UTC le 23 à 06:23 UTC le 24 (14:04, 20:00, 00:31 UTC, tous verts, 9 à 12 min). Écarts entre deux passages : 7 h 47, 5 h 56, 4 h 31 ; rien depuis 00:31 à 07:21 UTC, alors que `main` a reçu 102 commits. Les créneaux sautent toujours : cron horaire proposé à David.

## Essai de la décision 2 : ce que la doc de Vercel dit, et ne dit pas (2026-12-23)

Pages lues : `vercel.com/docs/deployment-checks`, `…/system-environment-variables`, `…/promoting-a-deployment`.

- **Écrit** : un déploiement de production est construit tout de suite, et seule l'attribution du domaine attend les contrôles ; contrôles verts → domaine attribué sans geste ; « Force Promote » passe outre.
- **Pas écrit** : ce qui arrive quand le contrôle GitHub est rouge puis relancé et vert sur le même commit ; un délai maximal d'attente ; le statut « Vercel » posé sur le commit pendant l'attente (`deploy-prod.sh` le lit) ; si `VERCEL_GIT_PREVIOUS_SHA` (« last successful deployment ») compte un déploiement construit mais jamais mis en ligne (`vercel-ignore-build.sh` en dépend : règles 1, 3 et 4).

Ces points ne se tranchent que par un essai sur le vrai projet, donc pendant une mise en prod demandée par David. Protocole proposé, à la main, sans changer `deploy-prod.sh` :

1. `deploy:prod` crée la version comme d'habitude ; dès le tag poussé, avancer `production` à la main sans attendre la CI.
2. Relever : heure de fin de construction, statut « Vercel » du commit, site encore sur l'ancienne version tant que la CI tourne.
3. Annuler un job de la CI de la version (« CI Summary » rouge), relever ce que fait Vercel, puis « Re-run failed jobs » : la bascule se fait-elle seule ?
4. À la mise en prod suivante, lire dans le journal de construction la ligne `ignoreCommand : … dernier déploiement …`.

Risque : si Vercel ne bascule pas seul après la relance, un « Promote » dans le tableau de bord (geste de David) ; l'ancienne version reste en ligne entre-temps. Coût : une mise en prod plus longue d'environ 10 minutes (la CI relancée).

**Décision de David (2026-12-23) : oui**, l'essai se fait pendant sa prochaine mise en prod, selon ce protocole.

## Essai de la décision 2 : fait pendant la mise en prod de la v0.175.0 (2026-12-24)

Demandé par David (« fais la mise en prod pour la décision 2 »). Avant : contrôle « CI Summary » lu chez Vercel sur le déploiement précédent (`vercel api /v2/deployments/<id>/check-runs`, lecture seule) : source GitHub, `blocks: deployment-alias`, cible `production`. Cron de la suite entière : David dit non, il reste à 2 heures.

Déroulé (heures UTC), `pnpm deploy:prod` en fond, `production` avancée à la main :

| Heure    | Fait                                       | Vercel                                                                                                                  | Site             |
| -------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- | ---------------- |
| 07:30:34 | tag v0.175.0 poussé                        |                                                                                                                         | ancienne version |
| 07:31:13 | `production` avancée, CI en file d'attente | construction lancée, statut `pending` « Vercel is deploying your app »                                                  | ancienne         |
| 07:34    | CI en cours (3 min de file)                | construit, `READY` / `STAGED`, statut `pending` « Waiting for checks to complete »                                      | ancienne         |
| 07:35:41 | CI annulée (`gh run cancel`)               | moins d'une minute après : contrôle `failed`, statut `failure` « Checks for Deployment have failed », toujours `STAGED` | ancienne         |
| 07:38:33 | `gh run rerun --failed`                    | rien ne change tant que la CI tourne (statut `failure`, contrôle `failed`)                                              | ancienne         |
| 07:47:50 | CI verte (9 min 17 s)                      | 07:47:52 : contrôle `succeeded`, domaine attribué, `PROMOTED`, statut `success`                                         | v0.175.0         |

`pnpm deploy:prod --verifier` ensuite : 63 chemins, tout répond.

Réponses aux points que la doc de Vercel n'écrivait pas :

- **Rouge puis relancé vert sur le même commit : Vercel bascule seul**, 2 secondes après le vert, sans « Promote ».
- **Statut « Vercel » du commit** : `pending` pendant la construction et pendant l'attente, `failure` dès que le contrôle est rouge, `success` à la bascule. `deploy-prod.sh` lit `failure` comme « la construction a échoué » : à changer si la décision 2 est adoptée.
- **Jamais en ligne avant ses tests** : le site a servi l'ancienne version pendant les 16 minutes.
- **Restent ouverts** : le délai maximal d'attente (le contrôle porte un champ `timeout: 5000`, unité non écrite ; 16 minutes d'attente n'ont rien coupé) ; `VERCEL_GIT_PREVIOUS_SHA` (à lire dans le journal de construction de la mise en prod suivante, ligne `ignoreCommand`).

Gain mesuré : la construction de Vercel (3 min) se fait pendant la CI au lieu d'après. Sans l'annulation, la version aurait été en ligne à la fin de la CI, soit environ 3 minutes plus tôt qu'une mise en prod ordinaire. Le `deploy:prod` lancé en fond s'est arrêté sur le rouge de l'annulation (« Rien n'est mis en prod », faux ce jour-là puisque `production` était déjà avancée).

## Décision 2 adoptée (David, 2026-12-24) : phase 0 de la PR 7, à valider

David : « oui, adopte la décision 2 ». `deploy:prod` avance `production` dès le tag poussé ; c'est Vercel (contrôle « CI Summary », qui retient le domaine) qui empêche la version d'être en ligne avant ses tests. Rien n'est codé avant la validation de cette phase 0.

Comportements de `pnpm deploy:prod` :

1. **Nominal.** Contrôles d'avant inchangés (migrations, « prod = dépôt », `--essai`). Version créée et tag poussé, puis `production` avancée aussitôt. Le script attend ensuite la CI de la version comme aujourd'hui (jobs lents signalés, plantage connu relancé, verrou tenu), puis que le site serve la nouvelle construction, puis vérifie les pages. La construction en ligne « d'avant » est lue juste avant d'avancer `production`.
2. **Garde avant d'avancer tôt.** Le script lit chez Vercel (lecture seule) que le dernier déploiement de production porte un contrôle « CI Summary » qui retient le domaine. Contrôle absent ou illisible (réglage retiré, CLI déconnectée) : il le dit et revient à l'ordre d'avant, CI verte d'abord, `production` ensuite. Jamais de version en ligne sans ses tests parce qu'un réglage du tableau de bord a changé.
3. **CI de la version rouge, hors plantage connu.** Arrêt, avec un message vrai : « `production` pointe sur la version, Vercel la retient, l'ancienne version reste en ligne ». Deux suites possibles, écrites dans le message : échec sans lien avec le code → `pnpm deploy:prod --relancer-ci` (Vercel bascule seul au vert) ; vrai défaut → PR, merge, nouveau `deploy:prod` (nouvelle version, l'ancienne retenue ne sert jamais).
4. **Relance d'un `deploy:prod` dont `production` est déjà sur la version.** Aujourd'hui : « rien à livrer », sortie. Demain : si la CI de cette version n'est pas verte, le script la relance ou l'attend (mêmes règles), puis vérifie le site ; verte et site à jour : « rien à livrer » comme avant.
5. **Statut « Vercel » du commit.** Tant que la CI n'est pas verte, `failure` n'est plus lu comme une construction ratée. Après le vert, `failure` relu trois fois de suite (90 s) : construction ratée, arrêt comme aujourd'hui.
6. **CI trop longue** (45 min) : arrêt, même message vrai qu'en 3 ; relancer `deploy:prod` plus tard reprend en 4.

Limite connue, écrite dans la doc et non couverte par du code : relancer au vert la CI d'une vieille version retenue, après qu'une plus récente est en ligne, pourrait remettre la vieille en ligne (non essayé). Le message de 3 dit de ne pas le faire.

Hors de cette PR : `vercel-ignore-build.sh` (point ouvert, lu à la prochaine mise en prod), décision 3.

Tests d'abord (`scripts/__tests__/deploy-prod.test.ts`) : un cas rouge par comportement 1 à 6. Doc dans la même PR : ADR 0021 amendé, `docs/pratiques/git-workflow.md` et les docs que la garde `docs:check-a-jour` désigne. Revue : `code-reviewer` (script de mise en prod, sans donnée d'élève). Branche `ci/vercel-pendant-ci`, worktree `ubumaths-wt-runners-satures`.

## PR 7 : `production` dès le tag, Vercel retient la version (2026-12-24)

Phase 0 validée par David le 2026-12-24 (« oui, je valide, garde 2 comprise »).

- `scripts/deploy-prod.sh` : étapes 3 et 4 inversées. Garde lue avant d'avancer (`$GARDE_VERCEL`) ; en échec, ordre d'avant. Arrêts sur la CI de la version : message « Vercel la retient » et les deux suites. `production` déjà sur une version à la CI pas verte : reprise de l'attente au lieu de « rien à livrer » (une CI tout juste relancée par le script compte comme pas verte). Statut « Vercel » rouge : trois lectures de suite avant de conclure, puis la CI est relue pour dire « Vercel retient » ou « construction ratée ». En reprise, pas de comparaison de construction : le statut vert n'est posé qu'à la bascule.
- `scripts/vercel-controle-ci.py` (neuf) : lit le réglage du projet, `vercel api /v2/projects/<id>/checks`, plus sûr que la trace du déploiement précédent. Sortie 0 seulement sur un contrôle « CI Summary » de GitHub qui bloque `deployment-alias` pour `production`. Vérifié sur le vrai projet : oui ; depuis un worktree (pas de `.vercel/`) : non.
- Tests : `deploy-prod.test.ts` (75, dont 10 neufs et 9 cas existants retournés : `production` pointe sur la version retenue), `vercel-controle-ci.test.ts` (13). 17 rouges avant le changement.
- Doc : ADR 0021 amendé, `docs/pratiques/git-workflow.md` § 5, `docs/pratiques/environnement-de-dev.md`.
- Non couvert par un test, à voir à la prochaine mise en prod : le vrai enchaînement (première mise en prod avec le script changé), et la ligne `ignoreCommand` du journal de construction.

### Revue de la PR 7 (`code-reviewer`, 2026-12-24) : 1 bloquant, 4 à corriger, tous traités

- **Bloquant, corrigé** : le Lint de la CI d'une version prenait `origin/production` pour base. `production` avancée avant la CI : diff vide, rien de relu, « CI Summary » vert quand même. Base désormais = dernière version à la CI verte, cherchée chez GitHub (`scripts/ci-base-version-verte.sh`, 10 tests ; sur les vrais tags, la base de la v0.175.0 aurait été la v0.174.0). Vérifié sur l'essai du matin : le Lint de la v0.175.0 a bien relu 175 fichiers, 0 erreur (la branche a été lue avant mon push), donc rien à rattraper.
- **Corrigés** : en reprise, migrations et « prod = dépôt » ne sont plus rejoués (ils pouvaient arrêter le script après avoir relancé la CI, alors que Vercel basculerait quand même) ; messages vrais dès la première boucle (`gh` qui refuse la relance d'une version retenue) ; rappel de `--migration-apres` gardé en reprise et sur « rien à livrer » ; message de CI trop longue complété (`--verifier` si la CI est déjà verte, version suivante si `main` a bougé) ; en reprise, la garde est relue pour prévenir si le contrôle a disparu.
- **Documenté, non essayé** : `pnpm maintenance:on|off` pendant qu'une version est retenue redéploierait sans doute la version retenue (`scripts/vercel-maintenance.sh` prend le premier déploiement prêt) ; interdit dans `git-workflow.md`. À essayer un jour ou à corriger dans le script de maintenance.
- **Gardé tel quel** : CI devenue verte entre deux lancements → « rien à livrer » sans vérifier le site (comme avant, phase 0 point 4), le message renvoie à `--verifier`.

## Décision 3 : phase 0, à valider (2026-12-24)

### Ce qui a été lu avant d'écrire

- **Le commit de version ne change pas que le numéro** : il touche trois fichiers, `CHANGELOG.md`, `package.json` (la ligne `version`) et `scripts/docs-index/a-reverifier.json` (v0.174.0 et v0.175.0). Aucun des trois ne peut changer le verdict de `pnpm check`, tant que `package.json` ne bouge que sur sa ligne `version`.
- **`deploy:prod` n'attend pas la CI allégée de `main`** quand elle tourne encore (étape 1 du script, depuis le 2026-11-23), parce que « la CI complète de la version la couvre ». Sauter le Type Check sans condition retirerait donc la seule vérification des types d'un merge tout frais.
- **Le parent du commit de version est souvent un commit de doc**, sans CI (filtre `paths`) : le verdict des types est à lire sur le dernier commit de `main` qui a une CI, les commits de doc enjambés.
- **Durées des jobs de la v0.175.0** (run 51536477951) : tests client 538 et 510 s, tests serveur 341, 497, 495 et 393 s, Type Check 495 s, les autres sous 200 s. v0.174.0 : client 466 et 470 s, serveur jusqu'à 504 s, Type Check 448 s.
- **Conséquence** : une fois le Type Check sauté et les tests client en 4 shards, l'attente de la version tient aux tests serveur, vers 500 s. Gain d'attente de la décision 3 seule : environ 40 s sur la v0.175.0. Le reste du gain est en minutes de runner (8 min de Type Check par version).

### Comportements

**Type Check du commit de version**

- Nominal : le commit est une version (`chore(release): …`), il ne touche que les trois fichiers ci-dessus, `package.json` ne change que sur sa ligne `version`, et le job Type Check du dernier commit de `main` qui a une CI (commits de doc enjambés) est vert → le Type Check de la version est sauté ; « CI Summary » l'accepte sauté dans ce cas seulement, et la Porte de la CI écrit dans son journal le commit dont elle reprend le verdict.
- Limite : cette CI de `main` tourne encore (mise en prod lancée juste après un merge) → le Type Check de la version tourne, comme aujourd'hui ; on n'attend rien.
- Limite : le commit de version touche un quatrième fichier, ou une autre ligne de `package.json` → le Type Check tourne.
- Limite : relance de la CI d'une version → même calcul, même réponse.
- Erreur : GitHub ne répond pas, ou aucun run trouvé → le Type Check tourne. Type Check de `main` rouge → `deploy:prod` s'arrête déjà avant ; si la CI de la version tourne quand même, le Type Check tourne.
- Inchangé : PR, push ordinaire de `main`, `workflow_dispatch`.

**Tests client en 4 shards**

- Nominal : suite entière (version, PR au-delà de 200 tests liés, étiquette `ci-complete`) → 4 jobs « Client Tests (browser, shard n/4) », chaque fichier lancé une fois et une seule.
- PR ciblée : 50 tests liés au plus → le shard 1 les lance, les trois autres s'arrêtent tout de suite ; de 51 à 200 → partagés en 4.
- PR de contenu : les 4 jobs sautés, comme aujourd'hui.
- Erreur : le plantage connu des tests navigateur reste reconnu et relancé par `deploy:prod` sous les nouveaux noms de jobs.
- À vérifier en codant : tout ce qui lit le nom « shard n/2 » (`deploy-prod.sh`, `pr-merger`, contrôles obligatoires de la branche, docs).

### Question posée à David, et sa réponse (2026-12-24)

Les tests serveur de la version passent-ils de 4 à 6 shards dans la même PR ? Estimation, non mesurée : shard le plus long vers 350 s au lieu de 500 s, donc environ 2 min 30 d'attente en moins par mise en prod, pour 2 runners de plus pendant 6 min. Sans cela, la décision 3 ne retire qu'environ 40 s.

Réponse de David, à la phase 0 et à cette question posées dans le même message, avec mon avis « oui » : **« je suis tes recos »**. Retenu : phase 0 telle qu'écrite, tests serveur en 6 shards sur le commit de version.

## PR 8 : Type Check repris de main, 6 shards serveur sur la version, 4 shards client (2026-12-24)

Branche `ci/runners-satures-decision-3`, worktree `ubumaths-wt-runners-satures`.

- **`scripts/ci-typecheck-repris.sh`** (nouveau, 19 tests rouges avant lui) : lancé par la Porte de la CI, écrit `typecheck_repris=true|false`. Vrai seulement sur un push de `main`, commit de version, trois fichiers touchés au plus (`CHANGELOG.md`, `package.json` sur sa seule ligne `version`, `scripts/docs-index/a-reverifier.json`), et Type Check vert du dernier commit de `main` qui a une CI. Seuls les commits de doc sont enjambés (même filtre que `sans_ci` de `deploy-prod.sh`) : sur `main`, un run en attente peut être remplacé par le suivant, un commit de code peut donc n'avoir aucun verdict, et on ne remonte jamais au-delà.
- **`quality.yml`** : Type Check sauté si `typecheck_repris` ; « CI Summary » l'accepte sauté dans ce cas. Tests serveur en matrice calculée par la porte : 6 shards sur un commit de version, 4 ailleurs. Tests client : 4 shards partout.
- **Contrôles exigés par la protection de `main`** (lus le 2026-12-24) : Lint, Type Check, Build, « Server Tests (shard 1/4) » à « 4/4 », CI Summary. D'où les 4 shards serveur gardés sur les PR ; les tests client n'en font pas partie.
- **Non changé** : `suite-entiere-main.yml` (4 shards serveur, 2 client : personne ne l'attend) ; `scripts/durees/reference.json` (changée par David seul) : les jobs « Server Tests (shard n/6) » et « Client Tests (browser, shard n/4) » n'y ont pas de référence, donc plus d'alerte de durée sur eux tant qu'elle n'est pas relevée.
- **Vérifiable seulement à la prochaine mise en prod** : la ligne `ci-typecheck-repris : …` dans le journal de la Porte de la CI, le Type Check sauté (ou lancé, si la CI de `main` tournait encore), les 6 jobs serveur, la durée du plus long.

### Revue de la PR 8 (`code-reviewer`, 2026-12-24) : rien de bloquant, points 2, 3 et 5 traités le 2026-12-25

Aucun cas trouvé où le Type Check serait sauté à tort. Expressions de `quality.yml` relues sans défaut (lecture seule, rien n'a tourné chez GitHub). Points relevés :

1. `scripts/durees/reference.json` n'a pas de ligne pour « Client Tests (browser, shard n/4) » ni « Server Tests (shard n/6) » : plus d'alerte de durée sur ces jobs. Référence changée par David seul : le lui dire, ne pas y toucher.
2. `ci-typecheck-repris.sh` lit `check_runs[0]` sans savoir de quel run il vient : un commit arrivé sur `main` par avance rapide avec le sha d'une tête de PR prêterait le vert de la PR. Impossible avec `gh pr merge --merge` (sha neuf). À faire : lire le run de push de `main` (`actions/runs?head_sha=…&event=push&branch=main`) ou, à défaut, l'écrire dans l'en-tête du script.
3. `git diff-tree -m --first-parent` ignore `--first-parent` : sur un merge, la liste est l'union des deux parents. Plus prudent qu'annoncé (jamais « doc seule » à tort). À faire : corriger le commentaire, garder la commande. Même forme dans `sans_ci` de `deploy-prod.sh`.
4. La regex de la ligne `version` accepte un `"version"` imbriqué dans `package.json` : sans effet sur les types, laissé.
5. Tests à ajouter : un commit de merge dans la chaîne, `data/x.md` (a une CI, n'est pas enjambé), le plafond de 30 commits de doc.

Traité le 2026-12-25, avant l'ouverture de la PR :

- **Point 2** : le script lit le run de `quality.yml` lancé par le push de `main` (`actions/workflows/quality.yml/runs?head_sha=…&event=push&branch=main`), puis le job « Type Check » de ce run (`actions/runs/<id>/jobs`). Aucun run de push → le Type Check tourne. Les deux lectures essayées en vrai, en lecture seule, sur les runs de `61999a3e4c` et de la v0.177.0 : `success` les deux fois.
- **Point 3** : commentaire de `sans_ci` corrigé (sur un merge, fichiers différents de chacun des deux parents), commande gardée.
- **Point 5** : 6 tests ajoutés (25 au lieu de 19) : vert de PR seulement, merge d'une PR de code, merge d'une PR de doc avec et sans code arrivé entre-temps sur `main`, `data/x.md`, plafond (29 commits de doc enjambés, 30 non). Preuve inverse : sans `event=push&branch=main`, 6 tests rouges.
- **Points 1 et 4** : laissés (1 : à dire à David ; 4 : sans effet).
- **Non vérifiable avant la prochaine mise en prod** : que le jeton de la Porte de la CI lit bien ces deux adresses (permissions par défaut du dépôt : `read`). S'il ne les lit pas, le Type Check tourne, comme avant : lire la ligne `ci-typecheck-repris : …`.

## Mise en prod de la v0.177.0 : la PR 7 vue en vrai (2026-12-25)

Demandée par David. Run de la CI : 51742669156, vert, sans relance. PR 8 pas mergée : ancien découpage (4 shards serveur, 2 client, Type Check lancé).

- **`production` avancée avant la CI** : `origin/production` et `origin/main` sur le commit de version dès le tag, CI encore « pending ».
- **Bascule seule au vert** : `mises-en-prod.csv` donne CI de la version 664 s, puis Vercel 1 s et bascule 1 s (médiane de Vercel avant la PR 7 : 214 s). Site vérifié par le script : v0.177.0 en ligne, 63 chemins répondent.
- **Base du lint** : `ci-base-version-verte : v0.176.1 (869310a220…), CI verte`, 367 fichiers relus, job Lint 206 s.
- **Durées des jobs** : tests client 518 et 590 s, Type Check 575 s, tests serveur 283, 320, 364 et 452 s, les autres sous 210 s. Ce jour-là, l'attente tenait aux tests client et au Type Check, pas aux tests serveur.
- **`ignoreCommand`** (lu par `vercel inspect <url> --logs`) : `commit af99ba973, dernier déploiement 869310a22` puis `src/ ou static/ a changé depuis 869310a22 → build`. 869310a22 est la v0.176.1, la version en ligne juste avant : `VERCEL_GIT_PREVIOUS_SHA` est juste dans le cas courant (version construite pendant sa CI, puis mise en ligne). Même lecture sur la v0.176.1 (dernier déploiement : la v0.176.0).
- **Toujours pas vu** : ce que vaut `VERCEL_GIT_PREVIOUS_SHA` après une version construite mais jamais mise en ligne (CI rouge, version retenue). Aucune version rouge depuis la PR 7 ; à lire le jour où cela arrive, sur la version suivante.

## Mise en prod de la v0.178.0 : la PR 8 vue en vrai (2026-12-25)

Demandée par David. Run de la CI : 51769708561, vert, sans relance. 35 commits de `main` livrés, jusqu'à #4588.

- **Type Check repris de `main`** : la Porte de la CI écrit `ci-typecheck-repris : verdict repris de 1e4ba1369f (Type Check vert), le Type Check de la version est sauté`, après trois commits de doc enjambés (`7c5fb2bfb0`, `16cd457c20`, `f94c6160c8`). Le jeton de la CI lit donc bien les deux adresses GitHub. Étape faite en 1 s.
- **Type Check sauté, « CI Summary » vert** : job Type Check `skipped`, « CI Summary » `success`.
- **Tests serveur en 6 shards** : 240, 317, 365, 379, 237 et 250 s (job entier, shards 1 à 6). Écart de 142 s entre le plus court et le plus long.
- **Tests client en 4 shards** : 308, 382, 353 et 384 s (shards 1 à 4).
- **Job le plus long** : tests client 4/4, 384 s ; puis client 2/4 (382 s) et serveur 4/6 (379 s). Les autres : Lint 162 s, Build 137 s, Garde SECURITY DEFINER 121 s, cliquet 114 s.
- **CI de la version** : 503 s pour `deploy:prod` (`mises-en-prod.csv`), 497 s de bout en bout chez GitHub, contre 664 s et 634 s pour la v0.177.0 le matin même (4 shards serveur, 2 client, Type Check lancé de 575 s). Gain : 2 min 40 s. Vercel 0 s, bascule 0 s : la version était construite et retenue. Site vérifié par le script : v0.178.0 en ligne, 63 chemins répondent.
- **Pas regardé** : attente des runners (jour férié, peu de sessions) ; une seule mise en prod, pas une médiane.

## Recomptage des axes avant clôture (2026-12-25)

| Axe                                                                        | Fait par                                                                                                                                    |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. CodeQL hors des merges                                                  | PR 1 (#4446)                                                                                                                                |
| 2. Vercel pendant la CI de la version                                      | PR 7 (#4544), vue sur la v0.177.0                                                                                                           |
| 3. Tests ciblés sur les PR, suite entière sur la version et `main`         | PR 3 à 6 (#4463, #4472, #4497, #4499)                                                                                                       |
| 4. Filtre `paths` des tests d'intégration sur PR                           | **pas examiné**                                                                                                                             |
| 5. Shards serveur équilibrés                                               | PR 1 et 2 (#4446, #4452)                                                                                                                    |
| 6. Type Check sauté sur le commit de version                               | PR 8 (#4576), vue sur la v0.178.0                                                                                                           |
| 7. Tests client en 4 shards                                                | PR 8 (#4576), vue sur la v0.178.0                                                                                                           |
| 8. `deploy:prod` : relire toutes les 10 s, ne plus attendre « CI Summary » | **pas fait** : `PAUSE` vaut toujours 30 s dans `scripts/deploy-prod.sh`, et « CI Summary » est le contrôle que Vercel attend depuis la PR 7 |

Les axes 4 et 8 n'ont ni PR ni décision de David dans ce journal : question posée le 2026-12-25 avant toute clôture.

## Axe 4 examiné : tests d'intégration sur les PR (2026-12-25)

Demandé par David. Mesure seule, rien de changé. Période : du 2026-12-20 au 2026-12-25 matin, 237 PR mergées.

- **Passages** : 191 passages de `nightly-integration.yml` lancés par des PR (155 branches), 4 540 minutes de runner.
- **Le filtre `paths` n'est pas le coût.** Un passage lancé pour rien coûte deux jobs de 50 s (« Integration paths filter », « Integration scope »), soit 308 min sur la période (7 %). Le coût est décidé après, par le job de portée (`scripts/ci-integration-ciblee.sh` puis `scripts/ci-integration-touches.ts`, en place depuis le 2026-11-21) : suite complète en 4 shards, ou seulement les tests atteints.
- **Suite complète : 147 passages sur 191, 4 137 min (91 %)**, 28 min de runner par passage ; shard 4/4 le plus long (médiane 558 s, 49 fois plus de 10 min). Tests ciblés : 39 passages, 86 min.
- **Pourquoi la suite complète** (raison écrite par le job de portée) : 127 fois un fichier « ni code, ni doc, ni test d'intégration » ; 20 fois des tests réellement atteints, trop nombreux pour un seul shard ; 2 fois un fichier supprimé ou renommé.
- **Les 127, par fichiers hors `src/` de la PR** (124 rattachés à leur PR, fichiers de la PR dans son état final) :
  - 76 avec une migration (`supabase/migrations/`), dont 23 où c'est le seul fichier hors `src/` ;
  - 9 avec `package.json` ou le lockfile seuls ;
  - **21 où il n'y a que des fichiers que la suite ne lit pas a priori** : `e2e/` seul (13), `scripts/` seul (3), `data/` et `scripts/` (4), `.claude/` et `scripts/` (1). Environ 590 min, 13 % des minutes d'intégration. À vérifier fichier par fichier contre la fermeture des imports (certains `scripts/` et `data/` sont lus par la suite) ;
  - le reste : mélanges avec migration, `tests/helpers/`, fixtures, `nightly-integration.yml` lui-même.
- **Lecture** : l'axe tel qu'écrit le 2026-12-22 (resserrer `paths`) ne rapporte presque rien. Le gain possible est dans la règle de portée : tenir pour neutres les fichiers hors `src/` que la suite n'atteint pas (`e2e/`, `.claude/`, scripts non importés par la suite), au lieu de partir en suite complète au premier d'entre eux. Les PR à migration restent en suite complète (règles d'accès, schéma) : pas proposé.

**Décision de David (2026-12-25) : axe 4 abandonné.** À « prépare-t-on la phase 0 de la version étroite (`e2e/`, `.claude/`, scripts non importés tenus pour neutres) ? », David a répondu non. Rien n'est changé à la règle de portée.

## Axe 8 examiné : relectures de `deploy:prod` (2026-12-25)

Mesure seule, rien de changé.

- **« Ne plus attendre CI Summary » : sans objet depuis la PR 7.** Vercel retient la version sur ce contrôle ; le script ne peut pas conclure avant lui.
- **Les ~45 s du 2026-12-22 venaient de trois boucles** de 30 s (CI, construction Vercel, bascule). Depuis la PR 7, Vercel et la bascule durent 0 à 1 s (`mises-en-prod.csv`, v0.176.0 à v0.178.0) : il reste une seule boucle.
- **Attente mesurée entre la fin de la CI chez GitHub et la suite du script** : 28 s sur la v0.177.0 (07:01:49 → 07:02:17), 5 s sur la v0.178.0 (10:29:50 → 10:29:55). Attendu avec 30 s : 15 s en moyenne ; avec 10 s : 5 s. Gain : 10 s en moyenne, 20 s au plus, sur une mise en prod de 8 à 11 minutes.
- **Coût** : une ligne (`PAUSE`, `scripts/deploy-prod.sh`), trois fois plus de lectures chez GitHub (sans effet sur les quotas), mais du code : branche, PR, CI.
