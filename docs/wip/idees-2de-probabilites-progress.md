# Chantier `idees-2de-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, avant la première PR._

- **État** : rubrique 2P réservée sur `main` (`3bd7afc52e`). Relevé écrit ([idees-2de-probabilites-releve.md](idees-2de-probabilites-releve.md)). Phase 0 posée sur la page à cocher https://claude.ai/artifact/3BJykquwwVysS5E3yPSbBk (Q1, N1, N2, F1 à F4, R ; collection `verdicts`, vide le 2026-11-29).
- **Prochaine action** : lire les verdicts (`ArtifactData list verdicts`), puis écrire le gros lot (`docs/wip/questions/idees-2de-probabilites-*.py`). Si Q1 = oui : PR de référentiel à part d'abord (4 points « Automatismes > Probabilités » + section de bornes).
- **En attente de David** : les verdicts de la page, Q1 d'abord. Le dépôt principal aussi : `idees-ailleurs-repartition.md` y était resté modifié par une autre session (pre-commit interrompu, stash `lint-staged automatic backup`), et le pull refusait.
- **Pièges en cours** : ces deux fichiers de doc sont commités sur la branche `docs/idees-2de-probabilites`, faute de `main`. Une fois `main` débloqué, les verser sur `main` (commit direct) et remettre la branche sur `origin/main`. Autres pièges : somme de chemins hors programme en 2de (l2-4) ; F1 à F4 touchent des modèles publiés de 3e et 4e, à réserver dans le tableau avant d'y écrire.
- **Worktree / branche** : `../ubumaths-wt-idees-2de-probabilites`, `docs/idees-2de-probabilites`.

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
- **Q2. Verdict de chaque fiche** (page à cocher).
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
