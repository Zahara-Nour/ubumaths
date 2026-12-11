## Reprendre ici

_Mis à jour le 2026-12-11, après la v0.147.0._

- **État** : les trois points sont réglés et en prod (v0.147.0, avec #3875). Première mise en prod avec l'alerte : CI de version 10 min 49, Lint 1 min 36, aucun job au-delà de 3 × sa référence, aucune alerte (attendu) · **Prochaine action** : clore le chantier (versement dans `docs/systeme/` ou `docs/pratiques/`, archivage du journal) si David le veut · **En attente de David** : clôture du chantier · **Pièges en cours** : remise à zéro des alertes après une relance de la CI non testée ; pas de délai maximum sur `gh` · **Worktree / branche** : aucun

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

## Point 2 — mesure (2026-12-11)

- Les caches ESLint de `refs/pull/N/merge` ne sont lisibles que par la PR elle-même : un run de
  `main` ne lit que les caches de `refs/heads/main` (portée des caches GitHub par branche). Sur
  `main`, le Lint ne tourne que sur les commits de version (merges : job `Lint` « skipped ») ; les
  caches de `main` viennent donc des versions et du lint de nuit.
- Taille : tous les caches font 503 à 521 Ko (PR comme `main`), donc tous couvrent l'arbre entier ;
  aucun cache « partiel ». Total : 149 caches, environ 75 Mo, sans effet sur le quota.
- La v0.145.0 a relu de zéro parce que sa clé (config `a3598…`) ne trouvait que des caches de
  l'ancienne config (`b9eca…`, venus de la v0.144.0 et du lint de nuit) : un cache sans valeur
  après #3860. Une PR ne pouvait rien y changer.
- Conclusion : passer les PR en restauration seule n'aurait rien changé à la version, et ferait
  relire davantage à chaque nouveau push sur une même PR. **Proposé : abandonner le point 2.**

## Point 3 — phase 0 (à valider)

But : pendant `pnpm deploy:prod`, voir tout de suite qu'un job de la CI de version tourne beaucoup
trop longtemps, au lieu de le découvrir 30 min plus tard.

- **Nominal** : à l'étape 3 (attente de la CI de la version, relue toutes les 30 s), lire aussi les
  jobs en cours. Si un job tourne depuis plus de N × sa référence (`job:<nom>` dans
  `scripts/durees/reference.json`), afficher **une fois** pour ce job : « ⚠️ Lint tourne depuis
  4 min 40 s, plus de 3 × sa référence (1 min 32 s) : anormal. <lien du job> ». La mise en prod
  continue d'attendre : l'alerte n'arrête ni n'annule rien.
- **Limite** : job sans référence → aucune alerte. Run relancé par le script (`relancer`) → les
  alertes repartent de zéro. Job déjà fini, même lent → pas d'alerte en direct (`pnpm durees` le
  voit la nuit).
- **Erreur** : API GitHub illisible → aucune alerte, l'attente continue comme aujourd'hui.

Mesure du seuil (durées des jobs, v0.144.0 et v0.146.0) : à 1,5 × la référence, l'alerte aurait
sonné à tort sur la v0.146.0 (Lint 161 s > 138 s ; Client Tests 2/2 615 s > 588 s). À 3 ×, aucune
fausse alerte sur ces deux versions, et le 2026-12-11 elle sonnait à 4 min 36 s au lieu de 34 min.

Questions pour David :

- **A. Seuil** : 3 × la référence de chaque job (recommandé, mesuré ci-dessus), ou autre ?
- **B. Canal** : une ligne dans la sortie de `deploy:prod` seulement (la session qui le lance la
  lit et te le dit, recommandé), ou aussi une notification sur ton téléphone (`pnpm prevenir`) ?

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
- 2026-12-11 — Point 2 mesuré (sans objet, abandonné), phase 0 du point 3 validée (3 ×, sortie de
  `deploy:prod` seule). Point 3 codé : `jobsLents` (logique.ts, 4 tests), `jobs-lents.ts` (lu sur un
  vrai run fini et un en cours : rien à signaler, code 0), `signaler_jobs_lents` dans
  `deploy-prod.sh` (3 tests : une alerte par job malgré plusieurs attentes, deux jobs, outil
  illisible). Doc : environnement-de-dev.md § durées.
- 2026-12-11 — #3875 mergée, `deploy:prod` lancé à la demande de David : v0.147.0 en ligne. CI de
  version 649 s, Lint 96 s (diff depuis la prod), plus long job Client Tests 2/2 594 s ; aucune
  alerte affichée, ce qui est juste (tous sous 3 × leur référence).
- 2026-12-11 — Migrations des autres sessions jouées (par elles), `deploy:prod` relancé : v0.146.0
  en ligne. Lint de la version 14 h 35 → 14 h 37 min 44 (2 min 41 s), CI de version 10 min, Vercel
  3 min 30. La v0.145.0 n'a jamais été livrée (dépassée par la 0.146.0).
