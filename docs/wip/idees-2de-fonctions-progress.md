# Chantier `idees-2de-fonctions` : idées de la rubrique « Fonctions » (2F) de Seconde

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 publiée._

- **État** : relevé écrit (`idees-2de-fonctions-releve.md`, verdicts relus en prod : ✅ 5 · 🟡 26 · ❌ 7) ;
  page à cocher publiée : https://claude.ai/artifact/PjWyTF2UiFx6TFo5JtRDYx (collection `verdicts`,
  23 fiches : G1, V1 à V17, N1 à N4, O1, R).
- **Prochaine action** : lire les verdicts (`ArtifactData list verdicts`), consigner les réponses ici, ajouter O1
  à `outils-manquants.md` s'il est accepté (sur `main`, fichier partagé), puis écrire le gros lot (§ 3 du skill
  `idees-rubrique`) : réserver les 16 modèles publiés dans `idees-ailleurs-repartition.md` avant de les exporter.
- **En attente de David** : les verdicts de la page à cocher.
- **Pièges en cours** : bornes de 2de (l2-2 racine et cube pour résoudre seulement ; l2-1 |x| = k, |x| < k ;
  pas de second degré). 0f673c27, 95ee57c8, 7f82d15a sont tagués sur un point de 2de sans le niveau 2 (G1) :
  la garde `garde-niveaux-tags.ts` devrait les voir, à vérifier. Une fiche sans réponse n'est pas tranchée.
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
