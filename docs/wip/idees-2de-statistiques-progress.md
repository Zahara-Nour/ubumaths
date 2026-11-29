# Chantier `idees-2de-statistiques`

## Reprendre ici

_Mis à jour le 2026-11-29, lot écrit (avant la PR des fichiers)._

- **État** : phase 0 validée en bloc par David (« je valide tout »). Lot écrit : 8 variations sur 7 publiés
  (`scripts/questions/idees-2de-statistiques-publies/`, script `docs/wip/questions/idees-2de-statistiques-publies.py`)
  et N1 neuf (`…-neufs/`, script `…-neufs.py`). `create-questions` en simulation vert, `sonde-courbes` 0 problème,
  rendu vu dans `/dev/modeles` (copies « (essai local) » en base locale). 7 modèles réservés et outil n° 88 sur `main`.
- **Prochaine action** : PR des fichiers (revue : aucune, contenu) → merge → David lance `create-questions
--publier` sur `…-neufs` → commiter l'id → migrations de rangement (N1 sans point) et de contenu (7 publiés),
  `security-auditor`, `db:migrate`.
- **En attente de David** : rien avant le merge.
- **Pièges en cours** : messages d'erreurs prévues écrits sous leur forme réécrite (`$360 °$`, pas de `- (…)`) ;
  variable `e` interdite (Euler).
- **Worktree / branche** : `../ubumaths-wt-idees-2de-statistiques`, `docs/idees-2de-statistiques` ; serveur de dev 5176.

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

### 2026-11-29 — lot écrit

- David valide toutes les fiches. Réservations (7 modèles) et outil n° 88 commités sur `main` (021eabf6da).
- Variations : 7a56029d +2 (Q1 ou Q3 ; écart interquartile, 25 % et 75 % sur un sommet), 6b2b7055 +1, ef92701a +1
  (deux familles d'effectifs à écart type exact, notes de 2 à 20), 6acde723 +1, 4604b429 +1 (courbe de données),
  593cb70b +1 (alliage), b73677c8 +1. Chaque variation : 3 erreurs prévues, un coup de pouce. Formule des quartiles
  de F2 (indicatrices sur les effectifs cumulés) vérifiée contre la définition sur 100 000 tirages.
- N1 « Vocabulaire statistique : population, caractère » : 3 variations, 6 enquêtes, 19 specs ; rangé sans point,
  « Statistiques > Représenter des données > effectifs et fréquences », niveau 7.
- Relu à l'écran (`/dev/modeles`, WebKit) : deux défauts corrigés (« le étain » en F6 ; notes jusqu'à 21 en F3).
