# Chantier `runners-satures` — journal

## Reprendre ici

_Mis à jour le 2026-12-22, après #4446, PR 2 ouverte._

- **État** : PR 1 (#4446) mergée : CodeQL une fois par nuit, shards de tests équilibrés. PR 2 ouverte : le test du corpus de la liste blanche (`student-answer-safety`) découpé en 4 fichiers.
- **Prochaine action** : après le merge de la PR 2, relever la durée des 4 shards serveur sur 3 CI complètes (tableau « Shards serveur » plus bas) ; vérifier le lendemain que le CodeQL de 03:47 UTC a abouti (`gh run list --workflow codeql.yml`) ; poser à David la question des tests ciblés sur les PR (§ Tests liés).
- **En attente de David** : Vercel construit pendant la CI de la version (amende l'ADR 0021) ; Type Check (tsgo en CI, ou sauté sur le commit de version) ; tests ciblés sur les PR. Rien n'est tranché.
- **Pièges en cours** : un shard ne finit jamais avant son fichier de test le plus long (un fichier = un processus) : c'est le découpage en fichiers qui compte, pas seulement la répartition ; la durée d'un même fichier varie du simple au double selon le runner ; `vitest list` ignore `--shard` (voir un découpage : `vitest run --shard=i/n <dossier> -t zzz --reporter=json`) ; `FICHIERS_LOURDS` est relevée à la main dans les logs de la CI.
- **Worktree / branche** : `../ubumaths-wt-runners-satures`, `ci/runners-satures-2`.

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
