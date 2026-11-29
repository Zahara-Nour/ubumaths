# Chantier `idees-2de-fonctions` : idées de la rubrique « Fonctions » (2F) de Seconde

## Reprendre ici

_Mis à jour le 2026-11-29, après #3374._

- **État** : #3374 mergée (migrations `20261129140514` rangement N1–N4 + niveau 2 de G1, `20261129140536` 29 variations
  sur 17 publiés), **pas encore en prod**. Question d'accès validée par David (« je valide », 2026-11-29).
- **Prochaine action** : David lance `pnpm db:migrate` (pousse aussi `20261129104607` de #3367, session
  `outil-ecritures-exactes`) ; vérifier `migration list --linked` vide et 4 brouillons rangés au MCP ; puis relecture
  dans `/dev/modeles` (brouillons : `?noeud=` / `?point=` ; publiés complétés : série de relecture) ; enfin
  `publier-lot.ts --dir scripts/questions/idees-2de-fonctions-neufs` en simulation, David avec `--publier`.
- **En attente de David** : `pnpm db:migrate`.
- **Pièges en cours** : 1048e462 : un choix entre tableaux à 6 colonnes est coupé dans la grille à 2 colonnes
  (MultipleChoiceInput ≥ 640 px), d'où V17 en tableau à compléter. N3 : attendus décimaux (`zeros: off`), 203/2 refusé.
  V13 : consigne « coefficients en fractions ». Variables `e` et `i` interdites.
- **Worktree / branche** : aucun (retiré par `pr:merger`).

## Historique

### 2026-11-29 : réservation et relevé

- Rubrique réservée sur `main` après le déblocage de l'index du dépôt principal (reste de la
  session `outil-motif-suivant`, retiré par elle).
- 37 exercices 2F hors `-old` (2F13 à 2F42). Nos modèles de prod relevés au MCP : 72 modèles de
  Seconde tagués sur les points 2-325 à 2-477, 2-491, 2-492. Points de Seconde sans modèle :
  2-495 (modéliser), 2-353 (optimisation), 2-351, 2-452, 2-454 (outil numérique).

### 2026-11-29 : relecture en prod et phase 0

- Verdicts douteux des agents relus en prod (variations et variables) ; 3F20-2 lu (relais de 2F21-11 : image,
  antécédent, expression, par expression, valeurs ou graphique ; couvert). Corrections : 9723b1e4 a déjà le
  dénominateur produit ; 08c059b8 tire les 4 sens mais k carré parfait ; bcfbf5f8 `w` = juste ou décalé de ±1..3 ;
  37f39db3 / 2a249385 sans ∅ ni √k ; 0f673c27, 95ee57c8, 7f82d15a tagués 2-328 / 2-448 / 2-349 sans le niveau 2.
- Pas de point de 2de pour le signe lu sur une courbe (5397c20f reste en 1re), ni pour f(n + 1) (N4 sans point),
  ni pour les variations de l'inverse (encadrement de 1/x laissé).
- Le bloc `variation` sait la double barre et les limites : pas d'outil pour 2F40-1. Seul outil : O1 (case jugée
  par appartenance à un ensemble, 2F32-1 c), à ajouter à `outils-manquants.md` après le verdict.
- Page à cocher publiée (23 fiches) ; collection `verdicts` vide à la publication.
- David : « je valide tout » (2026-11-29) : les 23 fiches telles que recommandées. Réservations sur `main`,
  outil n° 90. Export de prod des 20 publiés et du brouillon 5eec6d7d.
- Lot écrit par trois agents (scripts `docs/wip/questions/idees-2de-fonctions-{publies-a,publies-b,neufs}.py`),
  relu par la session : corrections demandées et faites (N3 forme stricte puis attendus décimaux, N1 positions tirées,
  V9 courbe lisible à ±8, V13 consigne en fractions, V16 specs à graine fixe comme les originales, V17 tableau à
  compléter). Rendu vérifié à l'écran en base locale (22 copies « (essai local) », test Playwright jetable retiré).

### 2026-11-29 : migrations du lot (seconde PR)

- Ids de N1–N4 (créés en brouillon par David) reportés dans les fichiers ; N4 : `"point": null` explicite (pas de
  point de 2de pour f(n + 1), cf. phase 0), exigé par `migration-rangement.ts`.
- `20261129140514_questions_idees_2de_fonctions_rangement_tags.sql` : N1–N4 rangés (N1 2-473, N2 2-355, N3 2-495,
  N4 sans tag), niveau 2 ajouté à 0f673c27, 7f82d15a, 95ee57c8 (G1). Les 14 autres publiés : déjà rangés.
- `20261129140536_questions_idees_2de_fonctions_publies_contenu.sql` : 29 variations sur 17 publiés. La 30ᵉ
  (brouillon 5eec6d7d, 3 variations) est déjà en prod par le `create-questions --publier` de David (relu au MCP).
- Fixtures rejouées : 687 verts ; corps des deux migrations vidé sur copie → 10 rouges ; restauré à l'identique.
- #3374 mergée ; `security-auditor` : 0 bloquant (2 mineurs du générateur laissés : `updated_at` mis à jour par la
  migration de contenu, mention générique d'`options`). `db:migrate` non lancé : migration d'une autre session en attente.
