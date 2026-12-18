# Grand Prix et Czar depuis le dashboard prof — journal

## Reprendre ici

- **État** : chantier **clos** le 2026-12-18 — en prod dans v0.157.0 (#4249). Doc durable versée dans `docs/systeme/grand-prix.md` (§ Les écrans, « Lancer du tableau de bord prof »), `bataille-czar.md`, `tableaux-de-bord-et-navigation.md`.
- **Prochaine action** : aucune.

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
- 2026-12-18 — migrations 5e relatifs et 1re G exponentielles jouées (`db:migrate --include-all`, à la demande de David, suppressions relues : rollback commenté et tables temporaires seulement). v0.157.0 en prod, 60 chemins vérifiés. Chantier clos, journal archivé.
