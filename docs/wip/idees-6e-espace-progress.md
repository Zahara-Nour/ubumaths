# Chantier `idees-6e-espace`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3414._

- **État** : #3414 mergée (ce3c4e11 v4, b80d1619 v5 et leur migration de contenu `20261129180111`). Migration
  **pas encore jouée en prod**. Conditions de `db:migrate` : (1) accès : personne ; (2) preuve rouge faite
  (corps vidé → 5 échecs, tous sur elle) ; (3) `security-auditor` sans finding bloquant ; (4) additive,
  rollback écrit. Mais 4 autres migrations d'autres sessions attendaient (18 h 04, 18 h 12, 18 h 14 ×2).
- **Prochaine action** : quand `migration list --linked` ne montre plus qu'elle, `db:migrate` ; vérifier la prod
  (4 et 5 variations), puis relecture dans `/dev/modeles` (`?titre=`), verdicts, rubrique « publiée ».
- **En attente de David** : `db:migrate` (ou feu vert quand les autres migrations sont parties).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun (retirés par `pr:merger`).

Page à cocher : https://claude.ai/artifact/PHzjfwrSGn6jn4XgzU5kvY (Oui / Non / Autrement + note, collection `verdicts`).

## Phase 0 (2026-11-29)

Fiches (détail sur la page à cocher et dans le relevé) :

| Fiche | Idée                                                                         | Recommandation                           | Point            |
| ----- | ---------------------------------------------------------------------------- | ---------------------------------------- | ---------------- |
| F1    | Cubes manquants pour faire un grand cube de 3 cubes d'arête (27 − présents)  | 1 variation de ce3c4e11                  | 6-209            |
| F2    | Portrait du cylindre, du cône, de la boule, de la pyramide, du cube : le nom | 1 variation de b80d1619, case texte      | CM1-109, CM2-098 |
| F3    | Prisme et pyramide à base de 5 à 8 côtés, prisme couché                      | outil n° 100, variations plus tard       | CM2-098          |
| F4    | Case texte à plusieurs réponses justes (« pavé » ou « pavé droit »)          | outil n° 101                             | —                |
| F5    | Compléter une perspective cavalière (6G41)                                   | idée en attente pour la 5e, outil n° 102 | 5-048            |
| R     | Vues (dessous, dos hors bornes), comptage, noms des solides dessinés         | rien                                     | —                |

CM2-098 est relié comme automatisme de 6e (`curriculum_point_automatismes`) : F2 et F3 servent la 6e sans tag
de plus. Question d'accès : personne ne gagne d'accès (variations de modèles publiés).

## Journal

- 2026-11-29 : rubrique réservée sur `main` (f0c9f55d06). Les 4 exercices 6G8 et 6G41 lus dans la copie
  locale ; nos modèles relevés en prod (6-181, 6-208, 6-209, volumes de 6e, solides de tous les niveaux) ; bloc
  ` ```solide `, bloc ` ```cubes ` et juge des cases texte lus dans le code. Page à cocher publiée.
- 2026-11-29 : David valide la phase 0 (« je valide », aucune note sur la page). Modèles réservés, outils
  100 à 102 notés (le n° 99 venait d'être pris par une autre session), 6G41 rendu à la 5e.
- 2026-11-29 : F1 écrite sur `feat/idees-6e-espace` (ce3c4e11 v4, 3 erreurs prévues, 15 specs vertes, 1 200
  tirages). F2 bloquée : le générateur refuse les erreurs prévues sur une case texte ; question posée à David.
- 2026-11-29 : question F2 : David répond « je te suis » à la question à deux choix → option 1 (ma
  recommandation) : case texte sans erreurs prévues, outil n° 103. F2 écrite (29 specs vertes, 1 000 tirages),
  migration de contenu générée pour les deux modèles.
- 2026-11-29 : #3414 mergée (CI verte). Essai local : migration jouée, F1 et F2 jouées dans `/dev/modeles`
  (juste, erreur prévue « 27 » et son message, « sphère » refusée). Intégration verte, preuve rouge faite.
  `db:migrate` non lancé : 4 migrations d'autres sessions en attente.
