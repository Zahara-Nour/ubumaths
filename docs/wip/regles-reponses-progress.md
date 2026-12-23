# Règles des réponses — journal

## Reprendre ici

_Mis à jour le 2026-12-23, phase 0 écrite._

- **État** : règles décidées ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)),
  phase 0 écrite, rien de codé.
- **Prochaine action** : après validation de la phase 0, ouvrir le worktree et écrire les tests de la PR 1.
- **En attente de David** : valider la phase 0 ci-dessous.
- **Pièges** : `isPointLost` (Mathoux) prendrait pour « perdu » un point réussi un seul jour ;
  `student_point_state` se recalcule à chaque trace (trigger), et à l'effacement d'une trace.
- **Worktree** : aucun ; `ubumaths-wt-regles-reponses` à créer.

Né du chantier [epures-achras](epures-achras-progress.md) (§ État des lieux des réponses), dont la
récréation attend celui-ci.

## Phase 0 (à valider par David)

**Nominal**

1. Un point : pour chaque modèle, seule la dernière réponse de chaque jour (Paris) est retenue ; les
   conditions actuelles (2 modèles différents, ou 5 réussites ; pas d'échec récent) se lisent sur ces
   résultats de jour, avec en plus des réussites sur 2 jours différents.
2. Une série d'un chapitre : rien ne change.
3. Révisions : chaque réponse replanifie la question, Flash-cards, cartes de cours et révision d'un
   chapitre comprises.
4. « Revoir » en fin de Saisie ou de Flash-cards : enregistré comme le premier tour.
5. Comptes de Mère Ubu : chaque grille validée, juste ou fausse, est enregistrée sur le modèle de même
   sorte (nombres et taille).

**Limite**

6. Un modèle refait 10 fois le même soir compte pour une réussite, y compris pour les points à 5 réussites.
7. Point réussi un seul jour : pas acquis, pas « à remédier », et son Mathou ne s'endort pas.
8. Coup de pouce et QCM : toujours une demi-réussite pour les révisions, une réussite pour les acquis.
9. Course aux nombres en contrôle, envoyée hors délai : la note reste 0, les réponses reçues sont
   enregistrées pour les révisions et les acquis.
10. Contrôle commencé et jamais envoyé : rien, le serveur n'a reçu aucune réponse.
11. Visiteur sans compte, prof, parent : rien d'enregistré, comme aujourd'hui.

**Erreur**

12. Comptes : enregistrement en échec → la grille reste réussie et la gidouille versée, erreur journalisée.
13. Grille forgée → 400, rien d'enregistré.

**Données** : les points existants sont recalculés une fois ; aucune réponse effacée. Colonne ajoutée : le
nombre de jours réussis d'un point. **Accès** : personne ne lit rien de plus.

**Découpage** : PR 1, points, révisions et Mathoux (migration) · PR 2, « Revoir » et envoi hors délai ·
PR 3, Comptes de Mère Ubu. Puis la récréation des Épures.

**À préciser pendant la PR 3** : la table qui associe chaque registre des Comptes à son modèle ; 2 des 6
modèles `rayer` n'ont pas de point.
