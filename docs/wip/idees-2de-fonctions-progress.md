# Chantier `idees-2de-fonctions` : idées de la rubrique « Fonctions » (2F) de Seconde

## Reprendre ici

_Mis à jour le 2026-11-29, lot écrit, PR des fichiers._

- **État** : lot écrit et vérifié : 30 variations ajoutées en fin de 17 publiés et du brouillon 5eec6d7d
  (originaux identiques à la prod, vérifié par réexport), 4 neufs N1–N4 (18, 14, 46, 17 specs), G1 =
  `rangement.niveauxAjoutes ["2"]`. `create-questions` (simulation) vert sur les deux dossiers, `sonde-courbes`
  0 problème, rendu vu en base locale (`/dev/modeles`, copies « (essai local) »).
- **Prochaine action** : PR des fichiers (revue : aucune, contenu), CI, merge. Puis David : `create-questions
--dir scripts/questions/idees-2de-fonctions-neufs --publier` (crée N1–N4, met à jour 5eec6d7d avec
  `--mettre-a-jour`) ; je commite les ids ; puis migrations générées (rangement : neufs + G1 ; contenu : publiés),
  `security-auditor`, PR, `db:migrate` ; relecture dans `/dev/modeles` ; `publier-lot.ts`.
- **En attente de David** : son accord pour supprimer `scripts/tmp-sonde-v7.ts` (vide, laissé par un agent, non suivi).
- **Pièges en cours** : choix de 1048e462 à 6 colonnes coupés dans la grille de choix à 2 colonnes
  (MultipleChoiceInput ≥ 640 px) → V17 en tableau à compléter. N3 : attendus en décimal (`zeros: off`), 203/2 refusé
  pour sa forme. V13 : consigne « coefficients en fractions » (forme stricte du modèle). Variables `e` et `i` interdites.
- **Worktree / branche** : `../ubumaths-wt-idees-2de-fonctions`, `docs/idees-2de-fonctions`.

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
