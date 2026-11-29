# Chantier `idees-2de-fonctions` : idées de la rubrique « Fonctions » (2F) de Seconde

## Reprendre ici

_Mis à jour le 2026-11-29, lot en écriture._

- **État** : phase 0 validée en entier (« je valide tout », 23 fiches). 20 publiés réservés sur `main`
  (26221556d3), outil O1 = n° 90 de `outils-manquants.md` (14e1f6e80a). Export de prod :
  `scripts/questions/idees-2de-fonctions-publies/` (20 fichiers ; G1 : `rangement.niveauxAjoutes ["2"]`
  sur 0f673c27, 95ee57c8, 7f82d15a) et le brouillon 5eec6d7d dans `…-neufs/`. Trois agents écrivent :
  `docs/wip/questions/idees-2de-fonctions-publies-a.py` (V1–V8), `-publies-b.py` (V9–V17), `-neufs.py` (N1–N4).
- **Prochaine action** : relire le travail des agents dans les fichiers (pas leur résumé), `create-questions`
  en simulation sur les deux dossiers, `sonde-courbes`, aperçus ; essai en base locale ; PR des fichiers.
- **En attente de David** : rien (après la PR : `create-questions --publier` des neufs, `--mettre-a-jour` de 5eec6d7d).
- **Pièges en cours** : bornes de 2de (l2-1, l2-2, pas de second degré). Le brouillon 5eec6d7d se met à jour
  par `--mettre-a-jour`, pas par la migration de contenu. Page de phase 0 : 18 modèles complétés, pas 17
  (V8 en touche deux).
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
