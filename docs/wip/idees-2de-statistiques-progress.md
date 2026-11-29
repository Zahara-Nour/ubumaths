# Chantier `idees-2de-statistiques`

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture du chantier._

- **État** : relevé fait (`docs/wip/idees-2de-statistiques-releve.md`), phase 0 publiée (10 fiches).
- **Prochaine action** : lire les verdicts de la page à cocher (`ArtifactData list`, collection `verdicts`),
  réserver les 7 modèles publiés dans le tableau, écrire le lot.
- **En attente de David** : verdicts des fiches F1 à F7, N1, O1, R sur la page à cocher.
- **Pièges en cours** : —
- **Worktree / branche** : `../ubumaths-wt-idees-2de-statistiques`, `docs/idees-2de-statistiques`.

Page à cocher : https://claude.ai/artifact/QbtQFRcsvbZeNKZ9coZzvC (Oui / Non / Autrement + note, collection `verdicts`).

## Phase 0 (2026-11-29)

| Fiche | Idée (exercice)                                                   | Recommandation               | Point        |
| ----- | ----------------------------------------------------------------- | ---------------------------- | ------------ |
| F1    | Lire Q1, Q3, EIQ sur le polygone des fréquences cumulées (2S20-4) | 2 variations de 7a56029d     | 2-480        |
| F2    | EIQ d'une série à effectifs (2S20-11)                             | 1 variation de 6b2b7055      | 2-483        |
| F3    | Écart type d'une série à effectifs, moyenne à calculer (2S20-10)  | 1 variation de ef92701a      | 2-370        |
| F4    | « Moins de k » dans un tableau d'ECC (2S20-8)                     | 1 variation de 6acde723      | 3-028        |
| F5    | Étendue lue sur une courbe de données (2S20-15)                   | 1 variation de 4604b429      | 4-041        |
| F6    | Circulaire : de l'angle au pourcentage (2S20-13)                  | 1 variation de 593cb70b      | 5-111        |
| F7    | Q3 d'une boîte face à la médiane de l'autre (2S21-2)              | 1 variation de b73677c8      | 2-484        |
| N1    | Population, caractère, nature du caractère (2S20-7)               | nouveau modèle, 3 variations | aucun        |
| O1    | Diagramme semi-circulaire (2S20-14)                               | outil à ajouter à la liste   | 5-111, 5-113 |
| R     | Séries longues, variance, `$` du tableur, enchaînements, 2S11-1   | rien                         | —            |

Notes : variance hors bornes de 2de (non demandée en F3) ; 2S11-1 relève de la rubrique 2P. Question d'accès :
personne ne gagne d'accès (variations ajoutées, un modèle rangé).

## Historique

### 2026-11-29 — ouverture

- Rubrique prise dans `docs/wip/idees-ailleurs-repartition.md`.
- Nos modèles de stats relevés en prod (MCP, lecture seule) : 26 modèles de 2de déjà publiés sur les points
  2-369 à 2-487 et 2-402 (un par point, souvent une seule variation), plus les modèles de 3e, 4e et 5e.
- Relevé : deux agents Sonnet (10 et 9 exercices), verdicts revérifiés dans leur code et dans nos variations
  (MCP). Corrections : 82ba1365 v2 couvre déjà « au moins combien de valeurs ≤ Q1 » ; le bloc ` ```courbe `
  trace une courbe de données (F5 possible) ; le bloc ` ```circulaire ` n'a pas de demi-disque (O1).
