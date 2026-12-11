## Reprendre ici

_Mis à jour le 2026-12-11, ouverture du chantier (analyse, rien de codé)._

- **État** : analyse faite, propositions posées à David · **Prochaine action** : point 1 (le commit de version ne lint que ce qui a changé depuis `production`) si la relance du Lint de la v0.145.0 dépasse 5 min ; sinon attendre la réponse de David sur 1, 2, 3 · **En attente de David** : « je fais 1 et 2, et 3 aussi ? » ; autoriser l'annulation du run bloqué 48790850163 · **Pièges en cours** : `deploy:prod` v0.145.0 en cours (Lint de la version bloqué ou lent, > 34 min ; abandon seul à 45 min, prod restée en 0.144.0) ; aucun commit sur `main` pendant le déploiement · **Worktree / branche** : `../ubumaths-wt-lint-version` / `fix/lint-version`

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
