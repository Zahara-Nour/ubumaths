# Règles des réponses — journal

## Reprendre ici

_Mis à jour le 2026-12-23, PR 1 en prod (v0.173.0)._

- **État** : PR 1 (#4498) mergée, migration `20261223105745` jouée, code en prod. Contrôlé : 195 états,
  2 acquis, 78 « à remédier », comme simulé.
- **Prochaine action** : PR 2, « Revoir » enregistré (`FlashSeries.svelte`, `TypingSeries.svelte`, condition
  `isFirstRound`) et réponses d'une Course envoyée hors délai (`evaluation-attempts.ts`, variable `late`) ;
  phase 0 déjà validée (points 4 et 9). Puis PR 3, puis la récréation des Épures.
- **En attente de David** : une petite PR de durcissement côté serveur (deux défauts relevés par l'audit,
  détail dans la mémoire de session `durcissement-reponses-eleve`), avant ou après la PR 2 ?
- **Pièges** : `student_point_state` se recalcule à chaque trace (trigger).
- **Worktree** : aucun ; en ouvrir un pour la PR 2.

Né du chantier [epures-achras](epures-achras-progress.md) (§ État des lieux des réponses), dont la
récréation attend celui-ci.

## Phase 0 (validée par David le 2026-12-23)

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

## PR 1 : acquis, révisions, Mathoux

Simulé sur la prod (lecture seule, 195 états) avec la migration telle qu'écrite :

- acquis : 16 avant, **2** après, aucun nouveau (3 ont deux jours de réussite, l'un a un échec récent) ;
- « à remédier » : 89 avant, **16** après. Plusieurs échecs du même soir sur un modèle ne font plus qu'un
  résultat, et 165 points n'ont été vus qu'un seul jour. Effet non annoncé en phase 0.
- **Tranché par David (2026-12-23)** : « à remédier » compte chaque échec récent, sauf ceux rattrapés le même
  jour (dernière réponse du jour juste, même modèle) → 78 points.

Revues : tests ajoutés (fenêtre de 3 et de 5 réponses, heure d'été), `lock_timeout` posé, bloc de recalcul
essayé sur des lignes réelles de la pile de test (transaction annulée).
