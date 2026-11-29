# Chantier `idees-2de-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 validée._

- **État** : phase 0 **validée en bloc** par David (« je valide », 2026-11-29) : toutes mes recommandations, Q1 = oui, N1, N2 et F1 à F4 = oui, R = rien. Verdicts recopiés dans la page (collection `verdicts`). Rien n'est encore écrit.
- **Prochaine action** : PR de référentiel d'abord (Q1). Elle ajoute 4 points de Seconde « Automatismes > Probabilités » (entre 0 et 1, contraire, somme des issues, Card(A)/Card(Ω)) et une section de bornes dans `bornes/lycee/2de.md`. Question d'accès de sa migration : personne ne lit rien de neuf. Voir comment les points 2-401/2-489 ont été créés (`git log -S "2-489" -- supabase/migrations`). Ensuite le gros lot : N1, N2 neufs (`docs/wip/questions/idees-2de-probabilites-neufs.py`) ; F1 à F4 = variations de cd2ffd9b, e73b947f, 247fddd1, **à réserver dans le tableau d'abord**.
- **En attente de David** : rien avant la PR de référentiel.
- **Pièges en cours** : 2-392 (simulation Python, loi des grands nombres), 2-230 et 2-234 réservés par `questions-2de-programmes` : aucun modèle ici. Somme de chemins hors programme en 2de (l2-4). N2 v4 (réponse en n) : vérifier que l'équivalence de deux fractions rationnelles en n est jugée juste.
- **Worktree / branche** : `../ubumaths-wt-idees-2de-probabilites`, `docs/idees-2de-probabilites` (à jour sur `origin/main` le 2026-11-29). Une PR = un worktree : la PR de référentiel peut prendre celui-ci, le lot un nouveau.

## Phase 0 (2026-11-29)

Source : [le relevé](idees-2de-probabilites-releve.md) (9 exercices : ✅ 3 · 🟡 4 · ❌ 2).

Page à cocher : https://claude.ai/artifact/3BJykquwwVysS5E3yPSbBk (Oui / Non / Autrement + note, collection
`verdicts`, un document par fiche : Q1, N1, N2, F1 à F4, R). Les numéros de la page font foi ; le tableau
ci-dessous est renuméroté de même.

### Questions à David

- **Q1. Points des automatismes de probabilités.** Le BO de Seconde met quatre attendus dans ses
  automatismes, p. 5 : « une probabilité est un nombre entre 0 et 1 », « probabilité de l'évènement
  contraire », « probabilité d'un évènement comme somme des probabilités des issues » et
  « P(A) = Card(A)/Card(Ω) dans le cas de l'équiprobabilité ». Notre référentiel de Seconde n'a aucun point
  pour eux (vérifié en prod, et aucune section dans `bornes/lycee/2de.md`). Les autres automatismes y sont
  (2-401, 2-402, 2-489 à 2-496). Exemple : la fiche N1 (loi d'un dé truqué, « somme des issues ») n'a aujourd'hui
  aucun point de Seconde où se ranger.
  Recommandation : ajouter ces quatre points à la Seconde. On les poserait sous un nœud « Automatismes > Probabilités », avec
  une section de bornes, dans une PR de référentiel à part, avant la migration de rangement. On y rangerait alors N1, et
  les variations F2 à F4 donneraient le niveau 2 à leurs modèles de 4e.
  Sinon : N1 serait rangé sans point, et F2 à F4 resteraient en 4e seulement.
- **Q2. Verdict de chaque fiche** (page à cocher). → **Tranché le 2026-11-29** : David valide toutes les recommandations, Q1 comprise.
- **Q3. Question d'accès** de la migration : personne ne lira rien de neuf. On range des modèles de
  questions, qui sont publics comme les autres modèles publiés.

### Fiches

| Fiche | Idée (exercices d'origine)                                                                         | Recommandation                                             | Point                                 |
| ----- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------- |
| N1    | Loi d'un dé truqué : probabilité manquante, somme des issues (2P10-7)                              | nouveau modèle 2de, 3 variations                           | Q1 (automatisme « somme des issues ») |
| N2    | Deux tirages sans remise : P_{R1}(R2), P(R1 ∩ R2), en nombres et en fonction de n (2P20-4, 2P10-5) | nouveau modèle 2de, 4 variations                           | 2-390                                 |
| F1    | P(A) depuis P(A∪B), incompatibles, depuis P(Ā) et P(B̄) (2P10-6, cas 3 à 5)                         | 3 variations de cd2ffd9b (3e, publié)                      | 3-033 (déjà sur le modèle)            |
| F2    | Urne numérotée de 1 à N : nombre premier, nombre qui contient le chiffre c (2P10-9, 2P10-3)        | 1 variation de e73b947f (4e, publié)                       | 4-048 (déjà) ; + 2de selon Q1         |
| F3    | Retrouver un effectif depuis une probabilité (2P10-3, cas 5)                                       | 1 variation de e73b947f (4e, publié)                       | 4-048 (déjà) ; + 2de selon Q1         |
| F4    | « Ne pas perdre » = gagner ou nul, puis « perdre » par le contraire (2P10-3, cas 1)                | 1 variation de 247fddd1 (4e, publié)                       | 4-079 (déjà) ; + 2de selon Q1         |
| R     | Défi de dés, « équiprobabilité ? » en Oui / Non, somme de chemins (2P10-1, 2P10-4, 2P10-5)         | rien : hors programme en 2de (l2-4) ou Oui / Non au hasard | —                                     |
