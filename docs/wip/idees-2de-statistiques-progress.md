# Chantier `idees-2de-statistiques`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3378 et son `db:migrate` (lancé par David)._

- **État** : tout le lot est en prod, vérifié par MCP. N1 (7c28efae) en brouillon, rangé sans point (effectifs et
  fréquences, niveau 7) ; +8 variations publiées : 7a56029d (indices 2, 3), 6b2b7055 (2), ef92701a (3), 6acde723 (3),
  4604b429 (3), 593cb70b (2), b73677c8 (3). Garde des niveaux verte.
- **Prochaine action** : lire les verdicts de David en base (`question_template_reviews`, `reviewed_at` après le
  2026-11-29 15:30), corriger, puis `publier-lot.ts --dir scripts/questions/idees-2de-statistiques-neufs` en
  simulation ; David le lance avec `--publier`. Puis : rubrique « publiée », réservations levées, journal versé.
- **En attente de David** : relecture dans `/dev/modeles` (`?titre=Vocabulaire statistique` ; publiés : `?titre=` de
  chacun des 7, pas de série possible : quatre niveaux, 2de, 3e, 4e, 5e).
- **Pièges en cours** : messages d'erreurs prévues sous leur forme réécrite (`$360 °$`) ; variable `e` interdite.
- **Worktree / branche** : aucun.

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
- #3368 mergée (CI verte), worktree retiré.
- David crée le brouillon N1 en prod (7c28efae). Migrations générées (20261129142450 rangement,
  20261129142453 contenu), fixtures vertes, rouges sans les migrations (vérifié en les retirant).
- #3378 mergée ; `db:migrate` lancé par David (avec les migrations de `idees-2de-fonctions` et c2-07, en attente
  avant les nôtres). Vérifié en prod : nœud et niveau de N1, sans point ; nombres de variations et de specs des
  7 publiés ; tags inchangés. Garde des niveaux : aucun niveau manquant.
