# Grand Prix et Czar depuis le dashboard prof — journal

## Reprendre ici

- **État** : PR #4249 mergée le 2026-12-18 (`1930f0e17d`) ; worktree et branche retirés. Pas encore en prod.
- **Prochaine action** : `pnpm deploy:prod` (demandé par David le 2026-12-18), bloqué par 2 migrations d'autres sessions pas jouées en prod (`20261218122802` 5e relatifs, `20261218130756` 1re G exponentielles). Après la prod : clore le chantier (versement, archivage du journal).
- **En attente de David** : qui joue `db:migrate` pour ces deux migrations.
- **Pièges** : une seule partie ouverte par classe (Grand Prix OU Czar, ADR 0056) ; une bataille au sablier vide ne bloque pas un Grand Prix (règle de `launchRace`).
- **Worktree** : aucun (retiré au merge).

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
- 2026-12-18 — route `GET /api/teacher/classes/[classId]/class-game` (sous RLS, sans client service, aucune migration), `ClassGameLauncher`, boutons du dashboard, `initialClassId` sur les deux fenêtres de lancement. Tests : 32 unitaires/route verts, test à l'écran vert sur ordi-chrome (4 captures regardées). Docs : grand-prix, bataille-czar, tableaux-de-bord-et-navigation, comptes-classes-ecoles.
- 2026-12-18 — revue : `security-auditor` sans finding (personne ne gagne ni ne perd d'accès ; 404 de classe = classe inconnue seulement, en mono-professeur) ; `code-reviewer` : 2 défauts corrigés dans `ClassGameLauncher` (navigation après « Annuler » pendant la lecture ; échec de `goto` invisible qui bloquait le bouton). Lecture des parties par le prof déjà couverte en intégration (`grand-prix-base.test.ts`, `czar-base.test.ts`).
- 2026-12-18 — #4249 mergée. `deploy:prod --essai` arrêté par deux migrations d'autres chantiers non jouées en prod.
