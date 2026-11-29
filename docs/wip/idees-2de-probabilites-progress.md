# Chantier `idees-2de-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3373._

- **État** : #3373 mergée (points **2-497 à 2-500**, « Automatismes > Probabilités », références 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP ; bornes dans `bornes/lycee/2de.{md,json}`). **Migration `20261129104855` PAS encore en prod** : au moment du `db:migrate`, deux migrations d'`idees-2de-information-chiffree` (#3375 : `20261129141250`, `20261129141329`) attendaient aussi ; `db:migrate` les aurait poussées → arrêt.
- **Prochaine action** : `pnpm exec supabase migration list --linked` ; si seules les miennes restent (ou si l'autre session a migré les siennes), `pnpm db:migrate` depuis le dépôt principal (4 conditions réunies : accès tranché, rouge prouvé, `security-auditor` sans bloquant, rollback écrit). Puis le gros lot dans un worktree neuf : N1 (rangé sur 2-499), N2 (`docs/wip/questions/idees-2de-probabilites-neufs.py`) ; F1 à F4 = variations de cd2ffd9b, e73b947f, 247fddd1, **à réserver dans le tableau d'abord** ; F2/F3 prennent aussi 2-500, F4 2-498.
- **En attente de David** : dire si je pousse aussi les deux migrations d'`idees-2de-information-chiffree`, ou si j'attends que sa session le fasse.
- **Pièges en cours** : 2-392, 2-230 et 2-234 réservés par `questions-2de-programmes`. Somme de chemins hors programme en 2de (l2-4). N2 v4 (réponse en n) : vérifier l'équivalence de deux fractions rationnelles en n. Les lots de modèles ne touchent pas les points : pas de `LATER` à tenir.
- **Worktree / branche** : aucun (retiré par `pr:merger`) ; le lot en ouvrira un neuf.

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
