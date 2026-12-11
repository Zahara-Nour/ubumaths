## Reprendre ici

_Mis à jour le 2026-12-11, go de David pour les points 2 et 3._

- **État** : point 1 livré et mesuré (v0.146.0, Lint de version 2 min 41 s) ; **points 2 et 3 acceptés par David le 2026-12-11** (« Ok pour les améliorations »), rien codé · **Prochaine action** : worktree `fix/lint-cache-alerte` ; point 2 : MESURER d'abord (taille et contenu des caches `eslint-content-*` d'une PR et du lint de nuit, `gh api …/actions/caches`), puis PR en lecture seule (`actions/cache/restore`) si un cache de PR remplace bien celui de la nuit ; point 3 : phase 0 à écrire (quand alerter, par quel canal : `pnpm prevenir` ? message de `deploy:prod` ?) et à faire valider avant de coder · **En attente de David** : phase 0 du point 3 · **Pièges en cours** : aucun · **Worktree / branche** : aucun

---

# Chantier `lint-version` — Lint trop long sur le commit de version

Constat du 2026-12-11 (`pnpm deploy:prod`, v0.145.0) : CI de version de référence 7 min, Lint de
référence 1 min 30 (`scripts/durees/reference.json`). Ce jour-là, tous les jobs étaient finis en
11 min, mais l'étape « Run ESLint » du job Lint dépassait 34 min. David : « ce n'est pas normal ».

## Cause (hypothèses, à mesurer)

- `scripts/ci-lint-fichiers.sh` : hors PR → « tout l'arbre » (`.`), ~2 000 fichiers.
- Cache `.eslintcache` (`quality.yml`, `actions/cache@v6`, clé
  `eslint-content-<os>-<hash lock+config>-<sha>`, restauration par préfixe) : la version reprend le
  cache le plus récent, celui d'une PR, qui ne couvre peut-être pas l'arbre.
- MAIS `lint-nocturne.yml` relit le même arbre en 1 min 30 à 3 min (5 derniers runs) : 34 min
  ressemble plutôt à un job BLOQUÉ. Non prouvé (journal visible seulement à la fin du job).
- Lint complet presque inutile à ce moment : chaque fichier a été linté sur sa PR, et le lint de
  nuit relit tout `main`.

## Propositions (posées à David le 2026-12-11)

1. Commit de version : ne linter que ce qui a changé depuis la dernière version (diff contre
   `production`, mêmes exceptions que sur une PR : config ESLint, dépendances, tsconfig… → tout).
   Le 2026-12-11 : ~130 fichiers au lieu de ~2 000. Fichier : `scripts/ci-lint-fichiers.sh` + tests.
2. PR : restaurer le cache ESLint sans le sauvegarder (restore seul), pour que le cache restant soit
   celui de la nuit, complet. Mesurer d'abord que c'est bien la cause.
3. Alerte de `pnpm durees` pendant la CI de version (job > 1,5 × sa référence), pas seulement la nuit.

Plan de secours proposé : annuler le run bloqué, relancer le Lint seul ; s'il dépasse 5 min (plus que
le lint de nuit le plus lent), l'arrêter, faire le point 1, puis relancer `deploy:prod`.

## Journal

- 2026-12-11 — Run de la v0.145.0 annulé (autorisé par David) : le journal de l'étape ESLint
  n'écrivait rien pendant 37 min (ESLint ne parle qu'à la fin : blocage ou lenteur, impossible à
  dire). Lint relancé seul : toujours en cours après 7 min 30, plus que le lint de nuit le plus lent
  → lenteur. `deploy:prod` abandonné à 45 min, prod en 0.144.0. Point 1 codé :
  `CI_LINT_BASE` (quality.yml, commit `chore(release): …`) → `ci-lint-fichiers.sh` compare à
  `origin/production`, mêmes règles qu'une PR, montée de `version` ignorée ; 3 tests (rouges puis verts).
- 2026-12-11 — Vraie cause trouvée : `eslint.config.js` changé par #3860 (12 h 45) → cache ESLint
  invalidé, et aucun lint de nuit encore passé avec la nouvelle config → tout l'arbre de zéro (530 s
  en local, > 45 min en CI). La relance du Lint de la v0.145.0 tournait encore dans « Run ESLint »
  (la capture de David montrait « Guard doc coverage » à 8 min : l'API donne 6 s pour cette étape).
  Revue (`code-reviewer`) : le premier correctif retombait sur tout l'arbre dans ce cas précis →
  au commit de version, ni config, ni dépendances, ni nombre de fichiers ne font relire tout
  l'arbre (la PR qui les change a tout relu ; filet : lint de nuit). Filtre de package.json retiré.
- 2026-12-11 — Migrations des autres sessions jouées (par elles), `deploy:prod` relancé : v0.146.0
  en ligne. Lint de la version 14 h 35 → 14 h 37 min 44 (2 min 41 s), CI de version 10 min, Vercel
  3 min 30. La v0.145.0 n'a jamais été livrée (dépassée par la 0.146.0).
