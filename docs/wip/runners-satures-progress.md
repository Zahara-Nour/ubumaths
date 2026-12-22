# Chantier `runners-satures` — journal

## Reprendre ici

_Mis à jour le 2026-12-22, PR 1 ouverte._

- **État** : PR 1 ouverte (CodeQL une fois par nuit, shards de tests équilibrés).
- **Prochaine action** : après le merge, relever la durée des 4 shards serveur sur 3 CI complètes et la comparer au tableau ci-dessous ; puis préparer pour David la question des tests ciblés sur les PR (point 3), avec ce qu'ils laisseraient passer.
- **En attente de David** : Vercel construit pendant la CI de la version (amende l'ADR 0021) ; Type Check (tsgo en CI, ou sauté sur le commit de version) ; tests ciblés sur les PR. Rien n'est tranché.
- **Pièges en cours** : `vitest list` ignore `--shard` (pour voir un découpage : `vitest run --shard=i/n <dossier> -t zzz --reporter=json`) ; la liste `FICHIERS_LOURDS` est relevée à la main dans les logs de la CI.
- **Worktree / branche** : `../ubumaths-wt-runners-satures`, `ci/runners-satures`.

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
