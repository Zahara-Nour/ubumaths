# Chantier `idees-2de-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, PR de référentiel ouverte._

- **État** : phase 0 validée en bloc (2026-11-29). PR de référentiel (Q1) sur la branche `docs/idees-2de-probabilites` : migration `20261129104855_idees_2de_probabilites_points_automatismes` (points **2-497 à 2-500**, « Automatismes > Probabilités », rangs 57 à 60), bornes dans `bornes/lycee/2de.{md,json}`, fixture du seed de 2de (299 points). Rouge prouvé sans la migration.
- **Prochaine action** : CI verte → merge → `db:migrate` (4 conditions : accès tranché, rouge prouvé, `security-auditor`, rollback écrit) → gros lot dans un worktree neuf : N1 (rangé sur 2-499), N2 neufs (`docs/wip/questions/idees-2de-probabilites-neufs.py`) ; F1 à F4 = variations de cd2ffd9b, e73b947f, 247fddd1, **à réserver dans le tableau d'abord** ; F2 à F4 prennent aussi un point de 2de (2-500 pour F2/F3, 2-498 pour F4).
- **En attente de David** : rien.
- **Pièges en cours** : 2-392, 2-230 et 2-234 réservés par `questions-2de-programmes` : aucun modèle ici. Somme de chemins hors programme en 2de (l2-4). N2 v4 (réponse en n) : vérifier que l'équivalence de deux fractions rationnelles en n est jugée juste. Une migration de données plus récente qui touche les points de 2de doit s'inscrire en tête de `LATER` (`tests/helpers/database/later-migrations.ts`).
- **Worktree / branche** : `../ubumaths-wt-idees-2de-probabilites`, `docs/idees-2de-probabilites` (porte du code malgré son nom). Une PR = un worktree : le lot en prendra un neuf.

## PR de référentiel (2026-11-29)

- Points : 2-497 « entre 0 et 1 » (connaissance, probabilité simple), 2-498 contraire (probabilité simple, comme 4-079), 2-499 somme des issues (événements), 2-500 Card(A)/Card(Ω) (équiprobabilité) ; nœuds sous « Probabilités > Expériences aléatoires ». Références d'automatismes : 2, 1_SPE, 1_GEN, 1_TECHNO (C16 : la 1re reprend la liste de 2de), T_SPE, T_COMP (A1 : elles reprennent celle de 1re spé) ; pas T_TECHNO (T4). Les seeds de 1re et de Tle le vérifient (CI rouge au premier passage : la suite complète locale datait d'avant).
- Source BO : p.6 (pas p.5 comme écrit en phase 0).
- Revues : `code-reviewer` (page du BO corrigée), `security-auditor` sans finding bloquant ; son point moyen (rollback qui effacerait en CASCADE des drapeaux anti-fraude ou détacherait une bête) → garde en tête du rollback, testée table par table.
- `passe-points-lycee.test.ts` défait les migrations postérieures par `LATER` : la nouvelle y est inscrite.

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
