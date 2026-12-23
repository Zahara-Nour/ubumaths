# Règles des réponses — journal

## Reprendre ici

_Mis à jour le 2026-12-23, PR 3 ouverte._

- **État** : PR 1 (#4498) en prod (v0.173.0). Durcissement (#4502) et PR 2 (#4503) mergés, en attente du
  prochain `deploy:prod`. PR 3 (Comptes de Mère Ubu) codée, revues faites, PR ouverte.
- **Prochaine action** : après le merge de la PR 3, `db:migrate` de `20261223182011_trace_recreation.sql`
  (additive, conditions remplies ; lister les migrations en attente avant), **avant** tout `deploy:prod`.
  Puis la récréation des Épures (chantier `epures-achras`), et clore celui-ci.
- **À inscrire au registre** (`pnpm ecarts ajouter V --domaine descente`) : une réponse tapée en combat de la
  Descente ne laisse aucune trace, `chk_trace_answer_by_place` refuse `answer_parts` au lieu `descente` alors
  que `src/lib/server/descente/combat.ts` les envoie (prouvé dans la pile de test, 23514).
- **En attente de David** : son accord pour refaire `git pull --rebase` dans le dépôt principal (deux échecs
  « Cannot rebase onto multiple branches », une autre session y travaillait).
- **Pièges** : `student_point_state` se recalcule à chaque trace (trigger).
- **Worktree** : `ubumaths-wt-regles-reponses-comptes`, retiré au merge.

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

**Précisé pendant la PR 3** : la table qui associe chaque registre des Comptes à son modèle (§ PR 3).

## PR 1 : acquis, révisions, Mathoux

Simulé sur la prod (lecture seule, 195 états) avec la migration telle qu'écrite :

- acquis : 16 avant, **2** après, aucun nouveau (3 ont deux jours de réussite, l'un a un échec récent) ;
- « à remédier » : 89 avant, **16** après. Plusieurs échecs du même soir sur un modèle ne font plus qu'un
  résultat, et 165 points n'ont été vus qu'un seul jour. Effet non annoncé en phase 0.
- **Tranché par David (2026-12-23)** : « à remédier » compte chaque échec récent, sauf ceux rattrapés le même
  jour (dernière réponse du jour juste, même modèle) → 78 points.

Revues : tests ajoutés (fenêtre de 3 et de 5 réponses, heure d'été), `lock_timeout` posé, bloc de recalcul
essayé sur des lignes réelles de la pile de test (transaction annulée).

## PR 2 : « Revoir » et Course hors délai

- « Revoir » (Saisie, Flash-cards) : une trace par réponse, comme au premier tour ; pas de second gain du
  Palotin. Une trace perdue pendant « Revoir » est dite en fin de tour (`onReviewed`).
- Course hors délai : note 0, copie rendue vide, rien dans `test_answers`. Seules les réponses réellement
  données partent aux révisions (`lateReviewsOf`) : une question vide n'est pas comptée ratée, alors qu'elle
  l'est dans une copie envoyée à temps. Une case choix illisible est ignorée au lieu de refuser l'envoi.
- Écran : « aucune réponse n'a pu être comptée **dans la note** ».
- Revues sans finding bloquant ; ajoutés : test de deux envois tardifs simultanés, journal d'erreur sans la
  ligne refusée (`record-series-reviews.ts`). Vérifié dans la vraie page : `e2e/verifs/revoir-enregistre.spec.ts`.

## PR 3 : Comptes de Mère Ubu

- Table registre → modèle (sorte de nombres et taille, règle validée en phase 0) : registres 1 à 3 → entiers,
  petite grille ; 4 à 9 et Compte du jour → entiers, grande ; 10 à 12 → décimaux, grande ; 13 à 15 et libre →
  relatifs, grande (`src/lib/server/games/comptes-modele.ts`).
- Les deux modèles d'entiers n'ont pas de point du programme : leurs grilles comptent pour les révisions, pas
  pour un acquis. Rien d'inventé : aucun tag ajouté.
- Lieu de trace `recreation` (migration `20261223182011`, additive), réservé au serveur ; il servira aussi à la
  récréation des Épures.
- Une même grille fausse, revérifiée sans rien toucher, ne compte qu'une fois. « Réessayer » la gidouille ne
  recompte pas la réponse. Le Compte d'hier rendu après minuit compte comme réponse, sans gidouille.
- Élève sans consentement parental : la campagne se joue, rien n'est envoyé ni enregistré (règle d'avant,
  gardée).
- « Grille forgée » (phase 0, point 13) = partie inconnue, case hors de la grille ou en double.
- Vérifié dans la vraie page : `e2e/verifs/comptes-reponse-enregistree.spec.ts`.
- Revues sans finding bloquant. Gardé tel quel : si la réponse du serveur se perd (délai de 15 s), « Réessayer »
  renvoie tout et la réponse juste peut compter deux fois le même jour, sans effet sur un acquis ; un élève
  peut rejouer une grille connue (20 par minute), pas plus que ce que les séries libres permettent déjà.
