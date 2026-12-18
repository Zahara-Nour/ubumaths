# Grand Prix et Czar depuis le dashboard prof — journal

## Reprendre ici

- **État** : phase 0 validée par David (2026-12-18) ; code en cours sur `feat/grand-prix-dashboard`.
- **Prochaine action** : tests (route, fenêtre) → implémentation → revue → PR.
- **En attente de David** : rien.
- **Pièges** : une seule partie ouverte par classe (Grand Prix OU Czar, ADR 0056) ; une bataille au sablier vide ne bloque pas un Grand Prix (règle de `launchRace`).
- **Worktree** : `../ubumaths-wt-grand-prix-dashboard`, branche `feat/grand-prix-dashboard`.

## Phase 0 (validée le 2026-12-18)

Porte choisie : **A**, des boutons **Grand Prix** et **Czar** dans la carte « Ma classe » du dashboard prof.

**Nominal**

- Les boutons rejoignent la rangée Roue de la fortune · Batman & Robin · … pour la classe choisie.
- Clic : fenêtre « Quelle série ? » — les séries de « Mes séries », **les plus récentes en premier**, champ de recherche sur le titre.
- Série choisie → fenêtre de lancement habituelle, **classe déjà choisie**.

**Limites**

- Partie du même jeu déjà ouverte dans la classe : on y va directement, sans demander de série.
- Partie de l'autre jeu ouverte : message + lien vers elle (comme au lancement depuis « Mes séries »).
- Classe sans élève : boutons grisés.
- Aucune série : la fenêtre le dit, lien vers « Mes séries ».
- Le panier d'Automaths n'est pas proposé.

**Erreurs** : lecture en échec → message dans la fenêtre, le dashboard ne plante pas.

**Question d'accès** : la route ne lit, pour le prof connecté seulement, que ses propres séries (titres) et l'identifiant d'une partie ouverte dans une de SES classes — sous RLS (`*_select_teacher`), sans client service. Personne ne lit rien de neuf.

## Journal

- 2026-12-18 — phase 0 validée (A, Czar aussi, récentes en premier).
